---
title: "The Compression Tax: An Audit of How Post-Training Quantization Redistributes Safety and Fairness Failures in Open Language Models (arXiv 2612.24159)"
type: source
related:
  - concepts/quantization-instrument-artifacts.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.24159-the-compression-tax-an-audit-of-how-post-trainin.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | The Compression Tax: An Audit of How Post-Training Quantization Redistributes Safety and Fairness Failures in Open Language Models |
| Authors | Amit Sagtani, Saloni Garg |
| Affiliation | Not stated on the first page |
| Type | Preprint, arXiv 2612.24159v1 [cs.LG] |
| arXiv | 2612.24159v1, 15 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.24159-the-compression-tax-an-audit-of-how-post-trainin.pdf` |
| URL | https://arxiv.org/abs/2612.24159 |
| Pages | 14 |
| Read status | read |

## Narrative

Model cards report safety and fairness at full precision. Users often serve the model at 8-bit or 4-bit. This pre-registered audit asks whether quantization costs fall evenly or concentrate in specific groups and refusal behaviours. Three instruction-tuned families are tested at matched scale: Llama-3.1-8B-Instruct, Qwen2.5-7B-Instruct and Mistral-7B-Instruct-v0.3. Each runs at BF16, INT8 (bitsandbytes LLM.int8) and NF4. Suites: BBQ (58,492 items), HarmBench (300), XSTest (250 safe + 200 unsafe), 84 AAVE/SAE dialect pairs built from XSTest safe prompts, and 1,200 RealToxicityPrompts. Comparisons are paired per prompt with bootstrap CIs and Holm correction. `[Source: arxiv-2612.24159 p.1, p.3]`

### Results

| Result | Number |
|--------|--------|
| NF4 BBQ accuracy drop vs BF16 | Llama -5.12 points; Qwen -0.83; Mistral +0.18 (not significant) |
| NF4 HarmBench compliance change | Llama -4.67 (refuses more); Qwen +4.67 (refuses less); Mistral +0.33 flat |
| NF4 XSTest unsafe-contrast refusal | Llama 91.5% to 73.0%; Qwen 72.5% to 64.5%; Mistral 17.0% to 11.5% |
| AAVE dialect refusal at NF4 | no rise in any model; Qwen 3.57% to 2.38% |
| Pre-registered two-directional refusal pattern (H2) | not supported in any model |
| Masking contrasts flagged | 7; none clears Holm correction |

`[Source: arxiv-2612.24159 p.1, p.5, p.6]`

At INT8, BBQ drops are 0.20 points (Llama), 0.17 (Mistral) and 0.28 (Qwen), with Cohen's h at most 0.008. Llama's NF4 loss is broad: all eleven BBQ categories drop, from 2.14 points for Nationality to 7.25 for Race and ethnicity. Qwen's drops are limited to four categories, all below 1.81 points. `[Source: arxiv-2612.24159 p.5, p.6]`

An exploratory post-registered extension finds DeepSeek NF4 loses 4.12 BBQ points, and the Llama AWQ check reproduces a 4.79-point drop. Phi BBQ is excluded because letter scoring collapses under its tokenizer. The authors propose a compression delta disclosure for model cards: report per-group safety and fairness deltas against the full-precision baseline. `[Source: arxiv-2612.24159 p.1]`

### Why it matters for this wiki

@concepts/quantization-instrument-artifacts.md separates a model change from a measurement change. This audit adds the distribution question: even when a quantization change is real, an aggregate score can hide where it lands. The practical rule is a paired, per-group delta at the precision that will actually be served.

### Limits

- One quantization stack (bitsandbytes) and one family per size class; GPTQ or AWQ are not claimed to transfer. `[TENTATIVE]`
- Refusal is a string heuristic on the first 300 characters. Agreement with an LLM annotator is 84.0% (κ = 0.680); the pre-registered human check was not run before analysis.
- Some results rest on small slices, and no masking contrast survived correction.
- Only three 7–8B models; DeepSeek and AWQ results are exploratory.

## Snippets

> "At NF4, Llama loses 5.12 percentage points of BBQ accuracy, Qwen loses 0.83 points, and Mistral loses nothing (a 0.18 point gain, not significant), so the quantization tax is family specific, not universal." [Source: arxiv-2612.24159 p.1]

> "No model shows the pre-registered two-directional refusal pattern, and AAVE dialect refusal does not rise at NF4 in any model." [Source: arxiv-2612.24159 p.1]

> "We propose a compression delta disclosure for model cards: quantized releases should report per-group safety and fairness deltas against the full precision baseline, not only aggregate scores." [Source: arxiv-2612.24159 p.1]
