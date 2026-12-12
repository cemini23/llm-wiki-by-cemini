---
title: "eval 2026-12-12 second batch Image 1 — macOS Spotlight exclusion for agent trees (HARNESS_EXTRACT)"
type: source
related:
  - sources/eval-2026-12-10-image-01-spotlight-exclusion.md
  - sources/eval-2026-12-12-r-url-01-magnitude.md
updated: 2026-12-12
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | X post by Mikael Henriksson (@mhenrixon), 2026-12-08 — exclude the code tree from Spotlight |
| Source type | Uploaded image — X post screenshot with a benchmark readout. Section "Image 1" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | X post, 2026-12-08 12:59. 501K views, 5.3K likes, 8.7K bookmarks |
| License | N/A — a native macOS configuration pattern, not code |
| Stars / commits / issues | N/A |
| Tier | **Context** |
| Harness verdict | **HARNESS_EXTRACT** — zero footprint, no code |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | read (image text plus the independent macOS sources the document cites) |

## Narrative

### The claim

The post reports that `mds_stores` held 60–120% CPU while several Claude Code agents ran continuously, and fell to 10% after the code directory was excluded from indexing. That specific delta is one user's self-report. The mechanism is independently corroborated: constant agent edits across repositories, worktrees, `node_modules`, `build` and `dist` keep the indexer busy.

### The correct method

1. Add `/Users/claudiobarone/Projects` in **System Settings → Spotlight → Search Privacy**.
2. Give ephemeral worktree parents a `.noindex` suffix, for example `worktrees.noindex`.
3. Optionally run `tmutil addexclusion` on the same paths for Time Machine.

### The two things not to do

- **Do not** place an empty `.metadata_never_index` file in the folder. It is deprecated and no longer works reliably on recent macOS.
- **Do not** run `sudo mdutil -a -i off`. It disables Spotlight for the whole machine and breaks Finder and Mail search.

### Trade-off and bake-off gate

The cost is loss of Spotlight and Finder search inside the code trees. `rg`, `fd`, Cursor and Claude Code search cover that need.

Gate: `mdfind -onlyin /Users/claudiobarone/Projects "README.md"` must return empty. During a parallel three-agent run, `mds_stores` must stay under 15% CPU and disk reads must stay idle. Rollback is removal of the privacy entry.

This is a technique, not a repository. It pairs with the Magnitude pilot: both free CPU and NVMe bandwidth on the same host during concurrent agent sessions.
