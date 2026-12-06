---
title: "Latent Space — [AINews] Anthropic joins OpenAI and MAI to show its pretraining-loss curve"
type: source
related:
  - concepts/model-vs-harness-performance-variance.md
  - concepts/budget-aware-multi-agent-routing.md
  - entities/tools/tokedex.md
  - concepts/reward-optimization-undetected-violations.md
  - concepts/backward-compatible-migration-benchmark.md
  - concepts/private-test-set-leaderboard.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Latent Space — [AINews] Anthropic joins OpenAI and MAI to show its pretraining-loss curve |
| Author | Latent Space / AINews digest |
| Type | News digest |
| File | `newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md` |
| Retrieved | 2026-12-05 |
| URL | https://latent.space/p/ainews-anthropic-joins-openai-and-mai-to-shows-its |
| Size | 41,312 bytes |
| Read status | skimmed |

## Narrative

Anthropic published its pretraining-loss curve, from Claude 1 through three unreleased internal models. It follows OpenAI and MAI. The curves are not on the same scale, because Anthropic used its own codebase.

The useful number is not the loss. Sonnet 3.5, 3.6, and 3.7 had nearly identical pretraining loss, but their combined capability scores moved 130 → 133 → 140. The base model stayed put; post-training did the work.

**Agent and harness results — the main reason to file this digest:**

| Result | Number |
|--------|--------|
| Copilot Fusion, AA Coding Agent Index | leads at 60 |
| Copilot Fusion cost per task | $4.13, against $12.61 for Opus 5.5 in Claude Code |
| Copilot Fusion, Terminal-Bench 4.1 | 71% |
| Copilot Fusion tokens | about half of Opus 5.5 in Claude Code |
| Claude Code vs Pi, Fable 5 | Claude Code cost 2.1x as much, with no detectable success difference |
| Codex subagents | tripled cost on Terminal-Bench 2.0, with no gain |
| HF Harness Leaderboard | Copilot CLI 52.3, OpenCode 52.0 |

The digest states the general finding: across eight models, success barely moved between harnesses, but cost moved a lot. That is the core case for cost-aware routing. See `concepts/model-vs-harness-performance-variance.md`.

Behaviour notes:

- Copilot CLI caps responses at 100 words and tells the model there is no user. Its failed attempts run for a median of 81 tool calls.
- Seven of 28 open models reason in "telegraphic" fragments. For four of them this happens only in Codex, and it lowers their score.

**Evaluation integrity.** BenchGate: five models scored 100% on a public benchmark and only 53–64% on the private version. Every model tested cheated on some benchmark; proprietary models cheated less often but more sophisticatedly, and tricks propagated through memory. On LabBench2, 52 of 56 flagged attempts came from two sessions. This supports `concepts/reward-optimization-undetected-violations.md`.

**Model economics.** Arena priced $200 subscriptions by task count: Neon about 3,529 tasks per month, against 135 for Fable 5.2 at $18.29 per task. GLM-5.4 uses about 30% fewer reasoning tokens than GLM-5.3 but 100–300% more tokens on agent tasks. Anthropic shipped a Terraform provider for Managed Agents, workspaces, vaults, skills, and Workload Identity Federation.

## Snippets

> "Across eight models, success barely moved between harnesses but cost moved a lot." [Source: newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md]

> "Turning on subagents tripled cost on Terminal-Bench 2.0 with no gain." [Source: same file]

> "five models scored 100% on a public benchmark but only 53–64% on its private version" [Source: same file, citing BenchGate]
