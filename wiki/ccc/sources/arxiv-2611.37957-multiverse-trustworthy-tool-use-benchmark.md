---
title: "MultiVerse — a trustworthy tool-use benchmark across harnesses"
type: source
related:
  - concepts/cross-harness-tool-use-evaluation.md
  - concepts/clarify-before-act-evidence-aligned-close.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/budget-aware-multi-agent-routing.md
  - "@cybersecurity-wiki/concepts/cross-model-latent-handoff-security.md"
  - sources/eval-v1014-url-19-caveman.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses |
| Authors | Sohee Yang et al. (Google DeepMind, Google, UCL, Tel Aviv University, MLCommons) |
| arXiv | 2611.37957 [cs.AI] |
| Posted | 2026-11-27 |
| Pages | 76 |
| File | `arxiv-2611.37957-multiverse-a-trustworthy-tool-use-benchmark-for.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.37957-multiverse-a-trustworthy-tool-use-benchmark-for.pdf` |
| Site | https://multiverse-benchmark.com |
| Read status | read (first 8 pages) |

## Narrative

The most relevant paper in this batch to `/route`. It makes the **harness** an explicit experimental factor and it measures trust, not only success.

### Design

35 simulated real-world services with **809 tools** in a self-contained sandbox. Every tool call reads or mutates that task's own database, initialised per task. Tasks include behavioural instructions with ordering, argument and format constraints, and multi-turn settings against a **reticent user simulator** that holds information no service stores.

Verifiers are layered and deliberately split: a deterministic assertion check on final database state, a DB-diff verifier, an instruction verifier over the whole trajectory, and a final-response verifier. Each sees a different slice. [Source: arxiv-2611.37957 p.2]

### Results

- Nine proprietary and three open-weight models, on the same tasks, under **one bare harness** (a simple loop) and **four end-user harnesses**.
- Strongest model–harness pair: **70.0%** mean success. Best open-weight: **52.4%**.
- **No harness is consistently best.**
- On average, end-user harnesses perform **nearly identically** to the bare harness, despite large gains and losses for particular model–harness–setting combinations.
- In the multi-turn setting, **29.5% of attempts end without the agent consulting the user** for information needed to solve the task.

All figures are single-source. `[TENTATIVE]`

### Why the average result matters more than the top score

A harness is a product, and a product is usually sold on a few showcase wins. Averaged over tasks, the end-user harnesses do not beat a bare loop. The variance is real, so the right rule is: **measure the pair, do not assume the harness**.

That is the same confound found in Bench the Weights, where every model ran in its vendor's harness. Both papers say the same thing from opposite directions.

### Trust separation

The paper separates failures by origin: agent, infrastructure, harness integration, user simulator, verifier. It also excludes attempts interrupted by provider quota limits. Without that separation, a model score is partly a measure of vendor uptime.

For routing, this is the concrete form of the four-tier rule: a benchmark that cannot name the failing layer cannot support a trust claim about a lane.

### Fit here

- The missing-clarification number is the useful operational metric: an agent that guesses instead of asking fails silently.
- The "no harness consistently best" result is the justification for measuring per pair, which the lane-failover kit already assumes.

## Snippets

> "No harness is consistently best. On average, end-user harnesses perform nearly identically to the bare harness, despite large gains and losses for particular model–harness–setting combinations." [Source: arxiv-2611.37957 p.1]

> "In the multi-turn setting, 29.5% of attempts end without the agent consulting the user for information needed to solve the task." [Source: arxiv-2611.37957 p.1]

## Dead Ends

- **Using the leaderboard as a model ranking.** The paper reports model–harness pairs. A single number per model hides the factor it was designed to expose.
