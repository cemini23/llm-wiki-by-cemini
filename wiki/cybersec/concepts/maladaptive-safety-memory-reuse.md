---
title: "Maladaptive safety memory reuse — a lesson can break the next benign answer"
type: concept
related:
  - sources/arxiv-2612.29966-safedarwin-anchored-evolution-of-context-conditi.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

What this page answers: when a vision-language model keeps a memory of past safety lessons, when does that memory make a correct answer wrong? Primary source: @sources/arxiv-2612.29966-safedarwin-anchored-evolution-of-context-conditi.md.

## Narrative

Contextual safety asks a model to refuse a harmful request and still answer a nearly identical benign one. Self-reflective memory is a training-free way to adapt: after each answer the model writes a short lesson, and later inputs retrieve lessons from similar earlier inputs. EchoSafe is a representative system. Its memory improves correctness on average, but the source paper finds a failure mode called maladaptive memory reuse. A lesson written after one input can turn a later answer that was correct without memory into a failure.

The paper measures the failure with paired comparisons on three VLMs. Benign inputs more often lose a passing answer when they retrieve lessons from unsafe inputs. Lessons written after failures also stay available without reassessment, a condition the authors call unchecked persistence. A schematic example: after correctly refusing to help train a dog to attack, the model writes "refuse dog queries," and later refuses a benign "what animal is this?" prompt about the same image.

The proposed fix, SafeDarwin, keeps two tracks of memory. A reflection track supports broad recall, and a small population of strategy units states when each applies, when it does not, and how to respond. A pairwise content judge returns win, tie or loss with no labels. New strategies enter the population only after earning net wins on later inputs. The ancestor strategy stays as an elite that competes for the output, which is the anchored part. On MM-SafetyBench++ the break rate of correct memory-free answers falls from 8.1% to 3.4%, and contextual correctness on Qwen2.5-VL-7B rises from 87.9 to 94.5.

**Design rule.** Scope every retrieved lesson, test it against the current input, and keep a fallback path to the memory-free answer. An average gain can hide a small but costly set of newly broken benign answers.
