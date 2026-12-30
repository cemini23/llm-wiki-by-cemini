---
title: Multi-tenant agent memory boundary integrity — fragment-faithful, event-false recall
type: concept
related:
  - sources/arxiv-2612.46914-mnembound-fragment-faithful-event-false-recall-i.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: if every retrieved memory fragment is authorized and has valid provenance, can the agent still produce an event that never happened in any one tenant?

From MnemBound (arXiv 2612.46914, ACSAC 2026).

## Narrative

Multi-tenant agent memory usually enforces fragment-level access control. This paper defines a second, compositional failure: **fragment-faithful, event-false recall**. Each output component is supported by a real retrieved fragment with valid provenance, yet the composed event does not correspond to any single event inside one tenant boundary.

A SOC example: Client A has normal payroll-host traffic; Client B has a ransomware incident. The agent combines both and recalls that Client A's host was involved in ransomware. Every citation is real; the event is false.

The empirical result is a sharp phase transition. Across 14,400 responses from two open-weight models:

| Retrieval | Boundary-invalid recall |
|-----------|-------------------------|
| Boundary-preserving (2 rungs) | 0 / 2,400 (0.0%) |
| Cross-boundary (2 rungs) | 2,378 / 2,400 (99.1%) |

Per-cell rates are 97–100% on unsafe rungs, and no cell lands in between. Cautious prompting raises abstention on absent evidence but changes only 3 of 400 cross-boundary outcomes. Explicit per-client block rendering also fails.

A post-hoc verifier (BCESV) cannot fix this with opaque per-fragment handles. Reliable verification requires a trusted signal of whether two fragments share a boundary.

Design rule: fragment-level authorization and provenance are necessary but not sufficient. Retrieval must preserve tenant-event boundaries before generation, or verification must carry a trusted co-membership signal after it.
