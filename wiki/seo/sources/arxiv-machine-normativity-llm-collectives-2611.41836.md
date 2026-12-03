---
title: "In search of machine normativity — norms in LLM collectives"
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
| Title | In Search of Machine Normativity: Towards an Approach to Study Normativity in Large Language Models |
| Authors | Stavros Anagnou, Christoph Salge (University of Hertfordshire) |
| arXiv | 2611.41836 [cs.AI] |
| Version date | 2026-11-30 |
| Pages | 17 |
| Inbox location | `research to be indexed/seo/arxiv-2611.41836-in-search-of-machine-normativity-towards-an-appr.pdf` |
| Read status | skimmed (first 8 pages) |

## Narrative

**No SEO link. This is a conceptual paper about social norms in AI collectives.**

The paper asks how to study norms that arise among LLM agents. It argues that current definitions of norms assume a human norm psychology, with shared intentionality and belief attribution. Applied to AI, that framing can only find norms where human and machine psychology overlap, and that overlap may be small.

The authors propose a **cognition-agnostic, behavioural definition**. A group-level regularity counts as a norm if it is socially maintained. They make social maintenance measurable with three properties:

1. **Minimal social interaction** — some information flows between agents.
2. **A stake** — agents have something to gain or lose.
3. **The means to affect that stake** — agents can act on each other.

They add a **multiple-equilibria criterion**. Different communities under similar conditions may settle on different stable regularities. This captures the arbitrariness that marks a norm.

From the definition they derive three tests that can run on any multi-agent system. They apply the tests to two LLM case studies. They conclude that current research either looks for human-like psychology in LLMs or loads stakes into agents by hand. Neither path can reveal the stakes an LLM already carries from training. They propose a two-step method: first detect a regularity by behaviour, then study the mechanism behind it.

### Why it is not SEO work

The subject is emergent collective behaviour and AI alignment. The paper mentions recommendation algorithms only as an example of a system with social effects. It does not study ranking, citations, or answer engines.

Filed here for inventory. The page makes no SEO claim.

## Snippets

> "A regularity is normative only if it is socially maintained; we operationalise social maintenance as three measurable properties: minimal social interaction (information flow), a stake, and the means to affect that stake." [Source: arxiv-2611.41836 p.1]

## Dead Ends

- **Reading "recommendation algorithms spreading low-credibility content" as an SEO finding.** It is a motivating example in the introduction, not a result.
