---
title: "Atlas Engine — Global traditional and indigenous spirits (60 expressions)"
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
| Title | Global Ethnobotanical Expansion Dataset for the World Spirits Atlas |
| Author | Operator document, no named author |
| Type | Operator document, .docx, ingestion dataset (1 table) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Global Traditional Spirits Atlas Compilation.docx` |
| Retrieved | 2026-11-29 |
| Pages | 288 blocks, 1 table |
| Read status | read (counts, regional blocks, formalisation findings, evidence gaps) |

## Narrative

### What it is

A production build artefact for Cartridge #1 that pushes the atlas into under-mapped territory. It compiles 60 traditional distilled spirits and distilled-base regional liqueurs across 45 ISO 3166-1 alpha-3 territories, each written for JSON ingestion against Natural Earth country polygons. [Source: Global Traditional Spirits Atlas Compilation.docx]

### Counts

| Block | Rows | Count |
|---|---|---|
| Africa | 1–18 | 18 |
| Middle East, Caucasus and Central Asia | 19–30 | 12 |
| Southeast Asia | 31–44 | 14 |
| South Asia and the Himalayas | 45–50 | 6 |
| South and Central America | 51–56 | 6 |
| Oceania | 57–60 | 4 |
| **Total** | | **60** |

The six blocks sum to 60. Every row is a distilled spirit or distilled-base liqueur: undistilled beers, wines and palm wines are excluded. The dataset demarcates distilled expressions that share a name with a fermented cognate, such as Thai sato-derived spirits, Vietnamese distilled `rượu nếp` versus jar-fermented `rượu cần`, Burmese `htan a yet` versus `htan yay`, and Mongolian distilled `shimiin arkhi` versus fermented `airag`. [Source: Global Traditional Spirits Atlas Compilation.docx]

### What it adds analytically

**ABV variance is a proxy for legal formalisation.** European and North American categories lock into narrow bottling proofs. Where distillation stays informal or prohibited, distillers gauge proof by flame persistence rather than by hydrometer, which produces wide batch-to-batch swings and recurring methanol-contamination incidents. [Source: Global Traditional Spirits Atlas Compilation.docx]

**Formalisation rarely preserves the incumbent producer.** Cabo Verde's 2015 Grogue regime positioned the spirit for export, but a 2017 field audit of 328 production units found only 6 percent (19 units) met stainless-steel, HACCP and tamper-proof bottling rules. Bali's 2020 Governor Regulation gave licensed industrial bottlers distribution status while restricting village artisans to selling raw distillate. [Source: Global Traditional Spirits Atlas Compilation.docx]

**A second legal paradigm anchors rights in identity, not terroir.** Colombia's Law 2158 of 2021 and Madhya Pradesh's Heritage Liquor Rules (2022/2023) attach distillation rights to historically marginalised communities rather than to European-style GI boundaries. [Source: Global Traditional Spirits Atlas Compilation.docx]

### Substrate and still-architecture findings

The dataset shows how Eurocentric taxonomies overweight malted cereal and wine grape. The mapped territories distil from local sugar and starch ecology: Mahua blossom, marula drupe, O'Tahiti cane, lontar and aren palms, Pamiri mulberry, and fermented mare's and cow's milk. Amylolytic starter cakes (ragi, men lá, marcha, phab) drive the congener profile before oak ever enters. Vessel geometry matters: Nepal's mud-sealed `tama ko taulo` strips sulfur; Mongolia's internal-catch-bowl ger still gives low-rectification 8–12 percent ABV spirit. [Source: Global Traditional Spirits Atlas Compilation.docx]

### Evidence discipline

Statutory rules, GI statuses and commercial ABV figures not confirmed from primary documentation are tagged `[UNVERIFIED: ...]` in place. Sub-regions without primary coverage (Bangladesh, Nicaragua/Honduras, Papua New Guinea, Fiji, Samoa) are flagged in the boundary notes. The seven-axis sensory profile uses 0–10 integers in fixed order. [Source: Global Traditional Spirits Atlas Compilation.docx]

### Honest limits

This is a dataset with self-declared gaps. Many post-2011 legal reforms are recent and lightly documented. Treat flagged rows as `[TENTATIVE]`.
