---
title: "eval v10.15 URL 6 — stitionai/devika (abandoned autonomous engineer, unsafe)"
type: source
related:
  - sources/eval-v1015-url-09-jellyfin.md
  - sources/eval-v1015-url-10-newpipe.md
  - sources/eval-v1015-url-12-win11debloat.md
  - sources/eval-v1015-url-18-obsidianui.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | stitionai/devika |
| URL | https://github.com/stitionai/devika |
| License | MIT |
| Stars / commits / issues | 19,545 stars, 2,556 forks. Last commit Sep 25, 2025 (effectively abandoned; community issues #662 and #685 flag abandonment). 148 open issues, 54 open PRs. |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### Verdict: Pass

Stitionai/devika is an early-stage experimental imitation of Devin: an autonomous software engineer built on Python (`uv`, KeyBERT, Playwright), a Bun web UI, and multi-LLM routing across Claude 3, GPT-4, Gemini, Mistral, Groq, and Ollama. Its own README warns of "a lot of unimplemented/broken features".

It fails for two reasons. It is obsolete against the shipped terminal Claude Code plus Cursor harness. And it is unsafe: the reported critical security defects are still open.

### Safety fact — do not install or run

The open issue queue carries unaddressed critical reports filed through 2025 and 2026:

- #711 — unauthenticated WebSocket CORS-bypass remote code execution.
- #713 — stored cross-site scripting.
- #712 — incomplete fix for CVE-2024-5752, arbitrary file write.
- #714 and #715 — code injection in `Runner.execute` / `run_code`.
- #717 — state spoofing.
- #707, #708, #709, and #716 — path traversal.

[CONFIRMED: the eval document records these issue numbers against the repository tracker]

The upstream project has not merged a fix since Sep 25, 2025. Treat this page as a safety record, not a candidate. Do not install, clone, or run the project on this workstation.

### Cost if it were installed

The bloat delta is net-additive: a heavy abandoned Python / Bun / Playwright stack. It would add nothing, because no capability it offers is missing from the current harness.

### Why it is filed at all

19,545 stars is a large number for an unmaintained and exploitable project. This page exists so the next batch does not rediscover it as a fresh candidate. The evaluation routed it to Dead Ends.

### Ranked with the other Pass items

Same verdict as the other four Pass items in this batch: @sources/eval-v1015-url-09-jellyfin.md (copyleft), @sources/eval-v1015-url-10-newpipe.md (copyleft), @sources/eval-v1015-url-12-win11debloat.md (Windows-only), and @sources/eval-v1015-url-18-obsidianui.md (Gate #3 exclusion). This one is the only Pass on safety grounds.
