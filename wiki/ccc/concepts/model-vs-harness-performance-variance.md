---
title: "Model versus harness variance — when each one moves the score"
type: concept
related:
  - sources/arxiv-shellbench-model-vs-harness-2611.32946.md
  - sources/arxiv-2610.32483-when-agents-fail-model-or-harness-who-s-to-blame-2026-10-27.md
  - sources/newsletter-rss-latent-space-2026-11-24-ainews-jensen-is-back-and-openai-shows-its-pretr.md
  - sources/newsletter-rss-latent-space-2026-11-25-ainews-gemini-4-neon-marks-gdms-full-return-as-a.md
  - sources/newsletter-rss-latent-space-2026-11-25-ainews-math-proofs-are-landing-faster-than-we-ca.md
  - concepts/agent-harness-operational-definition.md
  - concepts/model-harness-six-responsibilities.md
  - sources/arxiv-coding-agents-over-edit-2611.34875.md
  - concepts/coding-agent-over-edit-necessity.md
  - sources/newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md
  - sources/arxiv-2611.37936-bench-the-weights.md
  - sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md
  - sources/arxiv-2611.37528-coding-agents-are-zero-shot-coordinators.md
  - sources/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md
  - concepts/cross-harness-tool-use-evaluation.md
  - concepts/minimal-single-tool-agent-harness.md
  - concepts/coding-agent-policy-synthesis.md
  - concepts/agent-code-review-economics.md
  - sources/newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md
  - sources/newsletter-rss-latent-space-2026-11-30-how-canva-competes-in-the-ai-era-models-evals-mc.md
  - sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md
  - sources/arxiv-generalist-terminal-use-agents-aviation-event-extraction-2612.04222.md
  - sources/arxiv-spatialdarwin-harness-evolution-spatial-reasoning-2612.04338.md
  - sources/arxiv-pqcmigrate-bench-post-quantum-migrations-2612.06106.md
  - sources/newsletter-rss-latent-space-2026-12-04-deep-dive-on-grok-bot-10-lauren-tan-matt-palmer.md
  - sources/newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md
  - sources/newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md
  - concepts/terminal-agent-evidence-extraction.md
  - concepts/frozen-policy-harness-evolution.md
  - concepts/backward-compatible-migration-benchmark.md
  - concepts/private-test-set-leaderboard.md
  - sources/newsletter-rss-latent-space-2026-12-10-ainews-the-race-for-the-personal-superintelligen.md
  - sources/newsletter-rss-latent-space-2026-12-09-ainews-nano-banana-3-editability-is-all-you-need.md
  - concepts/harness-token-cost-attribution.md
  - sources/newsletter-rss-latent-space-2026-12-12-ainews-gpt-63-astra-openais-11th-birthday-gift-i.md
  - sources/arxiv-2612.17241-fm-pochi-32b-fully-open-imo.md
  - sources/arxiv-assay-testing-harness-edits-2612.17171.md
  - sources/newsletter-rss-latent-space-2026-12-12-ainews-trace-act-tracks-open-weights-downloads.md
  - sources/newsletter-rss-latent-space-2026-12-10-inside-lovable-engineering-the-13b-vibe-coding-m.md
  - sources/newsletter-rss-latent-space-2026-12-15-ainews-openais-skydive-makes-for-10x-26x-faster.md
  - sources/newsletter-rss-latent-space-2026-12-16-ainews-gpt-63-unshreds-paper-and-shreds-minds.md
  - sources/arxiv-2612.35428-intellect-4.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: for a given task class, how much of the score comes from the model and how much from the harness? Synthesised from ShellBench (2611.32946), the "When Agents Fail" framework (2610.32483), and two Latent Space digests.

## Narrative

The workspace has carried a strong "harness over model" claim, taken mostly from coding benchmarks. The newer evidence splits by task class.

**Everyday tasks: model dominates.** ShellBench runs 12 models across 5 harnesses on 100 household-level tasks. Harness means sit in a 3-point band: 42.87 to 45.23. Model scores span 18.8 to 62.5. Model choice explains most of the variance. The paper states this directly.

**Coding and tool-heavy tasks: harness can dominate.** Artificial Analysis reports a within-model spread of about 13 points across harnesses on one coding benchmark. GLM scores best in Claude Code and worst in Codex. The "When Agents Fail" framework (2610.32483) ranks harnesses by cross-model fit with gaps of more than 20 points, from OpenCode at 87.5 to Deep Agents at 64.2.

**Per-pair effects are real even when means are flat.** In ShellBench, DeepSeek V4.1 Flash loses about 10 points between Claude Code and Codex. Claude Fable 5.2 loses 5 points between Hermes and OpenClaw. A flat harness mean hides these pairs.

**A second coding datum, 2026-11-25.** A community benchmark ran 7 local Qwen 3.8 builds fully
autonomously on one RTX 5090. The author reports OpenCode at about 50% on FrontierHarness against
DSH Creator at about 63%, and calls those numbers a floor rather than a best case. That is a 13-point
harness gap on a coding task class, from a source that is not the harness vendor. It matches the
workspace's own verdict on OpenCode: rejected for a `/route` mid-lane swap.

**Harness co-evolution pays.** CoEvoBench reports that model-harness pairs improve mostly through harness edits, not training. Qwen3.8-27B adapted to the Pi harness gained 16 points on Terminal-Bench 2.1 at half the tokens.

**Reading rule.** Ask which task class before trusting either extreme. For everyday assistant work, pick the model. For long tool loops, the harness and the model-harness pair decide the result. Report the pair, not the model alone.

**Status.** ShellBench is one paper by an author group that also ships one of the harnesses under test. The Artificial Analysis and CoEvoBench items are newsletter reports, not papers read here. [TENTATIVE]

### Update 2026-12-12

**Cost per completed task is the honest unit.** GPT-6.3 Astra scores 67.3% on
Terminal-Bench 4.1 against 65.8% for Fable 5.2, at $4.40 per task against $49.98. A 1.5-point
score difference comes with an 11x cost difference. Microsoft MAI Code 2.1 keeps the same
score as GPT-6.2 Astra at max (53 on the Coding Agent Index) for $0.52 per task against
$5.12, while taking 208 turns against 51. Turns and tokens are not the same unit as cost.
Vendor and reviewer numbers. `[TENTATIVE]`

**Scores at equal benchmarks can hide a harness gap.** The same digest reports the XON
result: with model and tasks fixed, harness work cuts a 12-turn session cost by 51%. The
model is not the only lever even when the benchmark table holds the model constant.

**Sandbagging the separation test.** FM-Pochi-32B publishes weights, data, code,
checkpoints, and its inference harness as separate artefacts. It is the only system in its
comparison table that separates model from harness, and it earns 17 of 20 assessment
points; the next best earns 12. The lesson: a harness claim is only checkable when the
harness ships apart from the model.

**Harness gains do not yet compound.** A study reported in the 2026-12-12 AINews issue
tracks every generation and finds no compounding across generations. Treat single-round
gains as real and multi-round gains as unproven. Compare
`concepts/agent-optimizer-compounding-and-regression-control.md`.

**Harness co-training moves the score-cost frontier.** INTELLECT-4 is trained inside Prime Agent as an RLM. With weights held fixed, it scores 71.6% on a Terminal-Bench subset in Prime Agent at $0.067 mean cached episode cost, versus 66.7% in Claude Code at $0.192 and 63.0% in Pi at $0.054. This is a vendor report with one model and one benchmark subset; treat as `[TENTATIVE]`. See @sources/arxiv-2612.35428-intellect-4.md.

**Selection needs a verifier that can fail.** Lovable reports that with 100 agents on one
problem, every candidate that fails to compile drops out, and then the signal is gone. The
same point appears in ASSAY: a pass on a rerun can credit an edit that never fired
(`concepts/state-located-harness-edit-testing.md`).

## Four 2026-12-03 additions

**A tool-use benchmark that made the harness a factor, and found it flat on average.** MultiVerse ran 12 models under one bare loop and four end-user harnesses. No harness was consistently best, and end-user harnesses averaged **nearly identically** to the bare loop, despite large per-combination gains and losses. The 13-point coding gaps above are consistent with this: the gaps are real per pair, and the mean is not a ranking. See @concepts/cross-harness-tool-use-evaluation.md.

**A minimal harness that beat the big ones, with a tier caveat.** Freehand reports a ~200-word prompt, one bash tool and a cost meter beating Codex, Claude Code and Gemini CLI in all 11 settings with frontier models, at +5.1 points and 49% lower cost — with the caveat that **first-party harnesses win again with lower-tier models**. That converts a general claim into a ratio: minimal wins when the model is strong. See @concepts/minimal-single-tool-agent-harness.md.

**Provider harnesses confound the ranking.** Bench the Weights ran 19 models each in its vendor's harness. GPT-6.2 Astra in Codex recovered 80%; most models recovered 10% to 38%. The spread is a model-plus-harness spread, and the paper does not separate the two.

**A coding harness that beat research algorithms.** A zero-shot coordination paper reached state of the art on two MARL benchmarks with an off-the-shelf coding harness plus self-play feedback, where the previous generation of single-pass LLM policies failed. The harness supplied iteration the model did not.

**Reading rule, unchanged.** Report the pair. The new evidence is that the pair's mean over tasks is often unremarkable even when individual pairs differ by 20 points, so the mean is the honest summary and the pair is the decision unit.

## Snippets

> "Model scores account for most of the variation across the full comparison, but some harnesses change individual model scores substantially." [Source: `arxiv-2611.32946-shellbench-what-matters-more-for-ai-agents-model.pdf` p.1, retrieved 2026-11-25]
