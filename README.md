# slide-design-rules

An executable anti-slop rulebook (`SLIDES.md`) for AI coding and design agents building **scientific, technical, and work-report slide decks**.

## What It Covers

[`SLIDES.md`](./SLIDES.md) defines scoped, constraint-leveled (`MUST` / `SHOULD` / `MAY`) rules for 16:9 presentations:
- **Talk vs. Report profiles** (agent selects before building): **Talk** for live presentations (~35–45% whitespace, ~40 words target, 60-word hard cap or ~60–100 CJK chars, `18–20pt` body, assertion–evidence flow, Conclusions slide, narrative in speaker notes). **Report** for pre-reads and work reports (~20–30% whitespace, denser self-contained slides, `14–16pt` body, answer-first Executive Summary, and a Decision & Risk Audit for Report decks that request a decision, prioritize actions, or evaluate execution risk). Hard body floor is `14pt` in both. If unspecified, the agent infers the profile and states it in the pre-build brief.
- **White-canvas, single-accent baseline:** `#FFFFFF` canvas, ~90% neutral grays, one `accent-primary`, with default token hex values. Dark or neon-on-dark themes only on explicit request or brand-template need. Exceptions: colorblind-safe categorical palettes (Okabe–Ito, Paul Tol) for multi-series plots, sequential or diverging palettes (Viridis, Cividis) for continuous encodings such as heatmaps, and corporate brand templates for business reports.
- **Native editable PPTX by default** (`pptxgenjs` or `python-pptx`); single-file `1920 × 1080 px` HTML for live code, demos, or browser delivery; image-only PPTX is banned unless requested.
- **Typography by format:** PPTX uses Regular body and sparing Bold; HTML uses `400` body and `500`/`600` emphasis. Fonts are verified in the renderer (e.g., `fc-list`), preferring `Liberation Sans`, `Carlito`, `Inter`, `Noto Sans CJK` on Linux or LibreOffice.
- **Anti-slop bans and data provenance:** no decorative gradients, eyebrow labels, title underlines, emojis, 3D charts, or fabricated data; clean directional arrows are expected in flowcharts and pipeline diagrams (and scientific notation such as `A → B` is allowed), while lazy arrow shorthand in running prose is banned; middle dots are discouraged only in body prose; `[TBD]` is draft-only; fictional examples are for layout teaching only.
- **Legibility and geometry:** WCAG AA contrast (`≥4.5:1` / `≥3:1`), font floors (`≥14pt` body, `≥12pt` essential footers and chart text, `11pt` appendix-only), titles of at most 2 lines, cut or split instead of shrinking, `≥0.5 in` margins and `≥0.3 in` gaps (HTML `≥72 px` / `≥44 px`).
- **Evidence, charts, tables, and slide types:** ghost-deck title test, conditional evidence integrity (where applicable), native charts only when they preserve all required scientific encodings, otherwise vector or ≥300 dpi plots from code, table density caps and cell font floors, cover and section-divider rules, and consistent slide numbers.
- **Workflow and QA:** 5 archetypes, streamlined workflow with optional 2-Gate Mode for high-stakes decks, and mandatory render-and-inspect visual QA, with mandatory disclosure if rendering or inspection is unavailable (never claim visual verification when skipped).

**Design basis:** synthesized from widely used open-source PPTX, HTML, academic, and consulting-style agent skills for slide generation, informed by their common practices, with disagreements resolved into explicit, opinionated defaults.

## Installation & Usage with AI Coding and Design Agents

> **Important:** Most AI coding and design agents do **not** automatically load `SLIDES.md`. Copy `SLIDES.md` into your project (or add this repository as a git submodule), then reference its actual path from `AGENTS.md`, `CLAUDE.md`, or your prompt.

### Step 1: Add `SLIDES.md` to Your Project
```bash
# Option A: Copy directly into your repo
curl -fsSL https://raw.githubusercontent.com/LyuWeiBio/slide-design-rules/main/SLIDES.md -o SLIDES.md

# Option B: Add as a git submodule
git submodule add https://github.com/LyuWeiBio/slide-design-rules.git docs/slide-design-rules
```

### Step 2: Reference It for Your Agent

**In `AGENTS.md` (Codex and multi-agent repos):**
```markdown
## Slide Deck Rules
Before creating or modifying any presentation slides (PPTX, Keynote, Google Slides, or HTML), read and follow `SLIDES.md` (adjust path if placed in a subfolder). Choose the Talk or Report profile first and state it in your pre-build brief.
```

**In `CLAUDE.md` (Claude Code):**
```markdown
## Slide Design
Always read and follow `SLIDES.md` before building or editing slide decks. Render slides to images and run the subtraction and visual QA pass in `SLIDES.md` before presenting the final deck.
```

**In an explicit prompt (any AI coding or design agent):**
```text
Read SLIDES.md first and follow all MUST/SHOULD rules for this deck. Use the [Talk / Report] profile, preserve all applicable evidence and source citations, and run the render-and-verify QA pass from SLIDES.md before finalizing.
```

## Files

- [`SLIDES.md`](./SLIDES.md): Complete slide rulebook (profile selector, visual baseline, legibility floors, archetypes, delivery format, QA workflow, examples)
- [`README.md`](./README.md): Installation and agent integration guide
- [`LICENSE`](./LICENSE): Creative Commons Attribution 4.0 International (CC BY 4.0)

## License

This repository is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](./LICENSE). You are free to copy, adapt, and reuse these rules with attribution.
