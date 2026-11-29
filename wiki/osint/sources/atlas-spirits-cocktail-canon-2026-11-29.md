---
title: "Atlas Engine — Verified Global Cocktail Canon (242 recipes)"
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
| Title | FlavorOrigins Verified Cocktail Canon: 242 Ratio-Accurate Recipes for Provenance Mapping and Shelf-Unlock Computation |
| Author | Operator document, no named author |
| Type | Operator document, .docx, ingestion dataset (2 tables) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Verified Global Cocktail Canon.docx` |
| Retrieved | 2026-11-29 |
| Pages | 278 blocks, 2 tables |
| Read status | read (accounting, schema rules, ingredient dictionary summary, disputed-history list) |

## Narrative

### What it is

A production build artefact for Cartridge #1. It is a cocktail table written for direct JSON ingestion into `flavororigins.com/spirits/`, not a new specification. It feeds two features from one table: the Map Your Glass terroir-arc renderer and the My Shelf bottle-unlock engine. [Source: Verified Global Cocktail Canon.docx]

### Counts

| Item | Count |
|---|---|
| Verified, duplicate-free cocktails | 242 |
| Official IBA cocktails (Nov 2024–2026 revision) | 102 |
| IBA split (Unforgettables / Contemporary Classics / New Era) | 34 / 34 / 34 |
| Pre-Prohibition and Golden Age classics (non-IBA) | 54 |
| Tiki classics (non-IBA) | 16 |
| Modern classics and fine-dining staples | 70 |
| Canonical ingredient slugs | 149 |
| Permanent bar-shelf bottles | 90 |
| Perishable and pantry modifiers | 59 |
| Countries and territories with origin coordinates | 27 |
| Continents covered | 5 |
| Contested histories flagged `[DISPUTED]` | 24 |

The accounting closes with zero duplicates: 102 + 54 + 16 + 70 = 242. The 90 shelf bottles split 37 base spirits, 10 fortified or aromatized wines, 39 modifier liqueurs and amari, and 4 bitters. The 59 pantry modifiers carry `counts_toward_my_shelf = false`. [Source: Verified Global Cocktail Canon.docx]

### Two design rules worth keeping

**Shelf accounting follows bar operations, not ABV.** Ingredients split on whether a bar keeps them permanently behind the bar. Base spirits, vermouths, sherries, ports, liqueurs, amari, aperitivos and bitters count toward My Shelf. Citrus, syrups, dairy, eggs, coffee, sodas and single-service sparkling wine, still wine or beer do not. Six wine and beer modifiers keep terroir coordinates so Map Your Glass still draws arcs for the Bellini, Mimosa, Rossini, Black Velvet and Michelada without asking the user to log a perishable bottle as a permanent one. [Source: Verified Global Cocktail Canon.docx]

**Numeric fields stay strict; craft divergence moves to prose.** Official IBA millilitre proportions are preserved for all 102 IBA entries. IBA shorthand is normalised to bar equivalents: 5 ml syrup per sugar cube, 10–15 ml egg white, 30 ml lime juice per whole lime. Where an IBA spec diverges from craft practice (the 6:1 IBA Dry Martini, the Cognac-only IBA Sazerac), the craft convention goes into a `historical_and_balance_note` field and the numbers do not change. [Source: Verified Global Cocktail Canon.docx]

### ABV method

`abv_est_pct` is post-dilution in-glass strength, not raw pre-ice strength. The method divides total pure ethanol by total liquid volume plus a technique-specific melt allowance: about 25 percent added water for stirred drinks, 35 percent for shaken-up drinks, 18 percent for built highballs and spritzes, and 42 percent for blended or swizzled crushed-ice serves. Dash counts use `N_dashes` at about 0.9 ml per dash. [Source: Verified Global Cocktail Canon.docx]

### Supersedes the 112-cocktail figure

The 2026-11-26 build state recorded 112 cocktails. This canon delivers 242. The 242 figure is the current one for Cartridge #1 and supersedes the earlier count. [Sources: Verified Global Cocktail Canon.docx; verified build 2026-11-26]

### Honest limits

The document is a dataset with its own validation summary, not an independent audit. Origin coordinates rest on cited source pages, and 24 histories carry a dispute flag rather than a settled answer. Treat the rows as ingestion-ready, not as settled scholarship.
