---
title: "CeminiParlays Sunday slate packet — NFL Week 13, 6 December 2026"
type: source
related:
  - concepts/parlay-and-correlated-bets.md
  - entities/tools/ceminiparlays.md
  - sources/operator-parlays-slate-2026-11-29.md
  - sources/operator-dfs-slate-2026-12-06.md
  - concepts/nfl-weekly-slate-hub-workflow.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | CeminiParlays Sunday Wk13 slate packet 2026-12-06 |
| Author | Operator working file (CeminiParlays desk) |
| Type | Operator document, .docx, read-only packet bundle |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/parlays-slate-2026-12-06.docx` |
| Retrieved | 2026-12-06 (file timestamp 2026-12-05 17:50) |
| Slate date | 2026-12-06 (Sunday daytime) |
| Read status | skimmed (packet, weather, injury, QB tiers, scheme card, Q4 RB, gaps) |

## Narrative

### What it is

The CeminiParlays packet for NFL Week 13. It covers the 11 Sunday daytime games. It bundles 11 files: `packet.md`, `scheme.md`, `scratches.md`, `environment.csv`, `environment_odds_2026-12-06.csv`, `excluded_rbs` (CSV and MD), `q4_rb_checkdown` (CSV and MD), `qb_starters` (CSV and MD) and `quarter_script_2026-12-06.csv`. [Source: parlays-slate-2026-12-06.docx]

The packet is read-only. No book was opened and no slip was placed. Every hard-exclude rule fires before a leg can enter a slip. The default platform is Hard Rock.

### Slate

Eleven in-scope games: seven at 1:00 PM ET, two at 4:05 PM ET and two at 4:25 PM ET. Three games are out of scope and listed only: Thursday Night (final), Sunday Night (HOU@PIT) and Monday Night (DAL@SEA). There was no Saturday game.

The ESPN scoreboard API is the primary schedule source. NFL.com Week 13 is the second source. All 11 games match on teams, day and kick time.

### Weather rule

NWS `api.weather.gov` is primary for the kickoff hour. Open-Meteo is the second read. A wind speed at or above 10 mph adds a review note to `pass_yds` and `first_td` legs. The legs stay in place.

Three NWS versus Open-Meteo wind gaps of 4 mph or more are kept as disagreement notes: DET@ATL (15 vs 10.8), CIN@CLE (14 vs 7.4) and WSH@TEN (15 vs 9.9). No official roof-closed call exists for Mercedes-Benz Stadium (ATL) or State Farm Stadium (ARI), so both stay exposed.

### Roster and injury rules

The NFL.com Week 13 report is primary. ESPN injuries and the ESPN club rosters are second reads. Depth-chart prop-relevant tally: active 197, dnp 1, ir 1, limited 5, out 15, q 23. Forty-five prop-relevant names carry a flag; 16 are hard excludes and 29 are flagged only.

### Starting QBs

CONFIRMED 20 of 22, CONFIRMED_CLUB_NEWS 2, CLAIMED 0. The two club-news starters are Spencer Rattler (NO, for the injured Tyler Shough) and Kedon Slovis (ARI, Carson Beck inactive). Tommy DeVito starts for New England. Questionable starters are Michael Penix Jr., Joe Burrow, Brock Purdy and Justin Herbert. Every listed backup is a hard exclude on QB-linked legs.

### Scheme card and leans

Every edge is `[TENTATIVE]`, from one public stat source. Spreads and totals are ESPN public DraftKings lines, `CLAIMED`, single source. No sportsbook price and no American odds were read. No odds were invented.

The top three ranked scheme edges:

- **DET@ATL:** DET pass offense versus the ATL pass defense. DET 263.5 pass yds/g (rank 3); ATL allows 234.1 (rank 28). Lean: DET `pass_yds` / `rec_yds` OVER. Jared Goff CONFIRMED.
- **SF@NYG:** SF rush offense versus the NYG run defense. SF 135.2 rush yds/g (rank 7); NYG allows 123.5 (rank 23). Lean: SF lead-back `rush_yds` OVER (Christian McCaffrey).
- **JAX@CHI:** JAX pass offense versus the CHI pass defense. JAX 245.4 pass yds/g (rank 9); CHI allows 224.4 (rank 21). Lean: JAX `pass_yds` / `rec_yds` OVER. Trevor Lawrence CONFIRMED.

Do-not-bet rows: weather unknown or roof unsettled (ATL, ARI); a Questionable starter or game-time decision; and an indoor or SoFi mis-tag.

### Q4 RB checkdown and quarter script

The Q4 RB table ranks 62 rows. Tag counts: `TRAIL_BLOWOUT_Q4_REC_CANDIDATE` 6, `BLOCKED_RB2_HURRYUP_FADE` 7, none 49. Nineteen RBs are excluded before ranking on hard status.

Quarter-script `total_q3` UNDER candidates are PHI@ARI (8.45), CAR@MIN (8.86) and CIN@CLE (9.05). These are estimates with no book total_q3 line to compare.

### Gaps the packet records

- No generated CeminiParlays `environment.csv` or status file exists on the box for this slate. Only the desk reference copy was written. No repo was written.
- No official roof-closed call for ATL or ARI as of Saturday 5 December 2026, 4:48 PM ET.
- ESPN per-game rosters return 404 before kickoff, so the practice-squad elevation check is skipped (NO_EVIDENCE) for all 11 games.
- The NFL.com schedule gameTime JSON is mis-parsed by the desk parser. Only the rendered labels are used as the second source.
- Spreads and implied totals are ESPN public lines, single source. No Hard Rock price was read.

### Reuse value

High as a packet template. The reusable parts are the two-source kick check, the weather rule with its second read, the three-tier injury hierarchy, the QB confirmation tiers, the Q4 RB checkdown table and the quarter-script estimates. The individual leans expire after the slate.

Routing: CeminiParlays. This is same-game-parlay and parlay EV work. It is not DFS lineup work.
