---
title: "LLM agent EDA tool development from scratch"
type: concept
related:
  - sources/arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.md
  - concepts/generation-verification-gap-agent-artifacts.md
  - concepts/bounded-self-refinement-vs-rsi-taxonomy.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: can a coding agent write a complete chip physical design tool from scratch that beats open-source and commercial EDA flows?

From arXiv 2612.35488 (Nanjing University; Huawei Noah's Ark Lab).

## Narrative

LLM agent EDA tool development is the use of a coding agent to design and implement chip physical design algorithms from scratch, with no existing placement or routing engine. In the main study, GPT-6.3-Astra writes C++ tools for placement, clock tree synthesis, and routing for seven RISC-V designs at 45 nm and 7 nm [Source: @sources/arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.md p.1]. An independent evaluator uses commercial EDA tools for DRC, electrical DRV, formal equivalence, and static timing analysis, and returns PPA and violation feedback to the agent [p.1-2].

The agent's tools beat OpenROAD and a leading commercial flow on all five PPA metrics for all 14 design-technology pairs with zero physical DRC/DRV, and meet setup timing on 12 of 14 pairs against 10 for commercial [p.1, p.8]. Building one codebase enables cross-stage placement-routing co-optimization.

The paper also shows recursive self-improvement: a shared scaffold of tool code and an engineering skill playbook, refined across five public designs, yields a 1.81× speedup over the commercial flow on ariane136 and lets five open-weight models obtain zero-DRC layouts on an unseen design through transfer [p.9-10]. A single timing optimizer beats the ISPD 2026 human winner on all 12 benchmarks in eight hours [p.15].

Limits remain in face-to-face 3D IC timing closure: all eight layouts pass verification with about 40% smaller per-die footprint, but seven of eight fail setup timing [p.15]. The result is a case of external verification driving agent-built industrial software. Numbers are author-only [TENTATIVE].
