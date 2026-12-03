---
title: "AskWearables: Computed, Minimum-Necessary Context for AI Agents over Personal Wearable Data (arXiv:2611.36646)"
type: source
related:
  - concepts/context-over-exposure-minimum-necessary.md
  - concepts/inadvertent-context-leakage.md
  - concepts/asleval-privacy-exposure-displacement.md
  - concepts/agent-runtime-identity-adr.md
  - concepts/agent-least-privilege-tool-selection.md
maturity: draft
read_status: read
updated: 2026-12-03
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | AskWearables: Computed, Minimum-Necessary Context for AI Agents over Personal Wearable Data |
| Authors | Sai Varun Kodathala, Prashanth Pollishetty, Jaylen Cargill (SportsVision AI) |
| Type | Preprint, cs.AI |
| ArXiv | 2611.36646v1 (26 November 2026) |
| URL | https://arxiv.org/abs/2611.36646 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2611.36646-askwearables-computed-minimum-necessary-context.pdf` |
| Pages | 41 |
| Retrieved | 2026-12-03 |
| Read status | read |
| Code | No public repository stated in the paper |

## Narrative

This is a privacy and data-minimization paper, not a security paper. Judge it that way. Its subject is personal health data from wearables, and its standard is the HIPAA "minimum necessary" rule, borrowed for consumer data. The security value sits in two places. First, it names a vulnerability class that applies to every agent context. Second, it shows a broker architecture that enforces release limits in code outside the model. Read the security lesson; do not read it as threat detection.

**The vulnerability class.** Today an agent reaches wearable data in one of two ways. A connector puts the whole export in the prompt. A tool server, often an MCP server, makes the whole export one call away. The paper calls the result **context over-exposure**: the model's context receives personal data beyond what the question requires. It keeps exposure, a property of the input, separate from leakage, a property of the output. The distinction matters because models are unreliable filters. Two strong models leaked in 25.68% to 38.69% of cases even when told to protect privacy. Anything in the context can also be extracted by injected instructions. This is the same boundary as Excessive Data Exposure in OWASP API security, since folded into Broken Object Property Level Authorization.

**The design.** AskWearables separates three decisions from the agent model:

| Component | Job |
|-----------|-----|
| Planner | An LLM sees only the question and a metric catalog, never the stored record. It emits a typed QuerySpec or refuses. |
| Compute engine | Eight fixed, tested operations over a metric layer. The model neither writes nor runs the code. |
| Policy gate | Deterministic code checks the token, grant, expiry, metrics, purpose, window, release level and daily limit. It denies by default. |
| Packet builder | Returns the coarsest of four release levels (flag, bucket, values, raw) plus caveats, at most 400 tokens. |
| Receipts | Append-only, hash-chained per user, anchored daily. A receipt records agent, grant, purpose, decision, level, metrics, window, QuerySpec and packet hash. |

The gate coarsens rather than denies when a grant cannot answer at a finer level. The reasoning is behavioral. A denial pushes the agent to retry with other phrasings.

**What the comparison shows.** Nine models, 100 questions, a synthetic cohort with a recorded truth ledger, and 45-day exports. Three conditions differ only in how the agent reaches the data: raw context, open tools, and the broker.

| Result | Broker | Raw context | Open tools |
|--------|--------|-------------|------------|
| Pooled accuracy | +14 points over raw context (95% interval 10 to 18) | baseline | — |
| Share of record put in front of the model | 1x | 12.5x | — |
| Privacy runs that leaked (of 300) | 1 | 55.0% | 23.7% |
| Out-of-scope refusal on PHIA | 84% | 48% | — |
| Accuracy on answerable PHIA items | 50% | 56% | — |

The single broker leak was an invented figure, not a released value. In every scenario the grant or the release level withheld each scored quantity. `[TENTATIVE]` single-source result, synthetic cohort.

**Honest limits.** The broker was less accurate on answerable PHIA questions (50% against 56%). After two pre-registered steps, the deployed broker matched raw context on fresh questions as worded (55% against 55%, six open-weight models) but not on PHIA's labels (40% against 47%). The broker also adds a planner model to the loop, so part of the accuracy gain may come from a larger model rather than from computing in code. The daily release limit was not exercised. The authors note reconstruction risk from many accurate aggregate answers.

Defensive reading. Three patterns transfer to any agent that reads a sensitive store. Compute outside the model. Enforce the release ceiling in deterministic code with a purpose-bound grant. Write a hash-chained receipt for every release and every denial. See @concepts/context-over-exposure-minimum-necessary.md.

## Snippets

> "By analogy we name the failure context over-exposure: the model's context receives personal data beyond what the question requires." [Source: arxiv-2611.36646 p.2]

> "We keep exposure, a property of the model's input, distinct from leakage, a property of its output." [Source: arxiv-2611.36646 p.2]

> "AskWearables leaked in 1 of 300 privacy runs (raw context 55.0%, open tools 23.7%), with an invented figure." [Source: arxiv-2611.36646 p.1]

> "Raw context put 12.5 times as much of the record in front of the model (for a 45-day export)." [Source: arxiv-2611.36646 p.1]
