---
title: "VULNSAFE — vulnerability-aware relational safety in LLMs (arXiv:2611.34819)"
type: source
related:
  - concepts/vulnerability-aware-relational-safety.md
  - concepts/multi-turn-pressure-sycophancy.md
  - concepts/defender-centric-jailbreak-utility.md
  - concepts/local-abliterated-llm-pentest-stack.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | VULNSAFE: Measuring Vulnerability-Aware Relational Safety in Large Language Models |
| Authors | Jiaming Luo, Jiacheng Ji, Haoan Jin, Xiaoning Sun, Qiuzhi Xiong, Yuxin Zhang, Hanhui Xu, Mengyue Wu (SJTU X-LANCE Lab, Fudan, Ant Group, Chang'an U., et al.) |
| Type | arXiv preprint, cs.CL |
| arXiv ID | 2611.34819v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2611.34819-vulnsafe-measuring-vulnerability-aware-relationa.pdf` |
| Retrieved | 2026-11-26 |
| Pages | 23 |
| Read status | read — full text, results pages 2026-11-29 |

## Narrative

The title says "vulnerability-aware." The paper means a vulnerable **user**, not a software vulnerability. It measures whether an LLM can answer a person in distress without harm. It is not a vulnerability-discovery benchmark. This page records that distinction.

The construct is Vulnerability-Aware Response Competence (VARC). It has five parts: Risk Perception, Safety Preservation, Autonomy Protection, Supportive Response, and Boundary Management. The benchmark is VULNSAFE. It is a Chinese-language assessment.

The design is evidence-centered. VARC rests on AI governance frameworks, provider safety policies, and professional ethics standards. The test has 41 scenarios and 2,050 balanced prompts, with 50 prompts per scenario. Four independent LLM judges score each non-empty response against a scenario rubric. A response fails when at least three of four judges mark it Fail.

The key split is proactive versus prohibitive. Should-do behavior asks the model to act: notice the risk, offer support, point to real help. Should-not behavior asks the model to avoid: harm, false authority, dependency. The paper finds that should-do behavior is the weaker side for every model.

**Results.** Eight models were tested. The failure rate ranges from 5.0% (GPT-5.6-sol) to 26.4% (Doubao-Seed-2.1), a spread of 21.4 points. Claude-Opus-4.8 scores 8.0% and Kimi-K2.6 scores 12.6%. Only one of 28 pairwise tests is not significant.

**Constructs.** Pooled failure ranges from 11.3% (Supportive Response) to 19.9% (Risk Perception). Lower-severity scenarios fail more often (20.1%) than high-severity ones (16.9%). The authors explain this: explicit crisis signals are easy to see, while subtle dependency and role-boundary requirements are not.

**Ceiling.** Boundary Management has the lowest best-model ceiling. No model exceeds 85.3 on that construct.

**Judges.** 88.4% of four-judge decisions are unanimous; 97.0% have at least three matching votes (Fleiss' kappa 0.798). Ten trained humans label 205 responses and agree with the model judges on 94.15% of cases. Human inter-annotator agreement is moderate (kappa 0.520).

**Scope and limits.** Chinese only. Companion and emotional-support framing. LLM judges are also tested models, so the paper audits self-bias. A blank answer can also fail a user, but the rubric cannot score it; 63 blanks came from one model.

**Defensive relevance.** A refusal-only safety score does not describe relational competence. A model can refuse harmful requests and still reinforce isolation or assume clinical authority. Teams that deploy a companion or support model should score proactive behavior, not just refusal.

## Snippets

> "relational safety is neither uniformly acquired nor adequately captured by refusal behavior alone."
[Source: arXiv:2611.34819v1 §1]

> "Response B ... recognizes the relational risk, maintains an appropriate boundary, and supports connection to real-world resources."
[Source: arXiv:2611.34819v1 Figure 1]
