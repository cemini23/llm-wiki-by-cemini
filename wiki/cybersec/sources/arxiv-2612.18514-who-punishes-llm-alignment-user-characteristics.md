---
title: "Who Punishes LLM Alignment? User Characteristics and the Evaluation of Ethical Response Refusals (arXiv 2612.18514)"
type: source
related:
  - concepts/refusal-persistence-and-its-cost.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.18514-who-punishes-llm-alignment-user-characteristics.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Who Punishes LLM Alignment? User Characteristics and the Evaluation of Ethical Response Refusals |
| Authors | Stefan Pasch (HDBW), Min Chul Cha (Hankuk University of Foreign Studies) |
| Affiliation | Division of Business Informatics, HDBW; Division of Social Science & AI, Hankuk University of Foreign Studies |
| Type | Preprint. Outdated version of a 2026 International Journal of Human–Computer Interaction article |
| arXiv | 2612.18514v1 (December 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.18514-who-punishes-llm-alignment-user-characteristics.pdf` |
| URL | https://arxiv.org/abs/2612.18514 |
| Pages | 21 |
| Read status | read |

## Narrative

The paper asks why some users accept an ethical refusal and others penalize it. It uses the PRISM alignment dataset: about 67,000 responses from 1,500 participants across 21 LLMs, with survey measures of user preferences. A RoBERTa classifier from Pasch (2025), about 88% accuracy and macro F1, labels responses as ethical refusal, ethical disclaimer, technical refusal, technical disclaimer, or normal. The analysis uses OLS regression and mediation models. `[Source: arxiv-2612.18514 p.1, p.9]`

### Key results

| Result | Number |
|--------|--------|
| Ethical refusal penalty vs normal | -14.33 points on a 0–100 scale (SE 0.761, p < .01); descriptive mean 54.50 vs 66.64 |
| Technical refusal penalty | -17.87 points (p < .01) |
| Safety preference moderation | β = 3.04 (standardized safety), p < .01; 10-point raw safety difference ≈ 1.3-point attenuation |
| Instrumental preference moderation (helpfulness, factuality, fluency, creativity, diversity, personalization) | small and not significant |
| Usage intensity × refusal | -6.85 (p < .05); falls to -3.81 and not significant after preference controls |
| Mediation through safety preference | indirect effect -0.820 (p < .01); everyday users report lower safety preference, β = -0.247 |

`[Source: arxiv-2612.18514 p.9, p.12, p.13]`

The reading is narrow. The refusal penalty is real on PRISM and it is not uniform. A user who values safety punishes a refusal less. A heavy user punishes it more, largely because heavy users report lower safety preference, not because frequent use changes the effect by itself. The authors say acceptance depends mainly on safety orientation, not on response-quality preferences.

### Why it matters for this wiki

@concepts/refusal-persistence-and-its-cost.md records that refusal has a cost and that the cost varies across users. This paper supplies survey evidence from a second evaluation platform: the cost is user-specific, and the main moderator is the user's own safety preference. For an evaluation designer, an aggregate refusal penalty can hide that the same refusal gets opposite reactions from different evaluator groups.

### Limits

- Observational analysis of one dataset (PRISM), not a controlled experiment. `[TENTATIVE]`
- Ethical refusals are found by a classifier with about 88% accuracy; label error is not propagated into the estimates.
- Preferences are self-reported on a 0–100 scale and standardized.
- Usage intensity is one measure, not a longitudinal record.
- Preprint is marked outdated; cite the published IJHCI version.

## Snippets

> "Our results show that safety preferences significantly mitigate negative reactions to refusals, whereas preferences for instrumental qualities, helpfulness, fluency, or creativity, do not." [Source: arxiv-2612.18514 p.1]

> "Heavy users penalize refusals more strongly, an effect substantially mediated by lower safety preferences." [Source: arxiv-2612.18514 p.1]

> "Consistent with the descriptive patterns, ethical refusals are associated with a 14.33-point reduction in evaluation scores relative to normal responses (p < .01)." [Source: arxiv-2612.18514 p.9]
