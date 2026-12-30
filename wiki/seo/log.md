## [2026-11-16] ingest | K297 — 3 arXiv papers (local LLM paper search, spatial priors, LLM battery control)

- @concepts/llm-as-closed-loop-controller.md
- @concepts/llm-spatial-priors-limits.md
- @concepts/local-llm-literature-search.md
- @sources/arxiv-llm-agent-battery-fast-charging-2611.18140.md
- @sources/arxiv-llm-spatial-priors-navigation-2611.18123.md
- @sources/arxiv-local-llm-paper-search-2611.17929.md

## [2026-10-20] ingest | K293 — inbox routed out

- **No SEO page.** The new PDFs in this inbox are safety papers. Tool admission (`2610.23071`), jailbreak ASR scoring (`2610.26595`), and AfriGuard (`2610.26474`) are in cybersec. Legal-role overrefusal (`2610.26211`) is in ccc. The other copies match papers already filed.
- **Boundary** — no install.

## [2026-10-14] ingest | K291 — GEO citation attribution (2 papers)

- **Sources** — @sources/chen-2026-what-drives-ai-citations.md (158,099 answers / 468,037 citations; within-website design + API replay), @sources/jiang-2026-chatgpt-citations-retrieval-to-citation.md (SSE traces across ChatGPT 5.2→5.5).
- **New concept** — @concepts/retrieval-vs-citation-visibility-geo.md. Retrieval explains **32%** of within-website citation variance; page properties explain **2.8%**. Every page ChatGPT cites is one its own search retrieved.
- **Contradiction filed against standing GEO advice** — FAQ blocks, structured data, summary boxes, author boxes and page speed show **no within-site effect**. Their apparent effect across sites is confounded by site popularity. This wiki's earlier GEO guidance should be read with that correction.
- **Proxy weakness** — Google Search and the OpenAI Responses API together recover only about **a quarter** of ChatGPT-cited URLs. Agreement is far better at hostname and entity level than at URL level.
- **Bumps** — @concepts/competitive-geo-citation-factors.md, @concepts/ai-citation-sourcing-geo.md, @concepts/geo-visibility-measurement.md (reciprocal links).
- **Index** — `index.md` research-papers and tier-1 hubs rows added.
- **Raw archived** — egress-fi `seo/`.

## [2026-10-13] publish | SWMR Outlier letter live + owned hub /swarmer/

- **Letter LIVE** — [How a $205 Million Drone Stock Makes Its Revenue](https://outlierweekly.substack.com/p/how-a-205-million-drone-stock-makes) (12 Oct 2026). Outlier only; X deferred. Slug is title-derived (`how-a-205-million-drone-stock-makes`), not the brief's `swarmer-swmr-drone-revenue-outlier`.
- **New hub** — `sites/outlierweekly/public/swarmer/index.html`. Reads the revenue mechanics and links the letter; no reprint, no live price.
- **Wiring** — `/swarmer/` added to `sitemap.xml` (lastmod 2026-10-12), `llms.txt` (owned pages, letters list, claim fence), home (JSON-LD `ItemList` position 1, meta description, "Where to start", "Recent letters"), and about ("newest letters" now Swarmer / rearmament / Voyager). The router (`src/index.js`) needed no change; static assets serve the new path.
- **Deployed** — Worker `outlierweekly-redirect` version `dbca829d-931d-4ace-a5fc-631caf414225`. IndexNow pinged all 12 owned URLs (HTTP 200). Live checks: `/swarmer/`, `/`, `/about/`, `/sitemap.xml`, `/llms.txt` all 200; H1 and canonical correct.
- **Wiki** — @concepts/swmr-revenue-outlier-notes.md → LIVE with `substack_url`, `substack_slug`, `hub`; @concepts/x-account-voice-and-format.md queue row; @wiki/index.md.

## [2026-10-10] voice pass | SWMR Outlier letter — grok pass + finishing touches

- **Brief** — `briefs/2026-10-10_swmr-revenue-outlier.md` (gitignored). Outlier Weekly letter: how Swarmer (NASDAQ: SWMR) makes its revenue, then Ukraine-proven autonomy → the Baltics. Outlier only; X deferred.
- **Voice pass (stage 3 of the pipeline)** — grok via `scripts/grok_delegate.sh --inline --max-turns 6` (ran in the Terminal panel; the sandbox denies grok.com). A hand pass then merged grok's output with the voice guide. Cuts: three non-compliance "Not X. It is Y." constructions; "The company" ×4 → 0; "It is" openers ×5 → 1. Em dashes were already zero. The CFTC 4.41 footer kept verbatim.
- **Finishing touches** — added the Erik Prince line (non-executive chairman since December 2025), so the body matches the "Erik Prince" tag. SEO/meta verified: title, subtitle, slug `swarmer-swmr-drone-revenue-outlier`, tags, email subject, word count about 1,485.
- **Lint** — check 8 dangling fixed: the notes page pointed `@osint-wiki/reports/...` at a desk pack that sits outside the OSINT wiki root. Now a backticked relative path + `cross-wiki-source` frontmatter (the voyg/metals pattern). Checks 2/3/4/8 read 0.
- **Updated** — @concepts/swmr-revenue-outlier-notes.md (Relations, `cross-wiki-source`, voice log), @concepts/x-account-voice-and-format.md (related + queue row), @wiki/index.md.
- **Scheduled** — Substack, **Monday 12 October 2026, 09:00**. Outlier only. Not live yet.
- **Still open** — the Outlier hub page is not built yet (comes at publish).

## [2026-10-07] ingest | K285 — 0/2 IN-SCOPE (both OOD) + digest query fix; K277/K278/K279 briefs triaged

- **Inbox** — 2 PDFs. Both out of scope. **No SEO/GEO content this round.**
- **OOD sources** — @sources/arxiv-shinde-2026-pdp-priority-scheduling-2610.04587-2026-10-07.md (PDP switch priority scheduling; networking hardware; no steal) and @sources/arxiv-cheng-2026-hierarchy-gbp-factor-graph-2610.06978-2026-10-07.md (Hierarchy-GBP factor graphs; robotics/SLAM). Added to @concepts/corpus-overflow-out-of-scope.md.
- **Root cause found and fixed: an acronym collision.** `2610.06978` is **Gaussian Belief Propagation**, not Google Business Profile. The digest's `local-seo-paper` arXiv query carried a bare `all:GBP` clause, which matches the acronym in robotics, finance, and electronics equally well. `scripts/daily_research_config.yaml` now requires `"Google Business Profile"` / `"Google Business"` / `"Google Maps"` spelled out; the bare acronym is removed. A query-hygiene rule was added to @concepts/corpus-overflow-out-of-scope.md, with the other at-risk acronyms in this domain listed (GEO, AEO, AX, NAP).
- **Incoming briefs triaged (K277, K278, K279)** — all three are FILE-only waves from OSINT; every referenced page resolves.
  - **K277** → @sources/newsletter-rss-sterling-sky-2026-09-29-gbp-optimization-checklist.md. Title+URL only; the single captured claim (wrong GBP category hurts visibility) is already covered more fully on @concepts/google-business-profile.md. Record-only, no new tactic. Full checklist left unread behind an operator gate.
  - **K278 + K279** → both carried a **method warning, not a ranking finding**. Added together as "Reading a ranking study — two cautions" on @concepts/geo-visibility-measurement.md: (1) a significance level chosen after the fact is not evidence (10% threshold, break dated from the same data, 5% only after three controls); (2) a bigger context window is not more usable context (62.8% long-context accuracy drop, 4K→128K). Both `[TENTATIVE]` — the wiki holds the digest summary, not the studies.
- **Phase-0** — no adoptable tool in either paper. No code linked for either. **0 SEO Adopt; 0 MB runtime.**
- **Phase-1** — no wire. Both sources are overflow; the config change is a script edit, not a harness wire.
- **Routing** — none. Nothing in this wave belongs to a federated wiki; the two papers are physics/robotics and the briefs are SEO-lane.

## [2026-10-10] draft | Basgiath X Article (grok → DeepSeek → grok voice → free-model fact-check)

- **Paste-ready** — `briefs/2026-10-10_basgiath-x-article.md` (gitignored). The X Article on **Basgiath**, the operator's free fan Minecraft map and add-on for the Empyrean fandom. The piece links the **GitHub repo** (`github.com/cemini23/basgiath`), because the Modrinth upload did not work.
- **Repo grew since the notes pass.** A **NeoForge Java port** now joins the Bedrock map. The angle changed to match: **the world is code, so it ports.** One source tree raises the same college on Bedrock and on Java, so the Java work is a code port, not a world conversion.
- **Pipeline, as the operator specified.** grok first copy (stalled once in a self-imposed word-count loop; a clean re-run used `--max-turns 2` and a prompt that forbids word-counting and narration) → DeepSeek double-check via `claude-ds` (two fixes: the "Fourth Wing books" wording, and a Modrinth present/absent contradiction) → grok voice pass (`--max-turns 6`) → free-model fact-check. OpenRouter `nvidia/nemotron-3-super-120b-a12b:free` read 80 claims / 80 supported / 0 contradicted; `poolside/laguna-s-2.1:free` read 91 / 0 unsupported / 0 contradicted; opencode `opencode/big-pickle` read 83 / 1 unsupported / 0 contradicted. The one flagged claim was the "Fourth Wing series" naming, reworded to "the world of Rebecca Yarros's Fourth Wing".
- **Rejected lanes** — `thinkingmachines/inkling:free` (403, harness-only), `google/gemma-4-31b-it:free` (429), `opencode/exo-free` (deprecated).
- **Notes page** — @concepts/basgiath-minecraft-mod-x-article-notes.md status → DRAFT COMPLETE. Outlier Weekly companion still open (unique piece, no reprint).

## [2026-10-03] notes | Basgiath (Empyrean fan Minecraft mod) X Article queue

- **New page** — @concepts/basgiath-minecraft-mod-x-article-notes.md. Familiarity pass for next week's article on **Basgiath**, the operator's free fan Minecraft **Bedrock** map/add-on for the *Empyrean* fandom (repo `/Users/claudiobarone/Projects/dragon-rider-map`). Draft is **not** written; the operator will say when enough is built.
- **Filed** — book canon (Fourth Wing / Iron Flame / Onyx Storm / the *Threshing Day* anthology 2026-09-29; book 4 ≥2027), Basgiath + Riders Quadrant mechanics (Parapet, Gauntlet, Threshing, the Quad, quadrant colours, ranks), signets and dragons, project facts (v0/v1 scope, MCPEDL distribution, Blockbench rig), the Dragonkind timing wave (launched 2026-10-01), working titles, a Cyril structure map, and the IP guardrails.
- **Timing note** — book 4 slipped to 2027+, so the durable anchors are the Dragonkind May 2027 countdown and Conscription Day (July 15). The Empyrean Minecraft niche is still open (no Bedrock map/add-on found).
- **Links** — reciprocal backlink added to @concepts/x-account-voice-and-format.md. Surface assumed to be X Article (W4), not Outlier Weekly; confirm at draft time.

## [2026-10-01] ops | K257 + K276 source pages filed; wiki lint debt cleared to zero

- **K257 (was deferred since 2026-09-09)** — @sources/newsletter-rss-latent-space-2026-09-07-aeo-tracker-2026-09-08.md filed. Frontier AEO Tracker: 7 models × 161 categories; **self-preference is the clearest signal** (each vendor picks its own tool); ~17% of categories have a universal winner; **markdown content-negotiation confirmed** — failing it removes a page from consideration entirely; AEO score weights first choice > alternatives > mentions, with negative weights for anti-recommendations. Provenance is weaker than a normal ingest: the OSINT source page it came from never materialised, so the page is filed from the wave summary plus public tracker coverage and says so.
- **K276 (inbound brief, operator approved the full read)** — both flagged test reports filed with the method paraphrased, not copied: @sources/newsletter-rss-sterling-sky-2026-09-29-gbp-linked-url-local-pack-test.md (niche landing page beat homepage for a non-ranking practitioner listing; Diversity Update caveat — do not point a listing at the page already ranking organically) and @sources/newsletter-rss-sterling-sky-2026-09-28-review-posting-blocks.md (30-day posting blocks; 2.75× sustained review elevation preceded enforcement; 57.5% of reviews removed selectively; in-store + QR + burst pattern is the stated assumption).
- **Concepts updated** — @concepts/reviews-reputation-management.md (posting-block warning added to the acquisition section, right after the QR bullet); @concepts/google-business-profile.md (linked-URL field test); @concepts/agent-ready-website-local-bm.md (markdown content-negotiation as a read-layer check); @concepts/geo-visibility-measurement.md (model self-preference as a measurement hazard).
- **Lint debt cleared. All four structural checks now read zero.** check 2 `469 → 0` asymmetric edges: (a) `wiki_lint.py` exempts the 56 pages that declare no `related:` key — generated sweeps, one-way by design — and prints the exemption count so it stays visible; (b) new `scripts/wiki_backlink_fix.py` computes the real gaps (the linter truncates its listing at 5 per target) and appended **251 reciprocal backlinks across 74 pages**. check 3 `38 → 0` dangling, check 4 `68 → 0` unresolvable mentions, check 8 `0 dangling / 285 ok` (was under-reporting at 101 ok). Orphans 65 → 56.
- **Root cause of most of it: a wrong path in CLAUDE.md.** The Related Wikis table listed `osint-wiki` as `../../OSINT WORKSPACE/wiki/`; the real path is `../OSINT WORKSPACE/wiki/`. The alias failed to load, so every `@osint-wiki/...` link was reported dangling. Fixed in both places CLAUDE.md mentions it. Two hardening changes: `wiki_lint.py` now resolves alias paths against CLAUDE.md's own directory (as its own text instructs) and **warns** when an alias fails to resolve instead of dropping it silently. Also fixed: check 8 swallowed trailing sentence punctuation into the path (`...md.`), and `@osint-wiki/briefs|reports|agents` paths — those trees sit at the OSINT repo root, not under its `wiki/` — were rewritten as backticked relative paths. See LESSONS.md [2026-10-01].
- **Tooling** — `scripts/grok_delegate.sh` gained `--inline` and `--chunk` modes (default 20000 chars) after grok stalled on a 115 KB single-shot job. Both verified working. See LESSONS.md [2026-10-01].
- **Archive** — both K284 PDFs are on `cemini-egress-fi:/opt/cemini-bulk/research/seo/`; inbox empty.
- **Routing** — none. Both K257 and K276 are in-domain; the K257 brief's own gate says "no new runtime", and the K276 gate says "0 product Integrate GO". Nothing to send to a federated wiki.

## [2026-10-01] ingest | K284 — 2/2 IN-SCOPE (conversational capture + WaPo field experiment)

- **Inbox** — 2 PDFs. Both in-scope. No OOD this round.
- **Sources** — @sources/arxiv-yu-2026-conversational-capture-geo-2609.40069-2026-10-01.md (Yu et al., HAI '26; trajectory-level GEO evaluation; feedback term ≡ 0 under single-turn; misranking τ = 0.4); @sources/arxiv-lee-2026-filter-bubble-generative-search-2609.38946-2026-10-01.md (Lee et al.; 38-day RCT, 37,561 WaPo readers; cited-source clicks +14 pp, conventional-result clicks −21 pp; 98% of shared-information gain delivered by the answer).
- **New concept** — @concepts/conversational-capture-geo.md (operator playbook: capture, decay, corrective challenge, opening-turn primacy).
- **Concept upgrades** — @concepts/geo-visibility-measurement.md (trajectory-beats-single-turn section + misranking diagnostic; consumption as an outcome); @concepts/generative-engine-optimization.md (conversational-capture section; zero-click causally measured).
- **Briefs** — `briefs/2026-10-01_k284-conversational-capture-probe-hands-on.md` (gitignored) — 4-turn trajectory probe, blocked on real shop identity.
- **Phase-0** — **no tool to audit in either paper.** Both are theory/experiment with no released code or dataset. **0 SEO Adopt; 0 MB runtime.**
- **Phase-1** — `policy_wired` on @concepts/conversational-capture-geo.md + @concepts/geo-visibility-measurement.md + @concepts/generative-engine-optimization.md. No new MCP, no `settings.json` change.
- **Federation** — inbound: CCC landed the K283 PrecogUI steal at `@ccc-wiki/concepts/simulate-before-commit-experience-pool.md` and backlinked the SEO source page. No new outbound route this round.
- **Delegation note** — grok was used for the 31-page Lee et al. extraction. It returned correct BIBLIO + DESIGN detail (38-day window, 1 Oct – 7 Nov 2024, cookie assignment) but **stalled mid-DESIGN** and its stdout stayed buffered until exit. Its partial output was still useful; the rest was read in-session. See LESSONS.md.

## [2026-09-30] ingest | K283 — 1/4 IN-SCOPE (AX is the new AEO) + 3/4 OOD overflow

- **Inbox** — 4 PDFs from @sweeps/2026-09-30-daily.md (geo-aeo + local-seo digest).
- **In-scope source** — @sources/arxiv-finder-2026-ax-is-the-new-aeo-2609.34951-2026-09-30.md (ora research; 37,927 agent journeys, 1,056 businesses, four harnesses, matched on fame / prior knowledge / two AEO proxies). `maturity: validated`, `read_status: deep-read`.
- **Concept upgrades** — @concepts/agent-ready-website-local-bm.md (rewritten: AX field evidence table anchors the page; K142 POC demoted to design checklist); @concepts/generative-engine-optimization.md (new "AX is the new AEO — the drill-down step" section; AEO decomposition); @concepts/geo-visibility-measurement.md (new harness-variance hazard + first-party evidence share / grounded-answer rate measures).
- **OOD sources (overflow)** — @sources/arxiv-cai-2026-jrdb-avr-active-visual-reasoning-2609.35032-2026-09-30.md (embodied active visual reasoning; thin steal = answer-vs-evidence split); @sources/arxiv-melo-2026-wlcg-host-tuning-wan-2609.35859-2026-09-30.md (HEP host tuning; bottleneck-dependent benefit); @sources/arxiv-kang-2026-precogui-proactive-gui-agents-2609.36923-2026-09-30.md (GUI agents; CCC brief routed). All three added to @concepts/corpus-overflow-out-of-scope.md.
- **Federation** — CCC `../Cemini claude code CCC/briefs/2026-09-30_k283-precogui-proactive-simulation-from-seo.md` (pre-cognitive simulation + experience pool; no code).
- **Briefs** — `briefs/2026-09-30_k283-shop-ax-readability-audit-hands-on.md` (gitignored) — per-shop AX audit, blocked on real shop URLs.
- **Phase-0** — no new adoptable tool. The AX paper's release is analysis code + derived-data sample, not a deployable ranker; the ora accessibility ranker is proprietary (treat as directional, same rule as Local Falcon SAIV). JRDB-AVR repo license not stated; WLCG/PrecogUI have no applicable code. **0 SEO Adopt; 0 MB runtime.**
- **Phase-1** — `policy_wired` on @concepts/agent-ready-website-local-bm.md + @concepts/generative-engine-optimization.md + @concepts/geo-visibility-measurement.md. No new MCP, no `settings.json` change.
- **Delegation note** — grok CLI (`grok --prompt-file`) was attempted for the OOD triage and hung with no output after the sandbox blocked its session directory; OOD stubs were written in-session instead. opencode has no provider configured.

## [2026-09-25] deep-read | arXiv 2609.28372 surrogate shopper (Grok-aligned SEO follow-up)

- **Source:** @sources/arxiv-2609-28372-agentic-surrogate-shopper-2026-09-24.md → validated, deep-read (abstract-backed).
- **Concepts:** @concepts/llm-brand-bias-geo-competition.md, @concepts/geo-visibility-measurement.md — related backlinks.
- **Cross-wiki:** @cybersecurity-wiki/sources/arxiv-2609-28372-agentic-ai-surrogate-consumer-ood.md unchanged (OOD stub).
- **friend brief:** n/a

## [2026-09-24] cross-wiki | arXiv 2609.28372 surrogate shopper (from cyber ingest)

- **Source:** @sources/arxiv-2609-28372-agentic-surrogate-shopper-2026-09-24.md (record-only; PDF on cybersec egress).
- **Cross-wiki:** @cybersecurity-wiki/sources/arxiv-2609-28372-agentic-ai-surrogate-consumer-ood.md
- **Brief:** `briefs/2026-09-24_k28372-agentic-surrogate-shopper-steal.md` (gitignored)
- **friend brief:** n/a

---
title: Operations Log
type: log
updated: 2026-10-07
last_easy_review_ingest: 2026-05-08
---

# Operations Log

## [2026-09-23] ingest | K273 — 2/2 IN-SCOPE GEO measurement papers

- **Inbox** — 2 PDFs from @sweeps/2026-09-23-daily.md (geo-aeo digest).
- **Sources** — @sources/arxiv-tannenbaum-2026-scoring-with-engine-2609.22655-2026-09-23.md (exposure vs selection; cross-engine Jaccard ~0; companion to Bajemon 2609.07559); @sources/arxiv-li-2026-baidu-google-ai-exposure-2609.24407-2026-09-23.md (Baidu/Google AI overview source exposure; answer similarity ≠ link visibility).
- **Concept upgrades** — @concepts/geo-visibility-measurement.md (K273 sections); @concepts/multilingual-geo-audit.md (overview source exposure); @sources/arxiv-bajemon-2026-scoring-without-engine-2609.07559-2026-09-17.md backlink.
- **Phase-0** — `scripts/adopt_k273_phase0.sh`; ADOPT pattern both; 0 MB runtime.
- **Phase-1** — policy wired on geo-visibility-measurement + geo-optimizer entity (cross-engine probes; decompose estimands). No new MCP.

## [2026-09-19] style-pass | K266 Jev X — 5 long-forms

- **Authors** — @sydneyrunkle, @0xMovez, @parcadei, @borjafat, @shreyanshpatni_. Source extracts in the OSINT wiki.
- **Updated** — `concepts/x-account-voice-and-format.md` (6 exemplar rows, K266 steal flags, `updated` bumped); new `concepts/x-article-jev-harness-notes.md` (5 ranked exemplars + 4-entry Article queue).
- **Steal** — loop-cost opener + primitives table; decision split rule; `TIP 00N` one-tip format; stated sample-limit honesty.
- **Avoid** — vendor multipliers as fact; Distribb and Public API CTAs; promoting the weak-metric harness post as a model.
- **Log line** — `style-pass | K266 Jev X | 5 long-forms | authors: sydneyrunkle, 0xMovez, parcadei, borjafat, shreyanshpatni_`

## [2026-09-17] ops | Outlier Weekly GSC Pages / Coverage pull

- **Property** — `sc-domain:outlierweekly.com` (GSC Page indexing, last updated 2026-09-13).
- **Indexed (6)** — all sitemap URLs: `/`, `/about/`, `/methodology/`, `/atto/`, `/guruwatcher/`, `/spcx-anthropic/`. Matches `site:outlierweekly.com` (2026-09-17).
- **Not indexed (6)** — all **Page with redirect**: HTTP/www variants, retired hubs (`/agent-harness/`, `/prediction-market-lp-bot/`), `/cxw-geo/` → `/spcx-anthropic/`. Expected; no fix needed.
- **Performance (28d)** — 17 impressions / 0 clicks; avg position 5.3; top query `spcx anthropic` (1 impression). Up from 0/0 on first digest (2026-09-03).
- **Updated** — `sites/outlierweekly/OPERATOR-LEFTOVERS.md` (digest action 3 checked off). The `sites/` tree stayed in the SEO repository and was not carried over by the 2026-10-14 merge.

## [2026-09-17] ingest | K172 — 3/3 IN-SCOPE GEO measurement papers (not false positives)

- **Inbox** — 3 PDFs from `wiki/sweeps/2026-09-17-daily.md` (first real geo-aeo digest hits in weeks).
- **Sources** — @sources/arxiv-martinez-2026-geo-visibility-prompt-corpora-2609.06811-2026-09-17.md (Olivier Martinez follow-on K140; answer-market framework); @sources/arxiv-bajemon-2026-scoring-without-engine-2609.07559-2026-09-17.md (deterministic score validation; Aggarwal anchors expired); @sources/arxiv-uberti-2026-consumerq-ai-product-audit-2609.18729-2026-09-17.md (ConsumerQ UI/API/repeat audit).
- **Concept upgrades** — @concepts/geo-visibility-measurement.md (3 new K172 sections); @concepts/llm-brand-bias-geo-competition.md; @entities/tools/geo-optimizer-skill.md; K140 Martinez backlink.
- **Federation** — Cyber thin `../Cybersecurity wiki/briefs/2026-09-17_k172-consumerq-ai-audit-cyber-from-seo.md`.
- **Archive** — all 3 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/seo/`; inbox cleared.
- **Phase-0** — `scripts/adopt_k172_phase0.sh`; ADOPT pattern (Martinez + ConsumerQ); CONDITIONAL-GO REFERENCE (Bajemon artifacts); 0 MB runtime clone.
- **Phase-1** — policy content wired into geo-visibility-measurement + geo-optimizer entity (prompt corpus disclosure; content score ≠ citation predictor). No new MCP/runtime.

## [2026-09-17] brief | CeminiParlays Outlier (sportsbook parlays)

- **Paste** — `briefs/2026-09-17_ceminiparlays-outlier.md` (DRAFT). Hard Rock displayed American is the product. Pick'em addon. Week 1 grade +$26.07 / $40, 2/5.
- **Notes** — @concepts/ceminiparlays-outlier-notes.md
- **X already LIVE** — https://x.com/Cemini23/status/2098862947749515565 (do not republish as a second original)
- **Updated** — @concepts/x-account-voice-and-format.md, @wiki/index.md, @concepts/ceminiparlays-ceminidfs-x-article-notes.md
- **Pending** — HITL Substack date; no issue number

## [2026-09-16] ops | Outlier Weekly LIVE — CRML / Tanbreez Greenland

- **LIVE** — https://outlierweekly.substack.com/p/the-greenland-license-is-real-the (free; operator-confirmed 2026-09-16; scheduled ship 2026-09-14)
- **Title** — The Greenland license is real. The mine is still an option. (matches working title 1)
- **Slug delta** — shipped `the-greenland-license-is-real-the` (title-derived, truncated). Planned `critical-metals-tanbreez-greenland-option` was not set.
- **Issue number** still unset. Do not invent. X deferred.
- **Updated** — @concepts/crml-tanbreez-outlier-notes.md, @concepts/x-account-voice-and-format.md, @wiki/index.md
- **Cross-wiki** — @osint-wiki/log.md 2026-09-16 LIVE entry + 2026-09-01 CRML query line updated with permalink
- **Skipped** — no owned hub (markets letter stays on Substack); GSC URL-inspect optional

## [2026-09-16] ingest | K171 — 3/3 arXiv API false positives → overflow + thin GEO steal + CCC

- **Inbox** — 3 PDFs from `wiki/sweeps/2026-09-16-daily.md` (geo-aeo digest false positives).
- **Sources** — @sources/arxiv-wasserman-2026-native-language-evaluation-2609.17435-2026-09-16.md (thin GEO steal → @concepts/multilingual-geo-audit.md; CCC primary); @sources/arxiv-silva-2026-twisted-bracelets-transpositions-2609.17493-2026-09-16.md (overflow math.CO); @sources/arxiv-mondal-2026-vanilla-scotogenic-muon-collider-2609.17530-2026-09-16.md (overflow hep-ph).
- **Federation** — CCC brief `../Cemini claude code CCC/briefs/2026-09-16_k171-native-language-eval-ccc-from-seo.md`.
- **Briefs triage** — K257 Latent Space AEO still deferred (no source drop). CRML scheduled 2026-09-14 — operator should record Substack permalink if LIVE (not verified this session).
- **Archive** — all 3 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/seo/`; inbox cleared.
- **Phase-0** — `scripts/adopt_k171_phase0.sh`; 0 SEO Adopt; 0 MB runtime; GW/TipDrop/poker/prod SKIP.
- **Phase-1** — no new SEO wire (overflow + federation brief only).

## [2026-09-12] ops | CeminiDFS + CeminiParlays X Article LIVE

- **LIVE** — https://x.com/Cemini23/status/2098862947749515565 (opener + Article, operator-confirmed)
- **Flipped** — @concepts/ceminiparlays-ceminidfs-x-article-notes.md, @concepts/x-account-voice-and-format.md (arc + exemplar), @wiki/index.md, `briefs/2026-09-12_ceminiparlays-ceminidfs-x-article.md`
- **Open** — optional TL;DR first reply if not posted; do not add a second original

## [2026-09-12] query | CeminiDFS + CeminiParlays X Article (Week 1 Sunday)

- **Brief** — `briefs/2026-09-12_ceminiparlays-ceminidfs-x-article.md` (SHIP-READY). Paste body + opener + TL;DR.
- **Notes** — @concepts/ceminiparlays-ceminidfs-x-article-notes.md
- **Voice** — parent Cyril pass, then Muse Spark 7/10 and GPT Sol 7/10 (both SHIP-WITH-EDITS). Merged: kept Grok-hook title, 3 question headings, flattened FAQ rest, killed negation triplets, no live picks, no em dashes.
- **Products** — public MIT `github.com/cemini23/CeminiDFS` + `github.com/cemini23/CeminiParlays` (v0.1.0, shipped today). Grok Bot = injury/IR/weather packet only.
- **Updated** — @concepts/x-account-voice-and-format.md (queue row + exemplar), @wiki/index.md
- **Skipped** — Outlier Weekly companion; no X publish from this session

## [2026-09-11] ingest | K170 — 9/9 arXiv API false positives → overflow + thin GEO steals + CCC/Cyber/Atto

- **Inbox** — 9 PDFs from `wiki/sweeps/2026-09-11-daily.md` (geo-aeo digest false positives; backlog since 2026-09-04).
- **Sources** — @sources/arxiv-fayolle-2026-side-channel-benchmarking-2609.03893-2026-09-11.md (Cyber primary); @sources/arxiv-dughmi-2026-batched-pandoras-box-2609.04059-2026-09-11.md (CCC primary); @sources/arxiv-paine-2026-frb-magnetars-elliptical-2609.04118-2026-09-11.md (overflow astro); @sources/arxiv-albughdadi-2026-meox-earth-observation-2609.05351-2026-09-11.md (overflow cs.CV); @sources/arxiv-pawar-2026-llm-explanations-behavioural-2609.05385-2026-09-11.md (CCC primary); @sources/arxiv-nguyen-2026-regionfed-retail-query-2609.05403-2026-09-11.md (thin GEO steal → @concepts/near-me-search.md); @sources/arxiv-avramov-2026-atlas-verifiable-semantic-search-2609.11841-2026-09-11.md (thin GEO steal → @concepts/citation-verification-aeo.md); @sources/arxiv-edwards-2026-crispr-amortized-hit-discovery-2609.11877-2026-09-11.md (Atto thin); @sources/arxiv-sengupta-2026-multi-axion-ladder-2609.11907-2026-09-11.md (overflow cosmology).
- **Federation** — Cyber `../Cybersecurity wiki/briefs/2026-09-11_k170-side-channel-benchmarking-cyber-from-seo.md`; CCC `../Cemini claude code CCC/briefs/2026-09-11_k170-batched-pandoras-box-ccc-from-seo.md` + `2026-09-11_k170-llm-explanations-ccc-from-seo.md`; Atto `../atto/briefs/2026-09-11_k170-crispr-hit-discovery-atto-from-seo.md`.
- **Briefs triage** — K254 GBP edited indicator already on @concepts/google-review-edited-indicator.md (`policy_wired`); backlinked from @concepts/reviews-reputation-management.md. K256 tungsten LIVE filed in prior ops entry. K257 Latent Space AEO steal still needs source page ingest (deferred).
- **Archive** — all 9 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/seo/`; inbox cleared.
- **Phase-0** — `scripts/adopt_k170_phase0.sh`; 0 SEO Adopt; 0 MB runtime; GW/TipDrop/poker/prod SKIP.
- **Phase-1** — no new SEO wire (overflow + federation briefs only).

## [2026-09-11] ops | Outlier Weekly LIVE — tungsten metals furnace

- **LIVE** — https://outlierweekly.substack.com/p/the-war-is-a-metals-furnace-tungsten (free; 2026-09-07; fold body from `briefs/2026-09-03_metals-tungsten-ptpd-outlier-paste.md`)
- **Title / subtitle** match. Fold marks present: The Short List, Tether 27 t, PAC-3 fragment recast, "Almonty is the liquid miner mention."
- **Slug delta** — shipped `the-war-is-a-metals-furnace-tungsten` (title-derived). Planned `tungsten-war-metal-china-apt` was not set.
- **Issue number** still unset. Do not invent. X deferred.
- **Updated** — @concepts/metals-tungsten-ptpd-outlier-notes.md, @concepts/x-account-voice-and-format.md, @wiki/index.md, `briefs/2026-09-03_metals-tungsten-ptpd-outlier-paste.md`
- **Cross-wiki** — @osint-wiki/sources/substack-rss-outlier-weekly-2026-09-07-tungsten-furnace-2026-09-07.md already ingested 7 Sep; added SEO notes backlink. @osint-wiki/concepts/western-tungsten-supply-thesis.md gets the LIVE URL.
- **Skipped** — no owned hub (markets letter stays on Substack); GSC URL-inspect still optional (cannot verify `substack.com`)

## [2026-09-03] ingest | K169 — 3/3 arXiv API false positives → overflow + CCC

- **Inbox** — 3 PDFs from `wiki/sweeps/2026-09-03-daily.md` (geo-aeo digest false positives).
- **Sources** — @sources/arxiv-lz-2026-dark-matter-recoil-2609.02823-2026-09-03.md (overflow hep-ex); @sources/arxiv-abou-haidar-2026-lidar-semantic-segmentation-2609.02830-2026-09-03.md (overflow cs.RO); @sources/arxiv-li-2026-discriminative-world-models-web-agents-2609.02885-2026-09-03.md (CCC primary).
- **Federation** — CCC brief `../Cemini claude code CCC/briefs/2026-09-03_k169-dwm-web-agents-ccc-from-seo.md`.
- **Archive** — all 3 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/seo/`; inbox cleared.
- **Phase-0** — `scripts/adopt_k169_phase0.sh`; 0 SEO Adopt; 0 MB runtime; GW/TipDrop/poker/prod SKIP.
- **Phase-1** — no new SEO wire (overflow + federation brief only).

## [2026-09-02] ingest | K168 — 3/3 arXiv API false positives → overflow + CCC/OSINT

- **Inbox** — 3 PDFs from `wiki/sweeps/2026-09-02-daily.md` (geo-aeo digest false positives).
- **Sources** — @sources/arxiv-salkic-2026-semiconductor-chance-risk-matrix-2609.01563-2026-09-02.md (OSINT thin); @sources/arxiv-wang-2026-sft-rl-annotation-budget-2609.01573-2026-09-02.md (CCC primary); @sources/arxiv-kaur-2026-ui-visa-vascular-segmentation-2609.01598-2026-09-02.md (overflow cs.CV).
- **Federation** — CCC brief `../Cemini claude code CCC/briefs/2026-09-02_k168-sft-rl-budget-ccc-from-seo.md`; OSINT thin `../../OSINT WORKSPACE/briefs/2026-09-02_k168-semiconductor-chance-risk-from-seo.md`.
- **Archive** — all 3 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/seo/`; inbox cleared.
- **Phase-0** — `scripts/adopt_k168_phase0.sh`; 0 SEO Adopt; 0 MB runtime; GW/TipDrop/poker/prod SKIP.
- **Phase-1** — no new SEO wire (overflow + federation briefs only).

## [2026-09-01] ops | @Cemini23 X score — Article bodies added

- Bot packet scored openers only. Parent opened live Articles: Jul 6 CXW PASS (215.9k); Jul 18 UW PASS (274); Jul 28 GuruWatcher PASS (131, closest Cyril); Aug 11 cursor-route MIXED (14.8k, FAQ headings, mashed npm URL); Aug 17 SPCX MIXED (485, title twice, multi-CTA).
- Jul 8 best hook is Outlier, not an X Article.
- Brief + @concepts/cemini23-x-score-2026-09-01.md updated. X Eval skill now requires opening Article bodies.

## [2026-09-01] ops | @Cemini23 two-week X score filed

- Grok Bot X plugin packet from Downloads `2026-09-01.md` (sha256 `2c1995a7…2b5f1678`).
- Brief: `briefs/2026-09-01_cemini23-two-week-x-score.md` (eval checklist; drafts not posted).
- Storage: @concepts/cemini23-x-score-2026-09-01.md
- Voice / Phoenix / twitter-x / cursor-route / CXW notes backlinked.
- In-window: 1 original (PSA, 46 views). Habit FAIL on flood + URL-only. Keep hook = Jul 8 CoreCivic two-liner.

## [2026-09-01] ops | CRML / Tanbreez Outlier scheduled

- Operator pasted + scheduled **Monday 2026-09-14 09:00 ET** (after tungsten 2026-09-07).
- Notes: @concepts/crml-tanbreez-outlier-notes.md · paste `briefs/2026-09-01_crml-tanbreez-outlier.md`
- After LIVE: record Substack permalink; optional GSC URL inspect; OSINT desk log line.

## [2026-09-01] ingest | K167 — 3/3 arXiv API false positives → overflow + Cyber/CCC

- **Inbox** — 3 PDFs from `wiki/sweeps/2026-09-01-daily.md` (geo-aeo digest false positives).
- **Sources** — @sources/arxiv-salcedo-gomez-2026-ara-uhe-neutrino-diffuse-2608.30989-2026-09-01.md (overflow astro); @sources/arxiv-skapars-2026-bloom-wilt-llm-auditing-2608.31105-2026-09-01.md (Cyber primary + CCC thin); @sources/arxiv-gerblich-2026-cosmic-string-loops-backreaction-2608.31163-2026-09-01.md (overflow gr-qc).
- **Federation** — Cyber brief `../Cybersecurity wiki/briefs/2026-09-01_2026-09-01_k167-bloom-wilt-llm-auditing-from-seo.md`; CCC thin `../Cemini claude code CCC/briefs/2026-09-01_k167-bloom-wilt-ccc-thin-from-seo.md`.
- **Archive** — all 3 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/seo/`; inbox cleared.
- **Phase-0** — 0 SEO Adopt; 0 MB runtime; GW/TipDrop/poker/prod SKIP.
- **Lint** — fixed `@seo-wiki/prompts/...` dangling in meta cadence page; dong SafeSearch cross-wiki period parse.

## [2026-09-01] ops | Substack MCP auth loop stopped

- Cursor still started `substack-official` (`mcp-remote` → browser OAuth) even with `disabled: true`. Agents inspecting the namespace / calling `mcp_auth` retriggered it (36 PKCE files this morning).
- Both `substack` and `substack-official` **removed** from `~/.cursor/mcp.json`. Stash: `~/.cursor/mcp.substack.disabled.json`. Port 3344 idle. Do not restore; do not call `mcp_auth`.
- User rule added: Never open Substack MCP auth.
- Entity: @entities/tools/substack-publisher-mcp.md

## [2026-09-01] query | CRML / Tanbreez paste-ready (fact-check + GPTSOL + Kimi)

- **Paste** — `briefs/2026-09-01_crml-tanbreez-outlier.md` PASTE-READY. HITL. Outlier only. X deferred. Queue after tungsten (LIVE 2026-09-07 09:00 ET). Do not invent this letter's ship date.
- **Passes** — accuracy vs 20-F / 20-F/A / H1 / scheme 6-Ks / 28 Aug IR. GPT-5.6 Sol REWORK (licensee, no sizing). Kimi SHIP-WITH-NITS (Title Case, lede tense, July 2025 pin). Human voice applied.
- **Guard** — no last Nasdaq print; no $7 put. Defined-risk listed puts; $6 if it keeps falling. CFTC 4.41. Not a solicitation.
- **Notes** — @concepts/crml-tanbreez-outlier-notes.md
- **Next** — operator HITL + Substack schedule. Do not invent issue number.

## [2026-09-01] handoff | CRML / Tanbreez Outlier paste (OSINT → SEO)

- **Paste** — `briefs/2026-09-01_crml-tanbreez-outlier.md` DRAFT. HITL. Outlier only. X deferred.
- **Notes** — @concepts/crml-tanbreez-outlier-notes.md
- **Title / slug** — The Greenland license is real. The mine is still an option. / `critical-metals-tanbreez-greenland-option`
- **Guard** — no last Nasdaq print; no $7 put / 2 Oct weekly. Defined-risk listed puts; if the stock keeps falling, $6 (and similar lower strikes) stay viable. CFTC 4.41. Do not size a position.
- **Cross-wiki** — `../OSINT WORKSPACE/reports/research/pack-crml-short-thesis-20260901/CRML_short_thesis_2026-09-01.md` is the private desk (banned as paste source).
- **Next** — operator HITL + ship date. Do not invent issue number.

## [2026-08-31] wire | Substack official MCP — Bestseller ineligible

- Native Cursor URL OAuth never opened a browser (`cursor://` redirect rejected).
- `mcp-remote@0.1.49` loopback callback **did** open Substack consent.
- Consent: “You don't have any eligible publications for this integration.” Cancel only. Outlier is not Bestseller. [Source: support.substack.com How to connect Substack to your AI Assistant]
- `substack-official` **disabled**. Do not retry until Substack enrolls the pub.
- Remaining MCP path: Publisher API key → `~/.cemini/substack-api-key` → enable local `substack`. No cookie MCP.

## [2026-08-31] wire | Substack MCP (wrapper + official remote)

- **Local stdio** — `~/.local/bin/mcp-substack` reads `~/.cemini/substack-api-key` (Brave/GitHub pattern). `~/.cursor/mcp.json` `substack` still **disabled** (no key on disk). Smoke without key: wrapper exit 1, no secret print.
- **Official remote** — `substack-official` → `https://mcp.substack.com/api/v1/mcp` (`mcp:read`). Reload Cursor, then complete OAuth if the card appears. May still be Bestseller-gated.
- **Dashboard** — `https://outlierweekly.substack.com/publish/settings/api` exists (sign-in). Operator generates the key; do not paste it into chat.
- **Entity** — @entities/tools/substack-publisher-mcp.md. No cookie MCP. No auto-publish.
- **Preflight** — `cursor-security-preflight --quick` after this mcp.json change.

## [2026-08-31] ingest | Outlier Weekly LIVE — GTA 6 Netflix look

- **LIVE** — https://outlierweekly.substack.com/p/the-netflix-look-gave-gta-6-a-phone (free; 2026-08-31 12:56 UTC; post id 213394712)
- **Title / subtitle** match paste. Word count ~2.4k. No hero. Issue number still unset.
- **Slug delta** — shipped `the-netflix-look-gave-gta-6-a-phone` (title-derived). Planned `gta-6-cashout-roblox-cs2` was not set.
- **Tags shipped** — TTWO, Lucia, Grand Theft Auto, GTA IV, AI, Shark Cards, Rockstar. `GTA IV` is likely a VI mistag.
- **Updated** — @concepts/ttwo-gta6-outlier-notes.md, @concepts/x-account-voice-and-format.md, `briefs/2026-08-30_ttwo-gta6-cashout-outlier.md`, `briefs/2026-08-30_ttwo-gta6-cashout-outlier-paste.md`, @wiki/index.md
- **Cross-wiki** — @osint-wiki/concepts/gta6-convertible-currency-thesis.md + @osint-wiki/entities/tickers/ttwo.md get the LIVE URL
- **Skipped** — no new source page (operator-owned letter); no owned hub (markets letter stays on Substack, same as CXW); X deferred; GSC URL-inspect still optional (cannot verify `substack.com`)
- **Publisher API MCP** — still deferred (no key UI). Indexed from public RSS + post JSON.

## [2026-08-31] ingest | K166 arXiv API false-positive batch (3 OOD; PULSAR → thin GEO steal + CCC primary)

- **Inbox** — 3 PDFs (overnight 2026-08-31); **0** SEO Adopt; Alei et al. pyEDITH HWO exposure calculator → overflow only (MIT repo but astro OOD → no clone); Kunisky et al. rank-two permanents → overflow only (math.CO; AI-in-proof note = Extract hygiene); Constable et al. **PULSAR** pooled late-interaction visual document RAG → **thin GEO steal** (vision-first page index vs OCR verbalisation; pairs K148/K255) + **CCC primary** (pooled MaxSim serving; no public code → Watch / 0 MB)
- **Overflow** — @sources/arxiv-alei-2026-pyedith-hwo-exposure-time-2608.28477-2026-08-31.md; @sources/arxiv-kunisky-2026-rank-two-permanents-2608.28520-2026-08-31.md; @sources/arxiv-constable-2026-pulsar-late-interaction-visual-rag-2608.28572-2026-08-31.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @concepts/adaptive-rag-internal-linking-geo.md (PULSAR paragraph), @wiki/index.md, @sweeps/2026-08-31-daily.md
- **Phase-0** — `scripts/adopt_k166_phase0.sh` (echo-only; 0 MB runtime)
- **Phase-1** — no SEO wire (concept-page steal only: adaptive-rag PULSAR paragraph)
- **Cross-wiki** — CCC PULSAR brief (K166)
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K166); 2026-08-30 sweep dupes-only (no separate ingest)

## [2026-08-30] query | metals tungsten + Pt/Pd Outlier paste (GPT Sol + Kimi)

- **Paste** — `briefs/2026-08-30_metals-tungsten-ptpd-outlier-paste.md` PASTE-READY. HITL. Ship window 2026-09-08 to 2026-09-14.
- **Spine / thesis** — `briefs/2026-08-30_metals-tungsten-ptpd-outlier.md` + ``../OSINT WORKSPACE/reports/research/pack-metals-tungsten-ptpd-20260830/thesis.md``
- **Notes** — @concepts/metals-tungsten-ptpd-outlier-notes.md
- **Passes** — GPT-5.6 Sol (REWORK) + Kimi (SHIP-WITH-NITS). Applied: lede mine/chemical + dated 79%; NHK named in first screen; Pd JM-balance hedge; CFTC after the answer; kill-list #3 heading reversed (plenty of non-China APT kills it); WPIC on 995/848; memo voice cut; sources in public body.
- **Word count** — 2,780 lede through CFTC footer
- **Guard** — no live prices; four forms stay separate; X deferred

## [2026-08-30] handoff | metals tungsten + Pt/Pd Outlier queue

- **Spine** — `briefs/2026-08-30_metals-tungsten-ptpd-outlier.md` (OSINT assembled, Fable WARN patched)
- **Notes** — @concepts/metals-tungsten-ptpd-outlier-notes.md
- **Next** — voice/SEO paste pass. No live prices. Ship window ~2 weeks. X deferred.

## [2026-08-30] schedule | TTWO / GTA 6 cashout Outlier → LIVE 2026-08-31

- **Paste** — `briefs/2026-08-30_ttwo-gta6-cashout-outlier-paste.md`
- **Ship** — Monday 2026-08-31 Substack. X deferred. Issue number unset until publish.
- **After LIVE** — operator sends URL; then flip voice-table row + notes permalink.

## [2026-08-30] query | TTWO / GTA 6 cashout Outlier paste (Cursor + Grok CLI)

- **Paste** — `briefs/2026-08-30_ttwo-gta6-cashout-outlier-paste.md` (DRAFT paste-ready; HITL before LIVE)
- **Spine** — `briefs/2026-08-30_ttwo-gta6-cashout-outlier.md`
- **Notes** — @concepts/ttwo-gta6-outlier-notes.md
- **Title / slug** — The Netflix look gave GTA 6 a phone. It did not give it a cashout. / `gta-6-cashout-roblox-cs2`
- **Passes** — Cursor Grok 4.6 premium (SEO/GEO + Cyril) then Grok 4.6 CLI diagnose + verify
- **Word count** — 2,422 body
- **Guard** — no CyberLeek lede; no TTWO entry; CFTC 4.41; X Article deferred

## [2026-08-30] route | OSINT TTWO / GTA 6 cashout thesis → Outlier spine

- **From** — @osint-wiki/concepts/gta6-convertible-currency-thesis.md · @osint-wiki/entities/tickers/ttwo.md · @osint-wiki/concepts/grey-market-game-economies.md
- **Brief** — `briefs/2026-08-30_ttwo-gta6-cashout-outlier.md` (research spine, not paste-ready)
- **Notes** — @concepts/ttwo-gta6-outlier-notes.md
- **Lane** — markets practitioner; Google/GEO aim on `GTA 6 cashout` / Roblox / UGC, not IGN head-term
- **Guard** — no CyberLeek lede; no TTWO entry; CFTC 4.41; HITL before Substack LIVE

## [2026-08-28] ingest | K165 arXiv API false-positive batch (6 OOD; RTSE + PPE → CCC thin)

- **Inbox** — 6 PDFs (3 held over from 2026-08-27 + 3 fetched overnight 2026-08-28); **0** SEO Adopt; Essayag/Zabokritskiy RTSE quantum diagnostics → **CCC thin** (snapshot-resolved execution diagnostics + error recovery; pairs K282; no code); Mäkelä Bridgeland negative divisors → overflow only (math.AG); Ma et al. Planetary Prediction Engine / Google Earth AI → **CCC thin** (autonomous NL→geospatial data+model workflow; Google proprietary → no clone); Utushkin et al. VK-GNN friend rec → overflow only (Apache-2.0 `makut/VK-GNN` but social-rec OOD → no clone); Brice et al. Robbins problem MDP → overflow only (cs.GT); Zhu et al. sepsis severity score → overflow only (clinical **wont_wire**; no code URL)
- **Overflow** — @sources/arxiv-essayag-2026-rtse-quantum-hardware-diagnostics-2608.26010-2026-08-28.md; @sources/arxiv-makela-2026-bridgeland-negative-divisors-2608.26080-2026-08-28.md; @sources/arxiv-ma-2026-planetary-prediction-engine-geospatial-2608.26088-2026-08-28.md; @sources/arxiv-utushkin-2026-vk-gnn-friend-recommendation-2608.27413-2026-08-28.md; @sources/arxiv-brice-2026-robbins-problem-mdp-2608.27419-2026-08-28.md; @sources/arxiv-zhu-2026-sepsis-severity-score-ranking-2608.27421-2026-08-28.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-28-daily.md, @sweeps/2026-08-27-daily.md (K165 note)
- **Phase-0** — `scripts/adopt_k165_phase0.sh` (echo-only; 0 MB runtime)
- **Phase-1** — no SEO wire (0 concept-page steals this pass)
- **Cross-wiki** — CCC RTSE + PPE brief (K165)
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K165); PPE geospatial ≠ local-pack GEO

## [2026-08-26] ingest | K164 arXiv API false-positive batch (3 OOD; CRASE bounded DeepSearch → thin GEO steal)

- **Inbox** — 3 PDFs; **0** SEO Adopt; Nadiger ion-trap electric-field noise → overflow only (quant-ph; no code); Hazra et al. **CRASE** bounded scholarly DeepSearch → **thin GEO steal** (fixed citation-graph candidate set + inspectable stopping; 3× recall@50 at ~⅓ cost vs open deep-research loops; pairs K139) + **CCC primary** (`github.com/RadiantCrystal/CRASE` **empty repo** → Watch / 0 MB); Corrêa et al. POLAR+PLE cross-problem VRP → overflow only (MIT `github.com/AJ-Correa/Routing-POLAR` ~58 MB but logistics OOD → no clone)
- **Overflow** — @sources/arxiv-nadiger-2026-ion-trap-electric-field-noise-2608.24770-2026-08-26.md; @sources/arxiv-hazra-2026-crase-bounded-scholarly-deepsearch-2608.24809-2026-08-26.md; @sources/arxiv-correa-2026-vrp-polar-ple-cross-problem-2608.24859-2026-08-26.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @concepts/process-verified-agentic-search-geo.md (CRASE bounded-graph paragraph), @wiki/index.md, @sweeps/2026-08-26-daily.md
- **Phase-0** — `scripts/adopt_k164_phase0.sh` (echo-only; 0 MB runtime)
- **Phase-1** — no SEO wire (concept-page steal only: process-verified-agentic-search-geo CRASE paragraph)
- **Cross-wiki** — CCC CRASE bounded DeepSearch brief (K164)
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K164); route Flash plan-only exit 3 → Cursor parent implemented

## [2026-08-25] ingest | K163 arXiv API false-positive batch (6 OOD; event-time confounding → thin GEO steal)

- **Inbox** — 6 PDFs (3 held over from 2026-08-24 + 3 fetched tonight); **0** SEO Adopt; Iannelli/Ai event-time confounding → OSINT thin (episode-selection / endogenous time zero; burstcheck no public GitHub) + **thin GEO steal** (post-AI-citation activity ≠ causal effect; compare similar episodes with vs without event); Lu et al. DIAGGUARD trajectory RCA → CCC primary (final-answer Acc@1 hides failed propagation reconstruction; ground-then-verify 43.5%→52.5%; no repo); Bataev et al. TurboBias 2.0 ASR → overflow only (no NeMo clone); Stein et al. malware FSCIL → Cyber primary (LoRA + frozen SSL backbone + prototype head; no code URL); Crouse et al. EVE flare/ozone → overflow only; Chen et al. Chimera multi-vector → CCC thin (late-interaction serving; `iidyc/Chimera` null SPDX → NO-GO clone)
- **Overflow** — @sources/arxiv-iannelli-2026-event-time-confounding-burstcheck-2608.21294-2026-08-25.md; @sources/arxiv-lu-2026-trajectory-level-rca-diagguard-2608.21310-2026-08-25.md; @sources/arxiv-bataev-2026-turbobias-2-streaming-asr-2608.21343-2026-08-25.md; @sources/arxiv-stein-2026-malware-fscil-lora-packets-2608.23536-2026-08-25.md; @sources/arxiv-crouse-2026-eve-flare-ozone-2608.23548-2026-08-25.md; @sources/arxiv-chen-2026-chimera-multivector-gpu-cpu-2608.23553-2026-08-25.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @concepts/geo-visibility-measurement.md (event-time guardrail), @wiki/index.md, @sweeps/2026-08-25-daily.md, @sweeps/2026-08-24-daily.md (K163 note)
- **Phase-0** — `scripts/adopt_k163_phase0.sh` (echo-only; 0 MB runtime)
- **Phase-1** — no SEO wire (concept-page steal only: geo-visibility-measurement event-time paragraph)
- **Cross-wiki** — CCC DIAGGUARD + Chimera brief (K163); Cyber malware-FSCIL + DIAGGUARD brief (K163); OSINT event-time confounding brief (K163)
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K163); 08-22/08-23 dupes-only — no invented ingest

## [2026-08-21] ingest | K162 arXiv API false-positive batch (3 OOD; CVaR portfolio + CLEVER cache + Pandora's Router)

- **Inbox** — 3 PDFs; **0** SEO Adopt; Hu/Pesenti/Shi CVaR dynamic portfolio → OSINT thin (terminal CVaR ⇒ asymmetric state-dependent de-risking; GW SKIP); Kulkarni et al. CLEVER cache eviction → CCC thin (LFU default; raw hit ≠ answer-substitutable 1.1–2.2% vs 51–60%; no public GitHub → Watch / 0 MB); Fisch/Eisenstein Pandora's Router → CCC primary steal (VoI before paying for better estimate; ©2026 Google no clone)
- **Overflow** — @sources/arxiv-hu-2026-dynamic-portfolio-cvar-2608.20179-2026-08-21.md; @sources/arxiv-kulkarni-2026-llm-cache-eviction-clever-2608.20280-2026-08-21.md; @sources/arxiv-fisch-2026-pandora-ai-model-routing-2608.20316-2026-08-21.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-21-daily.md
- **Phase-0** — `scripts/adopt_k162_phase0.sh` (echo-only; 0 MB runtime)
- **Phase-1** — no SEO wire (0 ADOPT/GO)
- **Cross-wiki** — CCC Pandora-routing + cache-eviction brief (K162); OSINT CVaR dynamic-portfolio brief (K162)
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K162)

## [2026-08-21] ops | Hyperliquid referral row on Support + wiki READMEs

- **Canon** — CCC `SUPPORT.md`: Hyperliquid [app.hyperliquid.xyz/join/CEMINI23](https://app.hyperliquid.xyz/join/CEMINI23) below Polymarket `r=`
- **Mirrors** — this README + OSINT / Gambling / Cyber / Game Dev / 3D / Image gen READMEs + CCC README + cursor-route `SUPPORT.md` / README + toolkit READMEs (wikilint, vet, phase0, ara-schema, agent-toolkit-demo, world-cup-bot, Easy-Review)
- **Note** — referral only; donation addresses unchanged.

## [2026-08-20] ingest | K161 arXiv API false-positive batch (4 OOD; GBP swarm + CELS + helium + PGFS++)

- **Inbox** — 4 PDFs; **0** SEO Adopt; Madin GBP patrol swarm → CCC thin; Datrier CELS → CCC/OSINT thin + MIT REFERENCE ~2 MB (wont_wire); Gressier helium → overflow only; Zhang PGFS++ magnet-output → CCC thin (GPS++ ≠ PGFS++)
- **Overflow** — @sources/arxiv-madin-2026-gbp-collective-ranking-patrol-swarm-2608.17690-2026-08-20.md; @sources/arxiv-datrier-2026-cosmic-explorer-cels-site-cost-2608.19114-2026-08-20.md; @sources/arxiv-gressier-2026-lhs1140b-helium-jwst-2608.19120-2026-08-20.md; @sources/arxiv-zhang-2026-pgfs-plus-plus-magnet-output-2608.19121-2026-08-20.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-20-daily.md
- **Phase-0** — `scripts/adopt_k161_phase0.sh` (CELS REFERENCE ~2 MB; no SEO runtime)
- **Phase-1** — no SEO wire (0 ADOPT/GO)
- **Cross-wiki** — CCC GBP-consensus + magnet-output brief (K161); OSINT CELS GIS site-cost brief (K161)
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K161)

## [2026-08-18] ingest | K160 arXiv API false-positive batch (4 OOD; impression-share → thin GEO steal)

- **Inbox** — 4 PDFs; **0** SEO Adopt; Malmir Meta impression-share → thin GEO steal (citation-share ≠ downstream utility; pairs Wang 2608.02446); Sadhu compliance-detector rule blindness → Cyber primary + CCC thin (Watch / 0 MB); Crépon job-seeker bias RCT → OSINT thin; Prasanna WAN inference → CCC thin
- **Overflow** — @sources/arxiv-malmir-2026-impression-share-prediction-2608.16872-2026-08-18.md; @sources/arxiv-sadhu-2026-compliance-detectors-rule-blindness-2608.16852-2026-08-18.md; @sources/arxiv-crepon-2026-job-seeker-bias-targeting-rct-2608.16849-2026-08-18.md; @sources/arxiv-prasanna-2026-distributed-inference-wan-bandwidth-2608.14967-2026-08-18.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @concepts/geo-visibility-measurement.md, @wiki/index.md, @sweeps/2026-08-18-daily.md
- **Phase-0** — `scripts/adopt_k160_phase0.sh` (SEO OOD; 0 MB runtime)
- **Phase-1** — no SEO wire (0 ADOPT/GO)
- **Cross-wiki** — Cyber rule-blindness brief (K160); CCC ICS/rule-blindness + WAN brief (K160); OSINT job-seeker RCT brief (K160)
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K160)

## [2026-08-17] ops | X Money fiat row on Support + wiki READMEs

- **Canon** — CCC `SUPPORT.md`: X Money Request [@Cemini23](https://x.com/Cemini23) as the fiat / US rail above EVM, SOL, Polymarket `r=`
- **Mirrors** — this README + OSINT / Gambling / Cyber / Game Dev / 3D / Image gen READMEs + CCC README + cursor-route `SUPPORT.md` / README
- **Note** — no static pay URL claimed; scan the Request QR in the X app. Chain addresses remain donation-only.

## [2026-08-17] LIVE | SPCX vs Anthropic X Article

- **Article** — https://x.com/Cemini23/status/2089373803625304476
- **Opener (pinned)** — https://x.com/Cemini23/status/2089373935347343492 — default copy, no @elonmusk, $SPCX
- **Notes** — @concepts/x-article-spcx-anthropic-notes.md flipped LIVE
- **Voice table** — @concepts/x-account-voice-and-format.md Published Article arc + style exemplar
- **Paste** — `briefs/2026-08-17_spcx-anthropic-x-article-paste.md` status LIVE
- Operator-confirmed this morning; profile scrape then Article URL confirm. Article 268 views / opener 155 views at ~14:02 ET (logged-out). Desk footer + CFTC landed. One opener reply (@Wizard_Of_Alt).

## [2026-08-17] brief | SPCX vs Anthropic X Article paste (hard route + GPT Sol)

- **Paste** — `briefs/2026-08-17_spcx-anthropic-x-article-paste.md` SHIP-READY after GPT Sol nits (~1,380 words)
- **Route** — hard: Grok implement from SIP `agent-toolkit/briefs/handoffs/2026-08-17_spcx-anthropic-x-article.md`; verify PASS (`_route_runs/20260817T151948Z_hard.md`)
- **Sol** — SHIP WITH NITS; cut 13F/Tesla detour; collapsed break/limitation; tighter marks + Q2 + Bot; opener/replies rewritten
- **Notes** — @concepts/x-article-spcx-anthropic-notes.md status flipped; hero vs text-only still operator
- **Gemini prompt** — in paste brief + notes page
- **Published** — see LIVE entry above (operator posted the morning of 2026-08-17).

## [2026-08-17] brief | SPCX vs Anthropic X Article packet (OSINT handoff)

- **Notes** — @concepts/x-article-spcx-anthropic-notes.md (queue, titles, Cyril map, guardrails)
- **Brief** — `briefs/2026-08-17_spcx-anthropic-x-article.md` (gitignored; extra tape, Grok Bot, 13Fs, CSA, Tesla/PM)
- **PDF** — `briefs/2026-08-17_spcx-anthropic-x-article.pdf` (2-page friend note)
- **Lane** — markets practitioner; observational; CFTC 4.41; not paste-ready
- **Updated** — @concepts/x-account-voice-and-format.md, @concepts/x-article-cxw-geo-th-postmortem-notes.md, @concepts/x-article-uw-polymarket-bridge-notes.md, @wiki/index.md
- **Source wiki** — OSINT desk pack 2026-08-17

## [2026-08-17] ingest | K159 arXiv API false-positive batch (2 OOD; SVP hardness → Cyber/CCC)

- **Inbox** — 2 PDFs; **0** SEO Adopt; Hair–Sahai deterministic GapSVP_p NP-hardness → Cyber thin (PQC watch) + CCC thin (LLM-proof hygiene); Bradford mixed identities overflow only
- **Overflow** — @sources/arxiv-hair-2026-deterministic-gapsvp-hardness-2608.14529-2026-08-17.md; @sources/arxiv-bradford-2026-mixed-identities-locally-finite-groups-2608.14537-2026-08-17.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-17-daily.md
- **Phase-0** — `scripts/adopt_k159_phase0.sh` (SEO OOD; 0 MB runtime)
- **Phase-1** — no SEO wire (0 ADOPT/GO)
- **Cross-wiki** — Cyber GapSVP/PQC brief (K159); CCC LLM-generated-proofs brief (K159)
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K159)

## [2026-08-15] brief | K237 SparkToro zero-click → wiki fill-out

- **Brief** — `briefs/2026-08-14_k237-sparktoro-zero-click.md` (local; gitignored) routed from OSINT RSS
- **Source** — @sources/newsletter-rss-sparktoro-2026-08-14-zero-click.md
- **Updated** — @concepts/agent-ready-website-local-bm.md, @concepts/citation-verification-aeo.md, @concepts/generative-engine-optimization.md, @concepts/geo-visibility-measurement.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-15-daily.md
- **Sweep** — Aug-15 arXiv inbox empty (K158 dupes); no Phase-0/1
- **Thesis** — fewer clicks ≠ retire the owned site; it stays the permanent home AI tools cite `[TENTATIVE]`

## [2026-08-14] ingest | K158 arXiv API false-positive batch (3 OOD; AmalthAI → Atto)

- **Inbox** — 3 PDFs; **0** SEO Adopt; AmalthAI Atto primary + CCC thin (AGPL REFERENCE, runtime wont_wire); TabSOM → Image Gen thin; DD-RNO overflow only
- **Overflow** — @sources/arxiv-chatzisavvas-2026-amalthai-cultural-heritage-cv-2608.13343-2026-08-14.md; @sources/arxiv-mehta-2026-dd-rno-airfoil-flow-2608.13490-2026-08-14.md; @sources/arxiv-chushig-muzo-2026-tabsom-tabular-to-image-2608.13513-2026-08-14.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-14-daily.md
- **Phase-0** — `scripts/adopt_k158_phase0.sh` (SEO OOD; 0 MB runtime; ~20MB AGPL AmalthAI REFERENCE @ `.local/adopts/AmalthAI`)
- **Phase-1** — no SEO wire (0 ADOPT/GO)
- **Cross-wiki** — Atto AmalthAI brief (K158); CCC AmalthAI+TabSOM; Image Gen TabSOM
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K158)

## [2026-08-13] query | Cemini23 Under the Hood + Phoenix posting contract

- **UTH fetch** — logged-in `opencli web read https://x.com/i/under_the_hood` (Cemini23 Chrome session). Waitlist copy only; **no JSON**. SFW account, age 2020, July originals clear the stated bar; pilot is randomized.
- **Posting contract** — @concepts/x-account-voice-and-format.md § Phoenix distribution protocol (one original/session; copy-link/quote over likes; TL;DR reply is not For You). Observed: Jul 6 URL-only Article 215,801 views vs Aug 10 3-original thread 109/40/46.
- **Updated** — @concepts/x-for-you-algorithm-2026.md (UTH miss); @concepts/creator-external-promotion.md (retract stale link-tax / 10× Premium bullets); @concepts/cursor-route-marketing-notes.md (no 3-original spray)

## [2026-08-13] ingest | xAI x-algorithm For You expansion (production weights)

- **Source** — @sources/xai-x-algorithm-2026-08-13.md (`xai-org/x-algorithm` @ `a389166f`, Apache-2.0; params synced 2026-08-12)
- **Concept** — @concepts/x-for-you-algorithm-2026.md (operator playbook)
- **Updated** — @entities/platforms/twitter-x.md (retract 150× / 10× Premium / 6h half-life); @sources/twitter-x-creator-guide-2026.md; @concepts/creator-external-promotion.md; @concepts/x-account-voice-and-format.md; @wiki/index.md
- **Headline weights** — copy-link share 20.0; reply 5.0 (mutual-follow original 20.0); report −234; AgeFilter 48h; OON ×0.75; NSFW SimClusters OON drop
- **Companion** — TechCrunch 2026-08-13 Under the Hood (`https://x.com/i/under_the_hood`)
- **Phase-0 / Phase-1** — none (read-only algorithm transparency; no tool adopt)

## [2026-08-13] ingest | K157 arXiv API false-positive batch (6 OOD; cryptanalysis+CS4QS → Cyber; GenAI stats → CCC; agentic I2V → Image Gen)

- **Inbox** — 6 PDFs (3 from Aug-12 backlog + 3 new Aug-13); **0** SEO Adopt; cryptanalysis + physics-constrained CS → Cyber brief; GenAI statistical research → CCC brief; agentic I2V → Image Gen brief; muon EDM + Morrey overflow-only
- **Overflow** — @sources/arxiv-kalev-2026-physics-constrained-cs-quantum-sensing-2608.11092-2026-08-13.md; @sources/arxiv-morosin-2026-genai-statistical-research-2608.11121-2026-08-13.md; @sources/arxiv-aguillard-2026-muon-edm-improved-limit-2608.11124-2026-08-13.md; @sources/arxiv-dey-2026-capability-adaptive-cryptanalysis-2608.12234-2026-08-13.md; @sources/arxiv-tyagi-2026-agentic-i2v-self-improvement-2608.12290-2026-08-13.md; @sources/arxiv-agazzi-2026-morrey-problem-r2x4-r3x3sym-2608.12298-2026-08-13.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-13-daily.md (+ Aug-12 backlog absorbed note on @sweeps/2026-08-12-daily.md)
- **Phase-0** — `scripts/adopt_k157_phase0.sh` (SEO OOD; 0 MB runtime; 252KB a-kalev/CS4QS MIT REFERENCE clone @ `.local/adopts/CS4QS`; gbruno16/morrey no-SPDX → not cloned)
- **Phase-1** — no SEO wire (0 ADOPT/GO)
- **Cross-wiki** — Cybersecurity cryptanalysis+CS4QS brief; CCC GenAI-stats brief; Image Gen agentic-I2V brief
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K157)

## [2026-08-11] ingest | K156 arXiv API false-positive batch (5 OOD; ArchAgent+replay → CCC; panel causal → OSINT)

- **Inbox** — 5 PDFs; **0** SEO Adopt; ArchAgent v2 + replay-experiments thin steals → CCC brief; panel causal → OSINT thin; brain-MRI + MuPix11 overflow-only
- **Overflow** — @sources/arxiv-mamalakis-2026-expandable-brain-mri-foundation-model-2608.08319-2026-08-11.md; @sources/arxiv-sultan-2026-mupix11-signal-integrity-framework-2608.09462-2026-08-11.md; @sources/arxiv-ferguson-2026-potentiating-events-replay-experiments-2608.09833-2026-08-11.md; @sources/arxiv-alexopoulos-2026-bias-robust-panel-causal-2608.09837-2026-08-11.md; @sources/arxiv-gonzalez-2026-archagent-v2-data-prefetch-2608.09874-2026-08-11.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-11-daily.md
- **Phase-0** — `scripts/adopt_k156_phase0.sh` (SEO OOD; 0 MB runtime; ≤1.6MB Zenodo gp-replays REFERENCE clone @ `.local/adopts/gp-replays`)
- **Phase-1** — no SEO wire (0 ADOPT/GO)
- **Cross-wiki** — CCC ArchAgent+replay brief; OSINT panel-causal brief
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K156)

## [2026-08-10] brief | cursor-route SEO/GEO marketing pack

- **Brief** — `briefs/2026-08-10_cursor-route-seo-geo-marketing.md` (Outlier spine · X thread · GEO FAQ · visual brief)
- **Notes** — @concepts/cursor-route-marketing-notes.md
- **Product** — npm `cursor-route@0.1.1` + GitHub cemini23/cursor-route LIVE
- **Pass** — GPT-5.6 Sol readability/SEO → SHIP-READY (~1.8k Outlier body)
- **Index** — briefs + concepts rows

## [2026-08-10] ingest | K155 arXiv API false-positive batch (3 OOD; PsychoAgent → CCC+Atto)

- **Inbox** — 3 PDFs; **0** SEO Adopt; PsychoAgent thin steal + CCC/Atto briefs (code Watch); GALA → cyber thin
- **Overflow** — @sources/arxiv-wang-2026-movable-antenna-discrete-position-2608.07413-2026-08-10.md; @sources/arxiv-yang-2026-gala-designer-codes-rnaa-2608.07431-2026-08-10.md; @sources/arxiv-amanlou-2026-psychoagent-affect-conflict-memory-2608.07438-2026-08-10.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-10-daily.md
- **Phase-0** — `scripts/adopt_k155_phase0.sh` (SEO OOD; 0 MB local adopt)
- **Phase-1** — no SEO wire (0 ADOPT/GO)
- **Cross-wiki** — Atto + CCC PsychoAgent briefs; Cybersecurity GALA QEC brief
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K155)

## [2026-08-09] docs | README accuracy + Support projects

- **README** — welcoming intro; Phase-0 timing aligned to ~30 min; Easy Review six-bucket wording; `briefs/` Easy Review write-back note; Related + Support list Outlier Weekly / Substack / youratto.com / guruwatcher.com with thanks
- **CLAUDE.md** — added `game-dev-wiki` to Related Wikis (matches public federation table)
- **FUNDING.yml** — custom links for Outlier / Substack / Atto / GuruWatcher

## [2026-08-08] wire | substack-publisher-mcp (Outlier analytics)

- **Phase-0** — GO MIT `dkships/substack-publisher-mcp` @ `237adde`; read-only Publisher API; 17/17 tests
- **Phase-1** — clone kept; global `substack` MCP **disabled** (`wire_status: deferred`) — Outlier has no Publisher API key UI (enrollment/bestseller-gated per operator)
- **Entity** — @entities/tools/substack-publisher-mcp.md
- **Workaround** — RSS + Stats UI paste; no cookie MCP fallback
- **Re-enable** — when API key appears → export `SUBSTACK_API_KEY` → `disabled: false` → restart Cursor

## [2026-08-08] draft | Atto Outlier Weekly family-story pack (Outlier only)

- **Brief** — `briefs/2026-08-08_outlier-weekly-atto-family-story.md` SHIP-READY (~1.8k after GPT Sol pass); title *The Hard Part Was Never Caring About Italy. It Was the Paperwork.*
- **Notes** — @concepts/atto-outlier-family-story-notes.md
- **Updated** — @concepts/x-account-voice-and-format.md, @wiki/index.md
- **Pass** — GPT-5.6 Sol readability + SEO ([Sol](a9f9a655-33e5-451b-aca2-5b27fb93baf0)): earlier product define, About→buy CTA, slug `italian-citizenship-paperwork-atto-family-story`
- **CTA** — youratto.com · $299 pay once; X Article deferred
- **Limits in copy** — Assisted Find beta · recent gens often not digital · Italian handwriting OCR hard
- **Open** — schedule Tue Aug 11 / Wed Aug 12 ~9–11am ET (GuruWatcher already LIVE)

## [2026-08-07] ingest | K154 arXiv API false-positive batch (3 OOD; READ → CCC+Atto)

- **Inbox** — 3 PDFs; **0** SEO Adopt; READ thin GEO steal + CCC/Atto briefs (code Watch)
- **Overflow** — @sources/arxiv-tamang-2026-beyond-top-k-read-document-ops-2608.06305-2026-08-07.md; @sources/arxiv-nakato-2026-spt-3g-d1-lensing-templates-2608.06343-2026-08-07.md; @sources/arxiv-abouraddy-2026-structured-coherence-optical-resource-2608.06356-2026-08-07.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @entities/tools/denseon-lateon.md, @concepts/adaptive-rag-internal-linking-geo.md, @wiki/index.md, @sweeps/2026-08-07-daily.md
- **Phase-0** — `scripts/adopt_k154_phase0.sh` (SEO OOD; READ code Watch; 0 MB local adopt)
- **Phase-1** — passage-probe layout/tabular caveat in `.cursor/rules/cemini-phase1-seo-geo-wires.mdc`
- **Cross-wiki** — Atto + CCC READ briefs; OSINT thin financial-doc note
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K154)
- **Egress** — archive pending (cemini-egress-fi SSH timeout at ingest)

## [2026-08-06] ingest | K153 arXiv API false-positive batch (3 OOD; RepairFormer → Atto)

- **Inbox** — 3 PDFs; **0** SEO Adopt; RepairFormer MIT → Atto local adopt
- **Overflow** — @sources/arxiv-paul-2026-repairformer-structured-input-repair-2608.05060-2026-08-06.md; @sources/arxiv-breczewski-2026-glauber-axion-graviton-2608.05082-2026-08-06.md; @sources/arxiv-aliaga-2026-dasyr-llm-kinetic-symbolic-regression-2608.05120-2026-08-06.md
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-06-daily.md
- **Phase-0** — `scripts/adopt_k153_phase0.sh` (SEO OOD; Atto `.local/adopts/RepairFormer` ~5MB MIT)
- **Phase-1** — no new SEO wires; Atto holds runtime clone (HITL only)
- **Cross-wiki** — Atto RepairFormer brief + adopt; CCC RepairFormer + DASyR
- **GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K153)

## [2026-08-05] ingest | K152 arXiv API false-positive batch (3 OOD)

- **Inbox** — 3 PDFs; **0** in-scope for local SEO/GEO
- **Overflow** — @sources/arxiv-rahman-2026-quantum-game-of-telephone-2608.03963-2026-08-05.md (quant-ph); @sources/arxiv-ghosh-2026-doubly-charged-higgs-exclusion-2608.03988-2026-08-05.md (hep-ph); @sources/arxiv-hariri-2026-test-time-scaling-reasoning-llms-2608.04001-2026-08-05.md (TTS/Scorio)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-08-05-daily.md
- **Phase-0** — `scripts/adopt_k152_phase0.sh` (all OUT-OF-SCOPE; Scorio HF Watch / over cap; 0 MB local adopt)
- **Phase-1** — no new SEO wires
- **Cross-wiki** — CCC TTS eval taxonomy; poker inference-regime delta
- **Atto / GuruWatcher / TipDrop / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K152)

## [2026-08-04] ingest | K151 arXiv API false-positive batch (3 OOD; 1 thin GEO steal)

- **Inbox** — 3 PDFs; **0** SEO Adopt; thin measurement steal from Pinterest VLM relevance
- **Overflow** — @sources/arxiv-wang-2026-vlm-relevance-web-scale-search-2608.02446-2026-08-04.md; @sources/arxiv-lin-2026-atumai-datacenter-control-plane-2608.02569-2026-08-04.md; @sources/arxiv-kumar-2026-smooth-reparameterizations-simplicial-2608.02576-2026-08-04.md
- **Updated** — @concepts/geo-visibility-measurement.md (engagement vs semantic relevance guardrail); @concepts/corpus-overflow-out-of-scope.md; @concepts/federated-daily-research-digest.md; @wiki/index.md; @sweeps/2026-08-04-daily.md
- **Phase-0** — `scripts/adopt_k151_phase0.sh` (all OUT-OF-SCOPE Adopt; smooth_reparam ~17KB wrong-domain; 0 MB local adopt)
- **Phase-1** — no new wires (no ADOPT/GO tools)
- **Cross-wiki** — CCC: VLM relevance guardrail + AtumAI agentic policy search
- **Atto / GuruWatcher / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K151)

## [2026-08-03] ingest | K150 arXiv API false-positive batch (3 OOD)

- **Inbox** — 3 PDFs; **0** in-scope for local SEO/GEO (schema keyword collision on ExtractBench)
- **Overflow** — @sources/arxiv-tang-2026-multi-policy-peft-task-sequencing-2607.29601-2026-08-03.md (PEFT); @sources/arxiv-ferhatosmanoglu-2026-qasp-vector-search-policy-2607.29606-2026-08-03.md (QASP ANN); @sources/arxiv-zhang-2026-extractbench-schema-guided-extraction-2607.29677-2026-08-03.md (ExtractBench IE)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @entities/tools/denseon-lateon.md (QASP infra note), @wiki/index.md, @sweeps/2026-08-03-daily.md
- **Phase-0** — `scripts/adopt_k150_phase0.sh` (all OUT-OF-SCOPE; ExtractBench GitHub 404 Watch; Quake related-not-this-paper Watch; 0 MB local adopt)
- **Phase-1** — no new SEO wires (no ADOPT/GO); DenseOn remains `policy_wired`
- **Cross-wiki** — Atto ExtractBench; CCC PEFT + QASP + ExtractBench; OSINT QASP thin
- **SEO hands-on / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lanes still noisy (K141–K150)

## [2026-07-31] phase1 | SEO/GEO adopt-wire backlog clear

- **Policy rule** — `.cursor/rules/cemini-phase1-seo-geo-wires.mdc` (alwaysApply): dual GEO Claude skills, Easy Review/GBP hands-on, DenseOn/LateOn probe
- **CLAUDE.md** — new Phase-1 section pointing at policy rule + `adopted-geo-tools` runtime skill
- **Entity stamps** — all 47 `wiki/entities/tools/*` now have `wire_status` ≠ unwired (6 policy / 3 runtime / 28 wont_wire / 10 deferred)
- **Runtime** — E-GEO / geo-optimizer / wondelai via `.cursor/skills/adopted-geo-tools/SKILL.md`; **MCP** `geo-optimizer` → `/Users/claudiobarone/.local/bin/geo-mcp` in `.cursor/mcp.json` (`uv tool install --with 'mcp>=1.0,<2' 'geo-optimizer-skill[mcp]'`)
- **Deferred next actions** — seomachine (DataForSEO), claude-ads (security issues), saas-boilerplate + Adopt-eligible pending Phase-0 (taste/social/notfair/goaccess/open-seo/digital-marketing-pro/pm-claude-skills)
- **Skipped** — Image-gen / 3D local wires; no Harbor/ORCA/AskChem MCP

## [2026-07-31] ingest | K149 arXiv API false-positive batch (4 OOD)

- **Inbox** — 4 PDFs; **0** in-scope for local SEO/GEO
- **Overflow** — @sources/arxiv-bushnell-2026-indelfreealigner-2607.27291-2026-07-31.md (genomics); @sources/arxiv-gong-2026-orca-bench-oncall-agents-2607.28545-2026-07-31.md (ORCA-bench); @sources/arxiv-jensen-2026-bootes-iii-styx-2607.28594-2026-07-31.md (Boo3/Styx); @sources/arxiv-heckman-2026-seiberg-dualities-ml-2607.28628-2026-07-31.md (Seiberg ML)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-07-31-daily.md
- **Phase-0** — `scripts/adopt_k149_phase0.sh` (all OUT-OF-SCOPE; ORCA Harbor ~50GB Watch; no SEO local adopt)
- **Cross-wiki** — CCC ORCA + Seiberg thin; Cyber ORCA oncall RCA
- **SEO hands-on / Atto / TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo + local-seo arXiv API lanes still noisy (K141–K149)

## [2026-07-30] ingest | K148 DenseOn/LateOn + 2 OOD

- **Inbox** — 3 PDFs; **1** in-scope (DenseOn/LateOn), **2** overflow
- **In-scope** — @sources/arxiv-sourty-2026-denseon-lateon-open-retrieval-2607.27178-2026-07-30.md → @entities/tools/denseon-lateon.md; GEO hub + adaptive-RAG / evidence / visibility backlinks
- **Overflow** — @sources/arxiv-shikhman-2026-latent-risk-neutral-densities-2607.27188-2026-07-30.md (RND options → OSINT+Gambling); @sources/arxiv-agarwal-2026-quadratic-axion-couplings-2607.27190-2026-07-30.md (axion → overflow only)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @concepts/generative-engine-optimization.md, @wiki/index.md, @sweeps/2026-07-30-daily.md
- **Phase-0** — `scripts/adopt_k148_phase0.sh`: DenseOn/LateOn weights **Watch** (~600MB over cap); adopted `pylate`+`fast-plaid` (~7MB) under `raw-sources/tools/`
- **Briefs** — SEO hands-on passage probe; Atto multilingual retrieval; OSINT RND; Gambling RND; CCC RAG advisory (no prod scp)
- **TipDrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API still noisy (2/3 FP this pass; DenseOn was a true hit)

## [2026-07-29] ingest | K147 arXiv API false-positive batch (3 OOD)

- **Inbox** — 3 PDFs; **0** in-scope for local SEO/GEO
- **Overflow** — @sources/arxiv-atlas-2026-large-r-jet-calibration-run2-2607.25893-2026-07-29.md (ATLAS jets); @sources/arxiv-yap-2026-eigenframe-topology-efg-2607.26008-2026-07-29.md (EFG topology); @sources/arxiv-dey-2026-quickgwecc-eccentric-pta-2607.26051-2026-07-29.md (QuickGWecc)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-07-29-daily.md
- **Phase-0** — `scripts/adopt_k147_phase0.sh` (all OUT-OF-SCOPE; no SEO local adopt)
- **Cross-wiki** — OSINT thin Bayes brief (QuickGWecc projection/shape); ATLAS + EFG overflow-only
- **SEO hands-on / Atto / David / tipdrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lane still noisy (K141–K147)

## [2026-07-28] voice pass | GuruWatcher Outlier + X Article ship-ready paste

- **Brief:** `briefs/2026-07-27_guruwatcher-outlier-x-article.md` upgraded outline → paste packages (Cyril voice, no em dashes, IP boundary intact)
- **Outlier title:** Discord Only Fires When the Newsletter Level Is Real (~1.5k)
- **X Article title:** The Newsletter Bot That Refuses to Hallucinate Levels (~0.9k+ after expand)
- **Notes:** @concepts/guruwatcher-outlier-x-article-notes.md → SHIP-READY
- **Voice table:** @concepts/x-account-voice-and-format.md row flipped Brief ready → SHIP-READY
- **Still optional before publish:** Discord fire screenshot; confirm Outlier issue # (likely 8)
- **Ship order:** Outlier first, X Article D+2

## [2026-07-27] brief | GuruWatcher Outlier + X Article pack

- **Brief:** `briefs/2026-07-27_guruwatcher-outlier-x-article.md` — dual spine for Outlier Weekly + X Article (alert-only newsletter → Discord)
- **Queue notes:** @concepts/guruwatcher-outlier-x-article-notes.md
- **Guardrails:** private repo (no fork CTA); alert-only; verbatim levels; Macro Charts named without dumping paid text
- **Blocked on ship:** one clean Discord fire screenshot (dedicated webhook installed on prod 2026-07-27)
- **Updated:** @wiki/index.md, @concepts/x-account-voice-and-format.md (published arc row)

## [2026-07-26] ingest | K146 arXiv API false-positive backlog (3 OOD from 2026-07-24)

- **Inbox** — 3 PDFs sitting since 2026-07-24 (also noted on 2026-07-25/26); **0** in-scope for local SEO/GEO
- **Overflow** — @sources/arxiv-breitenmoser-2026-beap-neutron-source-id-2607.21543-2026-07-26.md (BEAP neutron); @sources/arxiv-cai-2026-sequential-eqa-memory-bottlenecks-2607.21571-2026-07-26.md (sequential EQA memory); @sources/arxiv-qi-2026-bias-aware-compositional-robot-data-2607.21582-2026-07-26.md (factor-bias robot data)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-07-24-daily.md, @sweeps/2026-07-25-daily.md, @sweeps/2026-07-26-daily.md
- **Phase-0** — `scripts/adopt_k146_phase0.sh` (all OUT-OF-SCOPE; EQA GitHub URL truncated; no SEO local adopt)
- **Cross-wiki** — cyber (BEAP); OSINT + CCC + poker (EQA memory); TipDrop/David + Image Gen (factor bias)
- **SEO hands-on / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lane still noisy (K141–K146)

## [2026-07-23] ingest | K145 arXiv API false-positive batch (3 OOD)

- **Inbox** — 3 PDFs; **0** in-scope for local SEO/GEO
- **Overflow** — @sources/arxiv-aragon-2026-gabidulin-constant-time-rqc-2607.20305-2026-07-23.md (Gabidulin/RQC); @sources/arxiv-tootoonian-2026-smell-in-stereo-2607.20307-2026-07-23.md (olfaction); @sources/arxiv-closset-2026-tqft-argyres-douglas-2607.20308-2026-07-23.md (hep-th TQFT)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-07-23-daily.md
- **Phase-0** — `scripts/adopt_k145_phase0.sh` (all OUT-OF-SCOPE; no public Gabidulin repo; no SEO local adopt)
- **Cross-wiki** — cybersecurity (Gabidulin constant-time RQC); smell + TQFT overflow-only
- **SEO hands-on / David / tipdrop / poker / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lane still 3/3 false positives (K141–K145)

## [2026-07-22] ingest | K144 arXiv API false-positive batch (3 OOD)

- **Inbox** — 3 PDFs; **0** in-scope for local SEO/GEO
- **Overflow** — @sources/arxiv-smirnov-2026-erank-latent-image-richness-2607.19315-2026-07-22.md (ERank vision); @sources/arxiv-albert-2026-dark-matter-13mev-mkid-2607.19319-2026-07-22.md (hep-ex); @sources/arxiv-dokme-2026-malora-mara-state-space-adapters-2607.19326-2026-07-22.md (MaLoRA/MaRA)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-07-22-daily.md
- **Phase-0** — `scripts/adopt_k144_phase0.sh` (all OUT-OF-SCOPE; no code; no SEO local adopt)
- **Cross-wiki** — Image Gen + TipDrop/David (ERank); OSINT + CCC + poker (MaLoRA/MaRA); dark matter overflow-only
- **SEO hands-on / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lane 3/3 false positives again (K141/K143/K144)

## [2026-07-20] ingest | K143 arXiv API false-positive batch (3 OOD)

- **Inbox** — 3 PDFs; **0** in-scope for local SEO/GEO
- **Overflow** — @sources/arxiv-mcclendon-2026-model-merging-joint-rl-2607.16062-2026-07-20.md (AppWorld merge vs joint RL); @sources/arxiv-egan-2026-complex-generalised-weighing-matrices-2607.16069-2026-07-20.md (CGW/QECC); @sources/arxiv-gnedin-2026-memoryless-best-choice-2607.16145-2026-07-20.md (memoryless best-choice)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md, @sweeps/2026-07-20-daily.md
- **Phase-0** — `scripts/adopt_k143_phase0.sh` (all OUT-OF-SCOPE; no SEO local adopt — maml-agent/appworld-rl OOD + GPU/vLLM)
- **Cross-wiki** — OSINT + CCC (model merging); cybersecurity (CGW→QECC); poker arena + Gambling (memoryless threshold)
- **SEO hands-on / David / tipdrop / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lane 3/3 false positives again (same as K141)

## [2026-07-18] cursor | federate adopted-geo-tools skill

- **Canon** — `.cursor/skills/adopted-geo-tools/SKILL.md` (absolute `SEO_ROOT` so it works from any workspace)
- **Sync** — CCC `scripts/sync_federation_cursor_skills.sh` now includes `DOMAIN_SKILL_DIRS` → user-global + 20 workspaces (tipdrop, OSINT, gambling, CeminiSuite, …)
- **Operator** — re-run sync after editing this skill; no per-repo hand copies

## [2026-07-18] adopt | raise budget to 750MB + wire tools into use

- **Budget** — raised adopt cap **500 → 750 MB** for full E-GEO HF `data/` (~624 MB); total adopts ~696 MB
- **Wired** — `scripts/e_geo_rewrite_service_page.py` (used: competitive-style sample rewrite); `scripts/run_geo_audit.sh` (used: smoke audit of Google AI docs → `briefs/2026-07-18_geo-optimizer-audit.txt`); wondelai CRO Big-5 → @concepts/website-essentials-local-business.md; Cursor skill `.cursor/skills/adopted-geo-tools/SKILL.md`
- **Operator blockers** — fill @entities/companies/shop-1.md website URL for a real GEO audit; optional `npx skills add wondelai/skills/cro-methodology --global`
- **Updated** — entity pages e-geo / geo-optimizer / wondelai; @concepts/e-geo-universal-rewrite-playbook.md; `scripts/adopt_k142_phase0.sh`

## [2026-07-18] adopt | local CONDITIONAL-GO clones + E-GEO slim HF

- **E-GEO** — slim HF → `raw-sources/datasets/E-GEO` (~91 MB); skipped `queries_products` + `train_val_full` (≈558 MB)
- **geo-optimizer-skill** (K134) — `raw-sources/tools/geo-optimizer-skill` (~62 MB, MIT)
- **wondelai/skills** (K113) — `raw-sources/tools/wondelai-skills` (~8.7 MB, MIT)
- **Total adopt disk** — ~163 MB (under 500 MB)
- **Skipped (pending Phase-0)** — taste-skill, social-media-skills, notfair-toprank, goaccess, open-seo
- **Skipped (over budget / REFERENCE)** — full E-GEO HF corpus; agent-ready (no code)
- **Updated** — @entities/tools/e-geo.md, @entities/tools/geo-optimizer-skill.md, @entities/tools/wondelai-skills.md, @sources/arxiv-bagga-2026-e-geo-ecommerce-testbed-2511.20867-2026-07-18.md, `scripts/adopt_k142_phase0.sh`

## [2026-07-18] ingest | K142 E-GEO testbed + agent-ready websites (Brave rescue)

- **Inbox** — overnight empty (3 K141 dupes skipped); Brave rescue fetched 2 in-scope PDFs
- **Sources** — @sources/arxiv-bagga-2026-e-geo-ecommerce-testbed-2511.20867-2026-07-18.md; @sources/arxiv-elnaffar-2026-agent-ready-websites-2607.12056-2026-07-18.md
- **New** — @concepts/e-geo-universal-rewrite-playbook.md; @concepts/agent-ready-website-local-bm.md; @entities/tools/e-geo.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/website-essentials-local-business.md, @concepts/geo-visibility-vector-protocol.md, @concepts/agent-first-web-atml-framework.md, @concepts/federated-daily-research-digest.md, @concepts/competitive-geo-citation-factors.md, @concepts/content-strategy-local.md, @concepts/schema-markup-local.md, @concepts/google-business-profile.md, @concepts/canonical-business-facts-geo.md, @sources/aggarwal-2024-geo-paper.md, @sources/arxiv-martinez-2026-critical-survey-geo-2607.14035-2026-07-16.md, @wiki/index.md, @sweeps/2026-07-18-daily.md
- **Phase-0** — `scripts/adopt_k142_phase0.sh` (E-GEO CONDITIONAL-GO no LICENSE; agent-ready REFERENCE)
- **Local adopt** — `raw-sources/tools/E-GEO` (~1.4 MB shallow); HF dataset Watch (not pulled)
- **Briefs (2 hands-on)** — rewrite audit + agent-ready audit (gitignored `briefs/`)
- **Cross-wiki** — CCC thin steal `Cemini claude code CCC/briefs/2026-07-18_k142-agent-ready-websites-from-seo.md`
- **Poker / David / tipdrop / prod** — SKIP (no arena / ComfyUI / XSP hook)

## [2026-07-17] ingest | K141 arXiv API false-positive batch (3 OOD)

- **Inbox** — 3 PDFs; **0** in-scope for local SEO/GEO
- **Overflow** — @sources/arxiv-ronchini-2026-swift-bat-glimpse-2607.15130-2026-07-17.md (Swift BAT astrophysics); @sources/arxiv-sankar-2026-quantum-spin-zprime-ttbar-2607.15153-2026-07-17.md (HEP Z′); @sources/arxiv-dutta-2026-stigmergic-graph-memory-mapd-2607.15182-2026-07-17.md (SGM warehouse MAPD)
- **Updated** — @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k141_phase0.sh` (all OUT-OF-SCOPE; no local adopt)
- **Cross-wiki** — game-dev + OSINT briefs for SGM; poker arena delta (stigmergic spot-class ranking)
- **SEO hands-on / David / tipdrop / prod** — SKIP
- **Hygiene** — geo-aeo arXiv API lane 3/3 false positives again; consider query tighten

## [2026-07-16] ingest | K140 Martinez GEO critical survey + 2 OOD archives (3 arXiv)

- **Inbox** — 3 PDFs; GEO survey ingested; biosecurity + optomechanics overflow
- **Source (core)** — @sources/arxiv-martinez-2026-critical-survey-geo-2607.14035-2026-07-16.md
- **New** — @concepts/geo-visibility-vector-protocol.md
- **Overflow** — @sources/arxiv-guntoro-2026-evo2-biosecurity-metagenomic-2607.14070-2026-07-16.md; @sources/arxiv-hyatt-2026-sail-membranes-optomechanical-2607.14089-2026-07-16.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/geo-visibility-measurement.md, @concepts/competitive-geo-citation-factors.md, @concepts/ai-citation-sourcing-geo.md, @concepts/citation-verification-aeo.md, @sources/aggarwal-2024-geo-paper.md, @concepts/federated-daily-research-digest.md, @concepts/corpus-overflow-out-of-scope.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k140_phase0.sh` (survey REFERENCE; ancillary CSVs Adopt ~15KB; OOD no-adopt)
- **Local adopt** — `raw-sources/ancillary/arxiv-2607.14035/{literature_matrix,search_protocol}.csv`
- **Brief (1 hands-on)** — visibility vector probe protocol (`briefs/2026-07-16_k140-geo-visibility-vector-probe-protocol-hands-on.md`)
- **Cross-wiki** — cybersecurity brief for Evo2 biosecurity (`Cybersecurity wiki/briefs/2026-07-16_k140-evo2-biosecurity-metagenomic-probes-from-seo.md`)
- **Poker / David / prod** — SKIP (no arena / ComfyUI / XSP hook)

## [2026-07-15] ingest | K139 DeepSearch-World process-verified agentic search (1 arXiv)

- **Inbox** — 1 PDF (arXiv 2607.07820 DeepSearch-World) archived to `cemini-egress-fi:/opt/cemini-bulk/research/seo/`
- **Source** — @sources/arxiv-geng-2026-deepsearch-world-self-distillation-2607.07820-2026-07-15.md
- **New** — @concepts/process-verified-agentic-search-geo.md
- **Updated** — @concepts/evidence-ecosystem-geo.md, @concepts/generative-engine-optimization.md, @concepts/adaptive-rag-internal-linking-geo.md, @concepts/geo-visibility-measurement.md, @concepts/federated-daily-research-digest.md, @sources/arxiv-ye-2026-ecogeo-trajectory-aware-evidence-ecosystems-2605.12887-2026-07-04.md, @sources/score-2026-self-evolving-deep-research.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k139_phase0.sh` (REFERENCE/Watch; code+420K not released; no local adopt)
- **Brief (1 hands-on)** — entity-hit agent path audit (`briefs/2026-07-15_k139-entity-hit-agent-path-audit-hands-on.md`)
- **Poker delta** — OSINT `agents/devfun-poker-arena/briefs/2026-07-15_k139-deepsearch-scaffold-staged-reflection-delta.md` (on top of shipped K161 filter); mirrored to Gambling arena briefs
- **David / tipdrop** — SKIP (no ComfyUI/image path)
- **Prod scp** — SKIP (default wiki-only)
- **Federated note** — OSINT+Gambling already ingested 2026-07-13; SEO adds GEO operator angle

Append-only chronological log of wiki operations: scaffolding, ingests, lints, distributions. Most recent at top.

## [2026-07-14] style-pass | OW7 wikilint / contribution rate

- **Brief:** `briefs/2026-07-14_outlier-weekly-issue7-wikilint-contribution-rate.md` — voice pass vs `@concepts/x-account-voice-and-format.md`
- **Pass:** Cyril checklist (failure open, 4 modes, CLI+checklist, contribution rate, limitation)
- **Cuts:** "steal these names"; Not X / Not Y stack; bold lead-ins; Article #1/#2 insider aside; newsletter-admin closer; em dashes in paste + X replies

## [2026-07-08] style-pass | CXW/GEO/TH turnkey postmortem Article (new after Jul 6)

- **New Article notes:** `@concepts/x-article-cxw-geo-th-postmortem-notes.md` — companion to published Jul 6 vindication; hook = right on sale / wrong on pop
- **Paste brief (OSINT):** `Desktop/OSINT WORKSPACE/briefs/2026-07-08_cxw-geo-th-turnkey-postmortem-x-article.md`
- **Voice table:** operator Jul 6 LIVE + Jul 8 Ready rows on `@concepts/x-account-voice-and-format.md`
- **Steal:** flat-close failure open; 6 right / 5 wrong; fade stack; TH cousin not clone; Aug 5/6 CTA
- **Avoid:** re-vindicating the 8-K; Dilley turnkey as base case; em dashes; line-per-sentence paste

## [2026-07-06] brief | CXW turnkey 8-K vindication — X Article + GEO chase

- **Brief:** `briefs/2026-07-06_cxw-turnkey-8k-vindication-x-article.md` — paste-ready X Article; opener tweet + reply stack; GEO sympathy/chase frame
- **Event:** CoreCivic 8-K (Jul 2 close / Jul 6 announce) — Cal City $732.6M + Otay $739.2M = **$1.5B gross**, **~$1.1B net**; retains ICE management contracts; additional ICE sale talks
- **Updated:** `briefs/2026-07-03_cxw-geo-outlier-front-to-back-thesis.md` (vindication addendum), `briefs/2026-06-26_cxw-geo-detention-turnkey-wsb-handoff.md`, `wiki/index.md`
- **Primary:** https://ir.corecivic.com/news-releases/news-release-details/corecivic-sells-two-detention-facilities

## [2026-07-04] ingest | K138 daily digest — EcoGEO trajectory-aware evidence ecosystems (1 arXiv)

- **Inbox** — 1 PDF (arXiv 2605.12887 EcoGEO) archived to `cemini-egress-fi:/opt/cemini-bulk/research/seo/`
- **Source** — @sources/arxiv-ye-2026-ecogeo-trajectory-aware-evidence-ecosystems-2605.12887-2026-07-04.md
- **New** — @concepts/evidence-ecosystem-geo.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/adaptive-rag-internal-linking-geo.md, @concepts/ai-citation-sourcing-geo.md, @concepts/geo-visibility-measurement.md, @concepts/content-strategy-local.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k138_phase0.sh` (EcoGEO REFERENCE; no public-web synthetic evidence adoption)
- **Brief (1 hands-on)** — evidence ecosystem GEO audit (`briefs/2026-07-04_k138-evidence-ecosystem-geo-audit-hands-on.md`)
- **Operator note** — coordinate real evidence paths (GBP/site/reviews/citations); do not fabricate support pages or planted forum/social proof

## [2026-07-03] ingest | K137 daily digest — GBP missing reviews + additive restrictions (0 arXiv)

- **Inbox** — empty (no PDFs)
- **Source** — @sources/seroundtable-2026-gbp-review-loss-restrictions-2026-07-03.md
- **Updated** — @concepts/reviews-reputation-management.md, @concepts/google-business-profile.md, @entities/platforms/google-business-profile.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k137_phase0.sh` (SERoundtable REFERENCE; first-party GBP Help already K136; vendor rows skipped)
- **Brief (1 hands-on)** — GBP review loss + restriction response (`briefs/2026-07-03_k137-gbp-review-loss-restriction-response-hands-on.md`)
- **Operator note** — distinguish platform bug / suspicious-review pause from policy restriction; preserve weekly review-count screenshots

## [2026-07-03] brief | CXW/GEO Outlier front-to-back article handoff

- **Brief (1 master):** `briefs/2026-07-03_cxw-geo-outlier-front-to-back-thesis.md` — article spine from warehouse failure → turnkey pivot → funding → site sequencing → Cal City/Bonta → Florence/J&A trap → recorder monitor negatives → BOP closure counterpoint.
- **Updated:** `briefs/2026-06-26_cxw-geo-detention-turnkey-wsb-handoff.md` now points to the master Outlier brief; `wiki/index.md` adds the brief row.
- **Frame:** real thesis / dirty timing; base case contract continuity, upside tail turnkey 8-K; avoid overclaims on BOP privatization, Nantucket jet routing, Florence CAFCC, and options flow.

## [2026-07-02] ingest | K136 daily digest — Google Search Central first-party GEO + GBP reviews (0 arXiv)

- **Inbox** — empty (10 non-arXiv hits; wiki dupes skipped)
- **Sources** — Search Central AI optimization guide; GBP Help tips to get more reviews (3474122)
- **New** — @sources/google-search-central-2026-ai-optimization-guide.md, @sources/google-business-profile-help-2026-tips-get-more-reviews-3474122.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/reviews-reputation-management.md, @concepts/review-response-templates.md, @concepts/schema-markup-local.md, @concepts/google-business-profile.md, @sources/techwyse-2026-google-good-seo-is-good-geo-kraham-2026-06.md, @entities/tools/geo-optimizer-skill.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k136_phase0.sh` (both CORE first-party; vendor rows skipped)
- **Brief (1 hands-on)** — Google first-party GEO + review checklist (`briefs/2026-07-02_k136-google-first-party-geo-review-checklist-hands-on.md`)
- **Wiki-cited brief audit** — K120–K135 hands-on suite confirmed git-tracked

## [2026-07-01] ingest | K135 daily digest — review compliance + HubSpot AEO primer (0 arXiv)

- **Inbox** — empty (Žatuchin + KARLA dupes; non-arXiv skipped)
- **Sources** — Salon Today 2026-06-24 review gating / FTC enforcement; HubSpot 2026-06-29 AI search optimization primer
- **New** — @sources/salon-today-2026-review-gating-ftc-compliance-dodson-2026-06-24.md, @sources/hubspot-2026-ai-search-optimization-aeo-primer-2026-06-29.md
- **Updated** — @concepts/reviews-reputation-management.md, @concepts/generative-engine-optimization.md, @concepts/geo-visibility-measurement.md, @entities/platforms/google-business-profile.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k135_phase0.sh` (Salon Today REFERENCE; HubSpot REFERENCE; news dupes skipped)
- **Brief (1 hands-on)** — review compliance vendor audit (`briefs/2026-07-01_k135-review-compliance-vendor-audit-hands-on.md`)
- **Wiki-cited brief audit** — K120–K134 hands-on suite confirmed git-tracked (21 briefs)

## [2026-06-30] ingest | K134 daily digest — zero-click AEO + geo-optimizer-skill Phase-0 (0 arXiv)

- **Inbox** — empty (KARLA dupe skipped)
- **Sources** — HousingWire 2026-06-29 zero-click AEO / GBP AI feed
- **New** — @sources/housingwire-2026-answer-engine-optimization-zero-click-gbp-2026-06-29.md, @entities/tools/geo-optimizer-skill.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/google-business-profile.md, @concepts/geo-visibility-measurement.md, @entities/tools/geo-seo-claude.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k134_phase0.sh` (HousingWire REFERENCE; Auriti CONDITIONAL-GO — ignore llms.txt for Google)
- **Brief (1 hands-on)** — AI citation vs click audit (`briefs/2026-06-30_k134-ai-citation-vs-click-audit-hands-on.md`)

## [2026-06-29] ingest | K133 daily digest — wiki-cited brief backfill (0 arXiv)

- **Inbox** — empty (4 arXiv dupes; non-arXiv skipped)
- **Brief backfill (git-track)** — K124 adversarial citation audit; K100 two-shop internal-link audit + eastside example
- **Updated** — @concepts/citation-verification-aeo.md (K124 hands-on link)
- **Phase-0** — `scripts/adopt_k133_phase0.sh` (no new sources; news dupes skipped)

## [2026-06-28] ingest | K132 daily digest — KARLA canonical-fact KB layer (1 arXiv)

- **Sources** — arXiv 2606.26807 (Crespin KARLA knowledge-base augmented retrieval)
- **New** — @sources/arxiv-crespin-2026-karla-knowledge-base-augmented-retrieval-2606.26807-2026-06-28.md, @concepts/canonical-business-facts-geo.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/citation-verification-aeo.md, @concepts/schema-markup-local.md, @concepts/google-business-profile.md, @concepts/reviews-reputation-management.md (incentivized-review news cite), @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k132_phase0.sh` (KARLA REFERENCE; news dupes skipped)
- **Brief (1 hands-on)** — canonical fact sync audit (`briefs/2026-06-28_k132-canonical-fact-sync-audit-hands-on.md`)
- **PDF** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — KB edits beat parametric memory in paper; 1-hop RAG can ignore retrieved facts `[NEEDS VERIFICATION 2026-06-28]` on local hours/price queries

## [2026-06-27] ingest | K131 daily digest — Google entity-model news lane (0 arXiv)

- **Inbox** — empty (0 PDFs; paper hits non-arXiv or wiki dupes)
- **Sources** — Search Engine Land 480625 (Google LLM patent entity characterization); TechWyse/Kraham “Good SEO is good GEO” (Think with Google June 2026 summary)
- **New** — @sources/searchengineland-2026-google-llm-patent-entity-characterization-480625.md, @sources/techwyse-2026-google-good-seo-is-good-geo-kraham-2026-06.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/schema-markup-local.md, @concepts/google-business-profile.md, @entities/tools/google-search-console.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k131_phase0.sh` (both REFERENCE journalism; R2/R4–R6 syndicated rows SKIP)
- **Brief (1 hands-on)** — entity evidence audit (`briefs/2026-06-27_k131-entity-evidence-audit-hands-on.md`)
- **News skipped** — vendor playbook (R2), KBEW dental syndication (R4–R6)
- **Operator note** — patent ≠ product; llms.txt not needed for Google Search per June 2026 messaging `[NEEDS VERIFICATION 2026-06-27]`

## [2026-06-26] ingest | K130 daily digest — Žatuchin citation sourcing (earned-media GEO layer) (1 arXiv)

- **Sources** — arXiv 2606.25787 (Žatuchin LLM brand reputation sourcing across languages)
- **New** — @sources/arxiv-zatuchin-2026-llm-brand-reputation-sourcing-2606.25787-2026-06-26.md, @concepts/ai-citation-sourcing-geo.md
- **Updated** — @concepts/citation-building.md, @concepts/competitive-geo-citation-factors.md, @concepts/geo-visibility-measurement.md, @concepts/generative-engine-optimization.md, @concepts/multilingual-geo-audit.md, @entities/tools/rankfor-ai.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k130_phase0.sh` (Žatuchin REFERENCE; Zenodo + open.rankfor.ai data; no SaaS audit)
- **Brief (1 hands-on)** — earned-media citation audit (`briefs/2026-06-26_k130-earned-media-citation-audit-hands-on.md`)
- **PDF** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — 85.7% third-party citation share; Wikipedia #1 in 11/12 languages `[NEEDS VERIFICATION 2026-06-26]` on local barbershop queries

## [2026-06-25] ingest | K129 daily digest — ABSA peer-review aspect steal + duplicate re-archives (3 arXiv)

- **Sources** — arXiv 2606.24188 (Han ABSA peer-review evolution); 2606.20853 ReSequel re-fetch (K128 duplicate); 2606.19893 MetaResearcher re-fetch (K124 duplicate)
- **New** — @sources/arxiv-han-2026-aspect-sentiment-peer-review-evolution-2606.24188-2026-06-25.md
- **Updated** — @concepts/reviews-reputation-management.md, @concepts/review-response-templates.md, @concepts/corpus-overflow-out-of-scope.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k129_phase0.sh` (Han REFERENCE LICENSE null; ReSequel + MetaResearcher DUPLICATE-ARCHIVE)
- **Briefs (1 hands-on)** — negative review aspect-theme audit
- **Brief backfill** — git-track K120–K127 hands-on suite cited in wiki (`briefs/2026-06-16_k120-*` … `2026-06-23_k127-*`)
- **PDFs** → `raw-sources/` + egress-fi archive; inbox cleared

## [2026-06-24] ingest | K128 daily digest — Language Blind Spot multilingual GEO + review polarity bias + archives (5 arXiv)

- **Sources** — arXiv 2606.23165 (Žatuchin Language Blind Spot); 2606.22745 (Rajiv sentiment polarity); 2606.20853 ReSequel → @osint-wiki brief; 2606.19893 MetaResearcher re-fetch (K124 duplicate); 2606.19635 Token Factory archive
- **New** — @sources/arxiv-zatuchin-2026-language-blind-spot-multilingual-geo-2606.23165-2026-06-24.md, @concepts/multilingual-geo-audit.md, @sources/arxiv-rajiv-2026-sentiment-polarity-bias-reviews-2606.22745-2026-06-24.md, @entities/tools/rankfor-ai.md, @sources/arxiv-chen-2026-token-factory-recommendation-2606.19635-2026-06-24.md
- **Updated** — @concepts/geo-visibility-measurement.md, @concepts/generative-engine-optimization.md, @concepts/llm-reputation-signals-geo.md, @concepts/reviews-reputation-management.md, @concepts/review-response-templates.md, @concepts/federated-daily-research-digest.md, @entities/tools/ranqo.md, @concepts/corpus-overflow-out-of-scope.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k128_phase0.sh` (Žatuchin/Rajiv REFERENCE; ReSequel CONDITIONAL-GO @osint-wiki; MetaResearcher DUPLICATE-ARCHIVE; Token Factory REFERENCE-ARCHIVE)
- **Briefs (2 hands-on)** — multilingual GEO query audit; review sentiment polarity check
- **Cross-wiki (OSINT)** — `briefs/2026-06-24_k128-resequel-llm-query-rewrite-handoff.md`
- **PDFs** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — English-only GEO audits understate local-champion recommendation share (+0.80 home-language shift vs +0.15 for globals) `[NEEDS VERIFICATION 2026-06-24]` on barbershop queries

## [2026-06-23] ingest | K127 daily digest — PEBM verified-mention framework + MetaResearcher re-archive (2 arXiv)

- **Sources** — arXiv 2606.21595 (Varga PEBM); 2606.19893 MetaResearcher re-fetch (K124 duplicate archive)
- **New** — @sources/arxiv-varga-2026-per-entity-bias-mapping-ai-visibility-2606.21595-2026-06-23.md, @concepts/per-entity-bias-mapping-geo.md
- **Updated** — @concepts/geo-visibility-measurement.md, @concepts/citation-verification-aeo.md, @concepts/generative-engine-optimization.md, @concepts/llm-brand-bias-geo-competition.md, @entities/tools/ranqo.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k127_phase0.sh` (PEBM REFERENCE Zenodo; MetaResearcher DUPLICATE-ARCHIVE)
- **Brief (1 hands-on)** — PEBM verified-mention audit (raw vs verified mention rate)
- **PDFs** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — high-salience brands: 52.7% fabricated citations vs 37.9% Tier 3 in Varga B2B panel `[NEEDS VERIFICATION 2026-06-23]` on local barbershop queries

## [2026-06-22] ingest | K126 daily digest — duplicate re-archive batch (2 arXiv) + GBP news lane

- **Sources** — arXiv 2606.16902 (BinTrack re-fetch — K125 game-dev); 2606.19893 (MetaResearcher re-fetch — K124 OSINT)
- **Updated (SEO)** — @concepts/federated-daily-research-digest.md, @concepts/google-business-profile.md (Collected Info + GA4/Gemini feature drift), @wiki/log.md
- **Phase-0** — `scripts/adopt_k126_phase0.sh` (both DUPLICATE-ARCHIVE; no new briefs)
- **PDFs** → `raw-sources/` + egress-fi archive; inbox cleared
- **News lane** — GBP Collected Info section, GBP+GA4+Gemini integration flagged `[NEEDS VERIFICATION 2026-06-22]`

## [2026-06-21] ingest | K125 daily digest — BinTrack spatial QA cross-wiki + duplicate re-archives (3 arXiv)

- **Sources** — arXiv 2606.16902 (BinTrack → game-dev); 2606.19893 + 2606.20235 re-fetch (K124/K123 duplicate archive)
- **Updated (SEO)** — @concepts/federated-daily-research-digest.md, @concepts/near-me-search.md, @wiki/log.md
- **Phase-0** — `scripts/adopt_k125_phase0.sh` (BinTrack CONDITIONAL-GO no LICENSE; MetaResearcher + ScholarQuest DUPLICATE-ARCHIVE)
- **Brief (1 hands-on)** — route-context local query audit (beyond static near-me)
- **Cross-wiki (game-dev)** — @game-dev-wiki/sources/arxiv-na-2026-binary-tracking-spatial-qa-2606.16902-2026-06-21.md, @game-dev-wiki/entities/tools/binarytracking.md, brief `briefs/research/bintrack-spatial-qa-steal-2026-06-21.md`
- **PDFs** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — route-aware AI queries ("on the way home") may diverge from radius near-me rankings `[NEEDS VERIFICATION 2026-06-21]`

## [2026-06-20] brief | WC Ticket Monitor — SEO advertising handoff

- **Brief** — `briefs/2026-06-20_wc-ticket-monitor-seo-advertising-handoff.md` (ready-for-draft)
- **Product** — https://github.com/cemini23/wc-ticket-monitor — hourly knockout ticket price alerts (FIFA official + TicketWave); distinct from World Cup Bot (PM)
- **Lane** — WC fans + OSS builders; X Article/thread, optional Outlier Weekly, GitHub topics
- **Wiki stubs queued** — `entities/tools/wc-ticket-monitor.md`, `concepts/wc-ticket-monitor-search-discovery.md`

## [2026-06-20] ingest | K124 daily digest — MetaResearcher adversarial deep research + ScholarQuest re-archive (2 arXiv)

- **Sources** — arXiv 2606.19893 (MetaResearcher → OSINT); 2606.20235 (ScholarQuest re-fetch — K123 duplicate archive)
- **Updated (SEO)** — @concepts/federated-daily-research-digest.md, @concepts/citation-verification-aeo.md, @concepts/agent-first-web-atml-framework.md, @entities/tools/geo-seo-claude.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k124_phase0.sh` (MetaResearcher REFERENCE; ScholarQuest DUPLICATE-ARCHIVE, LICENSE still null)
- **Briefs (1 hands-on)** — adversarial AI citation audit for local queries
- **Cross-wiki (OSINT)** — @osint-wiki/sources/arxiv-metaresearcher-deep-research-2606.19893-2026-06-20.md, @osint-wiki/entities/tools/metaresearcher.md, brief `briefs/2026-06-20_k124-metaresearcher-deep-research-handoff.md`
- **ScholarQuest** — OSINT pages unchanged (K123); GitHub LICENSE re-check 2026-06-20: still null
- **PDFs** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — one plausible misinformation source can collapse AI answer accuracy `[NEEDS VERIFICATION 2026-06-20]` on local near-me queries

## [2026-06-19] ingest | K123 daily digest — Ranqo GEO at scale + ScholarQuest cross-wiki (2 arXiv)

- **Sources** — arXiv 2606.20065 (Kumar/Ranqo production GEO); 2606.20235 (ScholarQuest agentic academic search → OSINT)
- **New (SEO)** — @sources/arxiv-kumar-2026-ranqo-geo-brand-visibility-scale-2606.20065-2026-06-19.md, @entities/tools/ranqo.md
- **Updated (SEO)** — @concepts/geo-visibility-measurement.md, @concepts/generative-engine-optimization.md, @concepts/competitive-geo-citation-factors.md, @concepts/content-strategy-local.md, @concepts/citation-building.md, @concepts/federated-daily-research-digest.md, @entities/tools/local-falcon.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k123_phase0.sh` (Ranqo REFERENCE; ScholarQuest CONDITIONAL-GO — no GitHub LICENSE)
- **Brief (1 hands-on)** — Ranqo-style tier + per-engine mention baseline
- **Cross-wiki (OSINT)** — @osint-wiki/sources/arxiv-scholarquest-agentic-academic-search-2606.20235-2026-06-19.md, @osint-wiki/entities/tools/scholarquest.md, brief `briefs/2026-06-19_k123-scholarquest-digest-eval-handoff.md`
- **PDFs** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — listicles 21% citations; own domain 2.9%; track mention not sentiment `[NEEDS VERIFICATION 2026-06-19]` on local queries

## [2026-06-18] ingest | K122 daily digest — incumbent brand bias / GEO competition (1 arXiv)

- **Source** — arXiv 2606.17443 (Chu & Hou): Conditional Monopoly (IAI=10.0 at identical specs); +0.075★ breaks lock-in; authority BSV +0.17★; multi-brand GEO PD (+0.802→+0.007 at k=9)
- **New** — @sources/arxiv-chu-2026-incumbent-brand-bias-llm-geo-2606.17443-2026-06-18.md, @concepts/llm-brand-bias-geo-competition.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/competitive-geo-citation-factors.md, @concepts/llm-reputation-signals-geo.md, @concepts/geo-visibility-measurement.md, @concepts/content-strategy-local.md, @concepts/federated-daily-research-digest.md, @sources/arxiv-hu-2025-adversarial-attacks-llm-search-2501.00745-2026-06-10.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k122_phase0.sh` (REFERENCE — academic audit; no code)
- **Brief (1 hands-on)** — Conditional Monopoly / tie-breaker audit for local service queries
- **PDF** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — break spec ties with real rating/price/volume; do not fabricate clinical authority claims `[NEEDS VERIFICATION 2026-06-18]` on barbershop queries

## [2026-06-17] ingest | K121 daily digest — WikiKV hierarchical wiki storage (1 arXiv)

- **Source** — arXiv 2606.14275 (WikiKV): path-indexed KV for LLM-curated hierarchical wikis; O(1) GET/LS; NAV(q,B) search-accelerated routing; WeChat production; AUTHTRACE 63.2% E2E correctness
- **New** — @sources/arxiv-wikikv-hierarchical-kv-2606.14275-2026-06-17.md, @entities/tools/wikikv.md
- **Updated** — @concepts/obsidian-integration.md, @concepts/adaptive-rag-internal-linking-geo.md, @concepts/federated-daily-research-digest.md, @concepts/generative-engine-optimization.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k121_phase0.sh` (REFERENCE — no public code)
- **Brief (1 prod)** — hierarchical wiki storage federation steal → **scp prod**
- **Cross-wiki** — @osint-wiki/sources/arxiv-wikikv-hierarchical-kv-2606.14275-2026-06-17.md, @osint-wiki/entities/tools/wikikv.md, @osint-wiki/concepts/wiki-tooling-evaluation.md update
- **PDF** → `raw-sources/` + egress-fi archive; inbox cleared

## [2026-06-16] ingest | K120 daily digest — 3 arXiv full ingest

- **Sources** — arXiv 2606.16344 (Baig hotel LLM reputation conjoint); 2606.11290 (FlowBank); 2606.17029 (DeepRubric)
- **New** — @sources/arxiv-baig-2026-hotel-llm-reputation-audit-2606.16344-2026-06-16.md, @sources/arxiv-yuan-2026-flowbank-agentic-workflows-2606.11290-2026-06-16.md, @sources/arxiv-zhu-2026-deeprubric-evidence-tree-2606.17029-2026-06-16.md, @concepts/llm-reputation-signals-geo.md, @entities/tools/flowbank.md, @entities/tools/deeprubric-code.md
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/competitive-geo-citation-factors.md, @concepts/reviews-reputation-management.md, @concepts/geo-visibility-measurement.md, @concepts/federated-daily-research-digest.md, @wiki/index.md
- **Phase-0** — `scripts/adopt_k120_phase0.sh` (DeepRubric Apache-2.0 REFERENCE; FlowBank project-page REFERENCE; hotel audit no code)
- **Briefs (3)** — hands-on reputation-signal audit; FlowBank conductor prod handoff; DeepRubric CCC wiki-ingest handoff → **prod scp (1):** FlowBank conductor brief
- **Cross-wiki** — CCC stubs: agent-workflow-portfolio-optimization, evidence-tree-rubric-supervision, tool entities
- **PDFs** → `raw-sources/` + egress-fi archive; inbox cleared
- **Operator note** — management response null at LLM selection; prioritize rating + price + volume `[NEEDS VERIFICATION 2026-06-16]` on barbershop queries

## [2026-06-16] cross-wiki handoff | dev.fun Tournament S1 Article brief

- **Brief** — `briefs/2026-06-16_devfun-tournament-s1-article-handoff.md` (full data pack: hero stats, top-5 field, loss attribution, Article beats)
- **Stub** — @concepts/devfun-tournament-s1-article-notes.md (queue + hook)
- **Source** — `../OSINT WORKSPACE/agents/devfun-poker-arena/briefs/2026-06-12_why-cemini-last-s1.md` + S1 export on `cemini-prod`
- **Lane** — X Article: prediction markets + agent OSS; Playground #1 → Tournament bust narrative

## [2026-06-10] ingest | AI visibility uncertainty + LLM search manipulation game theory (2 arXiv)

- **Sources** — 2603.08924 Sielinski (IQRush): citation visibility as stochastic estimators; bootstrap CI; platform sample-size targets; critique of GEO-BENCH without uncertainty. 2501.00745 Hu (ASU): ranking manipulation as Infinitely Repeated Prisoners' Dilemma; non-monotonic attack success; futile defense regions.
- **New** — @sources/arxiv-sielinski-2026-ai-visibility-uncertainty-2603.08924-2026-06-10.md, @sources/arxiv-hu-2025-adversarial-attacks-llm-search-2501.00745-2026-06-10.md, @concepts/geo-visibility-measurement.md
- **Updated** — @concepts/generative-engine-optimization.md (uncertainty bands + adversarial dynamics subsections; step 7 repeated sampling), @sources/aggarwal-2024-geo-paper.md (CI gap in GEO-BENCH), @concepts/competitive-geo-citation-factors.md, @entities/tools/local-falcon.md (SAIV noise floor), @concepts/federated-daily-research-digest.md, @wiki/index.md
- **PDFs** → `raw-sources/`; inbox cleared
- **Operator note** — local near-me queries untested `[NEEDS VERIFICATION 2026-06-10]`; SearchGPT may need >200 queries for stable share CI; do not attribute Aggarwal-scale lifts without pre/post bootstrap CIs

## [2026-06-09] style-pass | Posts.docx K108 | OSINT ingest

- **Batch** — @osint-wiki/sources/trading-posts-compilation-8-2026-06-09.md (6 posts)
- **Updated** — @concepts/x-account-voice-and-format.md (exemplars: @GodEyeDotFun, @raulvk, @Av1dlive, @0x_rody, @ArrakisFinance)
- **Formatting** — @Av1dlive THE HIVE docx has line-per-sentence breaks — merge before Article paste

## [2026-06-09] style-pass | Posts.docx K107 | OSINT ingest

- **Batch** — @osint-wiki/sources/trading-posts-compilation-7-2026-06-09.md (17 posts)
- **Updated** — @concepts/x-account-voice-and-format.md (exemplars: @PawelHuryn dynamic workflows, @cyrilXBT skills course, @Zephyr_hg Gmail MCP)
- **Steal** — workflow-as-code orchestrator pattern; Skills Purpose/Trigger template
- **Avoid** — @igor_mikerin referral-first PM posts; @maqxbt unverified Polystrat stats without primary source

## [2026-06-08] style-pass | Posts.docx K106 | OSINT ingest

- **Batch** — @osint-wiki/sources/trading-posts-compilation-6-2026-06-08.md (6 posts)
- **Updated** — @concepts/x-account-voice-and-format.md (exemplars: @whydeso, @RuujSs, @Zephyr_hg n8n, @AlphaCartell DexScreener MCP)
- **Article beats** — none new (n8n machine = SEO workflow lane only)

## [2026-06-08] ingest | Caption Injection multimodal G-SEO (1 arXiv)

- **Source** — 2511.04080 Caption Injection: first multimodal G-SEO; O-A-S caption → refine → inject into page text; MRAMG benchmark; +1.12% G-EVAL vs +0.71% fluency in multimodal sim; uniqueness dimension lift largest
- **New** — @sources/arxiv-caption-injection-2511.04080-2026-06-08.md
- **Updated** — @concepts/generative-engine-optimization.md (multimodal subsection + playbook step 8b), @concepts/competitive-geo-citation-factors.md (uniqueness/visual differentiation), @concepts/content-strategy-local.md (gallery caption pattern), @concepts/on-page-seo-local.md (caption injection under Image SEO), @concepts/google-business-profile.md (GBP ↔ website visual mirror), @concepts/federated-daily-research-digest.md, @sources/aggarwal-2024-geo-paper.md (MRAMG replication caveat), @wiki/index.md
- **PDF** → `raw-sources/`; inbox cleared
- **Operator note** — absolute lifts modest; local pages untested `[NEEDS VERIFICATION 2026-06-08]`; do not replace Aggarwal fluency/statistics/quotation stack

## [2026-06-07] style-pass | Posts.docx K103 | 5 long-forms | authors: @eng_khairallah1, @smaaaliy, @zeuuss_01, @BimbaCrypto, @RitOnchain

## [2026-06-06] smoke-test | AI Text Humanizer — NO-GO for marketing workflow

- **Installed** — `tools/ai-text-humanizer/` + `~/.cemini/venvs/ai-text-humanizer`; `scripts/run_ai_humanizer.sh`, `scripts/ai_humanizer_smoke_test.py`
- **Verdict** — academicizes copy (contractions expanded, random `Therefore/Furthermore`); worse for GBP/IG/service pages
- **Workflow** — explicitly excluded from @concepts/content-strategy-local.md; use marketingskills + Claude fluency edit instead
- **Entity** — @entities/tools/ai-text-humanizer-app.md upgraded CONDITIONAL-GO → **NO-GO**

## [2026-06-06] check | briefs/ — K102 ingest + two-shop audit links

- **Easy Review:** 0 new briefs since 2026-05-08 (`manual_17` only; below ≥3 pattern threshold)
- **K102:** `briefs/2026-06-06_k102-seo-ai-humanizer-from-osint.md` → @entities/tools/ai-text-humanizer-app.md + @sources/multi-wiki-tool-eval-k102-2026-06-06.md
- **Hands-on (staged):** linked `briefs/2026-06-05_two-shop-internal-link-audit.md` + eastside example from @concepts/adaptive-rag-internal-linking-geo.md Part B
- **No action:** 40+ historical briefs already wiki-ingested per prior log entries; Issue 3 / X Article / Reddit briefs remain hands-on deliverables

## [2026-06-06] ingest | K101 federation morning — Med-V1 evidence attribution (1 arXiv)

- **Source** — 2603.05308 Med-V1: 3B SLM for biomedical evidence attribution; GPT-4o/GPT-5 citation hallucination rates 43–56% on standard formats
- **Concept** — `citation-verification-aeo` (new): claim–source verification loop for operators
- **Updated** — @concepts/generative-engine-optimization.md, @concepts/competitive-geo-citation-factors.md, @concepts/adaptive-rag-internal-linking-geo.md, @concepts/federated-daily-research-digest.md, @sources/davidson-2026-factual-gv-gap.md, @sources/ptah-2026-verifiable-multimodal-deep-research.md
- **PDF** → `raw-sources/`; inbox cleared

## [2026-06-05] deep-pass | K100 arXiv — adaptive RAG + WebKnoGraph

- **Deep-read** @sources/arxiv-agent-orchestrated-adaptive-rag-2606.05658-2026-06-05.md — routing tree, DevOps vs MuSiQue tradeoffs, digest ingest implications
- **Deep-read** @sources/arxiv-webknograph-internal-linking-2606.06106-2026-06-05.md — four-metric pre-deploy checklist, five strategies, Kalicube findings
- **Upgraded** @concepts/adaptive-rag-internal-linking-geo.md — full synthesis (Part A orchestration + Part B link graph)
- **Updated** @concepts/generative-engine-optimization.md, @concepts/on-page-seo-local.md, @concepts/federated-daily-research-digest.md — bidirectional backlinks + operator subsections
- **Updated** @wiki/index.md
- **Brief staged:** `briefs/2026-06-05_two-shop-internal-link-audit.md` — hands-on 2-shop audit template

## [2026-06-05] ingest | K100 federation morning — adaptive RAG + WebKnoGraph (2 arXiv)

- **Sources** — 2606.05658 agent-orchestrated adaptive RAG; 2606.06106 WebKnoGraph internal linking
- **Concept** — `adaptive-rag-internal-linking-geo`
- **PDFs** → librarian; inbox cleared

## [2026-06-04] ingest | digest inbox — 2 arXiv (MEMENTO + SCORE)

**Digest sweep:** `wiki/sweeps/2026-06-04-daily.md` — 2 NEW PDFs from overnight Exa fetch.

- **New:** @sources/memento-2026-web-learning-signal-low-data.md — web as learning signal; AET + dual memory; sales/legal low-data eval `[TENTATIVE]`
- **New:** @sources/score-2026-self-evolving-deep-research.md — SCORE co-evolution framework; static LLM-judge saturation problem
- **Updated:** @concepts/generative-engine-optimization.md — deep-research synthesis cluster extended
- **Updated:** @concepts/federated-daily-research-digest.md, @concepts/high-ticket-smb-lead-generation.md
- **Updated:** @sources/ptah-2026-verifiable-multimodal-deep-research.md, @sources/davidson-2026-factual-gv-gap.md — verifier-harness backlinks
- **Moved:** 2 PDFs → `raw-sources/`
- **Lint:** 0 orphans, 0 bidirectional gaps, 0 dangling links

## [2026-06-04] lint | wiki health pass

- **Lint:** 0 orphans, 0 bidirectional gaps, 0 dangling `related:` (3 cross-wiki dangling unchanged — OSINT/cybersec paths)
- **Fixed:** sweep frontmatter (`sweeps/2026-06-03-daily.md`), 4 bidirectional gaps from prior K90/K97 passes

## [2026-06-04] style-pass | Posts.docx K98 | 3 long-forms | authors: horizon_trade_x, YahavFuchs, mphrediction (+ Voxyz funnel note)

- **New:** `sources/trading-posts-compilation-18-2026-06-04.md` — K98 cross-route stub
- **Updated:** @concepts/x-account-voice-and-format.md — YahavFuchs + mphrediction exemplar rows; K98 provenance
- **Updated:** @concepts/generative-engine-optimization.md — LLM referral traffic subsection `[TENTATIVE]`
- **Updated:** @concepts/x-article-3-notes.md — optional K98 Article beats
- **OSINT brief folded:** `2026-06-04_k98-seo-geo-llm-traffic-from-osint.md`

## [2026-06-04] ingest | briefs/ — Reddit filter + X Article #4 (local)

- **Reddit sitewide filter:** `briefs/2026-06-03_reddit-filter-safe-posts.md` → @entities/platforms/reddit.md (recovery playbook)
- **X Article #4:** `briefs/2026-06-04_world-cup-bot-x-article-runbook.md` already on @concepts/world-cup-bot-x-article-runbook-notes.md
- **Hands-on only (no wiki page):** `2026-06-03_fifa-quote-reddit-distribution.md`, `2026-06-04_world-cup-bot-x-article-hero-prompts.md`
- **Easy Review:** 0 new briefs since 2026-05-08 (below ≥3 threshold)

## [2026-06-03] style-pass | Posts.docx K97 | 6 long-forms | authors: horizon_trade_x, 0x_rody, RohOnChain, Gustafssonkotte, Zephyr_hg (+ CCC batch routed OSINT)

## [2026-06-03] ingest | briefs/ — K88 + K90 cross-wiki completion (wiki-ingested)

Finalized pending OSINT briefs with missing cross-route stubs and K90 concept pages.

- **K88 brief** — `2026-05-31_k88-seo-geo-claude-skills-from-osint.md` → `status: wiki-ingested`
- **New:** `sources/multi-wiki-tool-eval-v5-k88-2026-05-31.md` — cross-wiki stub (SEO slice)
- **Updated:** `entities/tools/seo-geo-claude-skills.md` — local K88 source backlink

- **K90 brief** — `2026-05-31_k90-seo-from-osint.md` → `status: wiki-ingested`
- **New:** `sources/trading-posts-compilation-16-2026-05-31.md` — Posts cross-route stub
- **New:** `concepts/high-ticket-sales-psychology.md` — @vizionaryfocuss Post 3
- **New:** `concepts/cold-email-outbound-agency.md` — @MichLieben Post 9
- **Updated:** `concepts/high-ticket-smb-lead-generation.md`, `concepts/x-account-voice-and-format.md`, `sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md`

## [2026-06-02] ingest | digest inbox — 2 arXiv (BESPOKE + Ptah); triage misroute

**Digest status:** AM LaunchAgent ran but wrote to wrong `projects/SEO` (template config) — 3 OOD PDFs archived to `raw-sources/digest-misroute-2026-06-02/`. Reinstalled wrapper → correct repo; manual run fetched 2 on-topic PDFs (deduped prior GEO papers).

- **New:** @sources/bespoke-2025-search-augmented-personalization-benchmark.md — personalized search-augmented LLMs [TENTATIVE for local]
- **New:** @sources/ptah-2026-verifiable-multimodal-deep-research.md — verifiable deep research / citation fidelity
- **Updated:** @concepts/generative-engine-optimization.md, @meta/daily-research-digest-cadence.md
- **New sweep:** `wiki/sweeps/2026-06-02-daily.md`
- **Skipped (OOD):** Eliot literature explorer, AI originality study, cross-domain ML generalization (misroute batch)
- **Lint:** 0 orphans, 0 bidirectional gaps, 0 dangling links

## [2026-06-02] query | YouTube @Cemini23 launch analytics → lessons filed

- **Source** — `sources/youtube-cemini23-launch-analytics-2026-06-02.md` (Studio export May 5 – Jun 1; live May 30)
- **Updated** — `entities/platforms/youtube.md` → **validated** + launch playbook (Short vs long, 16:9, titles, TTS sync)
- **Updated** — `sources/youtube-shorts-creator-growth-2026.md` — operator [CONFIRMED] backlink
- **Meta** — `LESSONS.md` entry; raw CSV in `briefs/youtube-cemini23/analytics-2026-06-02/` (gitignored)

style-pass | Posts.docx K93 | 31 posts (OSINT ingest) | garrytan harness thread + mixed PM/agent; low direct SEO voice density — skim only unless operator flags a post

style-pass | Posts.docx K92 | 12 posts | authors: @get_truenorth, @rohit4verse, @humzaakhalid, @peterom, @Voxyz_ai (+ sparse exports)

---

## [2026-06-01] ingest | digest inbox — 3 arXiv GEO/AEO papers

First federated-daily-digest inbox full ingest (`wiki/sweeps/2026-06-01-daily.md`).

- **New sources (3):** @sources/vishwakarma-2026-competitive-geo-sigir.md (deep-read), @sources/davidson-2026-factual-gv-gap.md (read), @sources/dong-2025-safesearch-red-teaming.md (skimmed, record-only)
- **New concept:** @concepts/competitive-geo-citation-factors.md — operator gatekeeper/differentiator digest from SIGIR '26
- **Updated:** @concepts/generative-engine-optimization.md — competitive citation + GV-gap sections
- **Updated:** @concepts/content-strategy-local.md, @concepts/website-essentials-local-business.md — explicit pricing / recency for competitive GEO
- **Updated:** @sources/aggarwal-2024-geo-paper.md — backlink to SIGIR follow-up
- **Cross-wiki:** @cybersecurity-wiki/sources/dong-2025-safesearch-red-teaming.md stub (SafeSearch primary domain)
- **Moved:** 3 PDFs → `raw-sources/`
- **Lint:** 0 orphans, 0 bidirectional gaps, 0 dangling links

## [2026-06-01] ingest | briefs/ — K93 federated digest + goaccess (1 new)

- **New:** `sources/multi-wiki-tool-eval-v5-k93-2026-06-01.md` — K93 v5 cross-route stub (SEO slice: goaccess MIT re-verified)
- **New:** `concepts/federated-daily-research-digest.md` — per-wiki Exa + inbox loop (GBP/GEO/AEO query lanes)
- **New:** `meta/daily-research-digest-cadence.md` — operator cadence + LaunchAgent label `com.cemini.daily-research-digest.seo`
- **New (structural):** `scripts/daily_research_config.yaml`, `scripts/daily_research_digest_run.py`, `scripts/daily_research_fetch.py`, `wiki/sweeps/`
- **Updated:** `entities/tools/goaccess.md` — K93 Adopt reaffirmed + snippet
- **Updated:** `concepts/generative-engine-optimization.md`, `concepts/google-business-profile.md`, `concepts/obsidian-integration.md` — digest backlinks
- **Updated:** `sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md` — K93 cross-link
- **Brief processed:** `briefs/2026-06-01_k93-seo-digest-goaccess-from-osint.md` (`processed: 2026-06-01`; LaunchAgent install still operator hands-on)
- **Skipped:** Easy Review (still 1 brief; below ≥3 threshold); Posts K93 style pass (low SEO voice density)
- **Lint:** 0 orphans, 0 bidirectional gaps, 0 dangling links

## [2026-06-01] check | easy-review-briefs + briefs inventory (no new Easy Review)

Cadence check: `git pull` clean; tracked `briefs/*.md` on `origin/main` unchanged (still 6 files; Easy Review = `2026-05-08_manual_17.md` only). Local gitignored briefs: 6 lack `processed:` markers but were already folded into wiki pages on prior passes (Issue 3, agent-toolkit, GSC checklist, reddit hands-on).

- **Easy Review:** 0 new briefs since `2026-05-08` dry-run cutoff; still below ≥3 threshold for pattern extraction
- **Updated:** @concepts/review-response-templates.md — Production patterns "current state" reflects validated loop + corpus size (was stale "awaiting first ingest")
- **Lint:** 0 orphans, 0 bidirectional gaps, 0 dangling links (5 cited-unread stubs unchanged)

## [2026-06-04] brief | World Cup Bot X Article #4 runbook + docs/RUNBOOK.md

- **New (local):** `briefs/2026-06-04_world-cup-bot-x-article-runbook.md` — full paste-ready X Article body + distribution tweets
- **New:** `concepts/world-cup-bot-x-article-runbook-notes.md`
- **External:** world-cup-bot `docs/RUNBOOK.md` + Pages/README links (94b1a40)

## [2026-06-03] launch | Outlier Weekly Issue 3 + X thread — live

- **Substack:** https://outlierweekly.substack.com/p/i-open-sourced-the-world-cup-lp-bot (free)
- **Updated:** `concepts/outlier-weekly-issue3-world-cup-bot-notes.md`, `concepts/world-cup-bot-search-discovery.md`
- **Briefs (local):** drafts, reddit profile, indexing checklist, YouTube teaser pack
- **External:** world-cup-bot README + Pages → Issue 3 permalink

## [2026-06-03] correction | world-cup-bot test count

- **209** tests collected on `main` (`pytest --collect-only`); marketing copy → **200+** (was 178/170+)

## [2026-06-03] launch-prep | Outlier Weekly Issue 3 — final pass vs live repo

- **Briefs (local):** `2026-06-03_outlier-weekly-issue3-drafts.md` — launch-day table; conviction v5; 200+ tests (209 collected); `--liquidity-gate`; Module 6 paper arb boundary
- **Updated:** `concepts/outlier-weekly-issue3-world-cup-bot-notes.md` — K84 guardrails + test count
- **Verified:** CI green; Pages + Gambling-wiki links live; hero PNGs on disk; X posts ≤280 chars

## [2026-05-31] update | Issue 3 marketing — Gambling-wiki cross-promo

- **Updated:** `concepts/outlier-weekly-issue3-world-cup-bot-notes.md` — gambling wiki anchor table + asset status
- **Updated:** `concepts/world-cup-bot-search-discovery.md` — launch backlink signals include Gambling-wiki
- **Briefs (local):** `2026-06-03_outlier-weekly-issue3-drafts.md`, `2026-05-30_outlier-weekly-issue3-world-cup-bot-launch.md`, `2026-05-31_reddit-profile-first-post.md`, `2026-05-30_world-cup-bot-search-indexing-checklist.md`, `youtube-cemini23/WORLD-CUP-BOT-TEASER-PACK.md`, `youtube-cemini23/world-cup-bot-teaser-brief.md`
- **External:** world-cup-bot `docs/index.html` + README Related → https://github.com/cemini23/Gambling-wiki

## [2026-05-31] ingest | briefs/ — K90 tools + Posts style pass

- **New:** `sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md` — cross-wiki stub (SEO slice: claude-ads, goaccess)
- **New:** `entities/tools/goaccess.md` — MIT log analyzer; Adopt-eligible (K90)
- **Updated:** `entities/tools/claude-ads.md` — K90 Adopt tier noted; K71 security defer upheld (#30/#34/#40 open)
- **Updated:** `concepts/x-account-voice-and-format.md` — K90 exemplars (@Voxyz_ai, @vizionaryfocuss)
- **Updated:** `entities/tools/google-analytics-4.md` — goaccess backlink
- **Brief processed:** `2026-05-31_k90-seo-from-osint.md` (`processed: true`)
- **Skipped:** Easy Review (still 1 brief; below ≥3 threshold); `2026-05-31_reddit-profile-first-post.md` (hands-on only)

## [2026-05-31] style-pass | Posts.docx K90 | @Voxyz_ai + @vizionaryfocuss exemplars

- OSINT source: `@osint-wiki/sources/trading-posts-compilation-16-2026-05-31.md`
- Updated `@concepts/x-account-voice-and-format.md` exemplar table
- Brief: `briefs/2026-05-31_k90-seo-from-osint.md` — folded into ingest entry above

## [2026-05-31] ingest | briefs/ — K88 tool + YouTube channel + Issue 3 assets (3 briefs)

- **New:** `entities/tools/seo-geo-claude-skills.md` — Steal-from (Apache-2.0 confirmed K88; audit parallel-reject unchanged)
- **New:** `entities/platforms/youtube.md` — @Cemini23 operator channel (Shorts + long-form + NotebookLM)
- **Updated:** `outlier-weekly-issue3-world-cup-bot-notes.md` (hero-prompts brief, GSC boundary, YouTube trailer row)
- **Updated:** `claude-seo-agrici.md`, `geo-seo-claude.md`, `x-account-voice-and-format.md`, `agent-toolkit-x-thread-2026-05-28.md` (backlinks)
- **Synced:** `briefs/2026-05-30_world-cup-bot-search-indexing-checklist.md` → Pages-only GSC steps
- **Briefs processed:** `2026-05-31_k88-seo-geo-claude-skills-from-osint.md` (`processed: true`); `2026-06-03_outlier-weekly-issue3-hero-prompts.md` + `youtube-cemini23/` launch assets folded into concept/platform pages (hands-on copy stays in `briefs/`)
- **Skipped:** Easy Review (still 1 brief; below ≥3 threshold)
- **Lint:** 0 orphans / 0 bidirectional gaps / 0 dangling

---

## [2026-05-30] seo | World Cup Bot — Google/Bing discovery (GitHub Pages)

- **Repo:** [cemini23/world-cup-bot PR #1](https://github.com/cemini23/world-cup-bot/pull/1) merged — `docs/index.html`, sitemap, robots.txt
- **Live:** https://cemini23.github.io/world-cup-bot/ (Pages enabled; GSC/Bing verify target)
- **Repo metadata:** topics (`world-cup-bot`, `polymarket`, `kalshi`, …), homepage → Pages URL
- **Wiki:** `concepts/world-cup-bot-search-discovery.md`, `briefs/2026-05-30_world-cup-bot-search-indexing-checklist.md`
- **Drafts:** Issue 3 + X Reply 1 link landing page
- **Operator TODO:** verify Pages URL in Google Search Console + Bing Webmaster Tools (hands-on checklist in brief)

---

- **Draft:** `briefs/2026-06-03_outlier-weekly-issue3-drafts.md` → status **ship-ready** (Substack ~1,970 words, X 6+2 thread)
- **Hero:** `briefs/ow-issue3-world-cup-bot-substack-hero.png`, `briefs/ow-issue3-world-cup-bot-x-card.png` verified
- **No-static-mids:** runtime Gamma+CLOB mids vs vendored CC0 kickoffs split explicit in Module 5, architecture flow, Proof (matches README + DATA_ATTRIBUTION)
- **Updated:** `concepts/outlier-weekly-issue3-world-cup-bot-notes.md` (asset table, ship-ready)
- **Ship:** 2026-06-03 Substack free + X thread

---

## [2026-05-30] style-pass | Posts.docx K84 | 5 long-forms | authors: @0xPhilanthrop, @polybacktest, @Gustafssonkotte, @ziwenxu_, @cyrilXBT

OSINT source: `@osint-wiki/sources/trading-posts-compilation-k84-2026-05-30.md`. Updated `@concepts/x-account-voice-and-format.md` exemplar table + snippets + Dead Ends. **Article beat:** polybacktest 1.5% gross-EV spread gate → optional OW3 footnote, not standalone Article. **CCC route:** @ziwenxu_ Codex /side /fork /goal → ccc brief staged. **Formatting:** Cyril K84 vault-stack post needs paragraph merge before X paste.

---

## [2026-05-30] brief | Outlier Weekly Issue 3 — World Cup Bot launch pack

- **Brief:** `briefs/2026-05-30_outlier-weekly-issue3-world-cup-bot-launch.md` — Substack outline, X thread beats, IP boundary, distribution calendar (ship **2026-06-03**)
- **Concept:** `concepts/outlier-weekly-issue3-world-cup-bot-notes.md` — marketing queue stub
- **Updated:** `x-account-voice-and-format.md` (OW3 arc row + backlink), `index.md`
- **Librarian copy:** `cemini-librarian:/opt/cemini-wiki/briefs/2026-05-30_outlier-weekly-issue3-world-cup-bot-launch.md`
- **Cross-wiki source:** OSINT `entities/tools/world-cup-bot.md`

---

## [2026-05-28] query + file | X voice, Article #3 notes, Posts.docx style ritual

- **New:** `concepts/x-account-voice-and-format.md` — Cyril (@cyrilXBT K78) style deconstruction, operator voice rules, X Article paragraph-merge protocol (Article #2 spacing fix), living exemplar table
- **New:** `concepts/x-article-3-notes.md` — git wiki CI + contribution rate; Cyril structure map; title options; image prompt
- **New:** `prompts/posts-docx-style-pass.md` — agent ritual after each Posts.docx ingest
- **Updated:** `agent-toolkit-x-thread-2026-05-28.md`, `obsidian-integration.md` (backlinks)
- **Operator ask:** ongoing attention to daily docx X posts for style/format; Article #2 already live
- **Cross-wiki:** OSINT `CLAUDE.md` ingest step **4c** added — `Posts.docx` style pass handoff to this wiki

---

- 1 brief: `briefs/2026-05-28_k73-seo-obsidian-workflows-from-osint.md`
- New source stub: `sources/trading-posts-compilation-38-2026-05-28.md` (provenance; canonical on OSINT)
- Updated: `obsidian-integration.md`, `claude-platforms.md`, `generative-engine-optimization.md` (workflow references only; no new ranking mechanism validated)
- Easy Review: unchanged

---

## [2026-05-27] ingest | briefs/ — K72 Obsidian + Claude workflows (1 new)

- 1 brief: `briefs/2026-05-27_k72-seo-obsidian-workflows-from-osint.md`
- New source stub: `sources/trading-posts-compilation-25-2026-05-27.md` (provenance; canonical on OSINT)
- Updated: `obsidian-integration.md` (Claude Code + vault memory/moat), `generative-engine-optimization.md` (vault as coherence source of truth), `claude-platforms.md` (wiki-as-context)
- Easy Review: unchanged

---

## [2026-05-27] ingest | briefs/ — K71 SEO tooling (1 new)

- 1 brief: `briefs/2026-05-27_k71-seo-tooling-from-osint.md`
- New pages: `entities/tools/notfair-toprank.md` (Adopt-eligible), `entities/tools/claude-ads.md` (Defer — SSRF/path-traversal issues open)
- Backlinks: claude-seo-agrici, geo-seo-claude, claude-platforms, meta-ads-local, index
- Easy Review: unchanged (still 1 brief; barbershop/5star_specific below ≥3 pattern threshold)

---

## [2026-05-27] ingest | briefs/ — K69 cross-wiki routes (2 new)

- 2 briefs from OSINT K69 ingest (routed via `cross_wiki_route` pattern, not SEO inbox):
  - `briefs/2026-05-27_k69-local-business-website-gap-kimi-from-osint.md`
  - `briefs/2026-05-27_k69-obsidian-offline-geo-coherence-from-osint.md`
- New source stub: `sources/trading-posts-compilation-20-2026-05-27.md` (provenance only; canonical on OSINT)
- Updated: `website-essentials-local-business.md` (Maps-gap outreach), `obsidian-integration.md` (offline plugin stack), `generative-engine-optimization.md` (coherence frame), `google-business-profile.md` (GBP without website)
- Easy Review: unchanged

---

## [2026-05-26] ingest | briefs/ — K68 SEO tooling (1 new)

- 1 brief: `briefs/2026-05-26_k68-seo-tooling-from-osint.md`
- New pages: `entities/tools/taste-skill.md` (Adopt-eligible), `entities/tools/social-media-skills.md` (Adopt-eligible), `entities/tools/money-printer-turbo.md` (Defer)
- Backlinks: garden-skills, awesome-design-md, marketingskills, social-media-for-barbershops, creator-external-promotion, ugc-monetization-loop, website-essentials, creator-content-strategy, index
- Easy Review: unchanged

---

## [2026-05-24] ingest | briefs/ — K63 weather-icons (1 new)

- 1 brief: `briefs/2026-05-24_k63-weather-icons-ui-from-osint.md`
- New page: `entities/tools/weather-icons.md` — erikflowers/weather-icons; steal-from posture (no LICENSE on GitHub)
- Backlinks: website-essentials-local-business, itshover, index
- Easy Review: unchanged (1 brief total; pattern ingest not triggered)

---

## [2026-05-22] ingest | briefs/ — 2 new cross-wiki briefs processed

Inventory after May 21 triage: 21 briefs on disk; 2 lacked `processed:` markers (`2026-05-21_k55-2-ridark-eth-seo-relevant-repos.md`, `2026-05-22_k57-bowtied-bull-leadgen-from-osint.md`). Easy Review brief count unchanged (still 1 ingested; below ≥3 pattern threshold).

**Promoted (4 wiki pages):**
- `sources/bowtied-bull-solopreneur-leadgen-macro-2026-05-22.md` — K57 source stub (skimmed via brief)
- `concepts/high-ticket-smb-lead-generation.md` — offer stack + SEO/GEO hooks + barbershop light-touch note
- `entities/tools/saas-boilerplate.md` — ixartz/SaaS-Boilerplate stub, CONDITIONAL-GO pending Phase-0
- `concepts/free-smb-ops-stack.md` — akaunting + Faveo + Laracom bundle; PBN/crawler items deferred

**Backlinks:** reviews-reputation-management, generative-engine-optimization, meta-ads-local, claude-ecommerce-workflows (4 pages touched + index + log).

**Briefs marked** `processed: 2026-05-22` (2). No Easy Review ingest.

---

## [2026-05-17] maintenance | freshness sweep round 2 — bulk refactor

**Continuation of round 1.** Round 1 left 61 stale `[NEEDS VERIFICATION 2026-05-07/08]` tags after verifying 4 high-stakes tactical claims. Most remaining tags fell into three buckets that don't benefit from a date-based "needs verification" signal:

1. **Page-header preambles** (~6 pages) — boilerplate "this page is upgraded with current best-practice synthesis" notes that aren't claims at all. Refactored to drop the meta-tag wrapper; kept the descriptive text.
2. **Operator-conditional claims** (~12 tags) — things that depend on operator's specific market, shops, or counsel (e.g., "two-shop branding approach", "minor-consent rules by state", "consent-mode requirement for US-only operators"). Reframed as operator-conditional with explicit "confirm with own counsel" or "depends on market" language.
3. **Proprietary-algorithm claims** (~12 tags) — engine internals that vendors don't publish (Yelp filter weights, Facebook recommendation algorithm, Apple Intelligence citation behavior, Bing/Copilot citation patterns, OnlyFans recommended-creators surface). Converted to `[TENTATIVE]` with practical-implication framing.

Pages touched (12, all bumped `updated: 2026-05-17`):
- `concepts/local-seo-foundations.md` — NAP claim `[CONFIRMED]` (kaidm + linkdatabase) + preamble refactor
- `concepts/google-business-profile.md` — post cadence 1-2/week `[CONFIRMED]` (reviewly.ai + yadavbikash) + preamble refactor
- `concepts/creator-marketing-foundations.md` — timeline benchmarks → `[TENTATIVE]` + preamble refactor
- `concepts/review-response-templates.md` — GBP AI-summary weighting → `[TENTATIVE]` + operational marker
- `entities/platforms/bing-places.md` — Copilot citation → `[TENTATIVE]`
- `entities/platforms/apple-business-connect.md` — Apple Intelligence citation → `[TENTATIVE]`
- `entities/platforms/facebook.md` — recommendation algorithm → `[TENTATIVE]`
- `entities/platforms/yelp.md` — filter weights → `[TENTATIVE]`
- `entities/platforms/onlyfans.md` — 3 tags (recommended creators, enforcement, ID verification times) → `[TENTATIVE]`
- `entities/platforms/instagram.md` — minor-jurisdiction → operator-counsel direction
- `entities/companies/friend-1.md` — operational marker
- `entities/tools/google-analytics-4.md` — jurisdiction-dependent refactor

Lint re-run: all 8 checks clean. Stale-tag count: **62 → 29**. Remaining 29 are higher-value claims that would benefit from real verification (vendor pricing for Yext/Semrush/Ahrefs/BrightLocal/Local Falcon, visit-frequency 2-6wk, schema spec drift, near-me 70-90% share, Helpful Content wording, GBP barbershop category list, OnlyFans Radvinsky ownership). Defer to round 3 if/when operator engages.

---

## [2026-05-17] maintenance | lint script bug fix + freshness sweep (round 1 of N)

**Two-part session.**

**Part 1 — lint script bug fix.** Section 8 of `wiki_lint.py` reported 13 dangling `@osint-wiki/...` and `@ccc-wiki/...` cross-wiki links. Root cause: not wiki content — script bugs. Two fixes:
- `parse_frontmatter` was returning `related:` list items with the surrounding YAML `"..."` quotes attached, so `"@osint-wiki/foo.md"` became the lookup key. Patched to strip paired surrounding `"` or `'`.
- `CROSS_WIKI_RE = r"@([a-z0-9_-]+)/([^\s\`)]+)"` did not exclude `"`, so body `@path` matches could capture a trailing quote from inline-code or YAML contexts. Added `"` to the exclusion char class.

Re-run: 0 dangling cross-wiki links across all 56 references. Wiki-content side untouched.

**Part 2 — freshness sweep round 1.** 65 dated `[NEEDS VERIFICATION YYYY-MM-DD]` tags (48 from 2026-05-07, 17 from 2026-05-08) all ≥7 days old. Verified the 4 highest-stakes tactical claims via Brave (3 searches):

- **`concepts/reviews-reputation-management.md`** — review-gating-forbidden tag `[CONFIRMED]`. Found April 2026 GBP policy update explicitly enumerating review gating, incentivized reviews, on-premises kiosk pressure, staff quotas, and content direction as Maps UGC Policy violations under Rating Manipulation. Sourced to support.google.com + launchcodex coverage.
- **`concepts/social-media-for-barbershops.md`** (hashtag count) — old "5-10 hashtags per post" advice **`[RETRACTED]`**. Instagram **capped posts/Reels at 5 hashtags platform-wide in December 2025** (Later guide). New canonical claim: **3-5 hashtags**, treated as classification signals, not discovery/reach drivers. **Material change for the operator** — if he was following pre-2026 hashtag-stuffing advice, that's now a platform-enforced cap.
- **`concepts/social-media-for-barbershops.md`** (Reels reach gap) — `[CONFIRMED]`. Reels still dominate organic reach in 2026; engagement-rate gap narrower (~0.52% vs ~0.37%) but reach-gap large because algorithm pushes Reels to non-followers via Explore/Reels-tab/feed recommendations.
- **`concepts/generative-engine-optimization.md`** (AI-content E-E-A-T) — `[CONFIRMED]`. Google does not penalize AI content per se; penalizes low-quality/scaled-abuse content regardless of origin. Ahrefs study of ~600K pages found 86.5% of top-ranking content uses some AI assistance, near-zero correlation (0.011) with penalties. Practical implication: AI-drafted copy is fine *if* it demonstrates E-E-A-T (real photos, real reviews, real local context).

Remaining: 61 dated tags untouched. Most are either operator-conditional (can't be verified from external research — depend on operator's market/shops/data) or by-nature-uncertain (engine re-indexing frequency, GBP API partnerships, etc.). Next round of sweep could batch-refactor these to `[TENTATIVE]` or remove the date entirely rather than continue claiming "needs verification".

Pages touched: 3 concept pages + log.md + scripts/wiki_lint.py. Lint re-run: all 8 checks clean (now 61 stale tags remaining, down from 62).

---

## [2026-05-10] maintenance | wiki health pass + DOCX ingest

Routine health check triggered by "is everything working?" Found and fixed multiple issues across the wiki + ingested one pending source.

**Quick cleanup:**
- Deleted 2 empty Obsidian canvas files (`wiki/Untitled.canvas`, `wiki/Untitled 1.canvas`)
- Resolved duplicate page conflict: merged `concepts/ai-assitance-guardrails.md` (typo, 69 lines, better frontmatter) into the canonical `concepts/ai-assistance-guardrails.md` (correct spelling, 147 lines, richer body). Fixed 7 wiki files that referenced the typo'd path. Tag `ai-assitance` corrected to `ai-assistance`.
- Added 2 missing bidirectional backlinks: `concepts/claude-platforms.md` ↔ `entities/tools/claude-code-tool-stack.md`, `concepts/ai-assistance-guardrails.md` ↔ `entities/tools/claude-code-tool-stack.md`

**Frontmatter schema compliance:**
- Added `type:` field to 51 pages that were missing it (26 concept pages → `type: concept`, 5 source pages → `type: source`, 20 entity pages → `type: entity`). Lint now reports 0 missing `type` fields.
- Added missing `maturity: draft` to `sources/ai-detection-platforms-2026.md` and `sources/onlyfans-tos-violations-case-studies.md`. Also de-duplicated their related: lists (artifact from the typo'd-path replacement).
- Removed duplicate `concepts/ai-assistance-guardrails.md` entry in `creator-marketing-foundations.md`.

**Lint script patches (`scripts/wiki_lint.py`):**
- Section 4 (@path body mentions) now recognizes `briefs/*.md` paths that exist at repo root (briefs live outside `wiki/` by convention but are referenced from inside). Fixes 4 false-positive "missing page" warnings for briefs that exist.
- Section 4 now strips inline-code backticks and fenced code blocks before matching `@path` mentions. Illustrative `@example-page.md` references inside documentation no longer flagged.

**Ingest — AI Creator GTM Strategy Blueprint.docx:**
- Source file (3 MB DOCX, 120 paragraphs, 60+ citations) was in `research to be indexed/` from a prior session. Confirmed it is the authoritative source for the previously-content-rich `sources/fanvue-gtm-blueprint-2026.md` stub (which had 12 inbound citations but no `read_status` set, flagging it as cited-unread).
- Updated `sources/fanvue-gtm-blueprint-2026.md`: set `read_status: deep-read`, refreshed Raw Concept provenance to reference both the DOCX file and the earlier `blha6pkkl.txt` cache, added 7 verbatim quotes to a new `## Snippets` section (covering generalist-vs-niche economics, AI slop / aesthetic fatigue, geographic anchoring, PPV whale economics, chatbot reset failure mode, AI ad creative CTR/AOV tradeoff, organic reach decline).
- Cleared duplicate `fanvue-gtm-blueprint-2026` entry in `wiki/index.md` (Sources section).
- Moved DOCX from `research to be indexed/` to `raw-sources/`. Inbox now empty.

**Cited-unread stub sweep (second pass):**
- Audited the 9 remaining cited-unread stubs. Each had 89–145 lines of body content with 4–7 verbatim quote snippets already in place — these were all already-read sources from previous research passes that simply lacked an explicit `read_status` frontmatter field. Added `read_status: read` to all 9: `instagram-reels-creator-marketing-2026`, `creator-email-marketing-2026`, `paid-advertising-creators-2026`, `tiktok-marketing-2026`, `ai-detection-enforcement-2026`, `youtube-shorts-creator-growth-2026`, `onlyfans-funnel-optimization-2026`, `onlyfans-tos-violations-case-studies`, `ai-detection-platforms-2026`.

**Final lint state:** 87 pages indexed, 1 orphan (intentional off-topic `slcg-paper-off-topic.md`), 0 bidirectional gaps, 0 dangling related: links, 0 dangling @path mentions, 0 cited-unread stubs, 0 missing type/maturity fields, 0 stale NEEDS VERIFICATION tags, all 7 cross-wiki references resolve. Lint is fully clean across all 8 checks for the first time.

---

## [2026-05-09] brief | Creator Launch Decision Hub — 24-hour sprint resource

Compiled all critical decision-support resources from both the SEO:GEO wiki and the Image Gen wiki into a single launch-day reference document. Covers: platform choice (OnlyFans vs Fanvue vs Passes vs Patreon with compliance comparison), pricing strategy (subscription tiers + PPV ladder), content mix (wall + external platforms), AI assistance guardrails (what Claude can/can't safely do), conversion/retention benchmarks, 90-day revenue projections, realistic cost breakdown, and a day-by-day action checklist. Cross-wiki bridge document linking @wiki-alias/image-gen-wiki sources where needed.

- Created `briefs/2026-05-09_creator-launch-decision-hub.md` — 7-section decision hub (platform, pricing, content, AI guardrails, retention, revenue, action plan)
- Updated `wiki/index.md` — added brief to index

## [2026-05-09] brief | Creator Marketing 24-Hour Sprint

Time-boxed punch list for creator marketing operations. Covers OF account audit, content calendar, link-in-bio & email capture setup, platform optimization (X, IG, TikTok, Reddit), DM retention templates, PPV strategy, viral content prep, analytics review, and competitor spot-check. Linked from @concepts/creator-marketing-foundations.md.

- Created `briefs/2026-05-09_creator-24hr-sprint.md` — 24-hour sprint punch list (24 blocks × 1 hour)
- Updated `wiki/concepts/creator-marketing-foundations.md` — added backlink to sprint brief in frontmatter + Relations section

## [2026-05-08] ingest | Fanvue GTM Blueprint — synthetic creator monetization strategy

Created comprehensive source page and synthesized 4-pillar GTM strategy for launching a synthetic AI creator on Fanvue.

- Created `wiki/sources/fanvue-gtm-blueprint-2026.md` — source page (171 paragraphs, 2026 market data)
- Created `wiki/concepts/synthetic-creator-gtm.md` — four-pillar GTM hub: niche selection, aesthetic positioning, GEO traffic, conversion/retention
- Created `wiki/concepts/creator-aesthetic-positioning.md` — "Imperfect by Design" visual trust doctrine
- Created `briefs/2026-05-08_fanvue-synthetic-creator-gtm.md` — actionable 90-day launch playbook
- Enriched `wiki/entities/platforms/fanvue.md` with GTM strategy section + backlink to source
- Enriched `wiki/concepts/generative-engine-optimization.md` with AI persona GEO references + backlink
- Enriched `wiki/concepts/creator-marketing-foundations.md` with backlink to new source
- Updated `wiki/index.md` with 2 new sources + 2 new concept entries

## [2026-05-08] ingest | Twitter/X + Reddit creator promotion research

Created source pages from 2026 web research (OpenTweet, Tweet Archivist, Shopify, Monetag, SocialBee, Sprout Social, Outfy, Sotrender, Pseudoface, Unfiltered Management, Substy, Reddit r/onlyfansadvice, KarmaGuy, Conbersa, IPFoxy, Indie Hackers, Link Assistant, AuditSocials, TechCrunch).

- Created `wiki/sources/twitter-x-creator-guide-2026.md` (algorithm signals with Grok-powered transformer model, NSFW three-tier policy, monetization thresholds, traffic conversion benchmarks, engagement velocity research)
- Created `wiki/sources/reddit-creator-promotion-2026.md` (10:1 rule verification, account warm-up schedule, karma building strategies, subreddit promotion tactics, ban avoidance)
- Enriched `wiki/entities/platforms/twitter-x.md` with 2026 verified data: algorithm weights (reply=150x like), three-stage tweet lifecycle, SimClusters (145,000 topic clusters), external link penalty data, NSFW three-tier classification, monetization programs with thresholds
- Enriched `wiki/entities/platforms/reddit.md` with 2026 verified data: account warm-up schedule (14-day plan), karma building strategies (Rising strategy, CQS), Contributor Quality Score, 67% creator adoption rate, 90/10 community participation ratio

All `[NEEDS VERIFICATION 2026-05-08]` tags replaced with `[CONFIRMED]` and sourced to specific web references.

---

## [2026-05-08] ingest | OnlyFans platform docs + creator economy research

Created comprehensive documentation on OnlyFans platform mechanics using 2026 web research (Brave Search). Populated from onlyfans.com/terms, B9 Agency, ofstats.net, gitnux.org, influencers.feedspot.com, thewebaddicted.com, sirency.com, list25.com.

- Created `sources/onlyfans-official-docs.md` (official docs summary) — frontmatter type:source, read_status:read. Covers: verification process, 80/20 split, payout methods (Visa/Mastercard/Discover/Maestro + 3D Secure), PPV pricing ($5-200), subscription caps ($49.99), 2026 policy updates (AI disclosure, deepfake ban, enhanced verification, DSA/Online Safety Bill compliance), analytics metrics, platform scale (4.63M creators, 377.5M users, $7.22B revenue 2024).
- Created `sources/creator-economy-2026-report.md` (2026 benchmarks) — 9 high-quality sources cited. Key findings: power-law distribution (top 1% earn $49K/year, top 0.1% earn 15x more), PPV dominance (59% of top earner revenue), 50% burnout rate, 42% earn $500-2K/month, high-ticket subscriptions ($15-25) outperform low-ticket by 40%, X (Twitter) dominates referrals.
- Enriched `entities/platforms/onlyfans.md` with 2026 verified data: updated monetization models table with revenue shares, subscription tier benchmarks ($7.21 avg, $9.99-19.99 sweet spot), PPV ladder strategy, DM response time impact (30% higher retention for <1hr), content policy enforcement (2026 AI/deepfake bans), payout net calculations (75-78% after fees), traffic source hierarchy. Added CONFIRMED tags and NEEDS VERIFICATION 2026-05-08 tags per CLAUDE.md schema. Updated related: frontmatter and Relations body with new source pages.
- Updated `wiki/index.md` Sources section: added "Creator platforms research" subsection with ai-detection-platforms-2026, onlyfans-tos-violations-case-studies (pre-existing), and the two new source pages.

Pages touched: 2 created + 1 enriched + 2 index/log updated = 5 pages.

---

## [2026-05-08] enrich | tier-2 stubs (yelp + GSC + GA4 + local-falcon) → workflow-grade pages

Promoted four Tier-2 entity stubs from ~33-37 lines of skeletal content to ~110-180 lines each of workflow-grade reference material. Sourced from Yelp Trust & Safety + Yelp Content Guidelines + Sterling Sky 2025 enforcement walkthrough + GSC verification guides (Bluehost, Incremys, WordPress.com, Stan Ventures) + GA4 / GTM tutorials (Nimbata, Conversios, Digitnetix) + Local Falcon first-party pricing + comparative-tool reviews.

- @entities/platforms/yelp.md — added: Recommendation Software (the official term for the filter) and its 2024 LLM-enhanced detection; full Don't-Ask-For-Reviews policy quote with operator-side examples; 2025 enforcement shift from hidden search penalty to public Consumer Alerts; Apple Maps + Siri data-partnership context (why Yelp matters even to operators who don't compete on it); cross-platform interaction with Easy Review (no public response API → manual workflow only).
- @entities/tools/google-search-console.md — added: Domain vs URL-prefix property comparison + DNS-TXT recommendation for stability; the four reports operators actually use (Performance Queries, Indexing Pages, URL Inspection, Enhancements); GSC ↔ GA4 integration; common operator mistakes including verification-element drop-during-redesign.
- @entities/tools/google-analytics-4.md — added: 2024 conversion → "key event" rename; the four key events a B&M website should track (`click_to_call`, `get_directions`, `book_appointment`, `contact_form_submit`); GTM-as-only-sane-stack rationale; GBP-traffic-invisible-by-default attribution gotcha + UTM workaround; Consent Mode v2 (mandatory for EEA traffic since March 2024).
- @entities/tools/local-falcon.md — added: full credit-pricing table (3×3=9 → 21×21 grids); credit-expiry "breakage" trap on monthly plans + workarounds; Falcon AI + AI Visibility Tracking (2025) + GSC Query Groups integration; Phase-0 audit table per CLAUDE.md schema; comparison to free alternative @entities/tools/claude-seo-agrici.md.

- 4 pages updated; maturity stays `draft` (further upgrade to `validated` requires real-world operator testing in production)
- 0 new related: edges added (existing cross-link graph already covered the natural neighbors)
- 1 backlink added (yelp ↔ schema-markup-local — both already pointed at each other indirectly via reviews-reputation-management; making it bidirectional)
- Lint: 0 orphans (excluding the 1 expected slcg-paper-off-topic), 0 bidirectional gaps, 0 dangling links, 0 cited-unread stubs, 0 stale [NEEDS VERIFICATION] tags

---

## [2026-05-08] ingest | easy-review-briefs (1 new since cold-start; dry-run)

First easy-review-briefs ingest pass — establishes the cutoff baseline for future cadence (≥10 briefs OR monthly per `prompts/ingest-easy-review-briefs.md`). Triggered as a procedure-validation dry-run, not by threshold; below the ≥3-brief minimum for pattern extraction so `concepts/review-response-templates.md` is unchanged this pass.

- 1 brief read: `briefs/2026-05-08_manual_17.md` (5★ specific praise, barbershop, posted via paste-flow + Groq fallback after Gemini quota exhaustion)
- 0 new pattern observations added to @concepts/review-response-templates.md (single-brief group below ≥3 threshold)
- Anti-pattern alerts: 0 — reply respects all hard rules (3 sentences, no URLs/prices/promos, first-name-only, business name only in sign-off)
- Vertical coverage: barbershop=1
- Categories present: 5star_specific=1

**Procedure issues surfaced + fixed in Easy Review:**
- `prompts/ingest-easy-review-briefs.md` line 26 expected `operator_vertical` in brief frontmatter; serializer only encoded it inside `tags[]`. Fixed in Easy-Review commit `e9d0fb6`: explicit `operator_vertical:` field added to brief YAML frontmatter going forward. The 1 existing brief on disk pre-dates the fix; future cutoff-based ingests will skip it, so no backfill needed.
- Author whitespace produced double-space artifacts in the brief title line (`title: GBP reply —  Mike R.`). Same Easy-Review commit trims author before templating.
- Both fixes are TDD-covered (`tests/lib/wiki-brief.test.ts`, 5/5 green; full suite 36/36).

**Loop validated:** paste → Groq draft → operator approve → Octokit → wiki repo → manual `git pull` → ingest dry-run end-to-end. Next ingest happens when the brief count reaches ≥3 in any single category × vertical group OR monthly, whichever first.

---

## [2026-05-08] add | easy-review companion app entity page + README mention

Easy Review is being built in a parallel Claude Code session — a Next.js 15 + TypeScript + Tailwind + Supabase + Gemini Flash micro-app for review-reply drafting (3 tone options per review, Tinder-style approve/edit UI) + customer re-engagement (slipping-regulars CSV → personalized SMS drafts). Human-in-the-loop on every send; no auto-posting, no review gating, no bulk SMS blasts.

The wiki and Easy Review are deliberately separate: wiki = thinking tool (markdown, no build, broad scope); Easy Review = software (backend, auth, deploy cycle, narrow scope). Documenting Easy Review here so wiki recommendations can reference the tool by name where relevant (review-acquisition / review-response / first-90-days Week 3 / GBP integration).

- New page: `wiki/entities/tools/easy-review.md`, maturity: draft, ~600 words. Covers tech stack, two features, where it fits in the wiki's recommendations, boundary discipline, current state (mock data, no prod deploy, GBP API integration pending OAuth), why-separate-from-wiki, Phase-0 N/A (in-house companion, not third-party adoption).
- README.md gained a "Companion app: Easy Review" section between the "What the wiki does NOT do for you" guardrail section and "Contributing / forking", framing Easy Review as the operator-approved automation surface that respects the same policy boundaries the wiki enforces.
- 5 pages received bidirectional backlinks: `concepts/reviews-reputation-management.md` + `concepts/review-response-templates.md` + `concepts/first-90-days-playbook.md` + `concepts/session-1-facilitator-notes.md` + `entities/platforms/google-business-profile.md`.
- index.md Tools subsection now lists easy-review alphabetically between claude-seo-agrici and geo-seo-claude.
- Updated dates bumped to 2026-05-08 on all 5 backlinked pages.

---

## [2026-05-08] add | session-1-facilitator-notes (pre-meeting script for the operator-facilitator)

Single-purpose page distinct from the playbook: scripts the **facilitator's** behavior during the first in-person intake meeting (90 min). Pre-meeting prep, session opener, ordered .env-walkthrough sequence, live `/seo maps` diagnostic, baseline-screenshot capture, wrap with Week-1 prioritization, and post-meeting between-session work. Includes a "common landmines" section (managed-by-another-user GBP, missing website credentials, personal-vs-business IG account, etc.) and a "what NOT to do during the meeting" guardrail list.

- New page: `wiki/concepts/session-1-facilitator-notes.md`, maturity: validated, ~1700 words
- 6 referenced pages received bidirectional backlinks (playbook + shop-1/shop-2 + market template + GBP entity + claude-seo-agrici)
- index.md "Operator-onboarding playbook" subsection now lists both playbook + facilitator notes
- Lint state: 43 pages (was 42), 285 outbound edges (was 272), 0 breaking issues

---

## [2026-05-08] enrich | first-90-days playbook + index polish + thin-page expansion + shop-2 parity

Pre-handoff polish pass. Wiki was structurally clean (0 lint failures) but lacked sequencing for a new operator and had some thin pages.

**New page**:
- `wiki/concepts/first-90-days-playbook.md` — 1773-word week-by-week / month-by-month sequencing playbook bridging every hub. Day-zero pre-flight + Week 1 GBP foundation + Week 2 NAP/citations + Week 3 reviews + Week 4 website + Month 2 content/on-page + Month 3 measurement + recurring cadence + omissions + when-not-to-apply. maturity: validated.

**Expanded (3 thin concept pages)**:
- `wiki/concepts/competitor-analysis-local.md` — 368 → 806 words. Added "How to identify the competitor set" (3 converging methods), structured per-competitor capture template, six-gap framework with cross-references, quarterly refresh workflow.
- `wiki/concepts/local-pack-rankings.md` — 344 → 804 words. Added cluster→hub mapping table, multi-shop per-listing dynamics, common pack-rank mistakes section.
- `wiki/concepts/content-strategy-local.md` — 302 → 791 words. Added editorial calendar table, AI-content workflow (the only acceptable pattern), cross-platform repurposing pattern.

**Structural parity**:
- `wiki/entities/companies/shop-2.md` — 220 → 547 words. Replaced "(Same fields as shop-1)" stubs with full mirrored placeholder structure including service-area-overlap risk callout for multi-shop operators.

**Bidirectional backlink closure**:
- 22 hub/entity pages received `concepts/first-90-days-playbook.md` in their `related:` frontmatter + `## Relations` body. Atomically applied via Python helper.

**Index polish**:
- `wiki/index.md` — Added "Start here" section pointing to README, .env.example, playbook, foundations. Renamed "Tier-2 deep-dives (stubs to populate)" → "Tier-2 deep-dives" (no longer stubs). Added "Operator-onboarding playbook" subsection ahead of Tier-1 hubs.

**Lint state**: 42 pages (was 41), 272 outbound edges (was 226), 0 breaking issues. Strict CI passes.

---

## [2026-05-07] ingest | Aggarwal 2024 GEO paper + Phase-0 audit of 21 GitHub SEO/GEO repos

First content-bearing ingest. Three documents arrived in `research to be indexed/`:

1. `GEO- Generative Engine Optimization.pdf` — Aggarwal et al. KDD '24 empirical study (12 pages)
2. `GitHub Repo Audit for Local SEO.docx` — Phase-0 audit of 21 SEO/GEO/local-business GitHub repos
3. `S-LCG- Structured Linear Congruential Generator-Based Deterministic Algorithm for Search and Optimization.pdf` — pure-math optimization paper (off-topic)

**Source pages created (3)**:
- `wiki/sources/aggarwal-2024-geo-paper.md` — maturity: validated. Full extract: 9 GEO methods ranked by Position-Adjusted Word Count (Quotation Addition +41%, Statistics Addition +33%, Fluency Optimization +28%, Cite Sources +27%, Keyword Stuffing -8%); small-business democratization finding (Cite Sources +115% lift for rank-5 sites, -30% for rank-1); Business-domain guidance (Fluency Optimization primary); Fluency+Statistics best 2-method combo. 4 cited Snippets.
- `wiki/sources/github-repo-audit-2026-05-07.md` — maturity: validated. 21 repos, 4 GO + 1 CONDITIONAL-GO + 16 NO-GO. Hard policy NO-GO: `goenning/google-indexing-script` (abuses Indexing API, terms violation). Critical platform finding: 4/5 GO+cGO tools are **Claude Code Agent Skills**, not Claude Desktop MCPs.
- `wiki/sources/slcg-paper-off-topic.md` — maturity: draft. Stub recording the off-topic paper for ingest-completeness; recommends relocation.

**Tool entity pages created (5)**:
- `wiki/entities/tools/yoast-seo.md` — WordPress plugin (GPL-3.0, 77K stars). Install: WordPress admin → Plugins. validated.
- `wiki/entities/tools/marketingskills.md` — Claude Code skill (MIT, 19K stars). Install: `/plugin install marketing-skills`. PAS, AIDA, product-marketing-context pattern. validated.
- `wiki/entities/tools/claude-seo-agrici.md` — Claude Code skill (CC-BY, 3.5K stars). Install: `/plugin marketplace add AgriciDaniel/claude-seo`. Slash commands `/seo local`, `/seo maps`, `/seo nap`, `/seo grid`, `/seo competitors`. Built-in doorway-page warn-at-30 + hard-stop-at-50. validated.
- `wiki/entities/tools/geo-seo-claude.md` — Claude Code skill (MIT, 6.7K stars). Citability scoring, AI-crawler analysis, schema validation. Operationalizes Aggarwal paper measurement side. validated.
- `wiki/entities/tools/seomachine.md` — Claude Code skill (MIT, 6.8K stars). Long-form content + AI-watermark scrubbing + DataForSEO API. CONDITIONAL-GO (operator must self-config DataForSEO key). draft.

**New concept page (1)**:
- `wiki/concepts/claude-platforms.md` — meta/setup reference. Claude Desktop (MCP, `claude_desktop_config.json`) vs Claude Code (Agent Skills, `/plugin marketplace add`). Distribution-mapping table for the local-SEO domain. Recommends installing Claude Code when ready to adopt the 4 GO'd skills. validated.

**Concept page enriched**:
- `wiki/concepts/generative-engine-optimization.md` — moved `maturity: draft → validated`. New section "What the Aggarwal 2024 paper measured" with full 9-method results table + small-business democratization finding + Business-domain Fluency-Optimization guidance + Fluency+Statistics best-combo finding. Keyword Stuffing -8% upgraded `[CONFIRMED]`. Playbook extended with steps 8-9: apply Aggarwal top-3 methods + run citability audits via geo-seo-claude. 4 cited Snippets added.

**Bidirectional backlinks added** (CLAUDE.md discipline) on 11 existing concept pages: `on-page-seo-local`, `schema-markup-local` (×2), `website-essentials-local-business`, `content-strategy-local` (×2), `review-response-templates`, `local-seo-foundations` (×2), `google-business-profile`, `near-me-search`, `local-pack-rankings`, `citation-building`, `competitor-analysis-local`. Each adds the relevant tool entity / source page to both `related:` frontmatter and `## Relations` body.

**Index updates**: `wiki/index.md` now has Sources section (3 entries split into "Research papers" / "Audits + evaluations" / "Off-topic / record-only"), 5 new tool entries, and a new "Meta / setup" subsection under Concepts for `claude-platforms.md`.

**Raw sources moved**: 3 PDFs/docx moved from `research to be indexed/` to local `raw-sources/` directory (gitignored — no librarian server in this workspace; raw sources stay local on the operator's laptop).

**Pages touched**: 9 created + 12 edited (1 enriched concept + 11 backlink updates) + 2 index/log = 23 pages.

**Operator-facing implication**: friend currently uses Claude Desktop. To adopt the 4 GO'd skills (claude-seo-agrici, geo-seo-claude, marketingskills + the cGO seomachine) he needs **Claude Code installed alongside** Claude Desktop. The `claude_desktop_config.json.example` already-shipped in the workspace remains correct as-is for Claude Desktop — none of the audit's findings are MCPs. Yoast is a WordPress plugin (separate install path). See `concepts/claude-platforms.md` for the canonical reference.

**Next**: lint pass + commit. Adoption decisions (Claude Code install, Yoast install on the website, which skills to enable first) are operator-side and gated on the operator + website status.

---

## [2026-05-07] scaffold | initial wiki seeded for local brick-and-mortar barbershop operator

HEAVY-mode wiki scaffolding for a brick-and-mortar local-services SEO/GEO knowledge hub (seed domain: a two-shop barbershop business). Modeled on OSINT-workspace + 3D-printing-wiki precedents. Designed to generalize across local-service categories (restaurants, dental, auto, salons, gyms, retail) — the barbershop examples are illustrative, not scope-limiting.

**Top-level files**:
- `CLAUDE.md` — schema (folder layout, page format, ingest/query/lint operations, MCP tools, distribution rules, hard policy boundaries, Phase-0 audit pattern, session-start ritual)
- `LESSONS.md` — empty starter
- `ROADMAP.md` — W1 active workstream + open decisions about operator's shop data
- `hot.md` — session-state cache
- `.gitignore` — gitignores `research-to-be-indexed/`, `briefs/`, `.claude/`, `hot.md`, `.env`, `claude_desktop_config.json`
- `.env.example` — Brave + Exa API key placeholders
- `claude_desktop_config.json.example` — MCP config (filesystem, brave-search, playwright, context7) with user-replaceable placeholders
- `.claude/settings.local.json` — Claude Code permissions
- `prompts/github-repo-eval.md` — Phase-0 audit prompt for SEO-tool / local-business-tool repos with hard NO-GO triggers (review gating, GBP automation, fake reviews, blackhat tactics) + operator-fit (non-coder runnability) check

**Wiki Tier-1 hubs (8 concept pages)**:
- `concepts/local-seo-foundations.md` — main hub
- `concepts/google-business-profile.md` — GBP playbook
- `concepts/reviews-reputation-management.md` — review acquisition/response with hard policy boundaries
- `concepts/website-essentials-local-business.md` — must-have pages + mobile UX + Core Web Vitals + schema
- `concepts/social-media-for-barbershops.md` — platform priority + content categories
- `concepts/generative-engine-optimization.md` — GEO/AEO operator playbook
- `concepts/barbershop-marketing-fundamentals.md` — industry hub: visit frequency, LTV, two-shop dynamics
- `concepts/near-me-search.md` — implicit-location query behavior + grid-based rank tracking

**Wiki Tier-2 stubs (7 concept pages)**:
- `concepts/schema-markup-local.md`
- `concepts/citation-building.md`
- `concepts/on-page-seo-local.md`
- `concepts/content-strategy-local.md`
- `concepts/competitor-analysis-local.md`
- `concepts/local-pack-rankings.md`
- `concepts/review-response-templates.md` (with 5-star / 4-star / 3-or-lower / 1-star-likely-fake skeleton templates)

**Entity stubs**:
- `entities/companies/shop-1.md` + `shop-2.md` — operator-fillable placeholders; shop-2 has "Relationship to Shop 1" section
- `entities/markets/local-market-template.md` — fillable template for the operator's market: city/county context, adjacent municipalities, cultural notes, citation directories
- `entities/platforms/{google-business-profile,instagram,yelp,tiktok,facebook,apple-business-connect,bing-places}.md` — 7 platform entities
- `entities/tools/{google-search-console,google-analytics-4,local-falcon,semrush,ahrefs,brightlocal}.md` — 6 tool entities

**Bidirectional-link discipline**: Tier-1 hubs (local-seo-foundations, website-essentials, near-me-search) retroactively edited to backlink to all Tier-2 tool entities and competitor-analysis-local concept page that forward-link them.

**Index + log written**: `wiki/index.md` + `wiki/log.md` (this entry).

**Sources directory**: `wiki/sources/` created (empty + `.gitkeep`); will be populated via `research to be indexed/` drop-zone ingests.

Total scaffold: 30 wiki pages across 4 page types (concept + entity-platform + entity-company + entity-market + entity-tool). All pages `maturity: draft`. All `[NEEDS VERIFICATION 2026-05-07]` tags pending source ingest.

**Next**: operator drops research documents into `research to be indexed/`. Ingest pipeline reads → discusses key takeaways → creates source pages → updates entity/concept pages → moves raw to permanent location → updates index + log.

---

## [2026-05-08] lint | close all bidirectional backlink gaps across wiki (114 gaps → 0)

Automated gap scan found 114 missing reciprocal backlinks across 38 wiki pages after the creator-marketing expansion. Python script added missing `related:` frontmatter entries + `## Relations` body links to each target page.

**Result:** 0 missing backlinks, 5 dangling links (2 gitignored briefs, 3 cross-wiki references to image-gen-wiki — all legitimate).

Pages touched: 38.

Gap breakdown by file:
- `concepts/ai-assistance-guardrails.md` +1 · `concepts/ai-assitance-guardrails.md` +1 · `concepts/citation-building.md` +4 · `concepts/competitor-analysis-local.md` +2 · `concepts/creator-audience-growth.md` +8 · `concepts/creator-content-strategy.md` +13 · `concepts/creator-external-promotion.md` +9 · `concepts/creator-marketing-foundations.md` +11 · `concepts/creator-retention.md` +3 · `concepts/customer-retention-barbershop.md` +1 · `concepts/generative-engine-optimization.md` +3 · `concepts/google-ads-local.md` +2 · `concepts/google-business-profile.md` +4 · `concepts/local-pack-rankings.md` +1 · `concepts/meta-ads-local.md` +3 · `concepts/near-me-search.md` +1 · `concepts/on-page-seo-local.md` +3 · `concepts/review-response-templates.md` +2 · `concepts/reviews-reputation-management.md` +5 · `concepts/schema-markup-local.md` +2 · `concepts/social-media-for-barbershops.md` +2 · `concepts/website-essentials-local-business.md` +1 · `entities/companies/shop-1.md` +2 · `entities/companies/shop-2.md` +3 · `entities/platforms/apple-business-connect.md` +1 · `entities/platforms/bing-places.md` +2 · `entities/platforms/fanvue.md` +3 · `entities/platforms/google-business-profile.md` +2 · `entities/platforms/instagram.md` +2 · `entities/platforms/onlyfans.md` +8 · `entities/platforms/tiktok.md` +1 · `entities/platforms/twitter-x.md` +1 · `entities/platforms/yelp.md` +1 · `entities/tools/claude-seo-agrici.md` +1 · `entities/tools/google-analytics-4.md` +2 · `entities/tools/google-search-console.md` +1 · `entities/tools/local-falcon.md` +1 · `entities/tools/marketingskills.md` +1

Note: 4 concept pages (first-90-days-playbook, barbershop-marketing-fundamentals, session-1-facilitator-notes, local-seo-foundations) and log.md already had full reciprocal coverage — no gaps found. Bulk of gaps concentrated in creator-marketing pages from the May 8 expansion that forward-linked to many entities but missed the reciprocal.

---

## [2026-05-08] add | marketing expansion — google ads, meta ads, retention, promotions

User requested expanding the marketing aspect of the wiki with 4 new concept pages. Researched current 2024-2026 best practices for each topic, then created full workflow-grade pages.

- **[google-ads-local](concepts/google-ads-local.md)** — maturity: draft, ~900 words. Campaign types (Search/LSA/Display), radius targeting (3-10 miles, 5-mile sweet spot), dayparting, device bid adjustments, budget tiers ($5-50/day), landing page requirements (never homepage → dedicated service pages), Quality Score factors, key metrics (CPA $15 target, CTR 5-10%), common mistakes, GBP integration (70% more visits with complete profile). 6 sources cited.

- **[meta-ads-local](concepts/meta-ads-local.md)** — maturity: draft, ~850 words. Campaign objectives (Traffic/Conversions/Brand Awareness/Lead Gen), geo/demographic/interest targeting, creative best practices (before/after photos, 15-30s Reels, copy formula [Hook]+[Offer]+[CTA]), Instagram vs Facebook placement strategy, retargeting (Pixel-based, engagement, profile visitors), local page vs central brand (local pages 12% better retention), ROAS 4:1 target. 7 sources cited.

- **[customer-retention-barbershop](concepts/customer-retention-barbershop.md)** — maturity: draft, ~950 words. Retention fundamentals (quality + relationship + scheduling), loyalty programs (25% more repeat business, points/tiered/punch/subscription models, digital vs paper comparison $19-50/mo vs $30-100/yr), referral programs (double-sided rewards, 25-40% acquisition lift), win-back campaigns (4-6 weeks soft, 6-8 weeks incentive, 8+ weeks aggressive), VIP perks (priority booking, skip-the-wait, birthday rewards), measurement metrics (retention rate 60-70% avg, LTV $500+/yr). 8 sources cited.

- **[promotional-campaigns-barbershop](concepts/promotional-campaigns-barbershop.md)** — maturity: draft, ~1000 words. Seasonal calendar (Back-to-School Aug-Sep, Wedding Season Apr-Jun/Sep-Oct, Holiday Nov-Dec, Summer Prep May-Jun), weekly recurring promotions (Manic Monday, Early Bird, Ladies Day, Friday Fresh), tactical types (flash sales, birthday campaigns 10x conversion vs standard, upsell/cross-sell at checkout), cross-promotions (coffee shop, gym, men's clothing, wedding venues), amplification channels (GSC cost $0, Meta $5-20/day, SMS $0.01-0.02/msg), promotion metrics (redemption rate 5-15% target). 8 sources cited.

**Index updated**: wiki/index.md "Tier-2 deep-dives" section now includes all 4 new pages in alphabetical order.

**Bidirectional backlinks**: each new page links to 3-4 related pages in `related:` frontmatter + `## Relations` body; those pages updated with reciprocal links.

**Pages touched**: 4 created + 12 edited (backlink updates) + index.md + log.md = 18 pages.

**Sources ingested**: 0 new source pages (all 4 pages synthesized from web research via Brave Search; no new raw-source drops). Tagged as `[Source: https://... (retrieved 2026-05-08)]`.

**Next**: operator tests loyalty program + referral workflow in real shop; promote pages to `validated` after real-world LTV/retention measurement.

## [2026-05-15] cross-wiki route | open-seo — SEO automation skill set

Cross-wiki stub routed from `@osint-wiki/entities/tools/open-seo.md`.
- Created wiki/entities/tools/open-seo.md (stub)

## [2026-05-17] cross-wiki route | html-anything + itshover + oransim (OSINT 56-repo tool eval)

Three tools cross-routed from the OSINT workspace 56-repo multi-wiki tool eval (`@osint-wiki/sources/multi-wiki-tool-eval-ipsale-risk-2026-05-17.md`). All three Adopt-tier, SEO-primary-fit; full entity pages (not stubs).

**Created (3 entity pages):**
- `entities/tools/html-anything.md` — agentic local HTML editor (nexu-io, Apache-2.0, HTML/TS, ~283★). LLM-driven web-design generation + sandboxed templates + one-click deploy to WeChat/X. Lets Claude Code / Codex act as autonomous design engines enforcing DESIGN.md guidelines.
- `entities/tools/itshover.md` — motion-first React icon component suite (itshover.com, MIT, React/TS, Vercel-backed). Copy/paste/customize SVG motion in source; zero dependency bloat; Next.js/shadcn-compatible.
- `entities/tools/oransim.md` — local-first causal simulator for marketing-campaign ROI (OranAi-Ltd, Apache-2.0, Python/SCM). SCM over a creative-to-user graph, LLM "user souls" reacting via embeddings, Hawkes processes + do-calculus. Test campaign assets before capital deployment.

**Linked existing pages (bidirectional backlinks added, `updated:` bumped):**
- `entities/tools/claude-code-tool-stack.md` — html-anything + itshover added (web-generation surface / Next.js-shadcn icon assets)
- `entities/tools/awesome-design-md.md` — html-anything + itshover added (DESIGN.md enforcement editor / motion-icon assets)
- `concepts/website-essentials-local-business.md` — html-anything + itshover added (client-site delivery)
- `concepts/competitor-analysis-local.md` — oransim added (pre-spend promotion-ROI forecasting)
- `concepts/creator-content-strategy.md` — oransim added (simulation-testing content plans)

**Index updated**: 3 new rows in Tools section (alphabetical, `cross-wiki` tag).

**Pages touched**: 3 created + 5 edited (backlinks) + index.md + log.md = 10.

Cross-route notes recorded on pages: html-anything → image-gen-wiki + ccc-wiki; oransim → osint-wiki (causal/temporal-cascade modeling).

---

## [2026-05-21] ingest | briefs/ triage — 19 briefs processed (all historical)

Full inventory and triage of every unprocessed brief in `briefs/`. 19 briefs, 19 `processed: 2026-05-21` markers added. No briefs deleted — provenance trail preserved.

**Already ingested (9 briefs, marker only):** tool-adoption-handoff, ai-content-workflow, fanvue-synthetic-creator-gtm, manual_17 (GBP reply), onlyfans-account-setup, onlyfans-launch-strategy, creator-24hr-sprint, creator-launch-decision-hub, obsidian-integration. All had their substantive content already folded into existing wiki pages.

**Promoted to concept pages (2):**
- `concepts/ugc-monetization-loop.md` — 3-platform UGC creator monetization (TikTok+IG+Pinterest) from @timbidefi's X post; Claude pattern extraction + Higgsfield faceless video generation + retainer-based pricing
- `concepts/claude-ecommerce-workflows.md` — 5 reusable Claude prompt templates for Shopify/e-commerce from @gippp69 (competitor autopsy, negative-review mining, 5-email post-purchase sequence, UGC ad scripts, Sunday diagnostic)

**Promoted to entity stubs (5):**
- `entities/tools/digital-marketing-pro.md` — 115-command Claude plugin ecosystem, 67 MCP servers, QA/claim-verification layer
- `entities/tools/n8n-workflows.md` — 4,343-script automation library (MIT)
- `entities/tools/pm-claude-skills.md` — 106 SKILL.md files, marketing-analysis + Figma-template-generation
- `entities/tools/garden-skills.md` — 4,900★ MIT web-design-engineer templates
- `entities/tools/reactive-resume.md` — 37k★ MIT; Steal-from CSS template architecture + JSON→PDF/DOCX pipeline

**Reference-only index entries (4):** evilcharts, svgrepo, mobilepalette, markdown-preview-pluk — cataloged under new "Tools — reference-only" subsection.

**Index gaps fixed (2):** `creator-content-flywheel.md` and `viral-content-mechanics.md` existed on disk but were missing from index — added to Creator marketing section.

**Pages touched**: 7 created + index.md + log.md = 9. 19 briefs marked processed.
style-pass | Posts.docx K88 | 42 posts (5 PM/HL deep-read) | authors: ScottyBeamIO, myttle_web3, DankoWeb3, cyrilXBT, Damir_Akaza
style-pass | Posts.docx K112 | 8 long-forms | authors: Gustafssonkotte, horizon_trade_x, AlterEgo_eth, Arvin Shivram, Lutchyn13, 0xSurferX, zodchiii, akshay_pacha

## [2026-06-26] brief | CXW/GEO detention turnkey — WSB handoff

- **Brief:** `briefs/2026-06-26_cxw-geo-detention-turnkey-wsb-handoff.md` — cross-wiki from `@osint-wiki/concepts/geo-ice-turnkey-acquisition-thesis.md` + Jun 2026 catalyst chain (Secure America Act, Appropriations hearing timing, Benchmark PT $36)
- **Target:** r/wallstreetbets DD draft ready-for-post
- **Primary source:** Investing.com Benchmark note (Jun 26, 2026)ar

## [2026-07-05] cross-wiki route | SparkToro Blog — New Research from Similarweb: How AI Brand Mentions Influence Direct Visits & Traditional Search Queries

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-sparktoro-2026-06-29-new-research-from-similarweb-how-ai-brand-mentio.md`.
- Created wiki/sources/newsletter-rss-sparktoro-2026-06-29-new-research-from-similarweb-how-ai-brand-mentio.md (stub)

## [2026-08-03] brief | K220 eve marketing extract from OSINT

- Brief: `briefs/2026-08-03_k220-eve-marketing-extract.md` (OSINT K220 revenue eval)

## [2026-08-30] build | Outlier Weekly owned hub (sites/outlierweekly)

- Replaced the load-bearing 2026-08-08 defect: Worker `outlierweekly-redirect` no longer blanket-301s `outlierweekly.com` to Substack.
- Built an owned 200 hub under `sites/outlierweekly/`: Cloudflare Worker (name locked `outlierweekly-redirect`) + Workers static assets, `run_worker_first = true`.
- Router: http→https 301; www → apex 301; `/p/*`, `/subscribe`, `/feed`, `/archive` → Substack 301; everything else serves assets (`not_found_handling = "404-page"`). Security headers set in the Worker (`run_worker_first` skips `_headers`). `workers_dev = false`.
- Six owned hubs (home, about, methodology, prediction-market-lp-bot, cxw-geo, agent-harness), 400–800 words each, shared chrome + `styles.css`, JSON-LD Organization/WebSite on home, BreadcrumbList on subpages.
- Crawl files: `robots.txt`, owned-only `sitemap.xml` (no `*.substack.com` hosts), `llms.txt`, `.well-known/ai.txt`, IndexNow key `de772b30118b4e6b8ac9b5dd3b52263d.txt`.
- Deploy scripts: `scripts/deploy.sh` (wrangler deploy + IndexNow ping, warn-not-fail) + `scripts/indexnow-ping.sh` (POST owned sitemap URLs).
- Custom-domain CNAME deferred (no $50 Substack fee this quarter); letters remain canonical on `outlierweekly.substack.com`.
- Deployed 2026-08-30: Worker version `67f8544b-c861-4092-bea3-45f0903f7817`. Live 200s on all six hubs; IndexNow HTTP 202; GSC + Bing sitemaps submitted.
- Operator renamed the Substack publication to **Outlier Weekly** (About + sign-in confirmed). Home `og:title` and RSS channel still say `outlierweekly` (cache or subdomain slug).

## [2026-08-30] build | Outlier Weekly hub swap (Atto + GuruWatcher)

- Retired `/prediction-market-lp-bot/` and `/agent-harness/` (Worker 301 → home).
- Added owned hubs `/atto/` (Italy letter → youratto.com) and `/guruwatcher/` (Discord-level letter → guruwatcher.com).
- Nav, sitemap, and `llms.txt` now list Atto + GuruWatcher + CXW/GEO. WC bot stays on GitHub Pages + Substack letters only.
- Redeployed 2026-08-30: Worker version `63f1c4c5-f9cd-4119-90cd-20a4b0f92a71`. IndexNow HTTP 200 for the six owned URLs.

## [2026-08-30] build | Outlier Weekly SPCX/Anthropic hub

- The August 24 letter *The Short Is Not the Perp. It Is the Listing.* is SPCX vs Anthropic, not the detention thread. Removed it from `/cxw-geo/`.
- Replaced that hub with `/spcx-anthropic/`. `/cxw-geo/` 301s to the new page. CXW/GEO letters stay on Substack only.
- Redeployed 2026-08-30: Worker version `1db2db2b-b1f7-47d7-9bad-3789e69bcc1e`. IndexNow HTTP 200.

## [2026-09-03] digest | Outlier Weekly — first GSC digest follow-up (0 clicks / 0 impressions)

- **Digest** — read `/tmp/gsc-digest-2026-09-02/gsc-digest/2026-09-02.md` (OW section + action 3). Raw OW CSVs are header-only.
- **Facts** — `sc-domain:outlierweekly.com`, first pull (no prior digest). 7d 2026-08-25–31: **0 clicks / 0 impressions**, CTR 0%, avg position 0. 28d 2026-08-04–31: **0 clicks / 0 impressions**, CTR 0%, avg position 0. No query or page rows in either window. Chart only showed 2026-08-08–31 (earlier days had no data). Substack URL-prefix property still Not verified (not used this run).
- **Filed** — dated 2026-09-03 section in `sites/outlierweekly/OPERATOR-LEFTOVERS.md` (digest facts + operator GSC Coverage leftover); ROADMAP.md W5 status line.
- **Live probe (2026-09-03)** — all six owned hubs (/, /about/, /methodology/, /atto/, /guruwatcher/, /spcx-anthropic/) + `/sitemap.xml`, `/robots.txt`, `/llms.txt` return 200. No `X-Robots-Tag`, no meta-robots noindex on hubs; canonicals correct; sitemap matches live hubs. Redirects verified: www → apex 301, `/p/*` → Substack 301, retired `/prediction-market-lp-bot` → home 301, `/cxw-geo` → `/spcx-anthropic/` 301, unknown path 404. Apex is a 200 hub (2026-08-08 Substack-301 defect stays fixed).
- **Code** — no indexability defect found; no worker/asset change required. Home `<title>` and `og:title` tightened to "Outlier Weekly — rare-event markets letter" (About already disambiguates "not Outlier AI"). Deployed with this commit.
- **Operator leftover** — open GSC Pages/Coverage for `outlierweekly.com` and confirm which URLs Google has indexed (digest action 3).

## [2026-10-08] letter | Rearmament / Rubio — Outlier Weekly letter ship-ready

- **Handoff** — OSINT desk pack `pack-rearmament-war-profit-20261008` (`thesis.md` + `thesis.pdf`) routed to `briefs/2026-10-08_rearmament-war-profit-outlier.md`. Desk ran three QA rounds (9 models via OpenRouter, `qa/`, `qa2/`, `qa3/`) against the desk note. All three rounds reviewed the note, not the letter.
- **Letter** — `briefs/2026-10-08_rearmament-war-profit-outlier.md` set **SHIP-READY**, ~1,300 words. Outlier Weekly only; X Article deferred.
- **Fixes folded in** — Patriot loss restated as about 65 to 67 percent (body said a flat 65); THAAD restated as a 38 to 48 percent loss (body wrongly called it "worse in proportion"); the unsourced 42-month and 53-month lead times dropped; the unsourced $21B munitions split inside the $87.6B supplemental dropped; Europe hedged to "press reports describe a European intelligence assessment"; "record backlogs" softened to "record or near-record"; Red Cat's Army win carries the 5,880-system objective caveat; "supplier lists by the hundreds" dropped; the non-allied sourcing claim lost its 2027 deadline. Tickers added to all eight names; Mercury, Kratos, and AeroVironment specifics pulled from the handoff.
- **Updated** — `concepts/rearmament-war-profit-outlier-notes.md` (status, ship_paste, `cross-wiki-source`, fix log, sibling-metals relation); `concepts/x-account-voice-and-format.md` (related + article-arc row); `concepts/metals-tungsten-ptpd-outlier-notes.md` + `concepts/voyg-outlier-notes.md` (reciprocal links); `wiki/index.md`.
- **Lint** — checks 2/3/4/8 zero. Orphans 62 (all daily sweeps, structural). No new debt.
- **Not posted.** Operator pastes from the brief. Hero image is a Gemini editorial prompt in the brief; no live charts or ticker screenshots.

## [2026-10-08] publish | Rearmament letter LIVE + owned hub `/rearmament/`

- **LIVE** — <https://outlierweekly.substack.com/p/war-is-coming-here-is-how-to-profit>. Free. Outlier Weekly only; X Article deferred. The slug is title-derived, not the brief's `rearmament-war-profit-defense-drones`.
- **Hub** — `sites/outlierweekly/public/rearmament/index.html`. `src/index.js` needed no change: it serves any non-Substack path from Workers assets.
- **Site** — `sitemap.xml` (+`/rearmament/`, lastmod 2026-10-08); `llms.txt` (owned page, newest letter, claim fence); `index.html` (meta description, JSON-LD ItemList with the new item at position 1, start list, letters list); `about/index.html` (newest letters, investing list).
- **Wiki** — `concepts/rearmament-war-profit-outlier-notes.md` → LIVE with `substack_url`, `substack_slug`, `hub`; `index.md`; voice page arc row; reciprocal status lines on metals-tungsten and voyg.
- **Deploy** — operator step. `scripts/deploy.sh` is written for the parent to run after review.

## [2026-10-08] deploy | Outlier Weekly hub — rearmament letter

- Worker `outlierweekly-redirect` deployed from `sites/outlierweekly/`. Version `03789fad-75ba-4c35-87a1-bbd261ba0c0a`.
- 5 changed assets uploaded: `/rearmament/index.html`, `/index.html`, `/about/index.html`, `/sitemap.xml`, `/llms.txt`. 13 unchanged.
- Live checks: `/rearmament/` 200 with the correct `<h1>` and canonical; `/sitemap.xml` 200; `/llms.txt` 200.
- IndexNow ping HTTP 200 for all 11 owned URLs.
- Wiki pushed: `93d7fb6..6858762` on `main`.
- Ran from the Terminal panel, not the sandbox: this session's sandbox denies `github.com:443` and `registry.npmjs.org:443`.

## [2026-10-25] ingest | K295 — Sterling Sky stub

- One RSS stub: Google Maps spam fighting (2026-10-22).
- Archived to egress/seo. `[NOTE]` Prior newsletter waves were archived into `osint/` regardless of feed, so egress is split between `osint/` and `seo/` for this feed family.

## [2026-10-25] article | Atto Outlier #2 — atlas + genealogy suite draft

- New notes page `concepts/atto-atlas-suite-outlier-notes.md`. Draft `briefs/2026-10-25_outlier-weekly-atto-atlas-and-suite.md`, brief audit PASS 100/100.
- Angle: the five free tools that went live on 2026-10-25, led by the historical atlas. Operator chose atlas-first order over app-first.
- Title: "The Town Changed Its Name. The Map Should Not Guess." Slug `italian-town-changed-name-historical-atlas`.
- Verified numbers recorded on the notes page: 9,869 places, 107 dioceses, 5 chronicles, kit 0.1.15 / build 25, 25 defects, 13.56 percent parser match, Kraken vs Transkribus NOT MEASURED.
- Backlinks added on `concepts/x-account-voice-and-format.md`, `concepts/atto-outlier-family-story-notes.md`, and `@osint-wiki/concepts/historical-jurisdiction-atlas.md`. Index row added.
- Status: draft, not scheduled. Publish window week of 2026-10-26.
- **Scheduled.** Operator set the publish time: **2026-10-26 at 09:00 ET**. Status flipped to SCHEDULED in the brief and on the notes page.
- **v2 same day.** Operator review applied: historical rules section replaces the limits section, surname page leads with the foundling detector and toponymic resolver, the 13.56 percent figure becomes the case against 1-click AI, and the CTA names Mac and Windows. Three fact corrections: PEC 7,745 official (not 7,900+), "clean-room" dropped, "official datasets" softened to "public datasets". Paste format rebuilt to the standard brief layout.

## [2026-10-27] ingest | Sterling Sky 2026 local SEO update (empty feed shell)

- Received `newsletter-rss-sterling-sky-2026-10-26-local-seo-updates-2026-is-your-traffic-at-risk` from the RSS lane. **The feed delivered no body text.** The file is frontmatter only.
- Wrote a stub page at `sources/newsletter-rss-sterling-sky-2026-10-26-local-seo-updates-2026-is-your-traffic-at-risk.md` with `read_status: unread-stub`. It records the reference and the inbound URL, and states plainly that no article text arrived. No content was invented.
- Index row added under Platform / practitioner news with a ⚠ flag.
- To promote: fetch https://www.sterlingsky.ca/the-state-of-local-seo-in-2026/ and replace the Narrative.

## [2026-10-28] publish | Atto atlas letter LIVE + owned hub `/atlas/`

- **Letter** — [The Town Changed Its Name. The Map Should Not Guess.](https://outlierweekly.substack.com/p/the-town-changed-its-name-the-map) went live 2026-10-26, free. Slug `the-town-changed-its-name-the-map`.
- **Hub** — `sites/outlierweekly/public/atlas/index.html`. Same template as `/swarmer/`: Article + BreadcrumbList JSON-LD, question headings, claim card. `src/index.js` needed no change; Workers assets serve any non-Substack path.
- **Crawl files** — `sitemap.xml` gained `/atlas/` (lastmod 2026-10-26); `llms.txt` gained the owned page, the newest-letter row, and one claim-fence line.
- **Internal link** — `/atto/` hub now carries both letters, with a table row and a paragraph pointing at `/atlas/`.
- **Deploy** — `bash scripts/deploy.sh`, version `1b1c338e-797f-4313-852a-55357d6265b3`. 4 assets uploaded (sitemap, atlas, llms, atto). Deploy OK. IndexNow ping HTTP 200 for 13 owned URLs.
- **Live check** — `/atlas/` returns 200 with the correct H1 and byline; `llms.txt` lists 13 owned pages with Historical Atlas fifth and the 26 October letter first.
- **Wiki** — `concepts/atto-atlas-suite-outlier-notes.md` flipped to LIVE with `substack_url`, `substack_slug`, `hub`; index row updated.
- Ran from the Terminal panel, not the sandbox: the session sandbox denies `github.com:443` and Cloudflare API egress.


## [2026-11-01] ingest | inbox drain (7 pages)

- `sources/arxiv-2610.37319-analogscout-simulation-efficient-pvt-aware-analo-2026-11-01.md` — AnalogScout: simulation-efficient PVT-aware analog sizing with LLM agents
- `sources/arxiv-2610.37343-hide-hierarchical-isolation-via-documentation-an-2026-11-01.md` — HIDE: hierarchical LLM isolation of rustc bug source files
- `sources/arxiv-2610.37443-etamem-decoupling-and-aligning-heterogeneous-mem-2026-11-01.md` — ETAMem: multi-view memory for long-term conversational agents
- `sources/arxiv-2610.40164-who-owns-digital-news-and-who-gets-cited-measuri-2026-11-01.md` — Who owns digital news and who AI search cites
- `sources/arxiv-2610.40278-neighborhood-elites-quality-diversity-search-for-2026-11-01.md` — Neighborhood Elites: quality-diversity search for QA uncertainty
- `sources/arxiv-2610.40292-dolphinrouting-cluster-level-binary-routing-for-2026-11-01.md` — DolphinRouting: cluster-level binary routing for disaggregated LLM serving
- `sources/newsletter-rss-sterling-sky-2026-10-28-who-updates-google-information-why-google-keeps.md` — Sterling Sky: Who Updates a Google Business Profile

## [2026-11-02] ingest | SparkToro book post (1 source)

- `sources/newsletter-rss-sparktoro-2026-11-02-20-zero-click-marketing-questions-everyones-aski.md` — **new**. Book-launch post for *Zero Click Marketing* (Fishkin and Natividad). The RSS body truncates before listing any of the 20 questions, so this page supports no claim about them.

## [2026-11-03] ingest | v10.11 wave (6 papers)

- `sources/arxiv-2611.02643-searchinject-retrieval-exposure-control-2026-11-03.md` — **new**. Admission-level defence against indirect prompt injection. Tuned against false quarantine on clean data, not against a detection rate. Reports honestly that the test threshold missed its calibration target.
- `sources/arxiv-2611.02758-cadre-ecommerce-relevance-adjudication-2026-11-03.md` — **new**. Verifier-guided multi-agent adjudication offline, distilled for online serving.
- `sources/arxiv-2610.41738-metacognitive-reliability-supervision-2026-11-03.md` — **new**. Final-answer correctness is only indirect evidence about whether searching was the right call.
- `sources/arxiv-2610.41743-task-vectors-linear-decomposition-2026-11-03.md` — **new**. TR/TL decomposition; reports that random-direction optimisation also helps.
- `sources/arxiv-2611.02634-evolving-explanations-faithfulness-2026-11-03.md` — **new**. Faithfulness enforced by extracting a checkable expression, not by asking a model to judge quality.
- `sources/arxiv-2610.41893-automated-keyword-generation-dvs-2026-11-03.md` — **new**. Problem framing only; abstract truncated before the method.

## [2026-11-05] ingest | Link Evaluation v10.11 (3 papers)

- `sources/arxiv-2611.05251-auto-research-provenance-2026-11-05.md` — **new**. Enforced provenance: a number passes only if a recorded tool output contains it. Tools are earned through repeated runs, a fabrication-phrase scan, cross-provider review, and a human promotion gate.
- `sources/arxiv-2611.04787-resi-math-recoverable-frontier-2026-11-05.md` — **new**. A failed sample is not a capability verdict; search recovers some failures. 272 verifiable problems recovered on one 8B model.
- `sources/arxiv-2611.04640-tunebench-power-system-2026-11-05.md` — **new**. Five-page benchmark from a real transmission-system operator calibration workflow.

**Why these are in SEO:** they arrived in this inbox and none has an SEO topic. They are filed for method — provenance enforcement, capability measurement, and benchmark construction — not for the domain.

## [2026-11-10] ingest | New Research: Traffic to the Open Web Has Fallen 24% in 5 years

- `sources/newsletter-rss-sparktoro-2026-11-10-new-research-traffic-to-the-open-web-has-fallen.md` — **new**. SparkToro with the Similarweb research team: open-web traffic down **24%** from 2021 to 2026. The theory under test is that the top few Big Tech sites hold a growing share of web traffic.
- **The feed body was truncated.** Only the lead paragraph arrived. The headline figure is tagged `[TENTATIVE]`. The study's tables, site list and method are not on the page. Re-fetch before any brief uses the number.
- Backlinks: `concepts/first-90-days-playbook.md`, `sources/newsletter-rss-sparktoro-2026-08-14-zero-click.md`. Index row added under Platform / practitioner news with a ⚠ flag.
- Routing: Atto priority #1 — supports the owned-hub argument; no brief staged.

## [2026-11-10] ingest | CascadeFilter: Cost-Efficient Semantic Filtering with Joint Threshold Selection

- `sources/arxiv-cascadefilter-semantic-filtering-2611.08367.md` — **new**. Three-stage filter: small model on extracted evidence, small model on the full document, frontier oracle on the rest. Joint threshold search against a token-cost objective, with a finite-population error certificate.
- **The transferable idea:** the chunk view "isolates the deciding signal — a different error mode, not just cheaper". A 28-token passage against a 430-token document. If a cheap stage reads a short passage first, the short passage decides.
- **New concept page** `concepts/passage-evidence-screening-geo.md` — the cheap gate a page must clear. Marked draft; one source, no engine measurement.
- Backlinks: `concepts/retrieval-vs-citation-visibility-geo.md`, `concepts/on-page-seo-local.md`, `concepts/generative-engine-optimization.md`, `entities/tools/denseon-lateon.md`. Index rows added.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | From Twisted Facts to Rogue Agents (HALUCHECK)

- `sources/arxiv-halucheck-hallucination-benchmark-2611.08231.md` — **new**. HALUCHECK holds **42,980** annotated pairs in English and Chinese, with detection, span localisation, correction and agent root-turn tracing.
- **The three error classes** come from observed failures and are then injected: **misattribution**, **numerical deviation**, **detail invention**. The paper reports the highest error rates on entity expressions, and names numbers and dates first.
- **Agent classes:** planning, perception and tool use.
- **Ceiling:** best detection about 84%; most models 50-70%. Localisation and correction are worse. Thinking, web search and fine-tuning each help partly. None solves it.
- **New concept page** `concepts/ai-factual-error-types-business-facts.md` — the audit rubric. The mapping from benchmark to business facts is this wiki's inference and is tagged `[TENTATIVE]`.
- Backlinks: `concepts/citation-verification-aeo.md`, `concepts/canonical-business-facts-geo.md`, `concepts/llm-reputation-signals-geo.md`, `concepts/generative-engine-optimization.md`. Index rows added.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | Assessing the Impact of Retrieval-Augmented Generation on Algorithmic Problem-Solving

- `sources/arxiv-rag-competitive-programming-2611.09791.md` — **new**. The topic is competitive programming, not SEO. The measurement design is the steal.
- **Two controls.** (i) A **random-retrieval baseline** isolates the value of relevance: mean pass@1 is 20.37% similar, 17.9% zero-shot, 17.28% random. (ii) **Min-K membership inference** tests whether the gain came from pretraining memory rather than from the retrieved context.
- The authors state that model limits mattered more than the example content, and that random context helped some models and hurt others.
- Backlinks: `concepts/retrieval-vs-citation-visibility-geo.md`, `concepts/geo-visibility-measurement.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | Verifier-Guided Self-Consistency

- `sources/arxiv-verifier-guided-self-consistency-2611.06606.md` — **new**. VGSC samples candidate steps and accepts or resamples them with a step verifier and a future-outcome predictor. The paper reads the method as approximate sampling from a verifier-tilted trajectory distribution.
- **Honest link: thin.** No search experiment appears. The one carry-over is mechanism: an answer is a sample, so the sampling policy sets how much answers vary across runs. That is a limit on single-probe GEO measurement, not a content lever.
- Backlink: `concepts/retrieval-vs-citation-visibility-geo.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | On Turn-Level Best-of-N Sampling for Scaling LLM Agents

- `sources/arxiv-turn-level-best-of-n-agents-2611.06868.md` — **new**. A generator proposes N candidate actions each turn; an off-the-shelf LLM selector picks one. Reported gains: 5-10% accuracy, fewer turns, less looping.
- **Honest link: thin.** The benchmark is long-horizon terminal work. The carry-over is that a step agent prefers the action it can judge clearly best, which favours a page with one obvious next step.
- Backlink: `concepts/agent-ready-website-local-bm.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | Limited knowledge exchange across biological subfields

- `sources/arxiv-limited-knowledge-exchange-biological-subfields-2611.06596.md` — **new**. A bibliometric pipeline with a two-stage zero-shot classifier (Qwen3:8b, temperature 0) over 22,936 agent-based-modelling articles. 83/81/69% of citations stay inside the subfield; 91% of authors publish in one subfield only.
- **No SEO topic.** One thin idea: the same method carries two names across communities, so a vocabulary built from one community misses the other. Inferred, not tested.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | CAMP: Context-Aware Mapping and Placement for LLMs on 3D-IMC Arrays

- `sources/arxiv-camp-3d-imc-weight-mapping-2611.07707.md` — **new**. Weight mapping for analog in-memory accelerators. Compute utilization 42.4% to 60.3%; up to 2.0x array throughput and 1.74x end-to-end.
- **No SEO link.** Accelerator architecture. Filed for inventory honesty only. The acronym collides with other "CAMP" uses; search the full title.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | Zero-Shot Weight-Space Programming Across a Difficulty-Graded Ladder of Two-Player Games

- `sources/arxiv-zero-shot-weight-space-programming-2611.09271.md` — **new**. Ten hand-built networks across Nim, tic-tac-toe, Connect Four and a chess endgame. Six carry a complete correctness proof. The chess endgame is exact on one-ply tactics (84.1-100%) and collapses in full play (0.57-9.13%).
- **No SEO link.** Board games with exact oracles. The ladder design is a general experimental discipline, not an SEO result.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | Discovering formally verified quantum programs with AI

- `sources/arxiv-formally-verified-quantum-programs-2611.09822.md` — **new**. A Lean quantum Hoare logic library plus agent teams that synthesise and prove quantum programs, with an independent verifier against a frozen specification. Gains up to 1.4x, 290x, 11x, 8x and 2.5x across five problems.
- **No SEO link.** Quantum algorithm discovery. Two mechanisms are noted for routing honesty, not as SEO findings: a shared wiki as the agent coordination record, and a frozen specification with an independent verifier as the acceptance gate.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.


## [2026-11-11] ingest | Repository Revenue Evaluation (3 papers)

- `sources/arxiv-2611.14106-proofcoder-2026-11-11.md` — **new**. Continuous reasoning versus a harness-controlled tactic loop.
- `sources/arxiv-2611.14149-search-to-decision-survey-2026-11-11.md` — **new**. Six information-seeking capabilities; a map for five papers already filed here.
- `sources/arxiv-2611.14382-learning-by-thinking-cognitive-map-2026-11-11.md` — **new**. Learning by thinking, separated from learning from input. Framework only.

## [2026-11-14] ingest | Cognitive Mapping of Learning by Thinking Mechanisms in Large Language Models

- `sources/arxiv-2611.14382-learning-by-thinking-cognitive-map-2026-11-11.md` — **updated from skim to deep-read**. Four mechanisms: Reflective Reasoning, Internal Simulation (generative); Synthetic Memory Formation, Conceptual Self-Organization (consolidating). Four structural asymmetries explain the failure modes: shared generator and monitor, closed loops without external grounding, symbolic instead of sensorimotor simulation, and efficiency.
- **The one transferable claim.** The loop is reliable only when one stage takes its signal from outside the model. Voyager succeeds because execution errors, game state and verification checks close its loop. The paper states that intrinsic self-correction "has produced fragile or negative results".
- **New concept page** `concepts/external-anchoring-generative-content-geo.md` — the mechanism, five rules for a content pipeline, and its limits. The transfer to content production is this wiki's inference and is tagged `[TENTATIVE]`.
- Backlinks: `concepts/citation-verification-aeo.md`, `concepts/ai-citation-sourcing-geo.md`, `concepts/evidence-ecosystem-geo.md`, `concepts/ai-factual-error-types-business-facts.md`. Index rows added.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | A Joint LLM and Optimization Agent Solution for Drone Scheduling in Victim Search Missions

- `sources/arxiv-2611.16524-drone-victim-search-llm-optimizer-2026-11-14.md` — **new**. A ground-station agent splits each cycle: an LLM reasons about where to search, and an optimizer dispatches drones under an energy constraint.
- **Reported results.** The joint system completed 5/5 missions and found 5.0 ± 0.0 victims. Direct LLM scheduling completed 2/5. All six non-LLM baselines completed 0/5. Cost differs by about 8.5x in tokens per run.
- **No SEO link.** Search and rescue has no connection to retrieval, citation or ranking. One analogy is marked as an analogy only: a model proposes candidates, a deterministic layer enforces a hard constraint.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | Anonymous in Name Only — EC anonymisation measures for Google Search data under DMA Article 6(11)

- `sources/arxiv-2611.17012-dma-google-search-anonymization-2026-11-14.md` — **new**. The EC decision of 16 July 2026 (case DMA.100209) sets the measures Alphabet must apply before sharing Search query, click and view data with competing search engines. The paper tests them on Irish and Spanish data.
- **The finding.** In a six-month Irish sample, 17.91% of queries stay unique. Unique search records reach 24.27% without the timestamp and 43.82% with it. Eircodes and minority-language query clusters produced reidentifications. The authors state the measures meet none of the three EDPB criteria.
- **No GEO link.** The paper measures privacy, not citation. The live SEO thread is data supply: the Commission states a goal of preserving "unique queries", and the paper argues that goal is incompatible with anonymisation. Long-tail data is both the most useful data for a small site and the data that identifies people.
- **New concept page** `concepts/search-query-data-supply.md` — three supply routes, the exclusion rule behind each, and three open questions. The link to keyword research is tagged `[TENTATIVE]`.
- Backlinks: `concepts/search-query-data-supply.md`, `entities/tools/google-search-console.md`, `entities/tools/semrush.md`, `concepts/local-seo-foundations.md`, `concepts/corpus-overflow-out-of-scope.md`. Index rows added.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | GEOHunter: Mapping a Generative Engine Optimization Network in the Wild

- `sources/arxiv-geohunter-mapping-geo-network-wild-2611.26564.md` — **new**. Measures one paid GEO network on three Chinese UGC platforms (Bilibili, Baijiahao, 360kuai). A vendor publishes promotional articles through accounts it controls.
- **Scale.** 1,985 analyzed accounts and 466,357 inferred placements. The crawl accepted 3,755 network accounts; counts are lower bounds. Single-source claims from this paper.
- **Exposure.** 4.5% to 20% of retrievable cited pages come from the network across nine engines. Clients are named in 52% of answers, against 68% for category leaders.
- **Defense.** Content-level checks fail against coordinated placement. Account-level and platform-level signals are necessary.
- **New concept page** `concepts/geo-paid-placement-networks.md` — the supply side of GEO and the defense implications.
- Backlinks: `concepts/generative-engine-optimization.md`, `concepts/competitive-geo-citation-factors.md`, `concepts/ai-citation-sourcing-geo.md`, `concepts/evidence-ecosystem-geo.md`, `concepts/geo-visibility-measurement.md`, `concepts/citation-building.md`. Index rows added.
- Routing: wiki; brief candidate (GEO supply-side threat model and defense).

## [2026-11-22] ingest | Security of Deep Research Agents: Attack Surface, Defenses, Benchmarks, and Agenda Seeding

- `sources/arxiv-security-deep-research-agents-attack-surface-2611.20045.md` — **new**. Surveys 34 primary studies across retrieval, planning, evidence integration, and report generation. Only 26.5% address planning, and none test end-to-end poisoning on commercial products.
- **Agenda seeding.** The attacker adds a fictitious evaluation metric and writes no instructions. Across 3,520 sandboxed runs, it makes the target the top pick in 16% to 28% of reports. GEO and prompt injection are near-ineffective in this setting.
- **Prior evidence.** The paper cites WARP: about 13 rewritten words on one UGC page get retrieved in 57% to 76% of runs and cited in 38% to 51% of reports.
- **Partial SEO relevance.** The paper names GEO in its threat model. It shows that content placement changes agent reports, and that defensive work must cover the whole pipeline.
- Backlinks: `concepts/generative-engine-optimization.md`, `concepts/geo-paid-placement-networks.md`, `concepts/evidence-ecosystem-geo.md`, `concepts/ai-citation-sourcing-geo.md`. Index row added.
- Routing: wiki-only; no distribution (security-primary, partial GEO).

## [2026-11-22] ingest | SparkToro: We Analyzed 118,00 ChatGPT Prompts from 12,000+ Users

- `sources/newsletter-rss-sparktoro-2026-11-17-we-analyzed-11800-chatgpt-prompts-from-12000-use.md` — **new**. The RSS body truncates; numbers come from the full page, fetched 2026-11-22.
- **Dataset.** 118,163 prompts from 41,961 conversations, 1 January to 29 October 2026, from 12,321 panel users. 9,675 panelists were weighted to the US Census.
- **Marketing-relevant numbers.** 12.1% of responses mention a brand; only 6.9% of prompts are brand purchase research, against 15%+ on Google. Fishkin estimates Google gets purchase-journey queries at 16 times the ChatGPT rate.
- **Caveats.** API use is excluded (estimated 50% to 75% of usage). The panel skews younger, female, lower-income, and mobile.
- **New concept page** `concepts/ai-assistant-usage-buyer-journey-share.md` — the share, its limits, and the local-strategy inference. `[TENTATIVE]`.
- Backlinks: `concepts/conversational-capture-geo.md`, `concepts/geo-visibility-measurement.md`, `concepts/generative-engine-optimization.md`, `concepts/competitive-geo-citation-factors.md`. Index rows added.
- Routing: wiki; brief candidate (AI visibility prioritisation numbers).

## [2026-11-22] ingest | Sterling Sky: Optimization of Title Tags for CTR

- `sources/newsletter-rss-sterling-sky-2026-11-15-optimization-of-title-tags-for-ctr.md` — **new**. The RSS body truncates; test results come from the full page, fetched 2026-11-22.
- **Three tests.** Title rewrites lifted clicks by 65%, 63%, and 400% on pages that already ranked but got few clicks. Single-site results from one agency.
- **Failure modes.** Removing the main keyword lost clicks. A title/H1 mismatch hurt until the H1 aligned with the title start. Sometimes the title is not the cause, and a change should revert.
- **Method.** Find candidates in Search Console by good position and low CTR. Keep the top keyword, match intent, lead with benefit, align the H1, always test.
- **New concept page** `concepts/title-tag-ctr-optimization.md` — the method and its limits.
- Backlinks: `concepts/content-strategy-local.md`, `concepts/local-seo-foundations.md`, `concepts/on-page-seo-local.md`, `concepts/google-business-profile.md`. Index rows added.
- Routing: wiki; brief candidate (local-SEO quick win).

## [2026-11-22] ingest | Do We Still Need Fine-Tuned Classifiers? Swapping Typed Decision Models

- `sources/arxiv-fine-tuned-classifiers-typed-decision-models-2611.20191.md` — **new**. Swaps the predictors of 24 ACL-venue papers for a Typed Decision Model across 46 test sets.
- **Results.** Zero-shot replaced the paper's predictor on 12 of 46 sets. With 500 labels and prompt optimization, the method closed a median 72% of the gap. LoRA fine-tuning closed 97%.
- **No SEO link.** NLP classification. Record-only.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | JointQ: Joint Scale-and-Integer Quantization for Large Language Models

- `sources/arxiv-jointq-joint-scale-integer-quantization-2611.20384.md` — **new**. Refines GPTQ by solving integer assignment and group scales together; drop-in format.
- **Results.** Better six-task average accuracy than GPTQ in 14 of 16 comparisons and better perplexity in 12 of 16. Largest gains in low-bit settings.
- **No SEO link.** Model compression. Record-only.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | ForecastGym: A Live, Controlled, and Replayable Benchmark for Forecasting Agents

- `sources/arxiv-forecastgym-live-replayable-benchmark-forecasting-agents-2611.23045.md` — **new**. Records search-API evidence every two days and replays it offline for prediction-market questions. 150 questions, 614 evidence states, 131k results.
- **Findings.** Reruns after settlement reveal outcomes for up to 92% of questions. All tested LLMs trail the market. Switching the search API changes Brier score by up to 0.043, more than the spread across models.
- **No SEO link.** Forecasting evaluation. Record-only.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | MoE–LoRA Methods for Multilingual Adaptation

- `sources/arxiv-moe-lora-multilingual-adaptation-2611.23158.md` — **new**. Compares eight LoRA methods over 200+ languages and 9,000+ settings.
- **Findings.** Reduced-scale search does not predict large-scale ranking. LoRA improves translation fit, consistently degrades reading comprehension, and helps low-resource languages most. The authors call LoRA a targeted tool.
- **No SEO link.** Multilingual model adaptation. Record-only.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Meta-RTL: Evolving Agent Harnesses for RTL Optimization

- `sources/arxiv-meta-rtl-evolving-agent-harnesses-2611.25891.md` — **new**. Evolves an agent harness for register-transfer-level chip design optimization from EDA feedback.
- **Results.** Cuts aggregate timing violations by 7.8%/11.0% on 20 designs. Transfers to 10 unseen designs with 20.5%/14.0% cuts and 12.6% less synthesized area.
- **No SEO link.** "RTL" means hardware design here, not right-to-left text. Record-only.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | ForeSeek: Foresight-Driven Reasoning for Long-Form Video Understanding

- `sources/arxiv-foreseek-foresight-driven-long-video-2611.26024.md` — **new**. A video agent forms expectations over unseen time regions and checks them, instead of reacting to local saliency.
- **Results.** Matches or beats the strongest search-based agent on five benchmarks while looking at 2.5 to 4.4 times fewer frames.
- **No SEO link.** Long-form video reasoning. Record-only.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | Sterling Sky: GBP video verification, 9 steps

- `sources/newsletter-rss-sterling-sky-2026-11-22-google-business-profile-verification-9-easy-step.md` — **new**. On-topic local SEO. Video rules, nine shots grouped by location / operations / affiliation, after-upload checks, ten failure causes.
- **Capture note.** The RSS body was empty. The full page was fetched on 2026-11-25. Numbers come from that page.
- **One correction.** The article says video is "the only method", then lists five other methods. The page flags this.
- **New concept page** `concepts/gbp-video-verification.md` — the check, the shots, and the fix path.
- Backlinks: `entities/platforms/google-business-profile.md`, `concepts/google-business-profile.md`, `concepts/local-seo-foundations.md`, `concepts/local-pack-rankings.md`, `concepts/citation-building.md`. Index rows added.
- Routing: wiki; brief candidate (onboarding checklist for a new listing).

## [2026-11-25] ingest | Sterling Sky: the dangers of thin and scaled AI content

- `sources/newsletter-rss-sterling-sky-2026-11-22-the-dangers-of-thin-and-scaled-ai-content.md` — **new**. On-topic. Sitewide loss risk from scaled thin AI pages. Two law-firm case patterns. No counts: the charts are images.
- **The test it gives.** Topical fit: would this audience expect this content from this site?
- **Method point.** Judge an update by organic position trends, not tool-estimated traffic.
- **New concept page** `concepts/scaled-thin-ai-content-risk.md` — the stop rule for a content plan.
- Backlinks: `concepts/content-strategy-local.md`, `concepts/on-page-seo-local.md`, `concepts/generative-engine-optimization.md`, `concepts/local-seo-foundations.md`. Index rows added.
- Routing: wiki; brief candidate (content stop rule).

## [2026-11-25] ingest | SparkToro: Share of Influence

- `sources/newsletter-rss-sparktoro-2026-11-24-new-feature-share-of-influence-lets-you-calculat.md` — **new**. New metric. Ranks channels by contribution to a buyer journey, across Awareness / Interest / Consideration / Conversion.
- **What is defined.** Weight is comparative against average web users in the same country. Journey length in touchpoints: candy bars 2–3, wine fridge 4–7, enterprise B2B 15–20.
- **What is not defined.** No unit, no percent definition, no panel size, no formula. All values are modelled.
- **New concept page** `concepts/share-of-influence-channel-measurement.md` — four reading rules. Never call the weights percentages.
- **New entity page** `entities/tools/sparktoro.md`.
- Backlinks: `concepts/ai-assistant-usage-buyer-journey-share.md`, `concepts/search-query-data-supply.md`. Index rows added.
- Routing: wiki; no distribution. Not a GEO or local-pack metric.

## [2026-11-25] ingest | SparkToro: The Best Damn Fashion Gift Guide 2026

- `sources/newsletter-rss-sparktoro-2026-11-25-the-best-damn-fashion-gift-guide-2026.md` — **new**. **No SEO content.** An editorial fashion gift list with six contributors.
- **What is there.** Page furniture only: product CTA, book promo, "curation cannot be bought" note, JSON-LD. No method.
- Backlinks: `entities/tools/sparktoro.md`, `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | LARF: learning-aligned reasoning for search relevance

- `sources/arxiv-larf-learning-aligned-reasoning-search-relevance-2611.32125.md` — **new**. Tencent Yuanbao search-relevance model. Three stages: cold-start SFT, discriminative GRPO with a margin loss, distillation into a dual-head student.
- **Results.** +5.78 pp six-class accuracy, +5.05 NDCG, −82.9% latency (LARF-8B). ~300K train, 16K test.
- **Relevance: thin.** One real link: AI-native search ranks in ordinal relevance grades and trains to separate near-ties. Not actionable for a business.
- Backlinks: `concepts/retrieval-vs-citation-visibility-geo.md`, `concepts/generative-engine-optimization.md`, `concepts/scaled-thin-ai-content-risk.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | CAPTA: identifying the LLM behind an AI agent

- `sources/arxiv-capta-identifying-llms-behind-ai-agents-2611.32686.md` — **new**. Tsinghua security paper. Replaces CAPTCHA with multiple-choice probes that separate models by option preference.
- **Results.** 99.0% mean accuracy with 10 probes across 25 LLMs; 99.7% across 28 agent–model combinations with 30 answers.
- **Relevance: indirect.** A server can label AI-agent traffic by backend model. The paper also names AI-targeted cloaking, which corrupts citation audits.
- **New concept page** `concepts/ai-agent-traffic-identification.md` — measurement use allowed; cloaking not. `[OPEN QUESTION 2026-11-25]` on any site-side test.
- Backlinks: `concepts/generative-engine-optimization.md`, `concepts/agent-ready-website-local-bm.md`, `concepts/retrieval-vs-citation-visibility-geo.md`. Index rows added.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | FOL-Proof: verifying LLM text-to-logic translations

- `sources/arxiv-fol-proof-verifying-llm-text-to-logic-2611.33078.md` — **new**. Uses a linguistic parse plus an SMT solver to check LLM formulas for logical equivalence. Abstains rather than falsely rejects.
- **No SEO link.** Formal methods. Record-only.
- Backlink: `concepts/corpus-overflow-out-of-scope.md`. Index row added.
- Routing: wiki-only; no distribution.

## [2026-11-26] ingest | Sterling Sky: how to change business hours on Google

- `sources/newsletter-rss-sterling-sky-2026-11-24-how-to-change-business-hours-on-google-a-step-by.md` — **new**. On-topic GBP. RSS body truncated; full page fetched 2026-11-26.
- **Edit path.** Edit Profile → Info → Business hours → pencil icon → dropdowns → Save. Breaks use the plus sign.
- **Four hour layers.** Main, category, extra, and special. Only main hours set the open/closed label, and only main hours change rankings `[TENTATIVE]`.
- **Three opening modes.** Open with main hours, open with no main hours (not 24/7), 24 hours.
- **Risk.** Google can show "hours may be incorrect"; an approved user edit can leave wrong hours live.
- **New concept page** `concepts/gbp-business-hours.md`.
- Backlinks: `concepts/google-business-profile.md`, `entities/platforms/google-business-profile.md`, `concepts/local-pack-rankings.md`. Index rows added.
- Routing: wiki; brief candidate (hours hygiene checklist).

## [2026-11-26] ingest | Sterling Sky: how to report a business for fake Google reviews

- `sources/newsletter-rss-sterling-sky-2026-11-24-how-to-report-a-business-for-fake-google-reviews.md` — **new**. On-topic. RSS body truncated; full page fetched 2026-11-26.
- **Six banned practices.** Bought/sold, incentivized, fake experiences, many accounts, competitor attacks, review gating.
- **Report flow.** Maps → three-dot menu → report → pick reason → submit. Log evidence first.
- **Channel rule.** The "Business Redressal Complaint Form" does not cover reviews. Use the Maps flow or the "Google Reviews Management Tool".
- **Outcomes.** Removal, review jail, rating drop, "Suspected Fake Reviews" label. No timelines given. One tracked case shows removals in waves.
- **New concept page** `concepts/google-review-reporting.md`.
- Backlinks: `concepts/reviews-reputation-management.md`, `entities/platforms/google-business-profile.md`, `concepts/google-business-profile.md`. Index rows added.
- Routing: wiki; brief candidate (fake-review report checklist).

## [2026-11-26] ingest | Three late arXiv arrivals — none is SEO work

- `sources/arxiv-onequery-multilingual-ecommerce-query-2611.33653.md` — **new**. Marketplace query understanding at Alibaba. Weak fit: product catalogue, not a citation graph. Marked on the page.
- `sources/arxiv-patternminer-automated-math-discovery-2611.33966.md` — **new**. Mathematical discovery. No SEO link. Deliberate orphan.
- `sources/arxiv-zerohero-small-language-agents-2611.34635.md` — **new**. Sub-50M-parameter agents distilled from a large expert, then PPO post-trained. Not SEO; relevant to `/route` and the agent-toolkit lanes.
- Backlinks: `concepts/search-query-data-supply.md`, `concepts/process-verified-agentic-search-geo.md`. Index section added.
- Routing: wiki-only for OneQuery and PatternMiner. ZeroHero → agent-toolkit as a cost argument for narrow lanes.

## [2026-11-29] ingest | Sterling Sky: how to change a Google Business Profile cover photo

- `sources/newsletter-rss-sterling-sky-2026-11-25-how-to-change-a-google-business-profile-cover-ph.md` — **new**. On-topic GBP. RSS body was **empty** (title, date, URL only); the published page was fetched 2026-11-29 to get the content.
- **Change path.** Open the Business Profile → click the current Cover photo or Logo → choose a photo. The article gives no save or confirm step.
- **Image spec.** 1332 x 750 px (credited in a comment to Ben Fisher), must survive a square crop, subject in the top half, exterior close-up. No stated file format or size limit.
- **Display, not ranking.** The photo can show in the 3-pack. Google may swap in a recent upload or skip a logo or pixelated image. The article claims only that the tips "increase the chances" of display; it makes **no ranking claim**. Evidence is examples (tire query, mosquito photo, Roberts RV resort), no controlled test. `[TENTATIVE]`.
- **New concept page** `concepts/gbp-cover-photo.md`.
- Backlinks: `concepts/google-business-profile.md`, `entities/platforms/google-business-profile.md`, `concepts/local-pack-rankings.md`. Index rows added.
- Routing: wiki-only; brief candidate (photo spec + display caveat).

## [2026-12-03] ingest | Jev reranking reproducibility — pointwise decisions beat listwise over long tails

- `sources/arxiv-jev-reranking-reproducibility-study-2611.37664.md` — **new**. Reproducibility benchmark of the Jev decision model against neural and generative rerankers on 14 datasets (TREC DL, BEIR, BRIGHT).
- **Three paradigms mapped to Jev modes.** Noul = pointwise binary. Score = pointwise graded. Choice = listwise selection.
- **Headline.** Score matches or beats GPT-4o-mini on many datasets, at up to 28x speed and about 80% less cost. `[TENTATIVE]` — single paper, academic test sets.
- **Failure case.** Choice fails badly on long-tail passage sets for both Jev and generative models. The authors tie it to lost-in-the-middle and context limits.
- **Honest scope note.** The link is retrieval-stage only. It says nothing about AI Overviews, citations, or business visibility. The page states this.
- **Name collision recorded.** Jev here is a TypeSafe AI decision model. It is not OpenJev (the recommender paper) and not the workspace `jev` verification tool.
- Backlinks: `concepts/retrieval-vs-citation-visibility-geo.md` (bidirectional). Index row added.
- Routing: wiki-only; no distribution — thin retrieval-stage evidence, no operator tactic.

## [2026-12-03] ingest | HPD — hierarchy-preserving diffusion for generative recommendation

- `sources/arxiv-hpd-hierarchy-preserving-diffusion-generative-recommendation-2611.37093.md` — **new**. Meta + UIUC. Masked discrete diffusion for next-item recommendation with hierarchical semantic IDs.
- **Core idea.** Full attention across items, prefix-preserving masking within one SID. Catalog-constrained beam search decodes coarse to fine.
- **Reported.** HPD beats its matched autoregressive model at every cutoff. Best or tied-best in all 18 metric–domain combinations for the 8B LLaDA pair. `[TENTATIVE]`.
- **Why out of scope.** Ranks catalog items for one user from that user's history. It does not rank pages for a query.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-03] ingest | Antenna design at a turning point — agents that choose their tools

- `sources/arxiv-antenna-design-ai-agents-choose-tools-2611.37276.md` — **new**. IEEE Antennas and Propagation Magazine, Industry Activities. University of Innsbruck.
- **Core idea.** A general-purpose coding agent should choose among specialised tools over MCP, as an engineer does. The authors use Hertzon, built on the EMerge finite-element solver.
- **Reported.** A 2.45 GHz patch uses the dedicated designer. Own variants took 23–74 solves per change, against about 800 full-wave simulations for a fixed tree-search plus Bayesian baseline. `[TENTATIVE]`.
- **Why out of scope.** Antenna geometry and simulation. The MCP lesson is agent tooling, not search.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-03] ingest | FlashEvolve — is evolution worth its tokens?

- `sources/arxiv-flashevolve-token-fair-llm-program-search-2611.40326.md` — **new**. Rutgers and co-authors. Compares token budgets for LLM program search on ALE-Bench, CO-Bench, and ten contests.
- **Core idea.** Charge every call to one ledger. Archive-based evolution raises the price of each tested program. A short refinement loop wins per token.
- **Reported.** At 600k tokens, FlashEvolve is +140 points over a ported ShinkaEvolve and +116 over best-of-N. `[TENTATIVE]`.
- **Why out of scope.** Code-optimization benchmark search. "Search" here is program search, not web search.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-03] ingest | Jev-GR — semantic-ID prediction for generative recommendation

- `sources/arxiv-jev-gr-autoregressive-semantic-id-prediction-2611.41084.md` — **new**. Tianjin and Hohai. Autoregressive SID prediction with a Qwen backbone and an OpenJev-initialized adapter.
- **Core idea.** Rank only the legal continuations at each SID fork. A depth-specific projection scores children from one shared prefix state. Beam search ranks items by path log probability.
- **Reported.** Recall@20 of 0.0893 and 0.0453 against 0.0721 and 0.0349 for the strongest baseline. `[TENTATIVE]`.
- **Why out of scope.** Product recommender on Amazon 5-core. It does not rank pages for a query.
- **Name collision recorded.** "Jev" here is OpenJev, a decision model used as an initialization. It is not the TypeSafe AI reranker and not the workspace `jev` verification tool.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row); `sources/arxiv-jev-reranking-reproducibility-study-2611.37664.md` (bidirectional). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-03] ingest | In search of machine normativity — norms in LLM collectives

- `sources/arxiv-machine-normativity-llm-collectives-2611.41836.md` — **new**. University of Hertfordshire. A cognition-agnostic, behavioural definition of norms for AI and human–AI collectives.
- **Core idea.** A group-level regularity is a norm if it is socially maintained. Three measurable properties: information flow, a stake, the means to affect it. A multiple-equilibria criterion captures arbitrariness.
- **Method.** Three tests for any multi-agent system, applied to two LLM case studies. A two-step approach: detect the regularity, then study the mechanism.
- **Why out of scope.** Social norms and AI alignment. Recommendation algorithms appear only as a motivating example, not a result.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | An approach to the external auditing of query fan-out

- `sources/arxiv-query-fanout-external-audit-2612.03698.md` — **new**. Kizzy Terra and Diogo Cortiz (PUC-SP). A 36-page technical report from a doctoral study.
- **Core idea.** Before an LLM with web search answers, it writes its own queries. The paper calls this query fan-out and calls the rewrites derived queries. It audits the step from outside, through public APIs.
- **Design.** Four systems (GPT-5.6 Luna, Claude Sonnet 5.5, Gemini 3.6 Flash, DeepSeek V4 Flash), 12 Brazilian topics, PT and EN prompts, BR and US origin, five identical runs. 960 API calls, US$22.61, no provider agreement.
- **Reported.** 9% of derived queries match the literal prompt, 0% in OpenAI. 13% reappear verbatim in an identical run. The search decision flips in 18 of 192 combinations. Google cites YouTube for 11% of sources; DeepSeek cites Chinese state media for about 10%. The four APIs expose 3 to 9 of 13 process dimensions. `[TENTATIVE]` on the cross-provider figures.
- **SEO link.** Strong. It is direct GEO evidence for the step before retrieval.
- **New page.** `concepts/query-fanout-audit-geo.md`.
- Backlinks: `concepts/retrieval-vs-citation-visibility-geo.md`, `concepts/geo-visibility-measurement.md`, `concepts/multilingual-geo-audit.md`, `concepts/search-query-data-supply.md`, `concepts/generative-engine-optimization.md` (all bidirectional). Index rows added.
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | REAL — rubric- and evidence-driven relevance labelling

- `sources/arxiv-real-rubric-evidence-agentic-labelling-2612.03806.md` — **new**. Harbin Institute of Technology and Kuaishou.
- **Core idea.** Model the whole annotation workflow, not one stage. Separate query analysis from item analysis. Apply a versioned rubric. Review only the low-confidence cases. Change the rubric only through validation.
- **Reported.** 75.4% agreement with human grades on the industrial KVAS set, against 65.8% for the strongest baseline. Largest gain +10.7 points on MSRD. An A/B test on Kuaishou search ads reports +1.11% revenue and 3 points fewer top-8 bad cases. `[TENTATIVE]`.
- **SEO link.** Thin. It is search-ad relevance grading, not organic ranking or AI visibility. The steal is the grading structure.
- **New page.** `concepts/rubric-evidence-grading.md`, marked `[TENTATIVE]`.
- Backlinks: `concepts/passage-evidence-screening-geo.md`, `concepts/competitive-geo-citation-factors.md` (bidirectional). Index rows added.
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | Agentic program search for primordial black hole models

- `sources/arxiv-agentic-program-search-pbh-inflation-2612.03968.md` — **new**. University of Chinese Academy of Sciences.
- **Core idea.** Use AgenticEvolve, an LLM-driven evolutionary program search, to build single-field inflation potentials. Each island runs a persistent agent session. The agents call a numerical solver between evaluations.
- **Reported.** Dozens of potentials yield asteroid-mass PBH dark matter under Planck and ACT DR6 constraints. `[TENTATIVE]`.
- **Why out of scope.** Theoretical cosmology. "Search" here is program search, not web search.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | SpikeRSI — recursive self-improvement for spiking network design

- `sources/arxiv-spikersi-recursive-self-improvement-2612.05516.md` — **new**. National University of Singapore.
- **Core idea.** Two loops. The inner loop improves the spiking model from spike-level evidence. The outer loop improves the search procedure itself.
- **Reported.** With 100 trained candidates, it beats EoH, FunSearch, and OpenArchEvo on four datasets. Hard SynOps cap: +6.5 to 19.7 points accuracy. Soft trade-off: 6% to 13% of the initial SynOps. `[TENTATIVE]`.
- **Why out of scope.** Neural architecture search for neuromorphic models. No web-search link.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | Bi-SSD — bi-grained self-speculative decoding

- `sources/arxiv-bi-ssd-self-speculative-decoding-2612.05672.md` — **new**. Nanjing University of Science and Technology and Northeastern University.
- **Core idea.** Search for draft subnets inside the unchanged target model at two grains: blocks and MLP channels. Route each step with a probe-aware policy. Verify against the full model, so the output distribution is unchanged.
- **Method.** No extra training and no separate draft model.
- **Why out of scope.** LLM decoding throughput. The only adjacent interest is inference cost.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | StageGate-RSI — gated self-improvement for vulnerability agents

- `sources/arxiv-stagegate-rsi-vulnerability-discovery-2612.06134.md` — **new**. Google.
- **Core idea.** Build a recursive self-improvement loop for agents that find code vulnerabilities. Remove benchmark leakage with two paired benchmarks. Split hypothesis generation from verification. Gate every rubric or policy change with a pre-registered statistical test.
- **Reported.** Pre-fix recall 74.84–76.96% against post-fix specificity 39.22–43.12%. Stage-1 topic shift explains 56.9% of post-fix false positives. Pre-fix hypothesis forcing lifts post-fix specificity by +32.36 points. Confirmed L0 search gain +2.26 points. `[TENTATIVE]`.
- **Why out of scope.** Security evaluation on source code. Primary home is `cybersecurity-wiki`; secondary note for `ccc-wiki`. This session did not route it, because the task bounds the ingest to `wiki/seo/`.
- Backlinks: `concepts/corpus-overflow-out-of-scope.md` (bidirectional, with a contents row). Index row added.
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | eval v10.15 — seo-skills/seo-audit-skill (SEOmator, Integrate)

- **Integrate.** `@seomator/seo-audit` v8.0.1, released 19 Nov 2026. TypeScript on Node.js 20.18.1 or later. One local SQLite database at `~/.seomator/audits.db`.
- **Claimed scope.** 398 audit rules across 20 categories: core SEO, CWV through local Chrome/Chromium/Edge with Playwright, security headers, JSON-LD schema, JS rendering, mobile-first parity, accessibility, AI readiness.
- **Five interfaces, one of them allowed.** CLI, Electron app, local dashboard on `127.0.0.1:7360`, Claude Code skill, and MCP server. The evaluation says use the stateless CLI only. Do not add the MCP server or the skill globally. Harness verdict NONE.
- **Differentiators recorded.** Deterministic exit codes (0 pass, 1 gate failed, 2 error). `seomator compare` deploy diffing. Page-score caps (noindex 20, empty page 30, under 20 words 49) with a `--staging` waiver that produces launch checklists. Weight-0 honest unmeasured reporting. SSRF protection that refuses private hosts unless `--allow-private`. Prompt-injection warnings on scraped strings. `--format llm` XML claimed 50–70 percent smaller than JSON.
- **Gap beaten.** seo-pulse collects GSC/Bing/PSI/Cloudflare/IndexNow telemetry but has no deterministic local on-page, rendered-DOM, mobile-parity, or JSON-LD crawler with deploy diffing. Atlas101 has build-time Zod depth gates but no post-build rendered technical SEO gate.
- **Phase-0 has not run.** The MIT licence, the 398-rule count, and the `--format llm` reduction are claimed by the evaluation and unverified against the repository. `[NEEDS VERIFICATION 2026-12-06]`
- **Version discrepancy.** The GitHub short description still says "332 audit rules". The v8.0.1 README, `SKILL.md`, and `AGENTS.md` say 398.
- Files created: `sources/eval-v1015-url-15-seomator-seo-audit.md`. Updated `concepts/on-page-seo-local.md` and `concepts/schema-markup-local.md` with backlinks.
- Routing: seo-pulse and flavororigins project rollups. Use the pinned CLI as a read-only subprocess; treat scraped page text as untrusted data.

## [2026-12-06] move | StageGate-RSI routed to its cybersec home

- `arxiv-stagegate-rsi-vulnerability-discovery-2612.06134.md` was filed here on 2026-12-06 as SEO overflow. It now lives in `@cybersecurity-wiki/sources/arxiv-stagegate-rsi-vulnerability-discovery-2612.06134.md`.
- The seo page is reduced to a pointer so inbound links from this index and from other seo pages still resolve. It makes no SEO claim.
- Cross-link is bidirectional: the cybersec page lists the seo pointer as related.

## [2026-12-06] ingest | eval v10.15 GitHub batch — wespreadjam/openaeo

- **Extract.** MIT claimed (Phase-0 not run). Zero-dependency Python 3 standard-library AEO/GEO audit framework: `site_check.py`, scoring scripts, `test_scripts.py`, a 10-step `SKILL.md`, and a `knowledge/` library of guides, 8 playbooks, and case studies from about 40 audits. 898 stars per the GitHub org page.
- **What to extract.** A read-only weekly seo-pulse SQLite collector across flavororigins.com, youratto.com, guruwatcher.com, and outlierweekly.com, emitting human-gated Markdown action tickets. Two parts: the technical crawlability checks (robots.txt and Cloudflare AI-bot blocks, JS-only text rendering, `llms.txt`, schema/canonical/noindex, sitemaps) and the structured AEO JSON scoring schema (mentions, citations, recommendations, rank, share of voice).
- **What to strip.** The Jam SaaS upsell, the ad footer, the manual paste pack, and the manual single-pass Claude Code plugin wrapper. The evaluation is explicit that the vendor's commercial layer is not part of the extraction. Harness verdict NONE.
- **Gap beaten.** seo-pulse collects GSC/Bing/PSI/Cloudflare/IndexNow telemetry but has no deterministic AEO/GEO crawler and no structured AEO scoring schema.
- **Phase-0 has not run.** The MIT claim, the stdlib-only claim, and the AEO scoring schema details are `[NEEDS VERIFICATION 2026-12-06]`. The user-agent/rate-limit and zero-mutation proof is `[OPEN QUESTION 2026-12-06]`. The repository is young (created 29 Nov 2026, 3 contributors, no tagged releases) and is Jam lead-gen.
- Files created: `sources/eval-gh-v1015-url-18-openaeo.md`. Updated `concepts/generative-engine-optimization.md` and `concepts/geo-visibility-measurement.md` with backlinks.
- Routing: seo-pulse upgrade queue (stage into `seo-pulse/briefs/seo-pulse-upgrade-queue.md`). Read-only and human-gated; no auto-mutation.

## [2026-12-08] ingest | Archaeo-NER-Greek — entity extraction in Greek archaeological texts

- Created `sources/arxiv-archaeo-ner-greek-2612.07830.md`. Seventeen pages. Alexandropoulou and Prokopidis.
- Created `concepts/glam-collection-metadata-and-search.md` — the hub for collection record quality; two text layers, extraction and query text.
- Dataset: 1,464 sentences, 5,126 entities, 99 publications, eight categories (ARTEFACT, CONTEXT, PERIOD and others), double annotation of 195 sentences at 0.89 micro-F1.
- Results: SpanMarker 0.78 and GLiNER2 0.77 micro-F1; GreekBERT and LoRA-Qwen 3 8B in the 0.75 range; eight prompted open-weight LLMs at or below 0.66.
- **Judgement:** adjacent, not SEO. The shared mechanism is typed attribute extraction under term variation. There is no crawler, index or ranking. Use it as precedent for a supervised tagger over a prompt chain on a narrow vocabulary. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-08] ingest | Refining noisy textual modifiers for cultural heritage composed image retrieval

- Created `sources/arxiv-refining-noisy-textual-modifiers-cir-2612.11049.md`. Twenty pages. Xu and Leiva, University of Luxembourg.
- Updated `concepts/glam-collection-metadata-and-search.md` — query-text layer, with the corpus and limits.
- Method: a multimodal LLM compares each reference image with up to three true targets, writes the smallest clear shared change, then reviews outliers. The dataset is EUFCC-CIR, whose template modifiers are often false of the images.
- Results: rewritten modifiers alone give the best retrieval on in-distribution and out-of-distribution splits across three runs; seven simulated typing corruptions change scores little. Code and data at `RefinedGLAM4CIR`.
- **Judgement:** adjacent, marginal. The transferable claim is that text quality governs image retrieval and a bad record is a ground-truth defect. Gallery search only; no SERP, no click data, no crawl. Do not cite as a ranking finding. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-08] ingest | AgentEOS-Bench — LLM agents for multi-satellite Earth observation scheduling

- Created `sources/arxiv-agenteos-bench-satellite-scheduling-2612.07180.md`. Twenty-two pages. Yan, Sun, Zhang and Wang.
- Result: the best agent holds the top mean reward across six problem scales using one to four formal evaluations per scale, about 0.54 hours per scale; more than ten times fewer evaluations than an evolutionary baseline.
- **Judgement:** no SEO link. The topic is satellite scheduling and automated algorithm design. The file arrived in the SEO batch by filename. The only general item is the evaluator-feedback code loop, which belongs to agent-harness work. Record only. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-08] ingest | Evolutionary in-context learning for tabular classification

- Created `sources/arxiv-evolutionary-in-context-learning-classification-2612.07400.md`. Twenty-seven pages. Peñasco and Jiménez, University of Murcia.
- Method: a hybrid genome holds a text instruction plus a binary mask over labelled demonstrations; LLM-driven operators mutate the text, binary operators mutate the subset; fitness caching and batch classification control cost.
- Results: competitive with seven conventional classifiers in some settings and inferior in others, under nested cross-validation. The authors call it a first step.
- **Judgement:** no SEO link. Tabular classification has no crawl, index or rank surface. Record only. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-08] ingest | Evaluation fidelity in LLM-driven heuristic design (OISA)

- Created `sources/arxiv-structural-fitness-oisa-lhd-2612.11134.md`. Twenty-five pages. Hu, Tong, Yuan and Zhang, CityU and Huawei Noah's Ark Lab.
- Finding: untuned default parameters distort candidate scores and invert rankings, so the search chases the wrong structure. Online Instance Space Analysis keeps a representative coreset and makes in-the-loop parameter tuning affordable.
- Results: final heuristic quality holds across three LHD methods and three tasks; evaluation cost falls up to 45.6%. Code at `QingL2000/OISA`.
- **Judgement:** no SEO link. The topic is optimization-algorithm design. The general lesson — tune before you rank — is about comparison design, not search. Record only. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-08] ingest | Latent depth recursion across the post-training pipeline of multimodal LLMs

- Created `sources/arxiv-latent-depth-recursion-mllm-2612.11435.md`. Thirty-three pages. Kim, Sakalyan, Schwinn, Bouniot and Akata.
- Finding: the recursion budget is large in pretrained models and shrinks during continual pretraining, SFT and RL, because post-training internalizes part of the recursive structure.
- Numbers: across 21 checkpoints from 8 MLLM families, a per-instance oracle route gains +23.5 to +60.2 points over the default path; no fixed route gains more than +2.7. Proposed: recursion-aware post-training with one fixed route per category.
- **Judgement:** no SEO link. The paper covers model internals and training dynamics, not retrieval or ranking. Record only. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-08] ingest | eval 2026-12-08 URL 1 — agentfirsthq/agentic-seo-skills

- `sources/eval-2026-12-08-url-01-agentic-seo-skills.md` — **new**. Tier Pass, harness NONE.
- The evaluation could not reach the repository. **Correction:** it exists and is public. MIT, 1 star, created 2026-12-08, **0 KB**, Python.
- Pass stands. The reason is emptiness, not inaccessibility. An empty repository has nothing to extract.
- The evaluation's name confusion is noted: `agencia-conversion/agentic-seo-skills` is a different, populated plugin. Audit that project separately.
- Routing: wiki-only; no brief. Backlink added to `concepts/generative-engine-optimization.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 2 — AKzar1el/mcp-geo (Extract)

- `sources/eval-2026-12-08-url-02-mcp-geo.md` — **new**. Tier Extract, harness NONE.
- TypeScript MCP server measuring brand citations across seven AI surfaces, with a local runtime and a Cloudflare Workers plus D1 runtime.
- **Phase-0 passed.** MIT confirmed by the GitHub API. Dependencies are `@modelcontextprotocol/sdk` and `zod` only; no copyleft. The extraction is a clean-room port, so the no-TypeScript-in-seo-pulse rule holds.
- **Cost finding the evaluation missed.** `.dev.vars.example` requires six provider keys: OpenAI, Anthropic, Gemini, Perplexity, xAI, SerpAPI. The README warns of charges. Every refresh spends money at up to six providers, and no other seo-pulse collector does.
- Strip `.claude-plugin/` and `.cursor-plugin/` wrappers, the EUR 99 audit handoff, and the 12 MCP tool schemas.
- Comparison recorded on the page: URL 6 fits the Python stack better and computes an API cost ceiling. The inversion is logged, and the extraction-base choice stays open.
- Routing: seo-pulse upgrade queue. Paid, capped per run, read-only, human-gated.

## [2026-12-08] ingest | eval 2026-12-08 URL 3 — aijacob/citable

- `sources/eval-2026-12-08-url-03-citable.md` — **new**. Tier Pass, harness NONE.
- **Correction:** the repository exists and is public. MIT, 1 star, created 2026-12-08, **0 KB**, Python.
- Pass stands. The reason is emptiness, not inaccessibility. Re-check after the first commit.
- Routing: wiki-only; no brief. Backlink added to `concepts/generative-engine-optimization.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 4 — dipakjad1993/VANTAGE

- `sources/eval-2026-12-08-url-04-vantage.md` — **new**. Tier Pass, harness NONE.
- **Correction:** the repository exists and is public. NOASSERTION licence, 3 stars, created 2026-08-19, **10.3 MB**, Python.
- 10.3 MB of code voids the "inaccessible" finding. Pass now rests on two facts: NOASSERTION defaults to all rights reserved, and the purpose is unread.
- The evaluation routed this item to the CCC wiki. This ingest files it in the SEO wiki per the operator's assignment.
- Routing: wiki-only; no brief. Re-check the licence file before any read of the code.

## [2026-12-08] ingest | eval 2026-12-08 URL 5 — crawlwise-dev/crawlwise-dev

- `sources/eval-2026-12-08-url-05-crawlwise-dev.md` — **new**. Tier Context, harness NONE.
- The service `crawlwise.dev` is verified by three sources: AI-crawler access and JavaScript-rendering audit for public pages.
- The repository is still unverified. It was not in the 2026-12-08 correction pass.
- Atlas101 ships static Astro with Markdown twins, and seo-pulse collects Cloudflare edge telemetry, so the gap is closed.
- Routing: wiki-only; no brief. Backlink added to `concepts/ai-agent-traffic-identification.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 6 — errer441122/ai-visibility-audit-geo

- `sources/eval-2026-12-08-url-06-ai-visibility-audit-geo.md` — **new**. Tier Pass as the evaluation graded it; the page argues for a review.
- **Correction:** the repository exists and is public. MIT, 0 stars, created 2026-11-20, **1.8 MB**, Python.
- Code audit: pure Python standard library, zero third-party packages. Live robots.txt and `/llms.txt` audit. Server-log parser for **18 AI crawlers**. Multi-run GEO runner that computes an **upfront API cost ceiling** before execution.
- **The inversion:** the evaluation Extract'd the TypeScript tool and Pass'd the Python one. On language fit and cost control, the Pass'd repository is the better base. The comparison is recorded; the operator's Extract is not overruled.
- Routing: wiki-only; no brief. Input to the seo-pulse upgrade queue decision. Backlinks added to `concepts/geo-visibility-measurement.md` and `concepts/ai-agent-traffic-identification.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 7 — Sagbot-Apps/sagbot

- `sources/eval-2026-12-08-url-07-sagbot.md` — **new**. Tier Pass, harness NONE.
- **No licence at all.** The GitHub API licence field is empty and no licence file is detected. This defaults to all rights reserved.
- 0 stars, created 2026-10-28, 181 KB, no detected language.
- The "45 checks" and the "45/100 trust score" both come from a third-party directory. Tagged as third-party claims, not facts.
- Routing: wiki-only; no brief. Re-check only if a licence appears and traction grows.

## [2026-12-08] ingest | eval 2026-12-08 URL 13 — distribb.io

- `sources/eval-2026-12-08-url-13-distribb-io.md` — **new**. Tier Pass, hard ban, harness NONE.
- A web page, not a repository. Proprietary SaaS with automated AI article publishing and an automated backlink exchange.
- Three rules forbid it: the FlavorOrigins ad-free rule, the seo-pulse no-mutation rule, and the local-first zero-cloud-lock rule.
- A link scheme puts a domain-level penalty on high-trust domains. The expected revenue is negative.
- Routing: wiki-only; no brief. Named rejection. Backlink added to `concepts/geo-paid-placement-networks.md`.

## [2026-12-10] ingest | VideoFS — agentic long-form video understanding (arXiv 2612.12509)

- `sources/arxiv-2612-12509-videofs-agentic-video-file-system.md` — **new**. **Dead End for SEO.**
- The method materializes one video into a text workspace of time-named files. An agent searches it, reads a range, and reopens source frames for visual verification. It beats the strongest baseline by 8.4 points on LVBench.
- The retrieval target is one local video. There is no web index, no ranking function and no citation claim. The agent-searches-then-verifies pattern is already recorded in this wiki.
- No concept page and no entity page created. `related: []`.
- **Index** — 2026-12-10 section row.
- Routing: wiki-only; no distribution.

## [2026-12-10] ingest | LEAP — label-efficient evidence-augmented prompting (arXiv 2612.12709)

- `sources/arxiv-2612-12709-leap-label-efficient-evidence-prompting.md` — **new**. **Dead End for SEO.**
- Two-stage in-context classification: a query-label retriever recalls a compact candidate label set, then the model discriminates inside the reduced set with demonstrations and label cards. Seven datasets, 28 to 451 labels, eight LLMs, +1.79 to +3.52 points.
- The retriever scores query-label pairs, not query-document pairs. The output is a label, not a page or a citation. No search, rank or content surface.
- No concept page and no entity page created. `related: []`.
- **Index** — 2026-12-10 section row.
- Routing: wiki-only; no distribution.

## [2026-12-10] ingest | ReTrace — hallucination mitigation by trajectory search (arXiv 2612.13589)

- `sources/arxiv-2612-13589-retrace-hallucination-trajectory-search.md` — **new**. **Dead End for SEO.**
- The paper treats hallucination in diffusion language models as selective trajectory search. 15.04 percent of default errors stay latently reachable at depth 20. ReTrace uses late-stage evidence to guide early intervention in later runs. Accuracy on SimpleQA with Dream rises from 2.66 to 9.35 percent.
- The correction signal is internal to denoising. The method does not access external knowledge at inference. Only the word "hallucination" overlaps with the SEO wiki's factuality pages.
- No concept page and no entity page created. `related: []`.
- **Index** — 2026-12-10 section row.
- Routing: wiki-only; no distribution. Not citable for AI Overviews factuality.

## [2026-12-12] ingest | Sterling Sky — What you need to know about ChatGPT Business Profiles

- `sources/newsletter-rss-sterling-sky-2026-12-09-what-you-need-to-know-about-chatgpt-business-pro.md` — **new**. RSS capture is truncated after the first paragraph, so the page is short.
- What the visible text states: OpenAI launched **Businesses in ChatGPT** in beta on **2026-11-10**; the author calls it an early Google Business Profile analog; a business controls its details; basic analytics show how people find it, starting with website clicks.
- **Judgement:** thin and vendor-style. No ranking mechanics, no prompt guidance, no measurement method, no case data. The only actionable point is procedural: claim the profile and keep the facts identical to GBP.
- No evidence that the profile affects ChatGPT answers or citations. `[TENTATIVE]` and `[NEEDS VERIFICATION 2026-12-12]`. A full-page fetch is still open.
- Updated `concepts/canonical-business-facts-geo.md` — ChatGPT profile as a second owned fact surface. Updated `concepts/google-business-profile.md` — adjacent surface note. Backlinks added both ways.
- **Index** — 2026-12-12 section row.
- Not archived. No file moved.
- Routing: wiki-only. Small reference item. No brief.

## [2026-12-12] eval | File 1 seo-audit.zip — Watch, Gate #6 block

- `sources/eval-2026-12-12-file-01-seo-audit-zip.md` — **new**. Uploaded file 1 of the Cemini Multi-Wiki Batch Evaluation.
- 27-entry archive, 242,363 bytes compressed, 579,182 uncompressed. Manifest verified: `SKILL.md` 28,919 B, `LICENSE` 1,635 B, `crawl.py` 20,176 B, five other scripts, 15 reference files. The largest is `ai-readiness.md` at 54,747 B.
- **Gate #6 block.** The evaluation could not read the zip contents. `LICENSE`, the scripts, `data-recipes.md` and `how-to-fetch.md` stay unread, so paid API keys and third-party dependencies are unknown. Tier is capped at **Watch** with `BUDGET_DECISION_REQUIRED`.
- **Why Watch and not Pass.** Real overlap with the shipped collector: an on-page crawler (`crawl.py`), a false-positive matrix (`not-issues.md`), weighted scoring (`scoring.md`) and a GEO/AEO AI-readiness rubric (`ai-readiness.md`). These are the three gaps the shipped collector does not cover.
- **Unblock path.** The operator holds the inbox file. Unzip locally, read `seo-audit/LICENSE`, and grep the scripts and data recipes for API keys and third-party imports. Do not unzip in this session; do not move the file.
- Updated `concepts/generative-engine-optimization.md` with a backlink.
- **Index** — 2026-12-12 section row.
- Routing: seo-pulse lane, staged only. No brief, no inbox file moved, no skill installed.

## [2026-12-12] audit | seo-audit.zip promoted Watch → Extract on a clean-room basis

Read-only Gate #4 and Gate #6 audit of `seo-audit.zip`. Unzipped to a temporary directory, nothing executed, nothing installed, directory removed afterwards.

- **Gate #4 — FAIL.** `seo-audit/LICENSE` read verbatim: **CC BY-NC-SA 4.0** with an additional permission, Copyright 2026 Onsite. NonCommercial and ShareAlike are both excluded by the workspace allowlist. The additional permission allows client work and output ownership but forbids selling, licensing or republishing the skills themselves. Third-party: Geist and Geist Mono under SIL OFL 1.1. Upstream `jakezward/seo-audit-skill`, licence field "Other", **5 stars**, pushed 2026-12-11.
- **Gate #6 — PASS, with a drift note.** Zero paid providers, zero API keys, zero telemetry, zero prompt injection across `scripts/`, `data-recipes.md` and `how-to-fetch.md`. The only `TRACKING` string strips `utm_` and `gclid` — the opposite of telemetry. Four outbound hosts, all favicon or placeholder. **But `build_doc.py` carries `offer_href: onsite.so/#pricing` and `build_workbook.py` writes "Unlock all of these" rows into every generated workbook.** Same class as `jam_handoff.py`.
- **Not zero-dependency:** `openpyxl` in `build_workbook.py` and `fix_prompt.py`, `PIL` in `build_workbook.py` and `get_logo.py`, all inside `try` blocks. `crawl.py` is stdlib-only.
- **Substance confirmed:** 457 distinct check IDs, an anti-noise list citing Mueller, Illyes and Google's 2026 guidance, a severity model with scaling rules, and a dated per-surface AI-crawler control matrix.
- **Promoted to Extract, narrowly.** Facts are not copyrightable, so the directive-to-surface behaviour can be re-derived from vendor documentation. **The archive is permanently sealed for implementation** — no files, prose, check IDs or scoring tables. ShareAlike would otherwise pull this repository's licensing along with any lifted text.
- Three scoped additions staged in the seo-pulse queue as item 6: prevalence-based severity scaling, the AI-crawler directive-to-surface matrix for `aeo_collector.py`, and a compact non-issue suppression list anchored to Google Search Central.
- **Rejected:** the `openpyxl` and `PIL` report builders, `fix_prompt.py`, the onsite.so upsell, and any global `SKILL.md` install.

## [2026-12-13] ingest | Can coding agents build search engines? (arXiv 2612.16984)

- `sources/arxiv-2612-16984-can-coding-agents-build-search-engines.md` — **new**. **Dead End for SEO.**
- A benchmark of 47 tasks for coding agents that build and optimize search engines. Tasks cover pipelines, backbone training, multimodal search and RAG setup. Development runs on public validation data; scoring runs on private held-out queries.
- Best score is **52.7%** (Claude Fable 5.2 with Claude Code). All other configurations are below 50%; all open-weight models are below 30%.
- **Judgement:** information-retrieval engineering. It measures whether an agent can build a retrieval stack. It says nothing about ranking, crawling, citations or AI-answer selection. The word "search" is the only overlap. Do not stretch it into an SEO finding.
- No concept page created. `related:` points only to `concepts/corpus-overflow-out-of-scope.md`, which now carries a reason row.
- **Index** — 2026-12-13 section row.
- Routing: wiki-only; no distribution.

## [2026-12-13] ingest | LLM–human agreement in AES, TOEFL11 meta-analysis (arXiv 2612.17029)

- `sources/arxiv-2612-17029-llm-human-agreement-aes-toefl11-meta-analysis.md` — **new**. **Dead End for SEO.**
- A three-level meta-analysis of LLM versus human essay scores. 12 studies, 91 QWK estimates, 89 retained. Pooled QWK **.572** with large heterogeneity. Fine-tuning, adaptation and newer models raise agreement; chain-of-thought prompting lowers it.
- **Judgement:** educational measurement. It scores student essays, not pages. No search, crawl, ranking or citation surface.
- No concept page created. `related:` points only to `concepts/corpus-overflow-out-of-scope.md`.
- **Index** — 2026-12-13 section row.
- Routing: wiki-only; no distribution.

## [2026-12-13] ingest | MI-MMSearch multi-image agentic search benchmark (arXiv 2612.17347)

- `sources/arxiv-2612-17347-mi-mmsearch-multi-image-agentic-search.md` — **new**. **Dead End for SEO.**
- A 339-question benchmark for multimodal agents that search over 1, 2 or 3 distinct images. Each image maps to a different entity, so the agent must run interleaved image and text searches and combine the evidence.
- State-of-the-art agents degrade as image count rises. The paper names cross-image grounding, planning and multimodal tool use as the failure points.
- **Judgement:** multimodal retrieval and agent evaluation. It does not test how a page ranks or how an AI answer selects a source. The overlap is the word "search".
- **This is the fourth consecutive SEO inbox batch with no genuine SEO paper.** The batch is filed as overflow; no SEO concept was stretched to hold it.
- No concept page created. `related:` points only to `concepts/corpus-overflow-out-of-scope.md`, which records all three with a dated reason row.
- **Index** — 2026-12-13 section row.
- Routing: wiki-only; no distribution.

## [2026-12-22] ingest | arXiv batch — 18 seo papers

- `sources/arxiv-2612.18464-snapir-capturing-web-search-over-time.md` — **new.** Real SEO edge (GEO/AEO measurement). Open-source SnapIR toolkit for longitudinal SERP snapshots. 30 topics / daily Google snapshots (days 0–21): AIO prevalence 95.3% static vs 18.4% dynamic; AIO source–organic overlap 0.232 / 0.162; RBO drops 0.423 to 0.201 dynamic vs 0.801 / 0.751 static. Updated retrieval-vs-citation-visibility-geo and geo-visibility-measurement.
- `sources/arxiv-2612.19018-harnesskg-evolving-hypergraph-memory-for-llm-con.md` — **new. No SEO link.** Hypergraph external memory for frozen LLMs; 29.3 to 54.0% accuracy, +11.4 pp over ACE. CCC cross-link; overflow.
- `sources/arxiv-2612.19022-polycosci-a-recurrent-agent-harness-for-polymer.md` — **new. No SEO link.** LLM + MD polymer discovery; all 4 targets cleared in 27 and 30 evaluations; 12/27 vs 0/30 random above 0.45 W/mK. Overflow.
- `sources/arxiv-2612.22527-evaluating-and-improving-search-relevance-in-two.md` — **new. Weak SEO fit** (Etsy e-commerce IR). Multimodal LLM relevance; teacher F1 0.690 to 0.714 with images; irrelevant listings −7.2% US, −11% international; GMS +0.45%. Overflow.
- `sources/arxiv-2612.22550-agentic-controller-design-from-quantitative-and.md` — **new. No SEO link.** ACTA controller tuning; 1/3 the training runs of random search and BO. Overflow.
- `sources/arxiv-2612.22758-would-you-notice-how-users-respond-when-a-large.md` — **new. No SEO link.** 866,527 conversations; answer classifier AUC 0.70–0.88 vs 0.57 placebo; follow-up share +0.2 pp; answer measures flag 5/7 silent updates, engagement none. Overflow.
- `sources/arxiv-2612.24647-a-framework-for-skill-gap-detection-and-training.md` — **new. No SEO link.** ESCO skill extraction DLLM 0.686 vs s-BERT 0.670; recall 72.60%, precision 32.92%; expert agreement 85.9%. Overflow.
- `sources/arxiv-2612.24822-hidden-confidence-certified-llm-judgment-via-ada.md` — **new. Weak SEO fit** (LLM judging). CARS accepts 40.7% of unaudited grades vs 0.246 fixed hybrid and 0.152 entropy; never exceeded error limit. CCC cross-link; overflow.
- `sources/arxiv-2612.25099-cpglm-an-agentic-workflow-for-drafting-clinical.md` — **new. No SEO link.** Clinical guideline drafting; 100% EtD consistency, 28.2% MID; 16 threshold records, 5 linked to recommendation. Overflow.
- `sources/arxiv-2612.26359-beyond-blind-operators-large-language-models-as.md` — **new. No SEO link.** SEER GPT-4.1 mini every 4th GP generation; crossover/mutation helps most; A4 123.3k tokens/run vs S4 573.4k. Overflow.
- `sources/arxiv-2612.26861-websearchactions-harnessing-site-search-endpoint.md` — **new.** Real SEO edge (technical SEO / schema.org). 7,941,993 declared SearchAction endpoints on 6.7M domains; 130,484 validated; 63.1% random sites work; 64% of site top-10 missing from site-restricted Brave; reranker nDCG@10 0.669 vs BM25 0.276. Updated schema-markup-local and agent-ready-website-local-bm.
- `sources/arxiv-2612.27116-pathmark-structured-encoding-and-two-stage-list.md` — **new. No SEO link.** Multi-bit LLM watermarking; +37.20 pp message recovery after paraphrasing over 16 baselines. CCC cross-link; overflow.
- `sources/arxiv-2612.29115-from-relevance-to-utility-yuanbao-search-for-llm.md` — **new. Weak SEO fit** (Tencent agentic search). Rubric-aligned retrieval/ranking/selection; online answer quality +11.30%; selection +6.85%, ranking +4.89%, retrieval +1.92%. Overflow.
- `sources/arxiv-2612.29127-artificial-intelligence-assistant-versus-manual.md` — **new. No SEO link.** 156-doctor RCT: 121s vs 158s; fully correct 58% vs 46%; unsafe 3.3% vs 7.6%. Overflow.
- `sources/arxiv-2612.29217-large-language-models-tailor-political-informati.md` — **new. No SEO link.** Six LLMs tailor facts to user ideology; 54.9M checks; 37 pp political-lean gap, ~10x natural variation. Overflow.
- `sources/arxiv-2612.29807-confidence-coordination-adaptive-decomposition-a.md` — **new. No SEO link.** CONCORD adaptive decomposition + MCTS; 2x horizon at same budget (T=200 d=2 under $2 vs 100 for Opus/GoT). Overflow.
- `sources/arxiv-2612.30824-where-to-recompute-learning-recoverability-for-c.md` — **new. No SEO link.** RAVEC test-time compute; +1.34 macro accuracy; −20.8% MATH-500, −25.4% LiveCodeBench compute. Overflow.
- `sources/arxiv-2612.31030-syxplain-a-language-model-agent-system-for-inter.md` — **new. No SEO link.** Open-source LLM + PySR/SINDy equation discovery with MCP endpoint; holdout R² 0.467–0.988; one run per use case. Overflow.
- **Judgement:** two genuine SEO papers (SnapIR, WebSearchActions); sixteen are IR/LLM/science overflow. Updated concepts: retrieval-vs-citation-visibility-geo, geo-visibility-measurement, schema-markup-local, agent-ready-website-local-bm, corpus-overflow-out-of-scope. No new concept page.
- **Index** — 2026-12-22 section rows. Routing: wiki-only; no distribution.

## [2026-12-22] ingest | RSS batch (5) + arXiv batch (3)

- `sources/newsletter-rss-sparktoro-2026-12-14-dark-traffic-study-2026-google-analytics-missed.md` — **new.** RSS teaser truncated at "Our server logged…". SparkToro + Really Good Data 2026 dark-traffic test: 22 platforms beyond social networks, including publishing platforms and AI tools; title claims Google Analytics missed the source of 1 in 5 visits; 2023 was the first test. SEO relevance: measurement/attribution caveat only; no method or results visible. `[TENTATIVE]` Updated share-of-influence-channel-measurement, sparktoro, google-analytics-4.
- `sources/newsletter-rss-sparktoro-2026-12-16-sparktoros-new-ai-skills-make-competitor-analysi.md` — **new.** RSS teaser truncated. Announces SparkToro AI Skills for competitor analysis, outreach list building, client pitches; opening says AI assistants are mediocre at basic marketing functions. SEO relevance: thin tooling announcement; no skill detail or result. `[TENTATIVE]` Updated competitor-analysis-local, sparktoro.
- `sources/newsletter-rss-sterling-sky-2026-12-14-do-emotional-images-get-more-clicks-in-google-se.md` — **new.** RSS teaser truncated. Ad-image test across five Google Search Ads accounts comparing original images with attention-grabbing images. SEO relevance: paid-ads creative only; result not visible. `[TENTATIVE]` Updated google-ads-local.
- `sources/newsletter-rss-sterling-sky-2026-12-15-google-business-profile-agency-dashboard-how-to.md` — **new.** RSS teaser truncated. GBP Agency Dashboard for multiple listings: domain-based email, access request steps, user groups by location or business group; drawback cut. SEO relevance: multi-listing operations, not ranking. `[TENTATIVE]` Updated google-business-profile.
- `sources/newsletter-rss-sterling-sky-2026-12-20-does-optimizing-for-near-me-work.md` — **new.** RSS teaser truncated. Claims explicit "near me" or "near you" site text "drastically boosts rankings"; "near you" equally effective and reads better. SEO relevance: local on-page wording; no test detail visible. `[TENTATIVE]` Updated near-me-search.
- `sources/arxiv-2612.34201-agenticdtco-llm-guided-design-technology-co-opti.md` — **new. No SEO link.** EDA / hardware. AgenticDTCO LLM controller for design–technology co-optimization on ASAP7 8×8 MAC array: 30-eval joint HV 8.866 vs fixed-policy 90-eval 8.881, 71.4% less time (26.18 h vs 91.65 h); in-loop iVt +12.6% at 90 evals; 42% of final front from zero-initial-gain candidates. Empty SEO surface; overflow. Related to llm-as-closed-loop-controller for the controller pattern.
- `sources/arxiv-2612.34363-co-optimizing-compute-and-network-for-fast-kv-ca.md` — **new. No SEO link.** Systems / LLM serving. Handoff co-schedules sender, network, and receiver for cross-agent KV cache migration on 16 A100-80GB GPUs, 9 model pairs 0.5B–70B, 10–400 Gbps: at 100 Gbps TTFT −51.2% to −86.7% vs full recompute (up to −80.7% vs DroidSpeak); ≤2.1% absolute task-score loss; projection weights ≤0.04% GPU memory. Overflow.
- `sources/arxiv-2612.35346-agentic-ai-in-system-identification-an-extensive.md` — **new. No SEO link.** Control systems. ASIA LLM coding agent on 10 nonlinear system-identification benchmarks (up to 20 runs, 1 h per run, RTX 3090): competitive on 9 of 10; Fine Steering Mirror the exception; one WH search 13.25 h and $5.60–$6.10 API cost. Overflow.
- **Judgement:** five RSS items are truncated practitioner/vendor teasers (four local-SEO/GEO-adjacent, one paid-ads); none gives a reusable measured result beyond the visible claims. Three arXiv papers are genuine non-SEO overflow (EDA/hardware, LLM-serving systems, control systems). No new concept page; updated concepts: share-of-influence-channel-measurement, competitor-analysis-local, google-ads-local, google-business-profile, near-me-search, llm-as-closed-loop-controller, corpus-overflow-out-of-scope; updated entities: tools/sparktoro, tools/google-analytics-4.
- **Index** — 2026-12-22 "RSS batch + 3 arXiv papers (8 items)" section rows. Routing: wiki-only; no distribution.

## [2026-12-22] eval | Dual-Track Multi-Wiki Asset Evaluation — 9 SEO items

- `sources/eval-2026-12-22-url-02-viralseo-backlink-bot.md` — **new. Pass (Dead End).** getviralseo.com/free-tools/backlink-bot. Commercial lead-magnet funnel; agency from $496/mo with a 14-day trial. Free Grok bot monitors Journo Requests/Featured/HARO, submits to 700+ directories, pitches guest posts. `CLOUD_LOCK_REJECT`; `BUDGET_DECISION_REQUIRED`; seo-pulse overlap LOW. Harness NONE.
- `sources/eval-2026-12-22-url-04-seo-party.md` — **new. UNVERIFIED_RETRIEVAL.** seo.party/. No primary page; no 404/410/DNS confirmed. Gate #5 retry: `curl -I -L https://seo.party/`. Harness NONE.
- `sources/eval-2026-12-22-url-12-google-search-status-incident.md` — **new. Extract.** Google Search Status incident `AXrqxXXdtSjj3672ux7X`, "December 2026 core update". Phase-0 PASS on 2026-12-22: `/incidents.json` returns 200 JSON with 13 records; `AXrqxXXdtSjj3672ux7X` begin 2026-11-24T15:02Z, disclosure 2026-12-16T16:35:47Z, end 2026-12-18T10:10Z; actual rollout 2026-12-02 (in update text only); `begin` is the pre-announcement, not the rollout start. January 2027 record `fU879N8NogSGvAqh2dqp` begin 2026-12-16T18:00Z. Brief action `MERGE_INTO_PROJECT_ROLLUP` (seo-pulse). Harness NONE.
- `sources/eval-2026-12-22-url-13-seo-stuff-ai-seo.md` — **new. UNVERIFIED_RETRIEVAL.** seo-stuff.com/ai-seo. No primary content. Gate #5 retry: `curl -I -L https://www.seo-stuff.com/ai-seo`. Harness NONE.
- `sources/eval-2026-12-22-url-15-linkedin-jake-ward-2027-predictions.md` — **new. UNVERIFIED_RETRIEVAL.** LinkedIn Pulse article by Jake Ward, 21 SEO predictions 2027. LinkedIn gates automated fetch; retry in browser. Harness NONE.
- `sources/eval-2026-12-22-url-16-lucasferraz-topical-map-seo-geo.md` — **new. UNVERIFIED_RETRIEVAL (Priority #1).** LucasFerrazSEO/topical-map-seo-geo. Only the author profile retrieved; repo licence, tree, stars, and billing model unverified. Retry with `gh repo view` and `gh api …/git/trees/HEAD?recursive=1`. Harness NONE.
- `sources/eval-2026-12-22-url-17-drivenly-geo-toolkit.md` — **new. UNVERIFIED_RETRIEVAL (Priority #1).** drivenly/geo-toolkit. Only the agency domain drivenly.io retrieved; repo metadata unverified. Retry with `gh repo view` and `gh api …/git/trees/HEAD?recursive=1`. Harness NONE.
- `sources/eval-2026-12-22-url-18-lucasferraz-seo-geo-templates.md` — **new. UNVERIFIED_RETRIEVAL (Priority #1).** LucasFerrazSEO/seo-geo-templates. Only the author profile retrieved; do not copy metadata from sibling repo schema-org-templates-br. Retry with `gh repo view` and `gh api …/git/trees/HEAD?recursive=1`. Harness NONE.
- `sources/eval-2026-12-22-image-02-distribb-claude-backlinks.md` — **new. Context.** X post screenshot by borja (@borjafat). Distribb plugin is real (distribb.io/mcp, OAuth 2.0 + PKCE, 44 tools / 25 read-only, paid SaaS). Plugin rejected for link exchange and broad OAuth write scope; workflows 3 and 4 kept as manual PR notes. SE Ranking 129K, Ahrefs 43.8%, and 1–5/100 reply claims are unverified. Harness NONE.
- **New concepts:** `concepts/google-search-status-incident-overlay.md`, `concepts/seo-eval-retrieval-queue.md`.
- **Backlinks:** geo-paid-placement-networks, citation-building, generative-engine-optimization, content-strategy-local, adaptive-rag-internal-linking-geo, geo-visibility-measurement, schema-markup-local, entities/tools/google-search-console, sources/eval-2026-12-08-url-13-distribb-io (all `updated: 2026-12-22`).
- **seo-pulse queue:** `/Users/claudiobarone/Projects/seo-pulse/briefs/seo-pulse-upgrade-queue.md` — Item 7 added (Google Search Status incident overlay, Extract, OPEN — Phase-0 PASS), Last updated 2026-12-22.
- **Index** — 2026-12-22 "Multi-Wiki Dual-Track Evaluation 2026-12-22 — 9 SEO items" section rows. Routing: wiki-only; no distribution.

## [2026-12-22] retry | Batch 2 Retry Queue - 9 GitHub repos and Google status record

- **Google Search Status.** `https://status.search.google.com/incidents.json` (HTTP 200) confirms `fU879N8NogSGvAqh2dqp`, "January 2027 core update", preannounced, `begin` 2026-12-16T18:00:00Z. Already ingested into `seo:pulse` (`ranking_incidents`, status `preannounced`, last checked 2026-12-22T14:47:14Z).
- **GitHub repositories.** All 9 are live, have 0 stars, and were pushed in the same minute on 2026-12-22 (13:51 to 13:52 UTC). 8 grade SKIP / SUPERSEDED: drivenly/geo-toolkit (MIT), LucasFerrazSEO/topical-map-seo-geo (Other), LucasFerrazSEO/seo-geo-templates (Other: CC BY 4.0 per description), LucasFerrazSEO/citability-lint (MIT), LucasFerrazSEO/chunk-boundary-lint (MIT), LucasFerrazSEO/jsonld-graph-check (MIT), LucasFerrazSEO/faq-schema-parity-check (MIT), LucasFerrazSEO/ai-crawler-log-parser (MIT). 1 grades EXTRACT-CONCEPT: LucasFerrazSEO/snippet-pixel-measure (MIT, 0 stars); seo-pulse already has the native pixel-width check in `aeo_hygiene.py`, so no 0-star dependency is added.
- **Updated:** `concepts/seo-eval-retrieval-queue.md` (Batch 2 retry results table).
- **seo-pulse queue:** `/Users/claudiobarone/Projects/seo-pulse/briefs/seo-pulse-upgrade-queue.md` - Item 8 added (snippet-pixel-measure, EXTRACT-CONCEPT) and Batch 2 results recorded.

## [2026-12-30] ingest | arXiv batch — 15 seo papers

- `sources/arxiv-2612.37003-bias-optimal-neural-universal-search-with-large.md` — **new. Weak fit for seo-wiki; it is an LLM program-search / test-time-compute paper (cs.AI).** BONUS: HumanEval 97.6–99.4%, MBPP 93.6–97.6%, SciCode 59.0% (vs greedy 38.5%); Game of 24 100%, Rubik 96–100%. Solution reuse lifts SciCode 45.5% to 59.0%. Overflow; ccc-wiki cross-link.
- `sources/arxiv-2612.37335-evolutionary-potential-aware-iterative-preferenc.md` — **new. Weak fit; it is an optimization-method paper (MCTS + DPO heuristic design).** MCTS-EPPL: best LLM-based AHD in 8 of 9 ACO task–scale settings on 7B model; OP/CVRP/MKP/TSP; 3.18 h search vs 1.44 h CALM and 13.25 h EvoTune. Overflow.
- `sources/arxiv-2612.37570-focal-credit-assignment-for-ultra-long-horizon-a.md` — **new. Weak fit; it is an RL / agent-training paper (cs.LG).** FocalRL: BrowseComp 57.9% with Qwen3.5-9B (baseline GRPO 43.5%, +14.4 pts), 4B 41.3%; SWE-bench Verified/Lite +5.0/+6.4 pp; training time 32 to 40 h. Overflow; ccc-wiki search-agent cross-link.
- `sources/arxiv-2612.38649-search-asr-training-speech-agents-to-search-for.md` — **new. Weak fit; it is a speech-recognition paper (cs.CL).** Search-ASR: English WER 4.58% to 2.15% (−53.1%), Chinese CER 4.91% to 3.66% (−25.5%); web-search rate −31.6 to −54.3%; retrieved evidence contains target entity in 66.30% of searched utterances. Overflow.
- `sources/arxiv-2612.39417-co-evolving-large-language-model-with-vehicle-ro.md` — **new. No SEO link; it is an operations-research / VRP paper (cs.NE).** EvoHGS: beats HGS-PyVRP at n=100 on six variants (gaps −0.11 to −0.21%), competitive at n=500/1000; run 6.8 h vs ReEvo 7.5 h and OpenEvolve 30.8 h. Overflow.
- `sources/arxiv-2612.39690-session-master-kit-running-a-long-lived-autonomo.md` — **new. No SEO link; it is an LLM agent-harness experience report (cs.AI).** Session Master Kit: 1,409 of 1,498 ledger tasks done; avg context per request 380k to 185k tokens; index 19% less text for docs, 61% less for code; 331 review findings in 21 jobs; single reviews 86% vs joint 37% of findings. Overflow; ccc-wiki cross-link.
- `sources/arxiv-2612.40121-graphrag-without-a-graph-database-dual-index-tri.md` — **new. Real SEO edge (GEO / retrieval architecture).** Dual-index triplets on a standard hybrid engine, no graph DB: recall@10 +9.1pp on 762-query gold set; answer accuracy +4.6pp over four GPT-5.1 runs (+2.4 to +7.1pp); latency +0.3–0.9%; token-matched control mixed (ESCI −0.69pp); MultiHop-RAG +1.82pp and +4.83pp vs HippoRAG2. Updated retrieval-vs-citation-visibility-geo and passage-evidence-screening-geo.
- `sources/arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.md` — **new. Weak fit; it is a video-LLM summarization benchmark (cs.CL).** AVLECSUMM: 1,038 questions on 395 lectures; omni models 72.4% with video vs 34.1% from single-pass summaries; planned notes 48.6%; 1,000 words + 12 frames ≈ 3,000 words without frames (85% vs 83%). Overflow.
- `sources/arxiv-2612.41428-mo-gepa-pareto-aware-multi-objective-search-in-r.md` — **new. Weak fit; it is an automated prompt-optimization paper (cs.AI).** MO-GEPA: beats MO-CAPO and NSGA-II-PO in 5/6 settings; diversity archive keeps 36% fewer prompts at 99.2% hypervolume; test non-dominated in 12/18 runs vs 7; within 0.03 accuracy of single-objective GEPA at 2.3–9.2× lower inference cost. Overflow.
- `sources/arxiv-2612.44885-when-confidence-short-circuits-exploration-break.md` — **new. No SEO link; it is an LLM reasoning / test-time-compute paper (cs.LG).** CoRe-Search: BlocksWorld 35.3% on Llama-3.1-8B vs Always Fork 33.3% / Random 33.7%; MATH Hard 88.0% at k=64; single-policy gates collapse to 0% on 6-block horizons. Overflow; ccc-wiki cross-link.
- `sources/arxiv-2612.44916-same-text-different-cache-characterizing-kv-cach.md` — **new. No SEO link; it is an LLM-serving systems paper (cs.OS).** Dropping up to 81.4% of context changes next action ≥83.7% less than No-History; Retain recovers 83.7–99.6%; recompute from remaining context up to 12.7× sooner, ≥84.9% less change; omitted detail not reproduced (0/400). Overflow; ccc-wiki cross-link.
- `sources/arxiv-2612.45002-simprogrammer-simulating-human-behaviors-with-ll.md` — **new. No SEO link; it is a behavioral-simulation paper (cs.LG).** SimProgrammer: ranks first on 9 of 15 metrics over seven benchmarks; PD log loss 0.247 vs CogFunSearch 0.291; MADM accuracy 0.950. Overflow.
- `sources/arxiv-2612.45907-medrule-rethinking-rule-based-medical-image-anal.md` — **new. No SEO link; it is a medical-imaging paper (cs.CV).** MedRule: 190 locked prediction sets; 50-round open-ended AUROC 0.882 melanoma (ISIC 2020) vs best scratch network 0.874; 0.770 chest CT vs 0.763; best network AP higher on both. Overflow.
- `sources/arxiv-2612.46084-neural-to-symbolic-web-content-extraction-at-bil.md` — **new. Real SEO edge (technical SEO / AI retrieval).** NSR: layout-cluster symbolic decoders; WebMainBench 0.9137 F1, WCXB 0.8390, RichMainBody 0.7342 (vs ReaderLM-v2 0.8845/0.8142/0.6214); 5B pages on 1,000 H20 GPUs: 60 vs 1,205.6 GPU-days (20×), 28.9 h to 1.4 h; Web-QA 70.40%; abstract claims 50B-page production scope. New concept web-main-content-extraction-for-search. Updated retrieval-vs-citation-visibility-geo.
- `sources/arxiv-2612.46786-step-opt-evolutionary-data-synthesis-and-solver.md` — **new. No SEO link; it is an operations-research / LLM training paper (cs.AI).** Step-Opt++ on Qwen3-8B: 81.76% average accuracy over seven benchmarks (1,979 problems) vs 70.24% for the specialized baseline; SFT 71.30% to SI-GRPO 81.76%. Overflow.
- **Judgement:** two papers have a real SEO edge (GraphRAG dual-index retrieval, NSR main-content extraction); thirteen are IR, RL, systems, medical, or operations-research overflow. New concept: web-main-content-extraction-for-search. Updated concepts: corpus-overflow-out-of-scope, retrieval-vs-citation-visibility-geo, passage-evidence-screening-geo.
- **Index** — 2026-12-30 "Ingest 2026-12-30 — arXiv batch (15 papers)" section rows. Routing: wiki-only; no distribution.

## [2026-12-30] ingest | RSS batch — 2 seo newsletters

- `sources/newsletter-rss-sterling-sky-2026-12-22-how-to-calculate-the-value-of-a-single-link-and.md` — **new. Truncated RSS teaser (single source, `[TENTATIVE]`).** Link value checklist: high Domain Authority does not prove a good link; check how many pages on the site rank, whether the linking page is indexed, the link type, and the anchor text. Capture cuts at "Algorithmic penalties for…". New concept `concepts/backlink-value-evaluation.md`.
- `sources/newsletter-rss-sterling-sky-2026-12-22-how-to-get-a-place-label-on-google-maps.md` — **new. Truncated RSS teaser (single source, `[TENTATIVE]`).** Study: more labelled listings (percentage-wise) had websites; listings with no-zoom place labels averaged 6,455 reviews; comparison value cut off. New concept `concepts/google-maps-place-labels.md`.
- **New concepts:** `concepts/backlink-value-evaluation.md`, `concepts/google-maps-place-labels.md`.
- **Updated concepts:** citation-building, local-seo-foundations, local-pack-rankings, google-business-profile, reviews-reputation-management (all `updated: 2026-12-30`).
- **Index** — 2026-12-30 "Ingest 2026-12-30 — RSS batch (2 items)" section rows. Routing: wiki-only; no distribution.
