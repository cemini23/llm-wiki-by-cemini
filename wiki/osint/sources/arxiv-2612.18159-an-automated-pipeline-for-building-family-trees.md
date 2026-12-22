---
title: "An Automated Pipeline for Building Family Trees from Scanned Chinese Genealogies (arXiv 2612.18159)"
type: source
related:
  - concepts/computational-genealogy-archival-automation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | An Automated Pipeline for Building Family Trees from Scanned Chinese Genealogies |
| Authors | Yue Yu, Carol H. Shiue, Wolfgang Keller (HKUST; U Colorado; CEPR; NBER) |
| Type | Preprint, arXiv 2612.18159v1 [cs.CV] |
| arXiv | 2612.18159, 11 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf` |
| URL | https://arxiv.org/abs/2612.18159 |
| Pages | 46 |
| Read status | read |

## Narrative

The paper turns scanned Chinese lineage genealogies (zupu) into linked family trees at scale. The task is not plain OCR. Kinship is encoded in page layout, prose entries cross page breaks, and one person appears in several records among many namesakes.

**Three-stage pipeline.** Stage 1 classifies each page layout (vertical columns, horizontal bands, or pedigree chart), runs character OCR, and builds an "annotated transcription" that keeps layout structure. Stage 2 uses a vision-language model and an LLM in two passes to correct OCR and parse classical Chinese prose into person and essay records, carrying context across page breaks. Stage 3 resolves records into distinct individuals, recovers father-son links with local rule-based scoring (kin, dates, character similarity), then applies a global tree repair and generation assignment. [Source: arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf pp.1-3]

**Corpus result.** The pipeline ran on 120 randomly sampled genealogies (85 vertical, 28 horizontal, 7 pedigree charts). Six books held no personal records. The remaining 114 books yielded 256,546 men. [Source: arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf p.26]

**Validation against manual transcription (Ma lineage).** On the 1,515 transcribed men, the pipeline recovered 91% by exact name and 95% with variant characters. Of 1,302 comparable men, 93.9% got the same biological father, 3.4% reflect the adoptive-father recording convention, 1.5% got a different father, and 1.2% got no father. Birth year agrees in 95% (97% within one year), death year in 96% (98% within one year), and generation in 92%. [Source: arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf p.27]

**Corpus-wide automated checks.** In the median book, 89% of stated parentage headings become a realized link and 3.8% of links name a different man; 1.8% of father-son birth gaps fall outside 15-60 years (IQR 0.7-3.7%), and median father-son age gap is 25.9 years. Of 57,578 men with recorded age at death, only 1.9% died before age 15, matching the genealogy compilation pattern. [Source: arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf pp.28-29]

**Why it matters here.** This is a strong fit for `@concepts/computational-genealogy-archival-automation.md` and the archival ladder for Atto. The transferable design is the annotated transcription (layout roles passed to the LLM, not raw text) and the volume-level joint inference. The authors note limits: stage errors propagate, LLM hallucination remains possible, and genealogy sources omit infant deaths and under-record wives and daughters. [TENTATIVE] Performance figures are the authors' own sample. [Source: arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf pp.31-32]

## Snippets

> "Applied to a random sample of 120 genealogies, our pipeline recovers information on more than 250,000 men. Comparison with a manually transcribed genealogy shows agreement on 97 percent of father–son links, including differences arising from adoption conventions." [Source: arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf p.1]

> "Among the 1,302 men whose biological fathers can be compared, 93.9 % are linked to the same father in the manual transcription and in the pipeline output." [Source: arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf p.27]

> "In the median book, 89 % of stated parentage headings are realized as a link, and only 3.8 % of realized links disagree with the stated father's name." [Source: arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.pdf p.28]
