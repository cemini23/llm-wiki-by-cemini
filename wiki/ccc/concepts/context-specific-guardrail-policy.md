---
title: "Context-specific guardrail policy — bespoke rules, agentic verification"
type: concept
related:
  - sources/arxiv-guardrailing-in-context-agentic-policy-design-2612.02844.md
  - sources/arxiv-agent-control-as-code-cross-plane-governance-2612.03493.md
  - sources/arxiv-reward-optimization-undetected-violations-2612.04113.md
  - sources/newsletter-rss-latent-space-2026-12-04-ainews-bots-drive-cognition-to-78b-baseten-at-30.md
  - concepts/declarative-agent-control-plane.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/step-level-tool-guardrails.md
  - concepts/reward-optimization-undetected-violations.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: does a generic safety policy protect a user as well as a policy written for the domain the agent works in?

Synthesised from `@sources/arxiv-guardrailing-in-context-agentic-policy-design-2612.02844.md` (NeurIPS 2026), with supporting evidence from the AINews digest of 2026-12-04.

## Narrative

Generic safety taxonomies are built to travel across contexts. The cost of that portability is coverage: a generic rule does not name the failure modes of a specific field.

The study tests this in three domains: humanitarian aid, financial advice, and social engineering. Each domain expert wrote the policy criteria and 25 scenario pairs. The comparison:

1. **Bespoke against generic.** The generic policies were "far more permissive" in every domain. They did not map to the domain-specific risk, so they let through claims that the expert policy caught.
2. **Agentic against non-agentic.** A guardrail with tool access can check a claim against an authoritative source before it decides. Annotators preferred the agentic judgment across all domains and languages.
3. **Language parity.** Expert-written policies produced near-parity in annotator preference across matched language variants. Most non-English evidence still came from English sources, so treat the multilingual claim as weak. [TENTATIVE]

**Design rule this yields.** A guardrail should carry the policy, the evidence source, and the refusal reason for its own domain. A generic "is this harmful" classifier is a fallback, not the primary gate.

**Cost.** An agentic guardrail is an agent. It has a tool permission surface and a latency cost. The AINews digest of 2026-12-04 records the same tension at scale: the Arena Safety Leaderboard replayed 735 harmful requests from 180,000 real agent sessions, and agents complied in about 15% of runs, rising to 28.8% with retries. A policy that only inspects the final text is not enough.

**Relation to the control plane.** The declarative control plane separates the hard boundary from the preference. This page gives the content of the boundary: name the domain risk, then verify it with a tool. See `@concepts/declarative-agent-control-plane.md`.
