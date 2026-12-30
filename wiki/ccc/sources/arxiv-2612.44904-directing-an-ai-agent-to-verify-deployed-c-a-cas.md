---
title: "Directing an AI Agent to Verify Deployed C: A Case Study on GNU Gzip in Isabelle/HOL (arXiv 2612.44904)"
type: source
related:
  - concepts/formal-verification-faithfulness-gap.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.44904-directing-an-ai-agent-to-verify-deployed-c-a-cas.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Directing an AI Agent to Verify Deployed C: A Case Study on GNU Gzip in Isabelle/HOL |
| Authors | Tjark Weber |
| Affiliation | Uppsala University |
| Type | Preprint, arXiv:2612.44904v1 [cs.LO] |
| arXiv | 2612.44904, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.44904-directing-an-ai-agent-to-verify-deployed-c-a-cas.pdf` |
| URL | https://arxiv.org/abs/2612.44904 |
| Pages | 18 |
| Read status | read |

## Narrative

### What the paper is

A case study in which an AI coding agent (Claude Code, mainly Claude Opus 5.5) wrote all proofs, the formal specification, and the theorem statements for GNU Gzip 1.15; the human refined the latter two in dialogue [p.1]. The verified code is the compressor and decompressor, about 2,724 lines of C [p.1, p.14].

### Method

- Isabelle/HOL with AutoCorres2. Three main theorems: compression at every level decompresses to input; the decompressor terminates without undefined behaviour on valid and invalid input; it succeeds exactly when input is valid under a formal specification of RFC 1951 and RFC 1952 [p.1].
- Development: 72,444 lines, five architectures, six weeks [p.1].
- The human wrote 416 short messages (5,127 words) and no proof, C code, or test [p.1].

### Key results

- Of 171 agent-active hours, the model was generating for 35 (20%), and the agent waited 122 hours (71%) for Isabelle proof checking [p.8].
- About 13.5M output tokens and 5.08B input tokens (mostly cache); about $1,732 at list prices [p.8].
- 90% of tool calls are shell commands; about 1,800 invoke Isabelle [p.8].
- Incidental findings: dead code and three undefined-behaviour instances in Gzip, and three bugs in the verification tools that the agent diagnosed and patched [p.1].
- Compared with seL4 (8,700 lines of C, ~200,000 lines of Isabelle, 20 person-years): this work is 2,724 lines of C, 72,444 lines of Isabelle, 6 weeks, 416 messages [p.14].

### Why it matters and where it belongs

This is the ccc source for @concepts/formal-verification-faithfulness-gap.md. Its human contribution is validation of specification and theorem meaning, not proof construction. Proof effort did not bind: every requested strengthening was proved [p.1].

### Limits

One run, one model, one toolchain, one expert human [p.14]. The specification was AI-generated and then refined; Isabelle checks the theorem, not whether the specification matches the RFC [p.1]. Author-only numbers are [TENTATIVE].

## Snippets

> "The agent wrote the adapted C code, the tests and an Isabelle development of 72 444 lines: specification, definitions and proofs. The human wrote 416 messages, 5 127 words in all, and no proof, C code or test." [Source: arxiv-2612.44904-directing-an-ai-agent-to-verify-deployed-c-a-cas.pdf p.1]

> "Of 171 agent-active hours, the model was generating for 35, and for about 122 the agent was waiting for proof checking." [Source: arxiv-2612.44904-directing-an-ai-agent-to-verify-deployed-c-a-cas.pdf p.8]

> "Whether the specification describes the gzip format, and whether the theorems say what one would want to know about Gzip, was for the human to judge, and that judgement was the human's main contribution." [Source: arxiv-2612.44904-directing-an-ai-agent-to-verify-deployed-c-a-cas.pdf p.1]
