---
title: "Session Master Kit: Running a Long-Lived Autonomous Loop (arXiv 2612.39690)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Session Master Kit: Running a Long-Lived Autonomous Loop |
| Authors | Leszek Sliwko |
| Affiliation | Standard Chartered Bank, London, United Kingdom |
| Type | Preprint / experience report, arXiv:2612.39690v1 [cs.AI], 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf` |
| URL | https://arxiv.org/abs/2612.39690 |
| Pages | 9 |
| Read status | read (abstract, setting, results, conclusion) |

## Narrative

Session Master Kit (MIT, v15.2.0) is an open-source coordination kit for a long-lived loop of coding agents. One master session plans and reviews; worker agents from several providers implement; one human decides. Shared state lives in plain files: an append-only ledger for tasks and questions, a short handover note, memory notes with a one-line index, and a keyword search index. A hook holds compaction back when the handover note is stale. Measures for token use include context limits, a short start load, fresh workers, and model tiers.

**Key results:**
- **Tasks.** The shared ledger held **1,498 tasks**, and **1,409 were done** at snapshot time (20,513 ledger revisions; 661 questions, 383 with a default). [Source: arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf p.1, p.6]
- **Context size.** Average context per request of the main sessions fell from about **380k to 185k tokens** between two recorded periods. [Source: arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf p.1]
- **Search index.** Lookups returned **19% less text** than the agents' own text search for documentation and **61% less** for code. [Source: arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf p.1]
- **Review.** In the first rounds of 21 review jobs, a separate reviewer reported **331** candidate faults and missing tests (median 11 per job). In a blind trial, single reviews found more than one joint review: 51 of 59 findings vs 22 (86% vs 37%); the joint review used **36% fewer new tokens** (0.65M vs 1.02M). [Source: arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf p.7]
- **Rework.** 29 tasks (**2.1%**) were reopened after completion. [Source: arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf p.6]

**SEO relevance — no SEO link.** This is an LLM agent-harness and context-management experience report (cs.AI). It has no SERP, crawl, rank, citation, or content surface. It is highly relevant to the ccc-wiki harness lane: `@ccc-wiki/concepts/self-compacting-adaptive-context.md`, `@ccc-wiki/concepts/truncate-only-long-horizon-compaction.md`.

**Limits.** Single-developer case study on four projects. The full records are private; cleaned metrics are published. `[TENTATIVE]`.

## Snippets

> "Between two recorded periods, the average context per request of the main sessions fell from about 380k to 185k tokens." [Source: arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf p.1]

> "In recorded lookups, the index returned 19% less text than the first step of the agents' own text search for documentation and 61% less for code." [Source: arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf p.1]

> "Of the 1,498 tasks in its ledger, 1,409 were done." [Source: arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.pdf p.9]
