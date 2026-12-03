---
title: "eval v10.14 URL 7 — bel.belfortlabs.com (Bel-0 FHE chat preview)"
type: source
related:
  - concepts/e2ee-consumer-cloud-threat-model.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | bel.belfortlabs.com — Bel / Bel-0 FHE Chat Assistant |
| Source URL | https://bel.belfortlabs.com/ |
| Type | Hosted web application — closed research preview |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | Cybersec wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-07-belfortlabs-bel.md` |

## Narrative

### What it is

A hosted web research preview by Belfort. It runs Bel-0 (Llama 3.1 8B) under Fully Homomorphic Encryption (FHE). The flow:

1. Prompts are encrypted locally in browser JavaScript.
2. Inference runs in the cloud on ciphertext.
3. Answers are decrypted client-side.
4. Conversation history stays local only.

Metrics: N/A. This is a closed web app with no public repository.

License: NOT FOUND. It is a closed hosted research preview, and detailed terms are unavailable.

### Revenue lens

- Revenue hypothesis: none today. The closed FHE research preview explicitly warns users not to submit real sensitive data. It publishes no SDK, API, pricing, or production SLA.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none. It is a conceptual privacy reference for the Cybersec wiki and a future Atto encrypted-compute landscape.
- Shipped-stack gap beaten: NONE — ALREADY COVERED. Atto achieves privacy with a local-first vault and local Antenati IIIF, without FHE overhead.
- Integration play: wiki-only.
- Improvement: tracks an applied FHE-LLM milestone, browser-encrypted Llama 3.1 8B inference, for cryptographic privacy intelligence.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: the Bel-0 preview is a notable demonstration of FHE inference on Llama 3.1 8B. It warrants a Context entry in the Cybersec wiki. However, it is closed-source and cloud-hosted, lacks published terms or pricing, and explicitly warns against submitting real sensitive data. That makes it ineligible for `Projects/atto` or any production pipeline.

The relation to @concepts/e2ee-consumer-cloud-threat-model.md is conceptual: E2EE protects data at rest and in transit, and FHE extends the same "the server cannot read it" property to computation. The threat model is shared; the maturity is not.

### Implementation notes

- License and local-first gate: CLOUD_LOCK_REJECT.
- Business risk: unverified cryptographic implementation. No license or terms published. The vendor explicitly warns against real sensitive inputs.
- [NEEDS VERIFICATION 2026-12-03]: latency per token. FHE scheme details. Whether Belfort plans to release open-source client encryption libraries or an API.

### Routing

Cross-wiki routing: Cybersec wiki primary. Minor privacy-compute note to the CCC wiki. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "explicitly warns against submitting real sensitive data" [Source: eval v10.14 URL 7, retrieved 2026-12-03]
