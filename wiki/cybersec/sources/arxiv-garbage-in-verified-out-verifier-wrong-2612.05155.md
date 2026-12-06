---
title: "Garbage In, Verified Out: When the Verifier Is Wrong (arXiv:2612.05155)"
type: source
related:
  - concepts/verifier-input-provenance.md
  - concepts/guardrail-construct-validity-agent-eval.md
  - concepts/agent-execution-provenance.md
  - concepts/agent-runtime-guardrails.md
maturity: draft
read_status: skimmed
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Garbage In, Verified Out: When the Verifier Is Wrong |
| Authors | Kervin Joshua Lucas, Inhi Kim |
| Affiliation | Cho Chun Shik Graduate School of Mobility, KAIST |
| Type | arXiv preprint (cs.AI), retrospective case study |
| arXiv | 2612.05155v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.05155-garbage-in-verified-out-when-the-verifier-is-wro.pdf` |
| URL | https://arxiv.org/abs/2612.05155 |
| Submitted | 3 December 2026 |
| Pages | 13 |
| Read status | skimmed (abstract, pipeline, method, results read; appendices not read) |

## Narrative

A repair pipeline for the Daejeon 2021 household travel survey paired a rule-based verifier with an LLM repairer. The verifier divided a field named `Length` by trip duration to compute speed. The field did not hold trip distance. It held the perimeter of the zone where the trip started. A five-minute walk therefore scored 21.7 km in 5 minutes, about 260 km/h, and the verifier flagged it for exceeding the 1.8 m/s walking cap.

The authors call such flags **phantom constraints**: assertions the verifier issues in its normal form that no measurement of the trip supports. The verifier flagged 3,872 of 4,136 walk trips with a computable speed (93.6%) for this reason. Of 2,677 persons flagged as broken, 1,688 received at least one speed flag. That is the phantom-exposed cohort.

Six LLM backends, from GPT-4o to a local 7B model, repaired the records. The prompt required every alert to be resolved.

| Measure | Result |
|---------|--------|
| Completed person-level repairs | 10,090 |
| Repairs that refused | 0 |
| Outputs that questioned the distance value (spontaneous doubt) | at least 0.38% (95% CI 0.26–0.51) |
| Doubt aimed at the verifier itself | 0 cases |
| Walking share among affected travellers, five of six models | from about seven in ten trips to under one in ten |
| Inter-coder agreement on the doubt boundary | Cohen's kappa 0.083 (passage only), 0.194 (full record) |

The pipeline changed the data. Walks were rewritten into motorized modes or deleted. Downstream data were corrupted with no visible signal.

### Why the case matters

Nothing in the loop checked where the verifier's inputs came from. The models could see an implausible number, but the zone geometry that explained it was not in the input. So blaming the models is not the finding. The finding is that a verifier in a generate-and-check loop is a trust anchor, and the anchor had an unvalidated data dependency.

The paper is descriptive and tests no pre-registered hypothesis. The blinding was partial: the sign-off was done by the authors, who knew the defect. Doubt rates are floors, because only keyword-flagged cases were sampled for full review.
