---
title: In-trajectory security obligations — review inside the coding agent
type: concept
related:
  - sources/arxiv-2612.37651-purpagent-integrating-security-reasoning-into-co.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: can security review live inside the coding agent's own trajectory instead of running as a separate post-hoc tool?

From PurpAgent (arXiv 2612.37651), evaluated on SusVibes (186 feature tasks, 79 CWE categories).

## Narrative

Post-hoc security review has three costs: the reviewer lacks the implementation context, findings arrive after the code grew complex, and the workflow depends on expensive frontier models. PurpAgent moves review into the coding loop and converts findings into **security obligations**.

The harness runs two checks. A first-step review classifies request intent and derives obligations before coding. A final-patch review builds coverage over every changed executable hunk, maps files to obligations, and returns a review to the original agent for repair. The repair stays in the same context, so it can preserve the intended functionality.

The numbers separate security gain from functional cost. SecPass (functional plus security) improved on all seven backends, +2.15 to +14.52 pp. The largest gain came with Claude Opus 4.6 (9.68% to 24.19%). But FuncPass fell for two backends (GPT-5.6 Sol 53.23% to 46.77%; Grok 4.6 57.53% to 51.61%), so the joint metric rises while function alone can drop.

The fine-tune reinforces the pattern: PurpAgent 27B reached 36.56% FuncPass and 17.74% SecPass, +11.29 and +6.99 pp over Qwen 3.6 27B. In a 20-task red-team study, Secure Apps rose from 35.0% to 55.0%.

The reusable rule: express review findings as obligations the coding agent can act on, and measure SecPass as the primary metric.
