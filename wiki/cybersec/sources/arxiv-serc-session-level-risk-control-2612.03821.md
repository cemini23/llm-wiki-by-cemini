---
title: "Whose Risk Is It? Session-Level Risk Control for Selective Answering When Users Rephrase After a Refusal (arXiv:2612.03821)"
type: source
related:
  - concepts/session-level-risk-control-abstention.md
  - concepts/certified-selective-prediction-guardrails.md
  - concepts/chain-of-self-questioning-selective-abstention.md
  - concepts/contextual-authorization-agent-benchmark.md
maturity: draft
read_status: skimmed
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Whose Risk Is It? Session-Level Risk Control for Selective Answering When Users Rephrase After a Refusal |
| Authors | Zhongliang Guo, Yan Lin, Yifei Qian, Chun Tong Lei, Shuai Zhao, Chun Pong Lau |
| Affiliation | Aberdeen, Newcastle, Nottingham, CityU Hong Kong, NTU |
| Type | arXiv preprint (cs.AI) |
| arXiv | 2612.03821v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.03821-whose-risk-is-it-session-level-risk-control-for.pdf` |
| URL | https://arxiv.org/abs/2612.03821 |
| Submitted | 2 December 2026 |
| Pages | 13 |
| Read status | skimmed (abstract, theory, tables read; appendices not read) |

## Narrative

Selective answering shows an answer only when a confidence score passes a threshold. Conformal risk control then certifies that the mass of accepted wrong answers stays below a target level for each query. The certificate assumes that the query stream does not depend on the system's own refusal. A user who is refused rewords the question and submits it again. That behaviour breaks the assumption: the refusal selects which intents are retried, so the accepted answers at later attempts are not independent draws.

The authors measure the effect. A per-query certificate at level 0.10 delivers an accepted-wrong mass of 0.20 to 0.24 to a user who makes five attempts, on every model and benchmark tested with the maximum token probability. The other confidence scores inflate too, so a weak score is not the cause. They prove an inflation identity, R_m = E[e(1 − (1 − a)^m)], and show that the risk is non-decreasing in the number of attempts.

### Fixes that pay elsewhere

| Rule | Max session risk | First-attempt rate | Answered sessions |
|------|------------------|--------------------|-------------------|
| Per-query conformal abstention | 0.220 (above α on some model) | 0.293 | 0.508 |
| Bonferroni rule (α/M) | 0.052 | 0.103 | 0.198 |
| Sticky refusal | 0.088 | 0.273 | 0.273 |
| Fixed threshold, all attempts | 0.087 | 0.153 | 0.282 |
| **SeRC** | 0.087 | 0.198 | 0.397 |

Session-level risk control (SeRC) certifies the first accepted answer of a session. A retry is accepted only when a calibrated posterior of correctness passes a second threshold. Calibration uses the session loss over a fixed horizon, so one certificate holds for every stopping time of the user.

### Results and limits

SeRC holds the target risk at every number of attempts on ten open models and three paraphrase benchmarks. On human-written rewordings it answers 1.9 to 4.4 percentage points more sessions than memoryless rules on the raw score, at the same first-attempt rate and α = 0.10.

The requirement is that calibration sessions follow the deployment rewording process. Users whose rewordings depend on knowledge correlated with correctness are covered only when calibration data comes from the same users. The method applies to the answer/reasoning model, not to a given production harness, and the paper's scope is factual question answering.
