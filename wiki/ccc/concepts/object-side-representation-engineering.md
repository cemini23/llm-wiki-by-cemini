---
title: "Object-side representation engineering (ORepE)"
type: concept
related:
  - sources/arxiv-2612.27167-object-side-representation-engineering-social-re.md
updated: 2026-12-22
maturity: draft
---

## Narrative

Object-side representation engineering (ORepE) is a method for reading and steering how a model perceives a specific entity, rather than how it represents its own state [Source: @sources/arxiv-2612.27167-object-side-representation-engineering-social-re.md]. It extracts linear directions in activation space from trait judgments and clamps those directions to test causal effects.

Using ORepE, the authors recover social representations of 170 traits such as helpfulness and competence in three open models up to 70B parameters [p.1]. The vectors match human impressions of specific characters, with example correlations of r = 0.63, 0.51 and 0.64, and show a human-like structure led by valence and dominance. They are entity-bound: steering one entity changes the model's impression of that entity while leaving co-present others largely untouched.

The key finding is causal. Steering changes whom a model turns to for help, biases an LLM auditor's code reviews (60% false rejection vs 33%, and 33% false approval vs 22%), and can sustain or break tacit collusion in a pricing game [p.1]. The implication for agent monitoring is that text-only checks can miss social bias or collusion; object-side tools offer a direct read.

Limits: the multi-agent experiments test steered impressions, not natural formation; each trait is modeled as one linear direction and steering needs explicit name tokens [p.15]. Author-only numbers are [TENTATIVE].
