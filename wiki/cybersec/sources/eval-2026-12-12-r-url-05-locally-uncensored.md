---
title: "eval 2026-12-12 second batch URL 5 — PurpleDoubleD/locally-uncensored (AGPL desktop AI studio, Context)"
type: source
related:
  - sources/eval-2026-12-10-url-05-locally-uncensored.md
  - "@ccc-wiki/sources/eval-2026-12-12-r-url-01-magnitude.md"
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | PurpleDoubleD/locally-uncensored |
| Source type | URL — GitHub repository. Section "URL 5" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/PurpleDoubleD/locally-uncensored |
| License | **AGPL-3.0-only** |
| Stars / commits / issues | 6.8k stars, 980 forks. v3.1.5 active in December 2026. 6 contributors |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed |

## Narrative

A desktop local AI studio in Tauri, React 19 and Rust. It bundles chat, a 14-tool coding agent and one-click ComfyUI image and video generation. It auto-detects 12 local backends, links existing model directories instead of copying them, and pairs with a phone over LAN. macOS Apple Silicon support is Beta.

### What it is not

An independent review confirms that the app is a front-end wrapper. It does not abliterate a model and it does not change moderation. For the local abliterated lab, that distinction removes the main reason to look at it.

### Verdict

**Tier: Context. Harness: NONE.** Three blockers:

- **Licence.** AGPL-3.0-only.
- **Support.** Beta on the host platform.
- **Lane.** A desktop GUI duplicates a terminal workflow that already works.

One pattern is worth recording: link existing model directories rather than copy multi-gigabyte weights. That is the correct default for any local model manager.

The Apache-2.0 headless engine at `@ccc-wiki/sources/eval-2026-12-12-r-url-01-magnitude.md` is the cleaner option for this host.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` Apple Silicon stability, if it is ever used only as a personal ComfyUI launcher.
