---
title: "Atlas Engine — European regional spirits regulatory archive (115 expressions)"
type: source
related:
  - concepts/atlas-engine.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | World Spirits Atlas Regulatory Archive: Italian and European Regional Digestifs, Amari, Grappas, and Botanicals |
| Author | Operator document, no named author |
| Type | Operator document, .docx, ingestion dataset (2 tables) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/European Regional Spirits Regulatory Dataset.docx` |
| Retrieved | 2026-11-29 |
| Pages | 189 blocks, 2 tables |
| Read status | read (counts, regional split, four regulatory findings, threshold architecture) |

## Narrative

### What it is

A production build artefact for Cartridge #1: a regulatory archive of 115 regional and statutory European spirit expressions, formatted for JSON ingestion into `flavororigins.com/spirits/`. It carries verbatim statutory GI clauses so Map Inspector panels can show dated legal citations. [Source: European Regional Spirits Regulatory Dataset.docx]

### Counts

| Group | Count |
|---|---|
| Italian expressions | 51 |
| French expressions | 17 |
| Iberian expressions | 14 |
| Alpine, Central, Eastern and Aegean expressions | 33 |
| **Total expressions** | **115** |

The four groups sum to 115. Every sub-national expression anchors to admin or fine coordinates. The `macro` precision is reserved for three genuinely nationwide statutory GIs used as legal benchmarks: Grappa, Hrvatski pelinkovac and Hrvatska travarica. [Source: European Regional Spirits Regulatory Dataset.docx]

### Four regulatory distinctions the document sets out

1. **Spirit drinks have one GI tier, not a PDO tier.** Regulation (EU) 2019/787 classifies protected spirit drinks under a single Geographical Indication tier (`PGI-`). Hungarian regional Pálinka, Mastiha of Chios and Kitron of Naxos are spirit-drink GIs even when the underlying agricultural ingredient holds a separate food PDO. [Source: European Regional Spirits Regulatory Dataset.docx]
2. **Grappa della Valle d'Aosta is not a separate regional GI.** Nine sub-national Italian Grappa GIs hold distinct registrations alongside national Grappa (PGI-IT-01844), but Valle d'Aosta is governed by the national framework. [Source: European Regional Spirits Regulatory Dataset.docx]
3. **Two 8 June 2016 Italian decrees set distinct envelopes.** Mirto di Sardegna: 28–36 percent ABV, total sugars below 270 g/L, at least 150 g berries per litre. Nocino di Modena: 38–43 percent ABV, 150–400 g/L invert sugar, with 20-month `invecchiato` and 32-month `riserva` tiers. [Source: European Regional Spirits Regulatory Dataset.docx]
4. **Swiss Absinthe du Val-de-Travers is not yet a final IGP.** FOAG annual reporting places it under ongoing administrative instruction, separate from Switzerland's fully registered AOP fruit eaux-de-vie (Abricotine, Eau-de-vie de poire du Valais, Damassine, Zuger Kirsch / Rigi Kirsch). [Source: European Regional Spirits Regulatory Dataset.docx]

### Threshold architecture

Legal identity rests on two controls: alcoholic strength and a sweetening limit. Unflavoured grape-marc spirits (Grappa, Orujo, Marc, Tsipouro) and fruit spirits (Kirsch, Mirabelle, Pálinka) share a 37.5 percent ABV minimum with narrow sugar caps (20 g/L and 18 g/L). Botanical, nut, citrus and anise liqueurs diverge widely: Mirto di Sardegna below 270 g/L, Hierbas de Mallorca Secas at 100 g/L or below, Sambuca at 350 g/L or above, Palo de Mallorca at 300–500 g/L. [Source: European Regional Spirits Regulatory Dataset.docx]

### Evidence discipline

Where a regional GI's national technical file was not directly excerpted, the tables cite the verified EU baseline (15 percent ABV for general spirit drinks under Article 2(c), or 37.5 percent for Annex I Categories 6, 9 and 18) and tag regional overrides `[UNVERIFIED]`. Volatile compounds are limited to chemical anchors supported by statutory clauses or peer-reviewed GC-MS literature. [Source: European Regional Spirits Regulatory Dataset.docx]

### Honest limits

This is a dataset, not an independent audit. The `[UNVERIFIED]` tags mark real verification gaps in the accessible primary documents. Treat the rows as ingestion-ready with those gaps intact.
