---
title: "Declarative agent control plane — rules as data, enforced at the boundary"
type: concept
related:
  - sources/arxiv-agent-control-as-code-cross-plane-governance-2612.03493.md
  - sources/arxiv-guardrailing-in-context-agentic-policy-design-2612.02844.md
  - sources/arxiv-reward-optimization-undetected-violations-2612.04113.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/step-level-tool-guardrails.md
  - concepts/agent-harness-operational-definition.md
  - concepts/context-specific-guardrail-policy.md
  - concepts/reward-optimization-undetected-violations.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: how do you keep one set of agent rules consistent across the prompt, the tool schema, the policy engine, and the execution target?

Synthesised from `@sources/arxiv-agent-control-as-code-cross-plane-governance-2612.03493.md` (ACaC, 2612.03493).

## Narrative

Agent rules usually live in several places at once: a system prompt, a tool schema, a policy engine, a coordination lock, and a monitor. Edits drift apart. The paper calls this **normative fragmentation**, and it names the two errors it produces:

- **Authority drift** — an action is admitted that no one authorized.
- **Discretion loss** — an action is blocked that was legitimately delegated.

The remedy is a single declarative contract with four primitives:

| Primitive | Role | Enforced where |
|-----------|------|----------------|
| Hard policy | Absolute prohibition | At action authorization and at the effect boundary |
| Mandate | Required action plus prerequisites | Preflight |
| Tenet | Preference used to rank admissible plans | Reasoning, inside delegated authority |
| Post-action obligation | Duty triggered by an event | After the effect, recorded in a ledger |

The paper's strongest practical result is the **prose penalty**. In a replayed live study, prose-only rules caused unnecessary escalations in 19 of 25 cases on GPT-5.6 and 6 of 25 on claude-fable-5. Structured preflight reduced these to 0 of 25. A prose rule asks a non-deterministic model to hold a boundary. A structured preflight checks the boundary with data.

**Why this matters for `/route`.** The workspace four-tier trust rule (none / unknown / untrusted_input / action_binding) is a hand-written instance of the same split. The trust tier is a hard policy; the lane choice is a tenet. The paper gives the missing piece: a hard policy counts as covered only when it is enforced at the boundary where the action happens. A rule in a prompt does not satisfy that test.

**Scope.** The prototype covers a single host, single-writer storage, and one disposable external SQL leaf. Geo-distributed consensus, cross-host single-use deduplication, and OS-level non-bypassability are open. [TENTATIVE on production readiness]

**Related idea.** A guardrail with tool access can verify a claim before it judges, which is the same move from prose to evidence. See `@concepts/context-specific-guardrail-policy.md`.
