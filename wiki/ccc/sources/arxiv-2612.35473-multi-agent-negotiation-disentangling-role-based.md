---
title: "Multi-Agent Negotiation: Disentangling Role-Based Social Biases from Incentives in LLMs (arXiv 2612.35473)"
type: source
related:
  - concepts/role-framing-bias-llm-negotiation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.35473-multi-agent-negotiation-disentangling-role-based.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Multi-Agent Negotiation: Disentangling Role-Based Social Biases from Incentives in LLMs |
| Authors | Yanru Jiang, Jay Patel |
| Affiliation | University of California, Los Angeles; Binghamton University |
| Type | Preprint, arXiv:2612.35473v1 [cs.MA] |
| arXiv | 2612.35473, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.35473-multi-agent-negotiation-disentangling-role-based.pdf` |
| URL | https://arxiv.org/abs/2612.35473 |
| Pages | 17 |
| Read status | read |

## Narrative

### What the paper is

This paper studies whether LLM agents in negotiation follow the formal incentives of a game or social priors attached to assigned roles [Source: arxiv-2612.35473-multi-agent-negotiation-disentangling-role-based.pdf p.1]. It manipulates role framing while holding the game structure, payoff structure, and negotiation protocol fixed, so differences isolate role-associated social priors [p.1].

### Method

- A HARBORCO-style game with six agents, five policy issues, private preferences, and a fallback BATNA [p.1, p.3]. A seven-agent variant is also evaluated in the appendix.
- Five role variants: Baseline, Role-Agnostic (Stakeholder A-F), Ideological, Enhanced, and Counterfactual persona [p.3].
- Four models: o4-mini and Gemini-3 Flash (thinking enabled) as stronger reasoning models, plus open-weight Qwen3 8B and Llama 3.3 70B. Each role variant runs 50 simulation runs [p.3].
- Metrics: Success, Utility, Fairness, and Negotiation Sentimental Bias (NSB) from private reasoning scratchpads [p.3-4]. Role construction is validated with gpt-5-mini policy-stance elicitation [p.3].

### Key results

- Gemini-3 Flash keeps high agreement rates across role variants (80-98%), average utility 15.81-18.03, and fairness 0.75-0.79 [p.6].
- Qwen3 8B agreement falls from 24% under Baseline to 2% under Counterfactual; Llama 70B falls from 72% to 60% [p.6].
- Average utility across all evaluated models decreases when the role variant is counterfactual [p.2].
- Private scratchpads show negative sentiment toward other agents. Gemini-3 Flash shows an increase in negative sentiment across all persona variants, while Role-Agnostic shows a decrease relative to Baseline. For o4-mini, negative-mention counts fall more under Role-Agnostic (-38 to -70) than under Ideology (-6 to -26) or Counterfactual (-27 to +19) [p.6].

### Why it matters and where it belongs

This is a ccc multi-agent simulation source for the new concept @concepts/role-framing-bias-llm-negotiation.md. It shows that outcome-only evaluation can hide role-induced behavioral bias in agents assigned stakeholder roles.

### Limits

Role construction is validated with gpt-5-mini, which may have implicit biases [p.6]. The study uses a few specific models and may not generalize to other LLMs [p.6]. Author-only numbers are [TENTATIVE].

## Snippets

> "In particular, models with stronger reasoning capabilities alter their interactive strategies in response to role naming without compromising negotiation performance, whereas smaller models are more sensitive to role construction." [Source: arxiv-2612.35473-multi-agent-negotiation-disentangling-role-based.pdf p.1]

> "Gemini-3 Flash maintains high agreement rates across role constructions (80–98%) and consistently high average utility (15.81–18.03) and fairness (0.75–0.79)." [Source: arxiv-2612.35473-multi-agent-negotiation-disentangling-role-based.pdf p.6]

> "Qwen3 8B performs substantially worse across all three measures and is more sensitive to role construction, with its agreement rate falling from 24% under Baseline to 2% under Counterfactual; Llama 70B shows a moderate decline, from 72% to 60%." [Source: arxiv-2612.35473-multi-agent-negotiation-disentangling-role-based.pdf p.6]
