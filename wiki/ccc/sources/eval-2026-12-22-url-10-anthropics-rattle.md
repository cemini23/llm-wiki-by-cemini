---
title: "eval 2026-12-22 URL 10 — anthropics/rattle (Context, HARNESS_NONE)"
type: source
related:
  - concepts/formal-verification-faithfulness-gap.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | anthropics/rattle |
| Source type | URL — GitHub repository. Section "URL 10" inside the batch evaluation document (batch 2026-12-22) |
| URL | https://github.com/anthropics/rattle |
| Licence | **NOT FOUND** (exact LICENSE page body was not retrieved). Not targeted for integration or install |
| Stars / commits / issues | 30,149 stars, 2,454 forks (GitHub Search API snapshot Dec 22, 2026 05:10 UTC via MLQ.ai; earlier snapshots showed >12,000 at ~24h and close to 18,000 on Dec 20) / 2026-12-17 (single unmaintained commit 3237c149639) / 615 open issues and pull requests combined (including viral PR #27 "No Thanks" at 17,301 reactions) |
| Tier | **Context** |
| Harness verdict | **HARNESS_NONE** (document field: `NONE`) |
| Brief action | **WIKI_ONLY_NO_BRIEF** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

### What it is — [TENTATIVE], not re-verified on 2026-12-22

An experimental Rust-like dependently typed language (`rattle/`), cubical proof assistant (`antt/`, ~500 MB), and formal x86-64/Linux model (`x86-model/`). Released Dec 17, 2026 as a single commit (3237c149639; 59,151 files / 13,271,239 lines per PR #27 stats, vs 59,147 files cited by a third-party audit) by Sujay Jayakar, Ben Driscoll, and Rohan Yadav. It bundles two Agent Skills that teach LLMs to write requires/ensures contracts and loop invariants before code. The rule is "if a goal is false, fix the code, not the proof" and never weaken a contract to force a build.

The README explicitly warns: "Research preview. Not maintained and not accepting contributions," not security audited, do not use in production, front-end lowering to MIR is trusted (unverified), and AnTT/Rattle have known holes. It requires x86-64 Linux with AVX2, 32 GiB RAM, and roughly 4–6 hours on 12 cores to bootstrap.

### Verdict reasoning

Despite 30,149 viral stars, Rattle is an explicitly unmaintained, unaudited research preview. It demands x86-64 Linux AVX2, 32 GiB RAM, and a 4–6 hour bootstrap. It fills zero product gaps across Priority #1–#3 stacks and fails Gate #3 maturity/footprint checks for HARNESS. Log strictly as Context in the CCC wiki for its contract-first LLM-verification thesis. Its SPDX LICENSE remains unverified if its two bundled Agent Skills are ever inspected.

- **Harness fit:** none.
- **Leverage claim:** none actionable today (4–6 hour x86-64 Linux bootstrap, known soundness holes, unmaintained); philosophical echo only of our existing deterministic-gate discipline.
- **Bloat delta:** N/A (would be prohibitive if compiled locally).
- **Business risk:** zero if wiki-only; large wasted engineering time if anyone attempts a local build or production use.
- **Cross-wiki routing:** CCC wiki (LLM-authored formal verification milestone); Cybersec wiki (trusted-base and threat-model transparency note).

### Open questions

- `[NEEDS VERIFICATION 2026-12-22]` SPDX LICENSE text, if excerpts from its two Agent Skills are ever referenced.

## Snippets

Verbatim quotes from URL 10 of the batch document:

> "Research preview. Not maintained and not accepting contributions,"

> "Bundles two Agent Skills teaching LLMs to write requires/ensures contracts and loop invariants before code, applying the rule "if a goal is false, fix the code, not the proof" and never weakening a contract to force a build43."

> "Despite 30,149 viral stars41, Rattle is an explicitly unmaintained, unaudited research preview demanding x86-64 Linux AVX2, 32 GiB RAM, and a 4–6 hour bootstrap39."

> "Requires x86-64 Linux with AVX2, 32 GiB RAM, and roughly 4–6 hours on 12 cores to bootstrap39."
