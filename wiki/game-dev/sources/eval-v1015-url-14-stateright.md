---
title: "Stateright — Rust model checker for state machines (Context)"
type: source
related:
  - concepts/travian-civ-browser-strategy-design.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | stateright/stateright |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki Repo and Prompt Evaluation v10.15 |
| URL | https://github.com/stateright/stateright |
| License | MIT |
| Stars / commits / issues | 1,923 stars (62 forks, 460 commits); last commit 27 Jul 2025; 7 open issues, 4 open PRs (including an open Rust 1.90 clippy fix, #86) |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

A Rust model checker and executable actor framework. It formally verifies distributed systems and state machines. It checks always safety invariants, sometimes nontriviality, and experimental eventually liveness. It also ships linearizability and sequential-consistency checkers, symmetry reduction, and a local Explorer web UI on port 3000 with a vendored MIT KnockoutJS.

The main difference from TLA+ and TLC: verified Rust actors execute directly over real UDP networks. You do not reimplement the system in a modelling language.

The evaluation grades the item Context. It is a genuine fit for deterministic state-machine checking in game-time: the tick, combat, and economy invariants of a Travian or Civ-style simulation. But the shipped game stacks are TypeScript and Python, not Rust. The harness verdict is NONE, because a Rust distributed-systems library does not generalise into a cross-project workstation tool.

This is a design reference, not a product integration. Read it for the property-based and model-checked state-space exploration pattern. Do not plan a Rust dependency.

The upstream is slow: the last commit is 27 Jul 2025, and the Rust 1.90 clippy fix is still an open PR.

See `@concepts/travian-civ-browser-strategy-design.md` for the game design that the checking pattern would apply to.
