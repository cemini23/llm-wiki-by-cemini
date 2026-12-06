---
title: "eval v10.15 URL 6 — RinDig/icm-architect (folders as agent architecture)"
type: source
related:
  - concepts/icm-folder-architecture.md
  - concepts/agent-skills-progressive-disclosure.md
  - briefs/workstation-harness-queue.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|------|
| Source type | URL — GitHub repository |
| Title | RinDig/icm-architect |
| URL | https://github.com/RinDig/icm-architect |
| License | MIT |
| Stars / commits / issues | 7.2k stars, 632 forks. Last commit 2026-10-24 per a third-party index; GitHub shows PR #15 as 2 months old. 938 open issues. |
| Tier | Context |
| Harness verdict | HARNESS_EXTRACT |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

An agent skill (`SKILL.md`, `references/`, `assets/templates/`) plus optional zero-dependency Python 3 standard-library scripts in `_tools/`. It implements Interpretable Context Methodology: **folder structure as agent architecture**.

It does two jobs:

- scaffold a new workspace
- audit or migrate an existing folder tree into three primitives

### The three primitives

1. **Sequence folders** — numbered stage folders. Each stage holds its contract.
2. **Shelf folders** — uniform templates.
3. **Catalog files** — thin pointer-only `AGENTS.md`. The catalog names files. It does not hold their content.

It also classifies each file as catalog, contract, factory, product, or dead. It validates links, input paths, quote-to-source fidelity, and a memoryless "walk test" (a fresh agent must orient from the folders alone).

### Why it cleared Track B

The evaluation records all four Gate #3 criteria:

- measurable cross-project context scoping
- deterministic link and quote validation
- plain Markdown plus standard-library Python
- **zero runtime footprint** when used as a convention plus a stateless checker

The bloat delta is zero-footprint: no daemon, no MCP, no always-on hook.

A Reddit post cited on Trendshift claims monthly token bills fell from about 400. `[TENTATIVE]` The number is unverified.

### Phase-0 result — 2026-12-06, PASS

| Check | Result |
|---|---|
| LICENSE file | **MIT confirmed** via the GitHub API licence field |
| Dependencies | **None at root.** `scripts/links.py` imports only `json`, `os`, `re`, `sys`, `urllib.parse`, `pathlib`. `scripts/quotes.py` imports only `bisect`, `re`, `sys`, `pathlib`. Both read directly |
| Local-first | Stateless; `urllib.parse` is string parsing, not a network call. No account, no telemetry |
| ISDOW commercial drift | **None.** No SaaS layer, no billing loop anywhere in the repository |
| Parallel implementation | Nothing in this workspace covers folder-contract conventions or link/quote validation |

Maturity: 7,201 stars, last push 2026-10-24.

Still to check before copying, and only this:

- the exact validation logic in `scripts/` for the target repository's link and quote shapes — **verified 2026-12-06.** `links.py` (164 lines) checks Markdown links, `consumes:`/`produces:` frontmatter paths, `AGENTS.md` import lines and backticked `Inputs` paths. `quotes.py` (235 lines) checks `"text" (key position)` against timed, paged and plain sources, refuses a cut that drops a negation, and enforces a keep-out list. Both are standard library only. The merged checker is `tools/icm_check.py`; the result is in @briefs/workstation-harness-queue.md.

### Risks

One primary human author, with AI agent co-authors (`claude`, `cursoragent`). The method over-structures trivial one-prompt tasks, so restrict it to repeatable multi-step repositories.

Routing: Track A is wiki-only. Track B sends it to the workstation-harness rollup. Cross-wiki candidates are the OSINT wiki (vault indexing and quote verification) and the SEO wiki (cartridge curation). This ingest writes only in `wiki/ccc/`.
