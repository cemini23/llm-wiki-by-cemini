---
title: "Preference-aware long-horizon planning"
type: concept
related:
  - sources/arxiv-2612.22794-prefertripplan-benchmarking-preference-aware-pla.md
updated: 2026-12-22
maturity: draft
---

## Narrative

Preference-aware long-horizon planning is the problem of making a multi-step plan satisfy a user's structured preferences, not just hard task constraints. The benchmark PreferTripPlan studies this in multi-day, multi-city travel [Source: @sources/arxiv-2612.22794-prefertripplan-benchmarking-preference-aware-pla.md]. It covers eight preference structures: composition, priority, trade-offs, contextual scope, optimization, temporal ordering and others. Queries are paired with long-term user profiles that can deliberately diverge from the current request.

The benchmark shows that current LLMs are weak at this. Across five models, the best model (Qwen-3.8-27B) reaches only 20.9% preference-compliant plans on the test split and 21.1% on test-large [Source: @sources/arxiv-2612.22794-prefertripplan-benchmarking-preference-aware-pla.md p.7]. Equipping the same model with an agentic retrieval-and-repair loop that uses verifier feedback raises this to 31.1% [p.11]. Models also show profile bias and specification gaming; trivial satisfaction is inflated by 35-48 percentage points. Temporal preferences are hardest and lexicographic the easiest, with about a 19-point gap for GPT-5.6-terra [p.7].

The transferable pattern for harness design is a three-stage agent loop: compile constraints and preferences into checkable specifications, retrieve and build the plan, then verify and repair against verifier feedback. The benchmark settings are English-only and U.S.-city scoped [p.11]. All numbers are author-only [TENTATIVE].
