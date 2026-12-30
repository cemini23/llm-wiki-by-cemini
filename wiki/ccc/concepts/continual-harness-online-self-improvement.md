---
title: Continual Harness — online reset-free harness self-improvement (K72 arXiv)
type: concept
tags: [concept, agent-harness, self-improvement, cross-wiki-route, k72]
keywords: [continual-harness, reset-free, harness-refiner, arxiv-2605.09998]
related:
  - sources/arxiv-agentic-harness-engineering-beta-2611.24924.md
  - sources/arxiv-beyond-weight-updates-evolving-agent-harnesses-2611.25380.md
  - sources/arxiv-2611.37759-human-steered-recursive-improvement.md
  - concepts/human-steered-recursive-improvement.md
  - concepts/requirement-centered-harness-evolution.md
  - concepts/harness-adapter-frozen-policy-specialization.md
  - sources/arxiv-continual-harness-self-improving-agents-2605.09998.md
  - concepts/code-as-agent-harness.md
  - concepts/self-healing-agent-sessions.md
  - concepts/agent-completion-verification-gates.md
  - concepts/cross-wiki-tool-eval-inventory.md
  - sources/trading-posts-compilation-25-2026-05-27.md
  - concepts/harness-updating-vs-benefit-nonmonotonic.md
  - concepts/muse-autoskill-skill-lifecycle.md
  - sources/arxiv-muse-autoskill-2605.27366.md
  - sources/arxiv-sia-harness-weight-updates-2605.27276.md
  - concepts/adaptive-auto-harness-open-ended-streams.md
  - sources/arxiv-adaptive-auto-harness-2606.01770.md
  - concepts/skilladaptor-step-level-skill-adaptation.md
  - sources/arxiv-skilladaptor-2606.01311.md
  - concepts/retrospective-harness-optimization-rho.md
  - sources/arxiv-retrospective-harness-optimization-2606.05922.md
  - sources/arxiv-self-upgrading-embodied-agents-2611.31117.md
  - concepts/rl-agent-labs-system-prompt-learning.md
  - concepts/time-series-native-agent-harness.md
  - sources/arxiv-timeclaw-contextualized-time-series-2606.05404.md
  - concepts/bayesian-posterior-guided-skill-evolution.md
  - sources/arxiv-bayesian-agent-posterior-skill-evolution-2606.08348.md
  - entities/tools/bayesian-agent.md
  - concepts/self-harness-model-specific-improvement-loop.md
  - sources/arxiv-self-harness-improve-themselves-2606.09498.md
  - concepts/skillhone-continual-skill-decision-history.md
  - sources/arxiv-skillhone-continual-skill-evolution-2606.08671.md
  - sources/arxiv-parthenon-law-self-evolving-legal-agent-2606.04602.md
  - concepts/harnessx-composable-evolution-foundry.md
  - sources/arxiv-harnessx-composable-harness-foundry-2606.14249.md
  - concepts/seagym-self-evolving-harness-evaluation.md
  - sources/arxiv-seagym-self-evolving-harness-eval-2606.17546.md
  - concepts/procedural-memory-transfer-after.md
  - sources/arxiv-metis-text-code-memory-2606.24151.md
  - sources/arxiv-procedural-memory-after-2606.23127.md
  - concepts/agentic-online-rl-self-evolving-systems.md
  - entities/tools/areal.md
  - sources/arxiv-next-gen-agentic-rl-self-evolving-2607.01120.md
  - concepts/verifiable-search-agent-environment.md
  - concepts/modular-instruction-memory-learnable-selection.md
  - sources/arxiv-miles-modular-instruction-memory-2607.06974.md
  - concepts/bounded-self-refinement-vs-rsi-taxonomy.md
  - sources/arxiv-recursive-self-improvement-survey-2607.07663.md
  - concepts/agent-optimizer-compounding-and-regression-control.md
  - sources/arxiv-agent-optimizers-compound-continual-learning-2607.14004.md
  - concepts/versioned-model-harness-continual-adaptation.md
  - sources/arxiv-macaron-v1-continual-learning-2608.09819.md
  - concepts/harness-repair-skill-consolidation.md
  - sources/arxiv-roboevo2-harness-policy-co-evolution-2611.34675.md
  - sources/arxiv-2612.46397-continual-self-improvement-for-personal-agents.md
maturity: draft
created: 2026-05-27
updated: 2026-12-30
cross-wiki-source: "@osint-wiki/concepts/continual-harness-online-self-improvement.md"
---

## Relations

- `@sources/arxiv-continual-harness-self-improving-agents-2605.09998.md` — CCC provenance stub
- `@concepts/code-as-agent-harness.md` — static harness design vs online refinement
- `@concepts/self-healing-agent-sessions.md` — recovery within session
- `@concepts/agent-completion-verification-gates.md` — verifier loops

Cross-wiki: `@osint-wiki/concepts/continual-harness-online-self-improvement.md` (canon).

## Raw Concept

K72 arXiv **2605.09998** — agents improve **prompts, sub-agents, skills, memory** from trajectories **without episode reset**. CCC routing stub; full synthesis on OSINT.

## Narrative

### Cemini mapping [TENTATIVE]

| Paper | Cemini analogue |
|-------|-----------------|
| Harness refiner | conductor reviewer, skill_audit, wiki log |
| Trajectory memory | stash + claude-mem |
| Co-learning | **Not deployed** on prod |

| Verdict | **REFERENCE** — pairs with K72 workflow posts on memory/harness |

**Peer (2026-06-07):** `@concepts/retrospective-harness-optimization-rho.md` (2606.05922) — single-round label-free harness update via self-preference; complements continual online refinement without requiring validation sets.

**Peer (2026-06-13):** `@sources/arxiv-parthenon-law-self-evolving-legal-agent-2606.04602.md` (2606.04602) — anti-leakage solver–evaluator–learner edits to Skills/Tools/Knowledge on scored legal matters; harness-only, no weight updates.

## Snippets

> "Online refinement from trajectories, not batch prompt-tuning."
> — [Source: @osint-wiki/sources/arxiv-continual-harness-self-improving-agents-2605.09998.md]
