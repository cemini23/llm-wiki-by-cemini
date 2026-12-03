---
title: "Quantifying and bridging the spoken-written vocabulary gap in Japanese TTS (arXiv 2611.37197)"
type: source
related:
  - concepts/spoken-written-vocabulary-gap-tts.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Quantifying and Bridging the Spoken–Written Vocabulary Gap in Japanese TTS with Large-Scale Ruby-Guided Speech Synthesis |
| Author | Hikaru Asano, Yotaro Kubo, So Kuroki (University of Tokyo, Sakana AI) |
| Type | arXiv preprint, cs.CL |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2611.37197-quantifying-and-bridging-the-spoken-written-voca.pdf` |
| Retrieved | 2026-12-03 |
| Pages | 16 |
| Read status | read (abstract, figures, intro) |
| arXiv | 2611.37197v1, 27 Nov 2026 |

## Narrative

### The gap

Speech-trained text-to-speech models must read written text whose vocabulary is rare in speech. In Japanese this gap is severe, because many written kanji words are rarely spoken and are hard to read from their characters alone. The authors compare 247k hours of podcast transcripts with written text. At equal size, written text has nearly twice as many distinct kanji words (1.9x; 322k versus 170k). Doubling the podcast data adds only 12 percent more distinct words. 9.4 percent of written sentences with kanji contain a word seen fewer than ten times in the podcasts. [Source: arXiv 2611.37197 p.1-2]

### Why scale does not fix it

A pilot shows that difficult readings need hundreds of exposures per word. Podcast-only fine-tuning helps little on rare words and leaves absent-word accuracy near 50 percent. [Source: arXiv 2611.37197 p.1]

### The fix

The authors build the HardToRead (HTR) Dataset: 139k hours and 59 million verified utterances covering 126k speech-rare, writing-frequent word-reading pairs that the base model misreads. A ruby-guided teacher receives the correct reading for each target word and synthesizes speech. The verified output trains a plain-text student. [Source: arXiv 2611.37197 p.1]

### Result

On SpeechFreq-Yomi, a 15,150-sentence pronunciation benchmark stratified by transcript frequency, adding the HTR dataset to podcast fine-tuning raises plain-text TTS accuracy on targeted sentences from 52.9 percent to 92.3 percent. On absent words it matches the ruby-guided teacher, rising from about 50 percent to 89 percent, and beats the compared commercial systems on rare words while staying comparable on frequent words. [Source: arXiv 2611.37197 p.1, Figure 1]

### Read for the pipeline

The transferable lesson is the teacher-student loop for low-frequency cases: give a strong model the answer for the hard slice, verify its output, then distill into the cheap model. That pattern applies to any "long tail of cases the training data barely covers" problem, not only TTS.
