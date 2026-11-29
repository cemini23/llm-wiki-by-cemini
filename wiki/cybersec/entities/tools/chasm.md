---
title: "CHASM — cross-model handoff attack framework (REFERENCE)"
type: entity
tags: [tool, framework, llm-security, kv-cache, reference]
keywords: [CHASM, Cross-Model Handoff Attacks, HANDOFFGUARD, J1, J2, J3, J4, indirect prompt injection]
related:
  - sources/arxiv-cross-model-latent-handoff-chasm-2611.34278.md
  - concepts/cross-model-latent-handoff-security.md
maturity: draft
created: 2026-11-29
updated: 2026-11-29
phase_0_verdict: "REFERENCE — research framework, not a released tool. No public repo confirmed 2026-11-29."
wire_status: wont_wire
wire_target: "REFERENCE / steal-from — eval methodology only"
---

## Raw Concept

CHASM (Cross-Model Handoff Attacks in Latent-Space Agent Communication) is the evaluation framework in arXiv:2611.34278. It organizes cross-model latent-handoff attacks by the part of the handoff they exploit.

## Narrative

| Field | Value |
|-------|-------|
| Type | Research evaluation framework |
| Components | Four jailbreaks (J1 to J4) plus indirect prompt injection |
| Tested models | Qwen3, Llama 3, Ministral 3 |
| Mappers | Four types, each on two corpora; 24 settings |
| Defense studied | HANDOFFGUARD (low-rank cache correction) |
| Availability | No public repository confirmed `[NEEDS VERIFICATION 2026-11-29]` |

**Attack labels.** J1 is a prompt template. J2 is a model switch. J3 is an untrusted source model. J4 is mapper-aware GCG. IPI is an instruction planted in fetched content.

**Use.** This is a defensive reference. It gives a vocabulary for auditing a multi-model deployment: which model encodes, which model maps, which model answers. Do not build an attack harness from it.

See @concepts/cross-model-latent-handoff-security.md for the defensive rules.
