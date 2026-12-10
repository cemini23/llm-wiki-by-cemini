---
title: "NeuroLens — claim-level traceability in a self-updating RAG workbench (2612.12791)"
type: source
related:
  - concepts/committee-certified-rag-provenance.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | NeuroLens: An Evidence-Grounded, Self-Updating Retrieval-Augmented Generation Workbench for Parkinson's Disease Literature |
| Authors | Harshit Kumar, Saptarshi Bej (IISER Thiruvananthapuram) |
| Type | Preprint, cs.AI |
| arXiv | 2612.12791v1 (8 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.12791-neurolens-an-evidence-grounded-self-updating-ret.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 22 |
| Live system | https://neurolens.duckdns.org/ |

## Narrative

This is a medical-literature RAG system, not a security system. It is recorded here because the **evidence-handling design** is the part that transfers to a threat-intelligence or SOC knowledge layer.

**The problem it states.** PubMed indexes more than 150,000 Parkinson's disease publications since 2000, with close to 11,000 in 2025 alone. A general LLM summarises this fluently and produces claims that cannot be traced to a source. Even generative search engines that do cite often attach a citation that does not support the sentence above it. [Source: arxiv-2612.12791 §1]

**The four requirements the authors set.** A researcher needs (i) the exact passage behind each citation number, (ii) a way to open the paper at that passage, (iii) confidence that the index includes the newest work, and (iv) context for where the question sits in the field.

**Pipeline.**

| Stage | Implementation |
|---|---|
| Corpus | open-access PD full texts from PubMed Central |
| Chunking | section-aware and table-aware |
| Dense retrieval | `bge-small-en-v1.5` in Qdrant |
| Sparse retrieval | BM25 |
| Fusion | Reciprocal Rank Fusion |
| Re-ranking | ONNX cross-encoder |
| Generation | hosted LLM, structured answer, numbered citation on every claim |
| Abstention | declines when retrieved evidence does not support an answer |
| Refresh | scheduled, incremental, idempotent PubMed/PMC ingest; new arrivals reported separately |
| Hosting | CPU-only, single cloud VM |

[Source: arxiv-2612.12791 abstract, §5–§9]

**Retrieval evaluation.** On a 30-question benchmark the full hybrid pipeline placed the expected paper first for **61%** of the answerable questions and inside the top three for **87%** (MRR **0.74**). It beat BM25-only and dense-only retrieval. Comparison-style questions were the hardest class. [Source: arxiv-2612.12791 abstract, §10]

**Guardrail result, stated honestly.** The optional abstention guardrail declined **all seven** unanswerable questions before generation. It also refused **one** of 23 answerable questions. That is a 100% catch rate on the negative class at a 4.3% false-refusal cost on the positive class, on a 30-item set. The authors report it as-is; the sample is small.

**What a security team can steal.**

1. **Claim-to-passage binding.** Each citation resolves one-to-one to a retrieved passage, and the reader opens the source at that passage. This is the cheap, non-cryptographic version of the provenance property that committee-certified RAG argues for.
2. **Abstain before generating.** The refusal happens at the retrieval stage, not at the output stage. That is cheaper and easier to audit than a post-hoc filter.
3. **Incremental, idempotent ingest with a separated "new arrivals" list.** A threat-intel feed needs exactly this: a re-run must not duplicate a document, and a new document must be visible as new.
4. **Explicit fallbacks so a slow component degrades quality rather than failing the request.**

**What does not transfer.** There is no adversary in this system. The corpus is open-access biomedical text. Nothing checks for poisoned chunks, nothing signs the index, and nothing binds retrieval parameters to the answer record. The provenance is **display-level**: it shows the passage, it does not prove the passage was unmodified between ingest and retrieval. That gap is the one @concepts/codepoisonrag-racg-knowledge-poisoning.md and @concepts/committee-certified-rag-provenance.md cover. [TENTATIVE — single source, no security evaluation]

## Snippets

> "an ONNX cross-encoder before a hosted LLM writes a structured answer in which every claim carries a numbered citation. Each citation resolves to the exact source passage."
[Source: arxiv-2612.12791 abstract]

> "the full hybrid pipeline placed an expected paper first for 61% of the answerable questions and within the top three for 87% (MRR 0.74)"
[Source: arxiv-2612.12791 abstract]

> "An optional guardrail declined all seven unanswerable questions before generation, at the cost of one false refusal among 23 answerable ones."
[Source: arxiv-2612.12791 abstract]

## Dead Ends

- Reading this as a security control. It is a usability and traceability design with no threat model.
- Scaling the abstention number. Seven negative items and 23 positive items is a smoke test, not a validation set.
