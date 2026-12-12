---
title: "eval 2026-12-12 File 1 — uploaded seo-audit.zip (Watch, BUDGET_DECISION_REQUIRED)"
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
| License | **Not found.** `seo-audit/LICENSE` is 1,635 bytes; the exact text was not read |
| Stars / commits / issues | Not found. Uploaded archive; upstream metadata unverified |
| Tier | **Watch** — `BUDGET_DECISION_REQUIRED` |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (manifest only; internal file text unreadable in this run) |

## Narrative

A 27-entry SEO audit skill archive. The manifest was verified; the internal text was not
readable in the evaluation run.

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

The probable upstream `jakezward/seo-audit-skill` advertises 480 SEO and AI-search checks,
an HTML report, a spreadsheet via `openpyxl` and `pillow`, and a fix prompt. These claims
are unverified.

### The Gate #6 block — 2026-12-12

The cost-ceiling gate (#6) blocks promotion to Extract or Integrate. The evaluation could
not read the archive contents. Without them, the runtime billing model is unknown. Two
questions are open:

- Does `crawl.py`, `data-recipes.md` or `how-to-fetch.md` require a paid API key or a
  metered SERP or LLM call?
- Does `seo-audit/LICENSE` grant a permissive licence?

The report also flags probable third-party packages (`openpyxl`, `pillow`). Those are
outside the preferred pure Python 3.12 standard library.

### Why Watch

- **Real structural overlap.** `crawl.py`, `not-issues.md`, `scoring.md`,
  `checks-pages.md` and `ai-readiness.md` cover an on-page crawler, false-positive
  suppression and a GEO/AEO AI-readiness rubric. The shipped SEO collector has telemetry,
  SQLite history and deterministic Markdown tickets, but lacks these three.
- **Blocked.** The licence and the API cost model are unverified, so no promotion is safe
  yet.

### How to unblock

Unblocking needs a local unzip and a grep for API keys and third-party imports. That work
belongs to the operator, who holds the inbox file. Suggested checks:

- `unzip -p seo-audit.zip seo-audit/LICENSE` to read the licence text.
- `unzip -d /tmp/<dir> seo-audit.zip` and grep the scripts and `data-recipes.md`,
  `how-to-fetch.md` for `API_KEY`, `TOKEN`, `SECRET`, paid provider names, and `import`
  lines.
- `gh repo view jakezward/seo-audit-skill --json name,licenseInfo,stargazerCount,pushedAt,url`
  to confirm upstream provenance and licence.

Keep `fix_prompt.py` behind a human gate. It must never auto-mutate live DNS, Cloudflare or
published copy.

See `@concepts/generative-engine-optimization.md` for the AI-search subject area.
