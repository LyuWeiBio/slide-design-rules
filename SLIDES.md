# SLIDES.md

An executable anti-slop rulebook for AI coding and design agents building **scientific, technical, and work-report slide decks** (16:9 PPTX, Keynote, Google Slides, HTML).

**Core stance:** Reject templated slideware, web-card clutter, decoration, prose walls, and fabricated numbers. Every slide makes one clear claim backed by legible, verifiable evidence.

**Constraint levels:** **MUST / MUST NOT** = non-negotiable unless the user explicitly overrides. **SHOULD / SHOULD NOT** = default; deviate only for a stated exception. **MAY** = optional refinement.

**Overarching exception:** Numeric defaults prevent bloat, not set quotas. Agents **MUST NOT** sacrifice scientific rigor, data integrity, brand requirements, or room legibility to hit a number.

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
| Word budget | 40–60 words max per content slide, never a prose wall | Self-contained structured points, tables, callouts; still cut first-draft copy by 30–50%; no prose walls |
| Body font | Recommended `18–20pt`, hard floor `14pt` | Recommended `14–16pt`, hard floor `14pt` |
| Narrative arc | Assertion–evidence flow; ends on a substantive **Conclusions / Takeaways** slide, never a bare "Thank You" | **Executive Summary, answer first** (pyramid). Use SCQA internally only; **MUST NOT** print `Situation` or `Complication` as headers |
| Decision slides | Optional | **MUST** include a Decision & Risk Audit (Section 5, archetype 5) |
| Detail placement | Spoken narrative goes in **speaker notes**, not on the slide | Detail stays on the slide or in a labeled appendix; notes optional |
| Pacing | ~1.5–2 min per slide | Readable in ~1–2 min per slide without a speaker |

---

## 2. Anti-Slop Bans & Data Provenance

- **MUST NOT** use AI slide clichés unless requested: purple or neon gradients, glows, glassmorphism, decorative 3-column feature cards, stock clipart, emojis as bullets or icons.
- **MUST NOT** add chrome clutter: uppercase eyebrow labels above titles (`KEY INSIGHT`), accent lines under titles, edge stripes or full-width decorative bars, bottom "conclusion bands", traffic-light red/yellow/green tables, cream or beige default backgrounds, decorative arrows, middle dots (`·`) as separators, or arrow symbols in running prose.
- **MUST NOT** style slides like web dashboards (nested rounded boxes, heavy shadows, pill-tag spam, fake KPI widgets) or style one showcase slide and leave the rest plain.
- **MUST NOT** fabricate data, sample sizes, p-values, benchmarks, or citations. Use **user-supplied data** or **verifiable public data with an explicit citation**; record the source for every quantitative claim.
- **Draft placeholders:** `[TBD: missing value]` or a visible `ILLUSTRATIVE, DATA NEEDED` marker **MAY** appear in working drafts only and **MUST** be resolved or removed before final delivery.
- **Teaching examples:** Clearly labeled fictional data **MAY** be used only to demonstrate layout, and **MUST NOT** appear in real presentations as findings.

---

## 3. Visual Baseline: White Canvas, Neutrals, One Accent

- **Default canvas for scientific and technical decks:** clean white (`#FFFFFF`, token `bg-canvas`), ~90% neutral grays (`bg-surface`, `border-subtle`, `text-primary`, `text-secondary`), and **one primary accent** (`accent-primary`) reserved for the focal element.
- **MUST NOT** default to dark mode or neon-on-dark. Use dark slides **only** when the user explicitly requests them or a dark-room brand template requires them.
- **Two color exceptions only:** (a) colorblind-safe categorical palettes (Okabe–Ito or Paul Tol) for multi-series scientific plots; (b) an established corporate brand template for business work reports.
- **Typeface:** one clean sans-serif throughout (monospace **MAY** be used for code, sequences, paths, identifiers). Do not mix serif and sans unless a brand template requires it.
- **Weight:** default Regular (`400`) or Medium (`500`); routine emphasis Semibold (`600`). Bold (`700`) **MAY** be used on titles (`26–32pt`) or where projection distance or a brand template requires it.
- **Type scale (13.333 × 7.5 in):** title `26–32pt`; sub-header or key callout `18–24pt`; body per profile; footers per Section 4.
- **Layout rhythm:** **SHOULD NOT** repeat the same body layout on 3 or more consecutive slides with different content, while keeping title position, footer placement, and outer grid locked across the deck.

---

## 4. Accessibility, Canvas & Legibility

- **Canonical canvas and units:**
  - PPTX, Keynote, Google Slides: `13.333 × 7.5 in`, typography in `pt`.
  - HTML: fixed `1920 × 1080 px` stage scaled proportionally, typography in `px` (`1 pt = 2 px` at this stage). **MUST NOT** mix raw `pt` and `px` values.
- **WCAG AA contrast:** normal text and essential footers **MUST** reach `≥4.5:1`; large titles (`≥18pt` regular or `≥14pt` bold) and essential graphical marks or axes **MUST** reach `≥3:1`. **MUST NOT** use `#9CA3AF` or similar light grays on white for readable text; use `#4B5563` or darker. Light grays are for gridlines and dividers only.
- **Non-color encoding:** **MUST NOT** rely on color alone; pair it with a second cue (position, size, direct label, line style, marker shape, weight).
- **Font floors (single thresholds):**
  - Body: hard floor `14pt` (recommended size per profile).
  - Essential method or source footers: recommended `12–13pt`, hard floor `12pt`.
  - `11pt`: appendix-only, non-critical citations. Never for method details needed to interpret a claim.
- **Cut or split, never shrink:** on overflow, tighten copy or split the slide. **MUST NOT** shrink below a floor.
- **Geometry floors:** outer margin `≥0.5 in`; gap between distinct elements `≥0.3 in`; **MUST NOT** split a number from its unit across lines (keep `48 h`, `10 nM`, `3.4x` together).
- **Render-safe fonts:** use fonts present in the rendering environment (Arial, Helvetica, Calibri, Inter, Liberation Sans, Noto Sans CJK).

---

## 5. Titles, Evidence, Charts & Archetypes

- **Assertion titles:** content slides **SHOULD** state one takeaway as a full-sentence title (no bare `Results` labels, no `Label:` prefixes). **Ghost-deck test:** the titles read in sequence **SHOULD** tell the whole argument; sibling titles **SHOULD** share grammatical form.
- **Evidence integrity (where applicable):** simplification **MUST NOT** remove the evidence needed to interpret the claim. Keep what the claim requires: sample size (`n`) or eval-set size; uncertainty (SD, SEM, 95% CI, IQR, error bars); statistical test or decision threshold when claiming significance or superiority; boundary conditions, negative findings, limitations; concise method or dataset provenance in a readable footer. Not every results slide has all of these; omit only what does not exist for that claim.
- **Charts and figures:**
  - Every chart slide **MUST** state its so-what.
  - Standard bar, line, scatter: **native editable charts**. Specialized scientific plots (volcano, violin, Kaplan–Meier, heatmap, sequence logo): **vector (SVG or EMF)** or **≥300 dpi PNG**, with alt text.
  - No 3D, heavy shadows, or redundant gridlines. Mute comparators to neutral gray; apply `accent-primary` to the focal series.
  - Direct labels for ≤4 series; label axes with units; full-scale axes for bounded metrics; explicitly annotate any truncated or log axis.

**Archetypes (structural defaults):**
1. **Executive Summary (Report):** recommendation in the title; 3–4 supporting pillars with quantified impact; explicit next gate.
2. **Assertion–Evidence Data Slide:** conclusion title; left ~60% primary figure with units and error bars; right ~35% two or three quantitative callouts plus one limitation; method footer.
3. **Method / Pipeline Slide:** left-to-right flow, ≤5–6 stages, explicit inputs and outputs; highlight only the novel step in `accent-primary`; no nested decorative boxes.
4. **Benchmark / Comparison Table:** tabular numerals, right-aligned numbers, left-aligned labels, no vertical gridlines, subtle neutral tint on the target row, dataset/split/metric footer.
5. **Decision & Risk Audit (Report):** recommendation; strongest alternative considered; quantified failure threshold, or base case vs. stress case; owners and gates.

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
3. **Exploration scale:** routine slide, 1–2 drafts; master template or key result slide, 3–5 layouts; flagship deck, 5–8 directions for the master, then apply consistently.
4. **Stress-test edge cases:** longest title, long gene or chemical names, 8-series legends, missing values.
5. **Render and verify (mandatory):** render every slide to images (PPTX: LibreOffice to PDF, then `pdftoppm -r 150`; HTML: headless-browser screenshots) and inspect every page for: (1) overflow, clipping, overlap; (2) margins and gaps; (3) alignment across same-type slides; (4) leftover placeholders (grep `TBD`, `TODO`, `Lorem`, `ILLUSTRATIVE`); (5) contrast and legibility. After any fix, **re-render and re-inspect** the affected slides.

**Subtraction and QA prompt (use after draft 1):**
> Audit this deck against SLIDES.md. Confirm the profile choice. Run the ghost-deck test on titles only. Remove filler copy, eyebrow labels, title underlines, decorative boxes, emojis, gradients. Render every slide to PNG and inspect for overflow, overlap, margin and gap violations, and placeholders. Verify contrast, font floors (body 14pt, essential footers 12pt), and that all applicable evidence (n, uncertainty, limitations, axis units, method footers) remains.

---

## 8. Before / After Examples

> The examples below use entirely fictional data solely to demonstrate layout and information hierarchy. They are not empirical claims.

### Example 1: Experimental result slide (Talk)

**Before (slop):** title `EXPERIMENTAL RESULTS` with eyebrow, underline, purple gradient banner; three shadowed emoji cards with prose ("Our novel candidate shows remarkable efficacy!"); no sample size, variance, test, or assay context.

**After:**
- **Title (`28pt`, Medium, `#111827`):** `Lead siRNA-42 achieved 84% target knockdown at 48 h, with partial rebound by Day 7`
- **Left (60%):** gray bars for Scrambled and siRNA-19, `accent-primary` for siRNA-42; error bars = SD; y-axis `Relative mRNA (% of vehicle)`
- **Right (35%, open whitespace):** `84%` knockdown at 48 h (`p = 0.002` vs. scrambled); `n = 6` biological replicates per group; limitation: single cell line (HepG2), off-target RNA-seq pending
- **Footer (`12pt`, `#4B5563` on white):** `Assay: RT-qPCR normalized to ACTB; two-sided Mann–Whitney U test; 10 nM lipid transfection.`
- **Speaker notes:** the spoken explanation of the assay and rebound.

### Example 2: Benchmark and decision slide (Report)

**Before (slop):** title `Q3 PIPELINE BENCHMARK` with neon border, 3D bars, detached 6-item legend, traffic-light table, `#9CA3AF` footnote.

**After:**
- **Title (`26pt`, Semibold):** `Switching to the CPU-only scorer cuts inference cost 68% while matching GPU accuracy`
- **Left (60%):** 4-column table, tabular numerals, right-aligned metrics (AUROC, runtime per 1k sequences, monthly cost), no vertical gridlines, neutral tint on the CPU-only row
- **Right (35%, decision audit):** recommendation, migrate batch scoring in Q4; strongest alternative, keep A100 spot instances (3.1x cost, 20% faster peak burst); failure threshold, revert if P99 latency exceeds 12 min per batch
- **Footer (`12pt`, `#4B5563`):** `Eval: held-out human CDS (n = 4,200, 5-fold CV, mean ± SD); 16-core Xeon vs. single A100; non-mammalian genomes untested.`
