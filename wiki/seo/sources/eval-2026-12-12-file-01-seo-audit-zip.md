---
title: "eval 2026-12-12 File 1 — uploaded seo-audit.zip (Extract, clean-room only; Gate #4 FAIL)"
type: source
related:
  - concepts/generative-engine-optimization.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | seo-audit.zip (seo-audit skill archive) |
| Source type | Uploaded file — ZIP skill archive, evaluated in the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | `uploaded:seo-audit.zip`. 242,363 bytes compressed, 579,182 bytes uncompressed. Probable upstream: https://github.com/jakezward/seo-audit-skill via jakeward.io/audit (unverified) |
| License | **CC BY-NC-SA 4.0** with an additional permission — **Gate #4 FAIL**. Read verbatim 2026-12-12 |
| Upstream | `jakezward/seo-audit-skill` · licence field "Other" · **5 stars** · pushed 2026-12-11 |
| Tier | **Extract** — clean-room, re-derive from primary vendor docs. **Gate #4 FAIL; Gate #6 PASS** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | read (manifest + LICENSE + scripts imports + four references, read-only, nothing executed) |

## Narrative

A 27-entry SEO audit skill archive. The manifest was verified in the evaluation run; the
internal text was read in a separate read-only audit on 2026-12-12, which is what the
Gate #4 and Gate #6 results below record.

| Entry | Size (bytes) |
|---|---|
| `seo-audit/SKILL.md` | 28,919 |
| `seo-audit/LICENSE` | 1,635 |
| `seo-audit/assets/report.html` | 178,185 |
| `seo-audit/scripts/crawl.py` | 20,176 |
| `seo-audit/scripts/build_workbook.py` | 23,872 |
| `seo-audit/scripts/build_doc.py` | 25,626 |
| `seo-audit/scripts/fix_prompt.py` | 8,641 |
| `seo-audit/scripts/get_logo.py` | 5,868 |
| 15 reference files | from 5,261 to 54,747 |

The largest reference files are `ai-readiness.md` (54,747 bytes), `checks-access.md`
(42,175), `checks-pages.md` (34,467), `checks-trust-and-site-types.md` (30,815) and
`example-report.json` (24,148). Others include `checks-experience.md`,
`report-components.md`, `how-to-fetch.md`, `data-recipes.md`, `report-data.md`,
`not-issues.md`, `checks-ai.md`, `scoring.md`, `worked-example.md` and `platforms.md`.

The upstream `jakezward/seo-audit-skill` advertises 480 SEO and AI-search checks, an HTML
report, a spreadsheet via `openpyxl` and `pillow`, and a fix prompt. **Verified 2026-12-12:
the archive carries 457 distinct check IDs**, and the `openpyxl` and `pillow` dependencies
are both real and both confined to the report builders.

### Gate #4 — licence: **FAIL**, read-only audit 2026-12-12

`seo-audit/LICENSE` was read verbatim. It is **Creative Commons
Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**, with an
additional permission under section 2. Copyright 2026 Onsite (https://onsite.so).

That fails on two independent grounds. **NC** (NonCommercial) and **SA** (ShareAlike) are
both excluded by name from this workspace's allowlist, which is MIT, Apache-2.0, BSD, CC0
or CC BY 4.0 only.

The additional permission is generous but does not rescue it. It allows use at a company
and delivery of paid client work, and it lets the operator own the outputs with no credit.
It explicitly does **not** allow selling, licensing or charging for access to the skills
themselves, a changed version of them, or republishing them under another name.

Two further facts recorded for completeness:

- **Third-party carve-out:** the HTML report templates embed **Geist and Geist Mono**
  (Vercel) under **SIL OFL 1.1**, not the CC licence.
- **Upstream maturity:** `jakezward/seo-audit-skill`, licence field "Other", **5 stars**,
  pushed **2026-12-11** — one day before this audit. Five stars and one day is not
  maturity by any reading.

### Gate #6 — free API and zero paid keys: **PASS**, with a drift note

Searched `scripts/`, `references/data-recipes.md` and `references/how-to-fetch.md` for
Ahrefs, Semrush, DataForSEO, Firecrawl, SerpAPI, Serper, Moz, Majestic, Similarweb,
OpenAI, Anthropic, `api_key`, `apikey`, `bearer` and `token=`.

- **Zero paid providers. Zero API keys.**
- **Zero telemetry.** No analytics, beacons, Sentry, PostHog or Segment calls. The only
  `TRACKING` string in the code is a regex that *strips* `utm_` and `gclid` parameters —
  the opposite of telemetry.
- Outbound hosts are four: `onsite.so`, `www.google.com` and `icons.duckduckgo.com` for
  favicon fetches, and `example.com` as a placeholder.

**Commercial drift, and it is deliberate.** `build_doc.py` carries
`"offer_href": "https://onsite.so/#pricing"`, and `build_workbook.py` writes hardcoded
**"Unlock all of these"** rows into the generated workbook. Every report the tool produces
carries the vendor's sales pitch. That is not a key requirement, so Gate #6 passes as
stated — but it is the same class as `jam_handoff.py` in `openaeo`, and it must not travel
into anything we build.

### Dependencies — **not** zero-dependency

`build_workbook.py` and `fix_prompt.py` import `openpyxl`; `build_workbook.py` and
`get_logo.py` import `PIL`. Both sit inside `try` blocks, so the report-building path is
optional. `crawl.py` is genuinely standard library only.

### Prompt injection — none found

Zero hits for instruction-shaped phrases across `SKILL.md` and every reference file.

### What the archive actually contains

**457 deterministic checks** across the `checks-*.md` files. `not-issues.md` is an
anti-noise list citing Mueller, Illyes and Google's 2026 guidance for what *not* to flag.
`scoring.md` carries a severity model with explicit scaling rules. `ai-readiness.md` holds
a per-surface matrix of which robots.txt directive controls which AI answer surface, dated
to December 2026 and carrying its own `[unverified]` flags.

### Why Extract, and the standing clean-room rule

The archive cannot be Integrate — the licence forbids it. Extraction is defensible for one
narrow reason: **the facts are not copyrightable.** Which directive controls
Google-Extended rather than `OAI-SearchBot` or `Claude-SearchBot` is a fact about vendor
behaviour, and a fact can be re-derived from the vendor's own documentation whatever
licence a page describing it carries.

**The archive is permanently sealed for implementation.** Copy no files, no prose, no check
IDs and no scoring tables. ShareAlike would try to pull this repository's licensing along
with any lifted text, and the prose is Onsite's regardless. Re-derive from primary vendor
documentation and write our own words.

**Rejected outright:** the `openpyxl` and `PIL` report builders, `fix_prompt.py`, the
`onsite.so` upsell, and any global `SKILL.md` install.

See `@concepts/generative-engine-optimization.md` for the AI-search subject area.
