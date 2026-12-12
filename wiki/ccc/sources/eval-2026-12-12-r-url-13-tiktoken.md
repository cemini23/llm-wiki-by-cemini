---
title: "eval 2026-12-12 second batch URL 13 — openai/tiktoken (Context)"
type: source
related:
  - sources/eval-2026-12-08-url-08-tiktoken.md
  - sources/eval-2026-12-12-r-url-04-elasticsearch.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | openai/tiktoken |
| Source type | URL — GitHub repository. Section "URL 13" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/openai/tiktoken |
| License | **MIT** for the tokenizer library. Open issue #92 questions the licence of the downloaded BPE vocabulary files |
| Stars / commits / issues | 19,727 stars, 1,700 forks. v0.14.0. 161 open issues |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A Rust-backed Python BPE tokenizer for exact OpenAI token counts. It is the standard tool for that job, and it is well maintained.

It does not fit this workstation. Claude Code counts tokens with Anthropic's tokenizer. A tiktoken count on a Claude prompt is an approximation, and an approximation is not a budget.

Keep it as the reference for any future script that must pre-count an OpenAI-routed request. No other lane applies.

### Open questions

- `[OPEN QUESTION 2026-12-12]` The licence status of the downloaded `.tiktoken` vocabulary files, per issue #92. The library licence is clear; the data file is not.
