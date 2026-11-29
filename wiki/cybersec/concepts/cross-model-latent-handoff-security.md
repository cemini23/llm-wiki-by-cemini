---
title: "Cross-model latent handoff security — a cached context crosses the safety boundary"
type: concept
tags: [llm-security, multi-agent, kv-cache, prompt-injection, alignment]
keywords: [CHASM, latent handoff, KV cache transfer, mapper, HANDOFFGUARD, indirect prompt injection, safety alignment]
related:
  - sources/arxiv-cross-model-latent-handoff-chasm-2611.34278.md
  - entities/tools/chasm.md
  - concepts/indirect-prompt-injection-boundary.md
  - concepts/prompt-injection-detector-calibration.md
  - concepts/defender-centric-jailbreak-utility.md
  - concepts/llm-pentest-automation.md
  - "@ccc-wiki/concepts/budget-aware-multi-agent-routing.md"
maturity: draft
created: 2026-11-29
updated: 2026-11-29
---

## Raw Concept

Question: **when one model answers from another model's cached context, does its safety alignment still hold?** From arXiv:2611.34278 (CHASM), 2026-11-25.

## Narrative

A latent handoff is a cost optimization. Instead of sending a natural-language message, a source model sends its KV cache. A learned mapper rewrites that cache into the target model's space. The target decodes from it. This saves prefill compute and cuts tokens.

The security problem is simple. A model's refusal and its prompt-injection defense are read from its own internal representation of the prompt. In a handoff, the answering model never builds that representation. It inherits one that another model made and a mapper rewrote.

### Three parts, three surfaces

| Part | Role | Attack that exploits it |
|---|---|---|
| Source model | Encodes the input | An attacker-controlled source computes a hostile cache (J3) |
| Mapper | Translates the cache | Gradients flow end-to-end through it (J4) |
| Handoff chain | Moves the cache | Repeated model switches remap it (J2) |

A fourth surface is the input itself: a published jailbreak template (J1) or an injected instruction in fetched content (IPI). Each part can fail even when the standalone target model holds.

### What the numbers show

- Zero-shot jailbreaks gain up to +69.2 percentage points of ASR through the handoff. An untrusted source succeeds in all 24 settings.
- Mapper-aware GCG crosses 90% ASR on every target through one renderer. Ordinary GCG on the standalone target reaches at most 65.0%.
- Indirect prompt injection: Meta-SecAlign-8B goes from 0.4% native to about 30% through default mappers, and to 44.2% through SwaT (Chat), when a 3B subagent reads the page.

### The rule

The pipeline is only as robust as the agent that reads the content. If a strong model delegates reading to a weak model, the weak model's representation becomes the strong model's input. Alignment does not transfer with the cache.

### Defense

HANDOFFGUARD applies a low-rank correction to the mapped cache at the target. It restores refusal and brings attacker-controlled sources within 4.5 points of native ASR. Utility loss is negligible. A costly adaptive attack that fine-tunes the source model still succeeds, so the guard is a mitigation, not a proof.

### Residual risks

A mapped cache leaks the prompt. A mapper can be backdoored. Chains of handoffs erode the target model's capability.

### Enforced in `/route` since 2026-11-29

The cheap-routing kit now blocks this class of handoff. Trust classes: `none` may use a free model; `unknown` and `untrusted_input` cannot and stay on the lane baseline with a fresh prompt encoding; `action_binding` escalates to the hard lane. Verified at `agent-toolkit` commit `46a7719` — 111 checks passing, free branch unreachable when blocked. `[CONFIRMED]`

See @ccc-wiki/concepts/budget-aware-multi-agent-routing.md for the full four-tier table.

### Defensive design rules

1. Treat the source model and the mapper as part of the safety perimeter. Do not assume the hardening of the answering model covers them.
2. Do not let an untrusted or weakly aligned model produce the cache for a trusted one.
3. Verify that each model in a chain encodes untrusted content itself before it acts on it. See @concepts/indirect-prompt-injection-boundary.md.
4. Log every handoff. A cache that arrives from outside the trust boundary is an input event.
5. Keep a cache-guard correction where the deployment supports it, and re-test it after any source-model change.
