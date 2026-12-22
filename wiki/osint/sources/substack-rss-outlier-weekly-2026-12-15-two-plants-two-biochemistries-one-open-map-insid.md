---
title: "Outlier Weekly — Two Plants, Two Biochemistries, One Open Map: Inside the World Coffee & Tea Atlas (2026-12-15)"
type: source
related:
  - concepts/world-coffee-tea-atlas.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-outlier-weekly-2026-12-15-two-plants-two-biochemistries-one-open-map-insid.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Two Plants, Two Biochemistries, One Open Map: Inside the World Coffee & Tea Atlas |
| Author | Outlier Weekly |
| Type | Substack, free RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-outlier-weekly-2026-12-15-two-plants-two-biochemistries-one-open-map-insid.md` |
| URL | https://outlierweekly.substack.com/p/world-coffee-tea-atlas |
| Published | 2026-12-15 |
| Read status | read |

## Narrative

### What the atlas is

The post describes the **World Coffee & Tea Atlas** at `flavororigins.com/coffee-tea/`. It uses one engine with a discriminated schema (`coffea` vs `camellia_sinensis`) so no field means two things. The atlas holds **100 expressions, 95 regions, 30 compositions, and 30 milestones**. A Tier-2 registry carries **122 records** (117 WCR variety facts, 5 MAFF GI entries). The coffee-and-tea clause shard adds **29 verbatim quotes**.

### Coffee standards

The SCA moved the Evolved Q Grader program to **Standards 102, 103, and 104-2024** in October 2025:

- **102** fixes mechanics: 8.25 g per 150 mL, water at 93 °C ± 3 °C, Agtron Gourmet 63 ground and about 58 whole bean, with water-chemistry bounds beyond TDS.
- **103** records descriptive intensity on a 0-15 scale with no value judgment.
- **104** rates eight attributes on a 1-9 hedonic scale and converts them to a 58-100 affective score.

A CI guardrail: a 104 score is never averaged with a legacy 2004 100-point score.

Robusta (*Coffea canephora*) stays on its own sheet under the **CQI Fine Robusta** framework because its chlorogenic acid, caffeine, and lipid profile differ. Taxonomy: **Davis et al., *Nature Plants*, September 2025**, splits *Coffea liberica* into three species — *C. liberica*, *C. dewevrei* (Excelsa), and *C. klainei*.

### Tea sorting and standards

Tea is sorted by mechanism, not leaf colour. Black tea (Hong Cha) uses endogenous polyphenol oxidase; dark tea (Hei Cha) uses solid-state microbial post-fermentation (for example *wo dui* wet-piling), producing theabrownins and methylated methoxybenzenes. Regional markers include shading (dimethyl sulfide and L-theanine in Gyokuro and Tencha), roasting (Maillard pyrazines in Hojicha), leafhopper bites (methyl salicylate in Taiwan Oriental Beauty), and dry monsoon winds (Sri Lanka Uva).

ISO 3103:2019 (laboratory stress test: 2 g per 100 mL, boiling water, six minutes) and GB/T 23776-2018 (Chinese sensory method) stay separate from Brew Lab recipes (Gongfu, Kyusu, Western teapot, cold-brew, espresso). GI tracking: Japan registered "Japanese Tea" as **MAFF GI No. 179 on 10 July 2026**; Nishio Matcha withdrew its national GI in February 2020 and kept its Regional Collective Trademark.

### Bugs and open gaps

- Borders without data: 33 regions use `REGION_CENTER_APPROXIMATION`, and 62 carry `PENDING_GEOCODING_LOOKUP`. The atlas does not draw fabricated borders.
- Shade inflation: Country shade repeated across zoom layers pushed the archive past budget. The fix caps shade at z5-z6 and deduplicates country features, with a country fallback on all three atlases.
- Open gaps listed: all 100 expressions carry `PENDING_SENSORY_PANEL`; 62 regions are `PENDING_GEOCODING_LOOKUP`; WCR records are marked facts-only.
- Forward track by 1 March: run the sensory panel for all 100 expressions, resolve 62 coordinates, expand the Tier-2 registry with cleared WIPO and MAFF records. The sitemap stays at 80 URLs.

### Where it belongs

New concept `concepts/world-coffee-tea-atlas.md`. This is a culinary-data and structured-schema note. It has no trading or project fit.

### Limits

- Newsletter description. The atlas itself was not inspected. `[TENTATIVE]`
- Counts and dates are the publisher's.

## Snippets

> "It holds 100 expressions, 95 regions, 30 compositions, and 30 milestones. The Tier-2 registry carries 122 records: 117 WCR variety facts and 5 MAFF GI entries." [Source: substack-rss-outlier-weekly-2026-12-15-two-plants-two-biochemistries-one-open-map-insid.md]

> "The CI guardrail is strict: a 104 score is never averaged with a legacy 2004 100-point score." [Source: substack-rss-outlier-weekly-2026-12-15-two-plants-two-biochemistries-one-open-map-insid.md]

> "It does not draw a fabricated border to make the map look complete." [Source: substack-rss-outlier-weekly-2026-12-15-two-plants-two-biochemistries-one-open-map-insid.md]

## Dead Ends

- No GuruWatcher or CeminiSuite parameter. Culinary atlas description only.
