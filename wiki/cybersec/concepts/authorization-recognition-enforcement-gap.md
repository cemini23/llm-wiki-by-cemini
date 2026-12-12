---
title: "The authorization recognition–enforcement gap — a correct DENY does not remove the leak"
type: concept
related:
  - sources/arxiv-authorization-is-not-enforcement-pgvr-2612.15113.md
  - concepts/contextual-authorization-agent-benchmark.md
  - concepts/intent-governed-tool-authorization.md
  - concepts/lingering-authority-revocable-capabilities.md
  - concepts/agent-execution-provenance.md
  - concepts/refusal-persistence-and-its-cost.md
  - concepts/recognition-refusal-gap.md
  - concepts/agent-runtime-guardrails.md
maturity: draft
updated: 2026-12-12
---

## Raw Concept

The question this page answers: **if an agent recognises an access policy correctly, why does it still disclose protected information?** Primary source: @sources/arxiv-authorization-is-not-enforcement-pgvr-2612.15113.md. The counter-evidence baseline is @concepts/contextual-authorization-agent-benchmark.md.

## Narrative

The wiki holds a measured result from SudoBench. Ten frontier models fail 37–39% of authorized requests even when the runtime supplies the full authorization context. From that result the wiki derived a rule: enforcement belongs in the harness. The model can block a call, but it cannot make a missing call appear.

The December 2026 result is the mirror image of that rule. The model can also recognise a DENY correctly and still leak. This page records the second gap and the control that follows.

### Two gaps on one axis

| Gap | What the model does | What the control must do |
|-----|---------------------|-------------------------|
| Utility gap (SudoBench) | Refuses an authorized request, or fails to issue the call | Harness supplies the call; model-side context cannot fix it |
| Enforcement gap (PGVR) | Recognises DENY, states a refusal, and reproduces protected history | Remove the influence of protected content, not the decision |

The two are not alternatives. They sit at opposite ends of the same request. A system that only enforces decisions fails the first. A system that only improves recognition fails the second.

### The mechanism

Protected data enters the context through a legitimate interaction. The principal or the permissions change later. The tokens stay in the KV cache. In a paired counterfactual that varies only that earlier value, the answer follows it 77.08% of the time. An explicit DENY directive reduces leakage from 9.23% to 2.38% on Qwen3-8B, but does not reach zero. `[Source: arxiv-2612.15113 p.6]`

Gating the cached Value contributions of the denied spans reaches 0.00% on the same ladder, while a Key-side patch reaches only 5.88%. The finding is narrow but testable: the residual influence flows through Value, and it is separable from the policy statement.

### What it changes for a runtime

1. **A deny string is not a revocation.** Revocation must reach the retained context. This is the same object that @concepts/lingering-authority-revocable-capabilities.md describes at the capability layer.
2. **The runtime needs span-level provenance.** The gate needs to know which tokens belong to which resource. Without it, the control cannot select what to mask. @concepts/agent-execution-provenance.md supplies the required record.
3. **Long-horizon is where it hurts.** Vanilla leakage rises to 75–99% by 50 turns. A single-turn test understates the exposure.
4. **Model-internal controls have a deployment limit.** PGVR needs the prefill cache and a trusted policy feed. A closed API exposes neither, so the same logic must be approximated by memory partitioning or per-principal context isolation.

### How it sits beside the other refusal results

@concepts/recognition-refusal-gap.md shows that recognition of harm does not control compliance. This page shows the same shape for authorization: recognition of policy does not control disclosure. @concepts/refusal-persistence-and-its-cost.md adds the third case: a refusal itself changes later state. All three say one thing. A decision readout is not the boundary.

### Honest limits

- One paper, three open-weight models, the authors' own L-Muse protocol and evaluator. `[TENTATIVE]`
- The 77.08% flip rate comes from 48 pairs across 24 resource families. The confidence interval is wide.
- The outcome for a hosted model, a different cache architecture, or an adaptive attacker is untested. `[OPEN QUESTION 2026-12-12]`

## Snippets

> "the agent correctly identifies policy in an independent authorization judgment, yet may still disclose protected information even when the same restriction is explicitly provided during generation." [Source: arxiv-2612.15113 p.2]
