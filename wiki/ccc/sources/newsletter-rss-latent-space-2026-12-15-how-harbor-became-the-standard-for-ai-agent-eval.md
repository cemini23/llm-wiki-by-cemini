---
title: "Latent Space — How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest (2026-12-15)"
type: source
related:
  - concepts/harness-as-eval-artifact.md
  - concepts/benchmark-maintenance-debt.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-15-how-harbor-became-the-standard-for-ai-agent-eval.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest |
| Author/Publisher | Latent Space |
| Type | Newsletter, RSS free tier (podcast episode notes) |
| Published | 2026-12-15T21:51Z |
| URL | https://latent.space/p/how_harbor_became_the_standard_for_ai_agent_evals_alex_shaw_manifest/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-15-how-harbor-became-the-standard-for-ai-agent-eval.md` |
| Read status | read |

## Narrative

This capture is the episode summary for a Latent Space podcast with Alex Shaw, cofounder of
Manifest, the company behind Harbor. Shaw is also one of the team behind Terminal-Bench.
The page has no transcript; it carries the episode summary, chapters and links. `[Source: newsletter-rss-latent-space-2026-12-15-how-harbor-became-the-standard-for-ai-agent-eval.md]`

### Adoption

The episode connects Harbor's growth to Terminal-Bench. When the hosts went to a Harbor meetup in
February, it was standing room only. At NeurIPS, Harbor Index contributor Xiangning Lin noted
that university labs were using the same tools as frontier labs to build their own benchmarks.

`[TENTATIVE]` Since recording, Alex Shaw and cofounders Ryan Marten and Andy Konwinski
announced a $60M seed round for Manifest and opened Harbor Hub to everyone. Shaw put Harbor at
500 trillion tokens a week during the interview. By launch his estimate passed 600 trillion. The
show notes also mention what $400M a week in token spend measures and when to start post-training.

### What a Harbor task is

Shaw walks through a Harbor task: the sandbox where an agent does the work, and the verifier
that decides whether it passes. The episode covers:

- From one model call and a diff on SWE-bench to a whole computer on Terminal-Bench.
- How to run hundreds of isolated trials in parallel.
- What changes when the user in an eval is another model.
- A live walkthrough of a math task in Harbor Hub.
- How to catch an agent reward hacking the reward hacking check.
- Turning "this sucks" into a rubric the next agent can use.
- Xiangning Lin's $3K-$10K estimate for one high-quality eval task.
- How to stop an expensive eval early when a model is losing.

### The cheating test

The hosts' favorite failure mode came when the team asked an agent to cheat. The agent solved
the task honestly, then pretended to cheat to satisfy the instruction. This is a grader test:
the verifier must separate a real pass from a claimed one. `[TENTATIVE]`

The episode is sponsored by Atlassian. swyx discloses that he is an angel investor in Manifest.

## Snippets

> "Our favorite failure mode came when the team asked an agent to cheat. It solved the task honestly, then pretended to cheat to satisfy the instruction."
> [Source: newsletter-rss-latent-space-2026-12-15-how-harbor-became-the-standard-for-ai-agent-eval.md]

> "Alex put Harbor at 500 trillion tokens a week during the interview. By launch, his estimate had passed 600 trillion."
> [Source: newsletter-rss-latent-space-2026-12-15-how-harbor-became-the-standard-for-ai-agent-eval.md]

> "Xiangning Lin’s $3K–$10K estimate for a single high-quality eval task"
> [Source: newsletter-rss-latent-space-2026-12-15-how-harbor-became-the-standard-for-ai-agent-eval.md]

> "When we went to a Harbor meetup in February, it was standing room only. At NeurIPS, Xiangning Lin, a Harbor Index contributor, pointed out that university labs were using the same tools as the frontier labs to build their own benchmarks."
> [Source: newsletter-rss-latent-space-2026-12-15-how-harbor-became-the-standard-for-ai-agent-eval.md]
