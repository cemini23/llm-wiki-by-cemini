---
title: "Object-side Representation Engineering: Social Representations and their Function in Large Language Models (arXiv 2612.27167)"
type: source
related:
  - concepts/object-side-representation-engineering.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.27167-object-side-representation-engineering-social-re.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Object-side Representation Engineering: Social Representations and their Function in Large Language Models |
| Authors | Jiaxing Wu, Wenqi Zhang, Yucheng Wang, Rui Lin, Guancheng Zhou, Junping Zhang, Min Zhang, Xipeng Qiu |
| Affiliation | Fudan University; Shanghai Innovation Institute; OpenMOSS Team; Zhejiang University; Harbin Institute of Technology; Xi'an Jiaotong University |
| Type | Preprint, arXiv:2612.27167v1 [cs.CL] |
| arXiv | 2612.27167, 16 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.27167-object-side-representation-engineering-social-re.pdf` |
| URL | https://arxiv.org/abs/2612.27167 |
| Pages | 34 |
| Read status | read |

## Narrative

### What the paper is

The paper studies **social representations**: a model's internal social impressions of other entities [Source: arxiv-2612.27167-object-side-representation-engineering-social-re.pdf p.1]. It introduces **object-side representation engineering (ORepE)**, which extracts linear directions in activation space that encode how a model perceives a given object.

### Method

- Using ORepE, the authors recover social representations of **170 traits** such as helpfulness and competence in three open models up to 70B parameters [p.1].
- The vectors are extracted from gradient traces of trait judgments, using generated stories and explicit name tokens.
- Interventions clamp a trait vector onto one entity to test causal effects on behavior.

### Key results

- The representations match human impressions of specific characters. Example correlations are r = 0.63, 0.51 and 0.64 for three traits [p.1].
- They show a human-like structure led by valence and dominance [p.1].
- They are **entity-bound**: intervening on one entity changes how the model perceives that entity while leaving co-present others largely untouched [p.1].
- Steering changes whom a model turns to for help and biases an LLM auditor's code reviews: 60% false rejection (vs 33%) and 33% false approval (vs 22%) in the shown conditions [p.1].
- Steering can sustain or break tacit collusion in strategic pricing games [p.1].

### Why it matters and where it belongs

This is a ccc multi-agent-safety source for the new concept @concepts/object-side-representation-engineering.md. It shows that text-only monitoring can miss social bias or collusion, and that object-side tools can read and steer these beliefs directly.

### Limits

Multi-agent experiments only test steered impressions; the paper does not measure how strongly impressions form on their own over long interactions. ORepE models each trait as one linear direction and relies on explicit name tokens [p.15]. Author-only numbers are [TENTATIVE].

## Snippets

> "Using ORepE, we recover social representations of 170 traits such as helpfulness and competence in three open models up to 70B parameters." [Source: arxiv-2612.27167-object-side-representation-engineering-social-re.pdf p.1]

> "Our key finding is that these representations causally shape behavior." [Source: ... p.1]

> "60% false rejection (vs. 33%) ... 33% false approval (vs. 22%)" [Source: ... p.1]
