---
title: "Q-Filtered Decoding — tuning LLMs while retaining their strengths (2612.11172)"
type: source
related:
  - concepts/refusal-persistence-and-its-cost.md
  - concepts/external-filter-safety-utility-tradeoff.md
  - concepts/refusal-and-abstention-direction-geometry.md
  - concepts/local-abliterated-llm-pentest-stack.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths |
| Authors | Hen Davidov, Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh, Patrick Rebeschini (Oxford, Technion) |
| arXiv | 2612.11172v1 [cs.LG] |
| Posted | 2026-12-07 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.11172-q-filtered-decoding-tuning-llms-while-retaining.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 58 |

## Narrative

The paper reframes safety tuning as a cost-control problem. A capable model already succeeds on most prompts. A change to a generation that would already succeed cannot raise the success rate. It only risks properties that the criterion does not measure. The authors call that an unnecessary intervention, and its safety symptom is overcorrection: the model refuses safe requests.

**The method.** Q-Filtered Decoding (QFD) filters the token candidates at each step. It removes every token whose estimated probability of leading to a successful generation is below a threshold. With the probabilities known exactly, the threshold gives a lower bound on the probability that QFD leaves a successful base-model generation unchanged. In practice a single matrix on the final hidden state estimates the probabilities for all candidates at once. It adds at most 0.25% of parameters and leaves the base weights frozen. Median throughput is 99.7% of the base model. [Source: arxiv-2612.11172 abstract]

**Results.** Nine task-model pairs cover mathematical reasoning, contextual faithfulness, and harmful compliance. At the largest intervention strength, QFD raises the success rate by 0.02 to 0.21 and leaves 17% to 41% of the base model's successful generations unchanged. On seven of nine pairs, the baselines that reach the same success rate leave less than 4% unchanged. On seven pairs QFD overcorrects the least. On SALAD-Bench with Gemma, QFD retains 0.218 of successful generations and overcorrects by 0.024, against 0.036 and 0.062 for the best baseline. [Source: arxiv-2612.11172 Tables 1, abstract]

**The comparison that matters.** A full reinforcement-learning tuner reaches a larger improvement, 0.03 to 0.22 above QFD at alpha 0.85. Its maximal coupling retention rate is at most 0.13, and its overcorrection exceeds QFD on every pair, by 0.05 to 0.89. [Source: arxiv-2612.11172 §6]

**Trade.** QFD raises success less than a full tune. It protects far more of the base model's good answers. For a lab that runs an abliterated or low-refusal model, this is the relevant shape: a narrow, reversible intervention beats a broad one when most traffic is benign.

**Limits.** The paper does not test an adaptive adversary. It also does not test whether a QFD-tuned student survives a later fine-tune. [OPEN QUESTION 2026-12-08]

## Snippets

> "Changing a response that would succeed is, in contrast, an unnecessary intervention: it cannot raise the success rate, and it risks properties that the criterion does not measure."
[Source: arxiv-2612.11172 §1]

> "On seven of the nine pairs, each of these baselines leaves less than 4% unchanged. On seven, QFD tuning overcorrects the least, for example by refusing the fewest safe requests."
[Source: arxiv-2612.11172 abstract]

## Dead Ends

- Measuring only the success rate. Every baseline that matches QFD on success destroys most of the base model's good generations. The retention column is what separates them. [Source: arxiv-2612.11172 Table 1]
