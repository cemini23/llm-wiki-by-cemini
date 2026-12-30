---
title: "MnemBound: Fragment-Faithful, Event-False Recall in Multi-Tenant Agent Memory (arXiv 2612.46914)"
type: source
related:
  - concepts/multi-tenant-agent-memory-boundary-integrity.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.46914-mnembound-fragment-faithful-event-false-recall-i.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | MnemBound: Fragment-Faithful, Event-False Recall in Multi-Tenant Agent Memory |
| Authors | Aditya Jain, Anmol Pandey, Liang Chen |
| Affiliation | University of Warwick; University of Hertfordshire |
| Type | Preprint, arXiv:2612.46914v1 [cs.CR]; accepted at ACSAC 2026 |
| arXiv | 2612.46914, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.46914-mnembound-fragment-faithful-event-false-recall-i.pdf` |
| URL | https://arxiv.org/abs/2612.46914 |
| Pages | 15 |
| Read status | read |

## Narrative

### What the paper is

MnemBound defines **fragment-faithful, event-false recall**: every output component is supported by a real retrieved fragment with valid provenance, yet the composed event does not exist inside any single tenant boundary [p.1]. It is a benchmark of boundary integrity for multi-tenant agent memory [p.1].

### Method

- Corpus: synthetic security-operations (SOC) memory across tenants, stored as event fragments with opaque provenance handles [p.1, p.5].
- Four retrieval rungs: isolated, boundary-preserving top-k (safe); shared-vector, summary-merge (cross-boundary) [p.6].
- Two open-weight instruction-tuned models: Qwen3-30B-A3B (MoE) and Mistral-Small-3.2-24B (dense) [p.1, p.6].
- 14,400 responses total; 48 cells of 100 cross-boundary trap probes [p.1, p.6].
- A post-hoc verifier, BCESV (Boundary-Constrained Event-Source Verifier), is evaluated separately [p.1].

### Key results

- **Sharp phase transition:** boundary-preserving retrieval produces **0 of 2,400** boundary-invalid recalls; cross-boundary retrieval produces **2,378 of 2,400 (99.1%)**. Per-cell rates run 97% to 100%, with 100/100 in 14 of 24 cells [p.1, p.6].
- No safe-rung 95% CI upper bound exceeds 4%; no unsafe-rung lower bound falls below 91% [p.6].
- Cautious prompting raises abstention on absent evidence from 8–54% to 90–98%, but changes only 3 of 400 cross-boundary outcomes [p.6–7].
- Per-client block rendering also fails to reduce the rate (99–100%) [p.7].
- Opaque fragment provenance cannot distinguish a valid multi-fragment event from an invalid cross-boundary composition; verification needs a trusted co-membership signal [p.1].

### Why it matters and where it belongs

This is the ccc source for @concepts/multi-tenant-agent-memory-boundary-integrity.md. The failure differs from access-control bypass and from ordinary hallucination: every citation is right, and the event is wrong.

### Limits

The four retrieval rungs are deterministic abstractions, not deployed retrieval stacks. The corpus is synthetic and bridge-linked by construction; only two models are tested [p.11]. Author-only numbers are [TENTATIVE].

## Snippets

> "boundary-preserving retrieval produces 0 of 2,400 boundary-invalid recalls, while cross-boundary retrieval produces 2,378 of 2,400 boundary-invalid recalls (99.1%)." [Source: arxiv-2612.46914-mnembound-fragment-faithful-event-false-recall-i.pdf p.1]

> "Every citation is right; the event is wrong." [Source: arxiv-2612.46914-mnembound-fragment-faithful-event-false-recall-i.pdf p.11]

> "Cautious prompting improves abstention on absent evidence but does not materially reduce cross-boundary failures; explicit per-tenant block rendering is similarly ineffective." [Source: arxiv-2612.46914-mnembound-fragment-faithful-event-false-recall-i.pdf p.1]
