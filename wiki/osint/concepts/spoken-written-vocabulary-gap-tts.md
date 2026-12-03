---
title: Spoken-written vocabulary gap and the teacher-student fix for TTS
type: concept
maturity: draft
related:
  - sources/arxiv-japanese-tts-spoken-written-vocabulary-gap-2611.37197.md
updated: 2026-12-03
---

## Raw Concept

Question this page answers: why do speech-trained TTS models misread written text, and how does targeted synthetic speech close the gap?

Source: `@sources/arxiv-japanese-tts-spoken-written-vocabulary-gap-2611.37197.md`.

## Narrative

### The gap

Speech-trained TTS learns pronunciation from transcribed speech, but must read written text. Written vocabulary is larger and rarer. In Japanese, at equal sample size, written text has 1.9 times as many distinct kanji words as 247k hours of podcast transcripts; 9.4 percent of written kanji sentences contain a word seen fewer than ten times in the podcasts.

### Why scaling fails

Doubling the speech data adds only about 12 percent more distinct words. Podcast-only fine-tuning leaves accuracy on absent words near 50 percent. Difficult readings need hundreds of exposures per word, so the long tail stays uncovered however much spontaneous speech you add.

### The fix: ruby-guided teacher, plain-text student

1. Identify word-reading pairs that are rare in speech, frequent in writing, and misread by the base model.
2. Give a strong teacher the correct reading (ruby) for each target word and synthesize speech.
3. Verify the synthesized utterances.
4. Train a plain-text student on the verified speech plus the podcast data.

Result: on the benchmark, plain-text accuracy on targeted sentences rises from 52.9 to 92.3 percent; on absent words it matches the teacher, from about 50 to 89 percent.

### The transferable pattern

This is a general recipe for the long tail of any data-driven system: use a strong model with privileged information on the hard slice, verify its output mechanically, then distill into the cheap runtime model. It applies wherever training data underrepresents the cases the system must handle.

### Limit

The result is one language and one benchmark. Whether the same exposure count transfers to other scripts is `[OPEN QUESTION 2026-12-03]`.
