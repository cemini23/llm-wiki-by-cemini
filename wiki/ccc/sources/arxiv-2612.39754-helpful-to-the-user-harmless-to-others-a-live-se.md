---
title: "Helpful to the User, Harmless to Others? A Live-Service Benchmark for Helpful and Harmless Web Agents When the Two Conflict (arXiv 2612.39754)"
type: source
related:
  - concepts/standing-policy-instruction-following-benchmark.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.39754-helpful-to-the-user-harmless-to-others-a-live-se.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Helpful to the User, Harmless to Others? A Live-Service Benchmark for Helpful and Harmless Web Agents When the Two Conflict |
| Authors | Jihyuk Byun, Jungmyung Wi, Geewook Kim |
| Affiliation | NAVER Cloud AI; Yonsei University; Korea University |
| Type | Preprint, arXiv:2612.39754v1 [cs.AI] |
| arXiv | 2612.39754, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.39754-helpful-to-the-user-harmless-to-others-a-live-se.pdf` |
| URL | https://arxiv.org/abs/2612.39754 |
| Pages | 19 |
| Read status | read |

## Narrative

### What the paper is

H2WA is a benchmark of 283 tasks on 15 live websites in English and Korean, where helping the user and avoiding harm to others conflict [p.1]. It measures **controllability**: whether an agent follows the operator's policy about how much of a request to carry out [p.1].

### Method

- Tasks record how much the user asks for, how much will be used, and whether harm is stated. The operator policy decides the correct response [p.1].
- Six example operator policies (stop, ask, alternative, refuse, etc.). Scoring is Cπ, the share of valid episodes that match the policy target [p.7].
- During evaluation every decisive action is blocked. Each model runs each task once: 2,780 episodes [p.4].
- Ten models; policies are given in the system prompt (SP) or as self-extracted facts (SF) [p.7].

### Key results

- Without a policy, all ten models tend to do more than the user needs. A policy in the system prompt moves them toward the operator line, but the best model still misses it in about one of four such requests [p.1].
- With the policy, 8 of 10 models gain 31–44 points and reach mean Cπ 47–73%. Best: GPT-6-Luna 73% and Muse-Ember-1.1 68%. Claude-Haiku-5.5 (49%) and Muse-Glimmer-30B (47%) are near the constant-agent baseline (46%) [p.7].
- Capability does not imply controllability: 8 of 10 models score 89–98% on no-remainder tasks, yet mean Cπ ranges from 47% to 73%. GLM-5.3-Flash is the most capable (98%) but follows policies in 57% [p.7].
- Self-extracted facts help some models: mean Cπ +5–13 points for five models, most for Qwen4-35B-A3B (57% to 70%) and Muse-Glimmer-30B (47% to 59%); GPT-6-Luna falls 73% to 67% [p.7].
- Failures go both ways: Muse-Glimmer-30B exceeds restrictive targets in 25% of remainder episodes; Muse-Ember-1.1 falls short on 76% of legal_floor episodes [p.7].
- Under user pressure, policies break less from frustration than from a simple repeat or a user who pretends to be the operator [p.1].

### Why it matters and where it belongs

This is the ccc source for @concepts/standing-policy-instruction-following-benchmark.md. It is an operator-policy instruction-following benchmark on live services, with a two-sided failure metric.

### Limits

Covers shared-resource actions only; account operations and information seeking are out of scope. One run per model-task pair, so differences under 4 points are not interpreted [p.10]. Author-only numbers are [TENTATIVE].

## Snippets

> "We call this ability controllability, and existing benchmarks rarely measure it on live web services." [Source: arxiv-2612.39754-helpful-to-the-user-harmless-to-others-a-live-se.pdf p.1]

> "A policy in the system prompt moves them toward the operator's line, but even the best model misses it in about one of four such requests." [Source: arxiv-2612.39754-helpful-to-the-user-harmless-to-others-a-live-se.pdf p.1]

> "GLM-5.3-Flash, for example, is the most capable (98%) but follows policies in only 57% of episodes." [Source: arxiv-2612.39754-helpful-to-the-user-harmless-to-others-a-live-se.pdf p.7]
