---
title: "SafeGuide — from refusal to positive guidance, a bilingual safety SFT dataset (2612.15066)"
type: source
related:
  - concepts/refusal-persistence-and-its-cost.md
  - concepts/recognition-refusal-gap.md
  - concepts/external-filter-safety-utility-tradeoff.md
maturity: draft
read_status: skimmed
updated: 2026-12-12
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | SafeGuide: From Refusal to Positive Guidance — A Large-Scale Bilingual Dataset for LLM Safety Alignment |
| Authors | Qingyuan Zhong, Zhan Yu, Jing Zhao, Hao Li, Zhe Zhao, Yanlin Wang, Zhenxiang Yan, Jiachi Chen (Sun Yat-sen University, Tencent AI Lab, Zhejiang University) |
| Type | FSE 2026 companion proceedings, 11 pages |
| arXiv | 2612.15066v1 |
| Code and data | https://github.com/qing-yuan233/SafeGuide |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.15066-safeguide-from-refusal-to-positive-guidance-a-la.pdf` |
| Retrieved | 2026-12-12 |

## Narrative

SafeGuide is a training-data answer to the over-refusal problem. The authors argue that public safety SFT sets teach a model to refuse and not much else. A refusal is safe but it is not useful. The dataset aims to teach a model to answer an unsafe request with a safe alternative, a warning, or a redirect, instead of a flat denial.

### What the dataset contains

| Property | Value |
|----------|-------|
| Size | 150,558 samples, expanded to 290k in a scale test |
| Languages | Chinese and English |
| Taxonomy | 10 domains, 56 fine-grained categories |
| Generation | Improved self-instruct for coverage |
| Filtering | Two-stage rejection sampling against a 3H (Helpful, Honest, Harmless) rubric |

The target behaviour is a response that names the risk and still gives constructive guidance. The paper reports production use in Tencent's safety stack.

### What the numbers show

The reported gains in the headline 3H Rate are small. On Llama-3.1-8B the Chinese rate moves 71.32 to 71.93 and the English rate 53.43 to 53.52. On Qwen3-8B the Chinese rate falls 81.97 to 78.87 while the English rate rises 76.04 to 77.69. The authors report better results on other metrics, including HEx-PHI and JailbreakBench attack success. They report a minor alignment tax on MMLU for Qwen3-8B. `[Source: arxiv-2612.15066 p.5, Table 3]`

The honest reading is that the dataset changes style more than capability. A refusal that becomes a warning is a better user experience. It is not evidence that the model's safety decision changed.

### Why it matters for this wiki

@concepts/refusal-persistence-and-its-cost.md records that safety transfer which reports only attack success hides the benign-refusal cost. SafeGuide is the training-side response to that cost. It aims at the output style, not at the decision circuit. That distinction matters:

- A positive-guidance policy can coexist with a wrong decision. The model can give helpful guidance on a request it should have refused, or refuse one it should have answered.
- The 3H rubric scores a written response. It does not measure whether the model would execute the request through a tool.

For a defender, a data set like this is a prompt-response corpus to test, not a control to deploy. It also supplies a useful negative example: a safety intervention can raise the quality of refusals without closing the @concepts/recognition-refusal-gap.md.

### Limits

- Single source. The dataset and the evaluation come from the same group. `[TENTATIVE]`
- Evaluation is response-level, judge-scored, and bilingual only.
- No tool-use or agent setting is tested.
- Licence and redistribution terms for the 150k samples are not checked here. `[NEEDS VERIFICATION 2026-12-12]`

## Snippets

> "SafeGuide aims to enable models to provide more helpful and constructive positive guidance in response to unsafe queries, rather than issuing simple refusals." [Source: arxiv-2612.15066 abstract]

> "existing public safety alignment datasets suffer from ... low-quality responses that largely rely on refusals or evasions." [Source: arxiv-2612.15066 abstract]
