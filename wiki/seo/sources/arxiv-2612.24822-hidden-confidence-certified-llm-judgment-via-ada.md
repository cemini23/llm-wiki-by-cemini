---
title: "Hidden Confidence: Certified LLM Judgment via Adaptive Representation Search (arXiv 2612.24822)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
  - "@ccc-wiki/concepts/conformal-self-verification-certified-bank.md"
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.24822-hidden-confidence-certified-llm-judgment-via-ada.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Hidden Confidence: Certified LLM Judgment via Adaptive Representation Search |
| Authors | Yanji He, Tao Zhong, Wei Wang |
| Affiliation | HKUST (Guangzhou); University of New South Wales; HKUST |
| Type | Preprint (AAAI 2027 copyright notice), arXiv:2612.24822v1 [cs.AI], 15 Dec 2026, 28 pages |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.24822-hidden-confidence-certified-llm-judgment-via-ada.pdf` |
| URL | https://arxiv.org/abs/2612.24822 |
| Pages | 28 |
| Read status | read (abstract, introduction, results, conclusion) |

## Narrative

CARS (Certified Adaptive Representation Search) decides which LLM grades can be accepted without human review. It trains predictors on frozen hidden states to rank grades by predicted error, then uses a single random batch audit and learn-then-test style betting tests (WSR) to certify the largest accepted group under a mean-error limit (**b = 0.30**; false-certification probability **α ≤ 0.10**).

**Key results:**
- Across five benchmarks, each audit covers **350 source items (5%)** and about **1,843 records**.
- Over **300 paired in-distribution audits**, the share of unaudited grades accepted averages **0.152** with output-token entropy, **0.246** with a fixed hybrid score, and **0.407** with CARS. CARS is **1.65×** the fixed hybrid and **1.99×** flat Bonferroni correction (0.205).
- CARS never exceeded the error limit in these audits.
- Conclusion: accepted **40.7%** of unaudited records, **7.6 percentage points** more than validation-weighted testing on the same family.

**SEO relevance — weak fit for seo-wiki; it is really an LLM-evaluation / selective-prediction paper.** It concerns certifying LLM judges' grading accuracy, not search ranking, citations or content visibility. A thin methodological read exists for any GEO measurement pipeline that uses an LLM as judge (accept low-error grades; audit 5%), but the paper makes no SEO claim. Filed through @concepts/corpus-overflow-out-of-scope.md. Cross-link: @ccc-wiki/concepts/conformal-self-verification-certified-bank.md.

**Limits.** `[TENTATIVE]` — author-reported. The guarantee holds for a single fixed batch; reported rates exclude the cost of the audit itself; with 0.407 accepted, 0.593 of records still need review (plus the sampled audit records).

## Snippets

> "It averaged 0.152 with output-token entropy, 0.246 with a fixed hybrid score, and 0.407 with CARS." [Source: arxiv-2612.24822-hidden-confidence-certified-llm-judgment-via-ada.pdf p.1]

> "The CARS rate was 1.65 times that of the fixed hybrid and 1.99 times that of flat Bonferroni correction (0.205)." [Source: arxiv-2612.24822-hidden-confidence-certified-llm-judgment-via-ada.pdf p.1]

> "CARS accepted 40.7% of unaudited records on the reference batch, 7.6 percentage points more than validation-weighted testing on the same family." [Source: arxiv-2612.24822-hidden-confidence-certified-llm-judgment-via-ada.pdf p.7]

## Dead Ends

**Weak SEO fit.** Certified LLM judging. Not a search-visibility finding; no SERP, crawl or citation surface. Filed via @concepts/corpus-overflow-out-of-scope.md.
