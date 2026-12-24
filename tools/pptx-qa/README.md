# PPTX QA

A conservative static linter for [SLIDES.md](../../SLIDES.md), plus an independent render/inspection workflow.
Python 3.10+; install in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python validate.py deck.pptx --profile report > qa.json
python validate.py deck.pptx --profile talk --metadata metadata.json
python render.py deck.pptx qa-render
```

LibreOffice (`soffice`) and Poppler (`pdftoppm`) are required for rendering only.
Use a new output directory. Render manifest binds pages to deck SHA-256. Inspect every page and
complete [visual-checklist.md](visual-checklist.md). Never ship without both static and visual review.

## Precedence and severity

Use SLIDES.md over conflicting DESIGN.md rules for slides; non-conflicting core rules still apply.
Exactly one profile; explicit scoped role exceptions only. Both profiles have a 14pt body floor;
Talk 18–20pt, Report 14–16pt are recommended; whitespace 35–45% and 20–30% is visual guidance.
ERROR = detected violation, WARN = target/deviation, REVIEW = unresolved or human verification.
Exit 0 = REVIEW_REQUIRED, not PASS; 1 = FAIL; 2 = invalid input or execution failure.
JSON always includes profile and visual_verified=false when audit runs.
CI tests the linter; no automated claim that any deck passes visual QA.

## Metadata

Optional JSON: one-based slide index, native shape ID (not shape ordinal). Unmarked slides are
content, ordinary shapes body, native title/subtitle placeholders title/subheader and tables cell.

```json
{
  "slides": {"1":"cover","8":"appendix"},
  "roles": {
    "2:5":{"role":"footer","reason":"Essential assay details"},
    "3:4":{"role":"dense-cell","reason":"Splitting would destroy comparison across matched columns"},
    "8:6":{"role":"appendix-citation","reason":"Non-critical reference only"}
  }
}
```

Other roles: body, title, subheader, cell, chart-label, dense-tick.
Special roles require reason where differing from the native default. Dense-cell requires
Report and a table; appendix-citation requires an appendix. Explicit roles cannot be inferred
from small text size. Unmatched/invalid role declarations fail. Review all semantic justifications.
No general-purpose waiver mechanism: user-approved deviations require a separately documented
human disposition; do not hide errors.

## Coverage and limitations

| Rule | Static treatment | Human/render check |
|---|---|---|
| Canvas | 13.333 × 7.5 in ±0.02 in | brand/user exceptions |
| Font floors | explicit run/paragraph/list style; matching layout/master placeholder and master/presentation text styles; known normAutofit scale | inherited theme/unsupported style, final rendering, substitution |
| Title/subheader/body/footnote targets | WARN | actual legibility, line count |
| Tables | cell floors; merged-cell handling; caps WARN; conditional dense exception | semantic density, alignment |
| Placeholders | native text/table, including across runs | charts/images/notes, ambiguous markers |
| Chart 3D | native chart XML | all other chart / embedded graphic attributes, effective labels |
| Talk budget | token-count advisory/review (CJK mixed content not automatically counted as words) | actual word/character cap |
| Geometry | simple unrotated native content bounds margin REVIEW | group transforms, actual bounds, gaps, overlap, clipping |
| Editability | absence of native editable content REVIEW | image-only assessment and user exception |
| Whitespace, contrast, narrative, scientific integrity, provenance, slide numbers | REVIEW | mandatory visual and semantic verification |

OOXML handling is intentionally partial: master/layout list inheritance covers standard placeholders,
not all custom style cascades, table style/theme defaults, WordArt, SmartArt, embedded foreign
objects, chart text cascade, field text or renderer-specific autofit. Unknown sizes get REVIEW;
a resolved nominal size is not a guarantee of rendered size. The linter checks native slide
content; invisible/master-only shapes and notes need separate inspection. Whitespace is not
computed from bounding boxes. No automatic semantic acceptance or contrast claim.
