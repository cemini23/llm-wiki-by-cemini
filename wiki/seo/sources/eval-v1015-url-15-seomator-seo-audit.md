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

### Phase-0 result — 2026-12-06

Phase-0 ran against the **installed package** `@seomator/seo-audit@8.0.1` in `Projects/seo-pulse/node_modules`, on Node v24.13.0.

| Claim | Result | Evidence |
|---|---|---|
| MIT licence | **[CONFIRMED]** | `node_modules/@seomator/seo-audit/LICENSE` read directly: "MIT License, Copyright (c) 2024-present SEOmator". `package.json` `license` field: `MIT`. |
| 398 rules across 20 categories | **[CONFIRMED] 398** | `getRuleCount()` returns **398** and `getAllRules().length` is **398** on the installed build. The CLI help string is built from `getRuleCount()` at runtime, so it is not a stale literal. |
| Local-first, offline | **[CONFIRMED]** | `seomator self doctor` detects local Chrome 158. No cloud account and no recurring SaaS backend. ISDOW commercial-drift check: **PASS**. |
| Exit codes 0 / 1 / 2 | **[CONFIRMED]** | Verified in the seo-pulse Phase-0 run. Skipped checks report `not-measured` rather than a false pass. |
| `--format llm` size reduction | **[TENTATIVE] vendor-claimed** | Not benchmarked locally. `SKILL.md` claims 50–70 percent; the 22 Nov 2026 vendor blog claims 81.6 percent on seomator.com. Both are the vendor's own numbers. Measure before quoting. |

**The 332-versus-398 discrepancy is resolved.** The public GitHub description lags, and the `dist/index.d.ts` comments that mention "around 332" are documentation about a **reporting** count, not the rule registry. One of them explains the source of the confusion directly: the HTML report said 332 while the dashboard said 2,656 for the same audit because the dashboard counted rule-per-page evaluations (332 × 8 pages). The registry itself returns 398. Cite 398.

**One dependency is not on the allowed list, and the policy question is settled.** A scan of the full installed tree found 178 packages: 145 MIT, 13 ISC, 9 BSD-2-Clause, 5 Apache-2.0, 3 BSD-3-Clause, 1 MIT-or-WTFPL, 1 BSD/MIT/Apache triple, and **`axe-core` under MPL-2.0**. MPL-2.0 is weak, file-level copyleft, not GPL or AGPL, and it arrives as a transitive dependency of an audit tool rather than as shipped site code.

**The ruling, recorded 2026-12-06.** The zero-copyleft ban applies strictly to shipped code, bundled assets, open-source terroirkit code, and GIS and data pipelines. Weak file-level copyleft in an **external CI or audit binary** is permitted only when it is **never added to `package.json` or the lockfile**. `scripts/check-licenses.mjs` therefore stays **100% strict with zero exceptions** — no allowlist entry, no carve-out. Because the tool never enters the workspace dependency graph, the gate never sees `axe-core`, and the gate keeps its meaning.

**The constraint this creates.** Call the tool out-of-tree with a pinned version: `npx --yes @seomator/seo-audit@8.0.1`. Never `pnpm add`, never a workspace dependency entry. Adding an exception for `axe-core` to the licence gate would satisfy the gate and destroy it; the policy preserves the gate by keeping the dependency outside its reach.

**launchd PATH.** `/usr/local/bin` is not on the default launchd PATH, so a bare `seomator` call fails from a scheduled job. Fixed in `seo-pulse/deploy/com.cemini.seo-pulse.plist`.

### Business risk

The tool adds a Node.js runtime beside the seo-pulse Python 3.12 core. Pin the exact `@seomator/seo-audit@8.0.1` version in automation. Treat every scraped page string inside the `--format llm` XML as untrusted data, to prevent indirect prompt injection.

A third-party comparison (awesome-claude-seo-skills) appears to conflate `JeffLi1993/seo-audit-skill`, which needs a Google PSI key for full audits, with this SEOmator CLI. They are different projects.

See `@concepts/on-page-seo-local.md` for the on-page practice the crawler checks, and `@concepts/schema-markup-local.md` for the JSON-LD rules.
