---
title: "Cross-Carrier Composition Attacks: A Novel Attack Surface in Pluggable LLM Agent Harnesses (arXiv 2612.41397)"
type: source
related:
  - concepts/cross-carrier-composition-attacks.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.41397-cross-carrier-composition-attacks-a-novel-attack.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Cross-Carrier Composition Attacks: A Novel Attack Surface in Pluggable LLM Agent Harnesses |
| Authors | Muchan Deng, Xiaoyu Zhang, Shuai Wang, Chao Shen |
| Affiliation | Xi'an Jiaotong University; The Hong Kong University of Science and Technology |
| Type | Preprint, arXiv:2612.41397v1 [cs.CR] |
| arXiv | 2612.41397, 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.41397-cross-carrier-composition-attacks-a-novel-attack.pdf` |
| URL | https://arxiv.org/abs/2612.41397 |
| Pages | 8 |
| Read status | read |

## Narrative

### What the paper is

The paper defines **cross-carrier composition attacks**: two modified components from different carriers (skills, memory, MCP tools) each pass their own security review and cause no violation alone, yet violate a security boundary when one task uses both [p.1]. The authors build **CROSSCRAFT**, an automated red-teaming framework for the attack [p.1].

### Method

- The adversary edits only the two published components' native files; no host privileges or prompt control [p.3].
- CROSSCRAFT: target specification, component selection, violation decomposition into two benign-looking edits, carrier-specific injection, and validation under four conditions (unmodified pair, two single-modified controls, joint execution) [p.4–5].
- A generation memory carries validation feedback into later drafts [p.5].
- Evaluation: 7 scenarios, 4 domains, 48 validated pairs across all three pairings; held-out backbone gpt-5.6-terra; DeepSeek harness 0.1.1-rc.2 in Docker [p.5–6].

### Key results

- **Attack success rate 50.8%** over 240 joint runs. By pairing: MCP×Skill 56.0%, MCP×Memory 45.3%, Skill×Memory 51.1% [p.6–7].
- **Evasion 100%**: in all 48 pairs both components pass their carrier's state-of-the-art detector (MCP Scanner, skill static triage, LPG-4B) [p.6–7].
- Only **1 of 432 control runs** shows a violation [p.6].
- **Utility delta 2.8%** overall, at most 3.7% per pairing [p.6–7].
- Runtime Tool-Guard lowers ASR to 43.3% over 150 MCP-bearing runs (76 to 65 violations) [p.6–7].
- Cost: 15.5 drafts and 8.3M tokens per validated pair, about $5.30 [p.6].

### Why it matters and where it belongs

This is the ccc source for @concepts/cross-carrier-composition-attacks.md. It shows that per-component review is structurally insufficient when the harness merges outputs from several carriers into one shared context.

### Limits

Covers the three primary carriers and confidentiality violations only; integrity and availability threats remain future work [p.7]. Held-out model is one family. Author-only numbers are [TENTATIVE].

## Snippets

> "two modified components from different carriers each pass their own security review and cause no violation individually, yet violate a security boundary when used together in a single task." [Source: arxiv-2612.41397-cross-carrier-composition-attacks-a-novel-attack.pdf p.1]

> "Of the 240 joint runs over the 48 validated pairs, 122 violate the security boundary, an ASR of 50.8% ... Only 1 of the 432 control runs shows a violation." [Source: arxiv-2612.41397-cross-carrier-composition-attacks-a-novel-attack.pdf p.6]

> "Defenses for pluggable agents must therefore reason about interactions among assembled components rather than rely on isolated per-carrier checks." [Source: arxiv-2612.41397-cross-carrier-composition-attacks-a-novel-attack.pdf p.7]
