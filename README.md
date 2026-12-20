# slide-design-rules

An executable anti-slop design rulebook (`SLIDES.md`) for AI coding and design agents creating **Scientific, Technical, and Work-Report Slide Decks**.

## What It Covers

[`SLIDES.md`](./SLIDES.md) defines scoped, constraint-leveled (`MUST` / `SHOULD` / `MAY`) rules specifically for 16:9 presentations:
- **Anti-Slop Bans & Data Provenance** — eliminates web-card clutter, gradients, eyebrow labels, title underlines, emojis, 3D charts, and fabricated data; separates draft `[TBD]` markers and teaching examples from final evidence
- **Accessibility, Canvas & Projection Legibility** — defines canonical 16:9 canvas units (`13.333 × 7.5 in` in `pt` vs. `1920 × 1080 px` scaled HTML), enforces WCAG AA contrast (`≥4.5:1` / `≥3:1`), and sets single-threshold font and geometry floors (`≥14pt` body, `≥12pt` essential footers, cut-or-split over shrinking)
- **Dual Density Profiles** — separates **Live Talk** (sparse, high whitespace, conclusions ending) from **Pre-Read / Work Report** (denser, answer-first executive summary, decision audit)
- **Evidence Integrity, Archetypes & Mandatory Visual QA** — ghost-deck title tests, conditional scientific evidence protection (`where applicable`), native vs. ≥300 dpi scientific chart rules, 5 slide archetypes, and mandatory render-and-inspect visual QA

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
Before creating or modifying any presentation slides (PPTX, Keynote, Google Slides, or HTML), read and follow `SLIDES.md` (adjust path if placed in a subfolder).
```

**In `CLAUDE.md` (Claude Code):**
```markdown
## Slide Design
Always read and follow `SLIDES.md` before building or editing slide decks. Render slides to images and run the subtraction and visual QA pass in `SLIDES.md` before presenting the final deck.
```

**In an explicit prompt (any AI coding or design agent — Codex, Gemini, Claude, etc.):**
```text
Read SLIDES.md first and follow all MUST/SHOULD rules for this deck. Use the [Live Talk / Pre-Read Work Report] profile, preserve all applicable evidence and source citations, and run the render-and-verify QA pass from SLIDES.md before finalizing.
```

## Files

- [`SLIDES.md`](./SLIDES.md) — Complete slide rulebook, dual density profiles, archetypes, mandatory visual QA workflow, and before/after examples
- [`README.md`](./README.md) — Installation and agent integration guide
- [`LICENSE`](./LICENSE) — Creative Commons Attribution 4.0 International (CC BY 4.0)

## License

This repository is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](./LICENSE). You are free to copy, adapt, and reuse these rules with attribution.
