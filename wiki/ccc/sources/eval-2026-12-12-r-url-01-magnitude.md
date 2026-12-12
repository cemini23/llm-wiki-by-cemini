---
title: "eval 2026-12-12 second batch URL 1 — magnitudedev/magnitude (local MoE engine, HARNESS_PILOT)"
type: source
related:
  - sources/eval-2026-12-10-url-01-magnitude.md
  - sources/eval-2026-12-12-r-image-01-spotlight-exclusion.md
  - sources/eval-2026-12-12-r-url-18-jaz.md
  - "@cybersecurity-wiki/sources/eval-2026-12-10-url-05-locally-uncensored.md"
  - "@cybersecurity-wiki/sources/eval-2026-12-12-r-url-05-locally-uncensored.md"
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | magnitudedev/magnitude |
| Source type | URL — GitHub repository. Section "URL 1" inside the batch evaluation document (second batch, 2026-12-12) |
| URL | https://github.com/magnitudedev/magnitude |
| License | **Apache-2.0** — confirmed through the GitHub API on 2026-12-12. Downloaded GGUF weights keep their upstream model licences |
| Stars / commits / issues | 18,106 stars (GitHub API, 2026-12-12). Rust. Pushed 2026-12-12 |
| Tier | **Context** |
| Harness verdict | **HARNESS_PILOT** — CLI only, one of the two Track B slots for this batch |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document, GitHub API, prior page) |

## Narrative

### What it is

An open-source local inference engine in Rust. It spreads sparse MoE GGUF models across GPU VRAM, system RAM and read-only NVMe streaming. It adds predictive expert prefetch, per-chip kernel tuning on download, speculative decoding and shared prefix caches. It connects to Claude Code, Codex, Cline, OpenCode and other agent clients, and it serves an OpenAI-compatible local API.

### Phase-0 result — 2026-12-12

- **Licence:** Apache-2.0, read from the GitHub API. The licence check passes.
- **Health:** 18,106 stars, pushed on the same day. The count grew from 15,761 on 2026-12-10.
- **Language:** Rust, one binary plus the `@magnitudedev/cli` package.

### Why PILOT and not Integrate

Track A stays Context. No customer-facing stack needs a local engine. Collectibles OCR still uses Qwen2.5-VL on RunPod, and Magnitude has no measured VLM accuracy for card or slab text.

Track B clears the harness gate: permissive licence, local-first with no mandatory API key, real maturity, and a concrete leverage claim. The claim is lower token spend on routine sub-tasks, plus shared prefix caches for concurrent Claude Code sessions.

### The footprint is net-additive

This is the only admitted item in either batch that **adds** runtime instead of removing it. A local daemon is new weight on the host. The document records the delta as net-additive and justifies it across three or more active projects. The bake-off decides whether that cost holds.

Keep the document's constraint: install `@magnitudedev/cli` only, and skip the desktop GUI.

### Bounded pilot gate

1. Install the CLI only.
2. Benchmark end-to-end agent-loop latency (TTFT plus multi-turn tool-call throughput) and coding pass-rate on 10 live project tasks.
3. Compare Q4 against Q2 quants, against the current OpenRouter lane.
4. Roll back if TTFT exceeds 15 s, if memory pressure degrades host response, or if coding accuracy trails by more than 15%.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` Independent reproduction of the speed claims. All published figures are vendor benchmarks, show decode speed only, and omit time to first token and long-prompt loop latency.
- `[OPEN QUESTION 2026-12-12]` Quality of the 2-bit quants (Q2_0, IQ2_XXS). The document reports no quality score for models streamed from SSD.
- `[OPEN QUESTION 2026-12-12]` Whether abliterated GGUF families are supported by the tuned kernels. Do not point the Cybersecurity wiki lab at it before this is confirmed.
