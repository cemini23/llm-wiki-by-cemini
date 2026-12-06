---
title: "eval v10.15 URL 9 — jellyfin/jellyfin (GPL-2.0 media server, Pass on licence)"
type: source
related:
  - sources/eval-v1015-url-06-devika.md
  - sources/eval-v1015-url-10-newpipe.md
  - sources/eval-v1015-url-12-win11debloat.md
  - sources/eval-v1015-url-18-obsidianui.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | jellyfin/jellyfin |
| URL | https://github.com/jellyfin/jellyfin |
| License | GPL-2.0. The website documentation is separately licensed CC BY-ND 4.0. |
| Stars / commits / issues | 59,801 stars (runonprem.com, Nov 2026). Last commit Nov 26, 2026; latest release v12.4 on Oct 26, 2026. 447 open issues in an Aug GitHub snapshot, 954 (runonprem.com, Nov 2026); 339 open PRs. |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### Verdict: Pass, on licence

Jellyfin is an active, healthy project: a C# / .NET free-software media server backend and API for self-hosted films, series, music, and live TV. The official Docker image is 751 MB compressed for amd64 and arm64. It has 59,801 stars and a current release.

It is a Pass for two independent reasons.

**1. Licence.** Jellyfin is GPL-2.0. This workspace is zero-copyleft for anything vendored. GPL-2.0 blocks product integration outright, and the eval marks the gate EXTRACT_ONLY_COPYLEFT. Do not copy source into any Cemini repository.

**2. Subject.** A consumer media server is unrelated to every shipped product stack and to workstation engineering work. There is no gap it beats.

The harness track records no fit, no leverage, and no bloat delta. Nothing is installed.

### Filing note

The page exists to record the licence verdict with the star count, so a later batch does not re-open it as a candidate.

### Sibling Pass items

Filed with @sources/eval-v1015-url-06-devika.md, @sources/eval-v1015-url-10-newpipe.md (also copyleft), @sources/eval-v1015-url-12-win11debloat.md, and @sources/eval-v1015-url-18-obsidianui.md.
