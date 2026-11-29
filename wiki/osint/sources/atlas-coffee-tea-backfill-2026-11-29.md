---
title: "Atlas Engine — coffee and tea schema backfill for the 15 December 2026 launch"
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
| Title | World Coffee and Tea Atlas Schema Backfill, Polygon Completion, and Food-Chemistry Reference Dataset |
| Author | Operator document, no named author |
| Type | Operator document, .docx, ingestion dataset (8 tables) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Coffee & Tea Atlas Backfill.docx` |
| Retrieved | 2026-11-29 |
| Pages | 415 blocks, 8 tables |
| Read status | read (scope, counts, regulatory and taxonomic updates, five tables, chemistry matrices) |

## Narrative

### What it is

The release-ready closure for Cartridge #3, targeting the **15 December 2026** launch of `flavororigins.com/coffee-tea/`. [Source: Coffee & Tea Atlas Backfill.docx]

### Counts

| Item | Count | Notes |
|---|---|---|
| v1 expressions with every `PENDING_*` field closed | 60 | Includes 21 coffee `pending_process_audit` records |
| Historical diffusion milestones geocoded | 30 | HIS-01 through HIS-30 |
| "Map Your Cup" compositions calibrated | 30 | CMP-01 through CMP-30 |
| Net-new expressions added | 40 | 20 coffee, 20 tea; catalog grows from 60 to 100 |
| Chemistry, certification and cross-atlas matrices | 4 | 5A–5D plus three visual figures |
| Domain guardrails enforced | 15 | Unchanged from the specification |

The specification fixed a 60-expression catalog. This backfill keeps the 60 and adds 40 to cover unmatched mapped origin polygons, for a 100-expression v1 launch catalog. The 40 additions also populate the `anaerobic_fermented` enum with two grounded records. [Sources: Coffee & Tea Atlas Backfill.docx; atlas-coffee-specification-2026-11-26.md]

### Note on the date

The task framing grouped the coffee and tea backfill with the 8 December spice launch. The document states the coffee-tea launch as **15 December 2026**. The spice cartridge is 8 December; the coffee-tea cartridge is 15 December. [Source: Coffee & Tea Atlas Backfill.docx]

### Regulatory and taxonomic updates embedded

- **Japanese Tea GI.** On 10 July 2026 MAFF registered "Japanese Tea" as GI No. 179, bringing active Japanese GI registrations to 170. As of September 2026 it has domestic legal force only and certifies origin, not quality grade. [Source: Coffee & Tea Atlas Backfill.docx]
- **Nishio no Matcha withdrawal.** MAFF withdrew the 2017 "Nishio no Matcha" GI registration on 3 February 2020, leaving only its February 2009 Regional Collective Trademark active. [Source: Coffee & Tea Atlas Backfill.docx]
- **China standards.** Wuyi Rock Tea standard GB/T 18745-2026 revises the 2006 edition. Huangshan Maofeng stays governed by GB/T 19460-2008 until GB/T 19460-2026 takes effect on 1 October 2027. [Source: Coffee & Tea Atlas Backfill.docx]
- **Coordinate correction.** Milestone HIS-19 corrects the v1 Darjeeling coordinate (24.9742°N, 78.4716°E, about 10° west of West Bengal) to the verified 27.0375°N, 88.2631°E at 2,045 m. [Source: Coffee & Tea Atlas Backfill.docx]
- **Species boundary.** The August–September 2025 phylogenomic delimitation separates Coffea liberica, Coffea dewevrei (Excelsa) and Coffea klainei, and the dataset enforces the species-level split. [Source: Coffee & Tea Atlas Backfill.docx]
- **SCA CVA.** The Oct 2025 SCA Coffee Value Assessment (Standards 102, 103, 104-2024) replaces the legacy 100-point scale. CVA 104 affective scores of 58–100 must never be averaged with legacy scores. [Source: Coffee & Tea Atlas Backfill.docx]

### Honest limits

The dataset enforces its own guardrails; it is not an independent audit. Non-statutory café and household benchmarks are tagged `[UNVERIFIED — culinary benchmark]`, legendary origins are tagged `TRADITIONAL_ATTRIBUTION`, and brewed-cup caffeine figures are trade ranges, not fixed lab constants.
