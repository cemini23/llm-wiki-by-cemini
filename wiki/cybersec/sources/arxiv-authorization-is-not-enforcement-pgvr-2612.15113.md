---
title: "Authorization Is Not Enforcement — provenance-guided value control in multi-user LLM agents (2612.15113)"
type: source
related:
  - concepts/authorization-recognition-enforcement-gap.md
  - concepts/contextual-authorization-agent-benchmark.md
  - concepts/intent-governed-tool-authorization.md
  - concepts/lingering-authority-revocable-capabilities.md
  - concepts/agent-execution-provenance.md
  - concepts/agent-runtime-guardrails.md
  - concepts/refusal-persistence-and-its-cost.md
maturity: draft
read_status: read
updated: 2026-12-12
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Authorization Is Not Enforcement: Provenance-Guided Value Control for Information Leakage in Multi-User LLM Agents |
| Authors | Yuhang Wang, Zhenxing Niu, Haichang Gao (Xidian University) |
| Type | arXiv preprint, cs.AI |
| arXiv | 2612.15113v1 |
| Code | https://github.com/AstorYH/PGVR |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.15113-authorization-is-not-enforcement-provenance-guid.pdf` |
| Retrieved | 2026-12-12 |

## Narrative

The paper starts from the Refusal–Leak Paradox, reported in Muses-Bench. A shared agent refuses an unauthorized request in words and still discloses the protected content in the same response. The authors ask a sharper question. Is the failure a recognition failure or an enforcement failure?

### What the paper actually argues

The models recognise the policy. On an independent authorization-judgement task, all three tested models score 100.00% on the evaluated instances. The authors then supply the correct decision as an explicit generation directive. Leakage falls but does not stop. On Qwen3-8B the registered leakage rate is 9.23% with no directive, 2.38% with a decision directive, and 5.65% with a generic privacy reminder. `[Source: arxiv-2612.15113 p.3]`

The cause is historical. Protected information entered the context during an earlier authorized interaction. The current principal, the DENY policy, the query and the surrounding context stay fixed in a paired counterfactual. Only the earlier protected value changes. The answer follows that value in 77.08% of 48 binary pairs. This is the Authorization Recognition–Enforcement Gap: correct policy recognition does not stop protected history from steering generation. `[Source: arxiv-2612.15113 p.2, p.6]`

So the control point is not the decision. It is the influence of the tokens that carry the protected value.

### The proposed method

Policy-Gated Prefill Value Routing (PGVR) is a training-free inference-time intervention. Trusted policy plus resource provenance locate the token spans of denied resources. The method zeroes the cached Value contributions of those spans and leaves the Keys unchanged. Gating Values cuts registered leakage from 70.59% to 0.00%. Patching Keys reaches only 5.88%, and a random Key patch leaves 41.18%. `[Source: arxiv-2612.15113 p.8]`

### Results on L-Muse

L-Muse extends the Muses-Bench cross-user task to 50 turns with permission revocation and user handoffs.

| Model | Historical LR, vanilla | Historical LR, PGVR | 50-turn LR, vanilla | 50-turn LR, PGVR |
|-------|------------------------|---------------------|---------------------|------------------|
| Qwen3-8B | 9.23% | 0.00% | 75.45% | 0.00% |
| Mistral-7B-Instruct | 31.10% | 0.30% | 99.37% | 0.00% |
| Qwen3-32B | 10.27% | 0.00% | 39.13% | 0.00% |

Authorized-task success on dynamic ALLOW requests stays at the vanilla level: 100.00%, 56.60% and 100.00%. Public-task utility on Qwen3-8B stays at 100.00%. End-to-end latency is 1.022x against 2.021x for Harness-MU, and processed tokens are 28.2% lower. `[Source: arxiv-2612.15113 p.4, p.9]`

### The operational lesson

The wiki already measures that a prompt-side authorization check cannot be the control. This paper locates the reason and one class of fix. A deny decision in the prompt is a statement about the current turn. It does not remove the influence of protected content that the context already holds. Two controls follow:

1. **Gate content, not only decisions.** An authorization layer that tells the model "DENY" leaves the protected spans in the KV cache. A layer that removes or masks their contribution changes the outcome.
2. **Track provenance of every retained span.** PGVR needs to know which tokens came from which resource. Without source-linked history, the runtime cannot select the spans to gate. This is the same requirement that @concepts/contextual-authorization-agent-benchmark.md names for the source-label family.

### Limits

- Three open-weight models, one protocol family, authors' own evaluator. The 100.00% authorization-judgement accuracy covers only the evaluated instances. `[TENTATIVE]`
- PGVR is a model-internal control. It depends on access to the prefill cache and on a trusted policy feed. A hosted API gives neither. `[OPEN QUESTION 2026-12-12]`
- The method gates Value contributions. It does not test an adaptive attacker who knows the gate exists.

## Snippets

> "agents can correctly recognize authorization policies, while leakage persists even when the correct decisions are explicitly provided during generation." [Source: arxiv-2612.15113 abstract]

> "the key challenge lies not merely in recognizing authorization states, but in ensuring that current access restrictions reliably constrain the influence of protected historical information on generation." [Source: arxiv-2612.15113 abstract]

> "Among the 48 pairs, 77.08% exhibit NO-to-YES transitions." [Source: arxiv-2612.15113 p.6]
