---
title: "eval 2026-12-12 second batch URL 14 — henmedia/layerling (browser CAD for printing, Context)"
type: source
related:
  - sources/eval-2026-12-08-url-09-layerling.md
  - sources/eval-2026-12-12-r-url-10-sand3d.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | henmedia/layerling |
| Source type | URL — GitHub repository. Section "URL 14" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/henmedia/layerling |
| License | **AGPL-3.0-only** — stated in `.github/CONTRIBUTING.md` |
| Stars / commits / issues | Stars NOT FOUND. Very active: maintainer discussions within hours of the snapshot. v1.129.0 about one month earlier |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A browser-based, local-first 3D CAD editor for 3D printing. It runs on `127.0.0.1:3000` with no account. It provides solid modelling, boolean subtraction, fillets, snapping, hinges, threaded lids, Gridfinity bins and dividers, clearance checks and STL-to-CAD editing.

### Verdict

**Tier: Context. Harness: NONE.** It is a good manual tool and a bad dependency. AGPL-3.0-only blocks commercial embedding, so it can be used by hand and never vendored.

It is the GUI counterpart to sand3d: use Layerling when a mouse beats a script, and sand3d when a script beats a mouse.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` Star count and release stability, if it is ever adopted locally for storage-box printing.
