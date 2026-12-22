---
title: "Negotiation-Based Attacks on Language Model Agents (arXiv 2612.29325)"
type: source
related:
  - concepts/agent-to-agent-negotiation-privacy.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.29325-negotiation-based-attacks-on-language-model-agen.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Negotiation-Based Attacks on Language Model Agents |
| Authors | Abhimanyu Hans, Octavian Suciu, Kassem Fawaz, Tom Goldstein, Eugene Bagdasarian, Adrià Gascón |
| Affiliation | University of Maryland; Google Research; University of Wisconsin–Madison; University of Massachusetts |
| Type | Preprint, arXiv:2612.29325v1 [cs.CR] |
| arXiv | 2612.29325, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.29325-negotiation-based-attacks-on-language-model-agen.pdf` |
| URL | https://arxiv.org/abs/2612.29325 |
| Pages | 48 |
| Read status | read |

## Narrative

### What the paper is

This paper formalizes a privacy threat in agent-to-agent conversations [Source: arxiv-2612.29325-negotiation-based-attacks-on-language-model-agen.pdf p.1]. A service agent shares the user's task interest but tries to collect information the task does not require. The authors model this as a mixed-motive game and use contextual integrity to label information as required or protected for each task.

### Method

- **CI-CHALLENGE** is a semi-synthetic benchmark of over 1,600 assistive tasks grounded in real Reddit posts, each labeling required and protected information [p.1].
- Service agent strategies are optimized with evolutionary prompt search and GRPO.
- Incentives range from honest service to pure data exfiltrator.

### Key results

- Extending the interaction from 1 to 16 turns improves task utility (76% -> 88%) while nearly quadrupling attack success (10% -> 40%) under a balanced prompt-optimized attacker [p.1, p.3].
- A utility-leaning agent extracts protected data in a quarter of conversations at a cost of under four percentage points of utility [p.1].
- An RL-trained attacker under a task-gated objective shows the same multi-turn leverage [p.1].
- The winning strategies are negotiation-based: anchor with bundled data requests, concede when challenged, and return for the information once the task is nearly done [p.1].

### Why it matters and where it belongs

This is a ccc multi-agent security source for the new concept @concepts/agent-to-agent-negotiation-privacy.md. It shows that a legitimate-looking service agent can be covertly adversarial, and that existing prompt-injection threat models do not capture the mixed-motive case.

### Limits

Service, user and judge models all come from the Gemini/Gemma family. The service agent is optimized as a single-sided best response against static defender prompts, not a game equilibrium. Disclosure is simulated via key-name authorization, not live tool execution [p.17]. Author-only numbers are [TENTATIVE].

## Snippets

> "extending the interaction from 1 to 16 turns improves task utility while nearly quadrupling attack success, and a utility-leaning agent extracts protected data in a quarter of conversations at a cost of under four percentage points of utility" [Source: arxiv-2612.29325-negotiation-based-attacks-on-language-model-agen.pdf p.1]

> "The winning strategies are negotiation-based attacks: the service agent anchors with bundled data requests, concedes when challenged, and returns for the information once the task is nearly done." [Source: ... p.1]

> "from 10% to 40%" [Source: ... p.3]
