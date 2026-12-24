"""Static PPTX QA; no automatic visual pass. Python 3.10+."""
import argparse
import json
import re
import sys
from pathlib import Path
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE, PP_PLACEHOLDER

PROFILES = {"talk": {"body": (18, 20), "table": (6, 5), "whitespace": (35, 45)},
            "report": {"body": (14, 16), "table": (10, 7), "whitespace": (20, 30)}}
FLOORS = {"body": 14, "footer": 12, "appendix-citation": 11,
          "chart-label": 12, "dense-tick": 11, "cell": 14, "dense-cell": 12}
TARGETS = {"title": (26, 32), "subheader": (18, 24), "footer": (12, 13)}
PLACEHOLDER = re.compile(r"\b(?:TBD|TODO|Lorem|ILLUSTRATIVE)\b", re.I)
TITLE_TYPES = {PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE}
EMU = 914400
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "c": "http://schemas.openxmlformats.org/drawingml/2006/chart"}

def node(el, path):
    return el.find(path, NS) if el is not None else None

def size(el):
    return int(el.get("sz")) / 100 if el is not None and el.get("sz") else None

def first_size(candidates):
    for el, source in candidates:
        val = size(el)
        if val is not None:
            return val, source
    return None, None

def placeholder_type(sh):
    return sh.placeholder_format.type if sh.is_placeholder else None

def matching_placeholders(slide, sh):
    """Slide -> layout idx -> master type (PowerPoint placeholder mapping)."""
    if not sh.is_placeholder:
        return None, None
    idx = sh.placeholder_format.idx
    layout = next((x for x in slide.slide_layout.placeholders
                   if x.placeholder_format.idx == idx), None)
    if layout is None:
        return None, None
    typ = placeholder_type(layout)
    if typ in TITLE_TYPES:
        typ = PP_PLACEHOLDER.TITLE
    elif typ in {PP_PLACEHOLDER.OBJECT, PP_PLACEHOLDER.CHART, PP_PLACEHOLDER.TABLE,
                 PP_PLACEHOLDER.PICTURE, PP_PLACEHOLDER.SUBTITLE}:
        typ = PP_PLACEHOLDER.BODY
    master = next((x for x in slide.slide_layout.slide_master.placeholders
                   if placeholder_type(x) == typ), None)
    return layout, master

def lst_style(tf, level):
    return node(tf._txBody, f"a:lstStyle/a:lvl{level+1}pPr/a:defRPr")

def inherited_size(pres, slide, sh, tf, para, run, table=False):
    level = para.level
    candidates = [(node(run._r, "a:rPr"), "run"),
                  (node(para._p, "a:pPr/a:defRPr"), "paragraph"),
                  (lst_style(tf, level), "shape-list-style"),
                  (node(tf._txBody, "a:lstStyle/a:defPPr/a:defRPr"), "shape-default")]
    if not table:
        layout, master = matching_placeholders(slide, sh)
        for ph, name in [(layout, "layout"), (master, "master-placeholder")]:
            if ph is not None and ph.has_text_frame:
                ptf = ph.text_frame
                # Placeholder list levels are style declarations; sample runs are not.
                candidates += [(lst_style(ptf, level), name),
                               (node(ptf._txBody, "a:lstStyle/a:defPPr/a:defRPr"), name)]
        typ = placeholder_type(sh)
        style = "titleStyle" if typ in TITLE_TYPES else ("bodyStyle" if typ in {
            PP_PLACEHOLDER.BODY, PP_PLACEHOLDER.OBJECT, PP_PLACEHOLDER.SUBTITLE} else "otherStyle")
        master_el = slide.slide_layout.slide_master._element
        if sh.is_placeholder:
            candidates += [(node(master_el, f"p:txStyles/p:{style}/a:lvl{level+1}pPr/a:defRPr"), "master-text-style"),
                           (node(master_el, f"p:txStyles/p:{style}/a:defPPr/a:defRPr"), "master-default")]
        candidates += [(node(pres._element, f"p:defaultTextStyle/a:lvl{level+1}pPr/a:defRPr"), "presentation-default"),
                       (node(pres._element, "p:defaultTextStyle/a:defPPr/a:defRPr"), "presentation-default")]
        if not sh.is_placeholder:
            candidates += [(node(master_el, f"p:txStyles/p:otherStyle/a:lvl{level+1}pPr/a:defRPr"), "master-other-style")]
    return first_size(candidates)

def validate_metadata(meta, slide_count):
    if not isinstance(meta, dict) or set(meta) - {"slides", "roles"}:
        raise ValueError("metadata must contain only slides and roles maps")
    slides, roles = meta.get("slides", {}), meta.get("roles", {})
    if not isinstance(slides, dict) or not isinstance(roles, dict):
        raise ValueError("slides and roles must be maps")
    for key, value in slides.items():
        if not re.fullmatch(r"[1-9]\d*", key) or int(key) > slide_count or value not in {
                "content", "cover", "divider", "appendix"}:
            raise ValueError(f"invalid slide declaration: {key}: {value}")
    for key, value in roles.items():
        if not re.fullmatch(r"[1-9]\d*:[1-9]\d*", key) or not isinstance(value, dict) or set(value)-{"role","reason"}:
            raise ValueError(f"invalid role declaration: {key}")
        if value.get("role") not in set(FLOORS) | set(TARGETS):
            raise ValueError(f"unknown role: {key}")
        if "reason" in value and not isinstance(value["reason"], str):
            raise ValueError(f"reason must be text: {key}")
    return slides, roles

def audit(path, profile, metadata=None):
    if profile not in PROFILES:
        raise ValueError("unknown profile")
    p = Presentation(path)
    slides, roles = validate_metadata(metadata if metadata is not None else {}, len(p.slides))
    findings, used = [], set()
    config = PROFILES[profile]
    def emit(level, rule, slide, shape, detail):
        findings.append(dict(level=level, rule=rule, slide=slide, shape=shape, detail=detail))
    if abs(p.slide_width / EMU - 13.333) > .02 or abs(p.slide_height / EMU - 7.5) > .02:
        emit("ERROR", "CANVAS", 0, None, "Expected 13.333 x 7.5 in (±0.02 in serialization tolerance)")
    for i, slide in enumerate(p.slides, 1):
        kind = slides.get(str(i), "content")
        text_parts = []
        editable = [False]
        def visit(sh, grouped=False):
            key = f"{i}:{sh.shape_id}"
            def note(level, rule, detail):
                emit(level, rule, i, sh.shape_id, detail)
            decl = roles.get(key)
            if decl:
                used.add(key)
            if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
                if decl:
                    note("ERROR", "ROLE_SCOPE", "Declare roles on group children, not the group")
                note("REVIEW", "GROUP_GEOMETRY", "Group transforms require rendered verification")
                for child in sh.shapes:
                    visit(child, True)
                return
            default = "cell" if sh.has_table else ("title" if placeholder_type(sh) in TITLE_TYPES else
                       "subheader" if placeholder_type(sh) == PP_PLACEHOLDER.SUBTITLE else "body")
            role = decl["role"] if decl else default
            if decl:
                reason = decl.get("reason", "").strip()
                valid = ((sh.has_table and role in {"cell", "dense-cell"}) or
                         (sh.has_text_frame and not sh.has_table and role not in {"cell", "dense-cell"}))
                if role == "dense-cell":
                    valid = valid and profile == "report" and bool(reason)
                if role == "appendix-citation":
                    valid = valid and kind == "appendix" and bool(reason)
                if role in {"dense-tick", "chart-label", "footer", "title", "subheader"} and role != default:
                    valid = valid and bool(reason)
                if not valid:
                    note("ERROR", "ROLE_SCOPE", f"Invalid role/exception {role}; using {default}")
                    role = default
                elif role != default:
                    note("REVIEW", "ROLE_JUSTIFICATION", f"{role}: {reason}; confirm semantic scope")
            def check(tf, role, cell=None):
                text_parts.append(tf.text)
                if PLACEHOLDER.search(tf.text):
                    note("ERROR", "PLACEHOLDER", f"{cell or ''} {tf.text[:160]}")
                auto = node(tf._txBody, "a:bodyPr/a:normAutofit")
                scale = float(auto.get("fontScale", "100000")) / 100000 if auto is not None else 1
                if auto is not None:
                    note("REVIEW", "AUTOFIT", "Renderer may recalculate text scale")
                for para in tf.paragraphs:
                    for run in para.runs:
                        if not run.text.strip():
                            continue
                        val, source = inherited_size(p, slide, sh, tf, para, run, table=cell is not None)
                        where = f"{cell or ''} {role}: {run.text[:70]!r}"
                        if val is None:
                            note("REVIEW", "FONT_UNRESOLVED", where)
                            continue
                        effective = val * scale
                        floor = FLOORS.get(role)
                        if floor is not None and effective + 1e-8 < floor:
                            note("ERROR", "FONT_FLOOR", f"{where}: {effective:g}pt < {floor}pt ({source})")
                        else:
                            target = config["body"] if role == "body" else TARGETS.get(role)
                            if target and not target[0] <= effective <= target[1]:
                                note("WARN", "FONT_TARGET", f"{where}: {effective:g}pt outside {target} ({source})")
                    if para.text.strip() and (not para.runs or any(x.tag.endswith("}fld") for x in para._p)):
                        note("REVIEW", "FIELD_TEXT", "Field or non-run text requires font verification")
            if sh.has_text_frame and sh.text.strip():
                editable[0] = True
                check(sh.text_frame, role)
            if sh.has_table:
                editable[0] = True
                t = sh.table
                if len(t.rows) > config["table"][0] or len(t.columns) > config["table"][1]:
                    note("WARN", "TABLE_CAP", f"{len(t.rows)} rows x {len(t.columns)} cols; split or move to appendix")
                for rowidx, row in enumerate(t.rows, 1):
                    for colidx, cell in enumerate(row.cells, 1):
                        if not cell.is_spanned:
                            check(cell.text_frame, role, f"R{rowidx}C{colidx}")
            if sh.has_chart:
                editable[0] = True
                root = sh.chart._element
                if any(x.tag.split("}")[-1].endswith("3DChart") for x in root.iter()):
                    note("ERROR", "CHART_3D", "3D charts are prohibited")
                note("REVIEW", "CHART_TEXT", "Inspect effective chart labels >=12pt, dense ticks >=11pt, axes, evidence")
            if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
                note("REVIEW", "FIGURE", "Inspect alt text, resolution, actual labels and evidence")
            if not grouped and not sh.rotation and (sh.has_table or sh.has_chart or
                    (sh.has_text_frame and sh.text.strip())):
                if min(sh.left, sh.top, p.slide_width-sh.left-sh.width,
                       p.slide_height-sh.top-sh.height) < .5 * EMU:
                    note("REVIEW", "MARGIN", "Shape bounds encroach on 0.5 in margin; verify actual content")
            elif sh.rotation:
                note("REVIEW", "ROTATION", "Check transformed bounds visually")
        for sh in slide.shapes:
            visit(sh)
        if not editable[0]:
            emit("REVIEW", "EDITABILITY", i, None, "No native text/table/chart found; verify slide is not image-only")
        if profile == "talk" and kind == "content":
            combined = " ".join(text_parts)
            if re.search(r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]", combined):
                emit("REVIEW", "WORD_BUDGET", i, None, "CJK/mixed text: inspect character budget")
            else:
                words = len(combined.split())
                if words > 60:
                    emit("REVIEW", "WORD_CAP", i, None, f"{words} whitespace tokens; verify actual >60-word hard cap")
                elif words > 40:
                    emit("WARN", "WORD_TARGET", i, None, f"{words} whitespace tokens vs ~40 target")
        ws = ">=50%" if kind == "divider" else "cover composition" if kind == "cover" else f"{config['whitespace'][0]}–{config['whitespace'][1]}%"
        emit("REVIEW", "VISUAL_QA", i, None, f"Inspect actual render: whitespace {ws}; contrast, gaps, clipping, titles, evidence, slide numbers")
    for key in sorted(set(roles)-used):
        emit("ERROR", "ROLE_UNUSED", int(key.split(":")[0]), int(key.split(":")[1]), "Role does not match a shape")
    return findings

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pptx", type=Path)
    ap.add_argument("--profile", required=True, choices=PROFILES)
    ap.add_argument("--metadata", type=Path, help="JSON slide types and role declarations")
    args = ap.parse_args()
    try:
        meta = json.loads(args.metadata.read_text(encoding="utf-8")) if args.metadata else None
        findings = audit(args.pptx, args.profile, meta)
    except Exception as exc:
        print(json.dumps({"status": "INPUT_ERROR", "detail": str(exc)}, ensure_ascii=False))
        return 2
    failed = any(x["level"] == "ERROR" for x in findings)
    print(json.dumps({"status": "FAIL" if failed else "REVIEW_REQUIRED", "profile": args.profile,
                      "visual_verified": False, "findings": findings}, ensure_ascii=False, indent=2))
    return int(failed)

if __name__ == "__main__":
    sys.exit(main())
