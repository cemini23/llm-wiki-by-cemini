---
title: "Query fan-out — the derived query is the first selection point"
type: concept
tags: [concept, geo-aeo, retrieval, measurement, transparency]
keywords: [query fan-out, derived query, query rewriting, AI Mode, LLM search audit, observability, noise floor]
related:
  - sources/arxiv-query-fanout-external-audit-2612.03698.md
  - concepts/retrieval-vs-citation-visibility-geo.md
  - concepts/geo-visibility-measurement.md
  - concepts/multilingual-geo-audit.md
  - concepts/search-query-data-supply.md
  - concepts/generative-engine-optimization.md
maturity: draft
created: 2026-12-06
updated: 2026-12-06
---

## Raw Concept

**The question this page answers.** A generative engine answers a question, but it first writes its own search queries. What decides those queries, how stable are they, and can anyone see them?

**Sources that synthesize into this page.** One source at present: @sources/arxiv-query-fanout-external-audit-2612.03698.md. The page is `[TENTATIVE]` because one audit supports it, on one date and in two languages.

## Narrative

### The mechanism

An LLM with web search does four things before it answers:

1. It decides whether to search at all.
2. It writes one or more queries. The user does not write these.
3. It retrieves sources and selects some of them.
4. It writes an answer from the selected sources.

The paper calls the system-written queries **derived queries**, and calls the step that produces them **query fan-out**. The term comes from Google's description of AI Mode. A Google patent application calls the same objects *synthetic queries*.

The derived query is a selection point. It sits before retrieval and before citation. Traditional search has an equivalent in indexing and retrieval: a page that fails that step never reaches the user. Here, a page can fail because the engine never asked the question that page answers.

### What the audit found

The audit ran 960 API calls across GPT-5.6 Luna, Claude Sonnet 5.5, Gemini 3.6 Flash, and DeepSeek V4 Flash.

| Measure | Result |
|---|---|
| Derived queries that match the literal query | 9% overall; 0% in OpenAI |
| Derived queries that reappear verbatim in an identical run | 13% |
| Search-decision flips across identical runs | 18 of 192 combinations |
| Queries per use | Anthropic 1.1; Google 1.9–2.0; DeepSeek 2.3–2.4; OpenAI 4.2–4.6 |

Three consequences follow.

**First, a single execution is one sample.** If only 13% of queries survive verbatim into a second identical run, then a one-shot audit measures noise as much as behaviour. This sets a **noise floor for the query layer**, and it sits upstream of the citation noise floor.

**Second, source sets follow the system.** The share of sources from domains that no other audited system retrieved runs from 24% (OpenAI) to 63% (DeepSeek). Two sets track the provider: Google cites YouTube for 11% of its sources, and DeepSeek cites Chinese state media for about 10%.

**Third, language moves more than location.** A Portuguese prompt raises Portuguese derived queries by 65 to 87 points and the `.br` share of sources by 14 to 43 points. User origin had no confirmed effect.

### Observability

The audit scores 13 dimensions of the prompt-to-source path. Each API exposes only part of them: Anthropic 9, OpenAI 7, DeepSeek 6, Google 3. No provider states how it selects sources. Documentation also diverges from delivery.

The paper proposes fields that a provider must return before an outside audit can work: applied location, served model version with a switch notice, a query-to-source map with the full retrieved list, a stable source URL, the cited passage, the search engine and filters used, and the selection rule.

### What follows for practice

- **Measure repeated runs.** One prompt, one run, is not a measurement of AI visibility. The query layer already varies.
- **Do not assume the user phrase is the target phrase.** Write for the intent and the entity, not for one string.
- **Read the language setting.** A local business with a bilingual audience should test both languages, because the engine may switch the query language on its own.
- **Treat provider source sets as distinct.** A citation win on one engine does not transfer.

### What this does not settle

The audit covers API access, not chat interfaces. It covers one date, 12 topics, and two languages. It measures distance from the prompt, not which source wins.

## Snippets

> "The user usually does not see the derived queries, may not know they exist, and has no access to sources that were retrieved but not cited." [Source: arxiv-2612.03698 p.2]

> "Only 9% of derived queries match the literal query, and none do in OpenAI's system; only 13% reappear verbatim across identical executions." [Source: arxiv-2612.03698 p.1]

## Dead Ends

- **Treating query fan-out as query expansion in a classic IR sense.** Fan-out includes language switch, geographic scope, temporal scope, domain targeting, and decomposition.
- **Assuming the engine's failure to search is the same as a failure to rank.** In the audit, 145 of 960 collections never searched at all.
