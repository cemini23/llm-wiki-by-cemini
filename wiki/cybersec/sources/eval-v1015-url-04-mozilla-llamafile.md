---
title: "eval v10.15 URL 4 — mozilla-ai/llamafile (single-file local LLM runtime)"
type: source
related:
  - concepts/local-abliterated-llm-pentest-stack.md
  - sources/eval-v1015-url-16-openai-gpt-oss.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | mozilla-ai/llamafile |
| Source type | URL — GitHub repository |
| URL | https://github.com/mozilla-ai/llamafile |
| License | Apache-2.0 (modifications to upstream llama.cpp and whisper.cpp are MIT) |
| Stars / commits / issues | 26.8k stars, 1.7k forks / active (updated within 1 day under the mozilla-ai org; v0.10.5 in 2026) / 190 open issues, 20 open PRs |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — a section in that document, not a separate file |
| Evaluated | 2026-12-06 (eval v10.15) |

## Narrative

### What it is

A single-file packaging runtime for LLMs and speech-to-text. Mozilla.ai builds it on llama.cpp, whisper.cpp and Cosmopolitan Libc. One executable runs offline on macOS, Linux, Windows and BSD with no install step. The speech component is called whisperfile.

The v0.10 quickstart shows Qwen3.5-0.8B. The v0.10.5 release notes report llama.cpp core support for a compressed 6 GB Ternary Bonsai 27B model and a 118B model. Windows executables stop at 4 GB, so larger models need external GGUF weights.

### Revenue lens

- Revenue hypothesis: low. It gives the whitehat lab a zero-dependency offline executor and a possible air-gapped client demo path. It does not open Priority #1 revenue.
- Revenue confidence: low. Revenue timeline: 90 days.
- Project fit: local-abliterated-lab, atto.
- Shipped-stack gap beaten: NONE — ALREADY COVERED. The local-abliterated-lab already has a shipped local executor. Atto runs MCP and cloud-hybrid workflows and does not yet bundle local weights.
- Integration play: combo-with-openai-gpt-oss.
- Improvement: portable single-file GGUF inference and offline audio transcription.

### Tier under the dual-track rubric

Context. Harness verdict NONE. Local inference packaging does not beat Claude Code, Cursor or OpenRouter routing for daily multi-repo software engineering.

Open defects reduce trust for automated use. The eval records a ~1% macOS SIGBUS crash at startup (issue #1085). It also records Windows Vulkan failures (issues #1083, #938).

The pairing with @sources/eval-v1015-url-16-openai-gpt-oss.md is the useful part: gpt-oss supplies Apache-2.0 reasoning weights, and llamafile supplies the portable runner. Section in @concepts/local-abliterated-llm-pentest-stack.md.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE. Apache-2.0 with MIT upstream patches, 100% local-first.
- Business risk: a ~1% macOS SIGBUS startup crash and a 4 GB Windows binary ceiling require wrapper and retry handling in any automated pipeline.
- [NEEDS VERIFICATION 2026-12-06]: confirm that issue #1085 is resolved before use in automated local-abliterated-lab jobs.

### Routing

Cross-wiki routing: Cybersec wiki primary, CCC wiki secondary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "Single-file cross-platform LLM and speech-to-text (whisperfile) packaging runtime" [Source: eval v10.15 URL 4, retrieved 2026-12-06]
