---
title: "eval v10.15 URL 12 — Raphire/Win11Debloat (Windows-only, Pass)"
type: source
related:
  - sources/eval-v1015-url-06-devika.md
  - sources/eval-v1015-url-09-jellyfin.md
  - sources/eval-v1015-url-10-newpipe.md
  - sources/eval-v1015-url-18-obsidianui.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | Raphire/Win11Debloat |
| URL | https://github.com/Raphire/Win11Debloat |
| License | MIT |
| Stars / commits / issues | 63,799 stars (observed Nov 27, 2026). Last commit Nov 15, 2026. 27 open issues, 6 open PRs. |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### Verdict: Pass, on platform

Win11Debloat is a lightweight PowerShell utility: one `.ps1` file plus `Run.bat`. It uninstalls pre-installed Windows 10 / 11 bloatware, disables telemetry, and removes Bing, Copilot, Xbox Game Bar, Phone Link, and Brave components. It also applies registry and UI customisations.

The licence is permissive (MIT) and the project is active with 63,799 stars. Neither saves it.

**The workstation is macOS.** The core engineering workstation, the `seo-pulse` launchd pipeline, and every project path in the evaluation run under `/Users/claudiobarone/...`. A Windows registry script cannot execute there. There is no cross-platform surface to extract.

The harness track records no fit and no leverage. Nothing is installed.

### Filing note

This is the largest star count in the batch after Jellyfin, which is why it is filed rather than dropped. Popularity does not cross an operating-system boundary.

### Sibling Pass items

Filed with @sources/eval-v1015-url-06-devika.md, @sources/eval-v1015-url-09-jellyfin.md, @sources/eval-v1015-url-10-newpipe.md, and @sources/eval-v1015-url-18-obsidianui.md.
