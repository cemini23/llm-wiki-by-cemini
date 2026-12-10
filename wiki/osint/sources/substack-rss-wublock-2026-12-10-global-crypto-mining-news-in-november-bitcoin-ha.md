---
title: "Wu Blockchain — Global Crypto Mining News in November: Bitcoin Hashrate Falls About 8% YoY, Core Scientific Plans to Exit Mining"
type: source
related:
  - concepts/bitcoin-mining-economics-2026.md
  - concepts/osint-newsletter-wave-2026-12-10.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Global Crypto Mining News in November: Bitcoin Hashrate Falls About 8% YoY, Core Scientific Plans to Exit Mining by Year-End, etc |
| Author | Wu Blockchain |
| Type | Substack, RSS teaser (31 numbered items, each truncated with a "Read More" link) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-wublock-2026-12-10-global-crypto-mining-news-in-november-bitcoin-ha.md` |
| URL | https://wublock.substack.com/p/global-crypto-mining-news-in-november |
| Published | 2026-12-10 |
| Read status | skimmed — each item keeps its first paragraph and loses its detail |

## Narrative

### Network state in November

| Metric | Value | Date |
|---|---|---|
| Difficulty decline | −9.13% to 134.82 T | 2026-11-14 |
| Difficulty increase | +7.61% to 145.09 T | 2026-11-27, block 977,760 |
| Network hashrate, y/y | about −8% | November |
| Hashrate recovery | nearly 1,100 EH/s | 2026-11-11 to 11-16 |
| 7-day average hashrate | 1,027.69 EH/s, −5 EH/s w/w | late November |
| Difficulty versus peak | 148.36 T, −4.9% below the 155.97 T peak | late November |
| 7-day average hashrate, reported | 1 ZH/s | late November |

The year-over-year decline is the first annual fall since China's 2021 mining ban. Glassnode attributes it to price and profitability, not policy. Hashprice is at an all-time low. [TENTATIVE: secondary citations]

### The West Texas squeeze

Luxor's Hashrate Index gives the cleanest causal chain in the post:

- Average daily power price in West Texas on 2026-11-07 to 11-11 was **$64-122/MWh**.
- Breakeven for a miner at **25 J/TH** is about **$54/MWh**.
- Luxor estimates Texas downtime explains about **71%** of the network hashrate fall.

The number to keep is the spread. When the spot power price passes the breakeven, rational miners switch off, and the network adjusts.

### Revenue, cost and the price gap

| Metric | Value |
|---|---|
| October miner revenue | $1.215bn, an 11-month high |
| Hashprice, 2026-10-01 to 11-01 | $40.24 → $33.18 per PH/s/day (−17.54%) |
| Average hashrate, October | 1,082.24 EH/s; block time 9m 52s |
| JPMorgan estimated production cost | $86,000 per BTC |
| VanEck break-even, S21 XP at $3,459 and $0.08/kWh | about $100,000 average to the April 2028 halving |
| VanEck cash payback by end-2028 | about $116,000 |
| Spot BTC at the time | about $77,500 |

Revenue rose while hashprice fell, because October revenue reflects September hashrate and the price fall came later. The forward compression is the point: at $77,500, the marginal miner is below both the JPMorgan cost and the VanEck break-even.

### Balance sheets

- Miner holdings: **1,190,112 BTC** as of 2026-11-28, down 180 BTC on the week, the lowest since October 2009.
- Listed miners have sold **nearly half** of their BTC since January, to fund a pivot to AI data centers. Names: CleanSpark, Hut 8, American Bitcoin, Cango, Riot, MARA.
- **Core Scientific** is accelerating its exit. The fleet is down nearly 50% since end-2025, mining stops in Q4 2026, and the company becomes an HPC host only from 2027. Q3 hosting revenue was $215m, up nearly 60% q/q, at a 57% EBITDA margin. Contracts total 1.1 GW with CoreWeave and AMD.
- **Riot**: Q3 revenue $181m (+1%), net income $4.03m (from $104m), mining revenue $116m (−28%). Sold 20,264 BTC for about $1.5bn in nine months to fund data-center build. Signed a 15-year, 910 MW lease with an unnamed AI lab at about $28bn; contracted capacity 1,151 MW, about $38bn of revenue.
- **MARA**: Q3 2,247 BTC (+5%), 71.2 EH/s (+18%), revenue $164m (−35%), net income $632m on fair-value gains. Held 34,012 BTC at end-September (−36% y/y); sold 13,597 BTC in October at about $81,039 for about $1.1bn, clearing $750m of loans.
- **CleanSpark**: 199,745 machines at end-September, −42,189 (−17%) y/y; 7,236 BTC in fiscal 2026, −7.9%.
- **BitFuFu**: revenue $37.7m (−79.1%), cloud mining −88.8%, net income $24.9m on $36.5m of fair-value gains; held 1,388 BTC.
- **Canaan**: revenue $14.54m (−90.3%), operating loss $42.88m, net income $7.96m on about $51.94m of non-cash gains; held 1,875 BTC.

The pattern is uniform: operating results are weak, and reported net income comes from marking crypto holdings to market. Read the operating line.

### Pools, exits and security

| Event | Detail |
|---|---|
| F2Pool Kazakhstan | All pool products stopped 2026-11-21; site and accounts off 11-27; main site unaffected |
| Binance Pool | Mined 1 of about 925 blocks in a week, 0.11%; hashrate 26 EH/s (Dec 2025) to 9.2 EH/s (Oct 2026), −65% |
| HashedMax | Ceased all pool operations 2026-11-20 |
| Stratum V1 hijack | Braiins confirms unpaid hashrate diversion; over 1,000 sites dropped in one second; fix is Stratum V2 or TLS with pool authentication |
| Luxor Commander incident | About 64,000 machines, about 13 EH/s redirected to OCEAN, payout addresses swapped; patched in two hours; full compensation promised |
| Bitcoin Core CVE-2025-62861 | TRUC sibling eviction not disabled on reorg replay; versions 28.0-28.2 and 29.0-29.1; fixed in v30.0 |

The two hijack stories share one root cause: the pool protocol has no authentication. Any miner on plain Stratum V1 can be redirected without a key change.

### Zcash

Fortitude Mining and Cypherpunk Technologies together control **29%** of Zcash hashrate: 5.4 GSol/s plus about 4.2 GSol/s against about 33 GSol/s network. Fortitude is taking 3,000 Bitmain machines, about 2.5 GSol/s more. Refundable deposits: $20m and $6m. Cypherpunk targets about 25% of network hashrate and holds 341,859 ZEC, about 2% of supply. The Zcash Community Grants proposal to redirect about 98,000 ZEC was withdrawn; ZCG keeps 8% of new issuance, about 144 ZEC a day.

### Jurisdictions

- **Paraguay**: ANDE lets all preferential miner power contracts expire 2027-12-31, no extension. 944 MW contracted at $44/MWh; about $350m of expected 2026 payments. Engineers propose a 700 MW cap from 2028 with auctions from $56/MWh; a separate 286 MW, 15-year deal went to Kuntur.
- **Norway**: a permit system for data centers, with crypto activity explicitly not counted as social value; Statnett has suspended new grid reservations until 2027-08-01 at the latest.
- **Kyrgyzstan**: Naryn FEZ miners must self-generate or import power and stay off the national grid; fees 0% in year one, 1.5% in year two, 3% from year three.
- **Mexico City**: a proposal for 5-12 years in prison for illegal power use in mining, fines of 1,000-3,000 UMA, and up to 18 years with aggravating factors. Not yet law.
- **Malaysia**: Selangor police destroyed 186 machines on 2026-11-11, within 7,445 evidence items worth about RM1.19m.
- **Kuwait**: 362 machines seized from five homes on 2026-11-29.
- **Russia**: PSB Bank seeks personal bankruptcy for BitRiver founder Igor Runets over about RUB773m.
- **UK**: a proposal to place mining near Scottish transmission bottlenecks to absorb curtailed wind, against about £1bn a year of grid balancing cost. The post notes the balancing cost is not the saving.

### Source inconsistency

Item 6 says hashrate is "approaching its all-time high of 1,038 EH/s", but the same item range and items 1 and 9 report 1,082, 1,100 and 1 ZH/s. One of those figures is wrong, or the ATH refers to a different series. [NEEDS VERIFICATION 2026-12-10]

Check the current state against `@concepts/bitcoin-mining-economics-2026.md`, which holds the prior months' series.

## Snippets

> "From November 7 to 11, average daily electricity prices in the region reached $64–122/MWh, exceeding the estimated breakeven price of about $54/MWh for miners operating at 25 J/TH." — [Source: substack-rss-wublock-2026-12-10-global-crypto-mining-news-in-november-bitcoin-ha.md]

> "Bitcoin's network hashrate is currently down about 8% year over year, marking its first annual decline since China's Bitcoin mining ban in 2021." — [Source: same]

> "Bitcoin miner holdings fell to 1,190,112 BTC as of November 28, down 180 BTC from a week earlier and the lowest level since October 2009." — [Source: same]
