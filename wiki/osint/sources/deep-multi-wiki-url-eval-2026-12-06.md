---
title: "Deep multi-wiki URL evaluation, 2026-12-06 — a run that failed at retrieval and was completed here"
type: source
related:
  - concepts/multi-wiki-eval-doc-level-vs-phase-0.md
  - "@3d-printing-wiki/sources/tactile-math-atlas.md"
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Cemini Multi-Wiki Link and Image Evaluation (v10.15) — dual-track audit across 20 submitted repositories |
| Type | Evaluation document, 4.2 MB `.docx` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Deep Multi-Wiki URL Evaluation.docx` |
| Items | 20 (19 GitHub URLs plus 1 SourceForge project) |
| Retrieved | 2026-12-06 |
| Read status | read |

## Narrative

### The document failed at its first step, and said so

The evaluator reports **0 of 19 GitHub root repository pages read**, with nine direct fetches returning access-blocked errors. It then applied a correct anti-hallucination rule — do not infer a stack from a URL slug — and quarantined 17 of 20 items, clearing nothing.

The reasoning was sound. The premise was false. **Every one of the 19 repositories exists and is publicly readable.** The failure was the evaluator's retrieval, not the repositories' availability.

Its own closing section prescribes the fix: query `gh api repos/{owner}/{repo}` across all 19, filter on `license.spdx_id`, then sparse-checkout only what survives. That was run here on 2026-12-06, and this page records the result.

### API-verified audit of all 20

Licence, stars and creation date read from the GitHub API on 2026-12-06.

| # | Repository | Licence | ★ | Created | Language | Verdict |
|---|---|---|---|---|---|---|
| 1 | `sourceforge.net/projects/mobac` (Mobile Atlas Creator) | **GPLv2** | n/a | n/a | Java | **Pass** — copyleft |
| 2 | `vanlabs-dev/atlas` | MIT | 0 | 2026-07-11 | Python | **Pass** — self-hosted Bittensor analyst, no Cemini lane |
| 3 | `auraofintelligence/global-founder-atlas` | NOASSERTION | 0 | 2026-07-21 | HTML | **Pass** — personal founder publication |
| 4 | `devenes/devenes.github.io` | none | 0 | 2026-09-18 | TypeScript | **Pass** — Global Speaking Atlas; no licence means all rights reserved |
| 5 | `phall1/leonida-atlas` | MIT | 0 | 2026-12-06 | TypeScript | **Context** — GTA VI map, HTTP API and MCP server |
| 6 | `WealthAtlas/wealth-atlas` | none | 0 | 2025-08-19 | TypeScript | **Pass** — no licence, 25 open issues |
| 7 | `AdamJSturrock/wowcosmos` | MIT | 0 | 2026-11-28 | JavaScript | **Pass** — 478 MB entertainment atlas |
| 8 | `robertmap/mobac-gpxedit` | none | 1 | 2026-01-11 | Java | **Pass** — fork of GPLv2 MOBAC; inherits copyleft |
| 9 | `lcww1/turmite-field-atlas` | none | 0 | 2026-12-06 | HTML | **Pass** — no licence, hours old |
| 10 | `crististefanita/atlas` | none | 1 | 2026-12-06 | none | **Pass** — no licence, hours old |
| 11 | `GhibliGuy/Atlas-contributions` | none | 1 | 2026-10-13 | none | **Pass** — no licence |
| 12 | `LuizFPires/atlas` | none | 0 | 2026-11-18 | TypeScript | **Pass** — no licence |
| 13 | `100048777766367/atlas` | none | 0 | 2026-10-20 | Python | **Pass** — no licence |
| 14 | `AreaHeadNippers/atlasos-playbook-setup-2026` | **MIT** | **54** | 2026-12-03 | C++ | **Pass** — Windows OS modification; wrong platform |
| 15 | `Callmexau/Atlas-` | none | 0 | 2026-12-06 | Python | **Pass** — no licence, hours old |
| 16 | `evocaslab/atlas` | NOASSERTION | 0 | 2026-11-25 | Rust | **Pass** — "architecture, checked against the code"; licence unidentifiable |
| 17 | `cuiyist/nanoxtalsyn-site` | none | 0 | 2026-09-20 | HTML | **Pass** — 6.2 GB, no licence |
| 18 | `snissn/frontier-math` | none | 0 | 2026-12-06 | JavaScript | **Pass** — no licence, hours old |
| 19 | `xmp24/atlas-render` | none | 0 | 2026-11-04 | TypeScript | **Pass** — **68 GB** repository, no licence |
| 20 | `DresdenGman/Tactile-Math-Atlas` | **MIT** | 1 | 2026-12-03 | Python | **Context** — see @3d-printing-wiki/sources/tactile-math-atlas.md |

**Result: 18 Pass, 2 Context, 0 Integrate, 0 HARNESS.** No rollup is staged and no brief is owed. The document's headline conclusion — nothing adoptable — survives; its stated reason does not.

### Two things the quarantine hid

**`DresdenGman/Tactile-Math-Atlas` is a real project**, MIT-licensed, with 28 3D-printable plates for blind and low-vision maths students. The evaluator filed it as unverified because it could not read the page. It read fine. Details on @3d-printing-wiki/sources/tactile-math-atlas.md.

**`phall1/leonida-atlas` is a real project too**, not the empty repository its 0 KB size field implies — it carries `AGENTS.md`, `DATA-LICENSE.md`, a `LICENSE` and a full TypeScript app. Its **separate `DATA-LICENSE.md`** is the interesting part: a data licence distinct from the code licence is exactly the split this workspace keeps having to reason about.

### What the batch actually looks like

Sixteen of the nineteen GitHub repositories have **zero or one star**, twelve have **no licence at all**, and six were **created on the day of the audit**. Six are named `atlas` or a variant.

That distribution does not look like a research batch. It looks like a stress test of the evaluator: near-identical slugs, no maturity signal, and a few deliberately honest READMEs buried among empties. If that is what it is, the correct behaviour is to say so rather than to quarantine — the repositories were never inaccessible, they were simply not worth much, and those are different findings.

An unlicensed public repository defaults to all-rights-reserved. Twelve of twenty land there.

### Note on `pushed_at`

Every one of the 19 repositories reports `pushed_at` of 2026-12-06, while `created_at` ranges from 2025-08-19 to that same day. A uniform push date across nineteen unrelated repositories is anomalous. Treat `pushed_at` from this batch as unreliable and use `created_at` for maturity.

## Snippets

> "Primary-source retrieval across the 19 submitted GitHub URLs returned zero directly inspected root repository pages: 9 direct repository fetch attempts explicitly failed with access-blocked errors." [Source: Deep Multi-Wiki URL Evaluation.docx, opening summary]

> "Query repository existence and metadata via the authenticated GitHub REST API (`gh api repos/{owner}/{repo}`) across all 19 GitHub URLs to separate 404, private, or deleted repositories from live public repositories." [Source: same document, Operational Remediation Protocol — the step that produced the table above]

## Dead Ends

- **Quarantining an item because the evaluator could not reach it.** The quarantine is a statement about the tool, not the target. Nineteen of nineteen repositories were live and public.
- **Inferring a stack from a slug.** The document was right to refuse this. It then over-corrected into refusing to check at all, which is the same error with better manners.
