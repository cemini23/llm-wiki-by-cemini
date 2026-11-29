---
title: "Atlas Engine — spice primary-source backfill for the 8 December 2026 launch"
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
| Title | World Spice and Chili Atlas Primary-Source Backfill for December 2026 Launch |
| Author | Operator document, no named author |
| Type | Operator document, .docx, ingestion dataset (4 tables) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/World Spice Atlas Primary Backfill.docx` |
| Retrieved | 2026-11-29 |
| Pages | 356 blocks, 4 tables |
| Read status | read (scope, ASTA/ISO/Codex updates, backfill table summary, QA checklist) |

## Narrative

### What it is

The pre-launch sourcing closure for Cartridge #2. It fills the gaps left open in the 2026-11-26 spice specification and targets the **8 December 2026** release of `flavororigins.com/spices/`. [Source: World Spice Atlas Primary Backfill.docx]

### Counts

| Item | Count | Notes |
|---|---|---|
| `PENDING_SOURCING` expressions backfilled | 35 | 13 chilies, 3 peppercorns/berries, 19 seeds, pods, barks, rhizomes, buds and herbs |
| `PARTIAL_VERIFIED` records completed | 10 | Rows 36–45; Penja White PGI and Penja Black PGI split into separate expressions |
| Historical trade and regulatory arcs geocoded | 32 | Of a 35-milestone timeline; 3 arcs were already verified |
| Regional blend convergence profiles | 35 | Ratios tagged `[UNVERIFIED]` as culinary benchmarks |
| Commercial comparison pairs | 4 | Kashmiri vs Byadgi, saffron grades, Aleppo/Maraş/Urfa biber, Zanthoxylum |

The backfill closes every PENDING and PARTIAL record from the specification. The three previously verified arcs (Muziris–Berenike, Lisbon–Goa, Run Island–Manhattan) were already in place. [Sources: World Spice Atlas Primary Backfill.docx; atlas-spice-specification-2026-11-26.md]

### Three 2025–2026 standards that govern schema fields

- **ASTA Method 21.3 (2026).** Revised March–April 2026. New HPLC capsaicin response factors lower calculated Scoville heat by 5.69 percent against the 2004 method, with no change in sensory heat. The conversion is `SHU_2026 = SHU_2004 × 0.9431`, with a five-year transition ending April 2031. Example: Bhut Jolokia's 2007 benchmark of 1,001,304 SHU becomes 944,330 SHU on the 2026 scale. [Source: World Spice Atlas Primary Backfill.docx]
- **ISO 3632-1:2025.** Third edition, July 2025. Supersedes ISO 3632-1:2011. Adds Extra Class above Class I, with minimum spectrophotometric floors of crocin 230 or more (440 nm), picrocrocin 80 or more (257 nm), and safranal 30–50 (330 nm). [Source: World Spice Atlas Primary Backfill.docx]
- **Codex binding fix.** CXS 351-2022 governs saffron, CXS 352-2022 governs nutmeg, and CXS 353-2022 governs dried or dehydrated chilli and paprika. The earlier corpus conflated these. Statutory heat boundaries: paprika at 480 SHU or below, hot paprika above 480 and below 900, chilli pepper at 900 or above. [Source: World Spice Atlas Primary Backfill.docx]

### Ingestion guardrails

- Store `shu_method_version` (`ASTA_21.3_2004` or `ASTA_21.3_2026`) as an explicit attribute, not a bare integer. Apply the 0.9431 factor when normalising pre-April 2026 literature. [Source: World Spice Atlas Primary Backfill.docx]
- Parse `[UNVERIFIED]` cells as null or benchmark-only, never as laboratory constants. That covers dried pod wall thickness, unconfirmed ISO monograph editions and all 35 traditional blend ratio maps. [Source: World Spice Atlas Primary Backfill.docx]
- Apply EU Regulation 2023/915 limits to all dried Capsicum: aflatoxin B1 at 5.0 µg/kg, total aflatoxins at 10.0 µg/kg, ochratoxin A at 20 µg/kg. [Source: World Spice Atlas Primary Backfill.docx]

### Honest limits

Traditional culinary blends carry no statutory percentage standard, so every blend ratio is a culinary benchmark, not a specification. Some spice monograph edition years and pre-modern timeline dates rest on consensus rather than primary archives and stay flagged. This closes the sourcing gaps; it does not make every number a laboratory constant.
