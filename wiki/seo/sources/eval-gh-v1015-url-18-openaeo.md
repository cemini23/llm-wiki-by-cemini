---
title: "wespreadjam/openaeo — AEO/GEO audit framework (Extract)"
type: source
related:
  - concepts/generative-engine-optimization.md
  - concepts/geo-visibility-measurement.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | wespreadjam/openaeo |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki GitHub Repo Evaluation (batch 2026-12-06) |
| URL | https://github.com/wespreadjam/openaeo |
| License | MIT (claimed; Phase-0 not run) |
| Stars / commits / issues | 898 stars per the GitHub org page (third-party trackers report 942–964 stars and 103–106 forks); code updated 1 Dec 2026; 0 open issues; 5 open PRs |
| Tier | **Extract** |
| Harness verdict | NONE — do not install the Claude Code plugin |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

openaeo is an open-source Answer Engine Optimization (AEO) and Generative Engine Optimization (GEO) audit framework. The evaluation calls it the top Priority #1 product win in this batch. It grades the item **Extract**, not Integrate. The code is read and copied into our own collector. The vendor package is not installed.

### What the evaluation says the repository ships

- Zero-dependency Python 3 standard-library helper scripts: `site_check.py`, scoring scripts, and `test_scripts.py`. `[NEEDS VERIFICATION 2026-12-06]`
- A 10-step `SKILL.md` workflow plus Claude Code plugin metadata.
- A `knowledge/` library: methodology guides, 8 playbooks, and case studies distilled from about 40 audits.
- Audit outputs: `aeo/results.json` (brand vs competitor recommendations), `aeo/accuracy.md` (wrong-fact trace), and `aeo/site-check.json` (technical crawlability).

### What to extract

The extraction target is a read-only weekly collector in `Projects/seo-pulse`. The collector runs on Python 3.12 plus SQLite under launchd. It covers four portfolio domains: flavororigins.com, youratto.com, guruwatcher.com, and outlierweekly.com. It writes human-gated Markdown action tickets. seo-pulse has a hard ban on auto-mutation.

Two parts are extracted:

1. **The technical AEO/GEO crawlability checks** from `site_check.py`:
   - robots.txt rules that block AI crawlers
   - Cloudflare and CDN AI-bot blocks
   - JavaScript-only text rendering detection
   - `llms.txt` presence
   - schema, canonical, and noindex validation
   - sitemaps
2. **The structured AEO JSON scoring schema**, with these fields: mentions, citations, recommendations, rank, and share of voice. `[NEEDS VERIFICATION 2026-12-06]`

### What to strip

The evaluation is explicit. The vendor's commercial layer is not part of the extraction. Remove all of it:

- the Jam SaaS upsell note
- the ad footer
- the manual paste pack
- the manual, single-pass plugin wrapper

The plugin wrapper is the main reason the tier is Extract and not Integrate. The plugin gives no scheduled SQLite history. The harness verdict is NONE, and a global install adds plugin bloat for a domain task.

### Gap beaten

`Projects/seo-pulse` already collects GSC, Bing, PSI, Cloudflare GraphQL, and IndexNow telemetry into SQLite. It has no deterministic AEO/GEO technical crawler. It has no structured AEO scoring schema and no wrong-claim audit tickets. openaeo fills both gaps.

### Phase-0 result — 2026-12-06, PASS with a constraint

| Check | Result |
|---|---|
| LICENSE file | **MIT confirmed** via the GitHub API licence field |
| Dependency tree | **Zero-dependency confirmed by reading the imports directly.** `skills/openaeo/scripts/site_check.py` (22,186 bytes) imports `argparse`, `gzip`, `json`, `re`, `ssl`, `sys`, `urllib.error`, `urllib.request`, `zlib`, `html.parser`, `urllib.parse`. No third-party import at all |
| Local-first | The only network call is to the URL being audited |
| **ISDOW commercial drift** | **Present, and this is the finding that matters.** `skills/openaeo/scripts/jam_handoff.py` is a handoff to the vendor's paid SaaS, and `.claude-plugin/` (`marketplace.json`, `plugin.json`) makes the repo an installable Claude Code plugin |
| Parallel implementation | seo-pulse has no AEO or GEO crawlability check today — no conflict |

**The commercial layer sits directly beside the useful script.** `jam_handoff.py` is stdlib-only and writes a JSON payload rather than calling out, so it is a manual handoff rather than hidden exfiltration. That is a smaller problem than it could have been, but it is still the vendor's revenue path and it is not part of the extraction.

**Constraint.** Extract only. Take the crawlability checks and the scoring schema; leave `jam_handoff.py`, `.claude-plugin/`, the ad footer and the paste pack. seo-pulse is a Python collector pipeline, not a plugin host.

Still open, and narrowed to what the extraction actually needs:

- the AEO JSON scoring schema fields — mentions, citations, recommendations, rank, share of voice `[NEEDS VERIFICATION 2026-12-06]`. Confirm the field names before writing the collector
- user-agent and rate-limit etiquette, and proof the scripts never mutate live site files or Cloudflare rules `[OPEN QUESTION 2026-12-06]`

### Business risk

The repository is very young. It was created on 29 Nov 2026. It has 3 contributors and no tagged releases. It also serves as lead generation for Jam's paid SaaS. Do not take an upstream plugin dependency. Read the code, copy the checks into seo-pulse, and own the copy.

For the subject area, see `@concepts/generative-engine-optimization.md` and `@concepts/geo-visibility-measurement.md`.

## Dead Ends

Do not install the Claude Code plugin or the manual paste pack. Do not accept the vendor's scoring numbers without a local run. Do not let any extracted check write to a live site or a Cloudflare rule; the collector stays read-only and human-gated.
