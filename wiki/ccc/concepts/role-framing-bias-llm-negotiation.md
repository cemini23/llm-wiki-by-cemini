---
title: "Role framing bias in multi-agent LLM negotiation"
type: concept
related:
  - sources/arxiv-2612.35473-multi-agent-negotiation-disentangling-role-based.md
  - concepts/agent-to-agent-negotiation-privacy.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: do LLM agents in a negotiation follow the assigned incentives, or do role labels carry social priors that change behavior?

From arXiv 2612.35473 (UCLA; Binghamton University).

## Narrative

Role framing bias in multi-agent LLM negotiation is the tendency of an LLM agent to change its strategy because of social priors attached to a role label, even when the game and its incentives stay fixed. The study uses a HARBORCO-style six-agent negotiation over five policy issues and varies only the role description: Baseline, Role-Agnostic identifiers, Ideological, Enhanced, and Counterfactual personas [Source: @sources/arxiv-2612.35473-multi-agent-negotiation-disentangling-role-based.md p.1, p.3]. Each variant runs 50 times across o4-mini, Gemini-3 Flash, Qwen3 8B, and Llama 3.3 70B [p.3].

The main result is that stronger reasoning models absorb the change without losing outcome quality. Gemini-3 Flash keeps agreement at 80-98%, average utility 15.81-18.03, and fairness 0.75-0.79 across role constructions [p.6]. Smaller models are more sensitive: Qwen3 8B agreement drops from 24% under Baseline to 2% under Counterfactual, and Llama 70B falls from 72% to 60% [p.6]. Average utility across all models also falls when the role is counterfactual [p.2].

Private scratchpads show negative sentiment toward other agents even when negotiation succeeds. Gemini-3 Flash shows more negative sentiment across all persona variants, while Role-Agnostic reduces it relative to Baseline; for o4-mini, negative mentions fall by 38-70 under Role-Agnostic versus 6-26 under Ideology [p.6]. Outcome metrics alone can mask that behavior. The practical rule is to inspect process signals and role construction, not only agreement or utility. Role validation uses gpt-5-mini and the model set is small; numbers are [TENTATIVE] [p.6].
