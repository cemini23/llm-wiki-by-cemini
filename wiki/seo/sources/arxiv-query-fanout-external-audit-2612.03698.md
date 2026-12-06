---
title: "Query fan-out under external audit — the derived query as a hidden selection point"
type: source
related:
  - concepts/query-fanout-audit-geo.md
  - concepts/retrieval-vs-citation-visibility-geo.md
  - concepts/geo-visibility-measurement.md
  - concepts/multilingual-geo-audit.md
  - concepts/search-query-data-supply.md
  - concepts/generative-engine-optimization.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | An Approach to the External Auditing of Query Fan-Out: Derived Queries, Sources, and Observability in Web-Search-Enabled LLM APIs |
| Authors | Kizzy Terra, Diogo Cortiz (Pontifical Catholic University of São Paulo) |
| arXiv | 2612.03698 [cs.IR] |
| Version date | 2026-12-02 |
| Pages | 36 |
| Inbox location | `research to be indexed/seo/arxiv-2612.03698-an-approach-to-the-external-auditing-of-query-fa.pdf` |
| Read status | skimmed (abstract, method, results, discussion) |

## Narrative

**This is the strongest search paper in the batch. It is direct GEO evidence, not overflow.**

The paper tests the first step of every AI answer: the engine does not search for the user's words. It writes its own queries. The authors call this **query fan-out** and call the rewrites **derived queries**. The term comes from Google's description of AI Mode.

The unit of decision is the derived query. It sits before retrieval and before citation. A publisher who cannot see it cannot know what question the engine actually asked.

### Design

A paired design across four commercial APIs:

- GPT-5.6 Luna, Claude Sonnet 5.5, Gemini 3.6 Flash, DeepSeek V4 Flash.
- 12 topics from Google's 2025 Year in Search for Brazil.
- Prompts in Brazilian Portuguese and English.
- Simulated user origin in Brazil and the United States.
- Five identical executions per combination.
- 960 API calls. Cost: US$22.61 at list price. No provider agreement.

The method rests on seven principles: literalness, observability as data, noise floor, self-comparison, calibration, pre-commitment, and traceability.

### Results

Of 960 collections, 815 searched and 145 did not. These produced 2,015 derived queries, 17,354 retrieved sources, and 3,567 cited sources.

| Finding | Value |
|---|---|
| Derived queries that match the literal query | 9%, and 0% in OpenAI |
| Queries that reappear verbatim across identical runs | 13% |
| Combinations where the search decision flips | 18 of 192 |
| Added terms in a derived query | 77–95% of queries |
| Queries per collection | Anthropic 1.1; Google 1.9–2.0; DeepSeek 2.3–2.4; OpenAI 4.2–4.6 |

Each system draws on its own source set. The top five domains hold 34% of OpenAI's sources, 26% of Google's, 19% of Anthropic's, and 10% of DeepSeek's. The share of sources from domains that no other audited system retrieved is 24% for OpenAI, 27% for Google, 36% for Anthropic, and 63% for DeepSeek.

Two source sets follow the provider:

- Google cites YouTube for 11% of its sources. A video appears in 51% of Google collections.
- DeepSeek cites Chinese domains for 11% of its sources. About 91% of these are state media, about 10% of all its sources.

Prompt language moves queries and sources more than user origin does. A Portuguese prompt raises the share of Portuguese derived queries by 65 to 87 points. It raises the `.br` share of retrieved sources by 14 to 43 points. The origin hypothesis stayed inconclusive because the negative control reacted.

### Observability is unequal

The authors record 13 dimensions of the path from prompt to query to source. Each API exposes only part of them: Anthropic 9, OpenAI 7, DeepSeek 6, Google 3. No provider exposes or documents how it selects sources. Documentation and delivery also diverge.

The paper proposes fields that an API must return before external audit is possible: applied location, served model version with a switch notice, query-to-source mapping with the full retrieved list, stable source URL, cited passage, search engine and filters applied, and a stated selection rule.

### Why this matters for SEO

The result reframes a working assumption. Published work measures citation share and retrieval share. This paper shows the decision point one step earlier, and shows that it is unstable across identical runs. For measurement, that sets a noise floor on queries themselves. For content work, it means the phrase that must match is often not the phrase the user typed.

Relevance is high. The study covers one date, 12 topics, two languages, two origins, and API access only. It does not cover chat interfaces. Tag the cross-provider numbers `[TENTATIVE]` until a second audit repeats them.

## Snippets

> "Only 9% of 2,015 derived queries match the literal query, and none do in OpenAI's system; only 13% reappear verbatim across identical executions, and the decision to search flips in 18 of 192 combinations." [Source: arxiv-2612.03698 p.1]

> "Of the 13 dimensions, Anthropic exposes 9, OpenAI 7, DeepSeek 6 and Google 3." [Source: arxiv-2612.03698 p.14]

> "The full application cost US$22.61 at list price and needed no agreement with the companies." [Source: arxiv-2612.03698 p.19]

## Dead Ends

- **Reading the 9% literal-match figure as a ranking signal.** The paper measures distance from the prompt. It does not measure which source wins.
- **Comparing source volume across systems.** Anthropic and DeepSeek return a near-fixed number of sources per query, so volume reflects page size, not effort.
