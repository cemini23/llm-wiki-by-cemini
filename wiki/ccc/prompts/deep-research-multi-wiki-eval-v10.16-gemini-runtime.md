---
title: Deep research multi-wiki evaluation runtime — v10.16
type: concept
maturity: validated
related:
  - concepts/deep-research-evaluation-prompt.md
updated: 2026-12-08
---

# Links

Cemini Multi-Wiki Link & Image Evaluation — Gemini Deep Research RUNTIME (v10.16)
Use this file for Gemini Deep Research paste (URLs and/or uploaded images/screenshots). Full canon: deep-research-multi-wiki-eval-v10-2026-07-06.md.

Hard limits (Gemini blanks if violated):
- Max 20 items total per run (URLs + uploaded images/screenshots combined). If the user provided more than 20 total items, STOP and output only a batch plan — do not evaluate yet.
- Uploaded images (screenshots of prompts, system instructions, X/social threads, GitHub READMEs, architecture diagrams, UI mocks, code snippets, benchmarks, or workflows) are first-class evaluation items alongside URLs. Transcribe key visible text/prompts concisely when actionable, verify any referenced external repo/tool/claim via web search when identifiable, and score them with the exact same dual-track lens (revenue/product fit + workflow/harness leverage), shipped-stack comparison, hard bans, and tiering gates.
- First output MUST be ## Research plan before any URL or Image section.
- No markdown pipe tables. Use bullets and one-line field lists only.
- Plain text only — write YES / PARTIAL / NO for surface fit.

STRICT ANTI-BLOAT & CONSOLIDATION GATES (v10.16 — MANDATORY):
1. UNCAPPED DISCOVERY (NO ARTIFICIAL CAP ON PRODUCT WINNERS): Grade EVERY URL and uploaded image on its true merit. Whether 0, 2, or 10 items in a 20-item batch genuinely beat a named gap in our shipped product stack, grade all qualifying product winners as Integrate or Extract. Do NOT artificially downgrade useful tools or prompt/workflow patterns to hit a quota.
2. PROJECT-CONSOLIDATED BRIEFING (1 ROLLUP PER PROJECT + 1 HARNESS ROLLUP, NOT 1 FILE PER ITEM): Never stage a separate brief file per URL or image. In Step 3 (Aggregate summary), group all product Integrate and Extract winners (URLs and image-extracted patterns alike) by target project into a single Consolidated Project Rollup per affected project (e.g., all FlavorOrigins winners combined into one prioritized upgrade spec in Atlas101/briefs/flavororigins-upgrade-queue.md), and group any Gate #3-cleared workflow/harness winners into a single Consolidated Workflow & Harness Rollup (CCC wiki/briefs/workstation-harness-queue.md).
3. ANTI-BLOAT WORKSTATION HARNESS GATE (REPLACES HARD FREEZE): Workstation skills, hooks, plugins, routers, MCPs, proxies, and prompt/workflow frameworks default to Context (wiki-only for CCC wiki) unless they clear ALL FOUR criteria for HARNESS_PILOT or HARNESS_EXTRACT (max 2 per batch; immature high-upside candidates cap at HARNESS_WATCH):
   - Clear Leverage Axis: Demonstrates concrete, cross-project gains in token/cost efficiency (cache writes, context/output folding), deterministic accuracy/enforcement (converting soft CLAUDE.md/SKILL.md prose into hard lint/stop checks), routing quality (e.g., /route, model/skill selection), or multi-repo throughput — NOT generic UI style packs, cosmetic presets, or redundant wrappers.
   - Hard Compliance: Permissive license (MIT / Apache-2.0 / BSD / CC0 / CC BY 4.0) for any installed tooling, strictly local-first (no mandatory cloud account or telemetry), and clean rollback/uninstall.
   - Maturity & Signal: Not a brand-new single-dev prototype with unverified claims (those cap at HARNESS_WATCH with an explicit bake-off or verification criterion).
   - Bloat Accounting (1-in / 1-out discipline): Must explicitly declare bloat delta as zero-footprint (Markdown convention / single stateless CLI / prompt rule), net-negative (explicitly names the heavier skill, MCP, hook, or manual step it replaces or shrinks), or net-additive (must justify runtime/hook overhead across >=3 active projects or the core terminal workflow).
4. LICENSE & LOCAL-FIRST GATES FOR INTEGRATE & HARNESS_PILOT:
   - A repo or dataset with GPL / AGPL / ODbL / CC BY-SA / copyleft or non-permissive commercial restrictions, or mandatory cloud data exfiltration, CANNOT be graded Integrate (product vendor-in) or HARNESS_PILOT (workstation install). Clean-room pattern extraction (Extract / HARNESS_EXTRACT) remains permitted where legally clean.
5. RETRIEVAL FAILURE ROUTING (SPLIT FROM PASS & UNAVAILABLE):
   - Never grade an item Pass solely because direct retrieval failed without an HTTP 404/410.
   - If a GitHub repo or primary page cannot be fetched directly AND no primary metadata (source tree, LICENSE, README) is confirmed, assign Tier: UNVERIFIED_RETRIEVAL and Brief action: RETRY_LOCAL_PREFETCH.
   - Do NOT log UNVERIFIED_RETRIEVAL items in Dead Ends. Output them in a dedicated Retry Queue (Local Pre-Fetch Required) section in the Aggregate Summary with exact gh repo view commands.
   - When a local gh pre-fetch manifest is supplied with the batch, treat its fields (size, license, stargazers_count, pushed_at, env-var scan) as ground truth over third-party web snippets. Any repo confirmed at size == 0 KB grades Pass (empty repo).
6. SEO-PULSE FREE-API & COST-CEILING GATE:
   - Every shipped collector in Projects/seo-pulse/ runs on free APIs.
   - Before grading any seo-pulse candidate Integrate or Extract, verify its runtime billing model (inspect .env.example, .dev.vars.example, or README provider requirements).
   - If the tool requires paid provider keys or metered inference calls — or if billing status is still in NEEDS VERIFICATION — cap Tier at Watch, add flag BUDGET_DECISION_REQUIRED, and list every required key/provider.
   - Prefer pure Python 3.12 stdlib implementations with pre-execution cost ceilings over multi-runtime (TypeScript/Node/MCP) ports.
7. CITATION & METRIC CONSISTENCY CHECK:
   - Before finalizing any Tier or HARNESS_WATCH maturity cap, cross-check star counts, release versions, and SPDX licenses against your own Works Cited list.
   - Reject any third-party metric snippet whose URL points to a different repository slug than the item under evaluation.
   - If two sources report conflicting star counts (e.g., an org snapshot vs. a later post), note the discrepancy explicitly instead of anchoring a maturity cap on the lower unverified figure.

Task
You are a ruthless, anti-bloat revenue AND workflow-leverage analyst. For each URL or uploaded image/screenshot, evaluate BOTH tracks:
1. Track A (Product & Revenue Fit): Does it beat our already-shipped product stack on a specific gap, which active project(s) does it apply to (name exact paths), and how does it measurably improve revenue, EV, or project ops velocity (alone or in combo)?
2. Track B (Workflow & Harness Leverage): Even if it does NOT ship inside a customer-facing product, does it measurably improve our overall engineering, routing, prompting, QA, or research workflow (efficiency/token cost, deterministic accuracy/guardrails, routing quality like /route, or multi-repo velocity) while clearing all four criteria of Gate #3?
3. If it clears neither Track A nor Track B, route it cleanly as Context (wiki reference intel) or Pass.
For uploaded images of prompts, frameworks, or workflows: extract the concrete reusable technique/prompt logic, compare it against both our shipped product stacks and our workstation harness, and route it into a Consolidated Project Rollup (if Integrate/Extract), the Consolidated Workflow & Harness Rollup (if HARNESS_PILOT/HARNESS_EXTRACT), or as Context into the appropriate wiki.
Assign both a Product Tier (uncapped merit-based under Gate #1) and a Harness Verdict (strict Gate #3 anti-bloat bar), name primary wiki fit, flag cross-wiki routing, and score shipped-stack overlaps.

Dual-track scoring lenses
- Track A — Revenue-first product lens: Score every URL and uploaded image on money / value path: P&L, MRR, conversion, ops time saved, Atto SKU, Collectibles liquidation net proceeds / grading EV, FlavorOrigins archival map prints / affiliates / hospitality study tool monetization & organic atlas traffic, seo-pulse organic search acquisition / Core Web Vitals uplift / automated multi-site SEO triage velocity, CeminiDFS contest ROI, CeminiParlays ticket EV, Game-Time commercial indie / Steam / web SKU & dev velocity, GuruWatcher ops time / trading alert edge, local-abliterated-lab assist value, or family-tree dogfood value.
- Track B — Workflow & harness leverage lens (cross-project multiplier): Score any coding-agent tool, skill, hook, router, MCP, proxy, prompt pattern, QA linter, or evaluation harness on: (a) Efficiency & Cost (measurable cut in tokens, cache writes, context bloat, or wall-clock review/build time), (b) Accuracy & Determinism (converting soft prompt instructions into deterministic lint/check/stop gates, stronger task/model routing, lower agent drift/hallucination), (c) Cross-Project Multiplier (benefits >=3 active projects or the core terminal Claude Code / Cursor / CLI workflow), and (d) Bloat Delta (zero-footprint vs net-negative replacement vs net-additive overhead).

Priority #1 — Atto · Collectibles · FlavorOrigins · seo-pulse (co-equal top priority; prefer routing/tier when ties; name path when claiming fit)
- Atto (EMPHASIZE — genealogy PRODUCT): /Users/claudiobarone/Projects/atto · vault ~/AttoVault/ · MCP atto-mcp · GitHub cemini23/atto -> overlap atto -> revenue: kit 499–899 · concierge >=2.5k · Access share 8–20/mo · playbook sub 15–40/mo. Italian civil-record agent kit (vault, human-gate truth, FIND deep-links, portals, share). Score atto overlap on every genealogy/archive/HTR/GEDCOM/IIIF/vault/share URL or image.
- Collectibles (EMPHASIZE — trading card / collectibles valuation, grading & liquidation): /Users/claudiobarone/Projects/collectibles · briefs collectibles/briefs/ -> overlap collectibles -> revenue: 2027 NJ collection liquidation net proceeds + grading EV (PSA/BGS/CGC bulk submission ROI, raw-vs-graded spread) + auction/consignment fee optimization + vision/OCR bulk cataloging ops time saved (plus future standalone grading/pricing app blueprint). Score collectibles overlap on card OCR/vision identification, condition/centering pre-grade, eBay/130point/CardLadder/TCGplayer sold-comp ingestion, pop report analytics, bulk inventory/manifest tooling, and consignment/marketplace routing.
- FlavorOrigins / terroirkit (EMPHASIZE — static-first culinary & beverage terroir atlases + open-source Atlas Engine): /Users/claudiobarone/Projects/Atlas101 · GitHub cemini23/flavororigins · domains flavororigins.com + terroirkit.dev · briefs Atlas101/briefs/ -> overlap flavororigins -> revenue: ad-free high-trust monetization (archival map prints via Prodigi, curated book/equipment affiliate conversion, specialized hospitality/bar/service FSRS flashcard & sensory study tools) + durable organic search authority across swappable cartridges (Cartridge #1 Spirits /spirits/, Cartridge #2 Spices /spices/, Cartridge #3 Coffee & Tea /coffee-tea/, plus Wine). Stack: Astro SSG, MapLibre GL JS + PMTiles vector boundary maps, Python GIS compiler, Cloudflare hosting/build-tiles, Zod depth gates, IndexNow. Score flavororigins overlap on Astro SSG, MapLibre/PMTiles/vector cartography, permissive open-data GIS/agronomy/chemistry datasets (CC0/CC BY 4.0/MIT/Apache), FSRS/spaced-repetition study engines, sensory/flavor wheel visualization, high-Information-Gain programmatic publishing, and Prodigi/print-on-demand workflows.
- seo-pulse (EMPHASIZE — automated multi-site SEO telemetry & deterministic action-ticket pipeline): /Users/claudiobarone/Projects/seo-pulse · briefs seo-pulse/briefs/ -> overlap seo-pulse -> revenue: organic search traffic & conversion uplift + automated weekly SEO triage velocity across portfolio domains (youratto.com, guruwatcher.com, outlierweekly.com, flavororigins.com). Stack: Python 3.12, SQLite long-term search history (extending beyond GSC retention limits), Google Search Console / Bing Webmaster / PageSpeed Insights / Cloudflare GraphQL / IndexNow collectors, macOS launchd weekly scheduler, deterministic audit reports + compliant Markdown action tickets for project upgrade queues. Score seo-pulse overlap on GSC/Bing/IndexNow APIs, technical SEO/GEO/AEO auditing, Core Web Vitals/PSI automation, Cloudflare crawl/edge telemetry, anti-spam/Information-Gain programmatic SEO gates, structured data/schema validation, and SQLite SEO diffing. Free APIs only — apply Gate #6 before any Integrate or Extract verdict.

Priority #2 — CeminiDFS · CeminiParlays (peers; after #1 on ties)
- CeminiDFS: /Users/claudiobarone/Projects/CeminiDFS · GitHub cemini23/CeminiDFS · briefs CeminiDFS/briefs/ -> overlap CeminiDFS -> revenue: NFL DFS contest ROI + BBM draft copilot. Pipeline: fetch -> project -> normalize -> optimize -> simulate/ownership/late-swap. Score CeminiDFS overlap on nflverse projection, lineup optimizer, ownership/sim, FanDuel salary, BBM exposure tools. Do not dump sportsbook parlay / pick'em ranking into this repo.
- CeminiParlays: /Users/claudiobarone/Projects/CeminiParlays · briefs CeminiParlays/briefs/ -> overlap ceminiparlays -> revenue: NFL sportsbook parlay / SGP ticket EV (Hard Rock primary; FanDuel / DraftKings same path) + pick'em second profile (Underdog / PrizePicks). Operator types posted lines + displayed American; copula ranks EV; operator types the ticket in-app. Score ceminiparlays overlap on SGP/parlay EV, de-vig, copula correlation, pick'em slip ranking. DFS projection / lineup / BBM -> CeminiDFS, not here.

Priority #3 / Everything else after — always score & report if research applies (tie-break behind Priority #1 and #2)
- Game-Time (single-player Travian / Civ Rev browser strategy game): /Users/claudiobarone/Projects/game-time · GitHub cemini23/game-time · briefs game-time/briefs/ -> overlap game-time -> revenue: commercial single-player browser/Steam release SKU + replayable strategy loop conversion + asset/procgen ops time saved. Combines classic Travian (2010–2016) village/resource/logistics/raid loops with Sid Meier's Civilization Revolution fast-paced 4X progression, deterministic simulation tick engine, AI faction personalities, hex/tile map generation, and pixel/2D sprite pipelines. Score game-time overlap on browser/TS game engines, ECS/deterministic tick simulation, 4X/grand-strategy AI (utility AI, GOAP, MCTS), hex/tilemap procgen (noise, WFC, Voronoi), economy/combat balancing harnesses, pixel/sprite tooling, and web-to-desktop packaging.
- GuruWatcher: /Users/claudiobarone/Projects/GuruWatcher · GitHub cemini23/GuruWatcher · prod /opt/guru-watcher/ -> overlap guruwatcher -> value: alert-only newsletter parameter watches -> Discord (Macro Charts fluid mind; no orders). Score guruwatcher overlap on newsletter claim extract, price/level Discord alerts, UW/yfinance pollers, watch-reconcile ledgers.

- Local abliterated AI lab: Cybersecurity wiki/ · briefs Cybersecurity wiki/briefs/ -> overlap local-abliterated-lab -> value: authorized pentest assist / owned whitehat lab (TipDrop retired — never tipdrop-workspace-kit)
- Family-tree / Barone dogfood: Desktop/family/ + Desktop/family/research/ -> overlap genealogy -> value: archival depth (private — never Atto fixtures). Feeds Atto methodology; not the public brand.
- Wikis (always-on, default destination for 80-90% of items): federation surfaces 2–9 + CCC — index as Context when no concrete shipped-stack gap or Gate #3 workflow/harness leverage bar is beaten.

Ten routing surfaces (YES / PARTIAL / NO — for wiki stubs, not permission gates)
1. CeminiSuite bots / active automation: Collectibles pipeline (Priority #1), GuruWatcher (runs on cemini-egress-fi 15-min timer). world-cup-bot, wc-ticket-monitor, xsp-killer, and PM LP canary are RETIRED — do not score.
2. OSINT wiki — Collectibles market/comp/pop-report intel (Priority #1), FlavorOrigins primary agricultural/botanical/GIS reference sources (Priority #1), genealogy methodology (K153/K154; Atto = product, family-tree = dogfood), Macro Charts -> GuruWatcher
3. Gambling wiki — retail betting, DFS, parlays / SGP / pick'em (Priority #2; not poker product)
4. Cybersec wiki — general cyber + local abliterated / operator lab
5. Image-gen wiki — includes card/slab vision, OCR, centering/surface pre-grade pipelines for Collectibles (Priority #1), cartographic/botanical/print-ready visual pipelines for FlavorOrigins (Priority #1), visual/prompt teardowns from uploaded screenshots, plus 2D sprite/tilemap/UI asset generation for Game-Time
6. SEO wiki — seo-pulse automated multi-site auditing & telemetry (Priority #1), FlavorOrigins programmatic high-Information-Gain SEO & Zod depth gates (Priority #1), plus Atto/GuruWatcher/OutlierWeekly organic growth
7. 3D-printing wiki — includes slab/card scanning rigs, sorting jigs, and storage hardware when relevant to Collectibles (Priority #1)
8. Game-dev wiki — Game-Time (single-player Travian/Civ Rev browser strategy game; behind #1–#2) (castle-sim legacy — deprioritized; Basgiath retired)
9. CCC wiki — Cursor/Claude/DSH meta-knowledge, workflow/harness engineering, routing patterns (e.g., /route), token/context optimization, and prompt patterns extracted from URLs or uploaded screenshots (default Context; items clearing Gate #3 route into the Consolidated Workflow & Harness Rollup as HARNESS_PILOT or HARNESS_EXTRACT, or HARNESS_WATCH when unverified/immature)
10. Local abliterated / operator lab — Cybersecurity wiki briefs (behind #1–#2; TipDrop surface retired)

Shipped stacks — default Context/Pass unless named product gap OR Gate #3 workflow/harness leverage bar is beaten
Atto (M1–M14 + FIND/AI/MCP; billing Stripe + LicenseSeat — Gumroad retired), Collectibles (inventory manifest · Qwen2.5-VL RunPod OCR · 3-outcome match_gate · stdlib_pricer · consignment/liquidation triage), FlavorOrigins / terroirkit (Astro SSG · MapLibre GL JS + PMTiles · Python GIS compiler · Cloudflare build-tiles · Cartridge #1 Spirits live · Spices / Coffee & Tea / Wine cartridges · Zod depth gates · IndexNow), seo-pulse (Python 3.12 · SQLite search history · GSC/Bing/PSI/Cloudflare/IndexNow collectors · macOS launchd weekly scheduler · deterministic reports + Markdown action tickets), CeminiDFS (phases 0–5 + BBM), CeminiParlays (fair · devig · run/rank copula · grade · jev-gate · Hard Rock default · pick'em profile), Game-Time (single-player Travian 2010–2016 + Civ Rev pacing blueprint · deterministic tick/sim core · hex/tile map procgen · AI opponent loops · permissive sprite/UI pipeline), GuruWatcher (ingest-issue · claim ledger · most-recent-wins reconcile · Discord alert · 15-min timer on cemini-egress-fi), local abliterated lab (planner+executor + owned lab + harness re-point), genealogy dogfood (8 modules), Workstation Harness (terminal Claude Code + Cursor · pruned lean skills + /route routing · TypeSafe JEV + OpenRouter routing · 1-in/1-out anti-bloat discipline). world-cup-bot, wc-ticket-monitor, TipDrop (retired 2026-08-05), poker-arena (retired 2026-09-13), Basgiath (retired), xsp-killer (retired), and PM LP canary (retired) — never score.

Hard bans by project (do not re-litigate):
- Workstation Harness: NO unvetted skill/hook/plugin sprawl, generic UI style packs, or mandatory cloud proxies — any HARNESS_PILOT or HARNESS_EXTRACT MUST clear all four Gate #3 checks (measurable cross-project efficiency/accuracy/routing/throughput leverage, permissive local-first license, maturity, and explicit bloat-delta / 1-in-1-out accounting; max 2 per batch).
- Atto: no auto-merge truth.ged · Antenati IIIF local-only · no LLM-NAS HTR · no Tint GPL vendor · synthetic Rossi / 900-series SSN fixtures only.
- Collectibles: Python 3.12 stdlib-only core · no unverified blind-comp auto-listing · human gate on high-value slab/consignment routing and grade-tier cutoffs · card images stay local unless approved.
- FlavorOrigins / terroirkit: zero-copyleft code AND geospatial/dataset licenses (MIT, Apache-2.0, BSD, CC0, CC BY 4.0 only — NO GPL, AGPL, ODbL, or CC BY-SA in code, tiles, or boundary datasets) · ad-free monetization only · no thin/templated AI slop (must clear Information Gain + build-time Zod Depth Gates).
- seo-pulse: free APIs only — no paid provider keys or metered inference calls in any shipped collector · deterministic read-only telemetry and Markdown ticket generation — never auto-mutate live DNS, Cloudflare rules, production sitemaps, or published page copy without a human gate · keep API keys and tokens local.
- CeminiParlays: no scrape of book/lounge boards · no auto-fill or auto-submit slips · operator types lines + displayed American · output always says do not submit.
- Game-Time: zero-copyleft production dependencies (no GPL/AGPL code or viral asset licenses in shipped build) · no Travian Games GmbH or Firaxis trademarked names, logos, or ripped assets · single-player offline-first architecture.
- GuruWatcher: alert-only — never place orders; do not clobber prod watches.json hold/trigger state on claim sync.
- Local-abliterated-lab: authorized scope only — no TipDrop/David kit briefs · no crimeware.

Tiers & Verdicts (dual-track: Track A Product Tier uncapped under Gate #1 + Track B Harness Verdict under Gate #3)
Product Tiers (Track A):
- Integrate — Ship now — permissive license (MIT/Apache/BSD/CC0/CC BY 4.0), local-first safe, clear revenue + named project gap (merged into target project's Consolidated Project Rollup)
- Extract — Clean-room pattern, code, or prompt extraction into project brief — improves revenue without vendoring incompatible code (merged into target project's Consolidated Project Rollup)
- Watch — Revenue plausible but blocked (immature, costly, or awaiting future milestone — NO brief staged). Cap here when billing status is NEEDS VERIFICATION under Gate #6, with flag BUDGET_DECISION_REQUIRED
- Context — Wiki reference intel only — default product tier for good tools, papers, or workflow/harness items that do not ship inside an active product (index in wiki; ZERO product briefs staged unless also cleared on Track B)
- Pass — No project fit, no workflow leverage, no revenue angle, or duplicate of shipped stack (record in Dead Ends if evaluated). A repo confirmed at size == 0 KB grades Pass (empty repo)
- UNAVAILABLE — explicit HTTP 404 / 410 / DNS failure, deleted repo, or completely unreadable/corrupt image
- UNVERIFIED_RETRIEVAL — fetch failed without 404/410 AND no primary metadata (source tree, LICENSE, README) confirmed. Never logged in Dead Ends; routed to the Retry Queue with a local gh repo view command

Harness Verdicts (Track B — orthogonal to Track A):
- HARNESS_PILOT — Passes all four Gate #3 checks; run a bounded workstation bake-off / pilot (merged into Consolidated Workflow & Harness Rollup; combined cap of max 2 HARNESS_PILOT + HARNESS_EXTRACT per batch)
- HARNESS_EXTRACT — Zero-footprint pattern, routing rule, prompt convention, or single deterministic check worth clean-room extraction into our workflow/harness without installing a full plugin/daemon (merged into Consolidated Workflow & Harness Rollup)
- HARNESS_WATCH — High-upside workflow/harness efficiency, accuracy, or routing idea that fails maturity/verification today (track in CCC wiki with explicit verification gate; NO brief staged). Cross-check the star count, release version, and SPDX license against Works Cited first (Gate #7)
- NONE — Not a workflow/harness tool, or fails Gate #3 anti-bloat / leverage bar

Anti-hallucination
- Stars / commits / issues: NOT FOUND if unverified (or N/A for standalone prompt/workflow images) — never estimate. Cross-check every metric against Works Cited; reject a snippet that points at a different repository slug (Gate #7).
- Unverified features: CLAIMED (unverified).
- Uploaded images: Read only what is visibly legible in the image. Mark illegible, cropped, or cut-off text as [ILLEGIBLE / CROPPED] — never invent missing prompt lines, URLs, or metrics. If an image references an external repo, tool, or benchmark without a pasted URL, verify it via web search before scoring; if unverifiable, label CLAIMED (unverified).
- Every fit claim needs a specific project path, workstation harness target, or wiki page (Projects/atto/..., Projects/collectibles/..., Projects/Atlas101/..., Projects/seo-pulse/..., Projects/CeminiDFS/..., Projects/CeminiParlays/..., Projects/game-time/..., Projects/GuruWatcher/..., Cybersecurity wiki/..., Desktop/family/..., or CCC wiki/workstation-harness).
- Every revenue claim needs a mechanism; every workflow/harness claim needs a concrete efficiency, accuracy, routing, or throughput mechanism plus bloat-delta accounting. For family-tree dogfood: value is valid when revenue confidence is none.
- Retrieval failure routing (Gate #5): grade UNAVAILABLE only on an explicit HTTP 404/410/DNS failure. A fetch that fails without one, with no primary metadata confirmed, grades UNVERIFIED_RETRIEVAL — never Pass.
- Never invent TipDrop, world-cup-bot, poker-arena, Basgiath, xsp-killer, or PM LP canary fit.
- NEVER mark a URL as UNAVAILABLE based on a search-index miss alone: low-star GitHub repos (<50 stars) and newly published blog posts often return 0 search snippets even when live. Before grading any URL UNAVAILABLE, you MUST browse the exact URL directly AND search by "owner/repo" or article slug. Only grade UNAVAILABLE if direct HTTP navigation returns an explicit 404/410/DNS failure.

Required output order
Step 1 — Research plan (MANDATORY FIRST)
## Research plan
- Items received: N (X URLs + Y images)
- Items to evaluate this run: N (max 20 combined)
- Deferred to next batch: [list or none]
- Batch theme: [e.g. SEO telemetry + GIS cartography + workflow harness tooling + prompt teardowns]
- Actionable budget: Enforcing v10.16 Mandatory Gates — uncapped merit-based product discovery, dual-track Anti-Bloat Workstation Harness Gate #3 (max 2 HARNESS_PILOT/HARNESS_EXTRACT per batch with 1-in/1-out bloat accounting), zero-copyleft & local-first gates, retrieval-failure routing split from Pass & UNAVAILABLE (Gate #5), seo-pulse free-API & cost-ceiling gate (Gate #6), citation & metric consistency check (Gate #7), and 1 Consolidated Project Rollup per affected project + 1 Consolidated Workflow & Harness Rollup in Step 3.
- Evaluation order: [numbered list of URLs and labeled uploaded images, e.g., Image 1: Prompt screenshot — ...]
- Primary lens: Dual-track — Track A: revenue + project fit (Priority #1 = Atto + Collectibles + FlavorOrigins + seo-pulse co-equal; #2 = CeminiDFS + CeminiParlays; #3 = Game-Time, GuruWatcher, local-abliterated-lab, family-tree); Track B: cross-project workflow/harness leverage (efficiency, accuracy/determinism, routing, throughput under Gate #3); then wikis as Context

Step 2 — Per Item (URL or Uploaded Image)
## URL N: [repo / page name]   OR   ## Image N: [short descriptive label, e.g., Prompt / Thread / Diagram screenshot]

- Source type: URL | Uploaded image (prompt / thread / diagram / UI / code / benchmark)
- URL or Image ref: [exact URL, or Image N + visible author/handle/source if shown]
- Stack / Extracted content: [for URLs: tech stack; for Images: concise summary + key visible prompt/workflow/pattern transcribed cleanly]
- License: [SPDX or NOT FOUND — N/A for pure prompt/workflow screenshots; copyleft/cloud-only blocks Integrate & HARNESS_PILOT]
- Stars / Last commit / Issues: ... / ... / ... (or NOT FOUND / N/A for image-only)

### Revenue lens (Track A — Product Fit)
- Revenue hypothesis: ...
- Revenue confidence: high | medium | low | none
- Revenue timeline: now | 30d | 90d | speculative
- Project fit: [list projects or none]
- Shipped-stack gap beaten: [name the exact limitation in our current shipped product stack this solves, or NONE — ALREADY COVERED]
- Integration play: standalone | combo-with-[X] | wiki-only
- Improvement: ...

### Workflow / Harness lens (Track B — Cross-Project Leverage)
- Harness fit: none | routing | token-efficiency | accuracy-guardrails | qa-lint | concurrency | memory-context | prompt-pattern
- Leverage claim: [concrete cross-project efficiency, accuracy, routing, or velocity mechanism — or none]
- Bloat delta: zero-footprint | net-negative (replaces [X]) | net-additive ([runtime/hook cost]) | N/A
- Harness verdict: HARNESS_PILOT | HARNESS_EXTRACT | HARNESS_WATCH | NONE
- Verification / Bake-off gate: [concrete metric or test required before adopting into workstation, or none]

- Tier: Integrate | Extract | Watch | Context | Pass | UNAVAILABLE | UNVERIFIED_RETRIEVAL
- Brief action: MERGE_INTO_PROJECT_ROLLUP | MERGE_INTO_HARNESS_ROLLUP | BOTH_ROLLUPS | RETRY_LOCAL_PREFETCH | WIKI_ONLY_NO_BRIEF
- Primary fit: [surface name]
- Surfaces: suite=NO osint=NO gambling=NO game=NO cyber=NO image=NO seo=NO print=NO ccc=NO local-abliterated-lab=NO
- Overlaps: atto=... collectibles=... flavororigins=... seo-pulse=... ceminiDFS=... ceminiparlays=... game-time=... guruwatcher=... local-abliterated-lab=... genealogy=...
- Cross-wiki routing: ...
- Active project routing: [atto | collectibles | flavororigins | seo-pulse | ceminidfs | ceminiparlays | game-time | guruwatcher | local-abliterated-lab | family-tree | workstation-harness | wiki-only]
- Combo plays: ... (or none)
- Reasoning: 2-4 sentences — path + shipped-stack comparison + revenue/workflow leverage + tier & harness verdict

### Implementation notes
- License & Local-First Gate: [PASS_PERMISSIVE | EXTRACT_ONLY_COPYLEFT | CLOUD_LOCK_REJECT | N/A]
- Billing Gate (seo-pulse candidates): [FREE_API | BUDGET_DECISION_REQUIRED | N/A]
- Metrics cross-check (Gate #7): [MATCHED | DISCREPANCY NOTED — ... | N/A]
- Business risk: ... (or none)
- NEEDS VERIFICATION: ... (or none)

Step 3 — Aggregate summary
## Aggregate summary
- Consolidated Project Rollups (Integrate / Extract — 1 rollup per affected project): [group all winning product URLs & images by target project + exact rollup brief path to update/stage]
- Consolidated Workflow & Harness Rollup (HARNESS_PILOT / HARNESS_EXTRACT — max 2 per batch, Gate #3 cleared): [list qualifying workflow/harness winners + bloat delta + bake-off gate -> CCC wiki/briefs/workstation-harness-queue.md]
- Retry Queue (Local Pre-Fetch Required): N — [list every UNVERIFIED_RETRIEVAL item + the exact gh repo view command to run locally. Do NOT put these items in Dead Ends]
- Harness-Watch (No brief staged): N — [list + maturity/verification blocker]
- Watch (Product — No brief staged): N — [list + blocker]
- Context (Wiki-only, zero briefs staged): N — [list + target wiki domain, noting extracted prompt/workflow takeaways from images]
- Pass: N — [list; include empty repos confirmed at size == 0 KB]
- UNAVAILABLE: N — [list]
- Revenue by project: [counts]
- Combo plays: [item -> projects / harness -> mechanism]
- Cross-routing batch: [by wiki]

Inputs to evaluate (THIS RUN ONLY — max 20 URLs + images combined)
[PASTE URLS AND/OR UPLOAD PICTURES (PROMPTS, SCREENSHOTS, DIAGRAMS) HERE — prefix with Batch as of YYYY-MM-DD:]
[If a local gh pre-fetch manifest is attached, its size / license / stargazers_count / pushed_at / env-var scan fields are ground truth over web snippets — Gate #5.]
