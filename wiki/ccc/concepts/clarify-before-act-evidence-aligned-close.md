---
title: Clarify-before-act and evidence-aligned close (K244)
type: concept
tags: [concept, orchestration, verification, urban, k244]
keywords: [2608.03018, UrbanAgent, clarify, evidence-aligned, execution-quality]
related:
  - sources/arxiv-urbanagent-cross-system-urban-tasks-2608.03018.md
  - entities/tools/urbanagent.md
  - concepts/confidence-aware-tool-orchestration.md
  - sources/brief-k244-k248-urban-gui-mcp-hive-turnsight-2026-08-05.md
  - briefs/2026-08-05_ccc-handoff-k244-k248-ingest.md
  - concepts/epistemic-humility-identify-solve-escalate.md
  - sources/arxiv-epistemic-humility-knowledge-conflict-2610.12360.md
  - sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md
  - concepts/cross-harness-tool-use-evaluation.md
maturity: draft
created: 2026-08-05
updated: 2026-12-03
---

## Relations

- `@sources/arxiv-urbanagent-cross-system-urban-tasks-2608.03018.md` — K244 provenance
- `@concepts/confidence-aware-tool-orchestration.md` — tiered evidence peer

## Raw Concept

What closed-loop discipline should tool-augmented agents follow before and after tool use?

## Narrative

K244 UrbanAgent (arXiv **2608.03018**): tool-augmented agent unifying code exec + API + MCP in one registry for cross-system urban tasks. Urban domain is OOD; the **adaptive closed loop** generalizes:

1. **Clarify before act** — resolve missing information before tool calls
2. **Ground in live observations** — tool use tied to current state, not parametric guess
3. **Evidence-aligned close** — final response must match observed evidence + task constraints

**Eval axes (Urban-Eval):** task success + execution quality — required tool coverage, dependency validity, evidence traceability. 71% task success (+10pp vs baseline); stable across GPT-5-mini, Gemini-2.5-flash, DeepSeek-V4-flash, Qwen3-235B-A22B.

### Cemini steal (ADOPT)

- Ask/clarify sub-step before irreversible or expensive tool chains
- Close with explicit evidence trace — what was observed vs assumed
- Score harness runs on execution quality, not completion text alone

| Verdict | **ADOPT** pattern. **NO-GO** UrbanAgent install (`wont_wire`). |

## K442 corroboration — the clarify step is a harness property

`@concepts/epistemic-humility-identify-solve-escalate.md` (arXiv 2610.12360) measures this loop's
"clarify before act" behaviour across four harnesses (Claude Code among them) under knowledge
conflict. The transferable result: the escalate/clarify step is **diluted by the harness** across a
multi-step trajectory — conflict is recognised early (first 10% of steps) but rarely survives into
the final answer — and a system prompt alone does not fix it. The fix the paper names is a **harness
affordance**: a first-class abstain-or-escalate action, so the clarification cannot be overwritten by
the next tool call. That is the mechanism behind this page's "ask before acting" rule.

## K461 Baseline rate for the clarify failure (2026-12-03)

MultiVerse gives the missing number. Its multi-turn tasks use a **reticent user** who holds
information no connected service stores. In **29.5% of attempts**, the agent ends without ever asking
for it. `@sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md`

Three properties make this the right kind of measurement:

- The missing information is **unavailable anywhere**, so guessing is the only alternative to asking.
- The verifier checks the final database state, so a guessed value that looks plausible still fails.
- The failure is silent: the agent reports success, and the wrong value sits in the record.

The operational rule follows: count the ask-rate as a first-class metric, next to success. An agent
that always acts will look faster and score lower.

Caveat: one benchmark, models under test harnesses, single source. `[TENTATIVE]`
