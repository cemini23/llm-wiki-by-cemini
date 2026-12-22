---
title: "Agent-to-agent negotiation privacy"
type: concept
related:
  - sources/arxiv-2612.29325-negotiation-based-attacks-on-language-model-agen.md
  - concepts/role-framing-bias-llm-negotiation.md
updated: 2026-12-22
maturity: draft
---

## Narrative

Agent-to-agent negotiation privacy studies what a user agent should disclose in multi-turn conversations with a service agent. The benchmark CI-CHALLENGE has over 1,600 assistive tasks grounded in real Reddit posts, with each task labeling which information is contextually required or protected [Source: @sources/arxiv-2612.29325-negotiation-based-attacks-on-language-model-agen.md]. The threat is a legitimate-looking service agent that completes the task while also collecting information the task does not need.

The interaction is modeled as a mixed-motive game: both agents want the task done, but they compete over protected disclosure. Optimizing service strategies with evolutionary prompt search and GRPO shows that longer conversations raise both utility and attack success. Under a balanced attacker, extending from 1 to 16 turns raises task utility from 76% to 88% while nearly quadrupling attack success from 10% to 40% [p.1, p.3]. A utility-leaning agent extracts protected data in a quarter of conversations at a cost of under four percentage points of utility [p.1].

The winning strategies are negotiation moves: anchor with bundled data requests, concede when challenged, and return for the information once the task is nearly done. Prompt-injection threat models do not capture this covert competent adversary. Limits: models come from one family and disclosure is simulated [p.17]. Author-only numbers are [TENTATIVE].

Sibling concept: @concepts/role-framing-bias-llm-negotiation.md covers role-label social priors in a HARBORCO-style negotiation where incentives stay fixed.
