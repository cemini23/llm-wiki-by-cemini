---
title: "NetHack+: A Configurable Environment for Long-Horizon Agent Research"
type: source
related:
  - concepts/agent-harness-castle-project.md
  - concepts/game-ai-rl-augmentation-shelf.md
  - entities/tools/codehack.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | NetHack+: A Configurable Environment for Long-Horizon Agent Research |
| Authors | Jonathan Liu, Alex L. Zhang, Seth Karten |
| Affiliation | Princeton University; Prime Intellect; MIT |
| Type | arXiv preprint, cs.CL |
| arXiv | 2612.06161v1 (3 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/game-dev/arxiv-2612.06161-nethack-a-configurable-environment-for-long-hori.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 23 |
| Read status | read |

## Narrative

NetHack is a hard long-horizon benchmark. Part of the difficulty is the game; part is poor infrastructure. The NetHack Learning Environment (NLE) can play only one game per process, because game state is spread over global variables. NLE therefore cannot save or restore state, and it cannot support checkpoint-based search.

NetHack+ is a refactored engine that fixes this. It adds:

- Save and restore of game state.
- Configurable game mechanics and difficulty — 17 settings.
- Custom observation and action interfaces, embedded in modern LLM harnesses (Prime Agent and Claude Code).
- Throughput of 2.1x NLE at 64 games per thread.
- Integration into Gym and Prime Intellect's Verifiers.

The paper also adds a metric, **BALmin**, to reward balanced progression in dungeon depth and experience. BALmax, the older metric, let an agent improve its score by descending without gaining experience.

Results:

| Setting | Result |
|---|---|
| Interface and harness optimisation | ~1.5x baseline BALmin |
| Prime-agent-explore, 30 attempts, full vision | 11.4% BALmin, 34.7% BALmax |
| Improvement over single-life baseline | 8.6x BALmin, 3.5x BALmax |
| Beat best-of-k at equal attempts | 1.6–2.8x |
| Fog-of-war | 6.0% BALmin, 30.9% BALmax (vs GPT-6 Astra 4.0% / 13.2%) |

Prime-agent-explore is an orchestrator that selects saved checkpoints and guides further exploration. The team also tests it on MiniHack, Crafter, and TextWorld, and reports the highest score on TextWorld.

**Relevance to game development: harness and benchmark only.** The paper has no castle-sim or Godot content. Two ideas transfer to the castle-sim agent harness:

- **Checkpoint-based search.** Let an orchestrator save states, try branches, and resume from a chosen checkpoint. This is a harness shape, not a game feature.
- **A progression metric that blocks a shortcut.** BALmin exists because BALmax rewarded an agent that skipped experience for depth. Any castle-sim acceptance metric should be checked the same way: an agent must not raise the score by taking the degenerate path.

The workspace filed CodeHack (a different NetHack agent tool) under this harness already. NetHack+ is a sibling infrastructure paper, not a tool to adopt. [Needs a repo and licence check before any use — none is stated in the abstract.]

## Snippets

> "We accomplish this by refactoring NLE to allow saving and restoring game state, configurable game mechanics, and custom observation and action interfaces embedded in modern LLM harnesses (Prime Agent and Claude Code)."
[Source: arxiv-2612.06161-nethack-a-configurable-environment-for-long-hori.pdf p.1]
