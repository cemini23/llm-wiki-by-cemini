---
title: "The Harness: One Agent Harness for Anything that Acts (arXiv 2612.39739)"
type: source
related:
  - concepts/layered-code-policy-language-control.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.39739-the-harness-one-agent-harness-for-anything-that.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | The Harness: One Agent Harness for Anything that Acts |
| Authors | Sihan Xu, Zilin Wang, Hui Shen, Zhengjie Xu, Weiyang Jin, et al., Stella X. Yu |
| Affiliation | University of Michigan; Nanyang Technological University; EPFL; Princeton; University of Virginia; LMMs-Lab |
| Type | Preprint, arXiv:2612.39739v1 [cs.AI] |
| arXiv | 2612.39739, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.39739-the-harness-one-agent-harness-for-anything-that.pdf` |
| URL | https://arxiv.org/abs/2612.39739 |
| Pages | 36 |
| Read status | read |

## Narrative

### What the paper is

The Harness is an open platform that turns a foundation model into a policy for any embodiment: robots, desktops, and games [p.1]. Its control order is **code, then learned policy, then language model**: the model writes programs that perceive, act, and check their results; programs call learned action models as bounded skills; agent-written guards react without a model call; a fixed shield checks every command [p.1].

### Method

- Layer separation: a deliberative model writes code, a sequencing layer runs skills, and a reactive layer closes fast loops without model calls [p.2].
- Configuration supplies models, skills, tools, embodiments, and benchmarks [p.1].
- Two tiers: "Fast" wraps a trained policy (Simate-beta on robots, GUI-Owl-1.5-32B on OSWorld); "Max" compiles Python skill programs with SAM 3 perception and 14D joint control and uses no VLA [p.11].

### Key results

- **RoboDojo Fast:** 39.59 Score vs 33.95 for Simate-beta alone, at 3.3 model calls and $0.006 per episode; 12 tasks higher, 30 equal, none lower [p.11–12].
- **RoboDojo Max:** 72.12 Score (64.58% SR) across 34 non-Open tasks with zero runtime LLM calls, +26.77 over Fast's 45.35 [p.11–12].
- **OSWorld Fast:** 59.4% success on 361 tasks vs 46.4% for GUI-Owl-1.5-32B alone (+13.0 pp), at 18.7 model calls per episode. The GUI model was called in 5 of 361 episodes; 99.5% of successes come from programs over skills [p.12].
- **Minecraft:** completes the Ender Dragon in one attempt in 46 min 02 s with 0 deaths, 128 calls ($14.40), and a reflex-tree median response of 0.001 s vs 2.25 s for a model reply [p.1, p.12].

### Why it matters and where it belongs

This is the ccc source for @concepts/layered-code-policy-language-control.md. It is the clearest current example of moving the reactive loop out of the model and into agent-written code.

### Limits

The Max result is a compiled-program ceiling, not a controlled ablation, and uses private early-stop and calibration priors [p.18]. Learned skills are only as good as their training data; model-written code runs without oversight [p.18]. Author-only numbers are [TENTATIVE].

## Snippets

> "Every decision is ordered code, then learned policy, then language model." [Source: arxiv-2612.39739-the-harness-one-agent-harness-for-anything-that.pdf p.1]

> "In its Max setting, The Harness reaches 72.12 Score (64.58% SR) across all 34 non-Open RoboDojo tasks in four dimensions ... and achieves 59.4% success on OSWorld (+13.0 pp over 46.4% for the GUI policy alone)." [Source: arxiv-2612.39739-the-harness-one-agent-harness-for-anything-that.pdf p.1]

> "The compiled skill-program Max ceiling ... is separate from that controlled comparison: it represents a compiled-program design ceiling ... and is not a claim of verified Agent Track compliance." [Source: arxiv-2612.39739-the-harness-one-agent-harness-for-anything-that.pdf p.18]
