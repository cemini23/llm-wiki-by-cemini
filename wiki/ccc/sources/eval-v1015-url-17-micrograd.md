---
title: "eval v10.15 URL 17 — karpathy/micrograd (educational autograd, Context)"
type: source
related:
  - sources/eval-v1015-url-03-llm-c.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | karpathy/micrograd |
| URL | https://github.com/karpathy/micrograd |
| License | MIT |
| Stars / commits / issues | 19.3k stars, 3.1k forks. Last commit about 6 years ago on master; a frozen educational classic from 2020. 31 open issues, 54 open PRs. |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A scalar-valued reverse-mode autodiff engine in about 100 lines of Python, plus a PyTorch-like neural-network module in about 50 lines. It draws the graph as a DAG with Graphviz and checks its results with PyTorch reference unit tests under pytest.

### Why it is Context

The evaluation records zero production revenue fit and zero workstation-harness utility. It is a teaching artefact, not a library to vendor. That is not a criticism of the code; it is the whole of the code's purpose.

The harness track records no fit, no leverage, and no bloat delta, because nothing would be installed.

### Reading value

The value is comprehension: a backpropagation chain rule small enough to hold in one reading, and a DAG you can draw. Nothing here needs to be installed to be useful.

### Maintenance signal

Master is frozen at 2020. 31 open issues and 54 open PRs sit unmerged. Do not file bugs and expect a fix.

### Pair

With @sources/eval-v1015-url-03-llm-c.md, the two Karpathy repositories cover both ends of the same subject: scalar autograd in about 100 lines, and full pretraining in C and CUDA.
