---
title: "Graded evidence sufficiency in video review — answer, guess, or abstain"
type: concept
related:
  - sources/arxiv-clueprobe-video-llm-partial-evidence-2611.34126.md
  - concepts/soc-operations.md
maturity: draft
created: 2026-11-29
updated: 2026-11-29
---

## Raw Concept

Question: **when a review model sees only part of a video, should it answer, guess, or abstain?** From arXiv:2611.34126 (ClueProbe), 2026-11-25.

## Narrative

Video review is a security workflow. A SOC or IR analyst reviews camera footage, body-worn video, or screen recordings. The footage often misses the target: it is occluded, too small, or outside the recorded time.

A reliable reviewer model must match its answer to the evidence. It answers when the video settles the question. It makes a grounded guess when visible clues narrow the answer. It abstains when nothing is captured.

### The failure

Current models collapse the three states into two. They answer or refuse. They rarely make a calibrated guess. The paper finds the failure is judgment, not perception: the models see the evidence but cannot grade its sufficiency. The best grounded-guess rate is 49.8%; several open models stay near 2%.

### The fix

The gap is missing supervision. Fine-tuning on the guess level lifts appropriate guessing from 1.6% to 40.4%, with no extra false refusals. Plain refusal tuning rejects 92% of guessable questions.

### Why it matters for this wiki

Two opposite harms:

1. **A stated guess as fact.** The model says "the person is X" when the frame cannot show it. The analyst treats a hallucination as evidence.
2. **A blanket refusal.** The model declines every partial frame and discards a real clue.

For video evidence triage, the rule is to score the three-way behavior, not plain accuracy. Require a confidence label. Keep the human decision on the finding.

### Limits

Skimmed only. Surveillance review is one listed application, not the eval target. Code and data are promised, not verified.

## Snippets

> "Stating an unseen answer as fact misleads the user, whereas refusing whenever evidence is incomplete discards informative clues."
[Source: arXiv:2611.34126v1 §1]
