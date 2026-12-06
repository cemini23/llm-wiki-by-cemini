---
title: "REAL — rubric plus evidence plus review for relevance labels"
type: source
related:
  - concepts/rubric-evidence-grading.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance |
| Authors | Yuansu Hao (Harbin Institute of Technology), Yi Lu, Li Wang, Xialong Liu, Peng Jiang (Kuaishou) |
| arXiv | 2612.03806 [cs.IR] |
| Version date | 2026-12-02 |
| Pages | 14 |
| Inbox location | `research to be indexed/seo/arxiv-2612.03806-real-a-rubric-and-evidence-driven-agentic-labeli.pdf` |
| Read status | skimmed (abstract, method, results) |

## Narrative

**The SEO link is thin but real. It is a grading pattern, not a ranking result.**

The paper solves a labelling problem for **search advertising** at Kuaishou. Human annotators give relevance labels to query–ad pairs. The labels train relevance models. Manual annotation is slow and inconsistent near category boundaries.

REAL models the whole annotation workflow, not one stage. It has three parts:

1. **Evidence gathering and judgment.** A Query Analyzer reads the query plus the user's top-5 clicked videos and writes a structured intent. An Item Analyzer reads the title, sampled frames, and a dense caption, and writes a structured context. The two analyses run separately, so the candidate cannot bias the reading of the query and the query cannot bias the description of the candidate. A Rubric Retriever then applies the common rubric and the industry rubric for the item category. A Judge Agent returns a label, a rationale, and a four-level confidence score.
2. **Selective review.** Only the two lowest confidence levels reach the Review Agent. It tests each alternative label against the same evidence and rules, and may abstain. A Final Judge keeps or changes the first label.
3. **Rubric evolution.** A Feedback Agent groups the errors into patterns. A Rubric Agent proposes rule changes. A revision enters the rubric only after it passes a validation set.

The rubric is structured. Each rule has a stable ID, applicability conditions, exclusions, and a target label. Revisions are versioned per industry, so a change to one industry does not touch another.

### Reported results

| Dataset | REAL vs strongest baseline |
|---|---|
| KVAS (industrial, four-level) | 75.4% accuracy against 65.8% (HIERA), +9.6 points |
| MSRD (video, binary) | +10.7 points against LLM-Blender |
| ESCI, WANDS (product) | Best accuracy, macro-F1, and Cohen's κ |

An online A/B test on Kuaishou's search advertising platform reports a **+1.11% revenue** change and a **3-point reduction** in the human-assessed top-8 bad-case rate.

Default models are Qwen3.5-9B for judgment and Qwen3.6-27B for review and rubric work.

### Why the SEO link is thin

This is paid search advertising, not organic search and not generative-engine visibility. It does not measure citations, retrieval rank, or AI answer quality. The author team is a recommender/search-ad group.

The transferable part is the **grading structure**: separate evidence for the query side and the item side, apply a versioned rubric, review only the uncertain cases, and let the rubric change only through validation. A content reviewer can use this shape on a page-quality scorecard. That is a method steal, not a study finding.

Tag every number here `[TENTATIVE]`. One paper, one platform, one team.

## Snippets

> "For low-confidence samples, Review Agent examines alternative labels through selective counterfactual verification to reassess the initial judgment." [Source: arxiv-2612.03806 p.1]

> "On the industrial KVAS dataset, REAL assigns the same relevance grade as human annotators to 75.4% of query–ad pairs, compared with 65.8% for HIERA, a gain of 9.6 percentage points." [Source: arxiv-2612.03806 p.9]

> "An online A/B test on Kuaishou's search advertising platform achieves a 1.11% revenue increase and a 3 percentage-point reduction in the human-assessed top-8 bad-case rate." [Source: arxiv-2612.03806 p.1]

## Dead Ends

- **Using REAL as a GEO grader with no change.** The rubric is built for ad–query relevance. A page-quality rubric needs different rules.
- **Reading the revenue lift as an SEO result.** It is an ad-ranking revenue result.
