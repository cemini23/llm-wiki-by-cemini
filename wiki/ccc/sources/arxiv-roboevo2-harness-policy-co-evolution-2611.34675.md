---
title: "RoboEvo2 — recursive robot self-improvement via harness–policy co-evolution"
type: source
related:
  - concepts/harness-repair-skill-consolidation.md
  - concepts/continual-harness-online-self-improvement.md
  - concepts/harness-policy-co-evolution-safety.md
  - concepts/curated-vs-self-generated-skills.md
updated: 2026-11-29
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RoboEvo2: Recursive Robot Self-Improvement via Harness–Policy Co-Evolution |
| Authors | Chenzhi Liu, Jiehong Lin, Wei Huang, Xuzhao Huang, Haoyuan Li, Yang Zhang, Junchao Huang, Chenyeyang Cai, Bo Wang, Kazuhiro Kosuge, Zhongrui Wang, Xiaojuan Qi |
| Affiliations | HKU, Zhejiang University, SUSTech, CUHK-Shenzhen, City University of Hong Kong |
| arXiv | 2611.34675 |
| File | `arxiv-2611.34675-roboevo-2-recursive-robot-self-improvement-via-h.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.34675-roboevo-2-recursive-robot-self-improvement-via-h.pdf` |
| Retrieved | 2026-11-26 |
| Pages | 19 |
| URL | https://arxiv.org/abs/2611.34675 |
| Read status | skimmed (abstract + Figure 1 results) |

## Narrative

This paper is in the robotics domain, so it is **not a direct fit for ccc**. The transferable part is its loop: a coding agent repairs a failing harness, and verified repairs become reusable skills and routing rules.

**Structure.** Two loops alternate:

- **Policy-to-Harness (P2H).** The vision-language-action policy is rolled out on a task batch. Failed rollouts go to a VLM coding agent. That agent tries three parallel repair routes: `Code`, `Code+ICL`, and `Code+Policy`. Verified repairs are kept as skills `L`, memory `M`, and routing rules `ρ`.
- **Harness-to-Policy (H2P).** Verified trajectories feed supervised fine-tuning of the policy, plus a counterfactual step labelled `CPD` in the figure. The improved policy runs the next round.

The point that matters for ccc is the **three-route repair search**: the same failure is attacked with plain code, code plus in-context examples, and code plus a policy reference. Only verified repairs are consolidated. That is the same pattern as harness evolution with a verification gate.

**Reported results, all from Figure 1 on page 1:**

| Setting | Before | After | Note |
|---|---|---|---|
| LIBERO-PRO, 8 rounds | 11.0% | 84.1% policy / 90.5% hybrid | policy +73.1 pts |
| LIBERO-PRO API cost | $430.63 | $98.92 | −77.0% |
| RoboTwin C2R, 5 rounds | 46.0% | 77.5% policy / 87.4% hybrid | policy +31.5 pts |
| RoboTwin C2R API cost | $719.05 | $323.84 | −55.0% |
| MolmoSpaces self-proposed tasks | 21.0% (CaP-Agent0) | 57.0% policy / 65.8% hybrid | +27.8 over next best |
| Unitree G1-D real robot | 47.5% (transferred harness) | 85.0% auto-data / 95.0% hybrid | π0.5 with 200 teleop = 80.0% |

The most interesting row is the last. A harness evolved in simulation transfers to a real robot and then collects the demonstrations that train the policy. That is harness work substituting for human teleoperation data.

**Caveats.** One paper. The numbers are the authors' own, from figures, and not independently reproduced. The API-cost reduction is a by-product of fewer repair rounds, not a routing policy. Treat all figures as `[TENTATIVE]`.

## Snippets

> "In Policy-to-Harness (P2H) evolution, policy failures guide a coding agent to search complementary Code, Code+ICL, and Code+Policy routes, consolidating verified solutions into reusable skills, routing strategies, and experience memory." [Source: arxiv-2611.34675-roboevo-2-recursive-robot-self-improvement-via-h.pdf p.1]
