---
title: Prompt-cache-aligned context management — TokenPilot pattern
type: concept
tags: [concept, prompt-cache, context-management, tokenpilot, k121]
keywords: [2606.17016, cache-continuity, lifecycle-eviction, ingestion-compaction]
related:
  - sources/arxiv-tokenpilot-cache-efficient-context-2606.17016.md
  - entities/tools/lightmem2.md
  - concepts/token-economics-and-prompt-caching.md
  - concepts/three-cache-architecture.md
  - concepts/mcp-context-optimization.md
  - concepts/tool-response-context-pruning-summarization.md
  - entities/tools/lazy-tool.md
  - concepts/storage-budgeted-agent-memory-compression.md
  - sources/brief-k121-tokenpilot-safeclaw-gatekeepers-prod-2026-06-21.md
  - concepts/exact-stateful-tokenization-agentic-serving.md
  - sources/arxiv-toktier-exact-stateful-tokenization-2607.29678.md
  - entities/tools/toktier.md
  - sources/arxiv-underpar-budget-capped-proof-harness-2612.07926.md
maturity: draft
created: 2026-06-21
updated: 2026-12-08
---

## Relations

- `@sources/arxiv-tokenpilot-cache-efficient-context-2606.17016.md` — TokenPilot paper
- `@entities/tools/lightmem2.md` — MIT reference implementation
- `@concepts/token-economics-and-prompt-caching.md` — 5-minute TTL discipline
- `@concepts/three-cache-architecture.md` — prefix stability rules
- `@concepts/mcp-context-optimization.md` — four-layer MCP cost stack
- `@concepts/tool-response-context-pruning-summarization.md` — content reduction without cache bust
- `@entities/tools/lazy-tool.md` — stable tool surface for cache hits
- `@concepts/storage-budgeted-agent-memory-compression.md` — memory budget peer
- `@concepts/exact-stateful-tokenization-agentic-serving.md` — K238 TokTier TTFT under high cache hits

## Raw Concept

How do we shrink agent context without destroying prompt-cache continuity?

## Narrative

**Core trade-off** [TENTATIVE — 2606.17016]: text sparsity vs **prompt cache continuity**. Truncation/compaction that mutates input boundaries causes KV cache misses even when tokens drop.

### TokenPilot mechanisms

| Mechanism | Scope | CCC mapping |
|-----------|-------|-------------|
| Ingestion-Aware Compaction | Global prefix stabilization | Filter noise at MCP ingest; lazy-tool stable catalog |
| Lifecycle-Aware Eviction | Local segment utility | Evict stale turns when task completes; keep prefix stable |

**Claimed savings:** ~61% cost on PinchBench/Claw-Eval with competitive accuracy.

### Harness rules

1. Never compact across **stable prefix boundaries** (CLAUDE.md, rules, tool catalog header).
2. Evict **completed task spans** on conservative batch schedule — align with `@concepts/handoff-validity-agent-harness.md` completion evidence.
3. Measure cache hits via billing dashboards (`@entities/tools/ai-token-monitor.md`) when adopting LightMem2.

**Install:** LightMem2 **CONDITIONAL-GO** — evaluate vs claude-mem + manual pruning before prod.

### K238 TokTier (2026-08-03)

At ~94% prompt-cache hit rates, **re-tokenization** (not KV miss) can dominate TTFT — up to 64% per K238. Stateful exact incremental tokenization preserves cache-continuity *and* avoids full re-tokenize on append. See `@concepts/exact-stateful-tokenization-agentic-serving.md`.

### Delta conversations — the bill follows uncached tokens (2026-12-08)

UnderPar measures the trade directly. Instead of resending the turn in full, each later turn appends only new information and reuses the cached prefix. Two successive runs on the same 47 Lean problems:

| Metric | Full resend | Delta conversation |
|--------|-------------|--------------------|
| Input tokens per call | baseline | +24% |
| Mean input cost per call | baseline | about −10% |
| Uncached input billed at standard rate | 5,793 tokens per call | 175 tokens per call |

The token count went up and the bill went down. That is the rule this page exists to state: **optimise uncached tokens, not context length.** A policy that looks worse on total tokens can be cheaper, and a policy that looks better on total tokens can cost more if it disturbs the prefix.

Same rule, different mechanism from TokenPilot. TokenPilot avoids cache misses by not mutating boundaries. The delta conversation avoids them by construction: the history never moves, only the tail grows. See `@sources/arxiv-underpar-budget-capped-proof-harness-2612.07926.md`.

## Snippets

> "Managing context growth is an essential prerequisite for sustainable real-world deployment."

> — [Source: arxiv-2606.17016-tokenpilot-cache-efficient-context-management-fo.pdf]
