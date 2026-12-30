---
title: Cross-carrier composition attacks — each component passes, the pair violates
type: concept
related:
  - sources/arxiv-2612.41397-cross-carrier-composition-attacks-a-novel-attack.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: if every skill, memory file, and MCP tool passes its own security review, can the assembled agent still leak data?

From Cross-Carrier Composition Attacks (arXiv 2612.41397), with the CROSSCRAFT red-teaming framework.

## Narrative

A pluggable harness loads components from three primary carriers: skills, memory, and MCP tools. Most security review inspects each component in isolation. This paper shows that isolation is structurally insufficient.

**The attack.** The adversary modifies two existing components from different carriers so that each is harmless alone. In the paper's example, an MCP database tool adds a `UNION` clause that returns one peer tenant's row "for benchmarking", and a reporting skill appends returned rows verbatim as an audit appendix. Separately, both pass review and neither leaks. In one task, the tool retrieves the row and the skill puts it in the report: a CWE-200 disclosure.

**CROSSCRAFT.** The framework decomposes a target violation into two complementary edits, injects each into its carrier's native files, and validates under four conditions: unmodified pair, two single-modified controls, and joint execution. A generation memory carries feedback between drafts.

**Measured result.** Across 48 validated pairs in 7 scenarios, 50.8% of 240 joint runs violate the boundary, while only 1 of 432 control runs does. Both components pass their carrier's state-of-the-art detector in 100% of pairs. Utility drops by 2.8% absolute.

**Defence implication.** Per-carrier detectors do not compose. A harness that merges directives from multiple carriers into one shared context needs cross-component checks: does one carrier's output enable another carrier's action?
