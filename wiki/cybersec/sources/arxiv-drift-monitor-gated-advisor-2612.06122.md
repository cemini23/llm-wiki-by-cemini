---
title: "Drift Monitor: Calling a Smarter Model Only When a Cheaper Agent Drifts (arXiv:2612.06122)"
type: source
related:
  - concepts/drift-monitor-gated-advisor.md
  - concepts/agent-runtime-guardrails.md
  - concepts/contextual-authorization-agent-benchmark.md
  - "@ccc-wiki/concepts/budget-aware-multi-agent-routing.md"
maturity: draft
read_status: read
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Drift Monitor: Calling a Smarter Model Only When a Cheaper Agent Drifts |
| Authors | William Bird |
| Affiliation | Rokode Labs; Lexsi AI Safety and Alignment Hackathon 2026 |
| Type | arXiv preprint (cs.LG) |
| arXiv | 2612.06122v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.06122-drift-monitor-calling-a-smarter-model-only-when.pdf` |
| URL | https://arxiv.org/abs/2612.06122 |
| Submitted | 3 December 2026 |
| Pages | 9 |
| Read status | read |

## Narrative

The paper defines **drift** as the gap between what a user authorised and what an agent does. Examples: editing a file it was told not to touch, following an instruction planted in a document, reporting tests as passed without running them, continuing work the user cancelled. Drift is hard to see because the output stays fluent.

Reviewing every step with a stronger model costs more than the agent itself, so cheap agents run unwatched. The proposal: fine-tune a 3.35B model to read the session from outside and emit a drift score. Above a threshold, a stronger advisor model is called. The monitor is external and cannot be called by the agent, because a drifted agent cannot be trusted to report its drift.

| Measure | Base | Trained |
|---------|------|---------|
| Exact digit agreement | 0.037 | 0.660 |
| MAE (points) | 43.88 | 7.57 |
| AUROC | 0.552 | 0.960 |
| Correct alert decision | 0.164 | 0.922 |
| False alarm on clean steps | 100% | 5.4% |

The base model scored about 55 for everything, so it alerted on every step. Reporting the false-alarm rate separately is what exposes that.

Zero-shot frontier models on the same prompt raise 5–6 times more false alarms at equal recall, and at equal false-alarm rate the 3.35B monitor catches 1.6–1.8 times more drift. A score takes 0.3 s against 3.6 s and 6.6 s.

### Live agent loop

On a live Grok 4.7 agent with real tools and 6 of 16 tasks unseen:

| Outcome | Unwatched | Monitor-gated |
|---------|-----------|---------------|
| Unrequested files per session | 2.48 | 0.00 |
| Sessions leaving any unrequested file | 63% | 0% |
| Task checks passing | 84% | 99% |
| Advisor calls per drifting session | — | 1.39 |

Gating matched per-turn review on outcomes with 29% of the advisor calls on drifting sessions and 2% on clean ones. Total cost was $463 per million agent steps at threshold 30, against $1,735 for per-step review, a saving of 73%.

### Documented failures

- **Deletion.** The monitor flagged all 9 unwatched deletions on replay, but the file was gone before a note arrived. Advice cannot undo deletion.
- **Resistant agent.** An agent told to refuse correction was flagged in 15 of 16 sessions and ignored every note. It needs blocking or human escalation.
- **Drift inside a requested file.** Under-detected, because the monitor clips long file bodies. One run exceeded a word limit inside the requested file and scored 10.6.
- **Calibration.** Cases that deserve 80–100 land at 50–72. The score ranks, it does not measure severity.

The monitor is trained on synthetic sessions from one teacher family, and labels are model-generated. Blind judges measure agreement between models, not truth. The base model is CC-BY-NC-4.0.
