---
title: "eval v10.15 URL 7 — DrCintas/quantum-safe (PQC Claude skill, licence unverified)"
type: source
related:
  - concepts/lattice-pqc-hardness-watch.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | DrCintas/quantum-safe |
| Source type | URL — GitHub repository |
| URL | https://github.com/DrCintas/quantum-safe/ |
| License | NOT FOUND — the repo is live, but no SPDX licence file was indexed. [NEEDS VERIFICATION 2026-12-06] |
| Stars / commits / issues | NOT FOUND / NOT FOUND / NOT FOUND (the repository is confirmed live, not a 404) |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — a section in that document, not a separate file |
| Evaluated | 2026-12-06 (eval v10.15) |

## Narrative

### What it is

A Claude Code Agent Skill and plugin. The install path is `/plugin marketplace add DrCintas/quantum-safe` then `/plugin install quantum-safe@quantum-safe`. A user can also copy the skill to `~/.claude/skills/`.

The skill claims to migrate an existing codebase to post-quantum cryptography (PQC), or to start a new project quantum-safe, without breaking functionality. The eval could not confirm the claim.

### Licence status

**Treat the licence as unknown. Do not assume a permissive one.**

The eval found no SPDX licence file. Default copyright therefore applies until a licence appears. Do not install this skill, do not copy its prompts into client work, and do not redistribute it. [NEEDS VERIFICATION 2026-12-06]

### Revenue lens

- Revenue hypothesis: none. No Priority #1 to #3 product has a PQC migration customer requirement or a compliance revenue gate.
- Revenue confidence: none. Revenue timeline: speculative.
- Project fit: none.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.
- Improvement: a niche PQC migration prompt reference.

### Tier under the dual-track rubric

Context. Harness verdict NONE. The skill fails Gate #3 compliance on the unverified licence. It also fails the maturity and bloat checks. It adds specialised PQC prose to the Claude Code context with no measurable efficiency gain.

Cryptographic correctness is also unverified. The eval did not check the prompts against the NIST PQC standards. A PQC migration prompt that names the wrong parameter set, or a hybrid scheme incorrectly, produces broken code that looks correct. Background on the lattice hardness story: @concepts/lattice-pqc-hardness-watch.md.

### Implementation notes

- License and local-first gate: N/A. The licence is NOT FOUND. Do not install.
- Business risk: unverified licence, unverified maintenance status, and unverified cryptographic correctness.
- [NEEDS VERIFICATION 2026-12-06]: confirm the exact SPDX licence, the commit history, and the NIST PQC standard alignment (ML-KEM / ML-DSA) before citing this skill in any migration note.

### Routing

Cross-wiki routing: Cybersec wiki primary, CCC wiki secondary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "License: NOT FOUND (repo confirmed live via GitHub search hits, but SPDX license file was not indexed)" [Source: eval v10.15 URL 7, retrieved 2026-12-06]
