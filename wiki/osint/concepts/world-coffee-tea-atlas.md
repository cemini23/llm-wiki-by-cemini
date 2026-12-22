---
title: "World Coffee & Tea Atlas — structured flavour-origins database"
type: concept
related:
  - sources/substack-rss-outlier-weekly-2026-12-15-two-plants-two-biochemistries-one-open-map-insid.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: what is the World Coffee & Tea Atlas, and how does it model coffee and tea standards, taxonomy, and gaps?

Source: `@sources/substack-rss-outlier-weekly-2026-12-15-two-plants-two-biochemistries-one-open-map-insid.md` (Outlier Weekly, 2026-12-15). Atlas: `flavororigins.com/coffee-tea/`.

## Narrative

The atlas keeps coffee and tea in one engine with a discriminated schema (`coffea` vs `camellia_sinensis`). It holds **100 expressions, 95 regions, 30 compositions, and 30 milestones**. The Tier-2 registry has **122 records** (117 WCR variety facts, 5 MAFF GI entries), and a clause shard adds **29 verbatim quotes**.

Coffee scoring uses the SCA Evolved Q Grader **Standards 102, 103, 104-2024** (October 2025). Standard 102 fixes mechanics (8.25 g per 150 mL, 93 °C ± 3 °C, Agtron Gourmet 63 ground and about 58 whole bean). Standard 103 records descriptive intensity on 0-15; Standard 104 rates eight attributes on 1-9 and converts to a 58-100 score. A 104 score is never averaged with a legacy 2004 100-point score. Robusta (*Coffea canephora*) uses the CQI Fine Robusta framework. Davis et al. (*Nature Plants*, September 2025) split *Coffea liberica* into *C. liberica*, *C. dewevrei*, and *C. klainei*.

Tea is sorted by mechanism: black tea via endogenous polyphenol oxidase, dark tea via solid-state microbial post-fermentation (*wo dui* wet-piling). ISO 3103:2019 and GB/T 23776-2018 stay separate from brewing recipes. Japan registered "Japanese Tea" as MAFF GI No. 179 on 10 July 2026.

Stated gaps: 33 regions use `REGION_CENTER_APPROXIMATION`, 62 are `PENDING_GEOCODING_LOOKUP`, and all 100 expressions are `PENDING_SENSORY_PANEL`. A shade-inflation bug was fixed by capping zoom shade at z5-z6.

Limits: newsletter summary; the atlas was not inspected. `[TENTATIVE]`. Culinary/structured-data reference only, no project fit.

## Snippets

> "It holds 100 expressions, 95 regions, 30 compositions, and 30 milestones." [Source: substack-rss-outlier-weekly-2026-12-15-two-plants-two-biochemistries-one-open-map-insid.md]
