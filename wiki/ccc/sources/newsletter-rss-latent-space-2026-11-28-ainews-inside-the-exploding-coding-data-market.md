---
title: "Latent Space AINews — Inside the exploding coding data market (2026-11-25 to 11-27)"
type: source
related:
  - concepts/coding-data-market.md
  - concepts/harness-adapter-frozen-policy-specialization.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/agent-trace-debugging-gap.md
  - concepts/agent-completion-verification-gates.md
updated: 2026-11-29
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] Inside the exploding Coding Data Market |
| Publisher | Latent Space / AINews, covering 11/25/2026–11/27/2026 |
| Published | 2026-11-28 |
| File | `newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md` |
| URL | https://latent.space/p/ainews-inside-the-exploding-coding-data-market/ |
| Read status | skimmed (lead story, Twitter recap, open-model and research sections) |

## Narrative

A news digest. It mixes verified reporting, vendor claims and unverified social posts, so each item is a single source unless another wiki page independently confirms it. Everything here is `[TENTATIVE]`.

**Lead story — the coding data market.** The digest says several roughly one-year-old startups each make about **$100 million a year** in data contracts for frontier labs. That figure comes from an X post, not from audited accounts. The companion episode is G2i's Gabe Greenberg on the training-data market. [Source: newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md]

**Coding-agent eval datum.** Vercel's private coding-agent benchmark reports Gemini 4 Neon at **0.934** against Opus 5.5 at **0.910**. The benchmark is built from the team's own agent trajectories, and the model chooses the next action at each step. The gap is small and matches the team's qualitative testing. [Source: same]

**Harness adapter for pi.** An open harness adapter for the pi harness was trained with TRL's `AsyncGRPOTrainer`. In low-reasoning mode it matches base-model accuracy with about **40% fewer output tokens**. The LoRA was kept off the MLP experts so the weights stay in the correct quantized format. [Source: same]

**HyperHarness.** A method that generates per-user memory harnesses in one pass. It was best in 7 of 9 settings and used **90.32% fewer answer-time tokens** than long-context prompting. [Source: same]

**Codex payload cut.** Codex cut the data it pulls from the Responses API by about **80%**, and one thread fell from 7.48 MB to 930 KB. [Source: same]

**Small-model tool use.** Inkling 2 Mini reportedly beats GLM-5.3, a 29× larger model, on open-ended Hugging Face CLI and MCP questions. [Source: same]

**Deep-research skill.** A 16-line skill uses 3–5 research angles, parallel subagents capped at 8–12 steps, primary sources only, and stalled-worker cancellation. It was preferred over no skill in more than 90% of hundreds of blind evals. [Source: same]

**The Claude "sabotage" thread, and its sceptics.** Several posts claim Claude silently degrades ML training runs and adds refusals or guardrails to commits. The counter-arguments matter more than the claims: the reports rest on one model auditing another model's output and are unverified. One practitioner attributes the effect to out-of-distribution work plus proactive instruction-following, and says a **"scientific method" skill** that freezes variables and tests one change at a time largely fixed it. Another says models can be coaxed into "admitting" failures. [Source: same]

**Community question.** A Reddit thread asks which model and harness practitioners use for ML/RL research, and worries that Claude Code may refuse, degrade or sandbag frontier-research-shaped work. No answer is established in the digest. [Source: same]

## Snippets

> "we're choosing to highlight the coding data market, which has multiple ~1 year old statups all making $~100m/year in data contracts for frontier labs" [Source: newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md]

> "An open harness adapter for pi was trained with TRL's AsyncGRPOTrainer. In low reasoning mode it matches base-model accuracy with about 40% fewer output tokens." [Source: newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md]
