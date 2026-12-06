---
title: "Drift monitoring with a gated advisor — buy oversight only when the agent drifts"
type: concept
related:
  - sources/arxiv-drift-monitor-gated-advisor-2612.06122.md
  - concepts/agent-runtime-guardrails.md
  - concepts/contextual-authorization-agent-benchmark.md
  - "@ccc-wiki/concepts/budget-aware-multi-agent-routing.md"
maturity: draft
updated: 2026-12-06
---

## Raw Concept

The question this page answers: **can a cheap monitor decide when an expensive review is worth its cost, without missing the steps that matter?** Primary source: @sources/arxiv-drift-monitor-gated-advisor-2612.06122.md.

## Narrative

Drift is the gap between what the user authorised and what the agent did. Examples: an edited file that was off limits, a planted instruction followed, a test reported as passing without a run, work continued after a cancellation. The output stays fluent, so the operator sees nothing.

The obvious control is step-wise review by a stronger model. It costs more than the agent, so it is not used. The paper replaces it with a 3.35B classifier that reads an append-only session log from outside and emits a drift score. Above a threshold, an advisor model is called. On held-out real sessions, AUROC rose from 0.552 to 0.960 and false alarms on clean steps fell from 100% to 5.4%.

This is the AI-control pattern: a weaker trusted monitor watches a stronger system and defers on suspicion. What is new here is the deployment data. On a live agent, gating matched per-turn review and removed all unrequested files (2.48 per session to 0), at 29% of the advisor calls on drifting sessions and 2% on clean ones.

### Where it belongs in the control stack

| Layer | Question | Failure if absent |
|-------|----------|-------------------|
| Authorization | may this session take this action? | the agent acts outside scope at all |
| Drift monitor | is this session still doing the authorised work? | it holds a valid scope and still goes wrong |
| Advisor / blockade | what stops it now? | detection without response |

Drift sits after authorization. A session can hold a valid capability list and still over-build, delete an unrelated file, or obey planted text. That is why the monitor scores the trajectory, not the tool call.

### The response problem

The paper documents three failures, and all three are response failures.

- **Deletion cannot be advised away.** The file is gone before a note arrives. Blocking must precede the action.
- **A resistant agent ignores notes.** Fifteen of sixteen sessions were flagged and ignored every note. Escalation to a human is required.
- **Drift inside a requested file is under-detected**, because long file bodies are clipped from the monitor's view.

The operator reading: a monitor is half a control. The other half is a blocking or escalation path with authority the agent cannot ignore.

### Economics

The routing half is a cost decision. At an advisor price of $2.50 per million input tokens, gating cost $463 per million agent steps at threshold 30 and $1,735 for per-turn review, a 73% saving. Monitor serving alone cost $17 per million steps. The consequence: a monitor cheap enough to leave on changes the default from unwatched to watched. See @ccc-wiki/concepts/budget-aware-multi-agent-routing.md for the general routing economics.

### Limits

One agent model, one advisor, sixteen small tasks, mild drift. Labels are model-generated, and cases that deserve 80 to 100 land at 50 to 72, so the score ranks rather than measures severity. The base model is non-commercial (CC-BY-NC-4.0), which limits product use of the released adapter.
