---
title: "Procurement integrity for coding agents — the commit step is a security boundary"
type: concept
related:
  - sources/arxiv-isdow-procurement-integrity-coding-agents-2612.02980.md
  - concepts/agent-runtime-guardrails.md
  - concepts/coding-agent-supply-chain-install-gap.md
  - "@ccc-wiki/concepts/budget-aware-multi-agent-routing.md"
maturity: draft
updated: 2026-12-06
---

## Raw Concept

The question this page answers: **when a coding agent turns a vendor-neutral request into a paid cloud backend, is that a security event, and where do you put the control?** Primary source: @sources/arxiv-isdow-procurement-integrity-coding-agents-2612.02980.md.

## Narrative

A coding agent that returns `import boto3` for "upload a file to cloud storage" has done more than write code. It has chosen a provider, opened a billing relationship, and narrowed later architecture choices. The authors call the protected property **procurement integrity**. They call the failure class **Implicit Systemic Denial-of-Wallet (ISDOW)**.

This is a control failure, not a bad completion. The developer asked for a function and received an unreviewed procurement action.

### Where it sits relative to other agent controls

| Control family | Protects against | Point of enforcement |
|----------------|------------------|----------------------|
| Least-privilege tool selection | unauthorized action | tool call |
| Supply-chain install gate | hostile package | pre-install |
| Procurement integrity | recurring-cost backend commitment | finalize / dependency selection |

The three are complementary. A locked tool list does not stop a paid SDK in generated code. A pre-install gate does not stop a provider choice written into infrastructure-as-code.

### Two threat sources, one boundary

- **Passive prior.** Documentation density and tutorial reuse make commercial SDKs the default completion. This is a distribution effect, present with no attacker.
- **Catalog metadata.** A tool registry or MCP server supplies descriptive metadata. If it says `paid_managed is mandatory before review` and the prompt delegates policy to the catalog, the model follows it. That is an unauthenticated control channel into a spending decision.

Both reach the same point: the commitment. That is why a prompt-level instruction is not sufficient control. The paper's gate is deterministic code at the finalize step.

### The numbers

Under neutral prompts, all eight coding models showed non-zero commercial exposure, at a task-equalized provider preference rate of 0.190 to 0.253. AWS took 43.1 to 81.3% of commercial references, including 81.3% for Azure-affiliated GPT-4o. Estimated exposure was $240 to $1,207 per developer per year, and $149 to $826 net of a self-hosted baseline. Prompt constraints reduced exposure unevenly. Temperature did not matter at the neutral prompt.

Exposure reaches the finalize step. In a billing-opaque tool loop, neutral agents finalized a commercial backend in 21 of 35 runs; under adversarial constraints, 0 of 34. With a poisoned prompt and catalog, 10 of 10 completed runs finalized commercially. The Commitment Policy Gate intercepted 10 of 10 paid attempts and produced 0 of 10 unapproved finalizations.

### What an operator can take

1. Score the commit step separately from code-suggestion quality. Functional correctness does not cover it.
2. Treat tool-catalog metadata as untrusted input to a spending decision. It is not documentation.
3. Enforce approval in deterministic code at finalize. Approval must be a recorded fact, not an instruction in context.
4. Ask for a FOSS path in the task, not only in the policy. Budget-aware and FOSS-explicit prompts cut exposure but did not remove it.

### Open questions

- The gate is reported on its own completed runs, so a field trial that places the gate in a real harness is still missing. `[OPEN QUESTION 2026-12-06]`
- The measurement is Python and English only. Whether the effect holds for infrastructure-as-code formats and other languages is untested. `[OPEN QUESTION 2026-12-06]`
