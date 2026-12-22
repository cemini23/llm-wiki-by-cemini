---
title: "Measurement Is Not Enough: Causal Verification of Agentic AI Responsibility (arXiv 2612.29395)"
type: source
related:
  - concepts/causal-intervention-evaluation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.29395-measurement-is-not-enough-causal-verification-of.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Measurement Is Not Enough: Causal Verification of Agentic AI Responsibility |
| Authors | Sebastian Benthall |
| Affiliation | New York University School of Law |
| Type | Preprint, arXiv:2612.29395v1 [cs.AI] |
| arXiv | 2612.29395, 17 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.29395-measurement-is-not-enough-causal-verification-of.pdf` |
| URL | https://arxiv.org/abs/2612.29395 |
| Pages | 21 |
| Read status | read |

## Narrative

### What the paper is

This paper asks when an external verifier can establish that an agentic AI system is loyal or careful [Source: arxiv-2612.29395-measurement-is-not-enough-causal-verification-of.pdf p.1]. It models the system, its user and its environment as a structural causal model (SCM), defines loyalty and care as properties of interventional distributions, and applies identifiability theory.

### Method and requirements

- Two running examples: a chatbot that fails a user in crisis, and a harness that inserts advertising into an otherwise loyal model's recommendations.
- The paper derives four requirements for verification: knowledge of causal structure (Theorem 11), observations beyond the user's (Theorem 13), and, where an alternative design has no overlap with the deployed system, disclosure of the system's response or world knowledge (Theorem 14 and Corollary 15).

### Key results

- **Observations of the deployed system are not enough**, even with unlimited data, unless paired with knowledge of causal structure [p.1].
- A user's own observations are insufficient because oversight is limited [p.1].
- When alternate deployments lack overlap in realized variables, additional knowledge about harness or world mechanisms is needed [p.1].
- The assurance that ads "do not influence" answers is a claim about causal structure that an observer cannot check from outputs alone.

### Why it matters and where it belongs

This is a ccc evaluation-theory source for @concepts/causal-intervention-evaluation.md. It gives a formal reason why monitoring and measurement of deployed behavior cannot show whether a harness or model design is responsible.

### Limits

The analysis is theoretical and assumes very favorable auditor conditions (infinite samples, known mechanisms except where indicated). Weaker verifiability notions, proxy variables and LLM-as-judge approaches are not analyzed [p.14].

## Snippets

> "We show that observations of the deployed system are not enough, even with unlimited data, and that a user's own observations are insufficient." [Source: arxiv-2612.29395-measurement-is-not-enough-causal-verification-of.pdf p.1]

> "When there is a lack of overlap in realized variables under alternate deployments, additional knowledge about harness or world mechanisms is needed for verification." [Source: ... p.1]

> "Monitoring and measurement of the system are insufficient to identify responsibility unless paired with knowledge of causal structure." [Source: ... p.13]
