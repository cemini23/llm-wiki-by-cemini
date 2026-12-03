---
title: Workstation harness queue — v10.15 Track B
type: brief
related:
  - concepts/budget-aware-multi-agent-routing.md
  - sources/eval-v1014-url-19-caveman.md
  - sources/eval-v1014-url-02-design-md.md
  - sources/eval-v1014-url-08-ratchet.md
  - sources/eval-v1014-url-06-parallel-code.md
maturity: draft
created: 2026-12-03
updated: 2026-12-03
---

## Target

| Field | Value |
|---|---|
| Scope | Local workstation coding harness — hooks, skills, plugins, routers, rules |
| Batch | Eval v10.14 batch of 2026-12-03, re-graded under v10.15 Track B |
| Cap | **2 HARNESS_PILOT or HARNESS_EXTRACT per batch.** This batch spends both. |

## Summary

Eval v10.14 carried a blanket Workstation Harness Freeze, so every harness-flavoured item in that batch was capped at Context. v10.15 replaces the blanket freeze with a two-track rubric: Track A keeps the product verdict, Track B admits a small, capped number of harness items.

This queue holds the Track B admissions. **Nothing here installs a hook, plugin, skill or router yet.** These are briefs to be tested, not adoptions.

Track A verdicts are unchanged and live on the source pages. This file adds only the Track B disposition.

## Track B — admitted (2 of 2)

### 1. `caveman` — HARNESS_PILOT (1/2)

**Repo:** `JuliusBrussee/caveman` · Apache-2.0 · URL 19 in the batch.

**In scope, and only this:**
- local `trim-2` tool-output folding
- `caveman-browse` accessibility snapshots

**Explicitly out of scope:**
- the terse-prose prompt rules — they change model output style, which is a behaviour change, not a token saving
- the cloud Auto router — sends traffic to a remote service

**Why it is worth a pilot.** The bloat delta is likely net-negative if `caveman-browse` replaces heavier Playwright MCP calls for the same page inspection. That is the only substitution worth measuring.

**What must happen before adoption:**
1. A local cache-write check — confirm no prompt or page content leaves the machine.
2. A token bake-off against the current baseline, same tasks, measured cost per completed task rather than per token.

**Cross-link and the warning that governs it.** MultiVerse, ingested 2026-12-03, found **29.5% of agent attempts never ask the user**. Cost compression does not address that. A tool that makes runs cheaper can make a larger number of unguarded runs affordable, which is the opposite of the goal. Pilot `caveman` for retrieval cost only; do not let it near the trust path. See @sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md.

### 2. `design.md` — HARNESS_EXTRACT (2/2)

**Repo:** `google-labs-code/design.md` · Apache-2.0 · URL 2 in the batch.

**What it is.** A plain-Markdown repository convention for describing a design system to a coding agent. No daemon, no hook, no install — the agent reads a Markdown file.

**Why it earns an Extract slot.** The bloat delta is zero by construction. That is unusual in this queue and is the reason it is admitted: it costs nothing to hold and addresses a failure mode this workspace actually has.

**What it fixes.** Frontend agent drift on the Atlas101, atto and game-time surfaces: an agent restyles a page by guessing at intent because the design rules exist nowhere except in a person's head. A committed design convention gives the agent something to read.

**What must happen before adoption.** None required. Extract the convention's structure into each of the three repos as plain Markdown, and keep it out of any hook.

## Track B — watched, no brief staged

### `ratchet` — HARNESS_WATCH

**Repo:** `itsthecsguy/ratchet` · URL 8. **Blocker:** under a week old, one contributor, SPDX licence unverified. Too young to brief.

**Why it is interesting anyway.** It points at the same gap SudoBench measured: **ten frontier models fail 37–39% of authorized requests even with full authorization context supplied**. A prompt-side authorization check therefore cannot be the control. The control has to be deterministic and compiled from `CLAUDE.md` and `SKILL.md` into something enforced at runtime. If `ratchet` matures into that shape, re-evaluate it. See @cybersecurity-wiki/concepts/contextual-authorization-agent-benchmark.md.

### `parallel-code` — HARNESS_WATCH

**Repo:** `johannesjo/parallel-code` · MIT · URL 6. A local git-worktree plus inline diff-review runner. **Defer the pilot until after `caveman` and `design.md`** — the cap for this batch is already spent, and this one is the largest of the four.

**Why it is interesting.** It is a human-in-the-loop diff-review pattern, which is exactly what two measurements from 2026-12-03 argue for: **57% of passing agent fixes were not merge-ready**, and **29.5% of attempts never ask the user**. Both point at a review step that a person actually sees. See @concepts/budget-aware-multi-agent-routing.md.

## Not in this queue

The remaining 16 items in the v10.14 batch are Context or Pass and live only as source pages. Product routing for URL 11 (`socratic-tutor`) went to `briefs/flavororigins-upgrade-queue.md`. URL 13 (`caveling-2-mini`) is a Watch blocked on a Collectibles OCR bake-off.

## Boundaries

- No hook, plugin, skill or router is installed from this queue.
- No item here may touch the trust path. Routing trust rules live in `/route`, not here.
- Each pilot must name its measured baseline before it starts and its measured result before it is adopted.
