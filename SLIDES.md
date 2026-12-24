# SLIDES.md

An executable anti-slop rulebook for AI coding and design agents building **scientific, technical, and work-report slide decks** (16:9 PPTX, Keynote, Google Slides, HTML).

**Core stance:** Reject templated slideware, web-card clutter, decoration, prose walls, and fabricated numbers. Every slide makes one clear claim backed by legible, verifiable evidence.

**Constraint levels:** **MUST / MUST NOT** = non-negotiable unless the user explicitly overrides. **SHOULD / SHOULD NOT** = default; deviate only for a stated exception. **MAY** = optional refinement.

**Overarching exception:** Numeric defaults prevent bloat, not set quotas. Agents **MUST NOT** sacrifice scientific rigor, data integrity, brand requirements, or room legibility to hit a number.

**Rule precedence:** For presentation slides, this rulebook governs conflicting requirements and defaults in [DESIGN.md](https://github.com/LyuWeiBio/design-rules/blob/main/DESIGN.md); non-conflicting Core Rules remain applicable. Apply exactly one profile. Explicit scoped exceptions govern only their stated roles and conditions; MUST floors and caps are binding, while recommended ranges and whitespace targets are SHOULD guidance unless expressly stated otherwise. Record any user-approved override and its scope; never sacrifice evidence integrity or accessibility.

---

## 1. Profile Selector (Choose Before Building)

**Selection rule:**
1. If the user names a profile, use it.
2. Otherwise infer **Talk** for spoken decks (conference, seminar, thesis defense, keynote, pitch) and **Report** for async or document-style decks (project review, R&D milestone, executive update, consulting-style brief, work report).
3. If still ambiguous, choose **Report** for decks that will be sent and read alone, **Talk** otherwise.
4. State the chosen profile and why in the pre-build brief (Section 7, step 1).

| Parameter | **Talk** (live presentation) | **Report** (pre-read, work report) |
|---|---|---|
| Whitespace | ~35–45% open canvas | ~20–30%; avoid >35% dead space on dense data or summary slides |
| Word budget | ~40 words target, 60-word hard cap (or ~60–100 CJK chars) per content slide, never a prose wall | Self-contained structured points, tables, callouts; still cut first-draft copy by 30–50%; no prose walls |
| Body font | Recommended `18–20pt`, hard floor `14pt` | Recommended `14–16pt`, hard floor `14pt` |
| Narrative arc | Assertion–evidence flow; ends on a substantive **Conclusions / Takeaways** slide, never a bare "Thank You" | **Executive Summary, answer first** (pyramid). Use SCQA internally only; **MUST NOT** print `Situation` or `Complication` as headers |
| Decision slides | Optional | Report decks that request a decision, prioritize actions, or evaluate execution risk **MUST** include a Decision & Risk Audit (Section 5, archetype 5); other Report decks **SHOULD** use Conclusions, Findings, or Recommendations slides instead |
| Detail placement | Spoken narrative goes in **speaker notes**, not on the slide | Detail stays on the slide or in a labeled appendix; notes optional |
| Pacing | ~1.5–2 min per slide | Readable in ~1–2 min per slide without a speaker |

---

## 2. Anti-Slop Bans & Data Provenance

- **MUST NOT** use AI slide clichés unless requested: decorative gradients (purple, neon, or similar), glows, glassmorphism, decorative 3-column feature cards, stock clipart, emojis as bullets or icons.
- **MUST NOT** add chrome clutter: uppercase eyebrow labels above titles (`KEY INSIGHT`), accent lines under titles, edge stripes or full-width decorative bars, bottom "conclusion bands", traffic-light red/yellow/green tables, cream or beige default backgrounds, or **arrow symbols as lazy prose shorthand** in body sentences (clean directional arrows **SHOULD** be used in flowcharts and pipeline diagrams, and scientific reactions/pathways such as `A → B` are allowed).
- **SHOULD NOT** use middle dots (`·`) as separators in body prose; clean academic footers such as `Author · Lab · 2026` are allowed.
- **MUST NOT** style slides like web dashboards (nested rounded boxes, heavy shadows, pill-tag spam, fake KPI widgets) or style one showcase slide and leave the rest plain.
- **MUST NOT** fabricate data, sample sizes, p-values, benchmarks, or citations. Use **user-supplied data** or **verifiable public data with an explicit citation**; record the source for every quantitative claim.
- **Draft placeholders:** `[TBD: missing value]` or a visible `ILLUSTRATIVE, DATA NEEDED` marker **MAY** appear in working drafts only and **MUST** be resolved or removed before final delivery.
- **Teaching examples:** Clearly labeled fictional data **MAY** be used only to demonstrate layout, and **MUST NOT** appear in real presentations as findings.

---

## 3. Visual Baseline: White Canvas, Neutrals, One Accent

- **Default canvas for scientific and technical decks:** clean white (`#FFFFFF`, token `bg-canvas`), ~90% neutral grays, and **one primary accent** (`accent-primary`) reserved for the focal element.
- **Default tokens:** `bg-canvas #FFFFFF`, `bg-surface #F3F4F6`, `border-subtle #E5E7EB`, `text-primary #111827`, `text-secondary #4B5563`; pick `accent-primary` with `≥4.5:1` contrast on white when used for text (e.g., `#1D4ED8`).
- **MUST NOT** default to dark mode or neon-on-dark. Use dark slides **only** when the user explicitly requests them or a dark-room brand template requires them.
- **Palette exceptions:** (a) colorblind-safe categorical palettes (Okabe–Ito or Paul Tol) for multi-series scientific plots; (b) colorblind-safe sequential or diverging palettes (e.g., Viridis, Cividis, ColorBrewer diverging) **MAY** be used for continuous quantitative encodings such as heatmaps, expression matrices, and correlation matrices; (c) an established corporate brand template for business work reports.
- **Typeface:** one clean sans-serif throughout (monospace **MAY** be used for code, sequences, paths, identifiers). Do not mix serif and sans unless a brand template requires it.
- **Render-safe fonts:** verify installed fonts in the rendering environment first (e.g., `fc-list`). On Linux or LibreOffice, prefer `Liberation Sans` (metric-compatible with Arial), `Carlito` (metric-compatible with Calibri), `Inter`, or `Noto Sans CJK`; use `Arial`, `Helvetica`, or `Calibri` only if confirmed installed in the renderer.
- **Weight by format:**
  - **PPTX** (`pptxgenjs` or `python-pptx`): native weight is Regular vs. Bold only. Use Regular for body and **Bold sparingly** for titles, key metrics, and table headers. **MUST NOT** hardcode weight-suffixed font names (e.g., `Inter SemiBold`) unless verified installed in the renderer.
  - **HTML:** Regular (`400`) for body; Medium (`500`) or Semibold (`600`) for emphasis and titles; Bold (`700`) **MAY** be used where projection distance or a brand template requires it.
- **Type scale (13.333 × 7.5 in):** title `26–32pt`; sub-header or key callout `18–24pt`; body per profile; footers per Section 4.
- **Layout rhythm:** **SHOULD NOT** repeat the same body layout on 3 or more consecutive slides with different content, while keeping title position, footer placement, and outer grid locked across the deck.

---

## 4. Accessibility, Canvas & Legibility

- **Canonical canvas and units:**
  - PPTX, Keynote, Google Slides: `13.333 × 7.5 in`, typography in `pt`.
  - HTML: fixed `1920 × 1080 px` stage scaled proportionally, typography in `px` (`1 pt = 2 px` at this stage). **MUST NOT** mix raw `pt` and `px` values.
- **WCAG AA contrast:** normal text and essential footers **MUST** reach `≥4.5:1`; large titles (`≥18pt` regular or `≥14pt` bold) and essential graphical marks or axes **MUST** reach `≥3:1`. **MUST NOT** use `#9CA3AF` or similar light grays on white for readable text; use `#4B5563` or darker. Light grays (`border-subtle`) are for gridlines and dividers only.
- **Non-color encoding:** **MUST NOT** rely on color alone; pair it with a second cue (position, size, direct label, line style, marker shape, weight).
- **Font floors (single thresholds):**
  - Body: hard floor `14pt` (recommended size per profile).
  - Essential method or source footers: recommended `12–13pt`, hard floor `12pt`.
  - `11pt`: appendix-only, non-critical citations. Never for method details needed to interpret a claim.
  - Chart text (axis titles, tick labels, direct labels): effective rendered size on the slide **MUST** be `≥12pt` (`≥11pt` floor for dense ticks); render scientific figures at the exact target slide dimensions in inches.
- **Cut or split, never shrink:** on overflow, tighten copy or split the slide. **MUST NOT** shrink below a floor.
- **Geometry floors:** outer margin `≥0.5 in`; gap between distinct elements `≥0.3 in` (HTML `1920 × 1080 px`: margin `≥72 px`, gap `≥44 px`; `1 in = 144 px`); **MUST NOT** split a number from its unit across lines (keep `48 h`, `10 nM`, `3.4x` together).

---

## 5. Titles, Evidence, Charts, Archetypes & Non-Content Slides

- **Assertion titles:** content slides **SHOULD** state one takeaway as a full-sentence title (no bare `Results` labels, no `Label:` prefixes). **Ghost-deck test:** the titles read in sequence **SHOULD** tell the whole argument; sibling titles **SHOULD** share grammatical form.
- **Title length:** titles **MUST** fit on ≤2 lines (target ≤15 words or ~90 Latin chars, or ~35–40 CJK chars) in a locked top title zone.
- **Evidence integrity (where applicable):** simplification **MUST NOT** remove the evidence needed to interpret the claim. Keep what the claim requires: sample size (`n`) or eval-set size; uncertainty (SD, SEM, 95% CI, IQR, error bars); statistical test or decision threshold when claiming significance or superiority; boundary conditions, negative findings, limitations; concise method or dataset provenance in a readable footer. Not every results slide has all of these; omit only what does not exist for that claim. Every quantitative claim in a title **MUST** have visible evidence on its slide.
- **Charts and figures:**
  - Every chart slide **MUST** state its so-what.
  - Prefer **native editable PPTX charts** **only when** they preserve exact axis scales, error bars, statistical annotations, replicate overlays, and all required scientific encodings.
  - Otherwise, and for specialized encodings (volcano, violin, Kaplan–Meier, heatmap, sequence logo), export **vector (SVG or EMF)** or **≥300 dpi PNG** from code (save the plotting script alongside the deck), with alt text.
  - No 3D, heavy shadows, or redundant gridlines. In charts with a **single focal series**, mute comparators to neutral gray and apply `accent-primary` to the focal series; multi-series equal-comparison plots keep a colorblind-safe categorical palette plus a second non-color cue.
  - Direct labels for ≤4 series; label axes with units; full-scale axes for bounded metrics; explicitly annotate any truncated or log axis.

**Archetypes (structural defaults):**
1. **Executive Summary (Report):** recommendation in the title; 3–4 supporting pillars with quantified impact; explicit next gate.
2. **Assertion–Evidence Data Slide:** conclusion title; left ~60% primary figure with units and error bars; right ~35% two or three quantitative callouts plus one limitation; method footer.
3. **Method / Pipeline Slide:** left-to-right flow, ≤5–6 stages connected by clean directional arrows, explicit inputs and outputs; highlight only the novel step in `accent-primary`; no nested decorative boxes.
4. **Benchmark / Comparison Table:** tabular numerals, right-aligned numbers, left-aligned labels, no vertical gridlines, subtle neutral tint on the target row, dataset/split/metric footer.
   - Table caps: Talk ≤4–5 columns × ≤5–6 rows; Report ≤6–7 columns × ≤8–10 rows; split larger tables or move them to the appendix.
   - Cell font floor: `≥14pt` (`≥12pt` only for dense Report tables where splitting destroys the comparison).
5. **Decision & Risk Audit (Report):** recommendation; strongest alternative considered; quantified failure threshold, or base case vs. stress case; owner and gate.

**Non-content slides:**
- **Cover:** title, one-line subtitle or claim, presenter, date, affiliation; white canvas; no decorative hero boxes or graphics.
- **Section dividers:** one short anchor phrase plus a progress cue (e.g., section 2 of 4); ≥50% whitespace; exempt from full-sentence assertion titles, from the ghost-deck flow, and from profile whitespace targets.
- **Slide numbers:** consistent numbers (e.g., `4 / 18`) in a fixed corner on all content and appendix slides.

---

## 6. Delivery Format

- **Default: editable native PPTX** (`pptxgenjs` or `python-pptx`) using native text, shapes, tables, and charts.
- **Single-file `1920 × 1080 px` HTML** (Slidev or self-contained HTML) when the deck needs live code, interactive demos, or browser delivery.
- **MUST NOT** deliver image-only PPTX (whole slides rendered as flat images) unless the user explicitly asks for image slides.

---

## 7. Agent Workflow & Mandatory Visual QA

Agents **MUST NOT** ship draft 1 unverified.

1. **Pre-build brief:** audience, decision or goal, **profile and why**, duration, delivery format. For decks >10 slides, confirm a title-only outline before building.
2. **Default flow is streamlined** (brief, outline if >10 slides, build, QA). **Optional 2-Gate Mode** for thesis defenses, grant pitches, and board or executive reviews: pause after (a) outline approval and (b) approval of 1 sample slide, then build the full deck.
3. **Exploration scale (MAY, only when the user asks for visual exploration):** routine slide, 1–2 drafts; master template or key result slide, 3–5 layouts; flagship deck, 5–8 directions for the master, then apply consistently.
4. **Stress-test edge cases:** longest title, long gene or chemical names, 8-series legends, missing values.
5. **Render and verify (mandatory):**
   - PPTX: `soffice --headless --convert-to pdf deck.pptx && pdftoppm -png -r 150 deck.pdf slide`. HTML: headless-browser screenshots of each slide.
   - Inspect every rendered page for: (1) overflow, clipping, overlap; (2) margins and gaps; (3) alignment across same-type slides; (4) leftover placeholders (search extracted slide text or XML for `TBD`, `TODO`, `Lorem`, `ILLUSTRATIVE`); (5) contrast and legibility, including chart text and table cells.
   - After any fix, **re-render and re-inspect** the affected slides.
   - If rendering or visual inspection is unavailable in the environment, explicitly report that visual QA was not completed and list the unverified checks; agents **MUST NOT** claim the deck was visually verified.

**Subtraction and QA prompt (use after draft 1):**
> Audit this deck against SLIDES.md. Confirm the profile choice. Run the ghost-deck test on titles only (excluding cover and section dividers). Remove filler copy, eyebrow labels, title underlines, decorative boxes, emojis, decorative gradients. Render every slide to PNG and inspect for overflow, overlap, margin and gap violations, and placeholders. Verify contrast, font floors (body 14pt, essential footers 12pt, chart text 12pt), title length, table caps, and that all applicable evidence (n, uncertainty, limitations, axis units, method footers) remains.

---

## 8. Before / After Examples

> The examples below use entirely fictional data solely to demonstrate layout and information hierarchy. They are not empirical claims.

### Example 1: Experimental result slide (Talk)

**Before (slop):** title `EXPERIMENTAL RESULTS` with eyebrow, underline, purple gradient banner; three shadowed emoji cards with prose ("Our novel candidate shows remarkable efficacy!"); no sample size, variance, test, or assay context.

**After:**
- **Title (`28pt`, Bold in PPTX or Semibold in HTML, `#111827`):** `Lead siRNA-42 achieved 84% target knockdown at 48 h, with partial rebound by Day 7`
- **Left (60%, code-generated grouped bar chart, vector or ≥300 dpi PNG):** groups `48 h` and `Day 7`; gray bars for Scrambled and siRNA-19, `accent-primary` (`#1D4ED8`) for siRNA-42; error bars = SD; y-axis `Relative mRNA (% of vehicle)`
- **Right (35%, open whitespace):** `84%` knockdown at 48 h (`p = 0.002` vs. scrambled); `41%` knockdown remaining at Day 7; `n = 6` biological replicates per group; limitation: single cell line (HepG2), off-target RNA-seq pending
- **Footer (`12pt`, `#4B5563` on white):** `Assay: RT-qPCR normalized to ACTB; two-sided Mann–Whitney U test; 10 nM lipid transfection.`
- **Speaker notes:** the spoken explanation of the assay and rebound.

### Example 2: Benchmark and decision slide (Report)

**Before (slop):** title `Q3 PIPELINE BENCHMARK` with neon border, 3D bars, detached 6-item legend, traffic-light table, `#9CA3AF` footnote.

**After:**
- **Title (`26pt`, Bold in PPTX or Semibold in HTML):** `Switching to the CPU-only scorer cuts inference cost 68% while matching GPU accuracy`
- **Left (60%, 4-column table):** tabular numerals, right-aligned metrics (AUROC, runtime per 1k sequences, monthly cost), no vertical gridlines, neutral tint on the CPU-only row
- **Right (35%, decision audit):** recommendation, migrate batch scoring in Q4; strongest alternative, keep A100 spot instances (3.1x cost, 20% faster peak burst); failure threshold, revert if P99 latency exceeds 12 min per batch; owner and gate, ML Platform lead, sign-off at Oct 15 readiness review
- **Footer (`12pt`, `#4B5563`):** `Eval: held-out human CDS (n = 4,200, 5-fold CV, mean ± SD); 16-core Xeon vs. single A100; non-mammalian genomes untested.`
