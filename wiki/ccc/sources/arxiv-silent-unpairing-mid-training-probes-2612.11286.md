---
title: "Silent Unpairing — how a probe breaks a same-seed comparison"
type: source
maturity: draft
read_status: read
updated: 2026-12-08
related:
  - concepts/eval-integrity-minimum-standards.md
  - concepts/baseline-and-metric-calibration.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Silent Unpairing: How Mid-Training Probes Break Same-Seed Comparisons and Can Enable Selection Bias |
| Authors | Mingyu Du, Lu Han, Zhaoqi He, Jingyao Zhang, Junming Huang, Yun Li, Zerun Niu, Nguyen H. Tran, Ken-Tye Yong (UNSW; Sydney; UCL) |
| arXiv | 2612.11286 [cs.LG] |
| File | `arxiv-2612.11286-silent-unpairing-how-mid-training-probes-break-s.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.11286-silent-unpairing-how-mid-training-probes-break-s.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 45 |
| URL | https://arxiv.org/abs/2612.11286 |
| Code | https://github.com/dumingyu2004/silent-unpairing-tmlr2026 |
| Read status | read (abstract and contributions) |

## Narrative

### The mechanism

A same-seed comparison assumes the two arms see the same randomness and the same data order. An **arm-specific mid-training probe** breaks that assumption. If one arm runs an evaluation, a progress check or a hyperparameter search that advances a shared random stream or data cursor, the two arms stop seeing the same stream. From that point the comparison is no longer paired.

The paper proves a sufficient condition for bitwise trajectory identity for state-pure probes in an otherwise deterministic program, and characterises the first update-level violation. After the divergence, a fixed stream offset holds only on the aligned execution prefix. Re-convergence is possible.

### What this does and does not mean

- **Desynchronisation alone is not bias.** Losing the pairing does not by itself move the marginal mean method effect.
- **Selecting on the affected quantity does bias.** If the reported metric is the one affected, and the run is picked because of it, the expected reporting optimism is nonnegative even when placements are dependent, non-Gaussian and unequal-mean.
- **The iid-Gaussian special case gives `c·m·σ`**, used as a conditional scaling benchmark, not a general formula.

### Evidence

- Audit of **28 deliberately selected codebases**: 22 exposed, 4 guarded, 2 configuration-dependent.
- The strongest witness (Meta-Weight-Net) localises the first divergent training consumer and restores model and meta-network state identity against a probe-free baseline on 5/5 seeds.
- Selecting on the reported quantity gave a **4.01-point uplift** over the placement average in one single-rig campaign.
- Whether that becomes a gain on an independent test is **unresolved**: both primary intervals in the validation-to-test bridge include zero.
- A separate nanoGPT campaign froze a calibration-only prediction of 0.003884 loss units before 16 held-out seeds produced 0.003431; the discrepancy interval includes zero.

The authors state clearly that this is a diagnosis of a failure mode, not a claim that any published result is wrong.

### Why this belongs in ccc

The paper's own framing is about AI agents that run experiments. An LLM coding or research agent supplies all three conditions without deliberate choice:

1. a probe on a shared stream (a progress check or a metric read),
2. probe activity that differs between the same-seed runs,
3. selection on the affected quantity (the agent keeps the run that looks better).

Piecemeal relaunches and automated hyperparameter search are enough. The agent then reports a gain it cannot reproduce, and every artefact it produces looks normal.

**Repair, per the paper:** isolate probe state, keep execution deterministic, repeat the check on each materially distinct path, and declare the verification scope and its cost — metric only, weights, or full state.

This is the operational counterpart to the disclosure norms in `@concepts/eval-integrity-minimum-standards.md`. Those norms say what a report must disclose. This paper says what an agent-run experiment can silently lose before any report exists.

## Snippets

> "autonomous experiments meet, by default, the conditions for the failure we study, putting the reproducibility of agent-reported results at risk" [Source: arxiv-2612.11286-silent-unpairing-how-mid-training-probes-break-s.pdf p.1]

> "we provide a reproducible diagnosis of a deep-learning evaluation failure, not a claim that any audited published result is wrong" [Source: same file, p.2]
