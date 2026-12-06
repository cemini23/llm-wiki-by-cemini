---
title: "Verifier input provenance — a checker is only as right as the data it reads"
type: concept
related:
  - sources/arxiv-garbage-in-verified-out-verifier-wrong-2612.05155.md
  - concepts/guardrail-construct-validity-agent-eval.md
  - concepts/agent-execution-provenance.md
  - concepts/agent-runtime-guardrails.md
maturity: draft
updated: 2026-12-06
---

## Raw Concept

The question this page answers: **what happens to a generate-and-verify loop when the verifier is wrong?** Primary source: @sources/arxiv-garbage-in-verified-out-verifier-wrong-2612.05155.md.

## Narrative

LLM-Modulo designs place correctness in an external verifier. The model proposes, the verifier approves, and only approved output ships. The design assumes the verifier is right. A rule-based verifier computes from data, so it is right only when its inputs are right. That condition is rarely checked.

The case study is a travel-survey repair pipeline. A `Length` column held the perimeter of the trip's origin zone, not the trip distance. The verifier divided it by duration and flagged 93.6% of walk trips for impossible speed. The paper calls these flags **phantom constraints**: assertions in the verifier's normal form that no measurement supports.

Six models made 10,090 repairs. None refused, because the prompt said to resolve every alert. Output that questioned the distance value appeared in at least 0.38% of repairs. No output questioned the verifier. Walking, dominant among affected travellers, was rewritten into motorized modes or deleted for five of six models.

### The general property

A verifier is a trust anchor inside the loop. Three properties decide its value:

| Property | Failure it prevents | How to check it |
|----------|---------------------|-----------------|
| Input provenance | phantom constraints | trace every field to a producer and a unit |
| Scope of authority | a flag treated as fact | separate "flag raised" from "violation observed" |
| Output effect | repairs that corrupt data | record the change the repair makes, not only the alert it clears |

The third property is the one the pipeline lacked entirely. The alert was the goal, so satisfying the alert was success. That made a bad measurement into an edit.

### Relation to existing guardrail work

Guardrail construct validity asks whether a measurement means what its name claims (@concepts/guardrail-construct-validity-agent-eval.md). This case is the cheapest possible instance: the number was computed from the wrong column, and no one asked. Execution provenance asks where an artifact came from (@concepts/agent-execution-provenance.md). Verifier input provenance is the same question applied to the checker's own reads.

### Operator rule

For any agent loop that repairs its own output until a check passes:

1. Validate the checker's inputs before trusting its verdicts.
2. Log the field, unit and producer for every quantity the checker computes.
3. Record repairs as data changes, and compare distributions before and after.
4. Give the model an explicit path to dispute the checker. In the study, no model took a path it did not have.

### Limits

This is one retrospective case study in one domain. It tests no hypothesis. Doubt rates are floors, because only keyword-flagged cases received full review, and inter-coder agreement on the doubt boundary was low (kappa 0.083 to 0.194). The general claim rests on the structure of the loop, not on the frequency estimate.
