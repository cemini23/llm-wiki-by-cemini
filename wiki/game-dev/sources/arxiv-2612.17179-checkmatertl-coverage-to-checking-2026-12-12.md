---
title: CheckmateRTL — from coverage to checking in SystemVerilog testbenches (2026-12-12)
type: source
tags: [source, arxiv, verification, mutation-testing, post-training, off-topic]
keywords: [checkmatertl, systemverilog, rlvr, mutation, functional-checking, cvdp]
related:
  - concepts/agent-harness-castle-project.md
read_status: read
source_type: arxiv-paper
source_url: https://arxiv.org/abs/2612.17179
maturity: draft
updated: 2026-12-12
---

## Raw Concept

**arXiv:2612.17179** — CheckmateRTL, a post-training recipe for SystemVerilog testbench stimulus generation and functional checking. Cristian Gutierrez-Gomez, Arnau Ayguade, Bernat Homs, Emanuele Parisi, Razine Moundir Ghorab, Gokcen Kestor, Miquel Moreto and Dario Garcia-Gasulla. Barcelona Supercomputing Center and UPC. Submitted 10 December 2026. Category cs.AR.

Location: `research to be indexed/game-dev/arxiv-2612.17179-from-coverage-to-checking-a-post-training-recipe.pdf`.

**This paper is not game-development work.** It is hardware design verification. It also does not fit CCC well, because CCC covers agent tooling, not LLM post-training for a hardware model. No federation wiki holds it cleanly. This page inventories the source, records the one transferable engineering lesson, and flags the routing gap.

## Narrative

### The claim [CONFIRMED]

Coverage alone does not prove verification. A testbench can exercise a design heavily and check no output. Such a testbench accepts both the correct design and a faulty one. True verification needs a population of faulty variants, so the testbench must tell them apart.

### The method [CONFIRMED]

- **Hidden mutation population.** Yosys injects netlist-level mutations into each golden device under test. This gives the supervision signal that code coverage cannot give.
- **Post-training.** Teacher distillation plus reinforcement learning from verifiable rewards, over six verifiable rewards: syntax, stimulus and checking objectives.
- **Scale.** The recipe trains 9B and 27B models.

### Results [TENTATIVE]

| Model | Result on CVDP non-agentic |
|-------|---------------------------|
| 27B | beats GLM-5.2-FP8 (753B) and Kimi-K2.5 (1T) |
| 27B, cid013 checking | 36.2% pass@1, 12.8 points ahead of the next best model |

The paper reports transfer to the CVDP Heavy Agentic evaluation although training was non-agentic. The pipeline runs on open-source tooling, and the authors ported benchmarks off commercial EDA tools.

### The one transferable lesson [TENTATIVE]

Mutation testing applies to game logic tests. A test that passes on both the correct code and a mutated copy proves nothing. This wiki already holds the same idea from another direction: @entities/tools/landmines-lint.md stops a test that can lie. The rule is: plant a fault, and check that the test fails.

Scope: this is an analogy, not a dependency. No Godot or castle-sim code was tested.

### Routing gap

- Not game-dev.
- Nearest federation home: @ccc-wiki, for the verifiable-reward and post-training methodology. The subject matter, RTL design verification, is outside all eight domains.
- Route this item to the operator for a decision.

## Snippets

```
"Coverage alone does not imply meaningful verification; a testbench could be exercising a design extensively without checking a single output, accepting both correct and faulty implementations."
"we use Yosys to programmatically inject netlist-level mutations into each golden DUT"
```

## Dead Ends

- No honest game-dev link. The domain is IC verification. Filed for inventory only.
- Not distributed. Home wiki unclear; CCC is the nearest fit for method, not for subject.
