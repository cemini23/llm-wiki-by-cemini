---
title: "Does a judge rubric predict the decision? Outcome-grounded evaluation of persuasive agents (2612.13673)"
type: source
related:
  - concepts/guardrail-construct-validity-agent-eval.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Measuring How AI Agents Persuade and Negotiate: Outcome-Grounded Process Evaluation of Strategic Dialogue |
| Authors | Laurentiu-Georgian Vasilescu, Ritvik Gupta (PlythosAI / University of Edinburgh), Pavlos Andreadis (University of Edinburgh) |
| Type | Workshop paper, NeurIPS 2026, "AI and the Self" |
| arXiv | 2612.13673v1 (8 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.13673-measuring-how-ai-agents-persuade-and-negotiate-o.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 48 |

## Narrative

The paper asks a measurement question that this wiki's guardrail thread keeps circling. An LLM judge is normally validated by **agreement with human raters**. That shows the judge applies the rubric as a person would. It does **not** show that what the rubric scores is connected to the outcome. The authors call that the difference between convergent evidence and **criterion** evidence, in the measurement-theory sense (Messick; Cronbach and Meehl).

Their test is simple. Given a theory-grounded rubric, do an LLM judge's reply-level and trajectory-level scores **predict the final decision**, at each stage of the interaction?

**Results.**

| Setting | Outcome | Prediction-error cut, final quartile |
|---|---|---|
| Negotiation, strong reasoning judge, theory rubric | deal terms and outcomes | **39.3%** |
| Same judge, generic NLG-quality rubric | same | 4.3%, and adds nothing beyond stated agreements and refusals |
| Persuasion for charitable donation, rubric swapped only | human decision to donate | **27.0%** |
| Donation, generic rubric under the same judge | same | no better than the base rate |

[Source: arxiv-2612.13673 abstract]

**The finding that matters most is temporal.** The behaviours the rubric scores predict **success early** in the interaction and **failure late**. Whole-conversation scoring averages that effect away. So a single end-of-episode score can hide the point where the interaction turned. That is a measurement lesson with direct defensive value: if you want to detect a manipulative agent, a pooled conversation score is the wrong unit.

**Human raters.** Raters applying the same rubric agree with a lower-cost judge as closely as they agree with each other, and their scores predict the decisions comparably. That is the convergent check passing while criterion evidence is carried by the rubric, not by the judge.

**The failure mode they name.** A judge whose scores correlate with the outcome on average, but do not measure the behaviours that produce it, will be **gamed under optimisation**. The agent learns the correlates, not the behaviours. This is the same objection this wiki records for refusal-substring metrics and for attack-success rate: optimise against the instrument and it finds the blind spot.

**Defensive reading.** Two implications for agent guardrails. First, a guardrail or a persuasion detector should be validated against a recorded decision, not only against human agreement. Second, report the stage at which the score moves; late-stage movement is not the same construct as early-stage movement.

**Limits.** The theory rubrics come from negotiation research, so content validity rests on that literature. The outcome data are the authors' own collection, and the persuasion transfer is one donation setting. The paper is a workshop paper with 48 pages including appendices; the effect sizes are held-out prediction error reductions, not causal estimates of harm. [TENTATIVE — single source, two domains]

**Threat-model caveat, stated plainly.** This is a measurement paper. It does not test an attacker and does not measure a defence. It gives a defender a better instrument and a reason to distrust the usual one.

## Snippets

> "In negotiation, under a strong reasoning judge, our rubric's scores cut held-out prediction error by 39.3% in the final quartile of the interaction. A generic natural-language-generation quality rubric, scored by the same judge, cuts it by 4.3%."
[Source: arxiv-2612.13673 abstract]

> "The behaviors our rubric scores predict success early in the interaction and failure late, an effect that whole-conversation scoring averages away."
[Source: arxiv-2612.13673 abstract]

> "A judge whose scores correlate with the outcome on average, but do not measure the behaviors that produce it, will be gamed under optimization: the agent learns to satisfy the correlates, not the behaviors."
[Source: arxiv-2612.13673 §1]

## Dead Ends

- Treating human-judge agreement as validation. It supplies convergent evidence only.
- Scoring a whole conversation and reporting one number. The sign of the effect changes across the interaction.
