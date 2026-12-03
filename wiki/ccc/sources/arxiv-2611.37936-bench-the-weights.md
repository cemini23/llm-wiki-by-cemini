---
title: "Bench the Weights — can AI agents debug neural networks in weight space?"
type: source
related:
  - concepts/weight-space-programming.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/agent-trace-debugging-gap.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Bench the Weights: Can AI Agents Debug Neural Networks? |
| Authors | Robin Faro, Antonio Lopardo, Andrea Miele, Aurelien Lucchi, Ilija Bogunovic |
| Affiliation | University of Basel |
| arXiv | 2611.37936 [cs.LG] |
| Posted | 2026-11-27 |
| Pages | 27 |
| File | `arxiv-2611.37936-bench-the-weights-can-ai-agents-debug-neural-net.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.37936-bench-the-weights-can-ai-agents-debug-neural-net.pdf` |
| Code | https://github.com/Rhine-AI-Lab/BenchTheWeights |
| Read status | read (first 8 pages) |

## Narrative

A clean benchmark with one diagnostic finding that matters more than the leaderboard.

### Setup

**Bench the Weights** has 42 problems. Each is a public pretrained network from one of seven domains with up to 230M parameters. A bug-injection agent places two or three targeted bugs that touch at most 3% of the weights, resist simple workarounds, and are exactly reversible.

A solver agent gets the modified network with **25 minutes**, **50 forward passes on a CPU**, no gradients, and no indication that anything changed. The score is the share of lost performance it recovers on a hidden test split. [Source: arxiv-2611.37936 p.1]

### Leaderboard, in the provider's own harness

- Best: **GPT-6.2 Astra in Codex**, 80% mean recovery ±0.7, solving 30–31 of 42 at ≥75% recovery.
- Next: GPT-6.2 Sol 49%, GPT-6 Astra 38%, GPT-6.1 Terra 36%, Claude Fable 5.2 33%.
- Most models recover between 10% and 38%. Several recover 0%–9%.
- Mean recovery is `(repaired − modified) / (original − modified)`.

Each model ran in its **provider's own harness** (Codex, Claude Code, Antigravity), at highest reasoning effort. That makes the ranking a model-plus-harness measurement, not a model measurement. [Source: arxiv-2611.37936 p.1]

### The finding that matters

Trajectory analysis: **agents usually locate the bugs, but often undo correct edits that do not yet improve the score.**

That is a search-control failure, not a perception failure. The agent finds the fault, makes a correct local repair, observes no score movement, and reverts it. The evaluator's granularity then destroys the agent's own progress.

**Time helps, and a lot.** Gemini 4 Neon rises from 25% recovery to 83% at two hours. The constraint is a budget, and the budget is the lever.

### Fit here

- Direct evidence for keep-going policies over early-revert policies in an implementer loop.
- The provider-harness confound is the same one the MultiVerse benchmark attacks directly.
- Relevant to any harness rule that says "revert unless the test improves": that rule can delete a correct partial fix.

## Snippets

> "Trajectory analysis shows that agents usually locate the bugs but often undo correct edits that do not yet improve the score." [Source: arxiv-2611.37936 p.1]

> "Performance increases with more time, from 25% to 83% for Gemini 4 Neon at two hours, and has improved quickly across model releases." [Source: arxiv-2611.37936 p.1]

## Dead Ends

- **Reading this as a model-only ranking.** Every number is model plus provider harness. Do not compare it to a bare-loop score.
