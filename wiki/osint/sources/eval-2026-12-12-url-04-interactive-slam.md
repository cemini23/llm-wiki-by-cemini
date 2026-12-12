---
title: "eval 2026-12-12 URL 4 — koide3/interactive_slam (Pass, GPL-3.0 robotics)"
type: source
related:
  - sources/eval-2026-12-12-url-03-interactive3dmallmap.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | koide3/interactive_slam |
| Source type | URL — GitHub repository. URL 4 is one section inside the Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://github.com/koide3/interactive_slam |
| Licence | **GPL-3.0** |
| Stars / created | 973 stars. README committed about two years ago; C++ and CMake about four years ago |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — URL 4 is one section inside it |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A C++ framework for 3D LiDAR point-cloud correction. It does manual and automatic loop closing, plane-based map correction, multi-map merge and pose-edge refinement. It runs on ROS1 (Kinetic and Melodic) on Ubuntu 18.04 or later. It uses PCL, g2o, Ceres, Eigen3, Dear ImGui and GLFW.

Why it is a dead end:

- The domain is robotics SLAM. It does not touch cartographic publishing, strategy maps or trading.
- The toolchain is legacy ROS1 and pinned to old Ubuntu releases. Open issues show build friction.
- The author's GLIM package supersedes it.
- GPL-3.0 blocks product vendoring under the zero-copyleft gate.

**Verdict: Pass. Dead end. No brief.** Extract-only copyleft, and nothing worth extracting for this portfolio.
