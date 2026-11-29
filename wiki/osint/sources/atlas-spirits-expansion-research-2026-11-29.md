---
title: "Atlas Engine — granular whisky sub-styles and hyper-regional digestifs (120 expressions)"
type: source
related:
  - concepts/atlas-engine.md
  - sources/atlas-spirits-expansion-2026-11-26.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | World Spirits Atlas Expansion Pack: 120 Net-New Granular Whisky Sub-Styles and Hyper-Regional Digestifs |
| Author | Operator document, no named author |
| Type | Operator document, .docx, ingestion dataset (4 tables) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/World Spirits Atlas Expansion Research.docx` |
| Retrieved | 2026-11-29 |
| Pages | 256 blocks, 4 tables |
| Read status | read (split, regulatory inflection points, two tracks, schema) |

## Narrative

### What it is

A production expansion pack for Cartridge #1. It adds 120 net-new spirit expressions on top of the "existing 185-expression and 265-GI baseline" and omits anything already cataloged. Every record isolates either a structural split (mashbill, fermentation, distillation, cooperage) or a distinct regional tradition. [Source: World Spirits Atlas Expansion Research.docx]

### Counts

| Track | Section | Count |
|---|---|---|
| Track 1 — granular whisky and bourbon sub-styles | American whiskey and bourbon | 21 |
| Track 1 | Global whisky nuances and emerging origins | 25 |
| Track 2 — digestifs, amari, fruit brandies, local spirits | Regional European digestifs, amari, liqueurs, fruit brandies | 49 |
| Track 2 | Global local spirits and regional digestifs | 25 |
| **Total** | | **120** |

The two tracks split 46 (whisky sub-styles) and 74 (digestifs and local spirits). The four rows sum to 120. [Source: World Spirits Atlas Expansion Research.docx]

### Relationship to the earlier 2026-11-26 pack, and a count discrepancy

A separate 2026-11-26 operator document (`World Spirits Atlas Expansion.docx`) also claimed 120 net-new expressions, but split them across six broad families (whisk(e)y, agave, cane and rum, botanicals, brandies, Asian and grain). The two documents are not the same file.

**They are also not the same set.** An audit on 2026-11-29 compared the two 120-entry lists by identifier and by name and found **no overlap at all**. The packs are therefore additive, not two views of one total. `[TENTATIVE]` — the comparison used the document text; the build export would confirm it.

### Corrected arithmetic (2026-11-29)

An earlier revision of this page said both packs were written against a 185-expression baseline, so 185 + 120 predicts 305 against a build of 300. **That baseline was two sources stale.**

- 185 was the **11-25 proposal**, not the build.
- The verified 2026-11-26 build is **300 = 65 base + 120 (11-26 pack) + 115 (European regulatory archive)**.
- The 11-29 pack therefore projects **300 + 120 = 420** expressions, before de-duplication.

Seven of the 120 appear to collide with the 115-entry European archive: IGP/GI name variants of the same product (Pacharán Navarro, Orujo de Galicia, Hierbas Ibicencas, Crème de Cassis de Dijon), and renames (Basque Herbal Liqueur / Izarra, Medronho do Algarve / Aguardente de Medronho, Ginjinha Lisbon / Ginja de Óbidos). That gives a likely **413**.

**What would settle it:** the 300-expression build export from `flavororigins`. Without it the seven cannot be confirmed as the complete overlap set. `[OPEN QUESTION 2026-11-29]` [Sources: World Spirits Atlas Expansion Research.docx; atlas-spirits-expansion-2026-11-26.md; European Regional Spirits Regulatory Dataset.docx; verified build 2026-11-26]

### Regulatory inflection points that govern Track 1

- **American Single Malt Whisky.** The TTB rule effective 19 January 2025 (27 CFR § 5.143, T.D. TTB-199) separates ASMW from legacy American Malt Whiskey: 100 percent malted barley, single US distillery, used or uncharred or charred oak up to 700 L, mandatory disclosure of caramel colouring. Legacy American Malt Whiskey needs only 51 percent or more malted barley and charred new oak. A five-year transition runs to 19 January 2030. [Source: World Spirits Atlas Expansion Research.docx]
- **Japan JSLMA.** Member bottlings comply after 1 April 2024: Japanese water, local distillation below 95 percent ABV, at least 3 years maturation in Japan in wooden casks of 700 L or less. The code is voluntary, not binding law. One industry guide cites an NTA compliance review flagging about 26 percent of "Japanese-named" bottles in the US market as non-compliant. `[TENTATIVE]` [Source: World Spirits Atlas Expansion Research.docx]
- **Ireland.** The 2014 Single Pot Still Technical File entered public consultation in August 2026 on its 5 percent cap on non-barley cereals. [Source: World Spirits Atlas Expansion Research.docx]

### Regulatory inflection points that govern Track 2

EU Regulation (EU) 2019/787 sets a sweetening and strength ladder that directly drives viscosity, proof and cocktail dosing: fruit spirits at 37.5 percent ABV and 18 g/L or less rounding sugar, gentian at 37.5 percent ABV, then liqueurs at 70, 80, 100 and 250 g/L sugar tiers, up to Crème de Cassis at over 400 g/L and Egg Liqueur / Advocaat as the only EU spirit category below 15 percent ABV. Outside Europe, taxonomy turns on substrate and vessel: Peru's Pisco DO bans oak and dilution, Bolivia's Singani DO requires Muscat of Alexandria at 1,600 m or above, and Japanese shochu splits on koji biology. [Source: World Spirits Atlas Expansion Research.docx]

### Honest limits

Statutory thresholds and non-EU definitions not confirmed from primary texts are tagged `[UNVERIFIED: ...]`. The baseline was not re-inspected here, so duplicate risk against the shipped 300-expression build is unmeasured. Treat the rows as unreviewed drafts until they pass the validator.
