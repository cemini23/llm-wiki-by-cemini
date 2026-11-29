---
title: "ClueProbe — video LLMs under partial evidence (arXiv:2611.34126)"
type: source
related:
  - concepts/graded-evidence-sufficiency-video-review.md
  - concepts/soc-operations.md
updated: 2026-11-29
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Out of Sight, Not Out of Clues: Can Video LLMs Guess from Partial Evidence? |
| Authors | Luoxi Zhang, Jiawei Liu, Yanlin Luo, Peiyang He, Junlin Zhu, Chun To Choi, Yang Xiong, Jiang Wu, Xingyu Zeng, Min Yang, Shiwen Ni (Shenzhen Univ. of Advanced Technology, CityU HK, EdUHK, HK PolyU, et al.) |
| Type | arXiv preprint, cs.CV |
| arXiv ID | 2611.34126v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2611.34126-out-of-sight-not-out-of-clues-can-video-llms-gue.pdf` |
| Retrieved | 2026-11-26 |
| Pages | 27 |
| Read status | skimmed — abstract, intro, Figure 1, Table 1 2026-11-29 |

## Narrative

This paper is a vision-language benchmark, not a security paper. It has no threat model and no attack. The link to this wiki is narrow: video review is a security workflow, and the paper measures whether a reviewer model states an unseen answer as fact.

**The problem.** In egocentric recording, accessibility, and surveillance review, the camera often misses the evidence. A reliable model should answer when the video settles the question, make a grounded guess when visible clues narrow the answer, and abstain when nothing is captured. Today, models do not do this.

**The benchmark.** ClueProbe has 1,721 human-annotated questions over 598 natural videos. Each question is labeled Answerable, Guessable, or Unanswerable. It adds controlled perturbations that change the wording or the visual input.

**The finding.** Failures come from judgment, not perception. Ten models see the evidence but lack graded sufficiency awareness. They answer or refuse outright and rarely guess from partial clues. The best grounded-guess rate is 49.8% (GPT-6.1 Terra); several open models stay near 2%.

**The fix.** The gap is missing supervision, not missing capacity. Fine-tuning on the guess level lifts appropriate guessing from 1.6% to 40.4% without extra false refusals. Conventional refusal tuning rejects 92% of guessable questions.

**Scope and limits.** Skimmed, not deep-read. The surveillance-review use is one listed application, not the eval target. Code and data are promised at a GitHub URL, not yet verified.

**Defensive relevance.** For SOC and IR video triage, the lesson is a calibration rule: a model that states an unseen fact as fact misleads the analyst, and a model that refuses all partial evidence discards a useful clue. Score the three-way behavior, not plain accuracy.

## Snippets

> "models perceive the evidence yet lack graded sufficiency awareness, answering or refusing outright while rarely guessing from partial clues."
[Source: arXiv:2611.34126v1 abstract]
