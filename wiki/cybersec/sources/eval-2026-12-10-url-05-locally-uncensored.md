---
title: "eval 2026-12-10 URL 5 — PurpleDoubleD/locally-uncensored (AGPL desktop studio, Context)"
type: source
related:
  - concepts/local-abliterated-llm-pentest-stack.md
  - sources/eval-2026-12-12-r-url-05-locally-uncensored.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | PurpleDoubleD/locally-uncensored |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki Batch Resource Evaluation (batch 2026-12-10) |
| URL | https://github.com/PurpleDoubleD/locally-uncensored |
| License | **AGPL-3.0-only** |
| Stars / commits / issues | 6.8k stars. v3.1.5, active December 2026. macOS Apple Silicon support is Beta |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | skimmed |

## Narrative

A Tauri + React + Rust desktop studio that bundles chat, a 14-tool coding agent, and one-click ComfyUI image and video generation. It auto-detects 12 local backends and links existing model directories without copying weights. An optional LU Cloud GPU tier costs €15 in credits or €19 per month.

An independent review states the app is a front end. It does not abliterate or alter model moderation itself.

### Why Context

- **Licence.** AGPL-3.0-only blocks commercial reuse and any workstation pilot.
- **Platform.** macOS Apple Silicon is Beta.
- **Gap.** For the local lab, a headless Apache-2.0 engine beats an AGPL GUI. For ComfyUI work, native pipelines beat a wrapper.

**Tier: Context. Harness: NONE.** Index as a UX reference for hardware-aware model bundling and symlinked model directories.
