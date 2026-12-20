# SLIDES.md

An executable anti-slop design rulebook for AI coding and design agents creating **Scientific, Technical, and Work-Report Slide Decks** (16:9 PowerPoint, Keynote, Google Slides, or HTML).

**Core stance:** Reject templated slideware, web-card clutter, meaningless decoration, prose walls, and fabricated numbers. Every slide must communicate one clear technical, scientific, or business claim backed by legible, verifiable evidence.

**Constraint levels:**
- **MUST / MUST NOT**: Non-negotiable requirement unless the user explicitly overrides it.
- **SHOULD / SHOULD NOT**: Default baseline; deviate only when an explicit exception applies.
- **MAY**: Optional refinement when it improves clarity.

**Overarching exception rule:** Numeric defaults prevent visual bloat, not rigid quotas. Agents **MUST NOT** sacrifice scientific rigor, data integrity, brand requirements, or room legibility to satisfy a numeric target.

---

## 1. Anti-Slop Bans & Data Provenance

*Scope: All slides in the deck.*

- Agents **MUST NOT** use generic AI slide clichés unless explicitly requested: purple/neon gradients, glowing accents, glassmorphism boxes, decorative 3-column feature cards, stock clipart, or emojis as bullet/icon replacements.
- Agents **MUST NOT** add decorative text or chrome clutter: uppercase eyebrow labels above titles (e.g., `KEY INSIGHT`, `OUR SOLUTION`), accent lines under titles, edge color stripes or full-width decorative bars, bottom "conclusion bands", traffic-light red/yellow/green status tables, default cream/beige backgrounds, meaningless decorative arrows, middle dots (`·`) as separators, or arrow symbols (`→`) in running prose.
- Agents **MUST NOT** treat slides like web dashboards (nested rounded boxes, heavy drop shadows, pill-tag spam, fake KPI widgets) or style only one showcase slide while leaving the rest plain.
- Agents **MUST NOT** fabricate data, sample sizes, p-values, benchmarks, or citations. Use **real user-supplied data** or **verifiable, explicitly cited public data**; record source provenance for every quantitative claim.
- **Draft placeholders:** `[TBD: missing value]` or a visible `ILLUSTRATIVE — DATA NEEDED` marker **MAY** be used in working drafts only, and **MUST** be resolved or removed before final delivery.
- **Teaching examples:** Clearly labeled fictional examples **MAY** be used solely for layout instruction or template demos, and **MUST NOT** enter real presentations as empirical findings.

---

## 2. Accessibility, Canvas & Projection Legibility

*Scope: All text, tables, charts, and diagrams.*

- **Canonical 16:9 canvas & cross-format units:**
  - **PowerPoint / Keynote / Google Slides:** Target `13.333 × 7.5 in` (16:9 widescreen) and specify typography in `pt`.
  - **HTML slides:** Define a fixed base stage (`1920 × 1080 px`) with proportional viewport scaling and use `px` equivalents (at 1920×1080 on 13.333×7.5 in, `1 pt ≈ 2 px` at 144 ppi reference). **MUST NOT** mechanically mix raw `pt` and `px` values across formats.
- **WCAG AA contrast:**
  - Normal text and essential footers **MUST** achieve at least **4.5:1** contrast against their background.
  - Large titles (`≥18pt` regular or `≥14pt` bold on 13.333×7.5 in) and essential graphical marks/axes **MUST** achieve at least **3:1** contrast.
  - Agents **MUST NOT** use low-contrast light grays such as `#9CA3AF` on white (`#FFFFFF`, ~2.5:1) for readable text, axis labels, or footers. Use `#4B5563` or darker on white for secondary text; reserve lighter grays strictly for subtle gridlines or non-essential dividers.
- **Non-color encoding:** Visual hierarchy and data encoding **MUST NOT** rely on color alone. Combine at least two cues (position, size, direct labels, line style, marker shape, or weight) for color-vision-deficient readers and grayscale handouts.
- **Single-threshold font floors (13.333 × 7.5 in canvas):**
  - **Body text:** Recommended `16–18pt` (Live Talk) or `14–16pt` (Pre-Read / Work Report); hard floor **`14pt`**.
  - **Essential method / source footers:** Recommended `12–13pt`; hard floor **`12pt`**.
  - **Non-critical appendix citations only:** Hard floor **`11pt`** (never use `11pt` for method details required to interpret a claim).
- **Cut or split, never shrink:** When content overflows a slide, agents **MUST** tighten copy or split across two slides—**MUST NOT** shrink fonts below the hard floor to force a fit.
- **Geometry floors:** Maintain outer slide margins **`≥0.5 in`**, minimum spacing **`≥0.3 in`** between distinct elements, and **MUST NOT** split a number from its unit across a line break (e.g., keep `48 h`, `10 nM`, `3.4x` together).
- **Render-safe fonts:** Use fonts verified to exist in the target rendering environment (e.g., Arial, Helvetica, Calibri, Inter, Liberation Sans, Noto Sans CJK) so layout metrics stay consistent across platforms.

---

## 3. Density Profiles, Typography & Color Baselines

*Scope: Global deck styling and audience calibration.*

### Dual Density Profiles (Choose Before Building)
1. **Live Talk Profile (Default for scientific talks, seminars, defenses, keynotes):**
   - Preserve **~35–40% open whitespace**; target concise, scannable body copy (~40–60 words max) at `16–18pt`.
   - Put spoken commentary in the **speaker notes** field, never crammed onto the slide.
   - End on a substantive **Conclusions / Takeaways** slide rather than a bare "Thank You" slide.
2. **Pre-Read / Work-Report Profile (Default for technical & business work reports):**
   - Self-contained, denser slides with **~20–30% whitespace** (avoid leaving >35% dead space on data-heavy report pages) and `14–16pt` body copy.
   - Open with an **Executive Summary / Answer-First** slide (pyramid structure). Use SCQA (Situation–Complication–Question–Answer) as an internal structuring tool—**SHOULD NOT** print `Situation / Complication / Resolution` as literal slide headings.

### Typography, Color & Layout Rhythm
- **Typeface:** Use one clean sans-serif typeface throughout (monospace **MAY** be used for code, sequences, paths, and tabular identifiers). Avoid mixing serif and sans-serif unless an established brand template requires it.
- **Default 3-tier type scale (13.333 × 7.5 in):** `26–32pt` assertion title, `18–20pt` sub-header or key callout, `14–18pt` body (plus `12pt` minimum footer when needed).
- **Weight discipline:** Default to Regular (`400`) or Medium (`500`), capping routine emphasis at Semibold (`600`). *Exception:* Bold (`700`) **MAY** be used on titles or where projection distance or company templates require it.
- **Color & semantic tokens:** Default to **~90% neutrals** (`bg-canvas`, `bg-surface`, `border-subtle`, `text-primary`, `text-secondary`) plus **one primary accent** (`accent-primary`). *Exception:* Multi-series scientific plots **MAY** use a colorblind-safe categorical palette (e.g., Okabe–Ito or Paul Tol), and corporate work reports **MAY** follow an established brand template.
- **Layout rhythm:** Agents **SHOULD NOT** repeat the exact same body layout treatment across 3 or more consecutive slides with different content, while keeping title position, footer placement, and outer grid locked across the deck.

---

## 4. Titles, Scientific Evidence & Charts

*Scope: Data, benchmark, method, and business-decision slides.*

- **Assertion titles & Ghost-Deck test:**
  - Content slides **SHOULD** state their single takeaway conclusion as a full sentence in the title (no generic `Results` labels, no `Label:` prefixes).
  - Reading all slide titles in sequence **SHOULD** tell the complete argument (the **ghost-deck test**). Sibling slides in the same section **SHOULD** share a parallel grammatical form.
- **Evidence integrity (where applicable):**
  - Visual simplification **MUST NOT** remove the evidence required to interpret the claim honestly. Where applicable to the claim being made, data and benchmark slides **MUST** retain:
    - Sample size (`n`) or evaluation set size
    - Uncertainty (SD, SEM, 95% CI, IQR, or error bars)
    - Statistical test or decision threshold when claiming significance or superiority
    - Key boundary conditions, negative findings, or limitations
    - Concise method, assay, or dataset provenance in a readable footer (`≥12pt`, ≥4.5:1 contrast)
  - Tighten first-draft filler prose by **~30–50%** without cutting caveats, units, or essential method context.
- **Charts & figures:**
  - Every chart slide **MUST** state a clear `so-what` takeaway.
  - Use **native editable charts** when PowerPoint supports the chart type cleanly (bar, line, scatter). For specialized scientific plots without native equivalents (volcano, violin, Kaplan–Meier, heatmaps, sequence logos), export as **vector (SVG/EMF)** or **≥300 dpi PNG** with concise alt text.
  - Remove chartjunk (no 3D effects, heavy shadows, or redundant gridlines); mute comparators to neutral grays and apply `accent-primary` to the focal series.
  - Prefer direct series labels over detached legends when showing ≤4 series. Label every axis with exact units, use full-scale axes for bounded metrics, and explicitly annotate any truncated or log-scaled axis.

---

## 5. High-Frequency Slide Archetypes

*Scope: Structural defaults for recurring scientific, technical, and work-report slides.*

1. **Executive Summary / Answer-First Slide (Work Reports):**
   - Top recommendation/decision in the title; 3–4 structured supporting pillars below with quantified impact and explicit next gate.
2. **Assertion–Evidence Data Slide (Scientific & Technical Results):**
   - Top: One-sentence conclusion title. Left (~60%): Clean primary figure with units and error bars. Right (~35%): 2–3 compact quantitative callouts plus explicit limitation. Bottom: Method/source footer (`≥12pt`).
3. **Method / Pipeline Architecture Slide:**
   - Clean left-to-right flow (≤5–6 stages) with explicit inputs/outputs; highlight only the novel step in `accent-primary`; avoid nested decorative boxes.
4. **Benchmark / Comparison Table Slide:**
   - Tabular numerals, right-aligned numbers, left-aligned labels, zero vertical gridlines; subtle neutral tint on target row; dataset/split/metric footer.
5. **Decision & Risk-Audit Slide (Technical & Business Work Reports):**
   - Concrete recommendation, strongest alternative considered, quantified failure threshold or base vs. stress case, and clear owners/gates.

---

## 6. Agent Workflow & Mandatory Visual QA

*Scope: Execution loop for AI coding and design agents.*

Agents **MUST NOT** ship draft 1 without verification.

1. **Pre-Build Brief:** Confirm audience, decision/goal, profile (`Live Talk` vs. `Pre-Read / Work Report`), duration (~1.5–2 min/slide for live talks), and delivery format (`PPTX` / `PDF` / `HTML`). For decks >10 slides, confirm the title-only outline before generating slides.
2. **Optional Gated Mode (High-Stakes Decks):** For thesis defenses, grant pitches, and board/executive reviews, pause after (a) outline approval and (b) 1 sample content slide approval before producing the full deck.
3. **Scale-Matched Exploration:**
   - *Routine slide / quick edit:* **1–2** focused drafts.
   - *Master template or key result slide:* **3–5** distinct layout options.
   - *High-stakes flagship deck:* **5–8** visual directions for the master template, then apply consistently.
4. **Stress-Test Edge Cases:** Test layouts against the longest title, long gene/chemical/module names, multi-series legends, and missing values.
5. **Render & Verify (Mandatory Visual QA):**
   - **MUST** render every slide to images (e.g., LibreOffice → PDF → `pdftoppm -r 150` for PPTX, or headless browser screenshots for HTML) and visually inspect every rendered page.
   - Check in order: (1) text overflow/clipping and element overlap, (2) margins (`≥0.5 in`) and gaps (`≥0.3 in`), (3) cross-slide alignment consistency across same-type slides, (4) leftover placeholder grep (`TBD`, `TODO`, `Lorem`, `ILLUSTRATIVE`), and (5) WCAG AA contrast and legibility.
   - After any fix, **re-render and re-inspect** affected slides on a fresh-eye pass.

### Subtraction & QA Prompt (Use After Draft 1)
> Audit this deck against `SLIDES.md`. Run a subtraction and visual QA pass: test the ghost-deck flow (titles only), remove filler copy, eyebrow labels, title underlines, decorative boxes, emojis, and gradients. Render every slide to PNG and inspect for overflow, overlap, margin/gap violations, and leftover placeholders. Verify WCAG AA contrast (no light gray text on white), hard font floors (`≥14pt` body, `≥12pt` essential footers), and confirm all applicable evidence (`n`, uncertainty, limitations, axis units, and method footers) remains intact.

---

## 7. Before / After Examples

> **Note:** The following examples use entirely fictional data solely to demonstrate layout and information hierarchy. They are not empirical claims.

### Example 1 — Experimental Result Slide (Live Talk Profile)

**Before (AI slop):**
- Title: `EXPERIMENTAL RESULTS` (with eyebrow `BREAKTHROUGH PERFORMANCE`, title underline, and purple gradient banner)
- Body: 3 shadowed rounded cards with emojis and prose paragraphs ("Our novel candidate shows remarkable efficacy!")
- Missing: Sample size, variance, statistical test, negative timepoint, and assay context

**After (`SLIDES.md` applied):**
- **Title (`28pt`, Medium, `#111827`):** `Lead siRNA-42 achieved 84% target knockdown at 48 h, with partial rebound by Day 7`
- **Left (60%, flat chart):** Neutral gray bars for Scrambled and siRNA-19; `accent-primary` (`#1D4ED8`) for siRNA-42; error bars = SD; y-axis labeled `Relative mRNA (% of vehicle)`
- **Right (35%, open whitespace):**
  - `84%` — knockdown at 48 h (`p = 0.002` vs. scrambled)
  - `n = 6` — biological replicates per group
  - `Limitation:` Single cell line (HepG2); off-target RNA-seq pending
- **Footer (`12pt`, `#4B5563` on `#FFFFFF`, contrast 7.5:1):** `Assay: RT-qPCR normalized to ACTB; two-sided Mann–Whitney U test; 10 nM lipid transfection.`

### Example 2 — Technical & Business Work-Report Slide (Pre-Read Profile)

**Before (AI slop):**
- Title: `Q3 PIPELINE BENCHMARK` with neon border, 3D bar chart, detached 6-item legend, bolded cells everywhere, traffic-light red/green table, and `#9CA3AF` footnote.

**After (`SLIDES.md` applied):**
- **Title (`26pt`, Semibold, `#111827`):** `Switching to the CPU-only scorer cuts inference cost 68% while matching GPU accuracy`
- **Top-left (60%, clean 4-column table):** Tabular numerals, right-aligned metrics (`AUROC`, `Runtime / 1k seqs`, `Monthly Cost`), zero vertical gridlines, subtle neutral row tint on CPU-only scorer.
- **Top-right (35%, decision audit):**
  - `Recommendation:` Migrate batch scoring in Q4
  - `Strongest alternative:` Keep A100 spot instances (3.1x higher cost, 20% faster peak burst)
  - `Failure threshold:` Revert if P99 latency exceeds 12 min/batch
- **Footer (`12pt`, `#4B5563` on `#FFFFFF`):** `Eval: Held-out human CDS (n = 4,200, 5-fold CV, mean ± SD); 16-core Xeon vs. single A100; non-mammalian genomes untested.`
