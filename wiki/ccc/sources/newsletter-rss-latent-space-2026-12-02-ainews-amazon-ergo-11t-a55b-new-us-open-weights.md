---
title: "Latent Space AINews — Amazon Ergo 1.1T open weights, harness adapters"
type: source
related:
  - concepts/harness-adapter-frozen-policy-specialization.md
  - concepts/model-vs-harness-performance-variance.md
  - concepts/agent-code-review-economics.md
  - concepts/budget-aware-multi-agent-routing.md
  - concepts/agent-completion-verification-gates.md
  - concepts/minimal-single-tool-agent-harness.md
updated: 2026-12-03
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] Amazon Ergo 1.1T (55B active), new US open weights leader |
| Publisher | Latent Space (AINews roundup) |
| Published | 2026-12-02 |
| File | `newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md` |
| URL | https://latent.space/p/ainews-amazon-ergo-1-1t-a55b-new-us-open-weights-leader-beating-thinky/ |
| Read status | skimmed (lead items plus harness section) |

## Narrative

A model-release roundup. The ccc value is in three items: a cost-per-task contrast, a harness adapter replication, and a merge-readiness plugin.

### Ergo: same index score, very different token cost

Amazon released **Ergo** during re:Invent: 1.1T total parameters, 55B active per token, up to 1M tokens of context. Artificial Analysis scored it **38** on its Intelligence Index, the highest among US open-weights models in that comparison and seven points above Inkling 2 Small, behind Kimi K3.1 Pro.

On the overall index it matches **GPT-6.1 Terra at medium reasoning** — but uses **about 139K output tokens per task, against about 11K for Terra**. [Source: newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md]

That is roughly a 12x token cost for the same reported capability. Equal index score is not equal cost, and only one of the two numbers is on the leaderboard.

Serving: AWS advertises over 400 output tokens per second on Trainium3 at $1 per million input tokens and $3 per million output, with a limited Turbo preview at 2,200 tokens per second on Trainium3SR. The licence requires a separate agreement to offer Ergo as a model-as-a-service above $20M aggregate gross revenue over 12 months.

### Harness adapters keep replicating

- **Inkling-2-Mini Pi adapter:** Terminal-Bench 2.1 pass@3 rose from 56.2% to 70.8% at a one-hour budget, and the adapter matched the base model's one-hour score in 25 minutes. Qwen3.8-27B rose from 39% to 55% pass@1.
- Independent runs found working apps rose from 3 to 5 of 8 at lower tokens per app, though decode speed fell; a B300 test found 60% fewer output tokens with no degradation on raw API calls.

That is now a third independent report of the same effect in this batch.

### Agent tooling items

- **Codex Cloud** gained a browser and desktop, SSH, OIDC credentials, Tailscale networking, GitLab support, and HIPAA eligibility.
- **Antigravity terms reversal:** Google now allows calling the AGY harness from other harnesses; violations affect only AGY access, not the whole Google account.
- **agent-eval-loop plugin:** found that **57% of passing agent fixes were not merge-ready**. Tuning the setup raised Claude Code's merge-ready rate on Vue from 23% to 49%.
- **OpenRouter spend concentration:** the top model's share of US developer spend fell from over 60% to 18%.

All figures are aggregated from X posts and vendor pages. `[TENTATIVE]`

### Fit here

- The 57% merge-ready failure rate is the strongest single datapoint for a merge gate that is separate from a pass gate.
- The Ergo token ratio is a routing input: index parity does not imply budget parity.

## Snippets

> "Ergo matches GPT-6.1 Terra at medium reasoning on the overall index. It does so with about 139K output tokens per task, including reasoning tokens, compared with about 11K for Terra." [Source: newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md]

> "This plugin found 57% of passing agent fixes were not merge-ready. Tuning the setup raised Claude Code's merge-ready rate on Vue from 23% to 49%." [Source: same]
