---
title: "eval 2026-12-10 Image 1 — macOS Spotlight exclusion for agent worktrees (HARNESS_EXTRACT)"
type: source
related:
  - sources/eval-2026-12-10-url-01-magnitude.md
  - sources/eval-2026-12-10-url-18-jaz.md
  - sources/eval-2026-12-12-r-image-01-spotlight-exclusion.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | X post by Mikael Henriksson (@mhenrixon), 2026-12-08 — exclude `~/Code` from Spotlight |
| Source type | Uploaded image — X post screenshot with benchmark readout |
| URL | X post, 2026-12-08 12:59. 501K views, 5.3K likes |
| License | N/A — a native macOS configuration pattern |
| Stars / commits / issues | N/A |
| Tier | **Context** |
| Harness verdict | **HARNESS_EXTRACT** — zero-footprint runbook |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | read (image text plus independent macOS sources cited by the document) |

## Narrative

The post reports that Spotlight (`mds_stores`) sat at 60–120% CPU while multiple Claude Code agents ran continuously, and fell to 10% after the code directory was excluded from indexing. The specific delta is self-reported; the mechanism is independently corroborated: high-churn agent edits across repos, worktrees, `node_modules`, `build` and `dist` keep the indexer busy.

### What transfers

Zero-footprint, instant rollback, no software:

1. Add `/Users/claudiobarone/Projects` to **System Settings → Spotlight → Search Privacy**.
2. Name ephemeral worktree parents with a `.noindex` suffix, for example `worktrees.noindex`.
3. Optionally run `tmutil addexclusion` for Time Machine on the same paths.

### Corrections that matter

- **Do not** rely on an empty `.metadata_never_index` file. It no longer works reliably on recent macOS.
- **Do not** run `sudo mdutil -a -i off`. It disables Spotlight globally and breaks Finder and Mail search.
- The trade-off is loss of Spotlight/Finder search inside code trees. `rg`, `fd`, Cursor and Claude Code search cover that need.

### Bake-off gate

1. `mdfind -onlyin /Users/claudiobarone/Projects "README.md"` returns empty after the exclusion.
2. During a parallel 3-agent Claude Code run, `mds_stores` stays under 15% CPU and disk reads stay idle.
3. Roll back by removing the privacy entry. Record the before and after CPU figures.

This pairs with the Magnitude pilot: both target the same host headroom during concurrent local or agent workloads.
