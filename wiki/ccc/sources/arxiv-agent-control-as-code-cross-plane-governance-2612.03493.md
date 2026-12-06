---
title: "Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance"
type: source
related:
  - concepts/declarative-agent-control-plane.md
  - concepts/context-specific-guardrail-policy.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/step-level-tool-guardrails.md
  - concepts/agent-harness-operational-definition.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance |
| Authors | Jun He, Deying Yu (OpenKedge Research) |
| arXiv | 2612.03493 |
| Type | arXiv preprint |
| File | `arxiv-2612.03493-agent-control-as-code-a-declarative-specificatio.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.03493-agent-control-as-code-a-declarative-specificatio.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 24 |
| URL | https://arxiv.org/abs/2612.03493 |
| Read status | skimmed (abstract, introduction, motivating example) |

## Narrative

Agent rules are scattered. A team writes them in a system prompt, a tool schema, a policy engine, a coordination lock, and a monitor. Independent edits break the link between these copies. The paper calls this **normative fragmentation**, and it names two opposite failures:

- **Authority drift** — the agent admits an action that nobody authorized.
- **Discretion loss** — the agent blocks an action that was legitimately delegated.

**Agent Control as Code (ACaC)** is a contract over four primitives, `N = (H, M, T, O)`:

| Primitive | Meaning |
|-----------|---------|
| `H` | Hard policies — absolute prohibitions |
| `M` | Mandates — required actions, with prerequisites such as a fresh approval |
| `T` | Defeasible tenets — preferences used to rank admissible plans |
| `O` | Post-action obligations — duties triggered by an event |

Three documents make the layer portable: the Normative Intermediate Representation (NIR), the Normative Execution Contract (NEC), and the Normative Reasoning Ledger (NRL). The reference implementation is called KedgeSpec.

The empirical result that matters for this workspace is the **prose penalty**. In a replayed live LLM study, prose-only rules caused unnecessary escalations: 19 of 25 cases on GPT-5.6 and 6 of 25 on claude-fable-5. Structured preflight removed them: 0 of 25. Cumulative feedback reached 60 of 60 authorized resolutions, against 11 of 60 for the baseline.

Verification is broad but bounded: native Cedar evaluation matched an independent oracle across 6,144 bounded states (5 of 5 defects caught), and TLA+/TLC model checking covered 11,114 states with zero violations. Four-process loopback execution recorded zero safety violations.

**Scope limits.** The prototype covers a single host, single-writer storage, and one disposable external SQL leaf. The authors list geo-distributed consensus, cross-host single-use deduplication, and OS-level non-bypassability as open. [TENTATIVE on production readiness]

**Why it matters for `/route`.** The four-tier trust rule (none / unknown / untrusted_input / action_binding) is a hand-written version of the same idea. The defensive counterpart is @cybersecurity-wiki/concepts/agent-runtime-guardrails.md. ACaC separates a hard boundary from a preference, and it requires the hard boundary to be enforced at the boundary where the action happens. That is the difference between a rule in a prompt and a rule in a gate.

## Snippets

> "normative fragmentation" causes "authority drift (admitting unauthorized actions) or discretion loss (blocking delegated ones)" [Source: arxiv-2612.03493-agent-control-as-code-a-declarative-specificatio.pdf p.1]

> "prose-only rules triggered unnecessary escalations (19/25 on GPT-5.6, 6/25 on claude-fable-5), structured preflight eliminated them (0/25)" [Source: arxiv-2612.03493-agent-control-as-code-a-declarative-specificatio.pdf p.1]
