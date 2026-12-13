---
title: "eval 2026-12-13 URL 11 — hiyouga/LlamaFactory (unified LLM/VLM fine-tuning framework, Context)"
type: source
related:
  - concepts/lora-taxonomy.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | hiyouga/LlamaFactory |
| Source type | URL — GitHub repository. Section "URL 11" inside the batch evaluation document (batch 2026-12-13) |
| URL | https://github.com/hiyouga/LlamaFactory |
| License | **Apache-2.0**, verified in the source header of `src/webui.py` |
| Stars / commits / issues | Flagship star count **NOT FOUND** in the evaluation sources. The companion `hiyouga/llamafactory-community` shows 10 stars and is excluded by the slug rule. Last commit **NOT FOUND** directly; 2026 discussions and PRs are active. About 1k open issues and 262–279 open PRs |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

### What it is

A Python and PyTorch framework for unified fine-tuning of large language models and
vision-language models. It supports supervised fine-tuning, LoRA and QLoRA, incremental
pretraining, and a WebUI. It covers more than 100 models, including the Qwen2-VL family.

### Why it stays Context

- **No gap to beat.** The Collectibles stack already ships zero-shot Qwen2.5-VL OCR on
  RunPod, plus a three-outcome `match_gate` and `stdlib_pricer`. Fine-tuning without a
  measured zero-shot failure ceiling would spend GPU budget and add model-maintenance debt.
- **Cost gate.** The cost gate is `BUDGET_DECISION_REQUIRED`, not a free path.
- **Reference only.** Keep it as the standard Apache-2.0 fine-tuning reference for the day
  that labeled OCR error logs justify training spend.

The same reference is relevant to the local-abliterated-lab custom-model lane and to the CCC
wiki. This page files the image-gen angle.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The exact flagship star count and latest commit date.
  Check them only if Collectibles OCR telemetry later triggers a fine-tuning decision.
