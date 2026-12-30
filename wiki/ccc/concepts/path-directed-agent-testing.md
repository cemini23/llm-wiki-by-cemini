---
title: Path-directed agent testing — solve the guards, then align the trace
type: concept
related:
  - sources/arxiv-2612.44623-where-should-this-agent-go-path-directed-testing.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: how do you force a directive-following agent down a specific policy branch and verify it stayed compliant?

From AGENTGO (arXiv 2612.44623), evaluated across 269 directives and 4,808 runs.

## Narrative

An agent governed by a natural-language directive (skill, SOP, system prompt) has a control-flow graph that code tests do not see. AGENTGO makes that graph testable.

**Compile and target.** An agent control-flow graph (ACFG) is compiled from the directive. A target path is an ordered sequence of branch decisions. Joint branch guards are solved with Z3 to synthesize a concrete user prompt that makes the target path reachable.

**Align and classify.** After execution, the trace is aligned over the full ACFG. A three-judge oracle classifies each run into five mutually exclusive outcomes: PASS, PATH_DEVIATION, EXEC_VIOLATION, TOOL_GEN_ERROR, and ENV_LIMIT. This separates agent defects from test-generation issues and environment limits.

**Two findings that generalize.** First, directed prompts hugely raise coverage: macro target yield 88.2% vs 58.0% for undirected generation. Removing Z3 drops structural alignment from 51.0% to 30.6%. Second, path alignment does not imply compliance: 139 of 246 execution violations (56.5%) occur in structurally aligned runs. The agent took every required step and still broke a rule (for example, refunded $120 against a $100 cap).

The pattern for any directive-heavy harness: test path coverage with guard solving, but audit rule compliance separately. A happy-path or final-answer check misses both failure classes.
