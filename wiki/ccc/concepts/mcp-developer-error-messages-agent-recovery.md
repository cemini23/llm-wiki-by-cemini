---
title: "MCP Error Messages Written for Developers Hurt the Most Capable Agents Most (CCC K402)"
type: concept
tags: [concept, k402]
keywords: [2609.35381, k402]
related:
  - sources/arxiv-mcp-developer-error-messages-hurt-agents-2609.35381.md
  - concepts/phase1-adopt-wire.md
  - briefs/2026-09-29_ccc-k401-k405-sip-ready.md
  - concepts/agent-written-fuzz-harness.md
  - sources/arxiv-wake5-solidity-fuzzing-mcp-2611.09307.md
  - sources/eval-gh-v1015-url-16-tov.md
maturity: draft
wire_status: policy_wired
wire_target: ".cursor/rules/cemini-phase1-policy-wires.mdc"
created: 2026-09-29
updated: 2026-11-10
---

## Relations

- `@sources/arxiv-mcp-developer-error-messages-hurt-agents-2609.35381.md`
- `@concepts/phase1-adopt-wire.md`
- `@briefs/2026-09-29_ccc-k401-k405-sip-ready.md`

## Raw Concept

K402: ADOPT policy + eval — arXiv 2609.35381.

## Narrative

**MCP error messages written for developers** — half of actionable error steps assume capabilities the agent caller lacks (terminal, config edit, browser); hurts strongest tool users most (pairs K368 implicit trust / K259 tool grounding / K351 edge reliability). **ADOPT policy + eval** — agent-native error surfaces. No clone. Runtime **`wont_wire`**; concept **`policy_wired`**.

## Snippets

> "See source page for arXiv 2609.35381 locators." [Source: CCC K402 synthesis]
