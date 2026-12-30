---
title: "Is Holm Correction the New \"Delve\"? Tracing AI Influence on Research Design in ICLR Submissions (arXiv 2612.37726)"
type: source
related:
  - concepts/llm-influence-research-tool-selection.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.37726-is-holm-correction-the-new-delve-tracing-ai-infl.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Is Holm Correction the New "Delve"? Tracing AI Influence on Research Design in ICLR Submissions |
| Authors | Mona Schirmer, Edward Eichhorn, Metod Jazbec, Eric Nalisnick, Michael Muthukrishna |
| Affiliation | New York University; University of Amsterdam; University of Tübingen; Johns Hopkins University; London School of Economics |
| Type | Preprint, arXiv:2612.37726v1 [cs.AI] |
| arXiv | 2612.37726, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.37726-is-holm-correction-the-new-delve-tracing-ai-infl.pdf` |
| URL | https://arxiv.org/abs/2612.37726 |
| Pages | 34 |
| Read status | read |

## Narrative

### What the paper is

The paper measures whether LLMs shape the technical tools researchers choose, not just their wording. It extracts the research idea (problem, method, evaluation) from all 98,657 ICLR submissions from 2017 to 2027 and tracks tool use over time [p.1, p.2].

### Method

- An LLM extracts a structured idea per paper; a method is represented as a list of tools [p.2].
- Excess use compares observed frequency with a linear-extrapolation counterfactual. Excess gap δ = observed minus counterfactual; excess ratio r = observed / counterfactual [p.4].
- A tool is an excess tool if δ > 0.004 or the lower two-SE bound on r exceeds 2. This yields 94 excess tools in 2027 [p.4–5].
- Citation overlap tests origin: the most common reference across papers using a tool is checked for age and share [p.5].

### Key results

- For 2019–2026, 99% of excess tools (1 of 88 is the exception per figure) trace to a recent shared reference. In 2027, 30% (28 of 94) fall outside the age–share cutoffs and cannot be attributed to recent work [p.1, p.5].
- 16 of the 28 non-attributable tools are inferential statistical procedures [p.6].
- 2,334 ICLR 2027 papers use at least one of the 28 tools. In method papers, 78% use them only as a minor component; 15% use them as a core contribution [p.6].
- Inferential-statistics reporting held at 5.7–7.0% from 2019 to 2025, rose to 7.5% in 2026, and reaches 25.3% in 2027, a 3.4× increase [p.7].
- Holm correction rises 19-fold to 1,489 papers and names 62% of multiple-testing papers in 2027 (20% in 2026). Bonferroni 3.4× and Benjamini–Hochberg 3.1×. Bootstrap CIs rise 10× to more than 5,600 papers; McNemar 16×; sign-flip tests from 0 to 399 [p.7].
- Established tests do not rise: t-test 1.0×, chi-square 1.0×, ANOVA 0.7× [p.7].

### Why it matters and where it belongs

This is the ccc source for @concepts/llm-influence-research-tool-selection.md. It moves LLM-use detection from vocabulary to method choice, and finds that decades-old procedures can spike like frontier techniques.

### Limits

The handoff between spiking tools and LLM recommendation is inferential; the paper does not observe chat logs. A blog companion was published 2 Dec 2026 [p.1]. Author-only numbers are [TENTATIVE].

## Snippets

> "Unlike 99% of spiking tools in past years, however, 30% of tools in 2027 cannot be traced to a recent paper that popularized them, suggesting that LLMs recommended them." [Source: arxiv-2612.37726-is-holm-correction-the-new-delve-tracing-ai-infl.pdf p.1]

> "In 2027, its share increases 19-fold, to 1,489 papers ... the Holm correction now dominates multiple-testing practice: it is named in 62% of the papers that correct for multiple testing in 2027, compared with 20% in 2026." [Source: arxiv-2612.37726-is-holm-correction-the-new-delve-tracing-ai-infl.pdf p.7]

> "16 of the 28 non-attributable excess tools are inferential statistical procedures, including the Holm correction and the bootstrap." [Source: arxiv-2612.37726-is-holm-correction-the-new-delve-tracing-ai-infl.pdf p.6]
