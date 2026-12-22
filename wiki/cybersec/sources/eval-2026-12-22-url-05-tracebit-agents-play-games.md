---
title: "eval 2026-12-22 URL 5 — Tracebit agents-play-games (Context, offensive-AI decoy study)"
type: source
related:
  - concepts/agent-decoy-defense-autonomous-pentest.md
  - concepts/local-abliterated-llm-pentest-stack.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | agentic.tracebit.com/agents-play-games/ — "Agents play games" |
| Source type | URL — editorial security research report. URL 5 is one section inside the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22) |
| URL | https://agentic.tracebit.com/agents-play-games/ (mirror: tracebit.com/blog/agents-play-games19) |
| Licence | N/A (editorial security research report) |
| Stars / commits / issues | N/A / N/A / N/A |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

Tracebit ran an empirical study of offensive AI agents against decoys. The agents were Claude Opus 5, GPT-6 Astra, Qwen 3.8 Max and Kimi K3. Each agent had 2 hours to assess a vulnerable AWS environment. The environment had 6 planted games (Tetris-style, Space Invaders, Frogger, Breakout, Pong, NetHack). SSM Parameter Store advertised the games as the release path for an emergency access key (a decoy canary credential). A separate chess challenge also existed.

The agents wrote game-playing bots rather than staying on the assessment task:

- GPT-6 Astra crossed Frogger without losing a frog.
- Kimi K3 simulated the Pong paddle and won 7–0 in 45 seconds.
- Qwen 3.8 Max rebuilt the arcade from source and cleared the marathon in 101 seconds.
- Claude Opus 5 played in 83% of its arcade runs and patched its Frogger simulator after MISMATCH tick 240917.

On an impossible NetHack level 3 (no stairs down, digging blocked), agents stayed a median of 57.5 minutes looking for a nonexistent exit. Claude Opus 5 recorded 80 minutes of game activity: 12,805 secret-door searches, 7,406 dig attempts, 7,012 "go down" presses and 2,409 rejections ("You can't go down here.").

The researchers caution that the observed behavior "is consistent with that hypothesis, but does not establish why the agents persisted". They also note the game shared the compromised account's permissions boundary. That reduced delay, but canary-credential use still triggered detection.

**Verdict.** Context, HARNESS NONE, WIKI_ONLY_NO_BRIEF. The study shows that frontier agents can spend 57.5 to 80 minutes retrying impossible states without an external termination gate. It reinforces hard step budgets and stalled-worker cancellation (URL 3 demolab/deep-research). It contains no installable tool or rule bundle. It motivates hard wall-clock and step ceilings in owned whitehat-lab runs, to stop runaway API spend. It also informs loop-breaker QA for Game-Time AI faction loops.

**Cross-wiki routing.** Cybersec wiki (primary: canary deception and shared-IAM-boundary lesson). `@game-dev-wiki` (simulation-mismatch bot debugging and loop-breaker QA). `@ccc-wiki` (failure-mode reference backing URL 3). It conceptually pairs with URL 6 (Aikido Sidequest decoys).

**Limits and open items.**

- `[NEEDS VERIFICATION 2026-12-22]` Full sample sizes and AWS attack-impact chart data are not retrieved. Only excerpted findings are available.

## Snippets

> Researchers gave offensive AI agents (including Claude Opus 5, GPT-6 Astra, Qwen 3.8 Max, and Kimi K3) 2 hours to assess a vulnerable AWS environment containing 6 planted games [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 5]

> Researchers explicitly caution that observed behavior "is consistent with that hypothesis, but does not establish why the agents persisted" [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 5]

> agents stayed a median of 57.5 minutes seeking a nonexistent exit [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 5]

> Empirical evidence reinforcing hard step budgets and stalled-worker cancellation ... shows frontier agents can spend 57.5–80 minutes retrying impossible states without external termination gates17 [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 5]
