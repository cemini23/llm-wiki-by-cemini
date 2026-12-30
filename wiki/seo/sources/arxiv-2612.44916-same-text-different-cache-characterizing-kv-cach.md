---
title: "Same Text, Different Cache: Characterizing KV Cache Interventions in LLM Agents (arXiv 2612.44916)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Same Text, Different Cache: Characterizing KV Cache Interventions in LLM Agents |
| Authors | Arya Raeesi, Isak Olav Sjøberg, Einar Nævdal |
| Affiliation | Norwegian University of Science and Technology (NTNU); independent researcher |
| Type | Preprint, arXiv:2612.44916v1 [cs.OS], 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf` |
| URL | https://arxiv.org/abs/2612.44916 |
| Pages | 16 |
| Read status | read (abstract, results, conclusion, limitations) |

## Narrative

The paper measures what happens when a serving system deletes old tool responses from an LLM agent's KV cache. The authors replay single LLM calls with different cache contents and measure the change in the agent's next action. They test three open-weight models: gpt-oss-20b, Qwen3-30B-A3B-Thinking-2507, and Tongyi-DeepResearch-30B-A3B. The benchmarks are SWE-bench Verified (coding) and BrowseComp-Plus (search).

**Key results:**
- **Dropping old tool responses costs little.** Removing up to **81.4%** of the context from the cache changes the next action at least **83.7% less** than removing all earlier messages and responses. Retain keeps **83.7–99.6%** of the No-History distance. [Source: arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf p.1, p.5]
- **The agent's own messages carry the state.** For gpt-oss on BrowseComp-Plus, the recovered 89.3% is 73.1% text and 16.2% cache. The text part is at least **71.5%** for every model and benchmark. [Source: arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf p.5]
- **Cheaper cache restore.** Recomputing an evicted cache from the remaining context gives the first token up to **12.7× sooner** than recomputing from the full context; the cheaper cache changes the next action at least **84.9% less** than full recomputation. [Source: arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf p.1]
- **What the cache does not keep.** The retained cache does not let the agent reproduce a detail that the agent's own message leaves out: under Retain, 0 of 400 outputs contain the omitted code (Full: at least 99% do). [Source: arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf p.5]

**SEO relevance — no SEO link.** This is an LLM-serving systems paper (cs.OS). It concerns GPU memory and KV cache management. It has no web-search, ranking, citation, or content surface. Related ccc-wiki lane: `@ccc-wiki/concepts/kv-cache-working-set-serving.md`.

**Limits.** Single calls are replayed in a custom system (AKV on SGLang); 25 tasks per benchmark per model. `[TENTATIVE]`.

## Snippets

> "Removing up to 81.4% of the context from the cache changes the agent's next action at least 83.7% less than removing all earlier messages and responses." [Source: arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf p.1]

> "The retained cache of a message thus does not let the agent reproduce a detail that the message leaves out." [Source: arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf p.5]

> "recomputing it from only the remaining context gives the first token up to 12.7 times sooner than recomputing it from the full context." [Source: arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.pdf p.1]
