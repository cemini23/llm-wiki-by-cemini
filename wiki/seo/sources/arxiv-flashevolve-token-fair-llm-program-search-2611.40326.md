---
title: "FlashEvolve — is evolution worth its tokens?"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-03
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Is Evolution Worth Its Tokens? A Token-Fair Study of LLM Program Search |
| Authors | Wujiang Xu, Jiaojiao Han, Minghao Guo, Haolong Jia, Zhuoran Yin, Mingyu Jin, Julian McAuley, Dimitris N. Metaxas |
| arXiv | 2611.40326 [cs.CL] |
| Version date | 2026-11-30 |
| Pages | 19 |
| Inbox location | `research to be indexed/seo/arxiv-2611.40326-is-evolution-worth-its-tokens-a-token-fair-study.pdf` |
| Read status | skimmed (first 8 pages) |

## Narrative

**No SEO link. This paper is out of scope for this wiki.**

The paper compares ways to spend a fixed LLM token budget on program search. The task is optimization code for benchmarks such as ALE-Bench and CO-Bench. A search writes a program, tests it on public cases, and revises it.

The authors charge every model call to one token ledger per problem. This lets them price each tested program in tokens. They then compare three allocation styles under the same budget:

1. **Archive-based evolution** — every prompt carries archived programs, so each program costs more tokens.
2. **Best-of-N** — one call per program, and no program is ever revised.
3. **Refinement** — one program is revised at a time on its own public feedback.

Their probe is **FlashEvolve**. It spends the budget on short refinement attempts. Each prompt holds at most two programs and no archive. Later attempts start from the best program, stalled attempts stop, and failed attempts restart with a different algorithm.

### Reported results

On 40 ALE-Bench problems with Claude Sonnet 4.6, at 600k tokens:

| Comparison | Points above |
|---|---|
| FlashEvolve vs ported ShinkaEvolve | +140 |
| FlashEvolve vs best-of-N | +116 |
| Refinement from the statement alone vs ported ShinkaEvolve | +158 |
| Refinement from the statement alone vs best-of-N | +133 |
| Either refinement search vs OpenEvolve | ~+200 |

Pooled over ALE-Bench, CO-Bench, and ten contests held after the model knowledge cutoff, the leads over the port and best-of-N are 0.75 and 0.65 within-problem standard deviations.

The finding is that the archive raises the token price of each program, and the port gains less from each program it tests. A cheap refinement loop wins on this metric.

### Why it is not SEO work

The subject is LLM-automated code optimization. It does not touch search, ranking, citations, or generative-engine visibility. A practitioner could borrow the token-accounting habit for any paid API budget. That is a general method, not an SEO finding.

Filed here for inventory. The page makes no SEO claim.

## Snippets

> "The archive raises the token price of each program, and the port also gains less from each program it tests." [Source: arxiv-2611.40326 p.1]

> "FlashEvolve scores 140 points above our port of ShinkaEvolve and 116 above best-of-N at 600k tokens." [Source: arxiv-2611.40326 p.1]

## Dead Ends

- **Treating the token ledger as a GEO measurement method.** It measures LLM inference cost, not citation share or retrieval rank.
