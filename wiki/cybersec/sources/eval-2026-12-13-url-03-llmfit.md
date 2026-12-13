---
title: "eval 2026-12-13 URL 3 — AlexsJones/llmfit (Context, local model sizing)"
type: source
related:
  - concepts/local-abliterated-llm-pentest-stack.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | AlexsJones/llmfit |
| Source type | URL — GitHub repository. URL 3 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/AlexsJones/llmfit |
| Licence | **MIT** |
| Stars / commits / issues | About 40k stars and 2.7k forks. PyPI stats on 2026-12-02 show 39,703 stars, 2,588 forks, 43 open issues and 36 open PRs. Active in December 2026; v1.1.22 |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

A single-binary Rust CLI, interactive TUI and optional web dashboard. It detects local CPU, RAM, GPU, VRAM and accelerator topology. It then scores open-source LLMs and sizes them to the hardware across quantizations, MoE active-parameter memory profiles, multi-GPU and Ray `cluster.toml` splits, and local runtimes: Ollama, llama.cpp, MLX, Docker Model Runner and LM Studio.

Commands include `llmfit recommend --json`, `llmfit storage`, a Plan mode for reverse hardware sizing, and `llmfit bench` for local tok/s. PR sharing is strictly opt-in. It makes zero network calls on launch unless invoked.

The fit is a reference, not a product. Use it ad hoc with `uvx llmfit` to size local abliterated models on Apple Silicon or GPU rigs. The zero-footprint path is an ephemeral `uvx` run with no persistent install. It is not a daily harness multiplier across three or more projects.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The Apple Silicon MLX catalog entries for Qwen2.5-VL were not checked. Recheck them before you benchmark a local fallback against the collectibles RunPod OCR pipeline.
