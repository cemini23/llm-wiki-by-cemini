---
title: "SpikeRSI — recursive self-improvement for spiking network design"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design |
| Authors | Wangcheng Tao, Zhanglu Yan, Kaiwen Tang, Weng-Fai Wong (National University of Singapore) |
| arXiv | 2612.05516 [cs.AI] |
| Version date | 2026-12-03 |
| Pages | 17 |
| Inbox location | `research to be indexed/seo/arxiv-2612.05516-spikersi-recursive-self-improvement-for-spiking.pdf` |
| Read status | skimmed (abstract, introduction) |

## Narrative

**No SEO link. This paper is out of scope for this wiki.**

The paper applies recursive self-improvement (RSI) to spiking neural network (SNN) design. In RSI, a system improves the artefacts it builds and the procedure that builds them.

SpikeRSI has two loops. In the inner loop, an agent reads the trained model at the spike level, for example the input spike rate and the synaptic operations of each layer. It then changes the model. In the outer loop, it improves the search procedure: screening runs, design rules, and plans. Later iterations inherit the revised procedure.

The objective trades accuracy against synaptic operations (SynOps). A soft constraint trades one for the other, and a hard constraint caps SynOps.

### Reported results

With the same initial model, the same LLM, and a budget of 100 trained candidates, SpikeRSI beats EoH, FunSearch, and OpenArchEvo on four datasets.

| Constraint | Result |
|---|---|
| Hard cap on SynOps | accuracy +6.5 to 19.7 points over the initial model |
| Soft trade-off | selected models need 6% to 13% of the initial model's SynOps |

It also improves larger initial models with residual and transformer architectures on CIFAR10-DVS.

### Why it is not SEO work

The subject is neural architecture search for neuromorphic models. It does not touch web search, ranking, citations, or generative-engine visibility.

The one general lesson is a loop structure: improve the search procedure, not only the candidate. That belongs to agent tooling.

Filed here for inventory. The page makes no SEO claim.

## Snippets

> "We present SpikeRSI, which brings RSI to SNN design. An agent improves complete spiking models together with the procedure that produces them." [Source: arxiv-2612.05516 p.1]

## Dead Ends

- **Reading the SynOps budget as a crawl or token budget.** Both are resource caps, but the measures share no mechanism.
