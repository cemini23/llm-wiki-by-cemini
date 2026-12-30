---
title: Tool-result representation — readable values close the decision-model validation gap
type: concept
related:
  - sources/arxiv-2612.46346-human-readable-values-improve-hallucination-dete.md
maturity: draft
created: 2026-12-30
updated: 2026-12-30
---

## Raw Concept

Question this page answers: when a decision model validates an agent's reply against a tool result, does the format of that tool result matter?

From a pre-specified factorial study (arXiv 2612.46346), 64 formats, 1,300 held-out cases, Jev as the decision model.

## Narrative

A decision model takes state and a typed question and returns a probability, without generating text. It is fast and cheap enough to validate every agent reply. On raw tool output it is much less accurate than an LLM judge: 84.5% vs 96.0% in a 200-case comparison.

The study varied six binary properties of the tool result's representation and measured accuracy over all 64 combinations. One property carries almost all of the effect: **human-readable dates, times, and amounts**.

| Format | Accuracy |
|--------|----------|
| Raw JSON | 84.0% |
| Readable values alone | 97.4% |
| Best format (preselected) | 98.6% |

The main effect across all formats is +13.8 accuracy points (95% CI 11.7 to 16.0). The other five properties (JSON vs plain lines, noise-key removal, range splitting, stated implied facts, and enumeration) each move accuracy by less than one point.

The ablation locates the gain in temporal facts. On raw JSON the model misses 80.3% of wrong weekdays and 76.6% of time-zone errors; with readable values it misses 3.3% and 14.9%. Stating the weekday alone raises accuracy to 91.1%; local time alone to 88.6%.

The rule for builders: precompute the temporal and monetary facts a reply is likely to state. Convert timestamps to the reply's time zone, state the weekday, and write amounts in major units with currency. Serialization style is immaterial.
