# Cemini OSINT Research Workspace — Schema

This file is the **schema**: it tells you (the LLM) how to operate this workspace. Everything else is either a raw source, a wiki page, or a meta file. Read this on every session start. Active workstreams + open decisions live in `ROADMAP.md`, not here.

## Purpose

Local knowledge hub for OSINT and financial research — a librarian that **manages, curates, and distributes** that knowledge.

- **Manage** — inventory source material; track what's been read, extracted, and shipped
- **Curate** — pull relevant fragments out of raw sources; structure them as interlinked wiki pages
- **Distribute** — route findings to the right consumer:
  - **claude.ai** — context for a conversation, writing task, or general research
  - **CeminiSuite** (laptop git; former Hetzner `/opt/cemini` **deleted 2026-09-18**) — ticker research and strategy notes stay in wiki/briefs unless the operator names a new host

Distribution is a deliberate step, not a default. Stage candidates in `briefs/` first; never push directly to the server.

## Architecture — three layers

1. **Raw sources** — immutable. You read them, never modify them. **Canonical location: `cemini-egress-fi:/opt/cemini-bulk/research/<wiki-id>/`** after ingest (transient drop: `research to be indexed/` before ingest). `[DECOMMISSIONED 2026-06-14]` Old `cemini-librarian` bulk deleted; source pages may still cite `cemini-librarian:` paths as immutable ingest-time provenance.
   - **Drop pattern**: `research to be indexed/` → ingest → `bash scripts/archive_raw_to_egress.sh --wiki-id osint "<file>"` (scp + rm local)
   - **Read pattern**: `ssh cemini-egress-fi cat /opt/cemini-bulk/research/osint/<filename>` or laptop Preview while file is still in inbox

2. **The wiki** — LLM-written, human-read. **Canonical location: laptop `wiki/`** (git). All eight federation wikis live in this one repository under `wiki/<domain>/` — merged **2026-10-14**, see `briefs/2026-10-14_federation-wiki-merge-plan.md`. The seven absorbed repositories are **archived, not deleted**: they are the rollback. Their inboxes were migrated into the merged wiki before decommission. No 24/7 kb-server sync — see `@meta/librarian-decommission-2026-06-14.md`.

3. **The schema** — this file.

Staging/output lives outside the wiki:
- `briefs/` — one-off deliverables ready to ship to claude.ai or CeminiSuite (gitignored)
- `research to be indexed/` — transient drop zone for new raw sources (gitignored)
- `LESSONS.md` — meta-lessons about *how we work* (distinct from `wiki/log.md`)
- `hot.md` — ephemeral session-state cache (gitignored)
- `ROADMAP.md` — active workstreams + open decisions (tracked)

## Deployment boundary — what runs where

One Hetzner server remains (Helsinki cold store + GuruWatcher). Laptop does **research authoring**. Ashburn `cemini-prod` **deleted 2026-09-18**. See `@meta/librarian-decommission-2026-06-14.md` and `@entities/infrastructure/cemini-stack.md`.

- **Laptop** (this workspace) — canonical git wiki, briefs, local backtests. Powered off = curation pauses only; **no** remote wiki serving dependency.
- **cemini-prod** (`/opt/cemini`) — **DELETED 2026-09-18** (`ubuntu-8gb-ash-2`, Ashburn). Do not SSH that alias (tombstoned to `192.0.2.1`). Env dumps: `~/.cemini/prod-env-backup-2026-09-18/`. Postgres/Redis dumps on egress.
- **cemini-egress-fi** (Helsinki) — **federation raw-source cold store** at `/opt/cemini-bulk/research/<wiki-id>/`; GuruWatcher 15-min timer (`/opt/guru-watcher`, alert-only Discord). Direct SSH from the laptop. Historical order-egress role (HL/PM `POST /order` via jump from prod) ended with Ashburn.
- **`cemini-librarian`** — **DELETED 2026-06-14.** Historical design: `@concepts/librarian-server-architecture.md`.

Rule: do not assume kb-server, stash, or librarian SSH paths exist. Query wikis via Read/grep locally; use Exa for external gaps.

## Folder layout

```
LAPTOP (~/Projects/OSINT WORKSPACE/):   # the merged federation wiki — one repo, eight domains
  CLAUDE.md                    # this file — the schema
  LESSONS.md                   # meta-lessons (how we work, not what we did)
  ROADMAP.md                   # active workstream / decisions / done log
  hot.md                       # session-state cache (gitignored)
  research to be indexed/      # drop zone, namespaced per domain (gitignored)
    osint/ ccc/ cybersec/ seo/ image-gen/ gambling/ game-dev/ 3d-printing/
  briefs/                      # staging for outputs → claude.ai or CeminiSuite (gitignored)
  wiki/                        # canonical wiki — every domain under one tree
    <domain>/                  # osint, ccc, cybersec, seo, image-gen, gambling, game-dev, 3d-printing
      index.md                 # content-oriented catalog for that domain
      log.md                   # append-only chronological operations log
      sources/                 # one page per ingested source
      entities/                # tickers, companies, people, facilities, organizations, tools, infrastructure
      concepts/                # topics, theses, methodologies, strategies
      sweeps/                  # daily and Tier-2 sweep reports (append-only)
      meta/                    # cadence pages and wiki meta
    index.md                   # catalog index across all eight domains
    log.md                     # merged operations log
  scripts/                     # wiki_lint.py, skill_audit.py, preingest_check.py, wiki_gap_detect.py, cross_doc_dedup.py, etc.
  ui/                          # local dev tooling (e.g. Cemini AI chat front-end + proxy to cemini-egress-fi gateway)
  .local/                      # gitignored, local-only (server connection details, etc.)

.local/ (gitignored):
  arctic-market-dataset/     # optional laptop Arctic LMDB for equity backtests

cemini-egress-fi (cold store — all federation wikis):
  /opt/cemini-bulk/research/<wiki-id>/   # osint, ccc, seo, image-gen, gambling, game-dev, cybersec, 3d-printing
```

Pages can be nested inside `entities/` when `Domain > Topic > Subtopic` hierarchy is warranted (e.g. `entities/companies/geo-group.md`, `entities/tickers/nvda.md`, `entities/tools/swarmvault.md`). `concepts/` and `sources/` are flat by convention.

## Wiki page format

Every wiki page is a markdown file with YAML frontmatter + structured sections.

### Frontmatter (required)

```yaml
---
title: Human-readable page title
type: source | entity | concept | brief
related:
  - entities/companies/example-co.md
  - concepts/example-concept.md
updated: 2026-04-23
---
```

- `type` determines section template
- `related[]` is the **single canonical link store**. Do not repeat it in the body — the old `## Relations` duplicate is retired.
- `related[]` is **bidirectional**: if A lists B, B must list A
- `updated`: ISO date; bump on meaningful body changes
- **Optional — add only when they earn their cost:** `tags`, `keywords`, `maturity`, `created`. Nothing reads `tags` or `keywords`; `maturity` sits at `draft` on nearly every page and is not used for filtering; `created` is already in git history. Existing pages do not need to be backfilled.

### Body sections (in order, include only what's relevant)

- `## Raw Concept` — provenance. For source pages: title/author/retrieval-date/filename/URL. For entity/concept pages: what prompted this page, which sources synthesized into it
- `## Narrative` — the body. Prose, tables, structured data, diagrams. Concept pages: synthesized understanding, neutral, well-sourced — opinion belongs in briefs, not concept pages
- `## Snippets` — verbatim quotes / code / formulas / data with citations
- `## Dead Ends` (optional) — what was tried + why it failed + what was learned. See `@concepts/exploration-graph-dead-ends.md`

### Page-type quick reference

- **Source page** (`wiki/sources/<slug>.md`) — one per ingested source. Raw Concept fields: title / author / type / location / retrieved / pages / read-status (skimmed | read | deep-read | unread-stub).
- **Entity page** (`wiki/entities/<category>/<slug>.md`) — tickers, companies, people, infrastructure, tools, frameworks. Raw Concept: what prompted the page + which sources synthesize into it.
- **Concept page** (`wiki/concepts/<slug>.md`) — topics, theses, methodologies. Raw Concept: the question or topic the page answers.
- **Brief page** (`briefs/<YYYY-MM-DD>_<slug>.md`) — deliverable for distribution. Body sections: `## Target` (claude.ai | CeminiSuite | …) / `## Summary` / `## Body` / `## Sources`.

## Cross-link + citation conventions

**Cross-links** (`@path` syntax):
- Use `@path/to/page.md` inline (no leading slash, relative to `wiki/`)
- Bidirectional: A → B and B → A both required
- Stub pages preferred over orphan mentions: if a topic comes up without a page, create a stub
- **Typed dependencies** (optional, ARA protocol): `@I path/...` (imports), `@B path/...` (bounds), `@M path/...` (baseline/measure). Untyped `@path` means general-related. See `@concepts/typed-relation-dependencies.md`

**Citation tags**:
- Source page: `[Source: filename.pdf p.5]`
- External URL: `[Source: https://... (retrieved YYYY-MM-DD)]`
- Multiple: `[Sources: filename.pdf p.5, filename2.pdf p.12]`

**Brief homes** — after the 2026-10-14 merge, one repository holds all eight domains, so there are
no sibling repositories to copy into. The seven absorbed domains keep theirs at `briefs/<domain>/`.
**Osint briefs stay flat in `briefs/`** — 351 files across the repo reference that path, including
the adopt-wave scripts, so namespacing them would break a large body of working references for no
gain. The whole `briefs/` tree is gitignored, so briefs are local-only by design.

- `wiki_resolver.py` resolves a brief reference from either form. `@<alias>/briefs/x.md` and a bare
  `@briefs/x.md` both try `briefs/<domain>/x.md` first, then a flat `briefs/x.md`, then a unique
  match in a peer domain — briefs are cross-filed in practice, so the cited domain is often not the
  holding domain.
- A brief that cites another domain must use the alias form: `[Source: @cybersecurity-wiki/concepts/...]`.
  A bare `wiki/...` path resolves against the domain that owns the brief, not the one you meant.
- The 2026-10-03 audit found **152 dead references across 327 briefs** — every one pointed at a
  page that already existed, so none needed recreating, only qualifying. The lesson holds under the
  merged layout: qualify, do not recreate.
- Do not create a local page to satisfy a brief that cites another domain. That splits the source
  of truth.

**Claim confidence tags**:
- `[CONFIRMED]` — ≥2 independent sources
- `[TENTATIVE]` — single source or circumstantial
- `[NEEDS VERIFICATION YYYY-MM-DD]` — **a checkable fact nobody has checked.** Plausible but untested against a source that exists. **Always include the date** so `wiki_gap_detect.py` can flag staleness. Use it only when doing the check is possible: a licence, a release, a price, a version, a capability, a published number
- `[OPEN QUESTION YYYY-MM-DD]` — **unresolved work, not an unchecked fact.** A test not yet run, a measurement not taken, an artefact that does not exist yet, a question the source leaves open. **No expiry** — the lint does not flag these, because age cannot resolve them. The date records when it was raised. Never move one to `[CONFIRMED]` without doing the work
- `[RETRACTED]` — previously believed, now disproven. Keep in place with a note; don't delete

**Choosing between the middle two:** if a web search could settle it, it is `[NEEDS VERIFICATION]`. If only you can settle it — by running a test, taking a measurement, or building the thing — it is `[OPEN QUESTION]`. Re-tagging the second as the first produces a growing pile of warnings that can never be cleared, which is how a gate stops being read.

## Operations

### Ingest (adding a new source)

1. New source dropped into `research to be indexed/<domain>/` (the domain namespaces the inbox after the federation merge)
2. **Run `python3 scripts/preingest_check.py`** — detects duplicates by sha256 / arXiv ID / DOI / URL / filename / title. Verdicts: `DUPLICATE` (do not ingest without deciding to supersede / fold / re-download), `LIKELY` (human review), `NEW` (proceed)
3. Read the source (or relevant pages for long PDFs)
4. **Discuss key takeaways with the user before writing**
4b. **Cross-wiki routing check** — before writing pages, evaluate whether the source contains off-topic content more relevant to another wiki (@image-gen-wiki, @seo-wiki, or @3d-printing-wiki). If so:
   - Call `python3 scripts/cross_wiki_route.py` to create a stub page or brief in the correct wiki, piping content via stdin
   - Use `--type page` for substantive material, `--type brief` for tangential material
   - **When in doubt, prefer a brief over a stub** — briefs are cheaper and don't create maintenance burden in the target wiki
4c. **X `Posts.docx` style pass (seo-wiki handoff)** — when ingesting `Posts.docx` or writing/updating a `trading-posts-compilation-*` source page:
   - Read `@seo-wiki/prompts/posts-docx-style-pass.md` and run the ritual after the OSINT source page exists (same session or immediately after commit)
   - Update `@seo-wiki/concepts/x-account-voice-and-format.md` — exemplar table, snippets, steal/avoid flags, paragraph-discipline / paste warnings
   - Append Article beats to `@seo-wiki/concepts/x-article-3-notes.md` or create `@seo-wiki/concepts/x-article-N-notes.md` when a long-form maps to the operator's X lane (local wiki, agent tooling, Obsidian/Claude workflows, prediction markets)
   - Append one line to `@seo-wiki/wiki/log.md`: `style-pass | Posts.docx K## | …`
   - **Does not replace** 4b — OSINT keeps topic routing and synthesis; SEO keeps operator voice + Article queue only. Ingest stays in OSINT; no need to drop `Posts.docx` in the SEO repo.
5. Create `wiki/<domain>/sources/<slug>.md` — frontmatter + Raw Concept + short Narrative. Cite the eventual canonical location: `[Source: <filename>.pdf p.5]`
6. Identify entities + concepts the source touches. For each:
   - If page exists: update it, add `related:` backlink, bump `updated:`
   - If no page: create a stub (frontmatter + one-line Narrative + Relations). Real content accumulates over subsequent ingests
7. Update `wiki/<domain>/index.md` — add rows for new pages
8. Append to `wiki/<domain>/log.md`: `## [YYYY-MM-DD] ingest | <source title>` with bullets of what changed
9. **Archive raw source to egress-fi**: `bash scripts/archive_raw_to_egress.sh --wiki-id <domain> "research to be indexed/<domain>/<filename>"` — update source page `Location` to `cemini-egress-fi:/opt/cemini-bulk/research/<domain>/<filename>`. **`<domain>` is the wiki-id, not always osint.** The old form hardcoded `--wiki-id osint`, which after the federation merge would archive a ccc or gambling source into the osint cold-store folder. Script removes the local copy on success; pass `--keep-local` to retain it. If `cemini-egress-fi` is unreachable, the script queues the raw to `research to be indexed/_pending_egress_sync/<domain>/`, prints `QUEUED_FOR_EGRESS_SYNC`, and exits 0. Set `Location` to the queued path until the replay succeeds.
10. Run lint + **`python3 scripts/ingest_session_gate.py`** + commit + push (wiki only)
11. **Uncapped discovery, one queue file per project (brief policy).** Any number of sources in a batch that genuinely beat a gap in the shipped stack may be graded `Integrate` or `Extract` — 1 or 10, no cap. Never create a per-URL file in `briefs/`; that is what produced 2,727 files. Append each item to one living rollup per project, `briefs/<project>-upgrade-queue.md` (atto, collectibles, game-time, cemindfs, cemiparlays, guruwatcher), ranked by ROI and linking its `wiki/<domain>/sources/<slug>.md` page. When a project's state changes, **overwrite its single `ROADMAP.md` block in place** — never append a dated block.
12. A single ingest must touch 3-15 pages. If it touches 0 new pages, ask whether the source is worth ingesting
13. **Eval documents** (Deep Research / link-eval `.docx`) → `/ingest-eval`: validate, ingest, Phase-0 audit every Integrate/HARNESS item, then emit repo-ready prompts. Never a meta-prompt back to the evaluator. See `.claude/commands/ingest-eval.md`

### Query (answering a question)

1. Read `wiki/index.md` (the cross-domain catalog) first. For the domain catalog, run `python3 -I scripts/wiki_catalog_slice.py "<question>" --index wiki/<domain>/index.md` — it emits up to 30 verbatim rows with a measured token reduction. Read the full `wiki/<domain>/index.md` only when the slice returns zero rows, the question is broad, or the query spans several domains.
2. Read those pages; follow `@relations` where useful
3. Synthesize the answer with inline citations to source pages and raw sources
4. **OOD signal**: if the wiki doesn't contain a real answer, say so explicitly. Don't fabricate from tangential matches. Offer to ingest sources that would fill the gap
5. **File answers back**: if the query produced a valuable synthesis, file it as a new concept page or brief. Don't let insights die in chat
6. Append a query entry to `log.md` if substantive

### Lint (periodic health check)

Run on request. The mechanical checks are automated by `scripts/wiki_lint.py`:

- **Orphans** — pages with zero inbound `related:` references
- **Bidirectional gaps** — A lists B as related but B doesn't list A
- **Dangling links** — `related:` paths that don't resolve
- **Missing pages** — `@path` mentions in body where the file doesn't exist
- **Cited-unread stubs** — source pages with `read_status=unread-stub` and ≥1 inbound edge
- **Frontmatter quality** — missing `type`/`maturity`/mismatched `updated`
- **Stale `[NEEDS VERIFICATION YYYY-MM-DD]` tags** (≥7 days old by default)
- **`python3 scripts/wire_ledger_check.py`** — every `runtime_wired` / `integrate` page has a WIRE ledger row

These still need human/LLM judgment:
- **Contradictions** — two pages making incompatible claims. Flag with `[NEEDS VERIFICATION YYYY-MM-DD]` and note on both pages
- **Stale claims** — superseded by newer sources. Move to `[RETRACTED]` with pointer

### Gap detection (Tier 1)

Run `python3 scripts/wiki_gap_detect.py` on request. Three gap types:

- **Type A — Cited-unread stubs** (≥2 inbound + `read_status=unread-stub`). Output includes proposed Exa query
- **Type D — Stale `[NEEDS VERIFICATION YYYY-MM-DD]`** (≥7d old). Output includes the surrounding claim sentence for Exa-resolution
- **Type E — Thin concept pages** (`## Narrative` <100 words). Output lists inbound source pages worth deep-reading

Tier 1 is **descriptive only** — produces a candidate list, doesn't fetch via Exa. The user picks; the LLM executes via Exa MCP.

**Tier 2** (proactive Exa with user-gated commit) is roadmapped, not built. **Tier 3** (fully autonomous outbound ingest) is explicitly out of scope on drift / cost / trust grounds.

### Brief audit (pre-distribution sanity check)

Run `python3 scripts/skill_audit.py briefs/<file>.md` before scp'ing a brief to prod. Static checks (40% of design weight):

- Required sections (`## Target`, `## Summary`)
- Cross-links (`@path` resolution)
- Citation tags (Sources section OR inline tags)
- NEEDS VERIFICATION freshness (≥30d old by default)
- Prose quality (no emoji unless authorized; no TODO/FIXME at ship time)
- Frontmatter (well-formed YAML if present)

Veto gates wired: Operational Stability + Scientific Integrity. Output: PASS / WARN / REJECT verdict.

## External research — Exa MCP

When the wiki + raw sources can't answer, or when a source cites unverified URLs, the **Exa MCP server** is the canonical external-research path:

| Tool | When to use |
|------|-------------|
| `mcp__exa__web_search_exa` | Quick targeted lookup — fact-check, find a primary source URL |
| `mcp__exa__web_search_advanced_exa` | Date-bounded, domain-scoped, or category-filtered. When `web_search_exa` returns too much noise |
| `mcp__exa__crawling_exa` | Pull clean LLM-friendly content from a known URL — turns `[Source: https://...]` into verifiable text for `## Snippets` |
| `mcp__exa__company_research_exa` | Ticker watchlist gap-fills + entity expansion |
| `mcp__exa__people_search_exa` | Founder, exec, key-personnel discovery |
| `mcp__exa__deep_researcher_start` / `_check` | Async multi-step research jobs — novel concept-page bootstrapping |
| `mcp__exa__get_code_context_exa` | Library / SDK source-code context |

**Workflow integration**:
- **Ingest**: when a source cites a URL, prefer `crawling_exa` to pull cited page directly into `## Snippets`
- **Query (OOD)**: before declaring a wiki gap, run `web_search_exa`. If results converge, ingest the best 1-2 hits as new source pages
- **Lint**: `[NEEDS VERIFICATION]` tags trigger an Exa cross-check before being upgraded to `[CONFIRMED]` or moved to `[RETRACTED]`

Cost discipline: Exa is a paid API. Default `numResults: 3-5` for routine queries; `deep_researcher_*` reserved for genuine multi-source synthesis.

The `exa:search` skill (from `exa@claude-plugins-official`) fans out across parallel subagents for genuinely complex research questions.

## Distribution rules

Material ready to leave the wiki goes through `briefs/` first:

- **→ claude.ai** — copy the relevant brief body
- **→ CeminiSuite** — stage in `briefs/` and keep on the laptop. **`cemini-prod` is gone (2026-09-18)** — do not `scp` to `/opt/cemini/briefs/`. No xsp scp. No pm scp. Egress is read-mostly (raw archive + GuruWatcher). Do not treat Helsinki as a new trading host.

## Working method

- Search the wiki first. Raw sources second. External sources last (via Exa MCP)
- Prefer paraphrase + cite over raw quote. Quotes go in `## Snippets` with full citation
- When stress-testing a claim, actively look for disconfirming evidence
- Flag single-source claims explicitly
- File insights into wiki pages or briefs before they disappear from chat
- For substantial briefs (engineering days + operational cost commitments): dispatch a codex / Plan / code-reviewer agent for an independent pass before user GO/NO-GO sign-off — saves wrong-direction implementation effort

## Phase-0 audit pattern (before adopting an external tool)

Before adopting a third-party tool that would integrate into Cemini's stack or wiki, run a Phase-0 source audit (Explore subagent, ~30 min):

1. Clone the repo to `/tmp/<tool>-audit/`
2. Verify license matches the eval claim
3. Verify maturity signals (stars, commits, last push, open issues)
4. **Audit for the most-likely failure mode for this tool class**:
   - Wiki-tooling: hardcoded directory layout? (kills nested-wiki support — see SwarmVault NO-GO 2026-05-04, PageIndex NO-GO 2026-05-05)
   - Skill libraries: domain-fit mismatch? (Cemini already covers source-side workflow — see Claude-OSINT NO-PORT 2026-05-05)
   - Per-tool-class specifics: see `wiki/entities/tools/<tool>.md` audits for examples
5. Compare against existing Cemini coverage (don't adopt parallel implementations of what we already have)
6. Decide GO / CONDITIONAL-GO / NO-GO and record in the entity page

This pattern has shipped 3 clean rejections of credible-looking but wrong-fit tools across K28+K30. Saves ~2-4 hours of misaligned implementation per audit.

## Session-start ritual

On every new session, **before any other work**, run these checks (cheap, under a minute):

### 0. Resume from hot.md

Read `hot.md` (gitignored session-state cache). Report in one line:

> "Resuming from K30 (Polymarket-readiness wave + 3 audits + 6 prod briefs staged). Workspace idle. Next: your direction."

If `hot.md` is missing (first run, deleted, gitignored on a fresh clone), say:

> "No `hot.md` found — fresh session. Want me to rebuild session state from `wiki/log.md` + `ROADMAP.md`?"

At session end, rewrite `hot.md` with updated position, open decisions, pending actions.

### 1. Tier-2 sweep cadence

```bash
ls -1t wiki/*/sweeps/*.md 2>/dev/null | head -1
```

Sweeps are per domain after the federation merge, so the newest is across all eight.
If the most recent sweep file is **>7 days old** OR no domain has a sweep, prompt:

> "It's been N days since the last Tier-2 arXiv sweep. Want me to run one now?"

Tier 2 is user-gated-commit; do NOT silently auto-run.

### 2. Inbox check

```bash
find "research to be indexed" -mindepth 1 -maxdepth 2 -type f -not -path '*/.*' -not -path '*/_*' 2>/dev/null
```

The inbox is namespaced by domain (`research to be indexed/<domain>/`) after the federation
merge. If items exist that the user hasn't asked you to address, mention briefly: "Btw, you
have N items in `research to be indexed/<domain>/`. Want me to triage them?"

**Underscore-prefixed folders are holding areas, not the inbox.** `_ingested-awaiting-archive/`
holds sources that already have wiki pages but have not reached the cold store — start there
when `cemini-egress-fi` is unavailable. Anything there is processed and must not be triaged
again. The `-not -path '*/_*'` clause is what keeps it out of this check.

### 3. HL funding Dune backtest cadence (quarterly)

```bash
./scripts/check_hl_funding_backtest_due.sh
```

If exit code **0** (due), prompt:

> "Quarterly HL funding Dune backtest is due (see `wiki/osint/meta/hl-funding-backtest-cadence.md`). Want me to run it now? (~10–15 min laptop + Dune credits)"

Do **not** auto-run; user-gated like Tier-2 sweep. On completion, bump `last_run` / `next_due` (+90 days) on the cadence page and note in `wiki/log.md` if posture changes.

### 4. PM LP spread backtest cadence (quarterly)

```bash
./scripts/check_pm_lp_backtest_due.sh
```

If exit code **0** (due), prompt:

> "Quarterly PM LP spread backtest is due (see `wiki/osint/meta/pm-lp-backtest-cadence.md`). Want me to run it now? (`bash scripts/run_pm_lp_backtest.sh` — public Gamma + CLOB, ~1 min)"

Do **not** auto-run. On completion, bump cadence meta and note in `wiki/log.md` if spread tiers change. Reports: `.local/reports/pm-lp-backtest-YYYY-MM-DD.html`.

### 5. Kalshi LP spread backtest cadence (quarterly)

```bash
./scripts/check_kalshi_lp_backtest_due.sh
```

If exit code **0** (due), prompt:

> "Quarterly Kalshi LP spread backtest is due (see `wiki/osint/meta/kalshi-lp-backtest-cadence.md`). Want me to run it? (`bash scripts/run_kalshi_lp_backtest.sh` — public trade-api, ~1–2 min)"

Do **not** auto-run. Reports: `.local/reports/kalshi-lp-backtest-YYYY-MM-DD.html`.

### 6. Equity signal backtest cadence (quarterly)

```bash
./scripts/check_equity_signal_backtest_due.sh
```

If due: prompt to run `bash scripts/run_equity_signal_backtest.sh` (needs `ssh cemini-librarian` + ArcticDB). See `wiki/osint/meta/equity-signal-backtest-cadence.md`.

### 7. Cross-venue PM×Kalshi backtest cadence (quarterly)

```bash
./scripts/check_cross_venue_backtest_due.sh
```

If due: prompt to run `bash scripts/run_cross_venue_backtest.sh`. See `wiki/osint/meta/cross-venue-backtest-cadence.md`.

### 8. WC LP safety DR cadence — **RETIRED 2026-07-28**

World Cup window over; world-cup-bot dropped. `check_wc_lp_safety_due.sh` always exits 1. Do **not** prompt. See `wiki/osint/meta/wc-lp-safety-cadence.md`.

### 9. Wiki gap detect Tier 1 cadence (weekly)

```bash
./scripts/check_wiki_gap_detect_due.sh
```

If due: prompt to run `bash scripts/run_wiki_gap_detect.sh` (~1 min). Report lands in `.local/reports/`. See `wiki/osint/meta/wiki-gap-detect-cadence.md`. Tier 2 Exa remains user-gated.

### 10. Federation morning summary (operator hub)

```bash
cemini-federation-morning-summary
# or: bash ../projects/cemini-federation-hub/scripts/run_federation_morning_summary.sh
```

Report: `cemini-federation-hub/hub/sweeps/YYYY-MM-DD-federation.md`. Install once: `bash ../projects/cemini-federation-hub/scripts/install_federation_hub.sh`. See `@meta/federation-operator-hub-stub.md`.

### 11. Daily research digest cadence

```bash
./scripts/check_daily_research_digest_due.sh
```

If exit code **0** (no report for today): prompt to run `bash scripts/run_daily_research_digest.sh` (~30s + Exa). Report: `wiki/<domain>/sweeps/YYYY-MM-DD-daily.md`. See `wiki/osint/meta/daily-research-digest-cadence.md` and `@concepts/cemini-wiki-ingest-workflow.md`.

### 12. Obsidian vault (operator setup)

If `wiki/.obsidian/` missing: `bash scripts/setup_obsidian_vault.sh`. Graph review ritual: `.cursor/skills/cemini-wiki-graph/SKILL.md`.

### 13. Wiki linter sync — **RETIRED 2026-10-14**

The eight federation `wiki_lint.py` copies were reconciled, then shipped byte-identical to every
sibling. The merge then left one repository holding one linter, so
`check_wiki_linter_sync_due.sh` and `wiki_linter_sync.py` have nothing left to compare. Do
**not** prompt. See `briefs/2026-10-14_federation-wiki-merge-plan.md` §5.4.

Keep each check under 60 seconds. Rituals that grow into multi-minute operations should become opt-in commands instead.

## Related Wikis

When a query needs data from another wiki, reference it using the `@wiki-alias/path/to/page.md` syntax. The LLM resolves these by reading the other wiki's files directly.

Every domain is now in-tree. The `Path` column is relative to this file, and `@<alias>/…` resolves to `wiki/<domain>/…`. **`wiki_resolver.py` reads this table** to decide which domain a bare `concepts/x.md` belongs to, so a stale row silently rebinds links — keep it correct.

| Alias | Path | Visibility | Description |
|-------|------|------------|-------------|
| `osint-wiki` | `wiki/osint/` | Public | Financial research, quant finance, prediction markets, CeminiSuite, RL for trading |
| `image-gen-wiki` | `wiki/image-gen/` | Public | Uncensored image generation, model cataloging, ComfyUI, LoRA, persona/character ops |
| `seo-wiki` | `wiki/seo/` | Public | Local SEO, GBP optimization, GEO/AEO, web design, social media, creator marketing |
| `3d-printing-wiki` | `wiki/3d-printing/` | Public | FDM/FFF printing, Bambu, materials, slicers, print farms, store ops |
| `cybersecurity-wiki` | `wiki/cybersec/` | Public | Cybersecurity research — offensive security (pentest / red team / bug bounty / exploit dev), defensive operations (SOC / IR / threat hunting), certifications + careers, threat actors. Shared territory: OSINT tradecraft + investigative methodology |
| `gambling-wiki` | `wiki/gambling/` | **Public** | Sports betting, casino, poker, DFS, best ball, prediction-market wagering (retail/strategy). Shared territory: Kelly, FLB, Kalshi/Polymarket cross-venue — osint-wiki owns bots/CeminiSuite |
| `game-dev-wiki` | `wiki/game-dev/` | **Public** | Hobby game dev — castle/RTS research, engine evals, agent-assisted slice workflow. Shared territory: subagent harness — ccc-wiki owns primitives |
| `ccc-wiki` | `wiki/ccc/` | **Public** | Cursor + Claude Code meta-wiki — workflow, subagents, MCP/conductor, hooks, skills, slash commands, /goal · Ralph · OpenSpec. Shared territory: agent orchestration, conductor/librarian architecture, skill audits |
| `federation-hub` | `../cemini-federation-hub/hub/` | **Private** | Operator control plane — morning federation summary, wiki path catalog, Obsidian triage (`@meta/federation-operator-hub-stub.md`) |

**One repository serves all eight domains, and it is public.** `llm-wiki-by-cemini` became **public on 2026-10-14**, the same day the domains merged into it. Every domain is therefore published, `osint-wiki` included — the operator confirmed this on 2026-10-14 after an audit flagged the mismatch with the old Private label. **Treat every page in `wiki/` as world-readable.** The seven absorbed repositories stay on GitHub as the rollback; their local working copies were removed. **Cemini Financial Suite** (`../CeminiSuite`) stays private and separate.

### Cross-wiki link syntax

- Use `@wiki-alias/path/to/page.md` for cross-wiki references (e.g., `@seo-wiki/concepts/geo-aeo.md`)
- Bidirectional: if OSINT page A references Image Gen page B, add a matching `@osint-wiki/...` backlink on page B
- When creating a stub in another wiki, note the cross-wiki dependency in the `related:` frontmatter

### Querying wikis (laptop-only; librarian decommissioned 2026-06-14)

kb-server and 24/7 conductor→librarian routing are **offline**. To answer questions:

1. Read `wiki/index.md`, then the relevant `wiki/<domain>/index.md`, and grep across `wiki/` (all eight domains are in-tree — there are no sibling repos to read any more)
2. Use **lazy-tool** only for **prod-mcp** health/tools — `kb_search` / `conductor_query` will fail unless librarian is restored
3. **exa** / **fetch** for external gaps

Historical sync/rsync instructions are archived in `@meta/librarian-decommission-2026-06-14.md`.

## Agent orchestration (laptop — K159)

**Window override (2026-09-30 to about 2026-10-14).** Cursor quota is out. Use the Claude desktop app in 3p mode on DeepSeek for this window. The picker offers one label, **DeepSeek V4.1 Flash**. A local proxy at `http://127.0.0.1:8791` serves it as `deepseek-flash`. **There is no Pro tier since 2026-09-14** — DeepSeek retired `deepseek-v4-flash` and phased out `deepseek-v4-pro`. Claude Desktop 2.110 drops a raw `deepseek-*` id, so leave those ids off the picker. Then run `route-task` so Grok CLI implements. The window skill is `~/.claude/skills/route/SKILL.md`. Fable and Opus run on Anthropic. When Cursor quota returns, use the bullets below.

Claude Code plugin **fable-advisor** is installed (user scope). In Claude Code sessions on this workspace:

- Start architect sessions with `/model fable` (or `/model opus` if Fable unavailable on plan).
- Delegate implementation via the orchestration skill — do not type bulk code in the architect session.
- Verify evidence before accepting implementer output; cross-vendor review when stakes are high.
- **Grok lane** needs [xAI Grok CLI](https://x.ai/cli) (`grok` on PATH); **Codex lane** uses local `codex` CLI (`@openai/codex` ≥0.145; ChatGPT login).

Canon: `@entities/tools/fable-advisor.md` · install: `bash scripts/adopt_k159_local.sh` · Codex repair/sync: `bash scripts/adopt_codex_cli.sh --smoke`

## Writing style (ASD-STE100)

Write chat replies, explanations, summaries, commit messages, and PR descriptions in **ASD-STE100 Simplified Technical English** (adapted — not certified STE):

- Use short, direct sentences (~20 words for instructions, ~25 for descriptions).
- Use one plain word per concept; do not use synonyms or jargon.
- Use one instruction per sentence; use imperative mood for steps.
- Use active voice and simple tenses (present, past, future).
- Keep articles (the, a, an). Do not drop words to save space.
- Use one term for one thing every time.

**Do not rewrite:** source code, identifiers, file paths, CLI output, direct quotes, or literal error messages.

Wiki canon: `@concepts/asd-ste100-writing-style.md`. Optional global copy: `~/.claude/CLAUDE.md`.

**Setup default:** When scaffolding a new workspace or helping someone fork `wiki-template`, ensure root `CLAUDE.md` includes this section. Paste block: `scripts/snippets/claude-md-ste100-section.md`.

## Related — read-only from this workspace

- **CeminiSuite** — laptop git (`~/Projects/CeminiSuite`). Former Hetzner `/opt/cemini` on Ashburn **deleted 2026-09-18**. Connection notes in `.local/server.md` (gitignored) are historical.
