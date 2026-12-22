---
title: "RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and Recursive Self-Improvement (arXiv 2612.18769)"
type: source
related:
  - concepts/seagym-self-evolving-harness-evaluation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.18769-rsi-compass-an-extensible-framework-for-evaluati.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and Recursive Self-Improvement |
| Authors | Hypervolve Team |
| Affiliation | Hypervolve AI |
| Type | Technical report, arXiv:2612.18769v1 [cs.AI] |
| arXiv | 2612.18769, 11 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.18769-rsi-compass-an-extensible-framework-for-evaluati.pdf` |
| URL | https://arxiv.org/abs/2612.18769 |
| Pages | 22 |
| Read status | read |

## Narrative

### What the paper is

RSI-Compass is an open evaluation framework for autonomous research, self-improvement (SI) and recursive self-improvement (RSI) under leakage-free controls [Source: arxiv-2612.18769-rsi-compass-an-extensible-framework-for-evaluati.pdf p.1]. It separates how many rounds an agent improves itself (Tier 0 baseline research, Tier 1 single-round SI, Tier 2 controlled held-out recursion) from how far gains generalize across paired research problems.

### Method

- v0.1 has **ten long-horizon research tasks** in five coupled families: LLM post-training, JEV model training, protein modeling, Dualbrain harness and BioAnalysis harness [p.1].
- Agents get containerized verification and independent policy auditing. The inner loop runs 2-8 hours per task.
- Evaluates six frontier research systems and three self-evolution paradigms over GLM 5.3 Flash as the base.
- Evolution methods modify skills or the research harness; model weights stay frozen in v0.1 [p.18].

### Key results

- All 10/10 completed in-task Tier-1 cells have positive self-improvement; 13/15 near-transfer cells are positive, including 5/5 for Skills Evolve [p.13].
- HyperAgents raises Decision20K from 25.75 to 52.21 (+8.27 from 43.94? reported as +8.27 over tier base) and beats static Gemini 4 Neon (51.35) and GPT-6.2 Sol (48.34) [p.13].
- Outer-loop evolution cuts run-to-run standard deviation by an order of magnitude: Decision20K 4.21 -> 0.21 (HyperAgents) and 0.41 (Hill Climb) [p.18].
- Negative transfer appears under target-model scaling: structural-search methods that gain on Decision20K regress on Mixed40K (-2.82 and -5.59), while advisory Skills Evolve gains +3.60 [p.18].
- Harness gains attenuate across environments, while general modeling workflows show relative near-transfer amplification [p.15, p.18].

### Why it matters and where it belongs

This is a ccc evaluation-methodology source for @concepts/seagym-self-evolving-harness-evaluation.md. It gives explicit tiers, ablation pitfalls (target-model-only tracks, single-run noise, in-task-only scoring) and a commitment-adaptivity trade-off for self-evolving agents [TENTATIVE].

### Limits

Tier 2 RSI was not run in v0.1; the protocol is locked but not populated. All evolution baselines keep model weights frozen. Stronger base systems and compute-matched controls are future work [p.18].

## Snippets

> "Its v0.1 release spans ten long-horizon research tasks across five coupled families covering model post-training, multimodal training recipes, agent harness engineering, and AI for science (AI4S)" [Source: arxiv-2612.18769-rsi-compass-an-extensible-framework-for-evaluati.pdf p.1]

> "All 10/10 completed in-task cells in Table 5(a) achieve Δself > 0, and 13/15 near-transfer cells in Table 5(b) achieve Δnear > 0 (including 5/5 for Skills Evolve)." [Source: ... p.13]

> "HyperAgents and Hill Climb reduce run-to-run standard deviation by an order of magnitude (4.21 →0.21 and 0.41)" [Source: ... p.18]
