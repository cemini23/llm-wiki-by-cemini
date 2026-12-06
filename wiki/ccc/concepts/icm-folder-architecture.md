---
title: "ICM folder architecture — three primitives for agent-readable repositories"
type: concept
related:
  - sources/eval-gh-v1015-url-06-icm-architect.md
  - concepts/agent-skills-progressive-disclosure.md
  - concepts/harness-de-bloat-4x4-pattern.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: how do you make a folder tree that an agent can enter cold, load the minimum context, and act without drift?

Synthesised from: @sources/eval-gh-v1015-url-06-icm-architect.md (Interpretable Context Methodology, MIT skill plus optional standard-library Python checkers).

## Narrative

ICM treats the **folder structure as the agent architecture**. A repository is not documentation plus code. It is a sequence of stages with contracts between them.

### The three primitives

1. **Sequence.** Numbered stage folders. Each stage has one contract, such as what comes in and what must exist before the next stage starts.
2. **Shelf.** Uniform template folders. Repeating artefacts use the same shape every time, so an agent can infer the shape once.
3. **Catalog.** Thin, pointer-only `AGENTS.md` files. A catalog names files and says when to open them. It does not restate their content.

### File classes

ICM classifies every file in a workspace:

- **catalog** — pointer only
- **contract** — rules for a stage
- **factory** — produces artefacts
- **product** — the output
- **dead** — nothing reads it

A file that is not one of the first four is a candidate for deletion. That classification is the anti-bloat lever: dead files are a named class, not a judgement call.

### Deterministic checks

The skill ships optional zero-dependency Python 3 scripts. They check three things:

- link and input-path resolution
- quote-to-source fidelity
- a "walk test" — a fresh agent orients from the folders alone, with no human help

The walk test is the important one. It converts "the documentation is clear" from a feeling into a pass or fail.

### Why it fits the workstation harness

- Zero runtime footprint when used as a convention plus a stateless checker.
- Deterministic validation replaces prose rules.
- It is the structural counterpart to prompt-side pruning. @concepts/harness-de-bloat-4x4-pattern.md removes instructions from the prompt; ICM removes the need for those instructions by making the filesystem legible.

It pairs with @concepts/agent-skills-progressive-disclosure.md: the catalog is level 1, the stage contract is level 2, and the product files are level 3.

### Limits

- **Over-structuring.** A one-prompt task does not need stage folders. Restrict ICM to repeatable multi-step pipelines.
- **Single author.** The project has one primary author plus AI co-authors. Maintainability is unproven.
- **Unverified source claims.** Licence, dependencies, and the local-first claim come from the eval document only. No Phase-0 audit has run. `[NEEDS VERIFICATION 2026-12-06]`

### Bake-off gate

Apply it to one multi-step pipeline, such as a cartridge pipeline or a weekly ticket triage. Pass needs three results:

- zero broken links or paths caught deterministically
- a fresh session passes the walk test
- at least 20% fewer orientation input tokens than the baseline
