---
title: "PurpAgent: Integrating Security Reasoning into Coding Agents (arXiv 2612.37651)"
type: source
related:
  - concepts/in-trajectory-security-obligation-review.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.37651-purpagent-integrating-security-reasoning-into-co.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | PurpAgent: Integrating Security Reasoning into Coding Agents |
| Authors | Yifeng Ding, Zhe Wang, Haoyu Zhai, Xinzhuo Li, Xiaona Zhou, Ismini Lourentzou, Lingming Zhang, Gang Wang |
| Affiliation | University of Illinois Urbana-Champaign |
| Type | Preprint, arXiv:2612.37651v1 [cs.CR] |
| arXiv | 2612.37651, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.37651-purpagent-integrating-security-reasoning-into-co.pdf` |
| URL | https://arxiv.org/abs/2612.37651 |
| Pages | 11 |
| Read status | read |

## Narrative

### What the paper is

PurpAgent Harness is a coding-agent scaffold that treats security review as a default part of the coding trajectory, not a separate post-hoc step [p.1]. It translates repository evidence into explicit security obligations and returns them to the original coding agent. PurpAgent 27B is a Qwen 3.6 27B model fine-tuned on synthesized coding and security-review trajectories [p.1].

### Method

- Built on mini-SWE-agent; four parts: first-step review (classify intent and risk, derive obligations), final-patch review (build patch coverage over every changed executable hunk), review-guided repair, and final-patch review injection [p.1, p.3].
- Evaluated on SusVibes: 186 repository-level feature tasks covering 79 CWE categories, with separate functional and security tests [p.5].
- Seven backends: Claude Opus 4.6, Claude Opus 4.8, GPT-5.6 Sol, Grok 4.6, Qwen 3.6 27B, Qwen 3.8 27B, Muse Glimmer 30B [p.5].

### Key results

- SecPass improves on every backend: +2.15 to +14.52 percentage points (pp) over mini-SWE-agent [p.1, p.6].
- Largest gain with Claude Opus 4.6: SecPass 9.68% to 24.19%. Claude Opus 4.8 reaches the highest SecPass at 29.03% vs 25.27% [p.6].
- GPT-5.6 Sol +3.23 pp and Grok 4.6 +9.14 pp, but their FuncPass falls (53.23% to 46.77%; 57.53% to 51.61%) [p.6].
- PurpAgent 27B: 36.56% FuncPass and 17.74% SecPass, +11.29 and +6.99 pp over its base model [p.1].
- Third-party red teaming over 20 tasks: Secure Apps rises from 35.0% to 55.0%; Task Pass 20.0% to 25.0% [p.6].
- Ablation with Claude Opus 4.6: full configuration SecPass 24.19% vs 9.68% with both stages disabled [p.6].

### Why it matters and where it belongs

This is the ccc source for @concepts/in-trajectory-security-obligation-review.md. The useful idea is to convert review findings into obligations the original agent can repair inside its own context.

### Limits

The functional effect depends on the backend, and FuncPass falls for GPT-5.6 Sol and Grok 4.6 [p.9]. Author-only numbers are [TENTATIVE].

## Snippets

> "PurpAgent Harness improves the joint functional and security pass rate (SecPass) by 2.15–14.52 percentage points over mini-SWE-agent across seven LLM backends, while maintaining or improving the functional pass rate (FuncPass) in general." [Source: arxiv-2612.37651-purpagent-integrating-security-reasoning-into-co.pdf p.1]

> "The largest gain occurs with Claude Opus 4.6, where SecPass increases from 9.68% to 24.19%." [Source: arxiv-2612.37651-purpagent-integrating-security-reasoning-into-co.pdf p.6]

> "PurpAgent Harness increases the proportion of Secure Apps from 35.0% to 55.0% with PurpAgent 27B." [Source: arxiv-2612.37651-purpagent-integrating-security-reasoning-into-co.pdf p.1]
