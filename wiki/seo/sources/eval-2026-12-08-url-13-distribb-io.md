---
title: "eval 2026-12-08 URL 13 — distribb.io (Pass, hard ban)"
type: source
related:
  - concepts/geo-paid-placement-networks.md
  - sources/eval-2026-12-22-image-02-distribb-claude-backlinks.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | distribb.io |
| Source type | URL — web page, not a repository. Evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://distribb.io/ |
| License | Proprietary commercial cloud SaaS. No source, no licence grant |
| Stars / commits / issues | Not applicable. Closed service |
| Trust signal | 3.5 TrustScore (3.6 average) on Trustpilot, per the evaluation. Third-party measure |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What the product does

A proprietary cloud "AI SEO agent". Five features, per the evaluation:

1. Automated keyword research
2. AI article writing and publishing
3. An automated **backlink exchange network**
4. AI-search visibility tracking
5. Done-for-you YouTube and social distribution videos

The service is account-locked. The evaluation records a 3.5 TrustScore on Trustpilot.

### Why this is a hard ban, not a low score

Three rules in the shipped stack forbid it. Each one alone is enough:

| Rule | Conflict |
|---|---|
| FlavorOrigins ad-free rule | Automated AI article publishing and paid backlink exchange fill a domain with advertising-shaped content |
| seo-pulse no-mutation rule | The product publishes live content. seo-pulse emits human-gated tickets and never mutates a live page |
| Local-first and zero-cloud-lock rule | The service is a closed cloud account with no export path |

The expected revenue is negative. A backlink exchange is a link scheme. A link scheme puts manual or algorithmic penalties on high-trust domains: flavororigins.com, youratto.com, guruwatcher.com. The downside is not zero, it is a domain-level penalty.

This is not a "wait for maturity" item. It is an anti-pattern to record and avoid.

### What to keep

The page exists as a named rejection. `@concepts/geo-paid-placement-networks.md` covers the wider class: paid placement and link networks in a GEO context. Add this item to that class as a concrete instance.

The three Trustpilot numbers are a third-party measure of customer satisfaction, not of search risk. `[NEEDS VERIFICATION 2026-12-08]` Do not reuse them as a quality claim.

### Implementation notes

- No integration play. No extraction. No pilot.
- If a vendor pitch for this service arrives, cite this page.
