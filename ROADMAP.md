# Roadmap

Companion to `CLAUDE.md` (schema), `wiki/log.md` (log), `LESSONS.md` (meta-lessons).
History before 2026-11-16 is in `docs/archive/ROADMAP_ARCHIVE_2026-11-16.md`.

---

## 1. Standing invariants and anti-bloat rules

- **Overwrite in place.** Never append a new dated state block. Edit the project's single block.
- **Uncapped discovery, one queue file per project.** Any number of `Integrate`/`Extract` winners per batch. Never a per-URL brief; append to `briefs/<project>-upgrade-queue.md`, ranked by ROI.
- **Harness is frozen during link evaluations.** No harness edits while an eval batch runs.
- **Boundary:** no install, no clone, no scrape, no trade, no xsp/pm scp, no route swap, never auto-arm.
- **Priority stack (v10.14, 2026-11-29):** #1 Atto · Collectibles · FlavorOrigins · seo-pulse (co-equal). #2 CeminiDFS · CeminiParlays (peers). #3 and behind: Game-Time · GuruWatcher · local-abliterated-lab · family-tree.
- **Retired, never score:** Basgiath · xsp-killer · world-cup-bot · wc-ticket-monitor · TipDrop · poker-arena · PM LP canary.

Last updated: 2026-12-03.

## 2. Priority #1

### Atto

**Current:** The ISTAT gazetteer is the open design question for Atlas; the `?year=&place=` contract is agreed. No statute is treated as fact until the five-field citation check runs. For the HTR lane, 2611.24726 reports text-line segmentation at CER 2.48–7.07% and is the current best reference. PIEQ (2611.32032) gives an admission-gate design for mutating actions: two agents reading the same log are one witness, not two.

**Next:**
1. Scope the gazetteer source for suppressed comuni and pre-unification provinces.
2. ~~Wire the firecrawl gov-index citation check into `atto-mcp`.~~ **Done** — `packages/atto_mcp/gov_index.py` and `server.py` carry it. Next: confirm the five-field citation check still gates every statute lookup.
3. Slice eras for lazy-loading (issue #158 lesson).
4. Apply the PIEQ witness-counting rule to any action that mutates the vault.

### Collectibles

**Current:** The blocker is the hand-labelled set, not another crawler. Scraping stack: spider (MIT) and crawlee (Apache-2.0) are clean; pagesift is AGPL; botasaurus anti-detect is an open per-site evasion decision.

**Next:**
1. Build the labelled set before evaluating a ninth crawler.
2. Keep AGPL tools out of the shipped bundle.

### FlavorOrigins / terroirkit

**Current:** Production, not specification. Three cartridges on `flavororigins.com` under `terroirkit.dev`: Astro SSG, MapLibre GL JS plus PMTiles, Python GIS compiler, Cloudflare build-tiles, Zod depth gates, IndexNow. Cartridge #1 Spirits is **live**. See the Atlas Engine detail under Priority #3 infrastructure.

**Next:**
1. Ship Cartridge #2 Spices on 8 December 2026.
2. Ship Cartridge #3 Coffee and Tea on 15 December 2026.
3. Resolve the 305-versus-300 expression gap before the Spices build is tagged.

### seo-pulse

**Current:** Automated multi-site SEO telemetry and a deterministic action-ticket pipeline across `youratto.com`, `guruwatcher.com`, `outlierweekly.com` and `flavororigins.com`. Python 3.12, SQLite search history that outlives GSC retention, GSC/Bing/PSI/Cloudflare/IndexNow collectors, macOS launchd weekly scheduler, Markdown tickets into each project's upgrade queue.

**Next:**
1. Point the ticket output at the four v10.14 upgrade queues.
2. Keep it read-only: no DNS, Cloudflare rule, sitemap or page-copy mutation without a human gate.

## 3. Priority #2

### CeminiDFS

**Current:** The box-score Gaussian copula paper (2611.10152) is evidence for the copula step `dfs-distribution-layer` already specifies. It beats independence in 25 of 27 joint thresholds. Do not copy magnitudes; playing time drives the dependence. The week-10 FanDuel recap is the only outcome data in the current batch: median 113.61, max 194.26, scoring hash pinned. The week-11 packet adds ship-ready validation gates (dual-source starts 19/20, CONFLICT labelling, hard-exclude tokens).

**Next:**
1. Map dependence inputs to snap share and route participation.
2. Test the copula step against an independence baseline.
3. Wire the week-11 validation gates into the slate build.

### CeminiParlays

**Current:** Exit quality is the moat, not quote price; 75% of volume is parlays. Judge McMahon held Novig's event contracts are sports betting and the CEA does not preempt state law. The CFTC state-access order collides with that. Geofence coverage is a correctness requirement. Kalshi now creates on-request RFQ markets, so new-series announcements are a discovery input. Under-21 accounts are about a tenth of NYC users but 17% of losses, and state tax rates now set venue cost.

**Next:**
1. Treat geofence coverage as a correctness gate, not a nicety.
2. Size against the venue the bot actually quotes on.
3. Watch new-series announcements as a market-discovery feed.
4. Add state tax rate as a venue-cost input.

## 4. Priority #3 and infrastructure

- **GuruWatcher** — Alert-only, 15-minute timer on egress-fi. GW-06 (HTML cleaning turns `VIX < 20` into `VIX 20`) is data corruption and is still unfixed. A silent 2-hour outage on 2026-11-05 means "enabled" is not "ran". CPI-surprise direction is regime-dependent: the equity reaction to a positive surprise flipped sign after 2020 because shocks became supply-driven. Equity vol also rose while FX vol stayed flat. The Wu Blockchain October TradFi perps report is the first data series on stock and commodity perpetuals on crypto venues, with cross-venue funding gaps up to 2.9 points.
- **Game-Time** — `~/Projects/game-time` does not exist. Three Travian documents are the whole project. The design brief calls the spec "a two-year scope presented as four phases". A first milestone must contain an AI opponent. **Demoted from co-equal #1 to behind #1–#2 under v10.14.**
- **OSINT Wiki** — Eight domains in one public repo since 2026-10-14. Inbox empty after the 2026-11-29 ingest of 36 sources. Lint reads 0 hard errors as of 2026-11-29. Four consecutive waves have run with zero duplicates since the index fix.
- **Atlas Engine** — `terroirkit.dev`: one engine (Astro SSG + MapLibre + PMTiles, 15 MiB cap per cartridge) with three cartridges on `flavororigins.com`. **Production, not specification.** Verified counts, each from its own document:
  - **#1 Spirits `/spirits/` — live.** Cocktail canon **242** verified recipes including all **102** IBA official (34/34/34), 149 ingredient slugs, 27 countries. European regulatory archive **115** (51 Italian, 17 French, 14 Iberian, 33 Alpine/Central/Eastern/Aegean). Fortified-wine bridge 65 plus 24 clauses. Global traditional 60 over 45 territories. Expansion pack 120 (46 whisky, 74 digestifs).
  - **#2 Spice and Chili `/spices/` — backfill complete, launch 8 December 2026.** 35 PENDING_SOURCING and 10 PARTIAL_VERIFIED closed; 32 of 35 arcs geocoded; 35 blends.
  - **#3 Coffee and Tea `/coffee-tea/` — backfill complete, launch 15 December 2026.** All PENDING_* closed across 60 v1 expressions; 30 milestones geocoded; 30 compositions calibrated; plus 40 net-new to a 100 catalogue.
  - **Count corrected 2026-11-29.** The earlier "305 vs 300" note used a stale 185 baseline. The build is 300 = 65 + 120 + 115, and the 11-29 pack is a different set, so it projects **420**, with seven collisions against the European archive giving a likely **413**. Needs the build export to confirm. `[OPEN QUESTION 2026-11-29]`
  - **Counts reconciled against the live build 2026-12-03. The post was right; the wiki was stale.** Counted from `~/Projects/Atlas101/cartridges/*/data/` at `bb4b3e9`: spirits **709** expressions and **252** cocktails, spice **65**, coffee and tea **100** — `709 + 65 + 100 = 874` exactly. The earlier "conflict" was a denominator problem: 874 and 709 count **catalogue rows**, while the recorded 300 counted **published URLs**. The built sitemaps hold **307 URLs across 8 sitemaps**; spirits serves its 709 rows through 134 pages (47 styles, 56 regions, 31 cocktails).
  - **Embargo lifted** — 874 and 709 are build-confirmed. Quote 252 as the cocktail build figure and 242 only as the canon dataset.
  - **One wording fix owed in the published post, not the wiki:** "874 expressions" reads as 874 pages. It should say the 874 are catalogue entries and that about 307 are published today.
  - **Licence: CC BY 4.0 for curated data, confirmed twice.** The coffee inventory states "MIT code, CC BY 4.0 curated data", independently corroborating the 2026-11-25 decision against the growth document's CC BY-SA label.
  - **Open:** map tiles may carry an ODbL share-alike obligation through Overture and geoBoundaries geometry. The inventory states the build licence; it does not audit upstream layers. Check tile provenance before release.
  - **Open:** both SEO plans say `flavororigins.com` looked unregistered on 21 November, yet v1 is verified live there on 25 November. `[OPEN QUESTION 2026-11-26]`
  - **Next:** ship the two backfills on schedule. The 8 and 15 December dates are the first hard deadlines this project has had.
- **cemini-egress-fi** — Back since 2026-11-14, 16G stored, Tailscale-only. Archive writes queue locally when the link is down (CLAUDE.md Step 9).
