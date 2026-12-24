import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.oxml.xmlchemy import OxmlElement
from validate import audit

class Regression(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/"test.pptx"
        self.p = Presentation()
        self.p.slide_width, self.p.slide_height = Inches(13.333), Inches(7.5)
        self.s = self.p.slides.add_slide(self.p.slide_layouts[6])
    def text(self, n, txt="Evidence", parent=None):
        sh = (parent if parent is not None else self.s.shapes).add_textbox(Inches(1), Inches(1), Inches(4), Inches(2))
        r = sh.text_frame.paragraphs[0].add_run()
        r.text = txt
        if n is not None:
            r.font.size = Pt(n)
        return sh, r
    def table(self, n, rows=1, cols=1):
        sh = self.s.shapes.add_table(rows, cols, Inches(1), Inches(1), Inches(4), Inches(2))
        r = sh.table.cell(0,0).text_frame.paragraphs[0].add_run()
        r.text = "Evidence"
        if n is not None:
            r.font.size = Pt(n)
        return sh
    def role(self, sh, role, reason="Semantic justification", kind="content"):
        return {"slides":{"1":kind}, "roles":{f"1:{sh.shape_id}":{"role":role,"reason":reason}}}
    def findings(self, profile="report", meta=None):
        self.p.save(self.path)
        return audit(self.path, profile, meta)
    def rules(self, profile="report", meta=None, level="ERROR"):
        return [f["rule"] for f in self.findings(profile, meta) if f["level"]==level]
    def test_13_report(self):
        self.text(13); self.assertIn("FONT_FLOOR",self.rules())
    def test_14_report(self):
        self.text(14); self.assertEqual([],self.rules())
    def test_fractional_floor(self):
        self.text(13.99); self.assertIn("FONT_FLOOR",self.rules())
    def test_talk_14(self):
        self.text(14); self.assertEqual([],self.rules("talk")); self.assertIn("FONT_TARGET",self.rules("talk",level="WARN"))
    def test_report_17(self):
        self.text(17); self.assertEqual([],self.rules()); self.assertIn("FONT_TARGET",self.rules(level="WARN"))
    def test_whitespace(self):
        self.text(14)
        for profile,target in [("report","20–30%"),("talk","35–45%")]:
            self.assertTrue(any(target in x["detail"] for x in self.findings(profile)))
        self.assertTrue(any(">=50%" in x["detail"] for x in self.findings(meta={"slides":{"1":"divider"}})))
    def test_paragraph_inheritance(self):
        sh,_=self.text(None); sh.text_frame.paragraphs[0].font.size=Pt(13)
        self.assertIn("FONT_FLOOR",self.rules())
    def test_run_overrides_paragraph(self):
        sh,_=self.text(14); sh.text_frame.paragraphs[0].font.size=Pt(13)
        self.assertEqual([],self.rules())
    def test_master_inheritance(self):
        s=self.p.slides.add_slide(self.p.slide_layouts[1]); sh=s.placeholders[1]; sh.text="Evidence"
        el=s.slide_layout.slide_master._element.find(".//{http://schemas.openxmlformats.org/presentationml/2006/main}bodyStyle")
        el[0].find("{http://schemas.openxmlformats.org/drawingml/2006/main}defRPr").set("sz","1300")
        self.assertTrue(any(x["rule"]=="FONT_FLOOR" and "master" in x["detail"] for x in self.findings()))
    def test_layout_inheritance(self):
        s=self.p.slides.add_slide(self.p.slide_layouts[1]); sh=s.placeholders[1]; sh.text="Evidence"
        l=s.slide_layout.placeholders[1].text_frame._txBody.find("{http://schemas.openxmlformats.org/drawingml/2006/main}lstStyle")
        lvl=OxmlElement("a:lvl1pPr"); r=OxmlElement("a:defRPr"); r.set("sz","1300"); lvl.append(r); l.append(lvl)
        self.assertTrue(any(x["rule"]=="FONT_FLOOR" and "(layout)" in x["detail"] for x in self.findings()))
    def test_footer(self):
        sh,_=self.text(12); self.assertEqual([],self.rules(meta=self.role(sh,"footer")))
    def test_footer_low(self):
        sh,_=self.text(11); self.assertIn("FONT_FLOOR",self.rules(meta=self.role(sh,"footer")))
    def test_appendix(self):
        sh,_=self.text(11); self.assertEqual([],self.rules(meta=self.role(sh,"appendix-citation",kind="appendix")))
        self.assertIn("ROLE_SCOPE",self.rules(meta=self.role(sh,"appendix-citation")))
    def test_dense_cell(self):
        sh=self.table(12); meta=self.role(sh,"dense-cell")
        self.assertEqual([],self.rules(meta=meta)); self.assertIn("ROLE_SCOPE",self.rules("talk",meta))
        self.assertIn("ROLE_SCOPE",self.rules(meta=self.role(sh,"dense-cell","")))
    def test_dense_cell_not_table(self):
        sh,_=self.text(12); self.assertIn("ROLE_SCOPE",self.rules(meta=self.role(sh,"dense-cell")))
    def test_normal_cell(self):
        self.table(12); self.assertIn("FONT_FLOOR",self.rules())
    def test_unresolved_cell(self):
        self.table(None); self.assertIn("FONT_UNRESOLVED",self.rules(level="REVIEW"))
    def test_table_cap(self):
        self.table(14,7,6); self.assertIn("TABLE_CAP",self.rules("talk",level="WARN"))
        self.assertNotIn("TABLE_CAP",self.rules("report",level="WARN"))
    def test_group(self):
        group=self.s.shapes.add_group_shape(); self.text(13,parent=group.shapes)
        self.assertIn("FONT_FLOOR",self.rules()); self.assertIn("GROUP_GEOMETRY",self.rules(level="REVIEW"))
    def test_split_placeholder(self):
        sh,_=self.text(14,"TB"); sh.text_frame.paragraphs[0].add_run().text="D"
        self.assertIn("PLACEHOLDER",self.rules())
    def test_autofit(self):
        sh,_=self.text(14); b=sh.text_frame._txBody.bodyPr
        a=OxmlElement("a:normAutofit"); a.set("fontScale","90000"); b.append(a)
        self.assertIn("FONT_FLOOR",self.rules())
    def test_unused_role(self):
        self.text(14); self.assertIn("ROLE_UNUSED",self.rules(meta={"roles":{"1:999":{"role":"body"}}}))
    def test_invalid_metadata(self):
        self.text(14)
        with self.assertRaises(ValueError): self.findings(meta={"slides":{"2":"appendix"}})
    def test_canvas(self):
        self.p.slide_width=Inches(10); self.text(14)
        self.assertIn("CANVAS",self.rules())
    def test_cli(self):
        _,r=self.text(14); self.p.save(self.path)
        cmd=[sys.executable,str(Path(__file__).with_name("validate.py")),str(self.path),"--profile","report"]
        result=subprocess.run(cmd,capture_output=True,text=True)
        self.assertEqual(0,result.returncode); self.assertEqual("REVIEW_REQUIRED",json.loads(result.stdout)["status"])
        r.font.size=Pt(13); self.p.save(self.path)
        self.assertEqual(1,subprocess.run(cmd,capture_output=True).returncode)
        self.path.write_bytes(b"bad")
        self.assertEqual(2,subprocess.run(cmd,capture_output=True).returncode)

if __name__=="__main__": unittest.main()
