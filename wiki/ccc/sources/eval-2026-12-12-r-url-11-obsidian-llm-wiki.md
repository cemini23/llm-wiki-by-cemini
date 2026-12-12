---
title: "eval 2026-12-12 second batch URL 11 — GD4AI/obsidian-llm-wiki (HARNESS_WATCH)"
type: source
related:
  - sources/eval-2026-12-10-url-11-obsidian-llm-wiki.md
  - sources/eval-2026-12-12-r-url-15-siyuan.md
  - sources/eval-2026-12-12-r-url-16-logseq.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | GD4AI/obsidian-llm-wiki |
| Source type | URL — GitHub repository. Section "URL 11" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/GD4AI/obsidian-llm-wiki |
| License | **Apache-2.0** per Context7. The primary GitHub licence file was not read. A separate PyPI package `obsidian-llm-wiki==0.8.5` under MIT was rejected as a different artefact |
| Stars / commits / issues | Stars NOT FOUND. Updated about two to three weeks before the 2026-12-12 snapshot. Active through issue #891 |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** — no brief staged |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

### What it is

An Obsidian community plugin, "Karpathy LLM Wiki", with a companion Node headless CLI. It reads Markdown notes and PDFs into a local knowledge base laid out as `wiki/sources/`, `wiki/entities/` and `wiki/concepts/`, with `[[wiki-links]]` and a graph question-and-answer panel. It supports OpenAI, Anthropic, Ollama and Codex OAuth.

### Why it is worth watching

The architecture mirrors this workspace. The open design threads are the interesting part:

- Separate user knowledge from the engine schema (issue #328).
- A memory model with a consolidation kernel (issue #358).
- A reserved budget for cross-source graph relations (issue #729).

Those three map onto problems this wiki already has: schema drift, duplicate pages, and link quality.

### Why it does not go further

- **Track A:** Context only. Atto already ships its own vault disciplines, and automatic generation of unverified claims into a genealogy vault breaks Atto's trust model.
- **Track B:** the delta is net-additive. An Obsidian plugin plus a Node CLI plus a multi-provider AI SDK stack must replace existing curation scripts to pass the one-in, one-out rule. It does not, today.

### Gate to reopen

1. Verify the primary GitHub licence file and the star count.
2. Read the consolidation kernel and the cross-source budget code.
3. Run the headless CLI on 20 sample notes with a local model. Measure time saved and check for schema corruption.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` Star count and primary licence file. Both were unread at evaluation time.
- `[OPEN QUESTION 2026-12-12]` Whether automated ingest can be held behind a deterministic human review gate, as Atto requires.
