---
title: "Atlas Engine — Fortified and aromatized wine bridge (65 expressions)"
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
| Title | Fortified Wines, Aromatized Wines, and Mistelles: Primary-Source Appellation Bridge Dataset for Back-Bar and Cocktail Mapping |
| Author | Operator document, no named author |
| Type | Operator document, .docx, ingestion dataset (2 tables) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Fortified & Aromatized Wine Dataset.docx` |
| Retrieved | 2026-11-29 |
| Pages | 238 blocks, 2 tables |
| Read status | read (counts, three-way legal split, 2022–2026 overhauls, ingestion guardrails) |

## Narrative

### What it is

A production bridge artefact that sits between Cartridge #1 (`/spirits/`) and a future Wine Atlas. It holds 65 fortified wine, aromatized wine and mistelle archetypes, each anchored to a sub-national WGS84 appellation centroid and a regulatory instrument current to November 2026. Table 1 is the 65-row ingestion schema. Table 2 is 24 extracted legal clauses. [Source: Fortified & Aromatized Wine Dataset.docx]

### Counts

| Item | Count |
|---|---|
| Fortified wine, aromatized wine and mistelle expressions | 65 |
| Extracted regulatory clauses | 24 |
| Statutory architectures | 3 |

### The three-way legal split

The dataset refuses the informal "fortifieds" umbrella and partitions every record into one of three non-overlapping legal categories. Conflating them breaks appellation attribution, ingredient and nutrition labelling, and cocktail substitution logic. [Source: Fortified & Aromatized Wine Dataset.docx]

| Architecture | Basis | Examples |
|---|---|---|
| Fortified / liqueur wine | Regulation (EU) No 1308/2013, Annex VII, Part II, point 3 | Fino, Oloroso, Port, Madeira, Marsala Vergine |
| Mistelle / vin de liqueur | Unfermented must arrested with a regional GI spirit | Pineau des Charentes, Floc de Gascogne, Macvin du Jura, Pommeau de Normandie |
| Aromatized wine product | Regulation (EU) No 251/2014, amended by 2021/2117 | Vermouth, Quinquina, Americano |

The split tracks mutage timing. Dry fortified wines ferment dry before fortification. Sweet fortified wines (Port, Banyuls, Rivesaltes, Rutherglen Muscat) halt active fermentation with spirit. Mistelles marry unfermented must directly to a regional eau-de-vie before fermentation starts. [Source: Fortified & Aromatized Wine Dataset.docx]

### Four 2022–2026 overhauls

- **Jerez.** Commission Implementing Regulation (EU) 2025/1713 (July 2025) abolished mandatory fortification for biological and oxidative `vinos generosos`. The May 2026 consolidated pliego lowered the minimum actual strength for Fino, Manzanilla and Pale Cream from 15 to 14 percent ABV, codified a 10-municipality zone, reserved Sanlúcar de Barrameda for Manzanilla with a transitional phase-out to 31 December 2030, and formalised 7-year Fino Viejo and Manzanilla Pasada tiers. [Source: Fortified & Aromatized Wine Dataset.docx]
- **Port.** IVDP created 50-Year-Old and Very Very Old (over 80 years) Tawny and White Port categories, added an explicit 80-Year-Old indication, and restated three statutory ABV floors (19 percent standard, 18 percent non-special-category, 16.5 percent Branco Leve Seco). [Source: Fortified & Aromatized Wine Dataset.docx]
- **Pineau des Charentes.** An updated AOC specification via the Arrêté du 8 juin 2026 is reported to raise minimum oak ageing for Vieux (over 7 years) and Très Vieux (over 12 years). [Source: Fortified & Aromatized Wine Dataset.docx]
- **Pantelleria and Commandaria.** Italy amended the Pantelleria DOC specification in August 2024. Commandaria gained UNESCO Intangible Cultural Heritage recognition in the 2024–2025 cycle. [Source: Fortified & Aromatized Wine Dataset.docx]

### Three ingestion guardrails

1. **Mistelles are dual-parent nodes.** Each inherits its polygon from its companion spirit GI (Cognac, Armagnac, Calvados, Marc du Jura, Champagne). Pommeau de Normandie is tagged `substrate: apple` so it never leaks into grape-varietal Wine Atlas queries. [Source: Fortified & Aromatized Wine Dataset.docx]
2. **An `is_unfortified_permitted` flag prevents false validation errors.** Six records (Jerez Fino, Sanlúcar Manzanilla, Montilla Fino, Málaga vino de licor, Pantelleria Passito, Commandaria) may store true label ABV below the 15 percent liqueur-wine floor without failing validation. [Source: Fortified & Aromatized Wine Dataset.docx]
3. **The Japanese crossover is isolated.** `jp_mikawa_hon_mirin` carries a `non_grape_crossover` tag so a recipe engine can recommend it as a grain-mistelle sweetener without polluting European grape appellation layers. [Source: Fortified & Aromatized Wine Dataset.docx]

### Honest limits

The document flags gaps with `[UNVERIFIED: ...]` rather than extrapolating. Several 2025–2026 changes rest on trade summaries, not the primary statutory text. Treat those as `[TENTATIVE]`.
