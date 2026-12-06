---
title: "hrydgard/ppsspp — PlayStation Portable emulator (Pass, Dead End)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | hrydgard/ppsspp |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki GitHub Repo Evaluation (batch 2026-12-06) |
| URL | https://github.com/hrydgard/ppsspp |
| License | GPL-2.0-or-later |
| Stars / commits / issues | 15.1k stars (2.8k forks); last commit NOT FOUND, but v1.22 triage is within 1–4 days of the Dec 2026 snapshot; issue numbers reach #23274 |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

PPSSPP is a mature high-level emulator (HLE) for the PlayStation Portable. It is written in C and C++. It renders with Vulkan, OpenGL, D3D11, or Metal. It ships JIT compilers, RetroAchievements support, and VR support. It runs on Android, Windows, macOS, Linux, and iOS.

The evaluation grades the item Pass. Game-Time is a browser and TypeScript strategy simulation, so a C++ console emulator has no technical or commercial overlap. The GPL-2.0-or-later licence also triggers Gate #4 and the Game-Time hard ban on copyleft production dependencies. The licence gate returns `EXTRACT_ONLY_COPYLEFT`, but the evaluation finds no pattern worth extraction.

## Dead Ends

Do not retry PPSSPP as a dependency or as an extraction source. Do not re-open the copyleft question for it; the ban is a hard rule for Game-Time. A PSP game is usable only as play research, never as shipped code.
