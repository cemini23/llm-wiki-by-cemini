---
title: "Lattice PQC hardness watch (deterministic GapSVP)"
type: concept
tags: [concept, pqc, lattice, watch]
keywords: [GapSVP, SVP, lattice PQC, deterministic NP-hardness]
related:
  - sources/arxiv-2608-14529-deterministic-gapsvp-hardness.md
  - sources/eval-v1015-url-07-drcintas-quantum-safe.md
maturity: draft
created: 2026-08-18
updated: 2026-12-06
wire_status: wont_wire
---

## Relations

- @sources/arxiv-2608-14529-deterministic-gapsvp-hardness.md
- @sources/eval-v1015-url-07-drcintas-quantum-safe.md — PQC migration skill with an unverified licence; do not install

## Raw Concept

What changed in the worst-case hardness story for lattice problems that underwrite LWE-style PQC?

## Narrative

Hair–Sahai 2608.14529 give a **deterministic** (not randomized) poly-factor NP-hardness result for GapSVP in ℓp, p > 2. Advisory watch only: it does not yield a cryptanalytic break, a product wire, or a clone. Re-check if a follow-on paper claims an attack reduction.

### Migration tooling is a separate question (2026-12-06)

Hardness is not the whole risk. The other half is the migration tool that rewrites the code. The eval wave found one PQC migration skill for Claude Code with **no indexable licence file** and no measurable maturity. Do not install it, and do not copy its prompts into client work, until the licence and the NIST PQC alignment (ML-KEM / ML-DSA) are confirmed. A wrong parameter set produces broken code that looks correct. See @sources/eval-v1015-url-07-drcintas-quantum-safe.md.
