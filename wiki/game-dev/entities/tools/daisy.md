---
title: "daisy — static binary translation with D3D-to-Metal AOT recompilation (PolyForm Noncommercial)"
type: entity
related:
  - "@osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md"
  - "@osint-wiki/concepts/agent-link-evaluation-gates-v1013.md"
updated: 2026-11-29
maturity: draft
---

## Raw Concept

Surfaced by
@osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md, URL 17,
**Context** tier. Routed to Game-dev.

The question this page answers: **how does an old Windows game run on a Mac without the
source?**

## Narrative

### What it does

`nullmoth/daisy` v1.0, released 2026-11-29. It performs **static binary translation** —
lifting x86 machine code into an intermediate representation and recompiling it ahead of
time for a different architecture — plus **D3D-to-Metal** graphics translation.

That is the recompilation approach used by the recent wave of console and PC ports,
rather than emulation.

### Why it is Context and not more

**The licence blocks use.** PolyForm Noncommercial forbids commercial use, and game-time
is a commercial SKU. That ends the question for any shipping purpose.

Beyond the licence, the fit is thin. game-time is a browser game written in TypeScript
over WebGL. It has no binary to translate and no D3D call to map. The technique solves a
problem this project does not have.

### What is worth reading

The **AOT-versus-JIT tradeoff**. Ahead-of-time translation produces a native binary with
predictable performance and no runtime translation cost; it cannot handle
self-modifying code. JIT handles that class and pays per-frame translation overhead.

For a deterministic simulation the first property is the interesting one: a translated
binary is fixed, so a replay runs the same instructions every time. That is a
determinism argument, not a porting argument, and it is the only part that touches our
work.

### Where it would actually apply

Legacy preservation — running an old title that has no source. Not game-time.

### Status

Context, reference only. PolyForm Noncommercial excludes any commercial use.

## Snippets

> Static binary translation and D3D-to-Metal AOT recompilation.
> [Source: Multi-Wiki Batch Link Evaluation.docx, URL 17]

## Dead Ends

- **Using it for a commercial build.** PolyForm Noncommercial forbids it.
- **Looking for a fit in a TypeScript browser game.** There is no binary to translate.
