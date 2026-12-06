---
title: "eval v10.15 URL 4 — jundot/omlx (Apple Silicon MLX inference server with SSD KV cache)"
type: source
related:
  - concepts/kv-cache-working-set-serving.md
  - concepts/exact-stateful-tokenization-agentic-serving.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | jundot/omlx |
| URL | https://github.com/jundot/omlx |
| License | Apache-2.0 |
| Stars / commits / issues | 24.7k stars, 2.4k forks. Last commit 2026-12-05; v0.8.5 released in Dec 2026. 262 open issues on a Dec 5, 2026 snapshot; an earlier snapshot listed 415. |
| Tier | Watch |
| Harness verdict | HARNESS_WATCH |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A Python + Apple MLX inference server for Apple Silicon Macs. It ships a native SwiftUI menu-bar app (`apps/omlx-mac`) and a Homebrew CLI (`omlx start`).

Features:

- continuous batching
- OpenAI- and Anthropic-compatible APIs on `localhost:8000`
- multi-model serving: LLMs, vision-language models and OCR, embeddings, rerankers, audio transcription
- per-model profiles with LRU eviction
- optional external Splash or Transformers engines
- a two-tier hot-RAM plus cold-SSD KV cache, saved as safetensors

### Why Watch, and not a pilot

The evaluation grades it the strongest Apple Silicon local inference server in the batch. The blocker is a set of open defects, not the design:

1. **macOS 27 long-context slowdown.** The Dec 5, 2026 issue digest reports a 10x regression on long context.
2. **Memory-ceiling kills.** Workloads die under a dynamic memory guard.
3. **Self-updater corruption.** The macOS app updater corrupts the app bundle. The v0.8.5 release notes echo the same fault.

The evaluation holds it at Product Watch and HARNESS_WATCH with no brief staged. It names a bounded bake-off before any upgrade:

- install CLI-only with Homebrew and avoid the GUI self-updater
- confirm zero macOS 27 long-context regression on our exact macOS build
- reach local Qwen-VL OCR F1 at 98% of the RunPod Qwen2.5-VL baseline on 50 collectibles slab images
- hold a stable unified-memory ceiling through a 20-turn local session without OOM or watchdog kills

### Why it is routed to collectibles

The product route is `collectibles`. That project runs cloud RunPod Qwen2.5-VL for OCR. A local server on `localhost:8000/v1` could remove that spend and keep card images local. The route needs the OCR accuracy gate to pass first.

The second route is the local abliterated model lab, where an SSD-persisted KV prefix cache would cut multi-turn time to first token.

### Claimed, not measured

The author reports that the SSD-tiered cache drops long-context time to first token from 30–90 s to 1–3 s on Apple Silicon. `[TENTATIVE]` The claim is not verified on our hardware.

### Security note

Enabling Trust Remote Code for day-0 models introduces local code execution risk.

Routing: wiki-only; no brief. Cross-wiki candidates are the image-gen wiki (local VLM/OCR serving) and the cybersec wiki (local model backend). This ingest writes only in `wiki/ccc/`.
