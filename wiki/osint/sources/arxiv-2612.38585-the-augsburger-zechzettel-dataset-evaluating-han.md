---
title: "The Augsburger Zechzettel Dataset: Evaluating Handwritten Text Recognition Beyond Error Rates (arXiv 2612.38585)"
type: source
related:
  - concepts/htr-domain-adaptation.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | The Augsburger Zechzettel Dataset: Evaluating Handwritten Text Recognition Beyond Error Rates |
| Authors | Fabio Mariani (University of Augsburg), Helmut Graser (University of Augsburg), B. Ann Tlusty (Bucknell University), Annemarie Friedrich (University of Augsburg) |
| Affiliation | University of Augsburg, Germany; Bucknell University, Pennsylvania, USA |
| Type | Preprint, arXiv 2612.38585v1 [cs.CV] |
| arXiv | 2612.38585, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf` |
| URL | https://arxiv.org/abs/2612.38585 |
| Pages | 13 |
| Read status | read |

## Narrative

The paper releases a historical handwritten-text-recognition (HTR) benchmark from the Augsburg City Archives and uses it to test whether model confidence tracks recognition difficulty across handwriting and linguistic characteristics. The Augsburger Zechzettel ("drinking slips") collection holds about 1,800 slips from 1583 to 1605. The released dataset has 471 manually reviewed document images from 1584, 1586 and 1591, with 705 text regions and 3,259 aligned text lines (3,257 evaluation lines). Expert descriptions of the handwriting were converted into a multi-label taxonomy. [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf pp.1-2]

**Construction.** The manuscript images and the existing expert transcriptions were not linked. A human-in-the-loop workflow combines document extraction, layout annotation, transcription alignment and manual verification. [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf p.2]

**Cross-collection gap.** A TrOCR model was fine-tuned on a 1,117-page reference corpus of historical German manuscripts and not fine-tuned on the Zechzettel. Corpus-level character error rate (CER) rises from 0.0669 on the in-domain reference test set to 0.2711 on the Zechzettel, a more than fourfold increase. An off-the-shelf Kraken baseline gets a comparable CER of 0.2827. [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf pp.1,6]

**Confidence.** TrOCR's line-level confidence agrees closely with observed character accuracy: ECE 0.0342, vs 0.2387 for Kraken, which has much higher mean confidence (0.9357 vs 0.7612). The aggregate agreement hides variation across characteristics. Lines described as hard-to-read have ΔCER +0.1483 and ΔConf −0.0323 (19 lines from three documents). Nonstandard linguistic forms and person and location names can get lower confidence without a matching error increase. In the 1591 span subset (1,709 spans), DATE spans show mean CER 0.3383 and confidence 0.7533; LOCATION 0.2544/0.7885; PERSON 0.2819/0.7540; non-entity 0.2765/0.8296. [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf pp.1,6,8]

**Limits.** The detailed qualifier and entity analyses cover TrOCR on a single target collection; qualifiers overlap and have uneven sample sizes; the entity analysis is limited to the 1591 subset. Results are descriptive and do not isolate individual characteristics. [TENTATIVE] Author-reported numbers on their own dataset. [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf pp.8-9]

**Fit.** Updates `@concepts/htr-domain-adaptation.md` with a cross-collection gap and confidence example. Also relates to `@concepts/htr-segmentation-generalization.md`.

## Snippets

> "We introduce the Augsburger Zechzettel (“drinking slips”) Dataset, comprising 471 manually reviewed sixteenth-century document images and 3,259 aligned text lines." [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf p.1]

> "Our new heterogeneous dataset is highly challenging: corpus-level CER increases from 0.0669 on the in-domain reference test set to 0.2711 on the Zechzettel data." [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf p.1]

> "Lines described as difficult to read exhibit higher error and lower confidence, whereas nonstandard linguistic forms and spans associated with person and location names show lower confidence despite similar or lower observed mean error." [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf pp.1-2]

> "The off-the-shelf Kraken baseline achieves a comparable corpus-level CER of 0.2827 on the Zechzettel." [Source: arxiv-2612.38585-the-augsburger-zechzettel-dataset-evaluating-han.pdf p.6]
