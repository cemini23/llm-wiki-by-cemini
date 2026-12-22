---
title: "Automatic Transliteration of Aljamiado (Spanish Ajami) Historical Documents (arXiv 2612.30986)"
type: source
related:
  - concepts/arabic-htr-evidence-review.md
  - concepts/htr-segmentation-generalization.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Automatic Transliteration of Aljamiado (Spanish Ajami) Historical Documents |
| Authors | Matthias Gille Levenson (ENS de Lyon; CIHAM-UMR 5648, CNRS), Olivier Brisville-Fertin (CIHAM / ENS de Lyon), Thibault Clérice (Inria) |
| Type | Preprint, arXiv 2612.30986v1 [cs.CL] |
| arXiv | 2612.30986, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf` |
| URL | https://arxiv.org/abs/2612.30986 |
| Pages | 15 |
| Read status | read |

## Narrative

Aljamiado is Spanish written in Arabic script by Muslim minorities in late medieval and early modern Iberia. The Arabic abjad leaves vowels and word boundaries underspecified, so rule-based transliteration into Latin script is ambiguous. Training data is scarce, so the authors generate synthetic pairs from early modern Spanish texts converted into abjad with an expert rule table and a noise model. [Source: arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf p.1]

**Evaluation.** They release 823 manually transliterated lines from 16 manuscripts and compare a rule-based system, prompted LLMs, LoRA-adapted mT5 and ByT5, and a byte-level RNN trained from scratch (25.8M parameters). Metrics are CER, diacritic-sensitive CER, WER and segmentation error rate (SER). [Source: arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf pp.1,6]

**Headline numbers (Table 1).** Rule-based baseline: 8.2% CER, 9.1% CER including diacritics, 81.6% WER, 53.7% SER. Plain synthetic data does not beat the rule-based system on CER. With Aljamiado-specific features, byte-level models reach 5.7-5.8% CER (6.0-6.5% with diacritics). Feeding the rule-based draft as a second input lowers CER to 4.6-4.7% (4.8-5.0% with diacritics), below the prompted Claude Opus 5.5 baseline (4.8% CER, 6.2% with diacritics; WER 18.5%). Mistral 5 Flash and Qwen4 35B-A3B do poorly under in-context prompting (21.3% and 50.7% CER). [Source: arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf p.6]

**Limits and fit.** Weak fit for finance/osint; it belongs to historical-document digitization and HTR post-processing. The paper itself notes the evaluation is on handwritten test data and the rule-based baseline trades CER for high space/word error. Relevant to `@concepts/arabic-htr-evidence-review.md` (Arabic-script manuscript pipelines and human-verified output) and `@concepts/htr-segmentation-generalization.md`. [TENTATIVE] Authors' own 823-line test set. [Source: arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf pp.6,10]

## Snippets

> "we build synthetic training pairs from early modern Spanish texts, converted into abjad with an expert rule table and a noise model, and evaluate on 823 manually transliterated lines from 16 manuscripts, which we release." [Source: arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf p.1]

> "Plain synthetic data does not beat the rule-based system on character error rate (CER, 9.1%), but it cuts the word error rate of byte-level models by about 30 points." [Source: arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf p.1]

> "Writing Aljamiado-specific features into the synthetic data brings byte-level models to 6.0–6.5% CER, and feeding them the rule-based output as a second input lowers it to 4.8%, below Claude Opus 5.5 (6.2%)." [Source: arxiv-2612.30986-automatic-transliteration-of-aljamiado-spanish-a.pdf p.1]
