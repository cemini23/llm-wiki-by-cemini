## [2026-11-17] ingest | Ingest Deep Research link evaluation batch C winners routed to gambling (0 Integrate/Extract, reference only)

- @concepts/dfs-injury-and-news-workflow.md
- @concepts/dfs-model-orchestration.md
- @concepts/nfl-matchup-projection-feeds.md

## [2026-10-20] ingest | K293 — inbox was copies

- **No new gambling page.** Every PDF in this inbox is a byte-identical copy of a paper already filed, or one of the two pure-math skips (`2610.18802`, `2610.20896`). Kalshi volume from this drop is on the osint feeds page: @osint-wiki/sources/k293-osint-feeds-2026-10-20.md. Sunday 18 Oct Kalshi **$4.11bn**, parlays **70.7%**. **No ticket. No scp.**

## [2026-10-14] ingest | K291 — gambling feeds (21 RSS items)

- **Hub** — @concepts/k291-gambling-wave.md; batch page @sources/k291-gambling-feeds-2026-10-14.md.
- **Sweepstakes bans advance in two states.** Wyoming draft `27LSO-0098` makes online casino and sweepstakes **professional gambling** (felony, up to 3 years) and — the part that matters — reaches **service providers**: geolocation, payment processing, server hosting, platform services, gaming content, data services, advertising. Pennsylvania **HB 2801** adds fines up to **$500,000 per violation**; session ends 30 Nov.
- **Prediction-market growth is funding exchange consolidation.** **Matchbook acquired Betdaq**; UK major exchanges fall to four. Matchbook cites prediction markets driving renewed demand for peer-to-peer pricing, having launched the first UK prediction-markets platform in December 2025.
- **Michigan issued C&Ds to 33 offshore operators** and has also targeted unlicensed operators **including prediction markets**. Cited: **$673.6bn/yr** US wagering, illegal market **+22% since 2022**, **70%** of bettors unaware.
- **Seminole Tribe v. DraftKings, Jason Robins, GUS III LLC** — 72-page Florida complaint over **Pick6**, including a **RICO count against the CEO**. Tests 2021 compact exclusivity against a prediction-market product. DraftKings pleads federal CEA compliance.
- **BetMGM Q3** — adjusted EBITDA **$41m → $86m (+112%)** while monthly actives **fell 3% to 878,000** during the World Cup knockouts. Revenue +7%.
- **Fetch note** — Exa MCP is not exposed in this session; WebFetch and curl were both refused by Cloudflare. Five bodies were retrieved with a headless browser; 16 items are headline-level only. **Budget a browser for this domain's feeds.**
- **Boundary** — no harness auto-arm, no FanDuel Enter, no ticket submit, no xp/pm scp.

# Wiki operations log

## [2026-10-12] ingest | K184 Stake Brazil + Sharp W5 final + RotoBaller W6 + MLB pennant

- **Batch K184:** 24 inbox files → 4 source pages; **1 cross-feed duplicate** merged into K183
  - **Stake Brazil:** injunction granted 2026-10-08 (Judge Santos, 9th Federal Civil Court SP) preserving its licence to 10-25 — **suspended one day later** by Judge di Salvo (Federal Regional Court, 3rd Region) as unequal treatment. Dark again from 10-10. **Fux will not rule before the 10-25 runoff.** Stake paid R$30M (~US$6M) for a licence to 2029
  - **Betfred FY25/26:** turnover **£995.6M** (52 weeks vs a prior 78-week period — not comparable); online **£451.6M (45%)**; post-tax £39.6M; **132 more shops closing**; duties >£200M
  - **Sky Bet:** Neil Banbury new MD (ex-Kindred); Flutter share price **−63% YoY**; Dan Taylor became Group CEO 10-01
  - **Sharp W5 final:** best bets (Steelers −2.5, Jets under 20.5), injuries (Barkley/Bigsby, D.J. Moore, Diggs/McLaurin), rushing leader (**Swift +2000**). **DFS picks paywalled**
  - **RotoBaller W6:** Woody Marks RB1 after **Montgomery groin**; Lloyd (2 TD, Brooks on IR); **handcuff value scales with team quality** (Robinson startable when ATL favoured vs Allgeier on a bad ARI team)
  - **MLB AL pennant:** Rays −105→**−180** on a sweep; price tracks October form not season margin
  - **Seminole (merged into K183):** five counts, **no breach-of-compact count**, filed 17th Circuit Broward, Pick6 Jan 2026 / sports tab Jun 2026, compact payments $1.04B FY26
- **Two process defects recorded:** (1) **cross-feed story duplicates** are invisible to preingest — it indexes URLs and titles, so a second feed on the same event reports NEW; (2) ~~Sharp Football RSS stub URLs 404~~ **RETRACTED 2026-10-12** — the poller is correct; stub filenames are title slugs, not URLs. Read the `url:` field. **No poller change needed**
- Phase-1: policy_wired sharp / rotoballer; SBC + MLB `wont_wire`
- Briefs: none new

## [2026-10-10] docs | premium mode stays off

## [2026-10-10] docs | premium mode stays off

- `@meta/research-input-pipeline.md` no longer tells the operator to pass `--premium-mode market`. The default is `off` (CeminiDFS `bf30495`)
- `@entities/tools/ceminidfs.md` records the same flag. `--keep-team-dart` stays off
- CeminiDFS `README.md`, `docs/SUNDAY.md`, and `docs/GPP-WORKFLOW.md` say the same

## [2026-10-10] tool | K282 premium mode

- CeminiDFS `bf30495` adds `--premium-mode` on `project` and `run`. Choices are `off`, `baseline`, and `market`. The default is `off`. `off` returns the same projection rows
- `market` stays off until a later slate measures the coverage report

## [2026-10-10] tool | CLV journal

- `scripts/clv_journal.py` grades a manual CSV. CLV is the EV of the price taken against the multiplicative de-vig of the close. `close_yes` is the side you bet
- The script does not place a bet and does not call an odds API. A boost, SGP, or parlay row is refused. An open close stays ungraded
- Example: `config/clv_journal.example.csv`. Real rows go in `briefs/clv-journal.csv` (gitignored)
- Updated: `line-shopping-and-clv`, `daily-edge-card`, `ROADMAP.md`

## [2026-10-09] result | NFL Week 4 FanDuel + Hard Rock

- Operator recap zips graded 2026-10-09. FanDuel **−$6.95** (1 of 4 cashed). Hard Rock Sunday + Monday cash **−$30.09**. Thursday tickets already on the 2026-10-02 page are **−$10**. Week cash **−$47.04**
- The compose card went 0-4. Kincaid (7 vs 50.5) and Moore (11 vs 50.5) lost both books. Collins 30.30 was the cash. Keenum scored 0.00 against an open quarterback cell
- Four rules on `@entities/sports/nfl-betting.md`: open QB cell stays off the lineup; a receiving total at 50+ is a bar; one lineup per tight-end + defense pair; no first-touchdown leg on a game marked none
- New: `sources/nfl-week4-result-postmortem-2026-10-09.md`
- Updated: `nfl-betting`, `parlay-and-correlated-bets`, TNF postmortem, Saturday lock
- Desktop zips were not copied to egress

## [2026-10-09] ingest | K183 PM legal wave + operator scrutiny + state markets + arXiv

- **Batch K183:** 17 inbox files → 6 source pages; **zero duplicates** (batch-page URL convention holding)
  - **PM legal:** **NFL amicus brief (2026-10-08)** backing New Jersey + **39 states + DC** urging cert. NFL's points: single-actor markets manipulable, age 18→21, CFTC has 543 staff vs ~400 in Nevada alone. Gensler and Chris Dodd also filed for the states. Kalshi responds **2026-11-09**; cert unlikely before **December**. NFL-related volume on opening Sunday: **$1.8B of $3.3B**
  - **State retreat:** Michigan (Coinbase by 10/10), Connecticut (3 of 9 exited), Missouri (PrizePicks). Blocked in **NV/MI/WA**; 7 more cleared to enforce; 10 pending
  - **Seminole Tribe v DraftKings:** 72-page Broward complaint on **IGRA + compact**, not the CEA. Best evidence is DK's own **"1-800-GAMBLER"** ad disclosure
  - **Operator scrutiny:** FanDuel VIP video letter (Blumenthal/Tonko/Foushee, due 10/20); DK AI review now in **NY + MA + ME**, NY moving to rulemaking on banning AI for promotions; Macquarie trims 7 gaming targets incl. Flutter $150→**$128**
  - **State markets:** Kentucky duopoly **70.2%→64.8%** on flat handle; Delaware parlay cards took **46.2%** of state share on **14%** of handle at **24.7¢/dollar**
  - **CFB:** Texas-Oklahoma — first-half **7.5** as its own market
  - **arXiv 2610.09244:** risk-averse multi-population MFG; risk-averse FP has exploitability→0. `wont_wire`
  - **SBC:** NFL licenses **Midnite** for UK/Ireland (3yr to 2029-03-31) the same week it sues to keep PMs out of US sports; Everton's Sherif fined **£5,000** for **facilitating** 61 third-party bets
- Updated: `kalshi`, `draftkings`, `fanduel`, `prediction-markets-crossover` (league split), `poker-hl-analyst-loop` (risk-averse shelf), `cfb-betting`, `sharp-football-analysis`
- Phase-1: policy_wired kalshi / dk / fanduel / crossover / cfb; arXiv + SBC `wont_wire`
- Briefs: none new

## [2026-10-07] ingest | K182 CFTC swap rules + Ohio C&D + arXiv FP trio + LSB cards

## [2026-10-07] ingest | K182 CFTC swap rules + Ohio C&D + arXiv FP trio + LSB cards

- **Batch K182:** 19 inbox files → 5 source pages; **5 LSR stubs were duplicates** (archived)
  - **CFTC:** two rules to the White House — **RIN 3038-AF82** adds event contracts to the "swap" definition (proposed); **RIN 3038-AF81** blocks casino-style games as an **Interim Final Rule** (immediate on approval). Neither in force
  - **Ohio:** OCCC cease-and-desist to **10 operators** (Underdog, Gemini Titan, Coinbase, Prophet X, Novig, Robinhood, Polymarket, Plus500, Moomoo, Webull) by **2026-10-16**; **felony** exposure stated. Kalshi absent — separate litigation
  - **arXiv trio:** FP can converge **arbitrarily slowly** (Θ(t^−1/k), kills Karlin's O(t^−1/2)); FP on observed **controls** converges for potential MFGs; **BluffJAX** GPU/JAX poker suite (licence unverified)
  - **LSB cards:** NHL Sharks-Stars Under 6.5 (shot volume + SH% regression); MNF Falcons-Saints; Browns +2500→**+1500** AFC North; Super Bowl 61 Rams reclaim top
  - **SBC:** CEE "another Brazil" fear; Merkur/EveryMatrix Denmark omnichannel
  - **Sharp W5 worksheets:** both half-paywalled — QB sections only; now **9 of 11** Sharp pages paywalled
- Updated: `kalshi`, `polymarket`, `prediction-markets-crossover`, `poker-hl-analyst-loop` (FP shelf), `nhl-betting`
- **Preingest gap FIXED:** batch pages must list each article's **full URL** in Raw Concept — `preingest_check.py` scans frontmatter + Raw Concept for URLs. K180 page updated; the 5 LSR stubs now report LIKELY instead of NEW
- Phase-1: policy_wired kalshi / polymarket / crossover; arXiv trio `wont_wire`
- Briefs: none new

## [2026-10-06] ingest | K181 W4 Saturday lock + Sharp Football + SBC Europe + W5 waivers

## [2026-10-06] ingest | K181 W4 Saturday lock + Sharp Football + SBC Europe + W5 waivers

- **Batch K181:** 25 inbox files → 5 source pages + 1 tool entity + 1 concept; **5 LSR stubs were duplicates** and archived without re-ingest
  - **W4 Saturday lock:** TB wind 25→6–8 mph and MetLife 11→9 mph — **pass cautions lifted**; BAL precip 81%→40–60%. **Nico Collins CLEARED** (Friday card had him OUT on a DraftEdge-only cite). Final Gemini artifact before the 2026-10-04 retirement
  - **LSB W4 cards:** JAX@CIN 51.5 Under case (scoring midpoint vs total); DET@CAR corner attrition (both starting CBs to IR); SEA@LAC "take the 7 not 7.5"; MIA@MIN backdoor at −10.5
  - **Sharp Football:** PROE rankings + free stats-tools directory free; **7 of 9 pages paywalled** (method only)
  - **SBC Europe:** Czech blocks Kalshi effective **2026-10-15**; Polymarket appeals **€420K** Dutch penalty in The Hague; European Lotteries on substance-vs-label; Betsson rebrands betFIRST
  - **RotoBaller:** W5 RB waiver tiers — handcuff vs lead-role distinction
- New: `entities/tools/sharp-football-analysis.md`, `concepts/season-long-fantasy-waiver-wire.md`
- Updated: `nfl-betting` (status-source hierarchy rule), `kalshi` (Czech), `polymarket` (Dutch appeal), `prediction-markets-crossover` (Atlantic split)
- **Preingest gap recorded:** K180 batched 5 LSR articles into one page, so the title-based duplicate check cannot match the individual stubs — they re-entered the inbox and reported NEW
- Phase-1: policy_wired nfl-w8 / kalshi / polymarket / crossover
- Briefs: none new (W4 pipeline closed)

## [2026-10-02] ingest | K180 Week 4 docx quartet + CFB cards + PM industry

## [2026-10-02] ingest | K180 Week 4 docx quartet + CFB cards + PM industry

- **Batch K180:** 12 inbox files → 6 source pages + 1 new sport entity (all 12 NEW)
  - **W4 research plan:** Dart/McMillan IR; Mayfield, Dowdle, both Jenkins OUT; Jefferson ankle GTD; 13-game scheme card
  - **W4 practice (Thu):** Godwin upgraded FP; Bowers cleared report; Van Roten → IR; Cosmi OUT; MIN/CHI/TB pass fades
  - **W4 env (Fri):** TB **25 mph** and BAL **81% precip** dominate; **ARI@NYG swung 4 points**; Williams/Jefferson/Collins all **OUT**; NRG roof uncalled
  - **TNF metaplan:** Warren bellcow with Dowdle out; Fannin + Freiermuth supported; pass_yds barred both QBs
  - **CFB (new vertical):** Clemson first double-digit home dog in Swinney's 245 games; Taylor TD price vs usage mismatch; WAS-USC under
  - **PM industry:** Kalshi ends Volume Incentive Program early (eff. ≥ 2026-10-13); Flutter record low on Brazil; MI + MA review DK AI/VIP; MGM/Caesars refuse PM on licensing risk
  - **TNF postmortem:** both operator tickets lost (−$10). Goal-line inference from Dowdle's absence failed. Three durable rules recorded on `nfl-betting`.
- New: `entities/sports/cfb-betting.md`, `sources/nfl-week4-tnf-result-postmortem-2026-10-02.md`
- Updated: `kalshi`, `draftkings`, `fanduel`, `prediction-markets-crossover`, `nfl-betting`, index, log
- Phase-1: policy_wired nfl-w8 / kalshi / crossover; CFB GO (research)
- Briefs: W4 slate pipeline already existed (`2026-w04-slate-hub-sun.md`, `tnf-card`, `tue-wed`, `thu-practice`, `fri-env`). Wiki pages aligned to the hub's citation rulings.

## [2026-09-30] ingest | K179 PM regulatory + SBC + NHL opening night

## [2026-09-30] ingest | K179 PM regulatory + SBC + NHL opening night

- **Batch K179:** 8 inbox RSS → 6 source pages + 1 new sport entity (+ sweep S4 follow-on)
  - **CFTC:** Letter 26-27 (2026-09-22) — mention markets "presumptively readily susceptible to manipulation"; four-factor DCM showing; Kalshi paused sports mention markets in Aug
  - **NCPG:** "functionally gambling" (2026-09-22); Ohio/Michigan/Nevada/Evergreen exits over Kalshi **$2M**; Harris Poll 85% / 84%; two staff resignations
  - **PM share:** Kalshi + Polymarket **1.33M of 2.8M** Week 2 NFL downloads (~47.5%); pre-fee vig edge on ML/totals **reverses on parlays** (26.4% vs 23.9%)
  - **SBC Lisbon:** Jordan/Robins/Koerl keynote; Brazil Lula ban pledge — OOD
  - **NHL:** 4 opening-night cards → new `entities/sports/nhl-betting.md` (research only, no auto-enter)
  - **EH S4 follow-on:** Kalshi self-certified Curry next-team markets despite league objections; NY AG sued Polymarket (09-25); Kalshi's first voluntary CA tribal geofence (9th Cir. PI 09-16); FMF trademark suit; bonus program Core Principle 2 concern
- **Phase-0 closed (5 tools):** `pokerskill` **NOASSERTION** → no code reuse; `fredbet` MIT; `georgedouzas/sports-betting` MIT (803★); `unabated` $83–199/mo, no PM coverage; `pickfinder` domain is **pickfinder.app**, $14.99–19.99/mo + Pro $299.99/yr
- Updated: `kalshi`, `polymarket`, `draftkings`, `fanduel`, `hard-rock-bet`, `prediction-markets-crossover`, `sportsbook-pm-line-divergence`, `vig-and-hold`, `parlay-and-correlated-bets`, `bankroll-management`, `line-shopping-and-clv`, `nfl-betting`, `nba-betting`, 5 tool pages
- Phase-1: policy_wired kalshi / crossover / divergence / vig; SBC `wont_wire`
- No arXiv in window — 14-day paper lane empty
- **Archived:** all 8 inbox files → `cemini-egress-fi:/opt/cemini-bulk/research/gambling/`; inbox drained
- **Repo hygiene:** removed 45 foreign `.cursor/skills/` dirs and 3 OSINT hook scripts (bulk sync from CCC wiki); reverted the matching federation edits on 7 tracked skill files. Canonical copies stay in CCC.
- Note: K178 had stubbed 5 of these as titles only; this batch fetched bodies (LSR + SBC 403 direct → Brave LLM Context)
- Briefs: none new

## [2026-09-29] ingest | K178 MNF parlay + PM RSS + RSD-Poker

- **Batch K178:** PHI@CHI parlay docx + arXiv 2609.33669 + 8 RSS archived
  - **MNF:** Keenum start; rush/ATD supported; pass/rec/first_td multi-leg barred
  - **PM:** CFTC mention memo · NCPG · Trump Jr. probe · DK narrative · PM download share [TENTATIVE]
  - **Paper:** RSD-Poker — W6 wont_wire
  - **OOD:** LSB MLB/WNBA
- Phase-1: policy_wired kalshi/crossover/parlay; no pm scp
- Sweep 2026-09-29 → INGESTED (K178)
- Brief: CeminiParlays `2026-09-29_phi-chi-mnf-parlay-hub.md`

## [2026-09-28] ingest | K177 Week 3 Sat lock + Game Arena

- **Batch K177:** 2 docx (Sat deltas · Fri DFS) + `week 3.csv` + zips + 26 RSS + arXiv 2609.31473 archived
  - **Sun main:** TEN@NYG wind ~47 mph gusts · HOU@IND roof open · six theme freeze · T-90 list
  - **Paper:** Game Arena — eval harness awareness (W6); wont_wire betting
  - **RSS:** LSB NFL stubs; Sharp/Roto skipped; SBC industry OOD
- Phase-1: policy_wired on nfl-betting; paper wont_wire
- Sweeps 2026-09-25 … 2026-09-28 → INGESTED (K177)
- Briefs: CeminiDFS + CeminiParlays `2026-09-28_w03-sat-lock-hub.md`
- Scratch CSV + seat actuals still operator. No auto-enter.

## [2026-09-27] query | NFL DFS field edge and rookie priors

- New concept: @concepts/nfl-dfs-field-edge-priors.md — CPOE and closing speed stay residuals; volume, air yards, goal line, implied total, pace, and outdoor wind set the mean; rookie prior is draft capital plus dominator, breakout age, and career YPRR; CFL stays out
- Brief (gitignored): briefs/2026-09-27_k274-dfs-projection-edge.md
- Linked: stat engine, DIY architecture, weather, parlays, usage, pace, implied totals
- OpenCLI Reddit, X, and YouTube on 2026-09-27. No new formula. No product edit. No clone.


## [2026-09-24] ingest | K176 Week 3 docx trio + inbox

- **Batch K176:** 3 Gemini docx (injury · Thu practice · scheme) + 8 RSS archived
  - **Week 3 Sun main:** IR/scratch table · Thu flip table · scheme themes (fade WAS, TEN@NYG)
  - **RSS:** OOD non-NFL + SBC industry stub; Fliff K175 dupe
- Phase-1: policy_wired on nfl-betting, dfs-injury-and-news-workflow
- Papers: 0 new (2609.18848 dupe)
- Sweep `2026-09-24` → INGESTED (K176)
- Briefs: CeminiDFS + CeminiParlays `2026-09-24_w03-thu-practice-hub.md`
- Fri env next (Collins, Bowers, Jones, Flowers, Dowdle). Scratch CSV still operator.

## [2026-09-23] ingest | K175 PM regulatory + Week 3 lines

- **Batch K175:** 16 inbox stubs archived; sweeps 2026-09-22 and 2026-09-23 closed
  - **PM:** Missouri AG · second 9th Circuit CA tribal appeal · Genius comparison · NFL sportsbook in-game ads · Polymarket EU (SBC)
  - **NFL:** Penix TNF · futures board awareness
  - **Dupes:** K171 LSR archived only
- Phase-1: policy_wired on kalshi, polymarket, crossover, nfl-betting
- Papers: 0 new (2609.18848 dupe)
- Brief: ../CeminiDFS/briefs/2026-09-23_k175-w03-wed-gemini-discipline.md
- Pairs Sep 22 dart-opposing-look hub; no product edit

## [2026-09-22] hub | Week 2 recap lessons

- New concept: @concepts/dfs-dart-opposing-looks.md — dart ceiling method; opposing look by role; no mixture constant; seat actuals before KPI; exposure cap includes lock file
- New meta page: @meta/nfl-gemini-weekday-prompt-addendum.md — standing blocks for Tue injury, Wed dart opposing-look, Thu role confirm, Fri weather by market, Sat parlay caps and no-retune rule
- Updated: hub workflow, weather adjustments, parlay page, Hard Rock page, index
- No product edit. No commit. Commits already shipped: CeminiDFS d084f40, ec0d45f; CeminiParlays e3abb49

## [2026-09-21] ingest | K174 Week 3 injury + inbox close

- **Batch K174:** 8 inbox stubs archived (K171/K173 dupes + OOD) + sweep RSS (Week 3 injuries, EH Ep 33, nflverse releases)
  - **Week 3** Caleb Williams hamstring · Jayden Daniels elbow · Alec Pierce OUT — early lines awareness
  - **EH Ep 33** PM hedging — cross-wiki stub only
  - **nflverse** schedules/stats releases → CeminiDFS refresh brief
- Phase-1: `policy_wired` on nfl-betting, nfl-dfs-data-sources, pm-eh stub
- Papers: 0 new arXiv (2609.18848 / 2609.07617 dupes)
- Sweep `2026-09-21` → INGESTED (K174)
- Skipped: RotoBaller W3 waiver wire (K169 pattern); SBC UK retail; CFB inbox
- Brief: `../CeminiDFS/briefs/2026-09-21_k174-w03-injury-nflverse-refresh.md`
- No pm scp. No auto-enter.

## [2026-09-20] ingest | K173 Week 2 Saturday lock

- **Batch K173:** 1 docx (Sat deltas) + 8 RSS (2 NFL awareness, 3 K171 PM dupes, 2 CFB skip, 1 SBC skip)
  - **docx** Saturday lock — Pittman/Porter OUT; NWS rain/heat; theme freeze
  - **RSS** Texans/Bengals Burrow · 49ers −13 Dolphins — hub-aligned stubs
- Phase-1: `policy_wired` on nfl-betting, free-slate-context
- Hub/gitignored briefs already dispatched Sep 19; wiki source pages added
- Papers: 0 new arXiv
- Sweep `2026-09-19` + `2026-09-20` → INGESTED (K173)
- No pm scp. No auto-enter.

## [2026-09-19] hub | Week 2 Sat lock (Gemini) → DFS + parlays

- Desktop: `NFL Week 2 Saturday Deltas.docx` (sha256 `346aea1a…`)
- Hub: `briefs/2026-w02-slate-hub-sun.md` — Pittman OUT · Porter OUT
- Dispatched: `../CeminiDFS/briefs/2026-09-19_w02-sat-lock-hub.md` · `../CeminiParlays/briefs/2026-09-19_w02-sat-lock-hub.md`
- Scratch CSV + test: Pittman / Porter added (`config/2026-w02-sun-scratch.csv`)
- Held: Tee Higgins IR mixup · Kaelon Black
- Build order: CeminiDFS first, then CeminiParlays. No auto-enter

## [2026-09-19] ops | egress-fi rescue + WC teardown + archive

- **Rescue:** enabled for disk surgery; all `cemini-wc-*` units **masked** on disk; normal boot restored
- **SSH/UFW:** allow `172.58.129.22` + Proton IP; rescue disabled (API: `rescue=false`)
- **RAM:** ~3.4 GiB free post-reboot (OOM from world-cup-bot stopped)
- **Archive:** 17 inbox files → `cemini-egress-fi:/opt/cemini-bulk/research/gambling/`; inbox cleared

## [2026-09-19] prefetch | Week 2 Sat sun early → DFS + parlays

- **Prefetch:** manual `2026-w02-sun-early` (~28h to kick; nflverse + Open-Meteo). Key delta: MIN@CHI wind/rain upgrade; GB@NYJ rain screen.
- **Hub:** `briefs/2026-w02-slate-hub-sun.md` weather table refreshed.
- **Dispatched:** CeminiDFS `2026-09-19_w02-sat-prefetch.md` · CeminiParlays `2026-09-19_w02-sat-prefetch.md` + `examples/2026-w02-sun-environment.csv`
- Sunday T-90 + FanDuel salary CSV still operator. No auto-enter.

## [2026-09-19] ingest | K172 Week 2 env dossier + RSS

- **Batch K172:** 1 docx (Week 2 env/personnel) + 8 RSS inbox files (1 new NFL line, 2 OOD skip, 5 K171 LSR dupes archive-only)
  - **docx** NFL Week 2 Slate Analysis — env card, ITT, stack hygiene (WAS@DAL keep; CIN@HOU/MIA@SF/PIT@NE fade; Jefferson solo)
  - **RSS** Cowboys −4 Commanders — aligns with dossier
  - **EH cross-wiki** Kalshi parlay 60.9% / $2.42B Sat — OSINT K261
- Phase-1: `policy_wired` on nfl-betting, free-slate-context, kalshi
- Briefs: `briefs/2026-09-19_k172-gambling.md`, CeminiDFS `2026-09-19_w02-fri-env-steals-from-analysis.md`
- Hub work (Sep 18 log) stays gitignored — wiki source page added for env dossier
- No pm scp. No auto-enter. No new arXiv (2609.18848 = K171)
- Sweep `2026-09-18` → INGESTED (K172)

## [2026-09-18] hub | Week 2 Fri env (Gemini) → DFS + parlays

- Inbox: `NFL Week 2 Slate Analysis.docx` (NEW, sha256 `7ae5c80b…`) — laptop copy `briefs/deep-research/`; egress scp **failed** (ssh reset). Inbox copy still present. Retry archive later.
- Prompt: `briefs/deep-research/2026-w02-fri-env-prompt.md`
- Hub: `briefs/2026-w02-slate-hub-sun.md` (Sunday main 1 p.m. + 4 p.m. only)
- Dispatched: `../CeminiDFS/briefs/2026-09-18_w02-fri-env-hub.md` · `../CeminiParlays/briefs/2026-09-18_w02-fri-env-hub.md`
- OUT: Collins · Murray (Wentz starts) · Fitzpatrick · Omar Cooper Jr. D: Bowers · Flowers. Q: Tua (Rush starts) · Pittman · McConkey · Porter. Kamara Active split
- Stack: WAS@DAL keep · CIN@HOU fade · Jefferson solo. SoFi semi_open confirmed. Roofs still uncalled
- Sat prompt: `briefs/deep-research/2026-w02-sat-lock-prompt.md`
- No salaries. No prop lines. No auto-enter. No wiki source page. RSS stubs in inbox left untouched

## [2026-09-17] hub | Week 2 Thu practice (Gemini) → DFS + parlays

- Inbox: `NFL Main Slate Practice Report.docx` (NEW, sha256 `85572300…`) → egress-fi `/opt/cemini-bulk/research/gambling/`
- Prompt: `briefs/deep-research/2026-w02-thu-practice-prompt.md`
- Hub: `briefs/2026-w02-slate-hub-sun.md` (Sunday main 1 p.m. + 4 p.m. only)
- Dispatched: `../CeminiDFS/briefs/2026-09-17_w02-thu-practice-hub.md` · `../CeminiParlays/briefs/2026-09-17_w02-thu-practice-hub.md`
- Flips: Collins DNP hamstring · Pittman DNP foot. No flip: Murray LP · Tua DNP · Kamara FP · Bowers / McConkey / Flowers DNP
- Stack: WAS@DAL keep · CIN@HOU wait · MIN wait. Fades unchanged
- Held: Hindustan Times / Times of India / PrizePicks-as-primary · Jacobs / Kaelon Black / Walker KC
- No salaries. No prop lines. No auto-enter. No wiki source page

## [2026-09-17] ingest | K171 FP tie-breaking + PM regulatory RSS

- **Batch K171:** 1 arXiv paper + 8 RSS inbox stubs from `2026-09-17` sweep (7 ingested, 1 MLB skip)
  - **2609.18848** FP tie-breaking in first-price auctions — REFERENCE; uniform ties → limit cycle; zero-payoff ties restore convergence; **`BenHey/FP4FPA` NO-GO** (no license)
  - **RSS:** CT C&D to predictions operators/suppliers; Underdog CEO PM handle; NFL PM partner regulation; Ohio NCPG/Kalshi exit (MA may follow); league harassment-ban push; NJ Aug revenue −25%; 90% loss-deduction cap bill to committee
- LSR body fetch blocked (Cloudflare) — claims tagged `[TENTATIVE]` from titles + stub URLs
- Phase-1: `policy_wired` on poker-hl, kalshi, underdog-fantasy, prediction-markets-crossover, bankroll-management
- Brief: `briefs/2026-09-17_k171-gambling.md` (gitignored)
- Dual-ID: gambling digest K171 — resolve by file + date vs OSINT batches
- No pm scp. No FOSS clone of unlicensed FP4FPA
- Sweep `2026-09-17` → INGESTED (K171)

## [2026-09-16] hub | Week 2 Wed scheme (Gemini) → DFS + parlays

- Inbox: `NFL Week 2 Slate Research.docx` (NEW, sha256 `0623a4f8…`) → egress-fi `/opt/cemini-bulk/research/gambling/`
- Prompt: `briefs/deep-research/2026-w02-wed-scheme-prompt.md`
- Hub: `briefs/2026-w02-slate-hub-sun.md` (Sunday main 1 p.m. + 4 p.m. only)
- Dispatched: `../CeminiDFS/briefs/2026-09-16_w02-wed-scheme-hub.md` · `../CeminiParlays/briefs/2026-09-16_w02-wed-scheme-hub.md`
- Flips: Darnold OUT / Lock starts · Higgins IR confirmed · Lane IR · Kamara FP (split) · Tua DNP · Murray LP
- Stack themes: WAS@DAL · CIN@HOU · MIN+Jefferson after QB. Fades: ATL pass · MIA@SF stacks · PIT@NE
- Held: roof-will-close lock · Table 11 ARI +4.5 · Jacobs / Kaelon Black / Walker KC
- No salaries. No prop lines. No auto-enter. No wiki source page

## [2026-09-15] wiki | SoFi weather Off + shared env contract + FOSS rejects

- SoFi weather adj is **Off** in `concepts/dfs-weather-adjustments.md` (`semi_open`, `weather_exposed=false`, wind zeroed — not a dome); `concepts/nfl-weekly-slate-hub-workflow.md` gains the `environment.csv` header contract (Parlays `--environment`; DFS `export-env` and `--from-ceminidfs` named only); `concepts/dfs-foss-tooling-landscape.md` gains NO-GO rows for dynastyprocess/data + ffanalytics (GPL-3.0) and sarartur/oddsapi + jmoore87jr (NO_LICENSE). No source page, no Python, no flags shipped.

## [2026-09-15] hub | Gemini tool-improve (3 reports) → DFS + parlays

- Inbox: `NFL Pipeline Data Integration.docx` (`7cf54284…`) · `NFL DFS Optimization Architecture Research.docx` (`5ae54522…`) · `CeminiParlays Architecture Research.docx` (`2dc839cf…`) → egress-fi `/opt/cemini-bulk/research/gambling/`
- Extracts: `briefs/deep-research/extracts/`
- Hub: `briefs/2026-09-15_gemini-tool-improve-hub.md` (`do_not_auto_apply`)
- Dispatched: `../CeminiDFS/briefs/2026-09-15_gemini-dfs-improve.md` · `../CeminiParlays/briefs/2026-09-15_gemini-parlays-improve.md`
- Shared env CSV; SoFi stays `semi_open` (not dome); `slate_id` stays `2026-wNN-sun`
- No wiki source page. No Python. No auto-enter. No salaries. No prop lines

## [2026-09-15] hub | Week 2 Tue injury (Gemini) → DFS + parlays

- Inbox: `NFL Week 2 Injury Research.docx` (NEW, sha256 `bb134b31…`) → egress-fi `/opt/cemini-bulk/research/gambling/`
- Prompt: `briefs/deep-research/2026-w02-tue-injury-prompt.md`
- Hub: `briefs/2026-w02-slate-hub-sun.md` (early; injury + nflverse ITT)
- Dispatched: `../CeminiDFS/briefs/2026-09-15_w02-tue-injury-hub.md` · `../CeminiParlays/briefs/2026-09-15_w02-tue-injury-hub.md`
- Scratch: Brown / Pacheco / Tyler Smith / Estime / Penix / Jordan / Lane / Hand. Warn: Darnold / Murray / Tua / Kamara / Bowers / Flowers / McConkey
- Held: Jacobs exempt, Walker KC, Kaelon Black, Higgins/Cooper cites
- No salaries. No prop lines. No auto-enter. No wiki source page

## [2026-09-12] hub | Week 1 Sunday early prefetch → DFS + parlays

- Prefetch: `briefs/slate-prefetch/2026-w01-sun-early.md` (16:05 ET)
- Hub: `briefs/2026-w01-slate-hub-sun.md` (gitignored)
- Dispatched: `../CeminiDFS/briefs/2026-09-12_w01-sun-early-prefetch.md` · `../CeminiParlays/briefs/2026-09-12_w01-sun-early-prefetch.md`
- ITT from nflverse spread_line (negated); SoFi indoor correction; HOU/IND retractable; Tua/Bowers/Pacheco scratch
- No salaries invented. No prop lines invented. No auto-enter. SNF/MNF out

## [2026-09-12] brief | CeminiDFS lessons → pick'em / parlay CLI

- Inbox (gitignored): `briefs/2026-09-12_ceminidfs-lessons-pickem-parlay-cli.md`
- Steal: stages, canonical CSV, operator-submits, copula/PSD, game env (Open-Meteo, roofs, wind/pace/Vegas), injury gate, license/scrape, ID map, report card
- Discard: pydfs, ownership, FD FPPG, BBM extension
- Hard Rock: extend `scripts/daily_edge_card.py`; no auto-bet. Pick'em: new repo (K147), not CeminiDFS
- No scrape. No lounge auto-fill. No repo spawn this note.

## [2026-09-12] brief | CeminiDFS GPP optimizer steal board

- Inbox (gitignored): `briefs/2026-09-12_dfs-optimizer-steal-board.md`
- CeminiDFS shipped stacks/lock/report plus `--no-offense-vs-dst`, `--one-rb-per-team`, `--projection-floor`, `--uniques` on MIT pydfs
- No LICENSE look-only: chanzer0/NFL-DFS-Tools, nukesim/nuke-dfs-hub, draftfast (K138 reject)
- Later MIT/BSD: jnederlo/dfs_optimizers (Picking Winners), drmbeledogu/RobustDFS (50/50)
- No scrape. No auto-enter. No clone of unlicensed source. Operator submits.

## [2026-09-11] ingest | K170 Week 1 papers + PM/NFL RSS + dossier

- **Batch K170:** 3 inbox papers + 1 docx (new sha256) + RSS PM/NFL rows from `2026-09-11` sweep
  - **2609.03660** LUGL / LightGBM — REFERENCE; MIT repos; `ssamot/fil` NO-GO; poker arena brief
  - **2609.06739** profit–bias identity — **ADOPT pattern**; hold-first edge card unchanged
  - **2609.07617** live tennis Trace — REFERENCE; new `@entities/sports/tennis-betting.md`
  - **docx** NFL Week 1 Sunday slate dossier — RLM/GPP/pricing lag; gitignored slate hub brief
  - **RSS** EH K258/K259, LSR ad war, PM injury void asymmetry, Week 1 injuries
- Phase-1: `policy_wired` (vig/FLB, kalshi, nfl-betting, poker-hl); new rule `gambling-k255-k259-phase1-wires.mdc`
- Briefs: `briefs/2026-09-11_k170-gambling.md`, `briefs/2026-09-11_nfl-week1-slate-hub.md`, CeminiDFS GPP steals, poker-arena LUGL shelf
- Dual-ID: gambling digest K170 ≠ OSINT K170 (Jul 15 GitHub revenue-eval)
- No pm scp. No Hard Rock auto-bet. No FOSS clone of unlicensed `fil`
- Sweep `2026-09-11` → INGESTED (K170)

## [2026-08-31] ops | RSS LaunchAgent uses repo runner (K169 follow-on)

- `~/bin/cemini-daily-research-digest-gambling` now prefers `${WIKI_ROOT}/scripts/daily_research_digest_run.py` (RSS on). Frozen `~/.cemini/launchagent/osint/` copy stays paper-only fallback.
- OSINT `sync_federation_digest_bundle.sh` skips `daily_research_digest_run.py` when `scripts/rss_digest.py` is present. Run that sync from OSINT only.
- Agent `com.cemini.daily-research-digest.gambling` is loaded @ 08:19. Next morning job writes RSS rows without a manual local run.

## [2026-08-31] ingest | K169 NFL Week-1 ready (RSS + roster)

- Wired 6 RSS feeds in `scripts/daily_research_config.yaml`: RotoWire NFL, ProFootballRumors, CBS NFL (roster filter), PFF (no CFB), Read Optional, DK Playbook (NFL-only). Loosened PFT include-list. RotoBaller/Sharp ranking mills stay discovery-only.
- Week-0 53-man snapshot: Jacobs Exempt, Parsons/Charbonnet PUP, Tyson IR-R, Nacua Q, Donald snaps TBD. Kickoff Wed 2026-09-09 SEA vs NE.
- First slate hub = gitignored `briefs/2026-08-31_k169-nfl-week1-ready.md` until Sep prefetch. YouTube weekly pick shows skipped (GPP process already on dfs-hero).
- Dual-ID: gambling digest K169 ≠ OSINT K169 (Jul 15 SLM harness steal)
- Phase-1: `policy_wired` (RSS filters). No scrape. No LLM tickets. No pm scp. No Hard Rock auto-bet

## [2026-08-31] ingest | K168 NFL season paper + RSS

- Overnight paper lane **0 new PDFs** (08-19…08-31 LaunchAgent hits were K167 poker/MFG dupes). Local RSS digest run (RotoViz 403).
- **6-month arXiv hunt** (not in 14-day window): 3 REFERENCE papers archived to egress-fi
  - **2604.17194** OO-EPC / FL-GLM odds conversion (soccer 1X2) — keep multiplicative de-vig on the Hard Rock card
  - **2602.19520** Kalshi/PM domain calibration — NFL game-week prices near-calibrated; month-plus futures compressed
  - **2604.27865** KellyBench — frontier LLMs lose money in EPL betting; no Week-1 chatbot tickets
- **RSS:** EH injury/football-volume/9th Circuit via OSINT bodies; Polymarket participation pull (ESPN); LSR 403 titles
- Dual-ID: gambling digest K168 ≠ OSINT K168 (Jul 15 GitHub revenue-eval)
- Phase-1: `wont_wire`. No FOSS clone into prod. No pm scp. No Hard Rock auto-bet
- Sweep `2026-08-31` → INGESTED (K168); `08-19`…`08-30` → INGESTED-empty (paper dupes)

## [2026-08-20] cross-wiki brief | CS2 / Roblox grey cashout analog

- Brief `briefs/2026-08-20_cs2-roblox-grey-cashout.md` from OSINT Gemini DR / GTA 6 ingest. Skins + DevEx machines; not a Kalshi/PM product. **No pm scp.**
- OSINT canon: `@osint-wiki/concepts/grey-market-game-economies.md`.

## [2026-08-20] ingest | K243 EH GOP-underdog comms tail risk

- Wiki source stub `@sources/brief-k243-eh-pm-republican-comms-2026-08-20.md` from OSINT Event Horizon 2026-08-20. Dual-ID: OSINT K243 ≠ ACEM / CCC K243.
- Bumped `@entities/platforms/kalshi.md` + `@concepts/prediction-markets-crossover.md`. **No pm scp.** Awareness only.
- Brief (gitignored): `briefs/2026-08-20_k243-gambling.md`

## [2026-08-19] ingest | K242 EH PM ban onshore · WA geofence day

- Wiki source stub `@sources/brief-k242-eh-pm-ban-onshore-2026-08-19.md` from OSINT Event Horizon 2026-08-19. Dual-ID: OSINT K242 ≠ Trajectory Sentinel / CCC K242.
- Bumped `@entities/platforms/kalshi.md` + `@concepts/prediction-markets-crossover.md`. **No pm scp.** Awareness only.
- Brief (gitignored): `briefs/2026-08-19_k242-eh-pm-ban-onshore.md`

## [2026-08-18] ingest | K167 daily digest

- **Batch K167:** 1 REFERENCE / 0 GO / 0 reject
  - **2608.15258** Self-fictitious-play for Potential Monotone Ergodic Mean-field Games (Bai, Laurière, Ren, Wang) — **REFERENCE** continuous ergodic MFG SFP theory shelf next to K157 FBSDE-FP / K166 FTRL-FP / K124 MAFP; **FOSS none** (GitHub search 0 repos)
- Created paper source + batch + shelf brief; updated opponent-modeling, poker-hl, MAFP, K157 source+brief, K166 source+brief+batch, cadence, index
- K239 wiki source stub filled; K240 NV geofence filed on kalshi.md + kalshi-michigan + wiki brief source; cross-linked @osint-wiki EH 08-14 + 08-17
- Phase-1: `wont_wire` (REFERENCE; no ADOPT-GO runtime). No FOSS clone. Arena `decide()`/HL NO-GO (continuous torus MFG ≠ discrete HU MAFP)
- Poker-arena shelf brief (wiki + OSINT `agents/devfun-poker-arena/briefs/`) — no decide()/HL import; no atto / GuruWatcher / CeminiDFS / TipDrop / prod scp
- Sweep `2026-08-16`/`08-17` → INGESTED-empty; `2026-08-18` → INGESTED (K167)
- Archived 1 PDF to egress-fi; inbox cleared
- Dual-ID: gambling digest K167 = this SFP paper; OSINT K167 = Jul 15 Kalshi-flight brief (resolve by file + date)

## [2026-08-18] ops | RSS LaunchAgent payload stale (paper-only until OSINT reinstall)

- `com.cemini.daily-research-digest.gambling` → `~/bin/cemini-daily-research-digest-gambling` → `~/.cemini/launchagent/osint/daily_research_digest_run.py` has **zero** `rss` matches; local `scripts/daily_research_digest_run.py` does (`rss.enabled: true`). Sweeps 08-15…18 have no RSS section; 08-14 RSS ran from the local script that day.
- Reinstall must come from OSINT after RSS merges into the **canonical OSINT** runner + `PY_BUNDLE`. Until then morning jobs stay paper-only. **Do not** run `sync_federation_digest_bundle.sh` from this repo (would clobber gambling's local RSS runner).

## [2026-08-18] commit | The Odds API entity + env_load fallback pushed (was pending since 08-15)

- Committed `entities/tools/the-odds-api.md`, `scripts/env_load.py` free-tier key fallback, edge-card/ticket-builder deps + tests + related wiki pages. See 08-15 entity entry for content. `.env` untracked (no key values in repo).

## [2026-08-15] entity | The Odds API (the-odds-api.com)

- **Gap** — live ticket builder + edge-card already call the vendor; no tool entity (only ToS notes on `@concepts/nfl-dfs-data-sources.md`)
- **Created** — `entities/tools/the-odds-api.md` — GO official REST; stay free-tier 500 credits/mo
- **Updated** — nfl-dfs-data-sources, pickem-data-sources, daily-edge-card, free-slate-context, line-shopping-and-clv, hard-rock-bet, momentum-odds, web-nfl-dfs-source-legal-posture, index
- **Key** — `THE_ODDS_API_KEY` already on OSINT laptop `.env`; `scripts/env_load.py` falls back there. Do not duplicate into this repo. No paid upgrade; no HR scrape

## [2026-08-15] ingest | Aug briefs catch-up (K222–K231 + K271)

- **Gap** — `briefs/2026-08-04_k222` … `2026-08-11_k231` and `2026-08-12_k271` existed as gitignored briefs; wiki entities never got the retail facts (K225 had a log line only)
- **Created** — `brief-k222-k231-pm-retail-awareness-2026-08.md`, `brief-k271-redagentbench-arena-eval-2026-08-12.md`
- **Updated** — kalshi, polymarket, fanduel (Predicts→Crypto.com), prediction-markets-crossover, kalshi-michigan (Utah SJ), poker-hl (eval hygiene), k125, industry 08-14, index
- **Skipped** — K166 already filed; CeminiDFS briefs are repo implementation plans; arena Aug 13–14 briefs stay private (no decide()/ranks)
- Sweep `2026-08-15-daily.md` → INGESTED-empty (0 papers; RSS section absent on that run)
- No FOSS adopt; no sportsbook auto-wager; no prod Kalshi orders

## [2026-08-15] code | free Open-Meteo + MLB Stats unders context

- Wired `scripts/open_meteo.py`, `scripts/mlb_stats.py`, `scripts/venues.py`, `scripts/slate_context.py`
- `ticket_builder.py --mode unders` prefers weather-lean unders; pitchers/roof on MLB tickets
- No new paid keys. ESPN JSON still NO-GO. Odds API remains free-tier prices only.
- Page: `@concepts/free-slate-context.md`

## [2026-08-15] code | daily Hard Rock edge card (P0)

- Super-audit **architecture** FAIL×5 (3 Cursor premium + 2× Ollama qwen3.5:35b): wiki is librarian, not an edge engine
- Shipped `scripts/odds.py`, `scripts/daily_edge_card.py`, `tests/test_daily_edge_card.py`, `config/hr_lines.example.csv`, `wiki/concepts/daily-edge-card.md`
- Windows lint: `wiki_lint.py` path keys now POSIX + UTF-8 stdout
- Closed broken frontmatter on `diy-nfl-pickem-props-tool-architecture.md`
- **Not** CeminiDFS / K147 / HR scrape / auto-bet

## [2026-08-14] ingest | RSS lane first full ingest (industry + Sharp + RotoViz stub)

- **Inbox** — empty (no PDFs)
- **Ingested** — LSB S12–S14 (CFTC/NY emergency, Colorado SB 26-131, DKeX 40.2 football + COMBOS); Sharp S23 (Taylor/Hubbard rush unders); RotoViz S18–S22 paywall stub (TLaw/ROO free ledes); EH S1 Novig cross-wiki stub
- **Skipped** — LSR S6–S10 (HTTP 403); PFT injury mill; nflverse GitHub tags; SBC vendor PR; RotoBaller sleepers; EH S2–S4 (OSINT already has bodies)
- **Created** — `daily-digest-rss-industry-2026-08-14.md`, `sharp-nfl-rb-prop-unders-2026-08-13.md`, `rotoviz-preseason-paywall-2026-08-14.md`, `substack-rss-event-horizon-2026-08-13-novig-responsible-trading.md`
- **Updated** — kalshi, draftkings, nfl-betting, prediction-markets-crossover, parlay-and-correlated-bets, kalshi-michigan, pickem-legal, pickem architecture/fair-prob, player-usage, dfs-distribution, bbm7-adp, cadence, index
- Sweep `2026-08-14-daily.md` → INGESTED
- No FOSS adopt; no sportsbook auto-wager; no prod Kalshi orders; no archive (URL-only)

## [2026-08-14] research | Daily digest RSS lane (seasonal ingest)

- **Problem** — paper lane dry: sports-betting / DFS / Kelly arXiv queries 0 hits most mornings; Exa news disabled (`exa.news_enabled: false`). Wrong daily diet for W8 NFL / W9 DFS.
- **Added** — `scripts/rss_digest.py` + `rss.feeds` in `daily_research_config.yaml` (15 free RSS/Atom feeds, discovery-only, no inbox HTML dump)
- **Wired** — `daily_research_digest_run.py` sweep section `S1`…; wiki URL dedupe
- **Updated** — `@meta/daily-research-digest-cadence.md`, ROADMAP digest note
- **Not enabled** — Exa news (credits); Action Network / VSiN / BettingPros picks mills; ETR/RotoGrinders/Unabated (404 or paywall stub)
- OSINT Substack poller still owns full Event Horizon / Closing Line / Outlier bodies (`cross_wiki: gambling-wiki`)

## [2026-08-13] research | WNBA cold-streak / last-2:00 live unders

- **Created** — `entities/sports/wnba-betting.md` (5-miss no edge; last-2:00 fair odds by margin; Kalshi inventory; OpenCLI social)
- **Created** — `sources/research-wnba-cold-streak-live-unders-2026-08-13.md`
- **Updated** — `nba-betting`, `kalshi` (WNBA series section), `gambling-bot-architecture` (alert-only row), `pm-live-belief-updating`, `parlay-and-correlated-bets`, `index.md`
- Methods: ESPN PBP 189 games (2026-06-01…08-12); Kalshi public trade-api (no prod login); OpenCLI Reddit/X
- Verdict: do **not** build 5-miss→Q-under bot; paper alert only for blowout last-2:00 if sportsbook lists prop above fair; Kalshi has no last-2:00 contract
- No FOSS adopt; no sportsbook auto-wager; no prod Kalshi orders

## [2026-08-12] ingest | K166 daily digest

- **Batch K166:** 2 REFERENCE / 0 GO / 0 reject
  - **2608.09389** Regret, equilibrium, and learning in games: A guided tour (Mertikopoulos) — **REFERENCE** FTRL/Hedge/FP literacy shelf (next to K163/K157/K152)
  - **2608.09256** Distributed Team Orchestration via Supervisor Networks (DTOA / BR-DTOA) — **REFERENCE** team-FP / MAS shelf + **FOSS NO-GO** (claimed `github.com/zjt-1229/team_game_with_supervisor_network` HTTP 404; user `zjt-1229` public_repos=0)
- Created paper sources + batch + shelf brief; updated opponent-modeling, poker-hl, MAFP, poker-bot-tooling, K152/K157/K163 shelf, team-zero-sum siblings
- Poker arena brief (wiki + OSINT `agents/devfun-poker-arena/briefs/`) — no decide()/HL import; no atto / GuruWatcher / CeminiDFS / TipDrop / prod scp
- Phase-1: `wont_wire` both (REFERENCE / FOSS 404 / no ADOPT-GO runtime)
- Sweep `2026-08-12-daily.md` → INGESTED
- Archived 2 PDFs to egress-fi; inbox cleared

## [2026-08-06] brief | K225 Kalshi 15-min + FanDuel/Crypto.com

- Local brief `briefs/2026-08-06_k225-15min-prediction-markets.md` (gitignored). Source OSINT Event Horizon 2026-08-06 + `@osint-wiki/concepts/prediction-market-short-horizon-velocity.md`.

Append-only chronological log.

## [2026-08-04] ingest | K165 daily digest

- **Batch K165:** 0 GO / 1 reject (bits-per-spike neuroscience Kelly-metaphor false positive)
- Created reject cluster + batch + shelf brief (wiki-only)
- Phase-1: wont_wire (reject-only; no ADOPT/GO)
- No FOSS adopt; no poker / Atto / GuruWatcher / CeminiDFS / TipDrop / prod briefs
- Tightened `kelly-bankroll-arxiv` query (wagering anchors + ANDNOT neural/spike)
- Sweeps `2026-07-31`…`08-02` → INGESTED-empty; `08-03`/`08-04` → INGESTED
- Archived 1 PDF to egress-fi; inbox cleared

## [2026-07-30] ingest | K164 daily digest

- **Batch K164:** 1 CONDITIONAL-GO / 0 reject (CCS-MCCFR correlated chance sampling)
- Created paper source + batch + steals brief; updated opponent-modeling, poker-hl, poker-bot-tooling, rlcard, PED/deal-games OpenSpiel siblings
- Poker arena brief (offline MCCFR/TexasSolver research only) — no FOSS; no atto / TipDrop / CeminiDFS / prod; decide() untouched
- Sweep `2026-07-30-daily.md` → INGESTED
- Archived 1 PDF to egress-fi; inbox cleared

## [2026-07-29] ingest | K163 daily digest

- **Batch K163:** 1 REFERENCE / 0 reject (swap-regret attention / smoothed FP)
- Created paper source + batch + shelf brief; updated opponent-modeling, poker-hl, MAFP, forgetting-factor, K157 FP shelf
- Poker arena brief confirm (OSINT K198 docs already shipped) — no decide()/FOSS/atto/TipDrop/CeminiDFS/prod
- Sweep `2026-07-29-daily.md` → INGESTED
- Archived 1 PDF to egress-fi; inbox cleared

## [2026-07-28] ingest | K162 daily digest

- **Batch K162:** 0 GO / 1 reject (HarnessLLM Rust ownership false positive)
- Created reject cluster + batch + shelf brief (wiki-only)
- No FOSS adopt; no phase-0; no poker / TipDrop / CeminiDFS / prod briefs
- Tightened `cemini-dfs-ownership-paper` arXiv query (require DFS anchors; drop bare `ownership`)
- Sweeps `2026-07-27` → INGESTED-empty; `2026-07-28` → INGESTED
- Archived 1 PDF to egress-fi; inbox cleared

## [2026-07-26] ingest | K161 daily digest

- **Batch K161:** 0 GO / 1 reject (EV charging OR false positive)
- Created reject cluster + batch + shelf brief (wiki-only)
- No FOSS adopt; no poker / TipDrop / CeminiDFS / prod briefs
- Sweeps `2026-07-22`…`25` → INGESTED-empty; `2026-07-26` → INGESTED
- Fixed federated LaunchAgent digest routing `@concepts/…` → `@osint-wiki/…`
- Archived 1 PDF to egress-fi; inbox cleared

## [2026-07-21] ingest | K160 daily digest

- **Batch K160:** 1 GO + 1 reject / 0 CONDITIONAL-GO
- Created WC2026-Agents source + `entities/tools/wc2026-agents.md`; GenAI design reject cluster
- Updated WC betting, FLB, vig, DraftKings, gambling-bot-architecture, custom-agent-methodology, poker-hl-analyst-loop
- Briefs: wiki + OSINT arena three-axis eval + CCC prod forecast-agent eval
- Local adopt: `raw-sources/foss-evals/FIFA2026LLM/` (~3.5MB; MIT+CC-BY)
- No David/TipDrop (no image-gen); no CeminiDFS (soccer)
- Sweep `2026-07-21-daily.md` → INGESTED; `2026-07-20-daily.md` empty-inbox → INGESTED-empty; archived 2 PDFs to egress-fi

## [2026-07-18] ingest | K159 daily digest

- **Batch K159:** 1 CONDITIONAL-GO + 1 REFERENCE / 0 reject
- Created Aleena source + `entities/tools/aleena.md`; Memory Scarcity REFERENCE source
- Updated `custom-agent-methodology`, `poker-hl-analyst-loop`
- Briefs: wiki + OSINT arena decision-continuity + CCC Aleena prod + CCC memory-scarcity REFERENCE
- Local adopt: `raw-sources/foss-evals/Aleena/` (~1.5MB; LICENSE TBD) on gambling-wiki + CCC
- No David/TipDrop (no image-gen path); no CeminiDFS
- Sweep `2026-07-18-daily.md` → INGESTED; routing link fix; archived 2 PDFs to egress-fi

## [2026-07-17] ingest | K158 daily digest

- **Batch K158:** 1 CONDITIONAL-GO / 0 reject
- Created play-adequacy CWM source + `entities/tools/code-world-models.md`
- Updated `poker-hl-analyst-loop`, `custom-agent-methodology`, `opponent-modeling-imperfect-info`, `rlcard`
- Briefs: wiki + OSINT arena play-adequacy gate + CCC prod eval
- Local adopt: `raw-sources/foss-evals/code-world-models/` (~4.8MB; LICENSE TBD)
- Sweep `2026-07-17-daily.md` → INGESTED; archived 1 PDF to egress-fi

## [2026-07-16] ingest | K157 daily digest

- **Batch K157:** 1 REFERENCE / 0 reject
- Created FBSDE fictitious-play convergence source (2607.08861)
- Updated MAFP source backlink + `opponent-modeling-imperfect-info`
- Briefs: wiki shelf + OSINT arena shelf (no prod/David/FOSS)
- Sweep `2026-07-16-daily.md` → INGESTED; archived 1 PDF to egress-fi

## [2026-07-15] ingest | K156 daily digest

- **Batch K156:** 1 CONDITIONAL-GO / 0 reject
- Created AgentTexasPoker source + `entities/tools/agent-texas-poker.md`
- Updated `poker-hl-analyst-loop`, `opponent-modeling-imperfect-info`
- Briefs: wiki + OSINT arena risk-spectrum + CCC prod LLM risk audit
- Local adopt: `raw-sources/foss-evals/AgentTexasPoker/` (~688KB; LICENSE TBD)
- Sweep `2026-07-15-daily.md` → INGESTED; archived 1 PDF to egress-fi

## [2026-07-14] ingest | K155 daily digest

- **Batch K155:** 1 CONDITIONAL-GO + 1 reject
- Created IdeaGene source + `entities/tools/ideagene-bench.md`
- Reject: Contravariance NeuroAI (08561)
- Updated `custom-agent-methodology`, `poker-hl-analyst-loop`
- Briefs: wiki `briefs/2026-07-14_k155-...` + OSINT arena patch-lineage + CCC prod lineage-eval
- Local adopt: `raw-sources/foss-evals/IdeasHaveGenomes/` (~26MB; LICENSE TBD) on gambling-wiki + CCC
- Sweep `2026-07-14-daily.md` → INGESTED; archived 2 PDFs to egress-fi

## [2026-07-07] ingest | K149 — daily digest batch (policy SSL + ADVENT poker ILP)

- **New** — `sources/arxiv-2607.01498-policy-representation-ssl-poker-2026-07-07.md` (CONDITIONAL-GO — ssl-project no LICENSE)
- **New** — `sources/arxiv-2607.01585-advent-ilp-poker-predicate-invention-2026-07-07.md` (REFERENCE)
- **New** — `sources/daily-digest-batch-k149-2026-07-07.md` (2 REFERENCE / 0 reject)
- **New** — `sources/brief-k149-policy-ssl-advent-poker-steals-2026-07-07.md` + OSINT arena brief
- **Filled** — Event Horizon NC PM budget stub; ep23 Spotify routing; Klement Jul 7 cross-wiki tags
- **Updated** — `opponent-modeling-imperfect-info.md`, `prediction-markets-crossover.md`
- **Archive** — 2 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-07-07-daily.md` INGESTED

## [2026-07-06] ingest | K148 — daily digest batch (agent substrate, PM hybrid, SD journal)

- **New** — 7 source pages (Ganzfried QP, SD e-process, KARLA, vuln cognitive, steerability, framework health, PM hybrid)
- **New** — `sources/daily-digest-batch-k148-2026-07-06.md` (7 REFERENCE / 1 reject)
- **New** — `sources/daily-digest-reject-cluster-k148-2026-07-06.md` (26904 video false positive)
- **New** — `sources/brief-k148-agent-framework-pm-betting-steals-2026-07-06.md` + 3 operator briefs (arena + 2 wiki)
- **Updated** — `custom-agent-methodology.md`, `gambling-bot-architecture.md`, `poker-hl-analyst-loop.md`, `opponent-modeling-imperfect-info.md`, `bankroll-management.md`, `polymarket.md`, Ganzfried backlink
- **Archive** — 8 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-07-06-daily.md` INGESTED

## [2026-07-05] install | NFL slate prefetch LaunchAgent (in-season, idle until Sep)

- **Installed** — `com.cemini.nfl-slate-prefetch.gambling` (hourly :05; writes stubs only in T-30/T-20 pass windows)

## [2026-07-05] ingest | Offseason week 27 hub + weekly LaunchAgent

- **Installed** — `com.cemini.nfl-offseason-weekly.gambling` (Sundays 09:15)
- **New** — `scripts/nfl_offseason_weekly_run.py`, config, `install_nfl_offseason_weekly.sh`
- **New** — `concepts/nfl-offseason-research-cadence.md`, `meta/nfl-offseason-weekly-cadence.md`
- **New** — `sources/web-bleacher-report-key-injuries-2026-07-01.md` (R40 deep-read)
- **New** — `sources/web-offseason-hub-w27-synthesis-2026-07-05.md`
- **Hub** — `briefs/offseason/2026-offseason-w27-hub.md` (gitignored)
- **Updated** — `bbm7-adp-delta-tracker.md` (Terrance Ferguson riser w27)

## [2026-07-05] decision | K147 primary platform — Underdog MVP, PrizePicks Phase-2

- **Operator** — start Underdog Pick'em (BBM7 account already active); add PrizePicks payout profile later
- **Updated** — `concepts/diy-nfl-pickem-props-tool-architecture.md`, `pickem-operator-workflow.md`, `pickem-pipeline-integration-spec.md`, `ROADMAP.md` W10
- **Next** — in-app geo check → spawn `CeminiPick` repo with `underdog.json` payout profile first

## [2026-07-05] research | K147 master plan + layer pages (14 workstreams)

- **New** — `sources/research-diy-pickem-props-master-plan-2026-07-05.md` (14 workstreams · 14 subagents · 4 waves)
- **New** — `concepts/pickem-payout-and-breakeven.md`, `pickem-fair-probability.md`, `pickem-slip-ev-and-correlation.md`, `pickem-stat-type-mapping.md`, `pickem-data-sources.md`, `pickem-legal-and-tos-posture.md`, `pickem-backtesting-framework.md`, `pickem-operator-workflow.md`, `pickem-pipeline-integration-spec.md`
- **Updated** — `concepts/diy-nfl-pickem-props-tool-architecture.md` (stub → **draft**; Phase-0 ~85%)
- **Updated** — `entities/platforms/prizepicks.md` (stub → **validated**, SA-01), `underdog-pickem.md` (stub → **draft**, SA-02)
- **Updated** — `concepts/parlay-and-correlated-bets.md` (DFS pick'em lounges section)
- **Routing** — `scripts/active_project_brief_targets.yaml`, `scripts/daily_research_config.yaml` (K147 pick'em lane)
- **Gate** — repo spawn blocked until primary platform chosen + operator geo verified

## [2026-07-05] research | W-PLATFORM-PP (SA-01) — PrizePicks Phase-0

- **Updated** — `entities/platforms/underdog-pickem.md` (stub → **draft**): payout tables vs PrizePicks, NFL stat menu, Flex/Rescue/correlation, ToS ix/x, manual workflow
- **Updated** — `entities/sports/nfl-betting.md` (bidirectional links), `concepts/diy-nfl-pickem-props-tool-architecture.md` (platform matrix row)
- **Rejected** — `aidanhall21/underdog-fantasy-pickem-scraper`, `fantasydatapros/underdog` (no LICENSE)

## [2026-07-05] deep-read | W-PAID-PICKLABS (SA-03) — FantasyLabs PickLabs launch

- **Updated** — `sources/fantasylabs-picklabs-launch-2026-07-05.md` (stub → **validated**, `read_status: deep-read`)
- **Updated** — `entities/tools/fantasylabs-dfs.md` (PickLabs All-Access gating, UI-only export)
- **Updated** — `concepts/diy-nfl-pickem-props-tool-architecture.md` (platform matrix, R20 done, economics checkbox)
- **Finding** — PickLabs bundled in All-Access; win prob + edge % vs consensus; no CSV/API; hybrid benchmark for K147 DIY

## [2026-07-05] stub | K147 — NFL pick'em / props tool research hub

- **New** — `concepts/diy-nfl-pickem-props-tool-architecture.md` (stub — Phase-0 checklist, reuse map from CeminiDFS, no repo yet)
- **New** — `sources/fantasylabs-picklabs-launch-2026-07-05.md` (R20 from 07-05 sweep)
- **New** — `entities/platforms/prizepicks.md`, `entities/platforms/underdog-pickem.md` (platform stubs)
- **Routed from** — CeminiDFS `briefs/2026-07-05_research-triage-plan.md` (PickLabs no-action → wiki)

## [2026-07-05] ingest | Newsletter RSS cross-wiki — Event Horizon / Klement synthesis

- **Concepts (3)** — `kalshi-spotify-oracle-manipulation-2026-07.md`, `kalshi-michigan-sports-injunction-2026-06.md`, `pm-whale-conviction-bias-2026-07.md`
- **Updated** — `kalshi.md`, `prediction-markets-crossover.md`; EH sources deep-read + Location pointers
- **Archive** — OSINT inbox newsletter/macro-charts RSS → `cemini-egress-fi:/opt/cemini-bulk/research/osint/`
- **Cross-wiki** — routed stubs from 2026-07-05 batch (`@osint-wiki` provenance)

## [2026-07-03] ingest | K137 — daily digest batch (SWE-INTERACT + RLVR NFL calibration)

- **New** — `sources/arxiv-2606.30573-swe-interact-user-driven-coding-agents-2026-07-03.md` (CONDITIONAL-GO — Apache-2.0 SWE-Interact)
- **New** — `sources/arxiv-2607.00164-verifiable-rewards-calibrated-forecasting-2026-07-03.md` (REFERENCE)
- **New** — `sources/daily-digest-batch-k137-2026-07-03.md` (2 REFERENCE / 1 reject)
- **New** — `sources/daily-digest-reject-cluster-k137-2026-07-03.md` (30105 NN verification false positive)
- **New** — `sources/brief-k137-swe-interact-rlvr-nfl-steals-2026-07-03.md` + operator + OSINT arena brief
- **Updated** — `custom-agent-methodology.md`, `poker-hl-analyst-loop.md`, `nfl-betting.md`, `line-shopping-and-clv.md`
- **Archive** — 3 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-07-03-daily.md` INGESTED

## [2026-07-02] ingest | K136 — daily digest batch (Tool-RL structural collapse)

- **New** — `sources/arxiv-2606.26027-tool-rl-collapse-supervisory-signals-2026-07-02.md` (CONDITIONAL-GO — MIT Tool-RL-Box)
- **New** — `sources/daily-digest-batch-k136-2026-07-02.md` (1 REFERENCE / 0 reject)
- **New** — `sources/brief-k136-tool-rl-collapse-steals-2026-07-02.md` + operator + OSINT arena brief
- **Updated** — `custom-agent-methodology.md`, `poker-hl-analyst-loop.md`, `gambling-bot-architecture.md`, ToolBench-X backlink
- **Archive** — 1 PDF → egress-fi; inbox cleared
- **Sweep** — `2026-07-02-daily.md` INGESTED

## [2026-07-01] ingest | K135 — daily digest batch (PM settlement + Kalshi macro beliefs)

- **New** — `sources/arxiv-2606.31675-settlement-manipulation-prediction-markets-2026-07-01.md` (REFERENCE)
- **New** — `sources/arxiv-2606.30040-kalshi-macro-belief-distributions-2026-07-01.md` (REFERENCE)
- **New** — `sources/daily-digest-batch-k135-2026-07-01.md` (2 REFERENCE / 0 reject)
- **New** — `sources/brief-k135-pm-settlement-macro-beliefs-steals-2026-07-01.md` + operator brief
- **Updated** — `polymarket.md`, `kalshi.md`, `prediction-markets-crossover.md`, Kalshi live-belief backlink
- **Archive** — 2 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-07-01-daily.md` INGESTED

## [2026-06-30] ingest | K134 — daily digest batch (Ganzfried PED + deal-games)

- **New** — `sources/arxiv-2606.29169-ganzfried-ped-nash-imperfect-info-2026-06-30.md` (REFERENCE)
- **New** — `sources/arxiv-2606.29457-takeover-auction-diligence-games-2026-06-30.md` (CONDITIONAL-GO — MIT deal-games)
- **New** — `sources/daily-digest-batch-k134-2026-06-30.md` (2 REFERENCE / 0 reject)
- **New** — `sources/brief-k134-ganzfried-ped-deal-games-steals-2026-06-30.md` + operator + OSINT arena brief
- **Updated** — `opponent-modeling-imperfect-info.md`, `poker-hl-analyst-loop.md`, Ganzfried VBT backlink; index brief stubs k133+k134
- **Archive** — 2 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-30-daily.md` INGESTED

## [2026-06-29] ingest | K133 — daily digest batch (RQGM co-evolving evaluators)

- **New** — `sources/arxiv-2606.26294-red-queen-godel-machine-2026-06-29.md` (CONDITIONAL-GO — paper-only)
- **New** — `sources/daily-digest-reject-cluster-k133-2026-06-29.md` (2 rejects: 2606.22922 algebra, 2606.26397 MOMDP)
- **New** — `sources/brief-k133-rqgm-evaluator-steals-2026-06-29.md` + operator + OSINT arena brief
- **Updated** — `poker-hl-analyst-loop.md`, `custom-agent-methodology.md`, `gambling-bot-architecture.md`, Fara source backlink
- **Archive** — 3 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-29-daily.md` INGESTED

## [2026-06-27] ingest | K132 — daily digest batch (Fara-1.5 CUA envs)

- **New** — `sources/arxiv-2606.20785-fara-computer-use-agents-2026-06-27.md` (CONDITIONAL-GO — MIT microsoft/fara)
- **New** — `sources/daily-digest-reject-cluster-k132-2026-06-27.md` (1 reject: FDN 2606.25201)
- **New** — `sources/brief-k132-fara-agent-env-steals-2026-06-27.md` + operator + OSINT arena brief
- **Updated** — `poker-hl-analyst-loop.md`, `custom-agent-methodology.md`, sandbox guide
- **Archive** — 2 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-27-daily.md` INGESTED

## [2026-06-26] ingest | K131 — daily digest batch (ToolBench-X + Ganzfried VBT)

- **New** — `sources/arxiv-2606.25819-toolbench-x-tool-unreliability-2026-06-26.md` (REFERENCE — arena-tool hazard taxonomy)
- **New** — `sources/arxiv-2606.25997-ganzfried-vbt-nash-imperfect-info-2026-06-26.md` (REFERENCE — exact multiplayer NE)
- **New** — `sources/daily-digest-reject-cluster-k131-2026-06-26.md` (1 reject: ITS 2606.23015)
- **New** — `sources/brief-k131-toolbench-ganzfried-steals-2026-06-26.md` + operator + OSINT arena brief
- **Updated** — `poker-hl-analyst-loop.md`, `opponent-modeling-imperfect-info.md`, `custom-agent-methodology.md`, sandbox guide
- **Archive** — 3 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-26-daily.md` INGESTED

## [2026-06-26] wiki | dev.fun Sandbox Researcher Guide (official docs)

- **New** — `sources/devfun-sandbox-researcher-guide-2026-06-26.md` — arena-tool MCP, bundle layout, PvP/PvE scoring, $15K pool, submit rules
- **Updated** — `devfun-poker-arena.md`, `heads-up-arena-strategy.md`, `devfun-poker-arena-starter-kit.md`, Discord bundle source, K123 checklist

## [2026-06-26] wiki | Brief audit — fill missing source stubs

- **New** — `brief-k130-rlcard-offline-baseline-adopt-2026-06-26.md` (K130 Adopt)
- **New** — `brief-k122-poker-researcher-track-plan-2026-06-19.md`
- **New** — `brief-k128b-bbm7-challenge-register` + `challenges-and-solutions` stubs
- **New** — `research-nfl-dfs-id-mapping-2026-06-20.md`, `research-nfl-historical-odds-2026-06-20.md`
- **Updated** — `rlcard.md` (K130 Phase-0 refresh ADOPT), poker-bot-tooling, CeminiDFS/BBM cross-links

## [2026-06-25] ingest | K129 — daily digest batch (CELEUS eval + Tmax)

- **New** — `sources/arxiv-2606.20820-celeus-llm-eval-eprocesses-2026-06-25.md` (REFERENCE — anytime-valid LLM eval CIs)
- **New** — `sources/arxiv-2606.23321-tmax-terminal-agents-2026-06-25.md` (CONDITIONAL-GO — Apache-2.0 terminal agent recipe)
- **New** — `sources/daily-digest-reject-cluster-k129-2026-06-25.md` (6 rejects)
- **New** — `sources/brief-k129-celeus-tmax-eval-steals-2026-06-25.md` + operator + OSINT arena brief
- **Updated** — `poker-hl-analyst-loop.md`, `brief-k125`, `dfs-backtesting-framework.md`
- **Archive** — 8 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-25-daily.md` INGESTED

## [2026-06-25] wiki | K128 — BBM7 Draft Copilot hub + Underdog mechanics

- **New** — `sources/brief-k128-bbm7-draft-copilot-hub-2026-06-24.md` (links master plan, challenge register, CeminiDFS impl)
- **Updated** — `entities/platforms/underdog-fantasy.md` (draft room UI, ToS, CSV, overlay integration)
- **Updated** — `bbm7-portfolio-construction.md`, `ceminidfs.md`, `ROADMAP.md` W7 phases

## [2026-06-24] ingest | K127 — daily digest batch (EMAgnet + IRumAI + SETE)

- **New** — `sources/arxiv-2606.23995-emagnet-selfplay-regularization-2026-06-24.md` (REFERENCE — parameter EMA self-play magnet)
- **New** — `sources/arxiv-2606.21975-irumai-indian-rummy-rl-2026-06-24.md` (REFERENCE — Indian Rummy RL benchmark)
- **New** — `sources/arxiv-2606.20960-equilibrium-internal-transfers-2026-06-24.md` (REFERENCE — SETE transfer equilibria)
- **New** — `sources/daily-digest-reject-cluster-k127-2026-06-24.md` (15 rejects incl. line-planning / DeFi AMM false positives)
- **New** — `sources/brief-k127-emagnet-irumai-selfplay-steals-2026-06-24.md` + operator + OSINT arena brief
- **New** — `entities/games/indian-rummy.md`
- **Updated** — `poker-hl-analyst-loop.md`, `heads-up-arena-strategy.md`, `opponent-modeling-imperfect-info.md`, `poker-bot-tooling.md`, GARIP cross-link
- **Archive** — 18 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-24-daily.md` INGESTED

## [2026-06-23] ingest | K126 — daily digest batch (GARIP selfplay + PM forecast eval)

- **New** — `sources/arxiv-2606.22688-garip-last-iterate-selfplay-2026-06-23.md` (REFERENCE — running-average self-play anchor)
- **New** — `sources/arxiv-2606.21013-agentic-time-machine-forecasting-2026-06-23.md` (REFERENCE — FutureX/Polymarket eval sandbox)
- **New** — `sources/daily-digest-reject-cluster-k126-2026-06-23.md` (predictability privacy REJECT)
- **New** — `sources/brief-k126-garip-selfplay-pm-forecast-steals-2026-06-23.md` + operator brief
- **Updated** — `poker-hl-analyst-loop.md`, `heads-up-arena-strategy.md`, MAFP, Polymarket, cemini agent cross-links
- **Archive** — 3 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-23-daily.md` INGESTED

## [2026-06-22] cross-wiki | K126 OSINT — ClarusC64 NFL coherence-risk backlink

- **Updated** — `concepts/diy-nfl-dfs-model-architecture.md` — bidirectional link to `@osint-wiki/concepts/nfl-coherence-risk-features.md` (CeminiDFS stage-2 feature extensions)

## [2026-06-22] ingest | K125 — daily digest batch (distribution shift eval)

- **New** — `sources/arxiv-2606.14506-distribution-shift-model-eval-2026-06-22.md` (REFERENCE — eval under shift/selective labels)
- **New** — `sources/daily-digest-reject-cluster-k125-2026-06-22.md` (DRFLOW + DP submodular REJECT)
- **New** — `sources/brief-k125-eval-gate-discipline-2026-06-22.md` + operator brief (bundle + eval gates)
- **Updated** — `poker-hl-analyst-loop.md`, `dfs-backtesting-framework.md`, Discord bundle cross-links
- **Archive** — 3 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-22-daily.md` INGESTED

## [2026-06-20] ingest | K123 Discord — researcher sandbox bundle submission

- **New** — `sources/devfun-researcher-sandbox-bundle-discord-2026-06-20.md` (+ OSINT cross-wiki stub)
- **Updated** — `entities/platforms/devfun-poker-arena.md`, `sources/brief-k123-researcher-jun21-checklist-2026-06-20.md`, `concepts/heads-up-arena-strategy.md`, `entities/bots/cemini-devfun-poker-agent.md`

## [2026-06-20] research | K125 cross-wiki sweep (all sibling wikis)

- **New** — `sources/cross-wiki-k125-diy-dfs-sweep-2026-06-20.md` (OSINT weather API matrix, CCC orchestration, gambling underlinks)
- **Updated** — `concepts/dfs-weather-adjustments.md` (Open-Meteo + NWS + Visual Crossing + Wethr stack; bias_correction RETRACTED)
- **Updated** — `diy-nfl-dfs-model-architecture.md`, `nfl-dfs-data-sources.md`, `dfs-model-orchestration.md`
- **Wired** — `line-shopping-and-clv`, `kelly-criterion-betting`, `bankroll-management`, `nfl-betting`, `momentum-odds` → K125 hub
- **Finding** — @osint-wiki is primary for free weather APIs; Visual Crossing backtest-only (interpolation caveat); no cross-wiki nflverse/DFS ownership coverage

## [2026-06-20] research | K125 — DIY NFL DFS projection model (38 subagents)

- **Plan** — `sources/research-diy-dfs-model-master-plan-2026-06-20.md` (Opus 4.8: 18 workstreams)
- **Keystone** — `concepts/diy-nfl-dfs-model-architecture.md` + 15 layer concept pages
- **Updated** — `dfs-paid-tool-methodologies.md`, `nfl-dfs-data-sources.md`, `dfs-strategy-overview.md`, `ROADMAP.md` W8/K125
- **Verdicts** — nflreadpy GO; stat-first v1 + hybrid v2; Stokastic/Labs benchmark CSV; chanzer0 ideas-only

## [2026-06-20] research | W-CORR NFL DFS scoring correlations + stack rules

- **New** — `concepts/dfs-correlation-stacking.md` (correlation cheat table, Gaussian-copula/Cholesky method, pydfs defaults)
- **New** — `sources/web-nfl-dfs-correlation-stacking-2026-06-20.md` (4for4/PFF/pydfs docs synthesis)
- **Updated** — `concepts/diy-nfl-dfs-model-architecture.md` (W-CORR layer now drafted)
- **Updated** — `concepts/dfs-strategy-overview.md`, `entities/tools/pydfs-lineup-optimizer.md`, `index.md`
- **Finding** — QB-WR1 remains the core positive pair; bring-backs are supported by opposing passing-game lift; `RB + own DST` is mild positive rather than a negative-correlation ban

## [2026-06-20] research | W-LEGAL NFL DFS source ToS posture

- **New** — `concepts/nfl-dfs-data-sources.md` (W-DATA/W-LEGAL matrix: scrape posture, rate norms, cache policy, GO/CONDITIONAL/NO-GO)
- **New** — `sources/web-nfl-dfs-source-legal-posture-2026-06-20.md` (official terms scan: nflverse, The Odds API, FanDuel, DraftKings, ESPN, Open-Meteo, ownership vendors)
- **Updated** — `index.md` (K125 DIY DFS concept/source rows)
- **Finding** — primary automation lane = nflverse + The Odds API + Open-Meteo; manual-only lane = FanDuel/DraftKings files; red-flag lane = ESPN undocumented endpoints + scraped ownership archives

## [2026-06-20] tools | W8 DFS optimizer Phase-0 + FanDuel slate pipeline

- **New** — `entities/tools/stokastic-dfs.md`, `entities/tools/fantasylabs-dfs.md` (CONDITIONAL-GO paid tools)
- **Updated** — `pydfs-lineup-optimizer.md` — MIT license confirmed; GO verdict; CSV→150 lineup path
- **Scripts** — `scripts/fanduel_slate_optimize.py`, `scripts/normalize_dfs_projection_csv.py`
- **Skill** — `.cursor/skills/nfl-fanduel-slate-prep/SKILL.md`
- **ROADMAP** — D3 closed (Stokastic primary + pydfs FOSS)

## [2026-06-20] ingest | K124 — W8 NFL tier-2 sweep (Exa + Brave + web)

- **Sweep** — `sweeps/2026-06-20-tier2-w8-nfl.md` (Tier 2 targeted W8)
- **New sources** — Tech Insider NFL strategy, SBR Hard Rock Phase-0, DFS Hero NFL GPP
- **Updated** — `nfl-betting.md`, `hard-rock-bet.md`, `fanduel.md`, `dfs-strategy-overview.md`, `parlay-and-correlated-bets.md`
- **ROADMAP** — W8 Phase-0 + NFL book + FanDuel DFS steps checked

## [2026-06-20] config | W8 NFL season prep + dual-target digest

- **ROADMAP** — W8 NFL 2026 season prep workstream; W6 poker + W8 NFL co-primary in digest
- **Config** — `daily_research_config.yaml`: 5 NFL news clusters, `poker-hu-exploit` cluster, restored full poker `active_topics`, combined social pass
- **New** — `entities/platforms/hard-rock-bet.md` (operator primary NFL book stub)
- **Updated** — `nfl-betting.md`, `sharp-vs-soft-books.md`, `sports-betting-fundamentals.md`, `daily-research-digest-cadence.md`

## [2026-06-21] ingest | K124 — daily digest batch (MAFP + StreamMemBench)

- **New** — `sources/arxiv-2606.19308-mafp-multi-agent-fictitious-play-2026-06-21.md` (REFERENCE — fictitious play steals)
- **New** — `sources/arxiv-2606.14571-streammembench-agent-memory-2026-06-21.md` (REFERENCE — F6 memory eval rubric)
- **New** — `sources/daily-digest-reject-cluster-k124-2026-06-21.md` (2606.20510 security REJECT)
- **New** — `sources/brief-k124-mafp-memory-poker-steals-2026-06-21.md` + operator brief
- **Updated** — `opponent-modeling-imperfect-info.md`, `custom-agent-methodology.md`, `poker-hl-analyst-loop.md`, K122 landscape
- **Archive** — 3 PDFs → egress-fi; inbox cleared
- **Sweep** — `2026-06-21-daily.md` INGESTED

## [2026-06-20] ingest | K123 — daily digest batch + researcher Jun 21 checklist

- **New** — `sources/arxiv-2606.16139-team-zero-sum-games-complexity-2026-06-20.md` (REFERENCE — PPAD team zero-sum)
- **New** — `sources/arxiv-2606.17682-trainee-to-trainer-llm-env-engineer-2026-06-20.md` (REFERENCE — LLM env engineer / HL loop)
- **New** — `sources/daily-digest-reject-cluster-k123-2026-06-20.md` (2606.15501 primal-dual REJECT)
- **New** — `sources/brief-k123-researcher-jun21-checklist-2026-06-20.md` + operator brief
- **Updated** — `custom-agent-methodology.md`, `opponent-modeling-imperfect-info.md`, `poker-hl-analyst-loop.md`, agent/platform entities, `ROADMAP.md` W6
- **Archive** — 3 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/gambling/`; inbox cleared
- **Sweep** — `2026-06-20-daily.md` marked INGESTED

## [2026-06-19] research | K122 — poker researcher track research plan

- **New** — `concepts/heads-up-arena-strategy.md`, `concepts/poker-axis-eval-literacy.md`, `sources/research-k122-poker-paper-landscape-2026-06-19.md`
- **Updated** — `entities/tools/devfun-poker-arena-starter-kit.md` (devfun-org primary repo)
- **Updated** — `entities/platforms/devfun-poker-arena.md`, `entities/bots/cemini-devfun-poker-agent.md`, cross-links
- **Brief** — `briefs/2026-06-19_k122-poker-researcher-track-research-plan.md` (6-lane synthesis)

## [2026-06-19] research | Pro villain profiles — Dwan + Jungleman (finale prep)

- **New** — `sources/web-pro-villain-profiles-dwan-cates-2026-06-19.md` (web + Durrrr Challenge synthesis)
- **Updated** — `entities/people/tom-dwan.md`, `entities/people/daniel-cates-jungleman.md` (validated, deep style + bot knobs)
- **Updated** — `concepts/opponent-modeling-imperfect-info.md`, `entities/bots/cemini-devfun-poker-agent.md`

## [2026-06-19] ingest | K121 — dev.fun researcher track invite email

- **New** — `sources/devfun-poker-researcher-track-email-2026-06-19.md` (HU sandbox, TrueSkill, Jun 21/25 timeline)
- **New** — `entities/people/daniel-cates-jungleman.md` (Jungleman stub)
- **Updated** — `entities/platforms/devfun-poker-arena.md` (researcher track ladder, game modes)
- **Updated** — `entities/people/tom-dwan.md`, `entities/bots/cemini-devfun-poker-agent.md`, `ROADMAP.md` W6

## [2026-06-19] ingest | K120 — Agents All the Way Down + brief close-out

- **New** — `sources/arxiv-2606.11869-agents-all-the-way-down-2026-06-19.md` (arXiv 2606.11869)
- **New** — `concepts/custom-agent-methodology.md` (P1–P5, CLI-over-MCP, HL loop mapping)
- **New** — `sources/brief-k107-poker-open-spot-audit-2026-06-09.md` (K107 cross-wiki brief source)
- **New** — `sources/daily-digest-reject-cluster-k116-2026-06-17.md` (6-paper reject cluster)
- **Updated** — `gambling-bot-architecture.md`, `poker-hl-analyst-loop.md`, `cemini-devfun-poker-agent.md`, `devfun-poker-arena-phase0-2026-06-01.md`, `brief-k118-*.md`
- **Archive** — PDF → `raw-sources/`; inbox cleared
- **Sweep** — `2026-06-19-daily.md` marked INGESTED

## [2026-06-18] ingest | Fantasy Six Pack — 2026 Best Ball New Meta

- **New** — `sources/fantasysixpack-bbm-new-meta-2026-06-08.md`
- **Updated** — `best-ball-strategy.md`, `bbm7-adp-delta-tracker.md`, sweep R11 (2026-06-09/10)

## [2026-06-18] update | BBM3/BBM5/BBM6 winner roster gaps filled

- **Updated** — `concepts/best-ball-mania-winners.md` — full 18-pick BBM3 (Kerrane, seat 7) + BBM5 (LGREWE50, seat 4) + BBM6 corrections (Pollard, Burden, Stevenson, Corum)
- **Sources** — ETR Manifesto, bestballteambuilder, Fantasy Alarm (BBMV CLV table)

## [2026-06-18] brief | BBM7 portfolio prep — ADP tracker + W15–17 + 150-entry matrix

- **New** — `concepts/bbm7-adp-delta-tracker.md` (TE R11–13, QB R8–10, rookie CLV)
- **New** — `concepts/bbm7-playoff-week-construction.md` (bye calendar, W17 stacks)
- **New** — `concepts/bbm7-portfolio-construction.md` (150 entries × timing × archetype)
- **Brief** — `briefs/2026-06-18_bbm7-portfolio-brief.md` (operator handoff)
- **Updated** — `best-ball-strategy.md`, `index.md`, W7 ROADMAP

## [2026-06-18] ingest | BBM7 guides — 4for4 series + Fantasy Guru stub

- **New** — `sources/4for4-bbm7-guide-series-2026-06-18.md` (7 free articles deep-read; ultimate guide paywalled)
- **New** — `sources/fantasy-guru-bbm-tactics-2026-06-08.md` (paywall stub)
- **Updated** — `concepts/best-ball-strategy.md` (BBM7 2026 positional playbook, advance vs winner tension)
- **Updated** — `concepts/best-ball-draft-timing.md` (4for4 preseason volume cross-ref)
- **Sweep** — R12 4for4 + R13 Fantasy Guru marked ingested in `2026-06-18-daily.md`

## [2026-06-18] ingest | BBM7 draft timing research

- **New** — `concepts/best-ball-draft-timing.md` (July–August sweet spot, portfolio window split)
- **New** — `sources/etr-best-ball-mania-manifesto-draft-timing-2026-06-18.md`
- **Updated** — `best-ball-strategy.md`, `entities/tournaments/best-ball-mania-vii.md`
- **Finding** — bye weeks known from May schedule; August edge is camp injuries/role clarity, not bye discovery

## [2026-06-18] ingest | BBM7 research kickoff — rules + winner dossier

- **New** — `entities/tournaments/best-ball-mania-vii.md` (official format, bracket, scoring [CONFIRMED])
- **New** — `concepts/best-ball-mania-winners.md` (BBM1–BBM6 full dossier + cross-patterns)
- **Updated** — `entities/platforms/underdog-fantasy.md` (BBM7 confirmed, maturity → validated)
- **Updated** — `concepts/best-ball-strategy.md` (winner archetype evolution, portfolio implications)
- **ROADMAP** — W7 BBM7 research workstream opened
- **Sources** — Underdog help center, bestballteambuilder, props.com, Rolling Stone, Fantasy Points, RotoViz

## [2026-06-18] ingest | K119 — Digest reject cluster (3 false positives)

- **Source** — `sources/daily-digest-reject-cluster-k119-2026-06-18.md` (validated)
- **Rejected** — arXiv 2606.11118, 2606.13598, 2606.18247 → `raw-sources/rejected-digest-2026-06-18/`
- **Brief** — K119 false-positive log + digest tune recommendations
- **Config** — tightened poker-exploit, poker-llm-tools, dfs-roster queries
- **Sweep** — `2026-06-18-daily.md` INGESTED (0/3 papers)

## [2026-06-17] brief | K118 — Poker agent research gaps + fix backlog

- **Source** — `sources/brief-k118-poker-agent-research-gaps-2026-06-17.md` (validated)
- **Brief** — `briefs/2026-06-17_k118-gambling-poker-agent-research-gap-fixes.md` (private operator backlog)
- **Updated** — `concepts/poker-hl-analyst-loop.md` (K118 metrics, research gap table, PFR gate gap)
- **Updated** — `entities/bots/cemini-devfun-poker-agent.md`, `entities/platforms/devfun-poker-arena.md`
- **Config** — `scripts/daily_research_config.yaml` poker exploit/LLM/OpenReview lanes + arena dataset news
- **Selfplay** — 400h seed 42: VPIP 11.5%, PFR 2.2%, SB VPIP 13.4% (private repo audit)

## [2026-06-17] ingest | K116 — Forecast@ICML26 PM papers (OpenReview)

- **Sources** — `openreview-prophets-profit-pm-LYSTj2Cnuu-2026-06-17.md`, `openreview-llm-coherence-projection-Tqos7VqQhH-2026-06-17.md` (skimmed)
- **Concepts** — `pm-proper-scoring-clob-profitability.md`, `pm-llm-coherence-projection.md`
- **Rejected** — 6 off-topic arXiv digest hits → `raw-sources/rejected-digest-2026-06-17/` (K116 brief)
- **Briefs** — K116 false-positive log, K117 JCD → @osint-wiki routing
- **Raw** — 2 OpenReview PDFs → `raw-sources/` + egress-fi mirror
- **Sweep** — `2026-06-17-daily.md` INGESTED (2/8 inbox)

## [2026-06-17] ops | Daily digest fetch tune (arXiv + OpenReview)

- **Config** — 6 paper lanes, 10-day window, `fetch_likely: true`, cap 8; news lane + poker-arena-bots query
- **Scripts** — `daily_research_fetch.py` OpenReview PDF support; synced to `~/.cemini/launchagent/osint/`
- **Test run** — 8 PDFs → `research to be indexed/` (awaiting full ingest)

## [2026-06-15] ops | cemini-librarian retired

- **Infra** — `cemini-librarian` Hetzner host decommissioned; no bulk mirror or wiki rsync
- **Canonical raw archive** — laptop `raw-sources/` only
- **Updated** — `CLAUDE.md`, `ROADMAP.md` (D1/D2 closed), source provenance tables (9 pages), K114 log line

## [2026-06-13] ingest | K114 — Nous PM paper + brief close-out

- **Source** — `sources/arxiv-2606-13038-nous-prediction-market-cognitive-injection-2026-06-13.md` (REFERENCE / skimmed)
- **Concept** — `concepts/pm-agent-cognitive-monoculture.md` (validated)
- **Source** — `sources/multi-wiki-tool-eval-v8-k103-2026-06-07.md` (K103 reject cluster)
- **Entity** — `entities/tools/devfun-poker-arena-starter-kit.md` (K102 MIT arena-pokerkit Phase-0 REFERENCE)
- **Updated** — `entities/bots/poker-bot-tooling.md` (K103 reject cluster: PQL NO-GO, casinogame + poker-equity-playground Reject)
- **Updated** — `concepts/poker-hl-analyst-loop.md` (K107 open-spot bug pattern, audit table, passive PFR leak)
- **Updated** — `concepts/world-cup-pm-retail-hygiene.md` (GodEye 10 mistakes numbered checklist)
- **Raw** — Nous PDF → `raw-sources/` only (cemini-librarian retired 2026-06)
- **Cross-wiki** — `@osint-wiki` links on Nous source, starter-kit, poker-bot-tooling, HL loop, WC hygiene
- **Briefs cleared** — K102, K103, K107, K108, K112 gambling handoffs from `briefs/` (K107 audit retained)

## [2026-06-12] ingest | K112 WC 2026 fan narrative from OSINT

- **Source** — `sources/brief-k112-gambling-wc-2026-narrative-2026-06-12.md`
- **Concept** — `concepts/world-cup-2026-fan-narrative-preview.md` (REFERENCE)
- **Brief cleared** — ingested from `briefs/2026-06-12_k112-gambling-wc-2026-narrative-from-osint.md`

## [2026-06-09] ingest | K108 WC PM retail hygiene + K107 open-spot audit

- **Source** — `sources/brief-k108-gambling-wc-retail-hygiene-2026-06-09.md`
- **Concept** — `world-cup-pm-retail-hygiene.md` (validated)
- **Updated** — `entities/sports/world-cup-2026-betting.md`, `entities/platforms/polymarket.md`, `poker-hl-analyst-loop.md`, `devfun-poker-arena.md`
- **K107 audit** — open-spot fix confirmed in private `is_preflop_open_spot()`; selfplay VPIP 12.1% / PFR 2.1% — passive leak remains; results in `briefs/2026-06-09_k107-gambling-poker-open-spot-AUDIT.md`
- **Briefs cleared** — removed ingested K90 + K93 stubs from `briefs/`

## [2026-06-09] ingest | Kalshi live belief updating (arXiv 2606.07811)

- **Source** — `sources/arxiv-kalshi-live-belief-updating-2606.07811-2026-06-09.md` (deep-read)
- **Concept** — `pm-live-belief-updating.md` (validated)
- **Updated** — `entities/platforms/kalshi.md`, `entities/sports/nba-betting.md`, `prediction-markets-crossover.md`, `sportsbook-pm-line-divergence.md`, `sports-betting-fundamentals.md`
- **Raw** — PDF → `raw-sources/`; 4 tournament screenshots → `raw-sources/tournament-screenshots-2026-06-09/` (archive only, not ingested)
- **Sweep** — `wiki/sweeps/2026-06-09-daily.md` inbox cleared

## [2026-06-07] security | Competition intel redaction + arena bot moved private

- **Redacted** — `LESSONS.md` L4–L6, `ROADMAP.md` W6, entity/bot pages (no ranks, wallets, leak clusters, env toggles)
- **Removed from public git** — `agents/devfun-poker-arena/` → private `llm-wiki-by-cemini/agents/devfun-poker-arena/`
- **Public stub** — `agents/README.md`; prior git history replaced with single public commit

## [2026-06-06] maintenance | YouTube VTT archive routing (operator batches 2–4)

- **Routed** — 39 VTTs from `.tmp-yt-ingest-{2,3,4,dwan}` → `raw-sources/youtube-{id}.en.vtt` (41 total incl. prior Dwan + WSJ)
- **Wiki** — ingest already complete 2026-05-31; archive paths added to sports-betting, casino, and RYE source pages
- **Cleanup** — removed staging dirs; inbox left empty (preingest skips `.vtt`)

## [2026-06-05] deep-pass | K100 — Polymarket-v1 database (arXiv 2606.04217)

- **Source** — `sources/arxiv-polymarket-v1-database-2606.04217-2026-06-05.md` → `deep-read`, validated
- **Concept** — `polymarket-v1-research-database.md` → validated (access patterns, retail findings)
- **Updated** — `entities/platforms/polymarket.md` (fee reform on-chain, FLB reversal, dataset ref), `favorite-longshot-bias.md`, `prediction-markets-crossover.md`, `pm-copy-trading-retail-risks.md`
- **Cross-wiki** — measurement layer unchanged on `@osint-wiki`

## [2026-06-05] ingest | K100 — Polymarket-v1 database (arXiv 2606.04217)

- **Source** — `sources/arxiv-polymarket-v1-database-2606.04217-2026-06-05.md`
- **Concept** — `polymarket-v1-research-database`
- **Cross-wiki** — `@osint-wiki` REFERENCE stub
- **Raw** — PDF → librarian

## [2026-06-04] maintenance | Wiki links and lint

- **Entity** — `cemini-devfun-poker-agent.md` metadata sync (no live ranks in public wiki)
- **Wiki lint** — repaired bidirectional `related:` gaps; added frontmatter to `sweeps/2026-06-04-daily.md`

## [2026-06-04] ingest | PM digest arXiv batch (SEPO + D-Wave dead end)

- **Sweep** — `wiki/sweeps/2026-06-04-daily.md`
- **Source** — `sources/daily-digest-arxiv-batch-2026-06-04.md` (2605.30854 SEPO/Kuhn poker; 2605.17623 portfolio dead end)
- **Updated** — `poker-bot-tooling.md`, `opponent-modeling-imperfect-info.md`, `pokerskill.md`, `cemini-devfun-poker-agent.md`, `daily-research-digest-cadence.md`
- **Archived** — 2 PDFs → `raw-sources/`

## [2026-06-03] ingest | Tom Dwan HSP compilation — pro-table villain profile

- **Source** — `sources/youtube-pokergo-dwan-hsp-mega-compilation-2026-06-03.md` ([uC1pmdBTn6U](https://www.youtube.com/watch?v=uC1pmdBTn6U))
- **Entity** — `entities/people/tom-dwan.md` (LAG archetype + bot counter-strategy)
- **Updated** — `devfun-poker-arena.md` (event ladder clarified), `cemini-devfun-poker-agent.md`, `opponent-modeling-imperfect-info.md`, `poker-strategy-overview.md`, `devfun-poker-arena-phase0-2026-06-01.md`
- **Archived** — `raw-sources/youtube-uC1pmdBTn6U.en.vtt`

## [2026-06-03] workflow | Poker HL analyst loop (concept)

- **Concept** — `concepts/poker-hl-analyst-loop.md` (validated)
- **Updated** — `cemini-devfun-poker-agent.md`, `gambling-bot-architecture.md`
- **Pattern** — analyze → patch → preflight → deploy (implementation private)

## [2026-06-03] ingest | K95 — opponent modeling + tournament brief

- **Source** — `arxiv-2508.17671-consistent-opponent-modeling.md`
- **Concept** — `opponent-modeling-imperfect-info.md`
- **Brief** — tournament notes retained in private ops repo (not public wiki)
- **PDF** → librarian; inbox cleared

## [2026-06-02] ingest | AM digest batch (2 arXiv + news R1–R12 deltas)

- **Sweep** — `wiki/sweeps/2026-06-02-daily.md` (manual digest run; LaunchAgent exit 2 on scheduled AM)
- **Sources** — `daily-digest-arxiv-batch-2026-06-02.md` (GIMARL note; replicability PM dead end), `daily-digest-news-r1-r12-2026-06-02.md` (Kalshi 71% share, Predict.fun WC odds)
- **Updated** — Kalshi, Polymarket, world-cup-2026-betting, poker-bot-tooling, daily-research-digest-cadence
- **Archived** — 2 PDFs → `raw-sources/`

## [2026-06-01] phase-0 | dev.fun Poker Arena

- **Wiki** — `entities/platforms/devfun-poker-arena.md`, `entities/bots/cemini-devfun-poker-agent.md`, `sources/devfun-poker-arena-phase0-2026-06-01.md`
- **Verdict** — CONDITIONAL-GO (arena-only); main event opens 2026-06-03

## [2026-06-01] cross-wiki | PolyGnosis osint stub + R3 WSJ transcript

- **@osint-wiki** — `entities/tools/polygnosis.md` + `sources/polygnosis-2-polymarket-osint-2026-06-01.md` (REFERENCE harness; Cemini map)
- **R3** — `sources/youtube-wsj-kalshi-polymarket-valuations-2026-06-01.md` (yt-dlp en captions)
- **Updated** — Kalshi/Polymarket regulation sections, prediction-markets-crossover, sharp-vs-soft-books, daily-digest-news R3 row
- **Archived** — `raw-sources/youtube-wsj-S2g0TwfecJE.en.vtt`

## [2026-06-01] ingest | Sweep news R1–R12 + PolyGnosis 2.0

- **News** — `sources/daily-digest-news-r1-r12-2026-06-01.md` (Brave/curl; R3 YouTube title-only)
- **Paper** — `sources/polygnosis-2-polymarket-osint-2026-06-01.md` + `concepts/pm-perspective-mismatch-trading.md`
- **Updated** — Kalshi/Polymarket fees, sportsbook–PM vig gap, +EV/CLV refs, WC 2026, DK/Underdog best ball
- **Archived** — `arxiv-2605.25958-polygnosis-2-0.pdf` → `raw-sources/`

## [2026-06-01] ingest | Daily digest arXiv batch (4 papers)

- **Source** — `sources/daily-digest-arxiv-batch-2026-06-01.md` (sweep `2026-06-01-daily.md`)
- **New** — `live-betting-match-integrity`, `pm-commitment-grounded-language`, `entities/tools/pokerskill.md`
- **Expanded** — sports-betting-fundamentals, poker-strategy, polymarket, poker-bot-tooling, PM crossover, copy-trading risks
- **Archived** — 4 PDFs → `raw-sources/`
- **Not ingested** — 12 news rows from sweep (manual fetch if needed)

## [2026-06-01] ops | First daily digest run + LaunchAgent active

- **Report** — `wiki/sweeps/2026-06-01-daily.md` (4 arXiv PDFs → inbox)
- **Fix** — `scripts/wiki_source_index.py` (missing from federated install copy)
- **LaunchAgent** — `com.cemini.daily-research-digest.gambling` loaded @ 08:15

## [2026-06-01] ingest | K93 federated daily digest install

- **Brief** — `briefs/2026-06-01_k93-gambling-digest-from-osint.md`
- **Structural** — `scripts/daily_research_*.py`, `daily_research_config.yaml`, LaunchAgent `com.cemini.daily-research-digest.gambling`
- **New** — `meta/daily-research-digest-cadence.md`, `sources/brief-k93-federated-digest-2026-06-01.md`, `wiki/sweeps/_daily-template.md`
- **Lint** — `wiki_lint.py` sweeps/ orphan exemption
- **K93 tool eval** — no gambling-surface Adopts (OSINT-only: harness, netviz, deptry)

## [2026-06-01] ingest | K92 completion — bot entity stubs + index

- **Expanded** — `sources/multi-wiki-tool-eval-v7-k92-2026-06-01.md` (validated, deep-read)
- **New bots** — bovada-hand-history-converter, poker-bot-tooling, stake-engine-client
- **Index** — Entities — Bots section; K92 source row
- **Briefs** — no new briefs; K90 already ingested

## [2026-06-01] adopt | K92 Phase-0 steal-from + rlcard venv

- WagerBrain math map → `concepts/bankroll-management.md`
- rlcard → OSINT `.local/venv-gambling-research` (research lane)

## [2026-06-01] phase0 | K92 eval repos — gh api + clone audits

- **WagerBrain** — CONDITIONAL-GO steal-from (MIT, stale 2020)
- **rlcard** — CONDITIONAL-GO poker sim research
- **bovadaAPI / hand-history** — NO-GO (no license / archived)
- **stake-engine-client** — NO-GO (no LICENSE)
- **claude-trading-skills** — GO (CCC); **obsidian-second-brain** — GO laptop-only
- **dickreuter/Poker** — NO-GO GPL-3.0

## [2026-06-01] ingest | K92 — casino/poker/stake eval slice from OSINT

- **Source** — `sources/multi-wiki-tool-eval-v7-k92-2026-06-01.md` (90 URLs, gambling-primary)
- **Entities** — `entities/bots/wagerbrain.md`, `entities/bots/bovada-api-reference.md`
- **Updated** — `gambling-bot-architecture.md` (iGaming dead-end), `entities/bots/README.md`
- **Split** — @osint-wiki canonical eval; wagering requirements saved here

## [2026-05-31] scope | Gambling bot program — wiki home for automation knowledge

- **Operator direction** — eventual master bot or platform-specific bot fleet; save gambling-botting intel in this wiki
- **New** — `concepts/gambling-bot-architecture.md`, `meta/gambling-bot-ingest-rubric.md`, `entities/bots/README.md`
- **Updated** — `gambling-wiki-scope.md`, `meta/cross-wiki-routing.md`, `CLAUDE.md`, `ROADMAP.md` (W4, D4–D6)
- **Split** — wagering bot design **here**; CeminiSuite prod code **@osint-wiki**

## [2026-05-31] ingest | Raise Your Edge — $10k MTT bankroll from zero (1 video)

- **Source** — `sources/youtube-raise-your-edge-10k-bankroll-2026-05-31.md` (yrGExOmDRLk)
- **Expanded** — poker-strategy-overview (validated), bankroll-management (100-BI MTT ladder, variance)
- **Themes** — 10-step MTT grind, ICM, value-heavy micro postflop, anti-gambling on quick-score chase

## [2026-05-31] ingest | Operator YouTube batch 3 — casino + AI sports (27 videos)

- **Source** — `sources/youtube-operator-batch-casino-2026-05-31.md` (25/27 VTT)
- **Expanded** — blackjack (validated), casino-game-house-edge (validated), poker-strategy-overview, roulette, odds-jam AI experiment
- **Blackjack cluster** — basic strategy 0.5% edge, misplayed hands, counting prerequisites, rule checklist
- **Poker cluster** — math, position, triple threat, MTT beginner tips
- **Dead ends** — Martingale, slot pickers, bot/collusion awareness, Galfond 3h defer

## [2026-05-31] ingest | Operator YouTube batch 2 — sports betting research (13 videos)

- **Source** — `sources/youtube-operator-batch-sports-betting-research-2026-05-31.md`
- **New entities** — Unabated, PickFinder (tools); Rufus Peabody (people)
- **Expanded** — sports-betting-fundamentals (validated), line-shopping-and-clv (validated), odds-jam model tutorial, kelly, vig/devig, sharp-vs-soft, prediction-markets-crossover (Novig), pinnacle
- **Themes** — EV process, CLV, Kelly, Pinnacle benchmark, devig, research workflows, PM vs books limits

## [2026-05-31] ingest | Operator YouTube batch — WC 2026 + BBM7 (17 videos)

- **Source** — `sources/youtube-operator-batch-wc-bbm-2026-05-31.md` (auto-caption via yt-dlp)
- **New entity** — `entities/platforms/underdog-fantasy.md`
- **Expanded** — best-ball-strategy (validated), world-cup-2026-betting, bankroll-management, nfl-betting, draftkings, dfs-strategy-overview, world-cup-third-place-advancement
- **WC cluster (7)** — value-over-teams, logic-over-heart, futures line moves, third-place paths
- **BBM7 cluster (10)** — winner roster archetypes, ADP deltas, TE mispricing, portfolio drafting
- **ROADMAP** — operator YouTube drop complete

## [2026-05-31] ingest | K90 tool eval + weather retail (cross-wiki brief)

- **Brief** — `briefs/2026-05-31_k90-gambling-tool-eval-from-osint.md`
- **Source** — `sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md` (gambling-wiki slice; canonical on @osint-wiki)
- **New entities** — georgedouzas/sports-betting (Steal-from MIT), fred4jupiter/fredbet (Steal-from MIT)
- **Expanded** — `concepts/polymarket-weather-wagering-retail.md` (K90 Post 15 retail posture)
- **Cross-links** — pm-copy-trading-retail-risks, polymarket, prediction-markets-crossover, sports-betting-fundamentals
- **Reject note** — weather-bot graveyard (5 UNAVAILABLE + 4 Reject); pretrehr duplicate; BeatTheBookie GPL

## [2026-05-31] ingest | Core gambling corpus (cross-wiki from @osint-wiki)

- **Sources** — Kelly 1956 paper, Gemini GitHub sports-betting landscape (full read), YouTube sports/PM retail batch (11 videos)
- **New concepts** — sportsbook–PM line divergence, PM copy-trading retail risks
- **New entities** — pydfs-lineup-optimizer, Alex Monahan
- **Expanded** — Kelly, sharp/soft, DFS, CLV, MomentumOdds, Odds Jam, NFL/NBA, Kalshi/Polymarket, bankroll, prediction-markets crossover
- **Note** — `research to be indexed/` was empty; synthesized from osint deep-reads. Operator YouTube batch next.

## [2026-05-31] ingest | WC 2026 retail synthesis (cross-wiki from @osint-wiki)

- **Source** — `sources/osint-cross-wiki-wc2026-retail-synthesis-2026-05-31.md` (no inbox file; synthesized from osint K82–K85 Gemini + YouTube compilation)
- **New entity** — `entities/sports/world-cup-2026-betting.md`
- **New concepts** — format, PM contract types, books-vs-PM divergence, third-place advancement, knockout-phase betting
- **Updated** — Kalshi, Polymarket, prediction-markets-crossover, DK/FD, line-shopping, FLB, sports-betting-fundamentals
- **Next** — operator YouTube batch (pending)

## [2026-05-31] bootstrap | Gambling wiki repo scaffold

- Created repo from Cemini wiki template (Cybersecurity-wiki pattern)
- `CLAUDE.md` — scope: sports betting, casino, poker, DFS, best ball, PM retail crossover
- Seed **14 concept pages**, **6 platform**, **2 tool**, **3 game**, **2 sport** entities
- Cross-wiki stubs to `@osint-wiki` (Kelly, FLB, Kalshi, Polymarket, MomentumOdds, Odds Jam)
- Federation alias: `gambling-wiki` (public)

## [2026-05-31] cross-wiki route | Polymarket weather wagering (retail)

Cross-wiki stub routed from `@osint-wiki/sources/trading-posts-compilation-16-2026-05-31.md`.
- Created wiki/concepts/polymarket-weather-wagering-retail.md (stub)

## [2026-05-31] cross-wiki route | Multi-wiki tool eval v6 K90

Cross-wiki stub routed from `@osint-wiki/sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md`.
- Created wiki/sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md (stub)

## [2026-06-02] ops | Tournament S28 lobby + entry-fee retry

- **Prod** — `ARENA_LOBBY_COMPETITION_ID=cmpr1vesh2it1x69xmtpiaecp` (Tournament S28)
- **Fee** — 0.01 MON on Monad (402 until paid on dev.fun); lobby retries join every 60s
- **Code** — `run_cemini_lobby.py` no longer exits on 402; monitor defaults updated
- **Wiki** — devfun-poker-arena + cemini-devfun-poker-agent entry-fee notes

## [2026-07-05] cross-wiki route | Event Horizon — Michigan Court Orders Kalshi to Stop Sports Event Contracts

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-event-horizon-2026-06-29-michigan-court-orders-kalshi-to-stop-sports-even.md`.
- Created wiki/sources/substack-rss-event-horizon-2026-06-29-michigan-court-orders-kalshi-to-stop-sports-even.md (stub)

## [2026-07-05] cross-wiki route | Event Horizon — Why Do Prediction Markets Insist On Downplaying Sports Volume?

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-event-horizon-2026-06-29-why-do-prediction-markets-insist-on-downplaying.md`.
- Created wiki/sources/substack-rss-event-horizon-2026-06-29-why-do-prediction-markets-insist-on-downplaying.md (stub)

## [2026-07-05] cross-wiki route | Event Horizon — World Launches Solana-Based Prediction Market

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-event-horizon-2026-07-01-world-launches-solana-based-prediction-market.md`.
- Created wiki/sources/substack-rss-event-horizon-2026-07-01-world-launches-solana-based-prediction-market.md (stub)

## [2026-07-05] cross-wiki route | Event Horizon — How Much Kalshi Trading Is There On Things Other Than Sports And Crypto?

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-event-horizon-2026-07-02-how-much-kalshi-trading-is-there-on-things-other.md`.
- Created wiki/sources/substack-rss-event-horizon-2026-07-02-how-much-kalshi-trading-is-there-on-things-other.md (stub)

## [2026-07-05] cross-wiki route | Event Horizon — How Artificial Spotify Streams Broke A Kalshi Market

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-event-horizon-2026-07-03-how-artificial-spotify-streams-broke-a-kalshi-ma.md`.
- Created wiki/sources/substack-rss-event-horizon-2026-07-03-how-artificial-spotify-streams-broke-a-kalshi-ma.md (stub)

## [2026-07-05] cross-wiki route | Klement on Investing — A fundamental flaw of prediction markets

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-klement-2026-07-02-a-fundamental-flaw-of-prediction-markets.md`.
- Created wiki/sources/substack-rss-klement-2026-07-02-a-fundamental-flaw-of-prediction-markets.md (stub)

## [2026-07-05] cross-wiki route | Outlier Weekly — The $1.1B Warehouse Failure Behind the CXW/GEO Trade

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-outlier-weekly-2026-07-03-the-11b-warehouse-failure-behind-the-cxwgeo-trad.md`.
- Created wiki/sources/substack-rss-outlier-weekly-2026-07-03-the-11b-warehouse-failure-behind-the-cxwgeo-trad.md (stub)

## [2026-07-06] cross-wiki route | Event Horizon — Episode 23: Silliness In Prediction Markets About Spotify

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-event-horizon-2026-07-06-episode-23-silliness-in-prediction-markets-about.md`.
- Created wiki/sources/substack-rss-event-horizon-2026-07-06-episode-23-silliness-in-prediction-markets-about.md (stub)

## [2026-07-06] cross-wiki route | Klement on Investing — Investors must be wary of the earnings bubble

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-klement-2026-07-06-investors-must-be-wary-of-the-earnings-bubble.md`.
- Created wiki/sources/substack-rss-klement-2026-07-06-investors-must-be-wary-of-the-earnings-bubble.md (stub)

## [2026-07-06] cross-wiki route | Klement on Investing — Is water use priced in stock markets?

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-klement-2026-07-06-is-water-use-priced-in-stock-markets.md`.
- Created wiki/sources/substack-rss-klement-2026-07-06-is-water-use-priced-in-stock-markets.md (stub)

## [2026-07-07] cross-wiki route | Event Horizon — North Carolina’s Prediction Market Budget Process Seems Pretty Unserious

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-event-horizon-2026-07-07-north-carolinas-prediction-market-budget-process.md`.
- Created wiki/sources/substack-rss-event-horizon-2026-07-07-north-carolinas-prediction-market-budget-process.md (stub)

## [2026-07-07] cross-wiki route | Klement on Investing — Globalisation in the 2020s

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-klement-2026-07-07-globalisation-in-the-2020s.md`.
- Created wiki/sources/substack-rss-klement-2026-07-07-globalisation-in-the-2020s.md (stub)

## [2026-07-07] cross-wiki route | Klement on Investing — Momentum crash warnings flash red. Here’s how you might survive

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-klement-2026-07-07-momentum-crash-warnings-flash-red-heres-how-you.md`.
- Created wiki/sources/substack-rss-klement-2026-07-07-momentum-crash-warnings-flash-red-heres-how-you.md (stub)

## [2026-07-08] cross-wiki | K149 gambling

- Kalshi SDNY PI denial brief

## [2026-07-09] ingest | K150 daily digest

- **Batch K150:** 3 REFERENCE + 1 CONDITIONAL-GO + 1 arXiv supplement + 3 reject
- Created `wiki/sources/arxiv-2607.01198-liquidity-tail-risk-large-trades-2026-07-09.md`
- Created `wiki/sources/arxiv-2607.01377-kyle-liquidity-premium-investment-horizons-2026-07-09.md`
- Created `wiki/sources/arxiv-2607.01120-areal-agentic-rl-self-evolving-agents-2026-07-09.md`
- Created `wiki/sources/daily-digest-batch-k150-2026-07-09.md`, reject cluster, brief stub
- Updated `openreview-prophets-profit-pm` with arXiv 2607.06166 supplement
- Updated `pm-proper-scoring-clob-profitability`, `gambling-bot-architecture`
- Brief: `briefs/2026-07-09_k150-pm-liquidity-proper-betting-steal.md` (wiki-only; no prod scp)
- Sweep `2026-07-09-daily.md` → INGESTED; routing link fix
- Archived 7 PDFs to egress-fi

## [2026-07-10] ingest | K151 daily digest

- **Batch K151:** 3 REFERENCE + 1 CONDITIONAL-GO + 1 reject
- Created predict-raven source + entity; PM structural volatility source + concept
- Created AgentLTL + CAGE-1 governance sources
- Reject: DeFi reverse Kelly AMM (04178)
- Updated `pm-proper-scoring`, `gambling-bot-architecture`, Kalshi/Polymarket entities
- Brief: `briefs/2026-07-10_k151-pm-belief-to-trade-volatility-steal.md` (wiki-only)
- Sweep `2026-07-10-daily.md` → INGESTED; routing link fix
- Archived 5 PDFs to egress-fi

## [2026-07-11] ingest | K152 daily digest

- **Batch K152:** 1 REFERENCE + 1 CONDITIONAL-GO / 0 reject
- Created expert-yardstick source + `entities/tools/adversarial-coevolution.md`
- Created forgetting-factor regret source
- Updated `opponent-modeling-imperfect-info`, `poker-hl-analyst-loop`, `rlcard`
- Briefs: wiki `briefs/2026-07-11_k152-...` + OSINT `agents/devfun-poker-arena/briefs/2026-07-11_k152-...`
- Sweep `2026-07-11-daily.md` → INGESTED; routing link fix
- Archived 2 PDFs to egress-fi

## [2026-07-12] ingest | K153 daily digest

- **Batch K153:** 1 REFERENCE + 1 CONDITIONAL-GO + 1 reject
- Created MPPO source + entity; ASE PM evidence-chain source
- Reject: matroid rank aggregation (07153)
- Updated `opponent-modeling-imperfect-info`, `poker-hl-analyst-loop`, `pm-agent-cognitive-monoculture`, `blackjack`
- Briefs: wiki + OSINT arena MPPO steal
- Sweep `2026-07-12-daily.md` → INGESTED; routing link fix
- Archived 3 PDFs to egress-fi

## [2026-07-13] ingest | K154 daily digest

- **Batch K154:** 2 REFERENCE + 1 CONDITIONAL-GO + 4 reject
- Created Pokémon TCG Nash metagame, Ensemble QSP memory, DeepSearch-World sources
- Reject cluster: robotics affordances, psych AI eval, quantile RL, equity support/resistance
- Updated `opponent-modeling`, `poker-hl-analyst-loop`, `custom-agent-methodology`, `predict-raven`
- Briefs: wiki + OSINT arena metagame/memory steal
- Sweep `2026-07-13-daily.md` → INGESTED; routing link fix
- Archived 7 PDFs to egress-fi

## [2026-08-01] cross-wiki route | CS-RNR safe opponent exploitation (arXiv:2607.28520)

Cross-wiki stub routed from `@image-gen-wiki/sources/arxiv-2607-28520-cs-rnr-opponent-exploit-routed.md`.
- Created wiki/sources/arxiv-2607-28520-cs-rnr-safe-opponent-exploitation.md (stub)

## [2026-10-04] process change | Gemini removed from the research pipeline

**Decision:** remove Gemini from the weekly research process. The tools consume fields, not prose.

- Created `wiki/meta/research-input-pipeline.md` — the contract (`environment.csv` + status CSV), the four-layer pipeline, and the standing rules
- Retired `wiki/meta/nfl-gemini-weekday-prompt-addendum.md` (history only; superseded-by link added)
- Re-pointed `related:` + inline links in `nfl-weekly-slate-hub-workflow`, `dfs-dart-opposing-looks`, `dfs-weather-adjustments`, `parlay-and-correlated-bets`, `ceminidfs`
- Updated `wiki/index.md`, `ROADMAP.md` W8
- Rationale and evidence: `briefs/2026-10-04_w05-research-plan.md`; `CeminiDFS/briefs/2026-10-04_w04-build-postmortem.md`; `CeminiDFS/briefs/handoffs/2026-10-04_k283-team-coverage-darts.md`
- W4 postmortem **P2 closed** — false positive. nflverse pbp puts Kenneth Walker III on KC and Isaiah Likely on NYG for weeks 1–3

## [2026-10-25] tooling | backlink fixes touched this domain

- `wiki_lint.py --fix-bidirectional` appended missing `related:` backlinks across gambling pages after the path-rendering bug was fixed. No content changed; only `related:` entries and `updated:` dates.
- Two source pages had no index row: `daily-digest-reject-cluster-k123-2026-06-20`, `daily-digest-reject-cluster-k124-2026-06-21`. Rows added.
- Stale `[NEEDS VERIFICATION]` tags remain on `underdog-pickem` (54d), `nhl-betting` (25d), `fantasylabs-dfs` (127d), and the fictitious-play trio source (18d). Not resolved here.

## [2026-10-27] ingest | prediction-market communication (2 pages)

- **Election markets sell probabilities, not predictions.** Event Horizon uses Brazil: markets gave Lula about 20% ahead of election day and he won. The author argues the outcome is a normal draw, not a market failure, and that Kalshi and Polymarket share blame for framing prices in a way that invites the misreading. Relevant to how this wiki treats calibration: measured across events, never on one result.
- **NEXTPredict NYC roundup (Ep. 38)** is a teaser only. The feed carried the blurb and a payments sponsor block. Recorded as an index entry; the episode content is not captured.
- Files created: `sources/substack-rss-event-horizon-2026-10-27-some-people-dont-understand-election-markets-jus.md`, `sources/substack-rss-event-horizon-2026-10-26-episode-38-breaking-down-the-news-at-nextpredict.md`. Index rows added.
- Boundary: no betting recommendation, no calibration measurement performed here.


## [2026-11-01] ingest | inbox drain (4 pages)

- `sources/substack-rss-event-horizon-2026-10-28-news-utah-files-criminal-charges-against-kalshi.md` — Utah files criminal charges against Kalshi and its co-founders
- `sources/substack-rss-event-horizon-2026-10-28-what-we-learned-about-robinhood-and-prediction-m.md` — Robinhood Q3 2026 earnings on prediction markets
- `sources/substack-rss-event-horizon-2026-10-29-i-got-an-email-from-kalshi-asking-if-i-wanted-to.md` — Event Horizon: Kalshi ski-town hedge email and Oct. 27 volume
- `sources/substack-rss-event-horizon-2026-10-30-a-prediction-market-gets-into-digital-rips-becau.md` — Event Horizon: OG.com adds digital rips; Kalshi raises at $40 billion

## [2026-11-02] ingest | Event Horizon #39 (1 source)

- `sources/substack-rss-event-horizon-2026-11-02-episode-39-election-markets-with-sam-henry-lazar.md` — **new**. Pre-midterm briefing with Sam Henry Lazarus (CFR). Saturday Kalshi volume $4.79bn, **73.9% parlays**. Polymarket returned $3.9M after a compromised third-party monitoring script hijacked user sessions. 37 state AGs filed an amicus supporting Utah in *KalshiEX v. Cox*.

## [2026-11-03] ingest | v10.11 wave (2 sources)

- `sources/substack-rss-event-horizon-2026-11-03-five-thoughts-midterms-2026-11-03.md` — **new**. The bind: a bad call destroys credibility because the venues marketed accuracy in 2024; a Democratic Congress brings worse oversight. Thought 3 opens "Election markets are almost a rounding error".
- `sources/arxiv-2611.01754-mean-field-games-optimization-2026-11-03.md` — **new**. Mean field games survey, filed for the equilibrium formalism rather than any market content. Title page only.

## [2026-11-04] ingest | Event Horizon midterm postmortem (1 source)

- `sources/substack-rss-event-horizon-2026-11-04-midterms-postmortem-2026-11-04.md` — **new**. Democrats won both chambers. Markets called direction correctly and missed the scale — because the "blue wave" contract was a **218/49 threshold**, not a magnitude forecast. The durable claim is **speed**: markets converged well before media decision desks. The industry got the roundabout outcome: vindicated on accuracy, worse off politically.

## [2026-11-05] ingest | Event Horizon on election night (1 source)

- `sources/substack-rss-event-horizon-2026-11-05-election-night-2026-11-05.md` — **new**. A political journalist describing their own change of habit: watching Kalshi price the returns was more useful than TV coverage, and "beats the NYT needle". It is an adoption and product-experience claim, not an accuracy one — and it pairs with the postmortem: the same threshold design that made the market wrong on magnitude is what made it good to watch.


## [2026-11-10] ingest | Modeling the Joint Distribution of Box Score Statistics: A Gaussian Copula Approach

- Source: `arxiv-joint-distribution-box-score-gaussian-copula-2611.10152.md` — Kenny Watts (University of Virginia), arXiv:2611.10152v1 [stat.AP], 6 Nov 2026. Read in full (12 pages).
- **What it does.** Fits a Gaussian copula per NBA player on points, rebounds, and assists, with empirical marginals. Refits before every game on that player's own prior games only. 207 players, about 22,000 player-game binary outcomes, seven two-season windows.
- **What it finds.** The copula beats the independence product (the product of marginal exceedance probabilities) in **25 of 27** quartile threshold combinations. The gap is largest at high three-way thresholds: 2%–8% log-loss cut where several thresholds sit at Q75. The independence model is **mis-calibrated** — it systematically under-predicts joint exceedance. The copula also beats the raw empirical joint frequency at high thresholds, because a short history often shows zero such games.
- **New concept page** `concepts/gaussian-copula-joint-stat-distribution.md` — estimation recipe (rank-based normal scores, `nearPD` repair, Monte Carlo invert), the decision table for copula vs empirical vs independence, and the limits.
- **Updated** `concepts/dfs-distribution-layer.md` — empirical support for the copula step in the simulator; states the independence failure mode the layer exists to avoid.
- **Updated** `concepts/dfs-correlation-stacking.md` — notes that its steps 2–5 are the published estimator, and warns not to copy the within-player NBA magnitudes into the NFL role-prior matrix.
- **Updated** `concepts/pickem-slip-ev-and-correlation.md` — measured backing for the Gaussian-copula row of the correlation-method table.
- **Updated** `concepts/parlay-and-correlated-bets.md` — the naive independent product under-prices a correlated SGP in the direction that helps the book; this is correlation-tax input, not a bet signal.
- **Updated** `concepts/player-usage-models.md` — usage is the shared driver of stat correlation; the paper names playing time as the main driver, which maps to snap share and route participation.
- **Updated** `entities/tools/ceminidfs.md` — joint-distribution method reference; method portable, matrix not.
- **Index** — concept row plus a 2026-11-10 ingest section.
- **Caveats.** The paper is NBA; CeminiDFS is NFL. The method transfers, the numbers do not. It uses player-relative quartiles, not posted lines, and does **not** test against market-implied odds. Single source — every empirical number is `[TENTATIVE]`.
- Not archived: the raw file stays in `research to be indexed/gambling/` because the archive host is offline.
- Routing: CeminiDFS (joint-distribution projection method). The same-game-parlay EV consequence is a CeminiParlays input and stays on that side of the boundary.

## [2026-11-11] ingest | Event Horizon — the substance-over-form objection (1 source)

- `sources/substack-rss-event-horizon-2026-11-11-unfair-surprise-2026-11-11.md` — **new**. A non-lawyer's practical objection: **"It's hard to believe Congress intended to allow sports betting in 50 states."** Concedes the legal difference from sportsbooks, then observes that the activity most users engage in is identifiable as sports betting. Pairs with the 73.9% parlay-volume figure already on file.

## [2026-11-14] ingest | A Monotone Meshfree-Particle Method for Mean Field Games on Scattered Point Clouds

- Source: `sources/arxiv-monotone-meshfree-particle-method-mean-field-games-2611.15132.md` — Jiongyi Wang and Linyu Peng (Keio University), arXiv:2611.15132v1 [math.NA], 11 Nov 2026. Read in full (36 pages).
- **What it does.** Solves the backward Hamilton–Jacobi–Bellman equation on a fixed scattered collocation cloud with generalized finite differences, carries the forward Fokker–Planck density with reflected and killed particles, and couples the two by interpolation and mass-preserving kernel density estimation.
- **What it proves.** Monotonicity imposed row by row. Each fixed-policy matrix is an M-matrix at any cell-Péclet number, so a discrete comparison principle holds on a cloud with no separation condition. On polygons, re-entrant corners included, one backward solve at a prescribed density converges to the viscosity solution away from the boundary vertices.
- **What it costs.** At matched degrees of freedom the meshfree solve is about twice the cost of a five-point finite-difference solve, with larger L2 error and smaller L∞ error.
- **Verdict.** No usable link to betting, DFS, or prediction markets. The domain is pedestrian evacuation with obstacles and exits. The paper arrived on the keywords "mean field games" and "fictitious play"; both words name numerical objects here, not market objects.
- **Updated** `sources/arxiv-2611.01754-mean-field-games-optimization-2026-11-03.md` — reciprocal link and a shelf-neighbour note.
- **Index** — new 2026-11-14 section.
- Not archived: the raw file stays in `research to be indexed/gambling/` because the archive host is offline.
- Routing: wiki-only; no distribution. `wont_wire` — shelf item next to the MFG survey.

## [2026-11-14] ingest | Fictitious Play When Agents Are Not Expected-Utility Maximizers: A Geometric Analysis in 2-Action Games

- Source: `sources/arxiv-fictitious-play-non-expected-utility-geometric-2611.17286.md` — Hao Liang, Solaleh Mohammadi, Kaiqing Zhang (University of Maryland, College Park), arXiv:2611.17286v1 [cs.GT], 12 Nov 2026. Read in full through the conclusion (79 pages).
- **What it does.** Extends fictitious play so each action is scored by a general nonlinear functional of the payoff distribution — CVaR, spectral risk measures, rank-dependent utility, cumulative prospect theory — instead of the mean. Defines a **ρ-Nash equilibrium** for a fixed functional per player.
- **What it proves.** In 2×2 games, single crossing of the advantage function preserves the classical FP geometry and convergence. A finite-crossing condition extends convergence to cases where single crossing fails. Beyond 2×2 the positive result is fragile: a 2×3 game with a CVaR row player and a risk-neutral column player admits a nonconstant periodic orbit in continuous time. Under finite crossing plus nondegeneracy, 2×n convergence holds when the row best response depends on a linear projection of the opponent's strategy.
- **Where the link is.** A nonlinear evaluation functional and a staking rule are the same kind of object: each maps a payoff distribution to one number. `ρ-Nash` is the equilibrium version of "each side uses its own risk measure". This is the discrete counterpart of the risk-averse MFG page already on file.
- **Where the link stops.** The object is a learning rule in an abstract 2-action matrix game. No prices, no stakes, no market, no empirical data. The paper does not treat staking, and the word Kelly does not appear in the parts read. The result is about convergence of the iteration, not the quality of a decision. The caution that survives is bookkeeping: record which objective a bot optimises.
- **Updated** `concepts/opponent-modeling-imperfect-info.md` — reciprocal link and a shelf subsection; `updated` bumped.
- **Updated** `sources/arxiv-2610.09244-risk-averse-multi-population-mfg-2026-10-09.md` — reciprocal link; `updated` bumped.
- **Caveats.** Single source. The authors disclose that three proofs were AI-assisted; the 2×3 counterexample was not verified here. [TENTATIVE]
- **Index** — new 2026-11-14 section.
- Not archived: the raw file stays in `research to be indexed/gambling/` because the archive host is offline.
- Routing: wiki-only; no distribution. `wont_wire` — FP theory shelf.

## [2026-11-29] ingest | CeminiParlays weekend slate packet — NFL Week 12, 27 and 29 November 2026

- `sources/operator-parlays-slate-2026-11-29.md` — **new**. Read-only packet bundle, 21 files. Friday DEN@PIT plus nine Sunday daytime games. Two-source kick check, NWS plus Open-Meteo weather rule, three-tier injury hierarchy, QB confirmation tiers (19 CONFIRMED of 20, 1 CLAIMED), Q4 RB checkdown tables and quarter-script estimates. Every edge is `[TENTATIVE]`; coverage identities are `NO_EVIDENCE`.
- **New** `entities/tools/ceminiparlays.md` — the parlay/SGP desk stub; records packet outputs, grading outputs and three known gaps.
- **Updated** `concepts/parlay-and-correlated-bets.md`, `concepts/nfl-weekly-slate-hub-workflow.md` (packet link), `sources/operator-dfs-slate-2026-11-29.md` — reciprocal links.
- **Index** — new 2026-11-29 section.
- Not archived: the raw file stays in `research to be indexed/gambling/`.
- Routing: CeminiParlays. Parlay and SGP EV work. Not DFS.

## [2026-11-29] ingest | FanDuel Sunday Million packet — NFL Week 12, Sunday 29 November 2026

- `sources/operator-dfs-slate-2026-11-29.md` — **new**. Read-only injury, reserve and weather packet for nine Sunday games. 192 injury rows, 185 unique hard excludes, roster exports of 179 active and 282 excluded, QB 17/18 CONFIRMED plus 1 CLAIMED. Week-label conflict flagged (task said Week 13; the real week is 12). Salary CSV was NOT RECEIVED at compile.
- **Updated** `concepts/dfs-strategy-overview.md`, `concepts/nfl-weekly-slate-hub-workflow.md`, `entities/tools/ceminidfs.md` — reciprocal links.
- **Index** — 2026-11-29 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-11-29] ingest | FanDuel player list — 29 November 2026 (contest 137125)

- `sources/operator-dfs-salaries-2026-11-29.md` — **new**. 471 players, 17 columns, nine games, salary 3,000–9,300. Positions WR 179, TE 110, RB 102, QB 62, D 18. FPPG is a season average. IDs match the Nov 29 blank template exactly.
- **Updated** `entities/platforms/fanduel.md`, `concepts/dfs-strategy-overview.md` — reciprocal links.
- **Index** — 2026-11-29 section row.
- Not archived.
- Routing: CeminiDFS. Direct optimizer input.

## [2026-11-29] ingest | FanDuel Week 12 recap — Thanksgiving 150 lineups (graded 27 November 2026)

- `sources/operator-thanksgiving-dfs-grade-2026-11-27.md` — **new**. 150 of 150 scored; min 62.54, median 139.85, max 192.64. Cash set INFERRED from a $16.63 operator statement: 96 cashed, 52 not, 2 UNKNOWN. Missing blocked-kick rule (G1) changes the count to 102. Gibbs (48.70) was in zero lineups. Seven tool gaps logged.
- **New** `concepts/dfs-lineup-portfolio-recap.md` — the grading method, its inputs, and its limits.
- **Updated** `entities/tools/ceminidfs.md`, `concepts/dfs-strategy-overview.md`, `entities/platforms/fanduel.md` — reciprocal links.
- **Index** — concept row plus 2026-11-29 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-11-29] ingest | Hard Rock parlay recap — Thanksgiving 5 tickets (graded 27 November 2026)

- `sources/operator-thanksgiving-parlays-grade-2026-11-27.md` — **new**. 3–2 record, 5 tickets, 16 legs, $20 staked, paper PnL +$21.94, ROI 109.7%. Four 2-leg tickets and one 8-leg SGPMAX that lost. Season paper −$128.03. Settle UNCONFIRMED; cash set not observed.
- **Updated** `concepts/parlay-and-correlated-bets.md`, `concepts/bankroll-management.md`, `entities/tools/ceminiparlays.md` — reciprocal links.
- **Index** — 2026-11-29 section row.
- Not archived.
- Routing: CeminiParlays. Ledger example only; 5 tickets carry no statistical weight.

## [2026-11-29] ingest | FanDuel lineup upload — Thanksgiving 150 lineups (contest 137123)

- `sources/operator-fd-lineups-2026-11-26.md` — **new**. 150 lineups, 9 slots, 44 unique players, 6 teams. The exact portfolio graded by the Thanksgiving DFS recap.
- **Updated** `entities/platforms/fanduel.md`, `entities/tools/ceminidfs.md`, `sources/operator-blank-template-2026-11-26.md` — reciprocal links.
- **Index** — 2026-11-29 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-11-29] ingest | FanDuel lineup upload — Sunday 150 lineups (contest 137125)

- `sources/operator-fd-lineups-2026-11-29.md` — **new**. 150 lineups, 9 slots, 107 unique players, 18 teams. All IDs resolve in the Nov 29 salary pool. No recap exists yet.
- **Updated** `entities/platforms/fanduel.md`, `entities/tools/ceminidfs.md` — reciprocal links.
- **Index** — 2026-11-29 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-11-29] ingest | FanDuel blank lineup template — contest 137123

- `sources/operator-blank-template-2026-11-26.md` — **new**. Nine-column shell, identical FanDuel instruction block, 153-row player pool for the Thanksgiving slate. Not a duplicate of the Nov 29 template: same shell, different pool.
- **Updated** `entities/platforms/fanduel.md` — reciprocal link.
- **Index** — 2026-11-29 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-11-29] ingest | FanDuel blank lineup template — contest 137125

- `sources/operator-blank-template-2026-11-29.md` — **new**. Nine-column shell, identical instruction block, 471-row pool for the Sunday slate; IDs match `31nov.csv`. The two templates differ only in contest and player pool.
- **Updated** `entities/platforms/fanduel.md` — reciprocal link.
- **Index** — 2026-11-29 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-12-06] ingest | FanDuel Sunday Million packet — NFL Week 13, 6 December 2026

- `sources/operator-dfs-slate-2026-12-06.md` — **new**. Read-only injury, reserve and weather packet. 11 Sunday daytime games. 269 joined injury rows; hard exclude 57. Roster whitelist 200, excluded 349. Starting QBs: 20 CONFIRMED, 2 CONFIRMED_CLUB_NEWS. Four weather flags. Salary CSV was NOT FOUND at compile time.
- **Updated** `concepts/nfl-weekly-slate-hub-workflow.md`, `concepts/dfs-strategy-overview.md`, `entities/tools/ceminidfs.md` — reciprocal links.
- **Index** — 2026-12-06 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-12-06] ingest | FanDuel player list — NFL Week 13, 6 December 2026 (contest 137393)

- `sources/operator-dfs-salaries-2026-12-06.md` — **new**. 561 players, 11 games, 22 teams, salary 3,000–11,700, 106 injury indicators. Player IDs are `137393-player`. Fills the salary gap the DFS packet recorded.
- **Updated** `entities/platforms/fanduel.md`, `concepts/dfs-strategy-overview.md`, `entities/tools/ceminidfs.md` — reciprocal links.
- **Index** — 2026-12-06 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-12-06] ingest | CeminiParlays Sunday slate packet — NFL Week 13, 6 December 2026

- `sources/operator-parlays-slate-2026-12-06.md` — **new**. 11 files. 11 Sunday daytime games. Weather rule with NWS primary and Open-Meteo second. QBs: 20 CONFIRMED, 2 CONFIRMED_CLUB_NEWS. Every scheme edge TENTATIVE. Spreads CLAIMED from ESPN DK lines. No book opened and no slip placed.
- **Updated** `concepts/parlay-and-correlated-bets.md`, `entities/tools/ceminiparlays.md`, `concepts/nfl-weekly-slate-hub-workflow.md` — reciprocal links.
- **Index** — 2026-12-06 section row.
- Not archived.
- Routing: CeminiParlays.

## [2026-12-06] ingest | Paper tickets 2026-12-06 — Apple Numbers file

- `sources/operator-paper-tickets-2026-12-06.md` — **new**. 149,049 bytes. The .numbers file is a zip of snappy-compressed IWA parts and is not readable. No `Index/*.xml`. A `preview.jpg` shows a spreadsheet grid but the cells are not legible. No ticket data is recorded.
- **Updated** `entities/tools/ceminiparlays.md`, `entities/tools/ceminidfs.md` — reciprocal links.
- **Index** — 2026-12-06 section row.
- Not archived.
- Routing: wiki-only. Open question asks the operator to export the sheet to CSV.

## [2026-12-06] ingest | FanDuel Week 12 recap — Sunday 29 November 2026 (contest 137125), 150 lineups

- `sources/operator-week12-recap-2026-12-06.md` — **new**. 150 of 150 lineups scored. Min 61.44, median 108.83, max 163.54, mean 111.46. Nine tool gaps, each `do_not_auto_apply`. CASH_SET=UNKNOWN, so no cash line, ROI or paper PnL. No projection bundle, so no MAE. One slate carries no statistical weight.
- **Updated** `concepts/dfs-lineup-portfolio-recap.md`, `entities/tools/ceminidfs.md`, `entities/platforms/fanduel.md` — reciprocal links.
- **Index** — 2026-12-06 section row.
- Not archived.
- Routing: CeminiDFS.

## [2026-12-08] ingest | Event Horizon ep. 44 — Nevada GCB chairman Dreitzer (2026-12-07)

- `sources/substack-event-horizon-ep44-nevada-gcb-dreitzer-2026-12-07.md` — **new**. Free RSS teaser. CFTC final rule amends Reg 40.11 and adds Appendix F to Part 40 (enumerated activities; public-interest screen). Separate CFTC proposed retail rule (marketing, incentives) is open for comment, not law.
- Records state actions: Judge Shelby denied a CFTC/DOJ TRO against Utah enforcement; California sued Kalshi; Webull exits Ohio sports event contracts on 16 December. Volume panel: Kalshi 7-day 29.1B USD.
- The final rule does **not** resolve preemption; lawyers say SCOTUS must. Tagged `[NEEDS VERIFICATION 2026-12-08]`.
- **Updated** `entities/platforms/kalshi.md`, `entities/platforms/polymarket.md` — reciprocal links.
- **Index** — 2026-12-08 section row.
- Not archived. No file moved.
- Routing: wiki-only. Reference for the regulatory state. No brief.

## [2026-12-08] ingest | Event Horizon — Kalshi opposes SCOTUS review, Nevada seeks it (2026-12-08)

- `sources/substack-event-horizon-kalshi-scotus-brief-2026-12-08.md` — **new**. Public post. Circuit split: Third Circuit = federal exclusive; Sixth and Ninth = states may interfere.
- Kalshi filed a brief asking SCOTUS to deny New Jersey's petition and GVR the Sixth and Ninth Circuit petitions as not yet ripe. Nevada urged SCOTUS to grant cert in the Crypto.com/NADEX case; 34 state AGs plus DC support it.
- **No SCOTUS ruling exists on 2026-12-08.** All Supreme Court content is briefs and requests. Tagged `[NEEDS VERIFICATION 2026-12-08]`.
- New concept `concepts/pm-federal-state-jurisdiction-2026-12.md` — **new**. Consolidates the circuit split, CFTC rules, and pending petitions.
- **Updated** `entities/platforms/kalshi.md`, `entities/platforms/polymarket.md` — reciprocal links.
- **Index** — 2026-12-08 section row.
- Not archived. No file moved.
- Routing: wiki-only. Reference. No brief.

## [2026-12-08] ingest | Specialists Hold, Generalists Discount — LLM routing auctions (arXiv 2612.08681)

- `sources/arxiv-2612-08681-llm-routing-auctions-specialists-generalists.md` — **new**. **Off-topic shelf entry.** Studies LLM provider pricing as a sealed-bid first-price reverse auction over routing, not prediction markets.
- Verdict: no Kalshi/Polymarket link. Task leaders hold own-task bids, weaker substitutes discount in the tested markets. Fictitious-play equilibria certified by deviation enumeration.
- The one transferable element is method: certify equilibria, do not trust IBR cycle averages.
- No concept page and no entity page created. `related: []`, so no reciprocal edits.
- **Index** — 2026-12-08 section row.
- Not archived. No file moved.
- Routing: none. Skip.

## [2026-12-10] ingest | Event Horizon — House and Senate defense-bill texts disagree on a prediction-market definition

- `sources/substack-rss-event-horizon-2026-12-09-conflicting-defense-bill-texts-raise-questions-a.md` — **new**. Free RSS teaser, full body readable. Published 2026-12-09.
- **Legal posture.** The FY2027 IAA carried a prediction-market definition naming "swaps" over "non-financial future events, such as sports, military actions, and elections" in both House (HR 9624) and Senate (S 4615) versions. In the **NDAA** texts released 2026-12-08 the **House version omits** the definition and the **Senate version retains** it, though both were presented as negotiated.
- **What it would not do.** It would not amend the Commodity Exchange Act. It would give operators an argument in state and tribal litigation, not a preemption ruling. The insider-trading provision is separate, uses a modified CEA swap definition, and names neither sports nor elections.
- **State objection.** PGCB Executive Director Kevin F. O'Toole wrote to two senators and 17 members of Congress opposing the language as creating "serious legal risk".
- **Status.** No reconciled bill and no enactment on 2026-12-10. Tied to a spending patch needed by 2026-12-11. `[NEEDS VERIFICATION 2026-12-10]`
- Updated `concepts/pm-federal-state-jurisdiction-2026-12.md` — defense-bill subsection. Updated `entities/platforms/kalshi.md`.
- **Index** — 2026-12-10 section row.
- Not archived. No file moved.
- Routing: wiki-only. Reference for the regulatory state. No brief.

## [2026-12-10] ingest | Event Horizon — hedging the MLB lockout at 96 cents per dollar of payout

- `sources/substack-rss-event-horizon-2026-12-10-hedging-on-the-mlb-lockout-makes-sense-but-is-it.md` — **new**. Free RSS teaser, full body readable. Published 2026-12-10.
- **Arithmetic recorded as given.** "Season does not start before 30 June" at a displayed 51 cents. A 10,000 USD stake returns about 450 USD. Thin liquidity gives an **effective cost of about 96 cents per 1 USD of payout**. A business covering a 10,000 USD loss must put up more than 10,000 USD, and loses it if the trade is wrong. The "no games played in 2027" leg trades at 26% with more depth but a long lockup.
- **Kalshi answer.** Maker rewards plus block trades at or near current prices. The post accepts the mechanism and still rejects the capital-efficiency claim for small businesses.
- **Judgement.** A market can be economically meaningful and still unusable as a hedge. The hedging arithmetic is the reusable content. **No lockout and no season start has occurred on 2026-12-10** `[NEEDS VERIFICATION 2026-12-10]`.
- New concept `concepts/pm-hedging-cost-and-liquidity.md` — displayed versus effective price, premium-to-exposure ratio, pre-trade checklist. Updated `entities/platforms/kalshi.md` — Dec 2026 product and volume subsection.
- **Index** — 2026-12-10 section row.
- Not archived. No file moved.
- Routing: wiki-only. Reference. No brief.

## [2026-12-12] ingest | Event Horizon — Congress fights over the prediction-market definition

- `sources/substack-rss-event-horizon-2026-12-11-what-the-hell-is-going-on-in-congress-over-predi.md` — **new**. Free RSS. Published 2026-12-11.
- **Legislative posture, precise.** The definition that names "swaps" and "sports" dates to May 2026 and first appeared in the Intelligence Authorization Act. It is in the **Senate NDAA** text and **not in the House** text. The House NDAA **failed a procedural vote on 2026-12-10**. Senator Hawley will try to strip the language. A report naming Senator Schumer was **denied by his office**. **Nothing is enacted.** `[NEEDS VERIFICATION 2026-12-12]`
- **State track.** Michigan Senate Bill 1252 (Senator Jeff Irwin, seven co-sponsors) would define and tax prediction-market contracts as sports betting. Introduced only.
- **Other items.** Kalshi cites the CFTC final rule in a NY dismissal motion; Blumenthal plans sworn CEO testimony; NCAA's Charlie Baker backs the states; a TIME Person of the Year mispricing (Mamdani 91.1% vs Amodei 2.2% at 07:27 ET).
- **Volume, 2026-12-09.** Kalshi 3.56B USD; parlays 67.4%, sports 10.4%, crypto 18.3%. Seven-day: Kalshi 28.4B, Polymarket US 3.78B, DKeX 1.32B, CDNA 1.18B, Underdog 654.9M, Novig 594.4M, Rothera 447.5M, ProphetX 90.8M.
- Updated `concepts/pm-federal-state-jurisdiction-2026-12.md` with the procedural map and Michigan SB 1252. Updated `entities/platforms/kalshi.md` with a December regulatory and volume subsection. Backlinked the 2026-12-09 source.
- **Index** — 2026-12-12 section row.
- Not archived. No file moved.
- Routing: wiki-only. Reference for the legislative state, not a trading signal.

## [2026-12-13] eval | URL 18 google/or-tools (parallel implementation problem)

- One Gambling item from the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13). The document graded it **Integrate**; Phase-0 downgrades it to a justified-gap question.
- **URL 18 `google/or-tools`** — Phase-0 confirms **Apache-2.0**, **14,628 stars**, pushed 2026-12-13. Mature: CP-SAT, Glop, PDLP, MathOpt. The document's own caveat says "verify existing solver before porting". Phase-0 checked it: `Projects/CeminiDFS/pyproject.toml` already declares `optimize = ["pydfs-lineup-optimizer>=3.6"]`.
- **The parallel implementation problem.** A DFS lineup optimizer is already a dependency. OR-Tools CP-SAT would be a **second solver doing a job the project already assigns**. Two solvers is a maintenance surface, not a capability gain, unless the first demonstrably fails.
- **Downgraded verdict.** Add OR-Tools only if exact multi-threaded 150-max portfolio optimisation with global exposure caps and warm-started late-swap is something `pydfs-lineup-optimizer` demonstrably cannot do. That test is not yet run. Do not write "just add it".
- Files created: `sources/eval-2026-12-13-url-18-or-tools.md`. Backlinks added on `entities/tools/pydfs-lineup-optimizer.md` and `entities/tools/ceminidfs.md`.
- **Index** — 2026-12-13 section row.
- Routing: wiki-only. The gating test belongs to the operator's CeminiDFS rollup; this session does not edit it. No brief, no file moved.

## [2026-12-22] ingest | Event Horizon RSS batch — 7 issues

- **2026-12-14 (Episode 45, Sen. Catherine Cortez Masto).** NDAA definition in limbo; The Hill reports Democrats eye a January delay; three rule votes expected Tuesday. Nebraska AG Mike Hilgers sued Kalshi after voters rejected two online-sports-betting initiatives. Titus and Horsford filed separate CRA resolutions against the CFTC rule (91 Fed. Reg. 80646). Polymarket paid $825,000 and accepted an extended Ontario ban. `sources/substack-rss-event-horizon-2026-12-14-episode-45-prediction-markets-in-congress-with-s.md`
- **2026-12-15 (24 states sue CFTC).** A bipartisan coalition of 24 state AGs sued the CFTC in federal court in Ohio over the December rule. Massachusetts SJC held Kalshi's sports contracts violate state law and remanded to Superior Court. NYC Council held a four-hour hearing; no company raised a hand on suspending users showing addictive behavior; report says NYC 18-20 users were 4% of volume and 17% of losses on Kalshi. Prosecution rested in the Van Dyke trial. `sources/substack-rss-event-horizon-2026-12-15-a-rough-monday-for-prediction-markets-ends-with.md`
- **2026-12-16 (Kalshi fights on two fronts).** Kalshi filed certiorari petitions asking SCOTUS to vacate and remand Sixth and Ninth Circuit losses in light of the new CFTC rule. California AG Bonta moved for a preliminary injunction against KalshiEX. The newsletter reports the NDAA definition "seems dead, for now." Michigan contempt motion settled for $150,000. `sources/substack-rss-event-horizon-2026-12-16-kalshi-fights-on-two-fronts-new-scotus-petitions.md`
- **2026-12-17 (Senate Ag chairman).** Incoming Sen. Sherrod Brown will chair Senate Agriculture, which oversees the CFTC. Reps. Ocasio-Cortez and Riley Moore introduced the No Betting on Patients Act. Nebraska sued OG.com and Underdog; Van Dyke conceded he received classified information. `sources/substack-rss-event-horizon-2026-12-17-cftc-faces-a-potential-headache-from-new-senate.md`
- **2026-12-18 (legislation is coming).** Event Horizon moved to theeventhorizon.news and launched a 2027 legislation tracker. CFTC granted DCM status to Matchbook US. A proposed class action claims Kalshi's clearinghouse sold unregistered securities. Closing arguments began in the Van Dyke trial. `sources/substack-rss-event-horizon-2026-12-18-ready-or-not-prediction-market-legislation-is-co.md`
- **2026-12-21 (Episode 46, Caleb Davies).** Van Dyke convicted of wire fraud, acquitted of misusing classified information and three other charges; no CEA count. New Jersey and Crypto.com reply briefs urge SCOTUS review now. Senate confirmed CFTC commissioners Matthew Rowland and Nathan Anonick and SEC commissioners Kristin Johnson and Steven Levine. `sources/substack-rss-event-horizon-2026-12-21-episode-46-prediction-market-trader-caleb-davies.md`
- **2026-12-22 (no betting on death).** House passed the DEATH BETS Act by voice vote on 2026-12-21; it goes to President Trump. Bill excludes gaming from restricted categories; AGA, IGA, and UNITE HERE warn of litigation use. California sued DraftKings over DFS; Circa Sports is exiting Illinois. `sources/substack-rss-event-horizon-2026-12-22-congress-to-prediction-markets-no-betting-on-dea.md`
- Updated `concepts/pm-federal-state-jurisdiction-2026-12.md` with the 2026-12-14 to 2026-12-22 chronology. Created `concepts/pm-nyc-council-marketing-hearing-2026-12.md`, `concepts/pm-death-bets-act-2026-12.md`, and `concepts/pm-van-dyke-insider-trading-2026-12.md`. Updated `entities/platforms/kalshi.md`, `entities/platforms/polymarket.md`, and the 2026-12-11 source page.
- **Index** — 2026-12-22 section row.
- Not archived. Inbox files left in place. No commit.

## [2026-12-22] ingest | late arXiv paper — 1 gambling paper

- **arXiv 2612.32501, "Learning Mean-Field Games of Optimal Stopping via Entropy Regularization"** (Dianetti, Dumitrescu, Ferrari, Xu), 40 pp. Entropy-regularized continuous-time stopping MFG: best-response map Lipschitz with constant L/λ and contractive if L/λ < 1; actor–critic and direct-boundary learning; under contractivity BR iteration O((L/λ)^n) and fictitious play O(n^{-(1-L/λ)}); under Lasry–Lions monotonicity FP exploitability O(n^-1) and strategy error O(n^-1/2). λ = 1, T = 1 in tests; final deviation gains 0.00291 (AC) vs 0.00483 (DB) with known coefficients, 0.00750 vs 0.00597 in online observed-data learning. **Weak domain fit**: no sportsbook, casino, DFS or prediction-market model; shelf item. `sources/arxiv-2612.32501-learning-mean-field-games-of-optimal-stopping-vi.md`. Created `concepts/optimal-stopping-mean-field-games.md`; backlinked `concepts/gambling-wiki-scope.md`. Index — late arXiv section row. Not archived; no commit.

## [2026-12-30] ingest | arXiv paper — 1 gambling paper

- **arXiv 2612.39450, "FPDou: Mastering DouDizhu with Fictitious Play"** (Zhang et al.), 32 pp. Self-play for three-player imperfect-information DouDizhu grounded in GWFP: Peasants treated as one zero-sum player, L2 regularization for the perfect-training / imperfect-execution gap, one-step GWFP update, alternating on-/off-policy schedule. 4.5 MB CNN (vs 18 MB DouZero); 0.520 WP / 0.100 ADP vs PerfectDou over 10,000 decks (Table 2, p.6); ranks first among 452 Botzone bots. **Weak domain fit**: non-wagering card game, no betting or prediction-market model; shelf item only. Backlinked `concepts/opponent-modeling-imperfect-info.md`. Index — 2026-12-30 section row. Not archived; no commit.

## [2026-12-30] ingest | Event Horizon RSS batch — 4 issues

- **2026-12-23 (SCOTUS Jan. 8 conference).** SCOTUS will consider three prediction-market petitions — New Jersey v. Kalshi, Robinhood v. Nevada, and Crypto.com v. Nevada — at a conference on Jan. 8; a denial would likely show Jan. 11, a grant could come after Jan. 15. Kalshi asks SCOTUS to send the cases back to the appellate courts. The CFTC sued California (13th state sued) to block a state court order against Kalshi's sports event contracts. bet365 filed US trademark applications for bet365Predict and Predict365. `sources/substack-rss-event-horizon-2026-12-23-scotus-to-consider-prediction-markets-petitions.md`
- **2026-12-28 (Kalshi hedging-map story).** Bloomberg Businessweek reported Kalshi's public hedging-business map fell from 325 entries to 27 after owners said they never hedged; Kalshi cited a database coding mistake. Kalshi executives' attacks on the story backfired. Pre-IPO perps put Kalshi at a $36.3bn implied valuation. A federal judge allowed Minnesota to seek Kalshi and Polymarket US contract records. `sources/substack-rss-event-horizon-2026-12-28-why-did-kalshi-make-a-bad-story-worse.md`
- **2026-12-29 (Episode 47: top five of 2026).** List: insider trading cases; the CFTC as prediction markets' biggest proponent; the legal system creates a mess; prediction markets go mainstream; Kalshi as No. 1. WSJ/BetInt: at least 61 new Polymarket accounts bet on a US strike on Cuba on Polymarket.com (international site, not Polymarket US); the DEATH BETS Act would not stop them. SCOTUS considers NJ on Jan. 8; Kalshi's Ninth Circuit petition on Jan. 15. Connecticut DCP denied Kalshi and Novig self-exclusion-list identities. `sources/substack-rss-event-horizon-2026-12-29-episode-47-the-top-five-prediction-market-storie.md`
- **2026-12-30 (Cuba and the Polymarket.com vs Polymarket US dichotomy).** DEATH BETS Act signed into law by President Trump on 2026-12-29; it amends the CEA and does not reach Polymarket's international site. Polymarket.com's Cuba strike market resolved "yes". Bloomberg published a Selig profile; WSJ reported Kalshi market makers "blacklist" winning bettors. A NY federal judge blocked single-stock perpetual futures on Kalshi, Coinbase, and Bitnomial; the CFTC is appealing. `sources/substack-rss-event-horizon-2026-12-30-betting-on-cuba-and-the-dichotomy-of-polymarketc.md`
- Updated `concepts/pm-federal-state-jurisdiction-2026-12.md` with the 2026-12-23 to 2026-12-30 chronology; updated `concepts/pm-death-bets-act-2026-12.md` (signed 2026-12-29; offshore gap), `concepts/pm-van-dyke-insider-trading-2026-12.md` (2026-12-28 aftermath), and `concepts/pm-hedging-cost-and-liquidity.md`. Created `concepts/pm-cuba-strike-markets-polymarket-international-2026-12.md` and `concepts/pm-kalshi-hedging-map-bloomberg-2026-12.md`. Updated `entities/platforms/kalshi.md` and `entities/platforms/polymarket.md`.
- **Index** — 2026-12-30 Event Horizon section row.
- Not archived. Inbox files left in place. No commit.
