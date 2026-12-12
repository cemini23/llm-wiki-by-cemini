---
title: "A four-layer neurosymbolic hyperontology for local RAG — biomedical retrieval, no security control (2612.16054)"
type: source
related:
  - concepts/rag-safety-bench-evaluation.md
  - concepts/committee-certified-rag-provenance.md
maturity: draft
read_status: skimmed
updated: 2026-12-12
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | A Four-Layer Neurosymbolic Hyperontology Architecture for Local Retrieval-Augmented Generation |
| Authors | Christian Efraín Maldonado-Sifuentes, Olga Kolesnikova, Grigori Sidorov, Alexander Gelbukh, Ildar Batyrshin (CIC-IPN, SECIHTI, TRAI-L) |
| Type | arXiv preprint, cs.CL; auto-hyperontology v0.5.0 |
| arXiv | 2612.16054v1 |
| Code | https://github.com/christianemaldonadomti/auto-hyperontology |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.16054-a-four-layer-neurosymbolic-hyperontology-archite.pdf` |
| Retrieved | 2026-12-12 |

## Narrative

This is a knowledge-representation and retrieval paper. It is not a security paper. It has no threat model, no attacker, and no control. I record it here because it concerns the retrieval layer that several security workbenches use, and because the wiki tracks retrieval integrity separately.

### What the architecture does

The system replaces flat chunk retrieval and pairwise entity graphs with attributed n-ary hyperedges. The four layers are:

| Layer | Role |
|-------|------|
| 1. Syntactic n-grams | dependency-path n-grams with a soft cosine measure |
| 2. Lexical functions | 65 Meaning-Text Theory functions for normalisation and polarity tagging |
| 3. Hypergraph | attributed n-ary edges with polarity-preserving merge |
| 4. Arithmetic indexing | Chinese Remainder Theorem keys over coprime moduli |

The model stays frozen. All four layers are symbolic pre-processing and retrieval machinery.

### Reported results

On PubMedQA, the authors report about 94% blind-judge faithfulness, 96% clinical correctness, and 100% decision accuracy. BM25 is about 82/82/83 and the prior v0.4.0 is about 76/77/100. On multi-hop cross-study synthesis they report 91.7% correctness, 10.0 points above BM25. `[Source: arxiv-2612.16054 abstract]`

### Security judgement

No operational security application is demonstrated. The value to a defender is indirect and narrow:

- **Auditability.** A symbolic layer lets an operator inspect why a passage was retrieved. That supports traceability, but it does not authenticate the corpus.
- **Polarity handling.** A system that distinguishes "induces" from "inhibits" reduces one class of retrieval error. It does not detect poisoned content.
- **Local deployment.** The design targets modest hardware and a frozen model. That is a sovereignty property, not a security property.

A poisoned-corpus attacker is not modelled. A retrieval-manipulation attacker is not modelled. The paper does not claim otherwise. Treat it as engineering prior art for retrieval quality. For the integrity question, see @concepts/rag-safety-bench-evaluation.md and @concepts/committee-certified-rag-provenance.md.

### Limits

- Single group, self-reported benchmark, and the evaluation judges are their own model choices. `[TENTATIVE]`
- Domain is biomedical question answering. Transfer to security text is untested. `[OPEN QUESTION 2026-12-12]`
- The v0.5.0 artifact claims 13 unit tests. Maturity was not audited here. `[NEEDS VERIFICATION 2026-12-12]`

## Snippets

> "the underlying LLM remains completely frozen and unedited." [Source: arxiv-2612.16054 p.1]

> "conventional binary triples (h,r,t) suffer from two fundamental representational deficits in scientific discourse." [Source: arxiv-2612.16054 p.1]
