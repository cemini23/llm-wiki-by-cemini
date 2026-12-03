---
title: "Atlas Engine — Global Regional Spirits GI Dataset (regional completeness pack)"
type: source
related:
  - concepts/atlas-engine.md
  - sources/substack-rss-outlier-weekly-2026-12-01-three-atlases-one-static-engine-874-expressions.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Global Spirits Regional Completeness Pack for FlavorOrigins |
| Author | Operator production build artifact, no named author |
| Type | .docx, data artefact (unified ingestion table plus regulatory notes) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Global Regional Spirits GI Dataset.docx` |
| Retrieved | 2026-12-03 |
| Pages | 52 paragraphs, 1 table with 171 rows (170 data rows), 17 columns |
| Read status | read (intro, regulatory architecture, table schema, 170-row count) |

## Narrative

### What it is

This is an Atlas Engine production artefact for cartridge #1, World Spirits. It is not a specification. It delivers 170 net-new, JSON-ingestion-ready regional spirit expressions in one Markdown table, built to remove blank admin1 polygons on the flavororigins.com/spirits/ map. [Source: Global Regional Spirits GI Dataset.docx]

### Counts, attributed to the document

| Item | Count | Note |
|---|---|---|
| Net-new regional expressions | 170 | Table has 170 data rows after the header |
| Countries covered | 48 | `country_iso3` column |
| Rows carrying an `[UNVERIFIED: ...]` flag | 163 of 170 | 96 percent |

The document gives its own regional split. The split sums to 170: Europe 90 (Italy 39, Spain 21, France 30), Latin America and the Caribbean 26, Asia-Pacific 18, Eastern Europe, the Balkans and the Nordics 14, the Middle East and Africa 11, non-Kentucky/Tennessee North America 11. [Source: Global Regional Spirits GI Dataset.docx]

The row counts per country match the introduction: ITA 39, FRA 30, ESP 21. The next largest are USA 7, PER 5, CHN 5, MEX 4, JPN 4, CAN 4.

### Category mix

The largest categories in the table are herbal liqueur (21), pomace brandy (17), anise spirit (14), fruit liqueur (12), whisky (12) and grape brandy (11). The table also carries baijiu (4), shochu and awamori (4), aquavit (4) and a single huangjiu, soju and genever row each. [Source: Global Regional Spirits GI Dataset.docx]

### Table schema

Every row carries 17 fields: `id`, `display_name_en`, `official_gi_name`, `country_iso3`, `admin1_region_name`, `admin2_subregion_optional`, `lat`, `lon`, `category`, `gi_status`, `base_material`, `production_method`, `abv_typical_range`, `verified_volatiles`, `sensory_7axis`, `place_process_summary_en` and `primary_source_url`. The `sensory_7axis` vector encodes smoke, ester, botanical, spice, fruit, oak and body on a 1-to-5 ordinal scale. [Source: Global Regional Spirits GI Dataset.docx]

### Legal sourcing and honest limits

The document anchors ABV bands, maturation floors and volatile limits to named primary registers: EU eAmbrosia, Regulation (EU) 2019/787, Italy's MASAF GI and PAT decrees, Spain's MAPA registers, France's INAO cahiers des charges, Peru's INDECOPI Pisco regulation, Brazil's MAPA Portaria 539/2022, Mexico's NOM index, Japan's NTA GI register, South Africa's Liquor Products Act, the U.S. 27 CFR Part 5 standard, Canada's Food and Drug Regulations and Türkiye's Food Codex Communiqué 2026/184. [Source: Global Regional Spirits GI Dataset.docx]

The document states three structural caveats. First, Italian PAT listings document local liqueurs and botanicals but carry no binding ABV or volatile ceilings, so those ABV values are flagged. Second, Türkiye's Rakı shows a reporting conflict: prior guidance allows a 10 g/L sugar ceiling, while Communiqué 2026/18 bans all sweetening from 1 October 2026. Third, several non-European standards, including Bolivian Singani and Chinese GB/T specifications, lacked a directly retrieved primary register. Every affected field carries an inline `[UNVERIFIED: ...]` flag. [Source: Global Regional Spirits GI Dataset.docx]

**Read the flags as the document's own confidence label.** 163 of 170 rows carry at least one flag, so most entries are legally anchored but not fully verified at field level. The 7 unflagged rows are the exceptions.

### Reuse value

The artefact shows a working pattern for a structured catalogue under mixed evidence quality: one wide table, a typed sensory vector, a `gi_status` field that separates statutory from traditional, and an inline unverified flag instead of silent gaps. That pattern transfers to any regulatory-heavy dataset.
