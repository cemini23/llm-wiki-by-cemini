---
title: "MeterRouter — budget-aware dynamic routing for multi-agent systems"
type: source
related:
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/timeout-cascade-cost-aware-routing.md
  - concepts/llm-routing-deepseek-openrouter-failover.md
  - entities/skills/route.md
  - concepts/agent-toolkit-routing-research-backlog.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | MeterRouter: Budget-Aware Dynamic Routing for Multi-Agent Systems |
| Authors | Yue Xu, Leikun Yin, Ruiming Min, Yufeng Lai, Justin Andrew Johnson, Sitao Luan, Xiaotong Shen |
| Affiliations | University of Minnesota, Databricks, Mila, University of Montreal |
| arXiv | 2611.34327 (cs.AI) |
| File | `arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf` |
| Retrieved | 2026-11-26 |
| Pages | 31 |
| URL | https://arxiv.org/abs/2611.34327 |
| Read status | read (abstract, method, results, ablation) |

## Narrative

The paper builds a router that assembles a multi-agent system per query under a **monetary budget**. It is the closest published match to what the `/route` lane does by hand: pick a role, pick a model, pick the connections, and stop when the money runs out.

**The routing policy.** MeterRouter constructs an arbitrary DAG one agent at a time, in a fixed decision order:

1. **Terminate** — checked first, because stopping depends only on the remaining budget.
2. **Role** — chosen from a role pool (manager, coder, critic, verifier, analyst, and others).
3. **Backbone** — chosen from the affordable model set for that role.
4. **Incoming edges** — chosen against already-built agents, scanned in reverse order.

The order follows where cost arises. Role comes before backbone because the capacity an agent needs depends on the role. Backbone comes before edges because reading a predecessor costs roughly `input_price × predecessor_output_tokens`, and the edge head sees that length vector. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.4, p.6]

The policy is a small GRU network, not a frontier LLM. A frozen Sentence-BERT encoder turns the query into a vector. The log budget and a "meter" vector enter every decision head. The meter holds four shares: budget spent, budget remaining, agent slots used, agent slots left. Model embeddings also encode the input and output price, so a backbone is represented by what it costs as well as by its description. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.5]

**Training.** Two stages:

- **Stage 1 — SFT.** The router imitates successful execution graphs from a template pool.
- **Stage 2 — group-relative RL.** A Dr. GRPO variant tunes the whole policy. The reward favours a correct answer and penalises spend and overrun.

The utility is `U(Q,B,ξ) = S(Q,ξ) − γ·C(ξ)/B`, where `S` is 1 for a correct answer, `C` is realised cost, and `B` is the budget. The ratio `C/B` is what makes the same model work at any budget: the penalty is relative, not absolute. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.4, p.7]

**The budget mechanism.** Two enforcement layers run on a deliberately conservative byte-based estimator:

- **Affordable backbone set.** A model is admissible only if its floor cost, plus a reserve for one successor, fits the remaining budget. If the set is empty, the step terminates. If no model is affordable before the first agent, the query is flagged as budget-blocked with no model call. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.6]
- **Priced completion cap.** The remaining money becomes a hard cap on completion tokens for the call about to be issued. The cap tightens for agents whose output will be re-read downstream. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.6]

Measured budget compliance is **at least 99.98% in budget** at every tested budget level. The authors attribute the rare overruns to one byte estimate shared across models that count input tokens differently. Per-model tokenization would make the bound exact. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.10]

**Measured gain.** Five benchmarks (Omni-MATH-2, MMLU-Pro, MuSR, BBEH, MBPP+), three model tiers (gpt-oss-20b, gpt-oss-120b, MiniMax-M3), at most 5 agents:

| Method | Avg accuracy | Cost per query (×10⁻³ $) |
|---|---|---|
| MasRouter (strongest baseline) | 66.80% | 14.15 |
| LLM-Debate, gpt-oss-120b | 66.70% | 10.13 |
| **MeterRouter** | **66.72%** | **2.56** |
| Vanilla gpt-oss-20b | 45.18% | 0.14 |

MeterRouter matches the strongest multi-agent router on accuracy and costs about 5.5× less, which the abstract states as **82% lower cost**. It is the most accurate method on MuSR (72.2%) and MBPP+ (86.6%), and its weakest benchmark is BBEH. It sits on the Pareto frontier of all five benchmarks and of the overall average. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.1, p.8, p.9]

**Ablation — where the gain comes from.** Removing the RL stage drops average accuracy from 66.72% to 57.34% at about the same cost (2.55 vs 2.56 ×10⁻³ $). Freezing the topology and learning only model allocation costs 7.03 to 7.51 points, more than twice the 3.19-point drop from using a single backbone. So graph construction carries most of the gain, and model allocation adds the rest. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.9, p.10]

**How the budget changes the shape.** Higher budgets buy different things on different tasks. On Omni-MATH-2 the router mostly keeps the 120b model and adds agents: mean team size rises from 1.22 to 3.13 as the budget rises from 5×10⁻³ to 5×10⁻² $. On MMLU-Pro team size stays near 1.4, and the money instead buys a stronger backbone: MiniMax-M3 share rises from 59% to 93%. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.10]

The agent cap matters little (65.85% to 66.72% across caps of 4, 5, 6), because the learned stop fires before the cap in most runs.

**Limits.** All numbers come from one paper on public benchmarks with a three-model pool from one cloud provider. The router is trained per benchmark. The authors say the code will be released, so reproduction is `[OPEN QUESTION 2026-11-29]`.

## Snippets

> "We introduce MeterRouter, a budget-aware dynamic router that incrementally synthesizes a collaboration graph by selecting each agent's role, LLM, incoming connections, and termination conditioned on the query and a per-query monetary budget." [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.1]

> "Across five benchmarks and a three-tier LLM pool, MeterRouter is (1) accurate, achieving performance comparable to the strongest MAS; (2) economical, reaching that accuracy at 82% lower cost than the strongest MAS router … and (3) controllable, adapting its spending to the specified budget while rarely exceeding it." [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.1]
