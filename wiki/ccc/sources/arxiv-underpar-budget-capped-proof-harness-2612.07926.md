---
title: "UnderPar — a budget-capped LLM agent harness for Lean proof optimization"
type: source
maturity: draft
read_status: read
updated: 2026-12-08
related:
  - concepts/measurement-gated-agent-harness-optimization.md
  - concepts/prompt-cache-aligned-context-management.md
  - concepts/token-economics-and-prompt-caching.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | UnderPar: A Budget-Capped LLM Agent Harness for Lean Proof Optimization |
| Authors | Xinyu Guo, Zelin Zhao, Cassie S. Mitchell, Yongxin Chen (Georgia Institute of Technology) |
| arXiv | 2612.07926 [cs.AI] |
| Venue | NeurIPS 2026 Workshop on AI for Verifiable Coding; Lean Refactor Arena, closed-source track |
| File | `arxiv-2612.07926-underpar-a-budget-capped-llm-agent-harness-for-l.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.07926-underpar-a-budget-capped-llm-agent-harness-for-l.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 15 |
| URL | https://arxiv.org/abs/2612.07926 |
| Code | https://github.com/Xinyu-XC/underpar |
| Read status | read (method and measurement sections) |

## Narrative

Three golf agents propose Lean 4 proof patches, and none of them judges the result. The harness accepts a patch only if it compiles on every listed toolchain and raises the local score under the Arena formula. The model proposes. Deterministic code decides. [TENTATIVE: single report, competition entry]

The score is a price list, not a preference. Tokens and heartbeats are read against a reference proof, and the two toolchain terms are averaged. A proof that elaborates more slowly than the reference scores below zero on that term. The prompt states the two exchange rates (points per token, points per heartbeat), so the agent can judge whether a longer but cheaper closer wins. [Source: arxiv-2612.07926-underpar-a-budget-capped-llm-agent-harness-for-l.pdf p.2]

### Three design parts

**1. Delta conversation.** Within one cached conversation, each later turn sends only new information. The rest of the history stays in the cached prefix. Measured across two successive runs on the same 47 problems:

- Input tokens per call rose 24%.
- Mean input cost per call fell about 10%.
- Uncached input billed at the standard rate fell from 5,793 to 175 tokens per call.

**2. A rule-based search that calls no model.** Eight families of text edits run before the first model call. Each edit is kept only if Lean accepts it and the score rises. On 47 problems the mean score climbs from 33.2 to 39.8 at zero model cost. Two of the eight families give 44% of the improvements for 3% of the compiles.

**3. Category-specialized agents.** Six corpora (Strata, PhysLib, CSLib, ArkLib, LeanPool, PutnamBench), with stages, foci and prompts set per corpus. On 18 problems, four recipe variants differed by at most 1.7 points in overall mean score, but by up to 10.8 points in a three-problem category mean. Small categories are noisy.

### Result

Budget: US$3 per problem at OpenRouter list prices. Final submission: 47 proofs from the reported run plus 13 from earlier runs. Combined leaderboard score 84.71% (length reduction 74.04%, heartbeat reduction 80.08%, zero-shot 100%). [TENTATIVE: author-reported leaderboard figure]

### Why it matters for the harness lane

Three transferable lessons, in order of strength:

1. **Model-free work goes first.** Deterministic edits that a checker can accept or reject buy score before any token is spent. This is the general shape of a cheap pre-pass, not a Lean trick.
2. **Delta conversations pay even when they cost more tokens.** The bill follows uncached tokens, not total tokens. A context policy that looks worse on token count can win on cost.
3. **The gate must be outside the proposer.** The paper never lets the model score its own patch. This matches the measurement-gated pattern already recorded in this wiki.

The limit: the Arena formula is a closed, exact verifier. The paper does not claim the gate transfers to an open-ended task with no compile step.

## Snippets

> "The model proposes edits; it never judges them." [Source: arxiv-2612.07926-underpar-a-budget-capped-llm-agent-harness-for-l.pdf p.1]

> "Uncached input billed at the standard rate fell from 5,793 to 175 tokens per call." [Source: same file, p.1]

> "On 47 problems the mean score climbs from 33.2 to 39.8 at zero model cost." [Source: same file, p.1, paraphrase of Section 1.5]
