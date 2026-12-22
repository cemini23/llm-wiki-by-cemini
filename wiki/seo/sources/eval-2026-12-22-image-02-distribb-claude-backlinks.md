---
title: "eval 2026-12-22 Image 2 — @borjafat X post: Claude backlinks via Distribb SEO plugin (Context)"
type: source
related:
  - concepts/geo-paid-placement-networks.md
  - concepts/citation-building.md
  - sources/eval-2026-12-08-url-13-distribb-io.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | X post screenshot — borja (@borjafat), Claude backlinks via Distribb SEO plugin |
| Source type | Uploaded image — X/social post screenshot, evaluated in the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22). This item is a section of that batch document |
| URL | No URL — Image 2: borja (verified) @borjafat. Timestamp and engagement counts not visible `[ILLEGIBLE / CROPPED]` |
| Licence | N/A — screenshot; the Distribb platform is proprietary paid SaaS |
| Stars / commits / issues | N/A / N/A / N/A |
| Tier | **Context** — brief action `WIKI_ONLY_NO_BRIEF` |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What the post claims

The screenshot gives a four-step backlink playbook. It opens with a claim: "SE Ranking studied 129,000 websites. the strongest sign ChatGPT would cite a site was how many other sites linked to it." It tells the reader to open Claude Settings → Plugins → Browse plugins → search "SEO" → add the Distribb Plugin.

1. Turn on the plugin link exchange. Your articles link to network sites, and 3–5 links a month link back.
2. Register free on SAM.gov as a US small business ("All Awards", small business box). The SBA Small Business Search profile then links to your site. Claude fills the form; you sign.
3. Give Claude a competitor's broken backlinks report from Ahrefs. Pick the top dead page, write a replacement, and draft an outreach email.
4. Ask Claude to find "best of" lists that name competitors but not you, and draft pitches. The post claims a 1–5/100 reply rate and cites Ahrefs: "Ahrefs asked ChatGPT what to buy 750 times. 43.8% of the pages it cited were lists like these."

### Independent verification in the document

Distribb is real. It is listed in Claude's connector directory at https://distribb.io/mcp, with OAuth 2.0 plus PKCE, 44 tools of which 25 are read-only. It also has a ChatGPT app and a CLI skill `Bomx/distribb-skill` that needs `DISTRIBB_API_KEY`.

It is paid cloud SaaS. The Pro tier text shows "9 first month promo, 3-day free trial" and the cost line names Pro at $97/mo. Accelerator is $495/mo (crossed out from $990). Multi-site discounts are 10% (2+ sites), 15% (5+), 20% (20+). OAuth grants view, edit, and publish rights over articles, Search Console, GBP reviews, and the backlink exchange ("3 to 5 links a month, on autopilot"). The CLI skill also includes `/gov-backlinks` for SAM.gov, the SBA listing, and state vendor portals.

### Verdict — Context

The document rejects the plugin. It is a cloud-locked paid service with automated link exchange. It exposes flavororigins.com and youratto.com to link-scheme penalty risk. It also requests broad OAuth write and GSC scopes.

Workflows 3 and 4 are kept only as manual PR notes. Do not connect the Distribb OAuth MCP or any automated link exchange. This matches the rejection of @sources/eval-2026-12-08-url-13-distribb-io.md and the link-spam pattern in URL 2.

### Limits

- Unverified claims `[CLAIMED — unverified]`: the SE Ranking 129,000-site study, the Ahrefs 750-query 43.8% figure, and the 1–5/100 reply rate. `[NEEDS VERIFICATION 2026-12-22]`
- Not retrieved: SAM.gov and SBA eligibility, public-disclosure burden, annual upkeep, and link attributes (dofollow vs. nofollow). `[NEEDS VERIFICATION 2026-12-22]`

## Snippets

> "SE Ranking studied 129,000 websites. the strongest sign ChatGPT would cite a site was how many other sites linked to it." — borja (@borjafat), X post screenshot (Image 2). [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "3 to 5 links a month, on autopilot" — Distribb backlink exchange description, as quoted in the document. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]

> "Automated cross-site link exchanges carry significant risk under Google's spam policies targeting manipulative link exchanges" — Dual-Track Multi-Wiki Asset Evaluation.docx, Image 2. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx]
