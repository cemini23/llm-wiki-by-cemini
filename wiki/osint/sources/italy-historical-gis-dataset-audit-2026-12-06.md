---
title: Italy historical GIS dataset audit — licence gate for comuni-atlas (1563–2026)
type: source
related:
  - concepts/italy-historical-gis-boundaries.md
  - concepts/historical-jurisdiction-atlas.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | Permissive Offline Historical GIS Architecture and License Audit for comuni-atlas (1563–2026) |
| Author | Not stated. LLM-produced research document. |
| Type | Research report, `.docx` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Italy Historical GIS Dataset Audit.docx` |
| URL | Not stated |
| Pages | Not stated. Long report with four appended tables. |
| Retrieved | 2026-12-06 |
| Read status | read |

This docx is the document under audit. It carries a master source verification table, a cartographic architecture, a Zod temporal schema, an ETL pipeline, and a clean-room digitization backlog.

**This page records the document's claims. It does not verify them.** The document is not a primary audit. It is an LLM synthesis with a citation list. Treat every licence verdict below as a claim until a check lands against the actual repository or licence text.

## Narrative

### What it concludes

The document concludes that a permissive, offline historical GIS atlas of Italy from 1563 to 2026 can ship inside Atto's desktop installer and on youratto.com.

- **Size.** A modelled total of **20.62 MB compressed `.pmtiles`** across all three zoom bands. That is about 49% below the 40 MB budget, with 19.38 MB headroom (48.5%).
- **Reduction.** A modelled **16.9x** storage reduction against naive annual municipal snapshots. The Fine municipal band alone is modelled at 18.0x.
- **Baseline it beats.** A naive non-deduplicated 35-year municipal tileset is modelled at about 348.4 MB compressed, which is 8.7x over the 40 MB budget.
- **How it gets there.** Content-addressed shared geometry. Every polygon is quantized, ring-normalized to RFC 7946, and SHA-256 hashed. Identical boundaries across years reuse one `uint32 gid`. Attributes are stripped from tiles; names, codes, spans, and precision tags live in a sidecar JSON or SQLite.

**The 20.62 MB and 16.9x figures are modelled estimates from the document.** They are not measurements. The document says so and recommends a CI size gate. It assumes about 226 diocese proxies and about 8,800 deduplicated municipal polygons.

The document also sets a four-tier **`boundary_precision`** contract. Every rendered layer must carry one tier:

| Tier | Meaning | Rendering rule |
|------|---------|----------------|
| `exact_historical` | Official contemporaneous or reconstructed boundary (ISTAT 1861–1981 provinces, ISTAT 1991–2026 comuni, geojson-italy intra-year acts) | Solid borders, no caveat |
| `epoch_generalized` | Treaty-era macro sovereign or ecclesiastical boundary (Cliopatria, filtered OHM, clean-room public-domain plates) | Soft strokes, legend tag for the treaty epoch |
| `modern_proxy_labeled` | Geometry derived by dissolving modern ISTAT polygons (Restoration provinces, Archivi di Stato, modern dioceses) | Dashed outline, mandatory disclosure badge |
| `point_jurisdiction` | Seat, centroid, or cathedral point where no permissive polygon exists | Scaled seat marker plus lineage drawer |

### Allowlisted sources

The document lists these as verified allowlisted assets. Each carries the licence the document claims.

| Source | Claimed licence | Claimed verdict |
|--------|------------------|-----------------|
| Aligned Cliopatria v1.2 (UC Merced GIS Center) | CC-BY-4.0 (data; external IDs from upstream v0.2.1) | GO |
| Cliopatria (Seshat Global History Databank) | CC-BY-4.0 (LICENSE.md, Zenodo, Scientific Data 12:247) | GO |
| OpenHistoricalMap (OHM), filtered | CC0-1.0 default, with CC-BY-SA 2.0 and `license=*` exceptions | CONDITIONAL |
| ISTAT Confini statistico-amministrativi: analisi storica (1861–1981) | CC-BY-4.0; legacy CC-BY 3.0 IT | GO |
| ISTAT Confini delle unità amministrative (1991–2026) | CC-BY-4.0; legacy CC-BY 3.0 IT | GO |
| ISTAT SITUAS and Variazioni amministrative e territoriali | CC-BY-4.0 | GO |
| guglielmo/geojson-italy (moved from openpolis) | CC-BY-4.0, inherits ISTAT attribution | GO |
| ANPR Archivio storico dei comuni (Min. Interno) | CC-BY-3.0 | CONDITIONAL, re-verify header |
| ANPR / ANSC Open Data (italia/anpr-opendata) | CC0-1.0 (repo LICENSE file) | GO |
| IndicePA (IPA, AgID) | CC-BY-4.0 | GO |
| CulturaItalia LOD (dati.culturaitalia.it) | CC0-1.0 | GO |
| SimpleMaps Italy GIS | CC-BY-4.0 | GO (redundant, superseded) |
| PAT Trentino Comuni Catastali | CC-BY-4.0 (table verified; Geocatalogo SHP to confirm) | CONDITIONAL |

### Blocked sources

The document hard-rejects seven sources. Each fails the commercial plus MIT licence gate for a different reason.

| Source | Licence | Why it fails |
|--------|---------|--------------|
| CShapes 2.0 / CShapes-Europe (ETH Zurich ICR) | CC-BY-NC-SA 4.0 | Two disqualifying clauses: Non-Commercial and ShareAlike |
| aourednik/historical-basemaps | GPL-3.0 | Strong copyleft contaminates the MIT comuni-atlas repo and the proprietary Atto bundle |
| Euratlas Historical Vector Data | Proprietary paid (€150 simple, €600–€800 extended per century) | Licence forbids MIT redistribution; 100-year cadence misses 1563, 1796–1815, 1861, 1866, 1870, 1919–1947 |
| CASTORE Toscana (Regione Toscana) | CC-BY-NC-SA 4.0 Italy | Non-Commercial and ShareAlike |
| MPIDR Population History GIS / CensusMosaic | Non-Commercial Scientific Only (registration required) | Explicitly restricted to non-commercial scientific use |
| OpenStreetMap / Geofabrik Italy extract | ODbL 1.0 | Database ShareAlike is incompatible with proprietary desktop bundling and MIT redistribution |
| Portale Antenati (MiC, DGA) | All Rights Reserved / Personal Use Only (D.M. 108/2024) | Forbids mirroring or commercial reuse without DGA authorization |

The document also carries a BLOCKED/UNVERIFIED row for Catholic diocese data (CEI, ArcGIS, OSM, Wikimedia), because no verified permissive Italian diocese vector dataset exists. It marks these UNVERIFIED — DO NOT USE: World Historical Gazetteer and Centennia; Italian academic HGIS repositories (CNR, IUAV, UniFi/UniVe/UniPd, GeoHistory) and OpenHistoryMap APS; Bolzano and FVG comuni catastali shapefiles.

### The ShareAlike trap

This is the finding that matters most, independent of whether the rest of the matrix holds.

OpenHistoricalMap dedicates its data to the public domain under CC0-1.0. The document reports that OHM's licence policy has two exceptions:

1. Under 0.01% of elements carry an explicit `license=*` tag, such as CC-BY-4.0.
2. **Most of OHM's coastlines, water bodies, and streams were imported from OpenStreetMap under CC-BY-SA 2.0.**

So a CC0 label on an OHM extract does **not** make the geometry safe. The licence of the dataset is not the licence of the vertices. You must trace each feature to its upstream geometry before you trust the label.

The document names the mitigation: **automated quarantine filtering**. Before any OHM feature enters the pipeline:

- Drop every object with a non-allowlisted `license=*` tag.
- Strip `natural=coastline`, `waterway=*`, and `source~OpenStreetMap`.
- Clip landlocked polygons against clean ISTAT coastlines.
- Use OHM only as a secondary, tag-filtered supplement layered on Aligned Cliopatria and clean-room digitization. Never as a standalone Italian baseline.

The upstream fact to verify first: the OHM licence policy page and the OSM coast/water imports. If this is correct, it invalidates any "CC0 = safe" shortcut in the ETL.

### Structural gaps

The document reports these coverage gaps as the design constraint:

- **ISTAT historical GIS covers 1861–1981 at macro and provincial scale.** Provincial shapefiles are documented for 1931–1981. It provides no open municipal polygons for 1861–1981.
- **Open municipal polygons start in 1991.** Annual ISTAT snapshots run 1991–2026.
- **No verified permissive open vector polygons exist for pre-1861 sub-national divisions.** This includes Two Sicilies provinces, Papal Legazioni, Piedmontese Divisioni, and Austrian Lombardy-Venetia.
- **No verified permissive open vector polygons exist for Catholic dioceses.** No Italian diocese vector dataset passes the gate.
- **No verified permissive open vector polygons exist for the 105 Archivi di Stato jurisdictions.** The document derives those boundaries by dissolving ISTAT provinces and comuni (`modern_proxy_labeled`).
- **No open ISTAT polygons exist for 1861–1990 suppressed comuni.** The document resolves each as a `point_jurisdiction` centroid, joined by `successor_entity_id` to its absorbing 1991–2026 polygon.

The gaps drive the clean-room backlog: public-domain atlas plates, chiefly Vallardi (c. 1895), Perthes (1850), and 1700/1799/1841/1859 plates. The document scopes Priority 1 at 3–5 plus 2–3 person-days, and Priority 2A at 2–3 person-days.

### Licence and identity changes

Three changes in the source landscape:

- **ISTAT moved to CC-BY-4.0.** The current legal notice (`istat.it/note-legali/`) publishes site data under CC-BY-4.0 unless otherwise indicated. Older AgID summary tables still say CC-BY 3.0 IT. The document says both pass the allowlist, provided attribution is shown and the ISTAT trademark logo is excluded.
- **geojson-italy changed owner and branch.** The repository moved from `openpolis/geojson-italy` to `guglielmo/geojson-italy`. The default branch renamed from `master` to `main` in August 2026. GitHub redirects are not guaranteed. Pinned URLs need updating. The asset adds intra-year act dates back to 21 October 2001, plus Belfiore and ISTAT codes.
- **IndicePA resolves by IODL version.** IndicePA is cleared under CC-BY-4.0. For supplemental Italian datasets, IODL v2.0 is cleared: attribution-only, commercial derivatives allowed, no ShareAlike. Legacy **IODL v1.0 is blocked**, because it carries ShareAlike.

### Shipped build — 2026-12-06, and the audit's estimate was wrong by 7x

`comuni-atlas` is built and shipping. Verified against the artefact on disk:

| Field | Value |
|---|---|
| File | `apps/site/assets/atlas/comuni-atlas.pmtiles` |
| Size | **5,091,980 bytes = 4.86 MiB** |
| SHA-256 | `b9d5259072f44063c1ec03895a3ea3437f09230ebf9fe10428e9ada32ad41d3b` |
| Geometry count | 8,921 |
| Temporal spans | 11,529 |
| Metadata | `atlas-meta.json`, 11,983,095 bytes raw, ~765 KB brotli |

**Sources actually used**, all allowlisted: ISTAT (CC-BY-4.0), `guglielmo/geojson-italy` (CC-BY-4.0), IndicePA (CC-BY-4.0), ANSC (CC0-1.0), CulturaItalia (CC0-1.0). The seven blocked sources are hard-rejected in `etl/fetch_sources.py`, so they cannot enter the build by accident.

**The estimate was wrong, in the safe direction.** The audit modelled **20.62 MB** of tiles plus **19.38 MB** of sidecar metadata — exactly 40.00 MB against a 40 MB budget. The shipped build is **4.86 MiB of tiles plus 765 KB of metadata, about 5.6 MB in total**. The real artefact is roughly **7× smaller** than the model.

The arithmetic problem recorded above was real: the document did exclude the metadata that ships with the tiles. But it was arguing about a budget the build was never close to. A modelled size is not a measurement, and this is the cleanest example in the wiki: same sources, same contract, 40 MB predicted, 5.6 MB actual.

### Licence gate — pass, verified in the managed venv

`uv run python scripts/check_licenses.py` in atto's project environment, 2026-12-06:

| Ecosystem | Packages | Copyleft hits | Result |
|---|---|---|---|
| npm | 334 | 0 | **pass** |
| cargo | 520 | 0 | **pass** |
| python | 3 | 0 | **pass** |

**`license gate: pass` — 857 packages, 0 copyleft.**

An earlier run against the bare system interpreter reported `python 3 1 fail` with `missing argon2-cffi`. That was an environment artifact, not a licence finding: `argon2-cffi` is declared in `pyproject.toml` (`argon2-cffi>=23.1.0`), used by `packages/concierge/crypto_bundle.py` for the argon2id KDF, and is MIT upstream. It was simply not installed in the interpreter the gate ran in, so its licence could not be read.

The lesson is to run the gate in the project's own environment, not the system one. A dependency the gate cannot see is not a clean dependency, and a red gate is not a false alarm until you know why it is red.

### Master source verification table — the document's verdicts

The table below condenses the document's master matrix. **The verdicts are the document's, not ours.** The verification queue is now **closed for the five sources that actually ship**; the remainder is retained as research context, not as an open task.

| Dataset | Coverage | Claimed licence | Verdict |
|---------|----------|------------------|---------|
| Cliopatria (Seshat) | Macro, 3400 BCE–2024 CE | CC-BY-4.0 | GO |
| Aligned Cliopatria v1.2 (UC Merced) | Macro, coastline-aligned | CC-BY-4.0 | GO |
| OpenHistoricalMap | Macro/Mid, irregular 1563–1947 | CC0-1.0, with CC-BY-SA 2.0 exceptions | CONDITIONAL |
| CShapes 2.0 and CShapes-Europe | Macro, 1886–2019 / 1816–2019 | CC-BY-NC-SA 4.0 | BLOCKED |
| aourednik/historical-basemaps | Macro, periodic snapshots | GPL-3.0 | BLOCKED |
| Euratlas Historical Vector Data | Macro/Mid, century snapshots | Proprietary paid | BLOCKED |
| MPIDR CensusMosaic | Mid, 19th–20th c. | Non-commercial scientific | BLOCKED |
| World Historical Gazetteer, Centennia | Macro | Unverified / proprietary | UNVERIFIED — DO NOT USE |
| Italian academic HGIS, OpenHistoryMap APS | Macro/Mid/urban | Unverified repo-wide | UNVERIFIED — DO NOT USE |
| ISTAT Confini statistico-amministrativi (historical) | Macro/Mid, 1861–1981 | CC-BY-4.0 (legacy CC-BY 3.0 IT) | GO |
| ISTAT Confini delle unità amministrative (modern) | Mid/Fine, 1991–2026 | CC-BY-4.0 | GO |
| ISTAT SITUAS, Variazioni | Fine, tabular 1861–2026 | CC-BY-4.0 | GO |
| Openpolis / guglielmo geojson-italy | Mid/Fine, 2001–2026 | CC-BY-4.0 | GO |
| ANPR Archivio storico dei comuni | Fine, tabular | CC-BY-3.0 | CONDITIONAL |
| ANPR / ANSC open data | Fine, tabular | CC0-1.0 | GO |
| IndicePA (IPA) | Fine, tabular | CC-BY-4.0 | GO |
| CASTORE Toscana | Mid/Fine, Tuscany rasters | CC-BY-NC-SA 4.0 Italy | BLOCKED |
| PAT Trentino comuni catastali | Fine, tabular + SHP | CC-BY-4.0 (SHP to confirm) | CONDITIONAL |
| Bolzano and FVG comuni catastali | Fine, SHP | Unverified | UNVERIFIED — DO NOT USE |
| Catholic dioceses (CEI, ArcGIS, OSM, Wikimedia) | Fine | Mixed / ODbL / unverified | BLOCKED / UNVERIFIED |
| Portale Antenati | Fine, civil registry holdings | All Rights Reserved | BLOCKED |
| CulturaItalia LOD | Fine, metadata | CC0-1.0 / MiC beta unverified | GO (CulturaItalia) / UNVERIFIED (beta) |
| OpenStreetMap Italy (Geofabrik) | All bands | ODbL 1.0 | BLOCKED |
| SimpleMaps Italy GIS | Mid, modern | CC-BY-4.0 | GO (redundant) |

What remains unverified on this page:

- The licence text behind every GO, CONDITIONAL, and BLOCKED verdict.
- The OHM licence policy date (18 April 2026) and the OSM coast/water import share.
- The guglielmo migration date and the master→main rename.
- The ISTAT CC-BY-4.0 legal notice and the legacy CC-BY 3.0 IT mismatch.
- The IODL v2.0 versus v1.0 split.
- The 20.62 MB, 16.9x, and 348.4 MB size models.

## Snippets

> "even CC0-dedicated OpenHistoricalMap carries a critical ShareAlike exception—most of its coastlines, water bodies, and streams were imported from OpenStreetMap under CC-BY-SA 2.0—requiring automated quarantine filtering before any vector feature enters the pipeline"

> "ISTAT provides no open municipal polygons prior to 1991 for the hundreds of suppressed/merged comuni recorded since 1861"

> "Note that these figures are analytical storage estimates derived from Italy's exact XYZ tile counts and typical gzipped MVT byte budgets … actual compiled sizes should be verified via the CI size gate in Stage 4"
