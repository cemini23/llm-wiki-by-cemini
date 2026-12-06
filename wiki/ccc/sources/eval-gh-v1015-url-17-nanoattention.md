---
title: "eval v10.15 URL 17 — justrach/nanoattention (Zig + Metal inference with Lean 4 kernel proofs)"
type: source
related:
  - concepts/formal-verification-faithfulness-gap.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|------|
| Source type | URL — GitHub repository |
| Title | justrach/nanoattention |
| URL | https://github.com/justrach/nanoattention |
| License | MIT for engine code. Recursive's Flint weights keep Apache-2.0. |
| Stars / commits / issues | Stars NOT FOUND. Last commit NOT FOUND; issue #4 was opened 1 day before the Dec 2026 snapshot. 197 open issues. |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A minimal single-sequence native Apple Silicon inference engine:

- Zig 0.17.0 with Metal kernels
- Lean 4.35.0 formal proofs that check integer scheduling and indexing kernel contracts
- no MLX, PyTorch, or CUDA dependency

It targets three models: Inkling 2 Mini, Flint, and Liquid AI. It uses mmap-backed safetensors, persistent JSONL prefix-cached sessions, and an optional single-request Python HTTP bridge.

### Why it is Context

The engineering is notable. The product and harness fit are nil.

1. **Single sequence, one active request.** The engine allows one concurrent request. That cannot serve a coding-agent workflow.
2. **Slow serial prefill.** Issue #4 logs about 2 tokens per second prefill on an M1 Max. The README states that serial prefill trails MLX batched prefill.
3. **Three-model support only.** None of the three models beat RunPod Qwen2.5-VL for collectibles or the general local models in the abliterated lab.
4. **Heavy build chain.** Zig 0.17.0 plus Lean and Lake 4.35.0 plus the Xcode SDK, for three models.

For practical Apple Silicon local inference it is strictly dominated by @sources/eval-gh-v1015-url-04-omlx.md.

### The one durable idea

Proving Metal kernel index contracts in Lean 4 is a rare discipline: the scheduling arithmetic is checked, not tested. That is an example of @concepts/formal-verification-faithfulness-gap.md applied below the agent layer. It stays a reference, not an adoption.

Routing: wiki-only; no brief. No cross-wiki route.
