---
title: "eval v10.14 URL 13 — caveman-so/caveling-2-mini (26.4B multimodal MoE)"
type: source
related:
  - "@osint-wiki/concepts/card-comps-and-grading-option-value.md"
  - "@cybersecurity-wiki/concepts/local-abliterated-llm-pentest-stack.md"
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | caveman-so/caveling-2-mini |
| Source URL | https://huggingface.co/caveman-so/caveling-2-mini |
| Type | Hugging Face model card — multimodal model |
| Tier | v10.14: Watch. v10.15 Track B: Watch. |
| Primary fit | Image-gen wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-13-caveling-2-mini.md` |

## Narrative

### What it is

A 26.4B-parameter multimodal (Image-Text-to-Text) Mixture-of-Experts reasoning model. It is `inkling2_loop`, post-trained from `thinkingmachines/Inkling-2-Mini` with on-policy self-distillation plus 534 verified preference pairs.

Distribution: native NVFP4 and MXFP8 safetensors (19.5 GB VRAM), plus an official Q4_K_M GGUF (`caveman-so/caveling-2-mini-GGUF`). It runs on llama.cpp, Ollama, LM Studio, vLLM, SGLang, and Docker Model Runner. It preserves 3-layer MTP speculative drafting, configurable effort (0.0–0.99), tool calling, and up to 1M context.

Vendor benchmarks:

- 100.5% accuracy retained at xhigh effort with 43.1% fewer reasoning tokens (1.71× average TTFA speedup).
- 95.6% accuracy at low effort with 26.4% fewer reasoning tokens (1.40× TTFA speedup).
- 99.3% accuracy on untrained vision benchmarks (CharXiv, MMMU-Pro: 71.5% vs 72.0%) with 54.0% fewer output tokens.
- 0.0% unparseable rate across 8,120 generations.

Metrics: 152 likes on the base repo (400 downloads). 11.1k downloads and 51 likes on the official GGUF repo. Updated 1 day before the crawl; released 3 days before. Exact commit timestamp NOT FOUND. Issues N/A.

License: Apache-2.0.

### Revenue lens

- Revenue hypothesis: supplementing or replacing Qwen2.5-VL on RunPod, or running the local Q4_K_M GGUF via llama.cpp, for Collectibles bulk card vision and OCR cataloging. It could cut multi-step reasoning latency and RunPod GPU-seconds per batch while preserving local image privacy. Short-output OCR jobs will see smaller savings than vendor vision-reasoning benchmarks, because vision-encoder prefill is unchanged. Secondary: it could accelerate local planner and executor loops in local-abliterated-lab.
- Revenue confidence: medium.
- Revenue timeline: 90 days.
- Project fit: Collectibles (`Projects/collectibles`) and the local abliterated AI lab (Cybersec wiki).
- Shipped-stack gap beaten: potential reduction in RunPod GPU-seconds and reasoning latency for Collectibles vision OCR and identification versus Qwen2.5-VL. Plus a 19.5 GB single-GPU local deployment option that keeps card images strictly local.
- Integration play: combo-with-local-abliterated-lab.
- Improvement: plausible token-efficiency and latency gains under Apache-2.0 (vendor reports 1.40–1.71× TTFA speedup on text and 54.0% fewer vision output tokens). Blocked pending real trading-card OCR accuracy verification against Qwen2.5-VL.

### Tier under the dual-track rubric

v10.14: Watch. v10.15 Track B: Watch.

Reasoning: Caveling-2-Mini is a compelling Apache-2.0, 26.4B multimodal MoE model (about 19.5 GB VRAM). Vendor benchmarks show 54.0% fewer output tokens on untrained vision tasks and 1.71× faster TTFA at xhigh. That creates real ops-cost and local-privacy upside for `Projects/collectibles`.

However, it launched only days ago. Its vision encoder received zero gradient updates during post-training (marked "Vision (untrained)"). No independent OCR or fine-print trading-card benchmark exists against the shipped Qwen2.5-VL RunPod pipeline. Watch is the disciplined call. No brief is staged until an OCR accuracy bake-off clears.

**Blocking condition:** a Collectibles real card-scan OCR bake-off against Qwen2.5-VL. The target is the card-comps workflow in @osint-wiki/concepts/card-comps-and-grading-option-value.md, where a misread parallel or serial number changes the valuation.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: vendor-only benchmarks, with community-flagged sample variance on coding (n=175 on LCB v6) and zero independent OCR or slab-label evaluation. Swapping out Qwen2.5-VL prematurely risks misidentifying high-value card parallels or serial numbers.
- [NEEDS VERIFICATION 2026-12-03]: independent OCR and fine-print benchmark on the Collectibles real card-scan test set. Compare caveling-2-mini (NVFP4 and Q4_K_M GGUF) against Qwen2.5-VL on accuracy, JSON schema adherence, and GPU-seconds per 1,000 cards.

### Routing

Cross-wiki routing: Image-gen wiki (Collectibles VLM and OCR watchlist), Cybersec wiki (local-abliterated-lab reasoning model watchlist), CCC wiki (verified preference optimization and self-distillation recipe). Active project routing: collectibles. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "its vision encoder received zero gradient updates during post-training ('Vision (untrained)')" [Source: eval v10.14 URL 13, retrieved 2026-12-03]

> "no independent OCR or fine-print trading-card benchmarks exist against our shipped Qwen2.5-VL RunPod pipeline" [Source: eval v10.14 URL 13, retrieved 2026-12-03]
