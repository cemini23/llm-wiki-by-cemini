---
title: "eval 2026-12-08 URL 12 — khoj-ai/khoj (AGPL-3.0 self-hosted RAG, Context)"
type: source
related:
  - concepts/agent-memory-stack-comparison.md
  - sources/eval-2026-12-08-url-10-siyuan.md
  - sources/eval-2026-12-08-url-11-logseq.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | khoj-ai/khoj |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/khoj-ai/khoj |
| License | **AGPL-3.0**. Copyleft |
| Stars / commits / issues | 38,000 stars, 2.6k forks, 114 open issues (GitHub). Last repository update 2026-08-01. Last release 2026-03, per ReviewRamble |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it is

An open-source, self-hostable Python personal AI assistant, described as an "AI second brain". YC Summer 2023. It connects online or local LLMs (GPT, Claude, Gemini, Llama, Qwen, Mistral) to personal notes and runs autonomous search and chat.

### The copyleft finding

**AGPL-3.0.** No vendoring into `Projects/atto`. No hosted modification without source release. Context only.

### Why it loses to the shipped stack

A persistent Python server plus an indexing pipeline is a real operational cost. The shipped alternative is Claude Code plus direct file search plus OpenRouter. That stack has no daemon, no index refresh, and no server to patch.

The release cadence matters too. The repository last updated 2026-08-01, and the last release is 2026-03 per a third-party tracker. A self-hosted daemon that has not shipped in five months is a dependency that will drift.

### What is worth taking

The multi-model routing idea: one assistant that can call GPT, Claude, Gemini, and local open-weight models on the same corpus. The workspace already does this at the routing layer (`/route`, `fable-advisor`), so the value is a comparison point, not a build.

The local open-weight option is relevant to the `local-abliterated-lab` lane. `[OPEN QUESTION 2026-12-08]` Does Khoj's offline mode beat a direct llama.cpp or mlx invocation for a single-model local task? The answer is likely no, because the daemon adds a layer over the same runtime.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Confirm 38k stars, 114 issues, and the 2026-03 release date at source.
- `[OPEN QUESTION 2026-12-08]` Measure the index cost on a real Atto vault before any pilot. The result likely confirms NONE.

See `@concepts/agent-memory-stack-comparison.md`.
