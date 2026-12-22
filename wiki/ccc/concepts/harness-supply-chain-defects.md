---
title: "Scanning the Harness: Supply-Chain Defects in AI Coding-Agent Configurations (CCC K350)"
type: concept
tags: [concept, k350]
keywords: [2609.07360, k350]
related:
  - sources/arxiv-scanning-harness-supply-chain-defects-2609.07360.md
  - concepts/phase1-adopt-wire.md
  - briefs/2026-09-11_ccc-k346-k357-sip-ready.md
  - concepts/similarity-score-not-independence.md
  - sources/arxiv-2612.26854-malicious-thoughts-compiling-malware-into-langua.md
maturity: draft
wire_status: policy_wired
wire_target: ".cursor/rules/cemini-phase1-policy-wires.mdc"
created: 2026-09-11
updated: 2026-12-22
---

## Relations

- `@sources/arxiv-scanning-harness-supply-chain-defects-2609.07360.md`
- `@concepts/phase1-adopt-wire.md`
- `@briefs/2026-09-11_ccc-k346-k357-sip-ready.md`

## Raw Concept

K350: Cybersec-primary + ADOPT policy — synthesized from arXiv 2609.07360.

## Narrative

Coding-agent **harness artifacts** (CLAUDE.md, skills, hooks, MCP declarations, subagents) form an unvetted dependency layer from marketplaces/repos — no lockfile, no install-time check, developer privileges. Empirical supply-chain defect study. CCC: run cursor-security-preflight before third-party harness adoption; pairs K274 CDH trajectory audit + skill-vetting. **No PoCs.**

## Snippets

> "See source page for arXiv 2609.07360 locators." [Source: CCC K350 synthesis]
