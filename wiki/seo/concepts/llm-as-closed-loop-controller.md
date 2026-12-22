---
title: Language models as closed-loop controllers
type: concept
maturity: draft
related:
  - sources/arxiv-llm-agent-battery-fast-charging-2611.18140.md
  - sources/arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.md
updated: 2026-12-22
---

## Raw Concept

Question this page answers: what changes when a language model is a controller rather than a predictor?

From arXiv 2611.18140 (battery fast-charging).

## Narrative

Three differences from the "LLM as predictor" pattern.

**Actions, not estimates.** The model emits an executable control action, so an error is an action taken, not a number on a page.

**Response in the loop.** It observes the resulting state and adjusts. The training corpus has to be state-action-response trajectories, not input-output pairs.

**Two-stage training.** Supervised fine-tuning first teaches the semantics of the domain and a feasible starting policy; policy optimisation then trades off competing objectives (throughput, degradation, constraints). SFT alone tends to produce plausible but objective-blind actions.

The reported result is longer cycle life than conventional and optimisation-based baselines at matched throughput, across five chemistries — in simulation only.

The transferable caution applies to any agentic control lane in this workspace: a simulation-grounded proof of concept is not a field result, and the gap between them is where most of the risk sits.

[OPEN QUESTION 2026-11-16] Whether the policy transfers to real cells with ageing, sensor noise and thermal variation is untested here.

**Same pattern in an EDA loop (2026-12-21, `[TENTATIVE]`).** AgenticDTCO uses an LLM controller in each round of a chip design–technology co-optimization search. The controller reads measured results and the remaining budget, then chooses which candidates to probe, which cell libraries to complete, and which designs to evaluate. With this loop, 30 system evaluations reach hypervolume close to the preset-rule loop at 90, with 71.4% less total time. The domain is hardware, not SEO; the shared idea is the LLM as a round-by-round decision maker over tool results. See @sources/arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.md.

## Snippets

> "a simulation-grounded proof of concept for using LLM agents as sequential decision makers."
