---
title: "Budget-aware multi-agent routing — money as an explicit constraint"
type: concept
related:
  - sources/arxiv-meterrouter-budget-aware-routing-2611.34327.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md
  - sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md
  - sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md
  - concepts/timeout-cascade-cost-aware-routing.md
  - concepts/llm-routing-deepseek-openrouter-failover.md
  - concepts/agent-code-review-economics.md
  - concepts/cross-harness-tool-use-evaluation.md
  - entities/skills/route.md
  - concepts/agent-toolkit-routing-research-backlog.md
  - concepts/decision-model-hybrid-agent-routing.md
  - "@cybersecurity-wiki/concepts/cross-model-latent-handoff-security.md"
  - entities/tools/ramp-ai-infra.md
  - sources/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md
  - sources/newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md
  - sources/eval-v1014-url-06-parallel-code.md
  - briefs/workstation-harness-queue.md
  - sources/arxiv-guardrailing-in-context-agentic-policy-design-2612.02844.md
  - sources/arxiv-agent-control-as-code-cross-plane-governance-2612.03493.md
  - sources/newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md
  - sources/newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md
  - entities/tools/tokedex.md
  - concepts/context-specific-guardrail-policy.md
  - concepts/declarative-agent-control-plane.md
  - concepts/private-test-set-leaderboard.md
  - "@cybersecurity-wiki/concepts/drift-monitor-gated-advisor.md"
  - concepts/ai-systems-engineering-four-bounds.md
  - "@gambling-wiki/sources/arxiv-2612-08681-llm-routing-auctions-specialists-generalists.md"
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: how does a router treat money as a hard constraint rather than a post-hoc report?

Synthesised from one source: `@sources/arxiv-meterrouter-budget-aware-routing-2611.34327.md` (2611.34327, MeterRouter).

## Narrative

Most routers rank options by an implicit cost term. **MeterRouter** makes the budget an explicit input. The caller passes a per-query dollar budget `B`, and the router must keep realised cost `C` at or below `B` while keeping accuracy high. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.4]

**Why this matters for `/route`.** The `/route` lane already does by hand what MeterRouter does by policy: pick a lane (easy / mid / hard), pick a model, and decide when to stop. MeterRouter supplies three things the manual lane lacks:

1. **A stopping rule.** Termination is evaluated first at every step, against the remaining budget. The policy learns to stop.
2. **A price-aware model choice.** Each model embedding includes its input and output price, so the router picks a backbone by cost as well as capability.
3. **A hard cap on the next call.** The remaining money becomes a completion-token cap, not just a warning.

**The three mechanisms, restated plainly:**

- **Utility with a relative cost term.** `U = S − γ·C/B`. Because cost is divided by the budget, one trained policy serves every budget. Sweeping `B` traces a whole cost–accuracy curve from one model.
- **Affordable set.** Unaffordable models are removed before the choice, not penalised after it. An empty set terminates the graph.
- **Priced cap.** The call about to be issued gets a token ceiling computed from the money left.

**Measured result.** At `B = 5×10⁻³ $` the router reaches 66.72% average accuracy against 66.80% for the strongest baseline, at 2.56 against 14.15 ×10⁻³ $ per query — 82% lower cost. It stays in budget for at least 99.98% of queries. [Source: arxiv-2611.34327-meterrouter-budget-aware-dynamic-routing-for-mul.pdf p.1, p.10]

**Where the gain comes from.** Removing RL drops accuracy 9.4 points at the same cost. Fixing the topology costs 7 points. So the topological construction, not just the model pick, carries most of the benefit. [Source: same p.9, p.10]

**Budget changes shape, not just size.** With more money, Omni-MATH-2 grows the team (1.22 to 3.13 agents) while MMLU-Pro upgrades the model (MiniMax-M3 share 59% to 93%). A fixed accuracy–cost preference cannot express this split. A per-query budget can. [Source: same p.10]

**Relation to the cascade.** The timeout cascade is a two-step, rule-based budget policy: cheap model first, escalate on failure. MeterRouter is the learned, multi-step version of the same idea. The cascade is cheaper to adopt; MeterRouter is stronger where the budget varies per query.

**Open question.** The paper does not test a heterogeneous provider pool with different tokenizers. Its own residual overruns come from that gap. Whether the method holds across vendors is `[OPEN QUESTION 2026-11-29]`.

## The safety cost this route does not measure

A cheaper lane is not free. CHASM, ingested the same day, shows that when one model answers from another model's **KV cache**, the second model never encodes the prompt, and its safety alignment does not transfer. Indirect-injection attack success rises from 0.4% to 44.2%; zero-shot jailbreaks gain up to 69.2 points. See @cybersecurity-wiki/concepts/cross-model-latent-handoff-security.md.

MeterRouter measures accuracy and dollars. It does not measure whether the cheaper path preserves the safety properties of the expensive one. Those are two different questions, and a router that optimises only the first can look better while being worse.

**Practical rule.** Route on cost only where the delegated work is not itself a trust boundary — summarising, extracting, re-ranking. Do not route untrusted content, or any step whose output binds an action, through a latent handoff to a model that never saw the original prompt.

This is `[TENTATIVE]`: the two papers study different systems, and nobody has measured attack success across a MeterRouter-style hop. The combination is a hypothesis worth testing, not a measured result.

### The four-tier rule as implemented

The `/route` kit now enforces this. Behaviour verified independently at `agent-toolkit` commit `46a7719` on 2026-11-29. `[CONFIRMED]`

| Trust class | Lane | Free tier | Model |
|---|---|---|---|
| `none` | `easy` | allowed | OpenRouter free → OpenCode Zen free → claude-ds Flash |
| `unknown` — no classification supplied | `easy` | **blocked** | claude-ds Flash baseline |
| `untrusted_input` | `easy` | **blocked** | claude-ds Flash, fresh prompt encoding, no cross-model KV-cache sharing, unless paired with an external action |
| `action_binding` | **`hard`** | blocked | escalates out of the easy lane |

Only `none` may reach a free model. `Test-RouteFreeModelAllowed` returns true for that class alone, so a missing or unrecognised classification fails closed.

**The asymmetry is deliberate.** Untrusted input keeps the easy lane and loses only the free tier; action binding escalates to the hard lane. Escalating *every* unclassified task would send every draft and rewrite to a premium model and the easy lane would stop existing. Blocking the free tier closes the money risk in both cases.

`untrusted_input` staying on the easy lane is consistent with CHASM only because the easy-lane baseline still encodes the prompt itself. A KV cache from a cheaper model must never stand in for that encoding — the model that acts must have read the untrusted content.

**Verification:** five test files pass, 111 reported checks with 0 failures, including 37 in `test-route-trust-tiers.ps1`. The free branch is structurally unreachable when blocked — the easy path is `if ($NoFreeTier) { … } elseif (free path)`, so no free call site is reachable with the flag set.

## What production routers did with the same idea

Three 2026-12-03 sources supply field evidence for a policy router.

### Ramp Router: reliability first, then cost

Ramp built its router in 2023 to fail over during provider outages. Because the coding agent sent every call through it, per-request tracking came free. That observability then enabled cost control and smart routing, and cut Ramp's own AI bill by **30%**. [Source: newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md]

The ordering is the lesson: **reliability, then observability, then cost**. MeterRouter starts at cost and treats reliability as a constraint. Ramp started at reliability and reached cost from the data it collected on the way.

Two cost levers from the companion episode:

- **Flex tiers.** OpenAI and Anthropic flex tiers are near half price at night and on weekends, with no guaranteed time-to-first-token. Ramp switches automatically and reports tier parity about half the time off peak.
- **A long-tailed spend curve.** A small set of features and models carries most of the bill. OpenAI Luna is about **50x cheaper at task level than Astra**, so hundreds of Luna users can cost less than a handful of Astra users. A few targeted interventions beat dozens of small tweaks.

Both are `[TENTATIVE]` — single interview source.

### Index parity is not budget parity

Amazon's Ergo matches GPT-6.1 Terra at medium reasoning on the Artificial Analysis index, but uses about **139K output tokens per task against about 11K for Terra**. Equal reported capability, roughly 12x the tokens. [Source: newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md]

A router that ranks on a capability index alone will not see that difference. Cost per task must be measured per lane, not read from a leaderboard.

### The harness is part of the lane

MultiVerse ran the same models under one bare harness and four end-user harnesses. **No harness was consistently best**, and end-user harnesses averaged close to the bare loop. So a per-lane cost figure is a model-plus-harness figure. See @concepts/cross-harness-tool-use-evaluation.md.

For `/route`, that is the measurement form of the four-tier rule: trust is per class of work, and the class must be measured with the harness that will run it.
