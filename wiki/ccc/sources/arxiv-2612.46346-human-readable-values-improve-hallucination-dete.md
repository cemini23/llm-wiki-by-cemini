---
title: "Human-Readable Values Improve Hallucination Detection by Decision Models: A Pre-Specified Study of Tool-Result Formats for Reply Validation (arXiv 2612.46346)"
type: source
related:
  - concepts/tool-result-representation-hallucination-detection.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.46346-human-readable-values-improve-hallucination-dete.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Human-Readable Values Improve Hallucination Detection by Decision Models: A Pre-Specified Study of Tool-Result Formats for Reply Validation |
| Authors | Kofoworola David-Okesola |
| Affiliation | Independent Researcher, Lagos, Nigeria |
| Type | Preprint, arXiv:2612.46346v1 [cs.CL] |
| arXiv | 2612.46346, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.46346-human-readable-values-improve-hallucination-dete.pdf` |
| URL | https://arxiv.org/abs/2612.46346 |
| Pages | 17 |
| Read status | read |

## Narrative

### What the paper is

The paper tests which properties of a tool result's representation help a decision model detect a hallucinated agent reply [p.1]. It is a factorial study with a pre-specified analysis plan: six binary properties, 64 formats [p.1].

### Method

- 1,300 held-out cases from 25 actions across 10 applications; separate development set and three held-out applications [p.1].
- Each case pairs a supported draft and a hallucinated draft with one planted error [p.1].
- Six properties vary: readable values, implied facts, plain lines vs JSON, noise-key cleaning, range splitting, and time enumeration [p.1, p.6].
- Decision model tested: Jev; three other decision models replicate on eight formats [p.1].

### Key results

- One property dominates: **human-readable dates, times, and amounts** has a main effect of +13.8 accuracy points (95% CI 11.7 to 16.0). Applied alone, it raises accuracy from 84.0% to 97.4% [p.1].
- The other five properties each change accuracy by less than one point [p.1].
- All 32 formats with readable values score 97.2% or more; all 32 without score 85.2% or less [p.6].
- Source of the gain: stated weekdays and local times. On raw JSON the model misses 80.3% of wrong weekdays and 76.6% of time-zone errors; with readable values, 3.3% and 14.9% [p.6].
- Stating the weekday alone raises accuracy to 91.1%; local time alone to 88.6%; money formatting alone has no measurable effect (84.2%) [p.6].
- Replicates on three unseen applications (+14.8 points) and three other decision models (+6.1 to +9.9 points) [p.1].
- Best representation: 97.5% vs 98.5% for the LLM judge on the 200-case comparison, not significant, at about one-ninetieth of the cost [p.1].

### Why it matters and where it belongs

This is the ccc source for @concepts/tool-result-representation-hallucination-detection.md. The practical rule: precompute temporal facts (weekday, local time, time zone) before a decision model validates a reply.

### Limits

Synthetic fixtures; errors planted in fixed proportions (about one fifth wrong weekdays, which favours formats that print the weekday); one annotator; one time zone; pre-specification is self-attested [p.11–12]. Author-only numbers are [TENTATIVE].

## Snippets

> "Writing dates, times, and amounts in human-readable form has a main effect of +13.8 accuracy points (95% CI 11.7 to 16.0) averaged over all combinations of the other properties; applied alone, it raises accuracy from 84.0% to 97.4%." [Source: arxiv-2612.46346-human-readable-values-improve-hallucination-dete.pdf p.1]

> "On raw JSON the model misses 80% of wrong weekdays and 77% of time-zone errors." [Source: arxiv-2612.46346-human-readable-values-improve-hallucination-dete.pdf p.1]

> "Convert every timestamp to the time zone the reply uses, and state the weekday." [Source: arxiv-2612.46346-human-readable-values-improve-hallucination-dete.pdf p.11]
