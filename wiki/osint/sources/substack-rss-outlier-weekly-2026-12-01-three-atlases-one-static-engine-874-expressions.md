---
title: "Outlier Weekly — three atlases, one static engine: 874 expressions"
type: source
related:
  - concepts/atlas-engine.md
  - sources/atlas-regional-spirits-gi-2026-12-03.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Three Atlases, One Static Engine: 874 Expressions and Zero Tile Bills |
| Author | Outlier Weekly (Flavor Origins publication) |
| Type | Substack, RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-outlier-weekly-2026-12-01-three-atlases-one-static-engine-874-expressions.md` |
| Retrieved | 2026-12-01 |
| Published | 2026-12-01 |
| Read status | read |

## Narrative

### The headline count, decomposed

The article states: "The catalog holds 874 expressions: 709 spirits, 65 spices, and 100 coffee and tea." **The 874 is a combined three-cartridge total, not a per-cartridge figure.** [Source: substack-rss-outlier-weekly-2026-12-01-three-atlases-one-static-engine-874-expressions.md]

| Cartridge | Expressions in this article | Figure already on the wiki |
|---|---|---|
| #1 Spirits | 709 | 300 (verified build 2026-11-26) |
| #2 Spice and Chili | 65 | 65 (specification) |
| #3 Coffee and Tea | 100 | 60 (specification); 100 after the 40 net-new backfill |
| **Total** | **874** | — |

### Where the article conflicts with recorded numbers

The article conflicts with the recorded spirits build on two counts, and both are recorded here rather than resolved:

- **Expressions: 709 versus 300.** The wiki records 300 expressions in the verified 2026-11-26 build. The 11-29 expansion pack projects 420, less seven collisions, giving a likely 413 (still `[OPEN QUESTION 2026-11-29]`). 709 is well above 413. The article does not show the composition of 709.
- **Cocktails: 252 versus 112.** The wiki records 112 cocktails in the verified build. The article states "252 cocktails".

The article also says "the sitemap stays at 300 URLs across 7 sitemaps while the Extended Registry grows". That is a third figure: 300 sitemap URLs. It suggests the visible catalogue may lag the internal registry. `[NEEDS VERIFICATION 2026-12-03]`

No source in the wiki reconciles 300, 413 and 709. Do not overwrite the per-cartridge numbers with 874 or 709. The conflict stays open on both pages.

### Other figures the article states

- 450 spirits regions mapped.
- Spice adds 35 blends and 35 milestones; coffee and tea adds 30 compositions and 30 milestones.
- A shared 16-node molecule graph carries 684 edges across all three.
- Dependency audit: 456 packages, zero copyleft, zero non-commercial, zero share-alike.
- Legal text: 643 verbatim eAmbrosia clauses plus 89 pack clauses; each clause must be a substring of the source document.
- US coverage: 5,578 active distilled spirits plants and 2,213 TTB COLA records.
- Payloads: spirits 3.50 MB, spices 2.88 MB, coffee and tea 2.93 MB. Largest spirits tile 24,642 bytes; p95 tile 2,225 bytes. CI fails at 100 MiB per archive, 500 KB per tile, or 150 KB at p95.
- Zoom bands: macro (z0-z4), admin (z4-z7), fine (z7-z10); Tippecanoe honours per-feature minzoom and maxzoom.

[Source: substack-rss-outlier-weekly-2026-12-01-three-atlases-one-static-engine-874-expressions.md]

### Readiness gaps the article admits

- 39 of 65 spice expressions are PARTIAL_VERIFIED, 26 are CORPUS_VERIFIED, none are PENDING. The wiki specification said 30 verified and 35 PENDING_SOURCING; the article's split differs.
- All 65 spice region coordinates still carry PENDING_SOURCING, so the map uses a country fallback.
- Coffee and tea carry 100 PENDING_SENSORY_PANEL flags.
- 62 coffee regions are PENDING_GEOCODING_LOOKUP; 33 use a region-centre approximation.

### Engineering notes

Three bugs are named: a PMTiles byte-range collision fixed with a `?v=<hash>` query, duplicate country geometry inflating the spirits archive, and a specificity bug where national GI umbrellas swallowed smaller statutory regions. [Source: substack-rss-outlier-weekly-2026-12-01-three-atlases-one-static-engine-874-expressions.md]

### Read for the wiki

This is the first public statement that all three cartridges are live. It is also the first combined catalogue count. Treat the 874 as the company's own public total, and treat the per-cartridge 709, 112/252 and 300 as contested pending the build export.
