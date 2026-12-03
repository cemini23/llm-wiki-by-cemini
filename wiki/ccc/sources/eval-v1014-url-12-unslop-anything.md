---
title: "eval v10.14 URL 12 — erkamyaman/unslop-anything (app UI review skill)"
type: source
related:
  - concepts/agent-skills-taxonomy.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | erkamyaman/unslop-anything |
| Source URL | https://github.com/erkamyaman/unslop-anything |
| Type | GitHub repository — coding-agent skill |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-12-unslop-anything.md` |

## Narrative

### What it is

A JavaScript / Node.js coding-agent skill. Components:

- `SKILL.md`.
- A static UI pattern detector, `scripts/detect.js`.
- Four style presets, including `material-you` and `monochrome`.
- An app-review research pipeline in `research/`, which the author states was built from 5M Apple App Store and Google Play reviews.

Targets Claude Code, Codex, Cursor, OpenCode, Gemini CLI, and Copilot.

Metrics: 2,389 stars (205 forks; v3.4.1, per HeyAsk as of Dec 3, 2026). Last commit Dec 2, 2026. 174 open issues.

License: MIT.

### Revenue lens

- Revenue hypothesis: none. A dev-time UI/UX review skill focused on mobile and web app slop does not ship in the active products and does not beat an existing revenue gap.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: a useful UX-failure checklist idea — verify explicit error and empty states and retry controls, not only visual gradients.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: it is a coding-agent UI review skill capped at Context under Gate #3 (Workstation Harness Freeze). It is less than a month old (started Nov 9, 2026). The author states it is untested in Safari, in Firefox, on physical mobile devices, and with screen readers. It drew mixed community feedback on its visual rewrites. v10.15 does not change the tier.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: untested cross-browser and screen-reader behavior, plus false-positive risk in early v3.x releases.
- [NEEDS VERIFICATION 2026-12-03]: independent verification of the author's 5M-review taxonomy methodology.

### Routing

Cross-wiki routing: CCC wiki primary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.
