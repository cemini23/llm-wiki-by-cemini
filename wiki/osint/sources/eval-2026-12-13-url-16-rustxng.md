---
title: "eval 2026-12-13 URL 16 — sahenjp/rustxng (Rust SearXNG metasearch sidecar, Context)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | sahenjp/rustxng |
| Source type | URL — GitHub repository. Section "URL 16" inside the batch evaluation document (batch 2026-12-13) |
| URL | https://github.com/sahenjp/rustxng |
| License | **AGPL-3.0-or-later**, verified in the repository `NOTICE` file |
| Stars / commits / issues | **941 stars** (up from 471 on 2026-11-02; repository created 2026-10-18). Active November–December 2026; v0.26.0 released 2026-11-01. Issue #63 observed |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

### What it is

A self-hosted, SearXNG-compatible metasearch and grounding engine in Rust (axum, tokio,
reqwest, scraper). One request returns ranked JSON, an MCP response, or full page text. It
ships prebuilt Apple Silicon (`aarch64-apple-darwin`) and Linux/Windows binaries with SHA-256
checksums. Built-ins include default SSRF checks, response caching, OpenMetrics `/metrics`,
`/healthz`, bot rate limiting, and idle timeouts for sidecars.

### Why it stays Context

- **Copyleft.** AGPL-3.0-or-later. Gate #4 blocks both Integrate and HARNESS_PILOT. A
  modified version served over a network triggers the Section 13 source-offer obligation.
- **Age.** The repository is under two months old (created 2026-10-18).
- **Sidecar footprint.** It adds a persistent local HTTP/MCP search daemon. It does not cut
  tokens, improve routing, or convert prose into checks.
- **No gap.** seo-pulse runs deterministic official free APIs (GSC, Bing, PSI, Cloudflare,
  IndexNow) in Python 3.12 stdlib, not fragile upstream scraping.

Keep it as the lightweight Rust alternative to Docker SearXNG if an isolated local research
metasearch sidecar is ever wanted. Upstream search engines rate-limit and CAPTCHA-block
self-hosted scrapers, so expect breakage.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The root README fetch failed. Licence, architecture, and
  release binaries are confirmed through `NOTICE`, `docs/AGENT-SETUP.md`, and independent
  technical reviews.
