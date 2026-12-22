---
title: "Agentic AI in System Identification: An Extensive Benchmark Study (arXiv 2612.35346)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.35346-agentic-ai-in-system-identification-an-extensive.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Agentic AI in System Identification: An Extensive Benchmark Study |
| Authors | Matteo Rufolo, Dario Piga, Marco Forgione |
| Affiliation | University of Applied Sciences and Arts of Southern Switzerland (IDSIA-SUPSI), Lugano; Università della Svizzera Italiana, Faculty of Informatics, Lugano |
| Type | Preprint, arXiv:2612.35346v1 [cs.AI], 21 Dec 2026 |
| arXiv id / date | 2612.35346v1, 2026-12-21 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.35346-agentic-ai-in-system-identification-an-extensive.pdf` |
| URL | https://arxiv.org/abs/2612.35346 |
| Pages | 10 |
| Read status | read (abstract, introduction, results, conclusion) |

## Narrative

This paper benchmarks **ASIA** (Autonomous System Identification Agent), an LLM coding agent that proposes, implements, and evaluates dynamical-system models, on **ten nonlinear system identification benchmarks** from the Nonlinear Benchmark repository. The search protocol is fixed: an initial one-layer LSTM with 32 hidden units, a per-benchmark physics white-box model, up to **20 runs**, **1-hour training budget per run**, and a single **NVIDIA RTX 3090**. Claude Code powered by Claude Sonnet 5 reads the experiment log and writes code; training runs locally `[Source: arxiv-2612.35346-agentic-ai-in-system-identification-an-extensive.pdf p.3-4]`.

**Results.** ASIA's models are competitive with the state of the art on nearly all ten benchmarks `[Source: ... p.1, p.5-6]`:

- Best ASIA models include Grey-WH+GRU residual on Wiener–Hammerstein (test RMSE **2.81 mV**), CfC on EMPS (**4.1044 mm**), LSTM on Silverbox ([0.91, 3.78, 0.83] mV), Physics-TCN on Coupled Electric Drives ([0.0956, 0.1003]), and Hybrid TCN on F16 ([0.09, 0.17, 0.27, 0.05, 0.11, 0.17] m/s²) `[Source: ... p.5 Table 1]`.
- On benchmarks without a leaderboard: Bouc–Wen ASIA **9.44×10⁻⁵ mm** vs the best cited literature value **1.87×10⁻⁵ mm** (Polynomial); WH process-noise ASIA [0.016, 0.034] mV vs PNLSS [0.022, 0.038]; Industrial Robot Arm ASIA NRMSE **0.68** vs best reported GRU **0.67** `[Source: ... p.5 Table 2]`.
- The **Fine Steering Mirror** is the only benchmark where ASIA is not competitive: the system is high-order (28 relevant states) and sharply resonant, and the agent did not switch to frequency-domain subspace identification `[Source: ... p.7-8]`.
- Patterns: ASIA preferred grey-box models when the physical description was tractable, and fell back to black-box or hybrid models when the physics model was expensive to fit within the 1-hour budget. On Industrial Robot Arm the LSTM-32 baseline started at validation NRMSE 0.520, white-box fits sat around 2.4–2.5, and the final six-block TCN reached test NRMSE 0.683 (R²=52.9%) `[Source: ... p.6-7]`.
- Cost example: one Wiener–Hammerstein search took **13.25 h** wall-clock and 139 API calls (about 2.1×10⁷ cache-read, 3.0×10⁵ cache-write, 2.8×10² fresh input, 6.6×10⁴ output tokens), about **$5.60–$6.10** at Sonnet 5 list prices. Code is public (`github.com/mattrufolo/ASIA-benchmark`); the search is not deterministic `[Source: ... p.4]`.

**SEO relevance — none.** This is a control-systems / nonlinear system identification benchmark. "Search" here is model-configuration search, not web search. It has no SERP, crawl, ranking, citation, or content surface. Filed via @concepts/corpus-overflow-out-of-scope.md as inventory only.

**Limits.** `[TENTATIVE]` — one stochastic search per benchmark (the authors note the search is not reproducible); no budget sweep to test whether longer training would fix the white-box failures.

## Snippets

> "For each benchmark, ASIA adapts its search strategy, proposing architectures and training procedures that range from physics-informed and grey-box models to black-box neural networks." [Source: arxiv-2612.35346-agentic-ai-in-system-identification-an-extensive.pdf p.1]

> "The Fine Steering Mirror was the only benchmark on which ASIA did not obtain competitive performance." [Source: arxiv-2612.35346-agentic-ai-in-system-identification-an-extensive.pdf p.8]

> "Re-running the training of the selected model is reproducible, whereas the search itself is not." [Source: arxiv-2612.35346-agentic-ai-in-system-identification-an-extensive.pdf p.4]

> "ASIA almost always returns a model that is competitive with the reported reference results." [Source: arxiv-2612.35346-agentic-ai-in-system-identification-an-extensive.pdf p.5]
