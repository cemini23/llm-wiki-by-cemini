---
title: "eval 2026-12-08 URL 9 — henmedia/layerling (AGPL-3.0 browser 3D CAD, Context)"
type: source
related:
  - concepts/novice-cad-workflows.md
  - concepts/ai-design-tools.md
  - sources/eval-2026-12-10-url-10-sand3d.md
  - sources/eval-2026-12-12-r-url-14-layerling.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | henmedia/layerling |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/henmedia/layerling |
| License | **AGPL-3.0**. Copyleft |
| Stars / commits / issues | Stars NOT FOUND. Active 2026-12-03 at v1.184.0 (OurLocalHost and ReleaseMonitor, third-party) |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it is

A self-hostable, browser-based 3D CAD application built for 3D printing. It ships as a Docker container: `ghcr.io/henmedia/layerling:latest`, port 3000.

Features stated in the document:

- STL mesh import
- Cell and layout webbing
- Printer profiles, including Bambu Lab (a P3C profile is discussed in repository activity)

The version moves fast: v1.184.0, active 2026-12-03. That is a high build number for a young project, and it indicates frequent releases.

### The copyleft finding

**AGPL-3.0.** This is recorded plainly. It blocks embedding or hosting a modified version inside a commercial service. Local personal use with exported STL files carries no distribution taint. No code enters a product.

### Why Context, and why this wiki only

The tool is a CAD front end. The 3d-printing wiki is its only home. It solves no software gap in any Cemini project:

- `Projects/collectibles` has software gaps in OCR, match gating, and pricing. It does not have a CAD gap.
- Simple jigs and mounts are already covered by desktop CAD tools.
- The one indirect use is a hardware workflow: modelling a card-scanning rig, a camera mount, or a slab-sorting tray. That is a design-a-part-once task, not a pipeline dependency.

### Where it sits among the alternatives

The wiki already covers novice CAD paths in `@concepts/novice-cad-workflows.md` (Tinkercad first, then a slicer, then a real CAD tool) and generative 3D in `@concepts/ai-design-tools.md` (text-to-3D for decorative output). Layerling is a third option: a browser CAD that runs on your own machine with no account and no cloud upload. That last property is the reason to name it at all.

Compare with a cloud browser CAD: the local Docker container keeps the model on the workstation. For a physical product pattern that is not yet public, that matters.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Confirm the star count and the Apple Silicon (arm64) Docker image support before a local spin-up.
- `[OPEN QUESTION 2026-12-08]` Does a v1.184.0 build number imply a stable tool or a churn-heavy one? Check the release list before a download.

### Re-evaluated — 2026-12-10

Batch 2026-12-10, item 14. Licence still **AGPL-3.0-only**, now confirmed in `.github/CONTRIBUTING.md`. Stars still NOT FOUND. Verdict unchanged: Context, Harness NONE.

**Gate #7 metric discrepancy.** This page records v1.184.0 active on 2026-12-03 from third-party trackers. The new document reports v1.129.0 about one month before the snapshot. The two build numbers conflict and neither was verified at source. Do not anchor a maturity claim on either. `[NEEDS VERIFICATION 2026-12-10]`
