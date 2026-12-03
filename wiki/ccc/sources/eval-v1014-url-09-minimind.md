---
title: "eval v10.14 URL 9 — jingyaogong/minimind (64M LLM trained from scratch)"
type: source
related:
  - "@cybersecurity-wiki/concepts/local-abliterated-llm-pentest-stack.md"
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | jingyaogong/minimind |
| Source URL | https://github.com/jingyaogong/minimind |
| Type | GitHub repository — educational training pipeline |
| Tier | v10.14: Context. v10.15 Track B: Context. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-09-minimind.md` |

## Narrative

### What it is

A Python and native PyTorch educational LLM training pipeline. It implements a dense model of about 64M parameters from scratch, with no framework wrappers. A roughly 0.2B MoE variant, MiniMind-3, aligns with the Qwen3 architecture. The author claims about 2 hours on a single RTX 3090 at about 3 RMB of server cost.

Coverage: tokenizer training, pretraining, SFT, LoRA, DPO, PPO/GRPO/CISPO, Agentic RL, distillation, YaRN, and export to Transformers, llama.cpp, vLLM, and Ollama.

Metrics: 74,260 stars (9,852 forks, per CopoHub as of Dec 1, 2026). Last commit Nov 26, 2026 (per Otterpie). Open issues NOT FOUND.

License: Apache-2.0.

### Revenue lens

- Revenue hypothesis: none. 64M–200M educational models lack the capability required for production card OCR, genealogical reasoning, SEO analysis, or whitehat pentest planning.
- Revenue confidence: none.
- Revenue timeline: speculative.
- Project fit: none. It is an educational reference for local-abliterated-lab training algorithms.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: clean, dependency-free PyTorch reference code for from-scratch LoRA, DPO, and GRPO/CISPO alignment loops.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: Context.

Reasoning: MiniMind is a well-maintained educational repository for understanding end-to-end LLM pretraining and RL post-training in pure PyTorch under Apache-2.0. The 64M–200M educational models do not solve any shipped-stack gap or revenue bottleneck across Priority #1–#3 projects. It routes cleanly to the CCC wiki as Context. The v10.15 override does not change the tier.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: none.
- [NEEDS VERIFICATION 2026-12-03]: open issue count.

### Routing

Cross-wiki routing: CCC wiki primary. Secondary reference to the Cybersec wiki (local-abliterated-lab) for pure-PyTorch DPO and GRPO implementations. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.
