---
title: Computational genealogy — archival ladder + IDE automation
type: concept
tags: [genealogy, archival, automation, italy, antenati, draft]
keywords: [stato civile, parish, Trent 1563, notarial, IIIF, HTR, GEDCOM, Double Metaphone, kinship graph]
related:
  - sources/eval-2026-12-12-url-18-geni-com.md
  - sources/arxiv-beyond-character-recognition-mfhd-handwriting-2612.07856.md
  - sources/arxiv-genealogical-reinforcement-2611.08548.md
  - concepts/genealogical-reinforcement-branching.md
  - sources/arxiv-2608.22316-arabic-handwriting-warmup-ocr.md
  - entities/tools/qwen-mm-plugins.md
  - entities/tools/diagram-design.md
  - entities/tools/pi-rlm.md
  - sources/arxiv-2608.11269-cosmap-dr-2026-08-13.md
  - entities/tools/deepface.md
  - entities/tools/gosearch.md
  - entities/tools/sherlock.md
  - sources/arxiv-2608.05911-armenian-paris-geocoding-2026-08-07.md
  - concepts/rule-intensive-document-review.md
  - concepts/diaspora-press-iiif-geocoding.md
  - sources/arxiv-2607.29677-extractbench-2026-08-03.md
  - concepts/gpuology-genealogy-agent-kit.md
  - sources/gemini-gpuology-genealogy-business-analysis-2026-07-20.md
  - entities/tools/terrastories.md
  - sources/eval-github-repo-revenue-evaluation-2026-07-15.md
  - entities/tools/espanso.md
  - sources/arxiv-2607.09324-letting-data-speak-keyword-extraction-crowdsourced-2026-07-15.md
  - sources/gemini-automated-deep-genealogy-research-2026-07-09.md
  - sources/gemini-italian-ancestry-deep-research-2026-07-09.md
  - sources/gemini-sellia-calabria-archive-routing-2026-07-11.md
  - sources/gemini-abruzzo-diaspora-genealogy-2026-07-12.md
  - sources/eval-multi-wiki-link-evaluation-genealogy-agent-2026-07-10.md
  - sources/gemini-portale-antenati-research-guide-2026-07-21.md
  - sources/gemini-italian-civil-register-extraction-2026-07-21.md
  - sources/gemini-italian-american-genealogy-sources-2026-07-21.md
  - sources/gemini-italian-place-name-resolution-2026-07-21.md
  - sources/gemini-italian-genealogy-research-tools-2026-07-21.md
  - concepts/antenati-deep-link-grammar.md
  - concepts/us-italy-hometown-reveal-ladder.md
  - concepts/italian-citizenship-pathways-document-pipelines.md
  - sources/gemini-italian-citizenship-document-pipelines-2026-07-22.md
  - sources/gemini-italian-civil-genealogy-find-playbook-2026-07-22.md
  - concepts/italian-regional-genealogy-archive-playbook.md
  - entities/tools/gcerretani-antenati.md
  - entities/tools/transkribus.md
  - entities/tools/familysearch-platform-api.md
  - entities/tools/nati-in-trentino.md
  - entities/tools/autoresearch-genealogy.md
  - entities/tools/topola-viewer.md
  - entities/tools/liberu-genealogy-laravel.md
  - entities/tools/dhfbk-tint.md
  - entities/tools/codice-fiscale-js.md
  - entities/tools/censusreporter.md
  - entities/tools/timemagazine-babynames.md
  - sources/eval-url-revenue-and-project-analysis-2026-07-20.md
  - sources/arxiv-2607.15509-llm-automl-handwritten-ocr.md
  - sources/arxiv-2607.15715-behavioral-controllability-agentic-ie.md
  - sources/arxiv-2607.21936-historical-doc-rag-restoration.md
  - concepts/cemini-wiki-ingest-workflow.md
  - concepts/active-project-research-routing.md
  - sources/eval-genealogy-github-revenue-analysis-2026-07-22.md
  - sources/eval-genealogy-repository-revenue-evaluation-2026-07-22.md
  - sources/eval-genealogy-tools-revenue-analysis-2026-07-22.md
  - sources/eval-github-repository-revenue-analysis-history-2026-07-22.md
  - entities/tools/genea-app.md
  - entities/tools/wikitree-dynamic-tree.md
  - entities/tools/lineage.md
  - entities/tools/claude-family-history-research-skill.md
  - entities/tools/ancestry-tools.md
  - entities/tools/yorkeccak-history.md
  - entities/tools/pure-genealogy.md
  - entities/tools/betty.md
  - entities/tools/open-genealogy.md
  - entities/tools/kekule-html.md
  - entities/tools/go-geni.md
  - concepts/skill-regression-tax.md
  - concepts/historical-document-kg-query-inference.md
  - sources/arxiv-2607.24542-ancient-sentence-embeddings.md
  - sources/arxiv-2607.24475-historical-doc-kg-query.md
  - concepts/document-processing-pipeline-scale-patterns.md
  - sources/x-lamgary-harvey-scaling-document-processing-2026-07-27.md
  - concepts/atto-genealogy-agent-kit.md
  - entities/tools/colibri.md
  - sources/newsletter-outlier-weekly-italy-2026-08-11.md
  - sources/arxiv-2608.12566-domus-2026-08-14.md
  - entities/tools/lore.md
  - sources/arxiv-2608.17915-computational-prosopography-2026-08-20.md
  - concepts/arabic-htr-evidence-review.md
  - sources/arxiv-2608.19385-phoenix-athar-arabic-htr.md
  - sources/arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.md
  - sources/eval-2026-12-22-url-11-genemaps.md
maturity: draft
created: 2026-07-09
updated: 2026-12-22
---

## Relations
- @sources/arxiv-2608.22316-arabic-handwriting-warmup-ocr.md
- @entities/tools/qwen-mm-plugins.md
- @entities/tools/diagram-design.md — K230
- @entities/tools/pi-rlm.md
- @sources/arxiv-2608.11269-cosmap-dr-2026-08-13.md — kinship-dataset DR (BALSAC) WATCH
- @entities/tools/deepface.md — K229

- @entities/tools/gosearch.md — FIND combo GPL isolate (K227)

- @entities/tools/sherlock.md — FIND footprinting (K227)

- @sources/arxiv-2608.05911-armenian-paris-geocoding-2026-08-07.md — Armenian Paris IIIF (K226)

- @concepts/rule-intensive-document-review.md — K226 standards/citizenship review patterns

- @concepts/diaspora-press-iiif-geocoding.md — K226 IIIF diaspora-press geocode steal

- @sources/x-lamgary-harvey-scaling-document-processing-2026-07-27.md — K199

- @concepts/document-processing-pipeline-scale-patterns.md — K199

- @sources/arxiv-2607.24475-historical-doc-kg-query.md — K198 backlink

- @sources/arxiv-2607.24542-ancient-sentence-embeddings.md — K198 backlink

- @concepts/historical-document-kg-query-inference.md — K198

- @concepts/skill-regression-tax.md — K196 backlink

- @sources/arxiv-2607.21936-historical-doc-rag-restoration.md — K196 ARI/RAG named-entity restore (pair with Transkribus; no pedigree invention)

- @entities/tools/wikitree-dynamic-tree.md — K190 Extract

- @entities/tools/genea-app.md — K190
- @sources/arxiv-2607.15509-llm-automl-handwritten-ocr.md — K177 LLM-NAS HTR Watch (contrast Transkribus)
- @sources/arxiv-2607.15715-behavioral-controllability-agentic-ie.md — K177 process-trace IE eval
- @sources/arxiv-2607.21936-historical-doc-rag-restoration.md — K196 ARI/RAG named-entity restore (pair with Transkribus; no pedigree invention)
- @sources/gemini-gpuology-genealogy-business-analysis-2026-07-20.md — K176 GPUOLOGY business DR
- @concepts/gpuology-genealogy-agent-kit.md — product strategy concept
- @concepts/italian-citizenship-pathways-document-pipelines.md — K183 citizenship doc stages after lineage proven
- @sources/gemini-italian-citizenship-document-pipelines-2026-07-22.md — K183 pathways DR
- @sources/gemini-italian-civil-genealogy-find-playbook-2026-07-22.md — K185 FIND.md / do-not-automate
- @sources/gemini-portale-antenati-research-guide-2026-07-21.md — K180 Antenati URL grammar
- @sources/gemini-italian-civil-register-extraction-2026-07-21.md — K180 act layout + HTR
- @sources/gemini-italian-american-genealogy-sources-2026-07-21.md — K180 US hometown ladder
- @sources/gemini-italian-place-name-resolution-2026-07-21.md — K180 Belfiore / soppressi
- @sources/gemini-italian-genealogy-research-tools-2026-07-21.md — K180 Processetti + product gap
- @concepts/antenati-deep-link-grammar.md — Atto find deep links
- @concepts/us-italy-hometown-reveal-ladder.md — US staging checklist

- @sources/gemini-automated-deep-genealogy-research-2026-07-09.md — primary synthesis source (Gemini roadmap docx)
- @sources/gemini-italian-ancestry-deep-research-2026-07-09.md — K154 regional archive playbook companion
- @sources/gemini-abruzzo-diaspora-genealogy-2026-07-12.md — K160 Abruzzo diaspora offline pivot
- @concepts/italian-regional-genealogy-archive-playbook.md — Abruzzo/Calabria/Trentino contacts + red flags
- @entities/tools/gcerretani-antenati.md — Antenati IIIF downloader
- @entities/tools/transkribus.md — handwriting recognition for Latin/cursive acts
- @entities/tools/familysearch-platform-api.md — catalog/tree API alternative to UI scrape
- @entities/tools/nati-in-trentino.md — Trentino baptism index before parish travel
- @entities/tools/autoresearch-genealogy.md — K157 Claude Code vault + archival agent prompts (Integrate)
- @entities/tools/topola-viewer.md — K157 static GEDCOM fan/hourglass charts (Extract)
- @entities/tools/liberu-genealogy-laravel.md — K157 php-dna triangulation extract (optional)
- @entities/tools/dhfbk-tint.md — K175 Integrate Italian NLP post-HTR (GPL; Phase-0)
- @entities/tools/codice-fiscale-js.md — K175 Extract comuni/soppressi matrix
- @entities/tools/censusreporter.md — K175 Extract US census staging schemas
- @entities/tools/timemagazine-babynames.md — K175 Extract SSA name-frequency priors
- @sources/eval-multi-wiki-link-evaluation-genealogy-agent-2026-07-10.md — K157 eval batch
- @sources/eval-url-revenue-and-project-analysis-2026-07-20.md — K175 journalism + Italian entity batch
- @concepts/cemini-wiki-ingest-workflow.md — parallel “don’t invent Tier-3 autonomy” discipline for personal archives
- @concepts/active-project-research-routing.md — K156 co-primary family-tree routing

## Raw Concept

How to structure a **software-assisted** deep genealogy project (target ~1500s–present Europe, Italy as the worked example) without confusing methodology with unverified pedigree claims.

## Narrative

### Three archival eras (Italy-centric)

| Horizon | Primary sources | Custodian | Schema |
|---------|-----------------|-----------|--------|
| ~1809–present | *Stato civile* (birth/marriage/death) | Comune / Archivio di Stato; Portale Antenati | Structured forms; grandparents often on full acts |
| ~1563–1809 | Parish baptisms, marriages, burials | Local *parrocchia* / diocese | Semi-structured Latin narrative; godparents/witnesses as soft kinship |
| Pre-~1563 / gaps | *Atti notarili*, tax rolls (*catasto* / *onciario*), feudal | State / district archives | Legal prose; generational IDs when property parties named |

Council of Trent (~1545–1563) mandated systematic baptism/marriage registers — the usual European “paper trail” start for Catholic areas. Before that, expect sparse vitals and heavier notarial/tax reliance. Reformation-era migration can break geographic continuity (*cuius regio, eius religio*).

Realistic depth: **civil alone** often reaches early 1800s; **parish** can push mid–late 1500s *if* registers survive; **continuous 500 years** is project-dependent, not guaranteed.

### IDE stack (from roadmap — adopt selectively)

1. **Truth layer first** — official *copia integrale* / imaged civil acts for Gen N before automation.
2. **FamilySearch Platform API** — person/parents/matches/places over UI scrapes.
3. **GEDCOM 5.5.1 / 7** — interchange; Gramps or similar as human UI.
4. **Kinship store** — SQLite + recursive CTEs (lightweight) or Neo4j Person/Union graph (heavier).
5. **IIIF pull** — download Antenati (and other IIIF) registries for offline review (`gcerretani/antenati`).
6. **HTR** — Transkribus models or multimodal LLM on page images (ceremonial Latin abbreviations).
7. **Entity resolution** — Double Metaphone (+ edit distance) for Latinization / dialect spelling drift; optional SSA name-frequency priors (`TimeMagazineLabs/babynames`, K175) as soft weights only.
8. **Reverse genealogy** — collateral godparent/witness graphs when the direct line vanishes.
9. **Agent research loops (K157)** — `mattprusak/autoresearch-genealogy` vault templates for timeline-gap runs; human-verify every imported fact before GEDCOM merge.
10. **Visualization (K157)** — `PeWu/topola-viewer` on exported GEDCOM for fan/hourglass dead-end discovery (static, no server DB).
11. **Italian NLP post-HTR (K175)** — `dhfbk/tint` for Italian POS/NER on transcribed acts (Phase-0; GPL; not auto-merge).
12. **Comune validation (K175)** — `CodiceFiscaleJS` municipality / *comuni soppressi* matrix as lookup (CC-BY-SA; human confirm vs act).
13. **US census staging schemas (K175)** — Census Reporter PostgreSQL/API patterns beside Steve Morse ED Finder.

### Cemini operating rules

- Treat Gemini/LLM roadmaps as **hypotheses + tool pointers**, not licenses or Phase-0 GO.
- Prefer official API / IIIF endpoints over Terms-of-Service-violating scrapes. [TENTATIVE] always re-check Antenati/FS ToS before bulk download.
- Personal pedigrees and DNA stay **out of this wiki** (laptop private folders only).
- Do not build Neo4j/HTR pipelines before Gen3 dates and Gen4 names exist for the towns under study.

### Chinese genealogy pipeline — layout-aware tree reconstruction (2026-12-22)

`@sources/arxiv-2612.18159-an-automated-pipeline-for-building-family-trees.md` (Yu, Shiue, Keller, arXiv 2612.18159) gives a scale test of the archival pattern. Its three stages are: (1) classify page layout and build an annotated transcription that keeps visual structure; (2) use a vision-language model and an LLM across page breaks to parse person records; (3) link records into a tree, with local rule-based scoring and global tree repair. On 114 books it recovered 256,546 men. Against a manual transcription of the Ma lineage, 93.9% of comparable father-son links match, and 3.4% more reflect an adoption-naming convention. In the median book, 89% of stated parentage headings become a realized link. The transferable lesson matches the Atto archival ladder: pass layout roles to the model, infer at volume level, and keep verbatim provenance and automated consistency checks. Differences from the Italian civil-register path: the layout itself encodes descent, and the records are patrilineal prose in classical Chinese.

## Snippets

> Era ladder: stato civile → parish (post-Trent) → notarial/tax for brick walls. [Source: @sources/gemini-automated-deep-genealogy-research-2026-07-09.md]

> Prefer Double Metaphone primary+secondary hashes over pure Levenshtein for cross-century Italian/Latin name drift. [Source: @sources/gemini-automated-deep-genealogy-research-2026-07-09.md]
