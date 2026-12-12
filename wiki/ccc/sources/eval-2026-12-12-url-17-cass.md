---
title: "eval 2026-12-12 URL 17 — cass-tool.com / coding_agent_session_search (Rider licence, HARNESS_EXTRACT)"
type: source
related:
  - sources/eval-2026-12-12-url-15-ai-data-extraction.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | cass-tool.com (upstream: Dicklesworthstone/coding_agent_session_search) |
| Source type | URL — web tool plus GitHub repository, evaluated in the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://cass-tool.com/ (repo: https://github.com/dicklesworthstone/coding_agent_session_search) |
| License | **Non-OSI custom.** "MIT License (with OpenAI/Anthropic Rider)", Copyright 2026 Jeffrey Emanuel. The rider bars making the software available to OpenAI, Anthropic or their affiliates, with automatic termination on breach |
| Stars / commits / issues | 1,345 stars. Main updated 2026-12-05. v0.11.0 on Releases; 0.12.0 on cass-tool.com and docs.rs. 31–34 open issues. Rust |
| Tier | **Context** |
| Harness verdict | **HARNESS_EXTRACT** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document, Phase-0 licence confirmation) |

## Narrative

A high-performance Rust TUI and CLI that unifies local coding-agent session histories. It
covers 30 to 35 providers, including Claude Code, Cursor, Codex, Gemini CLI, Aider,
Copilot, OpenCode and Pi. It writes one local SQLite archive, a Tantivy lexical index, and
an optional local MiniLM semantic vector index. The vendor reports search under 60 ms and
supports multi-machine sync over SSH and rsync.

The engineering contracts are the interesting part:

- A strict `--robot` and `--json` mode: pure JSON on stdout, diagnostics on stderr, and
  self-correcting flag hints for typos within two edits.
- An exact-spelling gate for destructive operations such as `forget` and `upgrade`.
- Deterministic semantic exit codes.
- `cass doctor --json` is read-only by default.
- Corrupt derived assets are quarantined, not deleted.
- Credential redaction is on by default for exports.
- Optional MCP and HTTP Agent Mail integration.

### Phase-0 confirmation — 2026-12-12

The document blocked binary installation and allowed pattern extraction only. Phase-0
confirms the reason.

The `LICENSE` file reads "MIT License (with OpenAI/Anthropic Rider)", Copyright 2026
Jeffrey Emanuel. That rider is not an OSI licence. It restricts who may use the software.
Because this workspace runs on Claude Code, installing cass or letting Claude Code invoke it
or ingest its output risks a breach of the Anthropic exclusion clause.

### Why HARNESS_EXTRACT

Take four patterns into the workspace CLI standard:

1. A stdout-JSON and stderr-diagnostics envelope with deterministic exit codes.
2. A SQLite-authoritative store with a rebuildable FTS5 derived index, and quarantine
   instead of delete for corrupt derived data.
3. A read-only `doctor --json` default.
4. Mandatory credential redaction on session exports.

This is a written convention plus a small clean-room query script. It needs no Rust binary,
no background daemon and no MCP server. Pair it with the MIT extractors from
`@sources/eval-2026-12-12-url-15-ai-data-extraction.md`, which have no rider. The result
is a permissive session-search path with no legal exposure.

Do not install the binary. Do not vendor the code.

### Open questions

- `[OPEN QUESTION 2026-12-12]` The clean-room FTS5 wrapper was not built. The suggested
  pass gate is lexical query under 100 ms across local Claude Code and Cursor history, zero
  unredacted API-key leaks on test fixtures, and fewer repeated tool-invocation errors in
  one project.
- `[NEEDS VERIFICATION 2026-12-12]` A v0.11.0 macOS ARM64 bug (#563) deferred transcripts
  while an open write file descriptor existed. The fix is on main after 0.11.0. Read the
  `LICENSE` text again only if binary installation is reconsidered; it is not needed for
  pattern extraction.
