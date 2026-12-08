---
title: "eval 2026-12-08 URL 19 — weavon/weavon (re-evaluation, still Watch)"
type: source
related:
  - sources/eval-v1015-url-08-weavon.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | weavon/weavon |
| Source type | URL — GitHub repository, re-evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/weavon/weavon |
| License | Apache-2.0, per this document. The 2026-12-06 page records dual MIT OR Apache-2.0 |
| Stars / commits / issues | 4 stars in the GitHub org snapshot, 0 open issues. v0.2.0, updated 16 hours before the evaluation. The 2026-12-06 page records 714 stars after a Show HN post |
| Tier | **Watch** |
| Harness verdict | **HARNESS_WATCH** — no brief |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document; the full method is on the earlier page) |

## Narrative

### This is a status update, not a new evaluation

`@sources/eval-v1015-url-08-weavon.md` holds the full method, the benchmark claims, and the bake-off design. Read that page first. This page records only what changed on 2026-12-08.

### What the 2026-12-08 document says

- Safe-Rust drop-in replacement for Pandoc 3.13. Version v0.2.0. One 9.3 MB binary with no Python, Node, or LaTeX dependency.
- Author claims: 99.93% Pandoc compatibility, 15 to 50x faster execution, native Markdown-to-PDF without TeX, and a `weavon-lint` pre-commit hook. These are **author claims**, not independent measurements. `[NEEDS VERIFICATION 2026-12-08]`
- Install paths: Homebrew, Cargo, Scoop, Docker, GitHub Actions.
- Tier Watch, HARNESS_WATCH. The verdict is unchanged.

### The star-count discrepancy

| Source | Stars | Date |
|---|---|---|
| 2026-12-06 page | 714 | 2026-12-06 |
| 2026-12-08 document | 4 | 2026-12-08 |

A count cannot drop from 714 to 4 in two days. One of the two readings is wrong. The 2026-12-06 page attributes the surge to a Dec 4 Show HN post with 334 points. The 2026-12-08 document reads a GitHub **org snapshot**, which may show a different repository than `weavon/weavon`. `[NEEDS VERIFICATION 2026-12-08]` Read the star count on the repository page before the next evaluation.

This matters for the gate. The 2026-12-06 unblock condition was v0.3 or later plus a rendering bake-off. At 4 stars the maturity signal is weaker than at 714. At 714 the signal is strong enough for a pilot. One check settles it.

### Unchanged unblock gate

1. Version v0.3 or later.
2. Bake-off on three inputs: Italian accented UTF-8 records (Atto dossiers), complex Markdown tables (Atlas101 `/index.md`), and `weavon-lint` false-positive rate across the wikis.
3. Independent benchmark coverage in `docs/BENCHMARKS.md`.

### What stays useful

The Apache-2.0 (or dual) licence and the small binary remain the reason to keep watching. A zero-LaTeX Markdown-to-PDF path with no copyleft is a real gap for Atto concierge dossiers and Atlas101 printable study guides.
