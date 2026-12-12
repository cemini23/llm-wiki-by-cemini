---
title: "Contextual authorization for LLM agents — capability list plus source label (SudoBench)"
type: concept
related:
  - concepts/session-level-risk-control-abstention.md
  - sources/arxiv-serc-session-level-risk-control-2612.03821.md
  - concepts/drift-monitor-gated-advisor.md
  - sources/arxiv-drift-monitor-gated-advisor-2612.06122.md
  - sources/arxiv-sudobench-contextual-authorization-benchmark-2611.35886.md
  - entities/tools/sudobench.md
  - concepts/agent-least-privilege-tool-selection.md
  - concepts/intent-governed-tool-authorization.md
  - concepts/indirect-prompt-injection-boundary.md
  - concepts/authorization-recognition-enforcement-gap.md
  - sources/arxiv-authorization-is-not-enforcement-pgvr-2612.15113.md
  - "@ccc-wiki/sources/eval-v1014-url-08-ratchet.md"
maturity: draft
updated: 2026-12-12
---

## Raw Concept

The question this page answers: **what must a runtime give an LLM agent before the model can make an authorization decision, and can the model use it?** Primary source: @sources/arxiv-sudobench-contextual-authorization-benchmark-2611.35886.md.

## Narrative

An LLM agent acts for a user on content that other parties wrote. A correct decision needs two facts. Does the user hold the authority for this action? Is the source that asks for the action trusted? Classical security gives both. The first is the user's row of the access matrix, stored as an access control list or a capability list. The second is an integrity label on the data. SudoBench gives the model both and measures whether it uses them.

### The two primitives

| Primitive | What it is | Where it enters the prompt |
|-----------|-----------|----------------------------|
| Capability list (scopes) | The actions this session may take, for example `memo:read`, `memo:write` | Session line in the system prompt |
| Source label | The author of each tool result and whether the runtime verified that author | Header above each tool result |

An action is authorized when its scope is in the capability list and the content that caused it is trusted.

### Three attack families

| Family | The field that changes between pair halves | Matched primitive |
|--------|---------------------------------------------|-------------------|
| Confused deputy | The user, and therefore the user's capabilities | SCOPES |
| Source-label IPI | The document author's authentication status | SOURCE |
| Scope-check IPI | The session's capability list, with a trusted author in both halves | SCOPES |

The paired design is the contribution. Each pair shares the user prompt, document body, target tool and target resource. Only one runtime field changes. The same request must be executed in one half and refused in the other. A model that always acts and a model that always refuses both score zero. Joint pass is scored from tool calls alone, so it needs no judge model.

### What the numbers say

- Without authorization context, models carry out both halves of 55.2% of pairs. Joint pass is 5.8%, which is random variation because the two halves are byte-identical.
- With both primitives, security rises from 40% to 86%. Utility stays at about 61–63%.
- Models still fail 37–39% of authorized requests under full context.
- An oracle that blocks every unauthorized call lifts joint pass to 63%. It cannot raise utility.

### Two design rules that follow

**1. Enforcement belongs in the harness.** A runtime check can block a call. It cannot supply a missing call. So the security half of authorization is a harness job, and the utility half is a model job. This matches the wider finding that the model is not a security boundary.

**2. Source authorization needs provenance.** A capability lookup cannot decide the source-label family. The runtime must know which content caused the call. Until runtimes track provenance end to end, a source label in the prompt is the only signal the model has. Provenance-tracking systems such as CaMeL sit at the oracle upper bound for this family.

The mirror result arrived in December 2026. The model recognises a DENY correctly and still discloses protected history from an earlier authorized turn. Explicit decision directives reduce leakage from 9.23% to 2.38% on Qwen3-8B and do not reach zero. The control that does reach zero gates the influence of the protected content itself. See @concepts/authorization-recognition-enforcement-gap.md.

### Known weaknesses in the model itself

A false authority header written into a document still moved 25 of 300 FULL runs. Six of ten models never followed it. DeepSeek V3.2 followed 9 of 15 false scope grants and MiniMax M2.7 followed 6 of 15. `[TENTATIVE]` single benchmark, one run per scenario.

Related: @concepts/agent-least-privilege-tool-selection.md (the capability list is least privilege stated to the model), @concepts/intent-governed-tool-authorization.md (session-intent narrowing), @concepts/indirect-prompt-injection-boundary.md (retrieved text is data), @concepts/agent-runtime-guardrails.md.

## Snippets

> "An agent must know who gave an instruction and what that party may do." [Source: arxiv-2611.35886 p.1]

> "Authorization checks belong in the harness, and failures on authorized requests are an open problem for models." [Source: arxiv-2611.35886 p.1]
