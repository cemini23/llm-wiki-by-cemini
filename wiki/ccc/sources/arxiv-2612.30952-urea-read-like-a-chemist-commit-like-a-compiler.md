---
title: "UREA: Read Like a Chemist, Commit Like a Compiler (arXiv 2612.30952)"
type: source
related:
  - concepts/interpretable-agentic-document-ops.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.30952-urea-read-like-a-chemist-commit-like-a-compiler.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | UREA: Read Like a Chemist, Commit Like a Compiler |
| Authors | Minzhou Li, Shuntao Yao, Jinze Liu, Qi Yang, Sanzhong Luo |
| Affiliation | Tsinghua University; Haihe Laboratory of Sustainable Chemical Transformations |
| Type | Preprint, arXiv:2612.30952v1 [cs.AI] |
| arXiv | 2612.30952, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.30952-urea-read-like-a-chemist-commit-like-a-compiler.pdf` |
| URL | https://arxiv.org/abs/2612.30952 |
| Pages | 33 |
| Read status | read |

## Narrative

### What the paper is

UREA (UREA Reaction Extracting Agent) is an agentic framework for whole-document multimodal reading of chemical synthesis papers [Source: arxiv-2612.30952-urea-read-like-a-chemist-commit-like-a-compiler.pdf p.1]. A vision-language model cross-references figures with text, inspects local regions and maintains a shared compound ledger. A deterministic chemistry compiler resolves definitions into structured records.

### Method

- One-label-one-structure authoring, structural validation, evidence pointers and count reconciliation against an upfront inventory [p.1].
- Count reconciliation detects silent truncation when a model outputs valid syntax for only a subset of reactions.
- The default setup runs GPT-5.6-Luna in Codex at maximum reasoning effort.
- Evaluated on a 19-article benchmark after auditing and correcting its reference annotations.

### Key results

- On whole-document reaction extraction, UREA reaches **89.73 structure-matching F1** against **62.53** for direct reading with the same model, harness and reasoning setting [p.1, p.2]. The paired bootstrap 95% CI for the gain is [11.62, 49.87] points [p.2].
- Ablations: nested JSON yields 71.41 F1, shared-reference JSON 75.43, and removing ledger instructions 79.59 [p.2].
- External baselines: ChemEAGLE 28.34 F1 and OpenChemIE 18.14 F1 [p.2].
- On standalone molecular recognition, the same reader outperforms MinerU.Chem under image-based review across **500 development images** [p.1].
- Reasoning effort drives the largest performance variation among ablations [p.1].

### Why it matters and where it belongs

This is a ccc agentic-document-ops source for @concepts/interpretable-agentic-document-ops.md. It is a clear "read flexibly, commit through a compiler" harness: the model interprets evidence, while deterministic tools enforce structural consistency and count reconciliation.

### Limits

The whole-document evaluation covers 19 organic-synthesis articles and main-text PDFs only. High reasoning effort adds runtime. Hosted model checkpoints and harness updates are reproducibility dependencies. The D4 molecular benchmark subset was partially used in prompt refinement [p.10]. Author-only numbers are [TENTATIVE].

## Snippets

> "After auditing and correcting the benchmark's reference annotations, UREA achieves state-of-the-art 89.73 structure-matching F1 on whole-document reaction extraction." [Source: arxiv-2612.30952-urea-read-like-a-chemist-commit-like-a-compiler.pdf p.1]

> "On a 19-article benchmark with audited references, UREA reaches 89.73 F1 compared to 62.53 for direct reading under the same model, harness, and reasoning setting" [Source: ... p.2]

> "The workflow combines one-label-one-structure authoring, structural validation, evidence pointers, and count reconciliation" [Source: ... p.1]
