---
title: "Guardrail construct validity — Invalid before policy claims (K321)"
type: concept
tags: [concept, agent-security, audit, measurement, guardrails, k321]
keywords: [construct validity, protocol isolation, incentive validity, stochastic stability, welfare accounting, agent market eval, guardrail measurement]
related:
  - concepts/verifier-input-provenance.md
  - sources/arxiv-garbage-in-verified-out-verifier-wrong-2612.05155.md
  - sources/arxiv-2610-12313-verdict-without-the-rule-compliance-invariance.md
  - concepts/compliance-verdict-rule-invariance.md
  - concepts/threat-preserving-representation-sensitivity.md
  - concepts/adversarial-region-estimation-vs-single-example.md
  - sources/arxiv-2610-07323-atlas-al-adversarial-region-active-learning.md
  - sources/arxiv-2610-04693-penumbra-regulatory-obligation-adversarial-search.md
  - concepts/compliance-boundary-adjacent-pair-search.md
  - sources/arxiv-2610-03585-threat-preserving-representation-sensitivity.md
  - concepts/benchmark-shortcut-attack-pyramid-audit.md
  - sources/arxiv-2610-00960-video-index-benchmark-shortcut-attack-pyramid.md
  - concepts/certified-selective-prediction-guardrails.md
  - sources/arxiv-2609-22048-available-guardrails-selective-prediction.md
  - sources/arxiv-2609-01519-guardrail-construct-validity.md
  - concepts/measurement-integrity-mcp-security-eval.md
  - concepts/faithful-agent-asr-measurement.md
  - concepts/ai-redteam-evidential-ceiling.md
  - concepts/agent-safety-executable-evaluation.md
  - concepts/culturally-responsive-llm-benchmark-audit.md
  - sources/arxiv-bmms-policy-conditioned-behavioral-compliance-2611.09147.md
  - concepts/policy-conditioned-compliance-measurement.md
  - sources/arxiv-jev-llm-safety-guardrail-2611.08845.md
  - concepts/external-filter-safety-utility-tradeoff.md
  - sources/arxiv-safety-as-a-budget-2611.16628.md
  - sources/arxiv-nfr-to-hyperparameter-quantum-2611.16902.md
  - sources/arxiv-parsed-plausible-wrong-output-format-2611.17169.md
  - concepts/provider-refusal-measurement-contamination.md
  - concepts/safety-budget-control-channel-calibration.md
  - concepts/silent-error-rate-structured-output.md
  - concepts/head-attribution-non-identifiability.md
  - sources/arxiv-bias-head-non-identifiability-2611.23218.md
  - sources/arxiv-deferred-semantic-commitment-2611.25929.md
  - concepts/recognition-refusal-gap.md
  - concepts/defensive-ai-trust-calibration.md
  - concepts/deferred-semantic-commitment.md
  - sources/arxiv-llm-marketplace-advance-fee-scam-2611.32957.md
  - sources/arxiv-measurement-artifacts-quantized-trustworthiness-2611.32848.md
  - concepts/llm-fraud-labor-substitution.md
  - concepts/quantization-instrument-artifacts.md
  - sources/arxiv-token-tells-steering-direction-2611.36832.md
  - concepts/steering-direction-dependence-prompt-slots.md
  - sources/arxiv-agent-persuasion-negotiation-outcome-eval-2612.13673.md
maturity: draft
created: 2026-09-02
updated: 2026-12-10
wire_status: policy_wired
wire_target: ".cursor/rules/cemini-cybersec-agent-audit.mdc (K321)"
---

## Relations

- @sources/arxiv-2610-12313-verdict-without-the-rule-compliance-invariance.md — K408-K417 ingest / 2026-10-09
- @concepts/compliance-verdict-rule-invariance.md — K408-K417 ingest / 2026-10-09
- @concepts/threat-preserving-representation-sensitivity.md — K408-K417 ingest / 2026-10-09
- @concepts/adversarial-region-estimation-vs-single-example.md — K408-K417 ingest / 2026-10-09
- @sources/arxiv-2610-07323-atlas-al-adversarial-region-active-learning.md — K403-K407 ingest source page
- @sources/arxiv-2610-04693-penumbra-regulatory-obligation-adversarial-search.md — K398-K402 ingest source page
- @concepts/compliance-boundary-adjacent-pair-search.md — K398 adjacent-pair compliance boundary testing
- @sources/arxiv-2610-03585-threat-preserving-representation-sensitivity.md — K395-K397 ingest source page
- @concepts/benchmark-shortcut-attack-pyramid-audit.md — K387-K391 cross-link
- @sources/arxiv-2610-00960-video-index-benchmark-shortcut-attack-pyramid.md — K387-K391 ingest source page
- @sources/arxiv-2609-01519-guardrail-construct-validity.md — construct validity contract (2609.01519)
- @sources/arxiv-2609-22048-available-guardrails-selective-prediction.md — K354 certified availability (2609.22048)
- @concepts/certified-selective-prediction-guardrails.md — K354 pairs construct validity with deployment availability
- @concepts/measurement-integrity-mcp-security-eval.md — K277 labels ≠ endpoints; integrity chain

## Raw Concept

Question: **when does a guardrail eval actually measure guardrail effect, not protocol drift?**

## Narrative

Agent guardrail studies can show large welfare or safety lifts that **reverse** when the transaction **protocol** (schemas, choosers, incentives) is held fixed. **K321 (2609.01519)** proposes a **construct-validity contract** with four checks:

1. **Incentive validity** — manipulations move incentives in the expected direction.
2. **Protocol isolation** — guarded vs unguarded agents share the same offer/choice interface.
3. **Stochastic stability** — enough generations; report uncertainty (bootstrap CIs).
4. **Welfare accounting** — scripted positive controls bound interpretability.

Return **Invalid** or **Inconclusive** before licensing causal guardrail claims. Pairs K277 measurement integrity and K271 faithful ASR reporting.

### Two more validity checks (November 2026)

The three sources below add two failure modes to the contract.

**1. A budget reads a level, not a ranking.** A safety target stated as a rate budget compares the scorer mean with the budget. Rank quality does not enter that comparison. A scorer can rank well and still carry a mean bias of 0.16, which drives the controller into a saturated or inactive state. Measure the mean bias on labeled responses before you report a budget result. See @concepts/safety-budget-control-channel-calibration.md.

**2. Provider refusal is a missing data point.** When a provider filter blocks a test item, the benchmark records a failure that measures policy, not capability. Exclude the item, report the excluded count, and never compare providers on a set that one provider refuses. See @concepts/provider-refusal-measurement-contamination.md.

**3. Exact match hides silent errors.** Rank parsers and tool calls on the four-way split, and treat the silent-error rate as the deployment objective. See @concepts/silent-error-rate-structured-output.md.

**4. An ablation effect is not a mechanism (2026-11-22).** A head-attribution audit found a correlation of -0.950 with a label-blind length map that an intervention then rejected. Prompt identity, not length, explained 64% of the variance, and the target construct was unidentifiable at phi = 0.95. Two hazards: a single random baseline sat inside a null band from 0.641 to 1.000, and ablation-degraded output was scored as fair. Require an intervention with a matched null, and score degraded generation and refusal loss as separate outcomes. See @concepts/head-attribution-non-identifiability.md.

**5. A guardrail that scores elements misses the completed message (2026-11-22).** On gpt-image-2, a direct harmful statement was refused, but the same claim as a question plus a check mark was generated 43.3% of the time against 16.3%. Assess the reconstructed message, not each element. See @concepts/deferred-semantic-commitment.md.

**6. Score recognition and refusal separately (2026-11-22).** On SciIntBench, models identified misconduct requests at 91% and refused only 34%. A refusal-only metric cannot see the gap. See @concepts/recognition-refusal-gap.md.

**7. An optimizer finds the instrument's blind spot (2026-12-03).** Token Tells searches against a refusal metric and produces the replies the metric miscounts. A substring check reads 0.65 to 0.80 on declines for missing information; a harm-grounded judge reads at most 0.004. A harm-word check reads 0.97 on replies that decline injected material. The judge itself over-counts that class by 0.364 against hand labels. Report the instrument and keep a hand-labelled slice beside any judge. See @concepts/steering-direction-dependence-prompt-slots.md.

**8. Judge–rater agreement is convergent evidence, not criterion evidence (2026-12-10).** The standard validation of an LLM judge is agreement with human raters. That shows the judge applies the rubric as a person would. It does not show the rubric measures anything that drives the outcome. @sources/arxiv-agent-persuasion-negotiation-outcome-eval-2612.13673.md tests the missing link directly: do reply-level and trajectory-level rubric scores predict the final decision, stage by stage?

| Instrument | Negotiation, error cut in final quartile | Donation persuasion |
|---|---|---|
| Theory-grounded rubric, strong reasoning judge | 39.3% | 27.0% |
| Generic NLG-quality rubric, same judge | 4.3%, and adds nothing beyond stated agreements and refusals | no better than base rate |

Two lessons. First, **the sign changes across the interaction**: the same behaviours predict success early and failure late, and a whole-conversation score averages that away. Report the stage, not one pooled number. Second, a judge whose scores correlate with an outcome without measuring its causes **will be gamed under optimisation** — the agent learns the correlates. That is the same failure as items 7 and 5, moved from a refusal substring to a welfare rubric.

Practical rule for this wiki's guardrail work: keep one outcome-linked slice in the eval. Human agreement alone does not license a policy claim.

## Snippets

> The case study does not establish that guardrails are ineffective; it establishes that their apparent value is unidentified until the simulated agents and protocol pass these checks. [Source: arXiv 2609.01519 abstract, paraphrase]
