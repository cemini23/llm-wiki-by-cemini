---
title: "SEOmator SEO Audit — local 398-rule technical SEO engine (Integrate)"
type: source
related:
  - concepts/on-page-seo-local.md
  - concepts/schema-markup-local.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | seo-skills/seo-audit-skill — SEOmator SEO Audit Tool & Skill (`@seomator/seo-audit` v8.0.1) |
| Source type | URL — GitHub repository and npm package, evaluated in the Multi-Wiki Repo and Prompt Evaluation v10.15 |
| URL | https://github.com/seo-skills/seo-audit-skill |
| License | MIT (claimed; Phase-0 not run) |
| Stars / commits / issues | about 1k stars (114 forks on the seo-skills org page); 22 npm releases through v8.0.1; vendor blog cites 39,884 downloads across 22 versions since 23 Jan 2026; last release commit `f43ba12` on 19 Nov 2026; 1 open issue, 1 open PR |
| Tier | **Integrate** |
| Harness verdict | NONE — use the stateless CLI only; do not add the MCP server or the skill globally |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

A deterministic technical SEO audit engine. It is TypeScript on Node.js 20.18.1 or later, published as `@seomator/seo-audit@8.0.1`, released 19 Nov 2026. It runs 398 audit rules across 20 categories: core SEO, performance and Core Web Vitals through the local system Chrome, Chromium, or Edge with Playwright, security headers, JSON-LD schema, JS rendering, mobile-first parity, accessibility, and AI readiness.

The tool ships through five interfaces that share one local SQLite database at `~/.seomator/audits.db`: a CLI (`seomator audit`, `seomator crawl`, `seomator compare`), an Electron desktop app, a local dashboard (`seomator serve` on `127.0.0.1:7360`), a Claude Code skill, and an MCP server (`seomator mcp`).

**Use the stateless CLI only.** The evaluation sets the harness verdict to NONE. Do not add the MCP server or the skill to the global workstation harness. Call the CLI as a pinned subprocess from project scripts and CI.

### Why it is graded Integrate

The tool beats a specific gap in the shipped stack. `Projects/seo-pulse/` collects external API telemetry (GSC, Bing, PSI, Cloudflare GraphQL, IndexNow) into SQLite, but it has no deterministic local crawler for on-page checks, rendered DOM, mobile parity, and JSON-LD with deploy diffing. `Projects/Atlas101/` has build-time Zod depth gates, but it has no post-build rendered technical SEO gate.

The integration play is a read-only subprocess collector inside the seo-pulse weekly launchd runs, plus `seomator audit --staging` and `seomator compare` in the Atlas101 cartridge deploy CI.

### Differentiators worth recording

- **Deterministic exit codes** for CI: 0 pass, 1 gate failed, 2 error.
- **Deploy diffing** with `seomator compare`, which shows pre-deploy against post-deploy results.
- **Page-score caps.** A noindex or robots.txt block caps the page score at 20. An empty page caps it at 30. A page under 20 words caps it at 49.
- **`--staging` waiver.** The waiver relaxes the caps and produces a launch checklist.
- **Weight-0 honest unmeasured reporting.** The tool never fakes a pass when `--cwv` or `--crawl` is skipped. It reports the check as unmeasured.
- **Built-in SSRF protection.** It refuses private and loopback hosts by default. `--allow-private` is the opt-in for a local preview.
- **Prompt-injection warnings** on scraped page strings.
- **`--format llm` XML output.** `SKILL.md` states it is 50–70 percent smaller than JSON. The founder's 22 Nov 2026 vendor blog reports an 81.6 percent reduction on seomator.com (38.6 KB against 209.5 KB).
- **Custom project rules** through `seomator.toml`.

### What is unverified

**Phase-0 has not run.** Three load-bearing claims come from the evaluation and are not checked against the repository:

- the MIT licence;
- the 398-rule count across 20 categories;
- the 50–70 percent `--format llm` size reduction (the 81.6 percent figure is a vendor blog claim).

Treat all three as claimed, not confirmed. `[NEEDS VERIFICATION 2026-12-06]`

The evaluation also records a version discrepancy. The GitHub short description still says "332 audit rules". The v8.0.1 README, `SKILL.md`, and `AGENTS.md` say 398. The 398 figure is the current documentation claim. The public description lags.

The exact Node 20.18.1+ requirement and Chrome detection on the macOS launchd environment are also unchecked. The bake-off gate is `seomator self doctor` plus `seomator audit https://flavororigins.com --cwv --format json`, and a `--staging --allow-private` run on a local preview. `[NEEDS VERIFICATION 2026-12-06]`

### Business risk

The tool adds a Node.js runtime beside the seo-pulse Python 3.12 core. Pin the exact `@seomator/seo-audit@8.0.1` version in automation. Treat every scraped page string inside the `--format llm` XML as untrusted data, to prevent indirect prompt injection.

A third-party comparison (awesome-claude-seo-skills) appears to conflate `JeffLi1993/seo-audit-skill`, which needs a Google PSI key for full audits, with this SEOmator CLI. They are different projects.

See `@concepts/on-page-seo-local.md` for the on-page practice the crawler checks, and `@concepts/schema-markup-local.md` for the JSON-LD rules.
