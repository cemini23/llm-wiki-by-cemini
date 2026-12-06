---
title: "eval v10.15 URL 10 — TeamNewPipe/NewPipe (GPL-3.0 Android client, Pass)"
type: source
related:
  - sources/eval-v1015-url-06-devika.md
  - sources/eval-v1015-url-09-jellyfin.md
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
| Title | TeamNewPipe/NewPipe |
| URL | https://github.com/TeamNewPipe/NewPipe |
| License | GPL-3.0 (GPL-3.0-or-later). |
| Stars / commits / issues | 41.2k stars, 4.1k forks. Active: last commit 19 hours before evaluation by TobiGr; v0.29.2 release cycle. 1.4k open issues, 58–66 open PRs. |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### Verdict: Pass, on licence

NewPipe is an actively maintained Android streaming frontend for YouTube, Bandcamp, PeerTube, and SoundCloud. It is written in Java / Kotlin, moving toward Jetpack Compose, and runs without Google Play Services. It ships through GitHub Releases and F-Droid because the Play Store prohibits it.

It is a Pass for two independent reasons.

**1. Licence.** NewPipe is GPL-3.0-or-later. This workspace is zero-copyleft for anything vendored. GPL-3.0 is the strongest copyleft in the batch, and the eval marks the gate EXTRACT_ONLY_COPYLEFT. Do not copy source into any Cemini repository.

**2. Subject.** An Android media client overlaps no product, no revenue line, and no workstation harness task.

### One detail worth keeping

The maintainers prohibit generative AI for new features and large PRs. That is a project policy, not a fact about the code. It does not change the verdict.

### Sibling Pass items

Filed with @sources/eval-v1015-url-06-devika.md, @sources/eval-v1015-url-09-jellyfin.md (also copyleft), @sources/eval-v1015-url-12-win11debloat.md, and @sources/eval-v1015-url-18-obsidianui.md.
