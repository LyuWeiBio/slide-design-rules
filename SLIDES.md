# SLIDES.md

An executable anti-slop design rulebook for AI coding and design agents creating **Scientific and Technical Slide Decks** (16:9 HTML, PowerPoint, Keynote, or Google Slides).

**Core stance:** Reject templated slideware, web-card clutter, meaningless decoration, prose walls, and fabricated numbers. Every slide must communicate one clear technical or scientific claim backed by legible, verifiable evidence.

**Constraint levels:**
- **MUST / MUST NOT**: Non-negotiable requirement unless the user explicitly overrides it.
- **SHOULD / SHOULD NOT**: Default baseline; deviate only when an explicit exception applies.
- **MAY**: Optional refinement when it improves clarity.

**Overarching exception rule:** Numeric defaults prevent overcrowding, not rigid quotas. Agents **MUST NOT** sacrifice scientific rigor, data integrity, brand requirements, or room legibility to satisfy a numeric target.

---

## 1. Anti-Slop Bans

*Scope: All slides in the deck.*

- Agents **MUST NOT** use generic AI slide clichés unless explicitly requested: purple/neon gradients, glowing accents, glassmorphism boxes, decorative 3-column feature cards, stock clipart, or emojis as bullet/icon replacements.
- Agents **MUST NOT** add decorative text clutter: uppercase eyebrow labels above titles (e.g., `KEY INSIGHT`, `OUR SOLUTION`), redundant section dividers, middle dots (`·`) as decorative separators, or arrow symbols (`→`) in running prose.
- Agents **MUST NOT** treat slides like web dashboards: avoid nested rounded boxes inside boxes, heavy drop shadows, pill-tag spam, and fake KPI widgets.
- Agents **MUST NOT** fabricate data, sample sizes, p-values, benchmarks, or citations. Use real user-supplied data or mark missing values explicitly as `[TBD: missing value]`.

---

## 2. Accessibility & Projection Legibility

*Scope: All text, tables, charts, and diagrams.*

- Normal slide text and footnotes **MUST** achieve at least **WCAG AA 4.5:1** contrast against the slide background.
- Large titles (`≥18pt` regular or `≥14pt` bold), axis lines, and essential graphical marks **MUST** achieve at least **3:1** contrast.
- Agents **MUST NOT** use low-contrast light grays such as `#9CA3AF` on white (`#FFFFFF`, ~2.5:1) for readable text, axis labels, or footnotes. Use `#4B5563` or darker on white for secondary text; reserve lighter grays strictly for subtle gridlines or non-essential borders.
- Visual hierarchy and data encoding **MUST NOT** rely on color alone. Pair color with position, size, direct labels, line styles, or markers so slides remain readable for color-vision-deficient audiences and grayscale handouts.
- Body text **SHOULD** stay `≥14pt` and chart/axis/footnote text **SHOULD** stay `≥11–12pt` so content remains legible from the back of a seminar room.

---

## 3. Typography, Color & Layout Baselines

*Scope: Global deck styling and slide geometry (16:9).*

- **Typeface:** Decks **SHOULD** use one clean sans-serif typeface throughout (monospace **MAY** be used for code, sequences, file paths, and identifiers). Avoid mixing serif and sans-serif unless an established institutional/brand template requires it.
- **Default 3-tier type scale:**
  - `28–32pt`: Assertion title
  - `18–20pt`: Sub-header, figure title, or key metric callout
  - `14–16pt`: Body points, labels, and annotations
  - *Exception:* Add an `11–12pt` fourth tier strictly for method/citation footers or dense table captions (keeping contrast ≥4.5:1).
- **Weight discipline:** Default to Regular (`400`) or Medium (`500`), capping routine emphasis at Semibold (`600`). *Exception:* Bold (`700`) **MAY** be used sparingly where projection distance or small-size legibility requires it.
- **Color baseline:** Default to **~90% neutrals** (clean white or off-white canvas, `#111827` primary text, `#4B5563` secondary text, light neutral borders) plus **one primary accent color** to spotlight the focal data series or takeaway. *Exception:* Multi-series scientific plots **MAY** use a restrained, colorblind-safe categorical palette (e.g., Okabe–Ito or Paul Tol), and institutional decks **MAY** follow established brand colors.
- **Whitespace baseline:** Slides **SHOULD** retain **~35–40% open whitespace** and consistent outer margins across every slide. Split overloaded slides into two rather than shrinking fonts. *Exception:* Dense reference tables, benchmark matrices, or backup/appendix slides **MAY** use tighter density if visual grouping and alignment remain scannable.

---

## 4. Scientific & Technical Evidence Integrity

*Scope: Data, benchmark, method, and conclusion slides.*

- **Assertion–Evidence titles:** Content slides **SHOULD** state the single takeaway conclusion in the title (e.g., "Model B cut inference latency by 41% with no drop in F1 across 5 test folds") rather than a generic topic label like "Results" or "Benchmarks".
- **Mandatory evidence elements:** Visual simplification **MUST NOT** strip scientific rigor. Result and benchmark slides **MUST** retain:
  - Sample size (`n`) or evaluation set size
  - Uncertainty (SD, SEM, 95% CI, IQR, or error bars)
  - Statistical test or decision threshold whenever claiming significance or superiority
  - Key boundary conditions, negative findings, or limitations
  - Concise method/assay/dataset context in a readable footer (`≥11–12pt`, ≥4.5:1 contrast)
- **Copy discipline:** Tighten first-draft bullet prose by **~30–50%** to eliminate filler and hedging, and avoid full prose paragraphs on slides. *Exception:* **MUST NOT** delete caveats, boundary conditions, units, or method details required to interpret the claim honestly.
- **Charts & figures:**
  - Plots **MUST NOT** use 3D effects, heavy drop shadows, or ornamental borders.
  - Mute comparator/baseline series to neutral grays and apply the primary accent color only to the target series.
  - Prefer direct labels on lines/bars over detached legends when showing ≤4 series.
  - Label every axis with exact units; explicitly annotate any truncated or log-scaled axis.

---

## 5. High-Frequency Slide Archetypes

*Scope: Structural defaults for recurring scientific and technical slides.*

1. **Assertion–Evidence Data Slide (Default for results):**
   - Top: One-line conclusion title (`28–32pt`).
   - Left (~60%): Clean, flat primary figure with units and error bars.
   - Right (~35%): 2–3 compact quantitative callouts (value + short label) and one explicit limitation/caveat.
   - Bottom: Compact method/assay/source footer (`11–12pt`).
2. **Method / Pipeline Architecture Slide:**
   - Clean left-to-right or top-to-bottom flow with ≤5–6 logical stages.
   - Show concrete inputs, transformations, and outputs; avoid nested decorative boxes.
   - Highlight the novel step in the primary accent color; keep standard steps neutral.
3. **Benchmark / Comparison Table Slide:**
   - Use tabular numerals, right-aligned numbers, and left-aligned text; remove vertical gridlines.
   - Highlight the target method row with a subtle neutral tint rather than heavy borders or bold-spam.
   - State dataset, split, and metric definition in the footer.
4. **Decision / Risks / Next-Steps Slide:**
   - Group into concrete options, quantified tradeoffs, and explicit go/no-go gates or owners.
   - Keep each item to one scannable line with no motivational filler.

---

## 6. Agent Workflow

*Scope: Execution loop for AI coding and design agents.*

Agents **MUST NOT** ship the first draft unchanged. Match exploration depth to deck importance:

1. **Outline the Narrative Arc:** Draft the sequence of assertion titles and verify every claim has real backing evidence before styling any slide.
2. **Scale-Matched Exploration:**
   - *Routine slide / quick edit:* **1–2** focused drafts.
   - *Core master template or key result slide:* **3–5** structurally distinct layouts.
   - *High-stakes keynote / grant / executive deck:* **5–8** visual directions for the master template, then apply consistently across all slides.
3. **Consolidate & Standardize:** Lock the winning master grid, type scale, palette, and footer format across the full deck.
4. **Two Refinement Passes:**
   - **Pass 1 — Subtraction:** Cut filler copy, delete eyebrow labels, decorative boxes, redundant legends, and visual noise while verifying no required evidence (`n`, uncertainty, limitations, methods) was removed.
   - **Pass 2 — Projection & Rigor Audit:** Check WCAG AA contrast (`≥4.5:1` / `≥3:1`), non-color encodings, room legibility (`≥14pt` body, `≥11–12pt` footer), axis units, alignment consistency, and whitespace balance.

### Subtraction-Pass Prompt (Use After Draft 1)
> Audit this slide deck against `SLIDES.md`. Run a subtraction-only pass: replace generic topic titles with assertion titles, remove filler prose, eyebrow labels, decorative cards/boxes, emojis, and gradients. Verify WCAG AA contrast (no light gray text on white), confirm non-color hierarchy and readable projection sizes, and ensure every data slide preserves sample size (`n`), uncertainty, limitations, axis units, and method footers. Do not add decorative widgets.

---

## 7. Before / After Examples

### Example 1 — Experimental Result Slide (Biology / Wet-Lab)

**Before (AI slop):**
- Title: `EXPERIMENTAL RESULTS` (with eyebrow `BREAKTHROUGH PERFORMANCE` and purple gradient banner)
- Body: 3 shadowed rounded cards with emojis and prose paragraphs ("Our novel candidate shows remarkable efficacy!")
- Missing: Sample size, error bars, statistical test, negative timepoint, and assay method

**After (`SLIDES.md` applied):**
- **Title (`30pt`, Medium, `#111827`):** `Lead siRNA-42 achieved 84% target knockdown at 48 h, with partial rebound by Day 7`
- **Left (60%, flat plot):** Neutral gray bars for Scrambled and siRNA-19; accent (`#1D4ED8`) for siRNA-42; error bars = SD; y-axis labeled `Relative mRNA (% of vehicle)`
- **Right (35%, open spacing):**
  - `84%` / `knockdown at 48 h (p = 0.002 vs. scrambled)`
  - `n = 6` / `biological replicates per group`
  - `Limitation:` `Single cell line (HepG2); off-target RNA-seq pending`
- **Footer (`12pt`, `#4B5563` on `#FFFFFF`, contrast 7.5:1):** `Assay: RT-qPCR normalized to ACTB; two-sided Mann–Whitney U test; 10 nM lipid transfection.`

### Example 2 — Technical Benchmark Slide (ML / Bioinformatics Pipeline)

**Before (AI slop):**
- Title: `MODEL BENCHMARK` with neon accent border, 3D bar chart, detached 6-item legend, bolded cells everywhere, and `#9CA3AF` footnote.

**After (`SLIDES.md` applied):**
- **Title (`30pt`, Medium, `#111827`):** `CPU-only scorer matched GPU baseline accuracy while cutting runtime 3.4x`
- **Main area (clean 4-column table + inline horizontal bar):** Tabular numerals, right-aligned metrics (`AUROC`, `Runtime / 1k seqs`, `Peak RAM`), subtle neutral tint on target row, direct labels, zero vertical gridlines.
- **Right callout (compact):** `Limitation: Evaluated on held-out human CDS (n = 4,200); non-mammalian genomes untested.`
- **Footer (`12pt`, `#4B5563` on `#FFFFFF`):** `Hardware: 16-core Xeon CPU vs. single A100 GPU; 5-fold stratified CV (mean ± SD).`
