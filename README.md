# slide-design-rules

An executable anti-slop design rulebook (`SLIDES.md`) for AI coding and design agents creating **Scientific and Technical Slide Decks**.

## What It Covers

[`SLIDES.md`](./SLIDES.md) provides scoped, constraint-leveled (`MUST` / `SHOULD` / `MAY`) rules specifically for 16:9 presentations:
- **Anti-Slop Bans** — eliminates web-card clutter, gradients, eyebrow labels, emojis, 3D charts, and fabricated data
- **Accessibility & Projection Legibility** — enforces WCAG AA contrast (`≥4.5:1` / `≥3:1`), bans light-gray body text on white, and protects seminar-room readability
- **Scientific & Technical Evidence Integrity** — mandates assertion–evidence titles and preserves sample sizes (`n`), uncertainty, statistical tests, limitations, and method footers
- **High-Frequency Archetypes & Agent Workflow** — concrete layouts for data, pipeline, benchmark, and decision slides, plus a scale-matched workflow, subtraction prompt, and before/after examples

## How to Use with AI Coding and Design Agents

> **Important:** Most AI coding and design agents do **not** automatically load `SLIDES.md`. Reference it from your agent instruction file or your prompt so the agent reads it before generating slides.

### Option 1: Reference in `AGENTS.md` (Codex and multi-agent repos)
```markdown
## Slide Deck Rules
Before creating or modifying any presentation slides (HTML, PPTX, Keynote, or Google Slides), read and follow `SLIDES.md`.
```

### Option 2: Reference in `CLAUDE.md` (Claude Code)
```markdown
## Slide Design
Always read and follow `SLIDES.md` before building or editing slide decks. Run the subtraction pass in `SLIDES.md` before presenting the final deck.
```

### Option 3: Explicit Prompt Invocation (Any agent — Codex, Gemini, Claude, etc.)
```text
Read SLIDES.md first and follow all MUST/SHOULD rules for this deck. Build the slides using the real data below, preserve all required evidence (n, uncertainty, limitations, methods), and run the subtraction pass from SLIDES.md before finalizing.
```

## Files

- [`SLIDES.md`](./SLIDES.md) — Complete slide rulebook, archetypes, workflow, subtraction prompt, and before/after examples
- [`README.md`](./README.md) — Usage guide and agent integration snippets
