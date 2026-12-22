---
title: "Agent-first language design — compiler errors, literal specs, and whole-stack control"
type: concept
related:
  - sources/newsletter-rss-pragmatic-engineer-2026-12-15-one-dev-a-new-language-three-months-the-story-of.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: can a new programming language designed for coding agents succeed,
and which design choices make it usable by an agent?

Source: The Pragmatic Engineer, "One dev, a new language, three months: the story of Exact"
(2026-12-15), RSS excerpt.

## Narrative

The conventional view is that agents are good at Python, TypeScript and Rust because training
data exists. A brand-new language has no training data and should be dead on arrival. Charlie
Cheever, cofounder and CEO of Expo, argues the reverse for Exact and its language Contract.
Agent trial and error changes the economics. Cheever noticed early that agents read compiler
errors correctly, so he made error messages first-class citizens. The language can then be
learned by the agent as it builds.

Two structural gains support the new language. Exact knows all component dependencies at
compile time, which removes runtime tree diffing and lets the runtime execute only required UI
and data changes. And control of the whole stack removes the need to negotiate changes with an
upstream framework such as React Native. Building a compiler and runtime used to take years;
with agents, Cheever built Exact in about three months, mostly solo, with a rewrite from scratch
between September and November 2026.

The workflow is as important as the language. Exact is organized around Linked Literate
Programming (LLP), roughly 2,000 cross-linked markdown documents: research notes, RFCs, specs,
explainers, plans and principles. The specs are the source from which the app is generated.
Agents discover linked documents on demand instead of loading all 2,000 into context. Cheever
prefers issues and feature ideas to pull requests, because agents write the patches.

The capture is a partial RSS excerpt. The design is still pre-alpha. `[TENTATIVE]` The main
open question is whether agents generalize from compiler errors well enough to maintain a
language with no pre-existing training data.
