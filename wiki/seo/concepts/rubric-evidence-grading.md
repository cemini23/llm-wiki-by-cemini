---
title: "Rubric-plus-evidence grading — a reusable label pattern"
type: concept
tags: [concept, geo-aeo, quality, methodology, annotation]
keywords: [rubric, evidence bundle, selective review, relevance grading, content scorecard, inter-annotator agreement]
related:
  - sources/arxiv-real-rubric-evidence-agentic-labelling-2612.03806.md
  - concepts/passage-evidence-screening-geo.md
maturity: draft
created: 2026-12-06
updated: 2026-12-06
---

## Raw Concept

**The question this page answers.** When one grader must score many pages, what structure makes the scores consistent and checkable?

**Sources that synthesize into this page.** One source: @sources/arxiv-real-rubric-evidence-agentic-labelling-2612.03806.md. The page is `[TENTATIVE]` because one paper supports it, in a search-advertising setting.

## Narrative

### The pattern

REAL, an annotation system at Kuaishou, grades each query–ad pair in four steps:

1. **Split the evidence.** One pass reads the query and its intent. A separate pass reads the item. The passes cannot see each other's conclusions, so neither biases the other.
2. **Apply a versioned rubric.** Rubric rules are structured objects with a stable ID, applicability conditions, exclusions, and a target label. Industry rules are kept apart from common rules.
3. **Review only the uncertain cases.** Only the two lowest confidence levels get a second pass. That pass argues each alternative label against the same evidence and may abstain.
4. **Change the rubric through validation.** An error review proposes rule edits. An edit enters the rubric only after it passes a held-out set.

The reported gains are large for the domain: 75.4% agreement with human grades on the industrial set, against 65.8% for the strongest baseline, and the best score on all four test datasets.

### The steal, stated plainly

The transfer is the **shape**, not the numbers.

- Separate the query side from the item side.
- Write the rubric as rules with conditions and exclusions, not adjectives.
- Spend review effort on the uncertain cases only.
- Let the rubric change only when a held-out set agrees.

A content reviewer can apply the same shape to a page-quality scorecard. The rubric holds criteria such as intent match, evidence density, and freshness. The evidence pass collects the facts. The review pass runs only on borderline pages.

### Why this is thin

The paper grades ads for relevance, not pages for search visibility. It measures no organic ranking, no citation, and no generative-engine outcome. It is a method steal from a neighbouring field.

`[TENTATIVE]` Also unproven in this setting: the paper does not test a page-quality rubric, so the transfer is untested.

## Snippets

> "For rubric updating, Feedback Agent diagnoses annotation errors to identify error patterns and gaps in the rubric. Rubric Agent proposes revisions, and REAL incorporates those that pass evaluation into the rubric for subsequent batches." [Source: arxiv-2612.03806 p.1]

## Dead Ends

- **Copying the KVAS rubric into a content scorecard.** The rules encode ad–query relevance, not page quality.
- **Using the 1.11% revenue lift as evidence about organic search.** It is an ad-ranking result.
