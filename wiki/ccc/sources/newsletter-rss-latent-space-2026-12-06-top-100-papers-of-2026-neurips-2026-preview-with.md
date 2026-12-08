---
title: "Latent Space — Top 100 Papers of 2026 — NeurIPS 2026 Preview with alphaXiv"
type: source
related:
  - concepts/rlm-continual-harness.md
  - concepts/agent-harness-patterns-2026-11.md
  - concepts/frozen-policy-harness-evolution.md
  - sources/newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Latent Space — Top 100 Papers of 2026 — NeurIPS 2026 Preview with alphaXiv |
| Author | Latent Space podcast (with Rehaan Ahmad, Daniel Kim, Lino Le Van of alphaXiv) |
| Type | Podcast show notes |
| File | `newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md` |
| Retrieved | 2026-12-06 |
| URL | https://latent.space/p/top_100_papers_of_2026_neurips_2026_preview_with_alphaxiv/ |
| Size | 5,845 bytes |
| Read status | read (show notes) |

## Narrative

Five people picked one paper each from 2026; two picked the same paper, so the episode covers four.

| Picker | Pick | Why |
|--------|------|-----|
| Rehaan Ahmad | *Finetuning with Sampling* | How far supervised fine-tuning goes when expert examples are reshaped toward what the model would produce |
| Lino Le Van | *LeJEPA* | Approach to learning representations |
| Daniel Kim | *Recursive Language Models* | A model inspects long inputs with code |
| swyx | *Recursive Language Models* | Same pick |
| Vibhu | *MiMo-V2.6* | Multi-teacher distillation plus a public look at a large RL run |

The RLM pick is the one already covered in this wiki. An RLM breaks a prompt that is too large for the context window into parts and spends more compute on the hard parts. See `concepts/rlm-continual-harness.md`.

Other papers named in the episode:

- **DFlash / DSpark** — diffusion drafting plus load-aware verification.
- **Fixed-Point Reasoners** — when to stop looping a transformer.
- **How Much Is One Recurrence Worth?** — capacity gained by reusing a layer.
- **DeepSeek-V4.1-Flash** — Lino says it deserved a major version bump, for the causal encoder–decoder and the smaller KV cache.
- **Dead Salmons of AI Interpretability** — do interpretability methods find patterns in an untrained network?
- **Mind Viruses** — which ideas spread when agents share memory.
- **Fast-WAM** — learns from video and skips frame generation while folding a towel.

The alphaXiv team also published a searchable 2026 paper index with topic filters, a most-cited view, a most-discussed-on-X view, and a NeurIPS-program tab.

## Snippets

> "Daniel and swyx both picked Recursive Language Models." [Source: newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md]

> "Daniel's Recursive Language Models pick lets a model break up a long prompt and spend more compute on the hard parts." [Source: same file]

## Re-slugged revision — 2026-12-06

The same article was captured a second time under a different Substack slug later that day. The second capture is an **editorial rewrite**, not a byte-identical re-drop: the intro is different, the section headings differ, and the body is about 5% shorter. Both list the same four picks — Finetuning with Sampling, LeJEPA, Recursive Language Models (first rec: Rehaan) and MiMo-V2.6.

- **First capture (used above):** `/p/top_100_papers_of_2026_neurips_2026_preview_with_alphaxiv/`, 5,845 bytes.
- **Second capture (revision):** `/p/neurips_2026_preview_alphaxiv_s_top_100_papers_of_2026/`, 5,558 bytes. Archived at `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-06-neurips-2026-preview-alphaxivs-top-100-papers-of.md`.

No second page was created. One article gets one page. The revision is kept on egress because the wording changed, which makes it a distinct artefact even though the facts did not.

This is the third episode in two waves to arrive twice under different slugs — after the Outlier Weekly "874 expressions" piece and the Latent Space Grok Bot and ODE pairs. The publication appears to re-slug posts after first publication, so a repeated episode is expected rather than exceptional.

## Related article — AINews field report, 2026-12-08

A **different article** repeats the same four picks: `newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md`. Do not treat it as a re-slug.

- Different URL (`/p/ainews-top-100-papers-of-2026-and-neurips-2026-field-report/`), different intro, and a long daily-news body that this page does not carry.
- The picks paragraph is the only substantial overlap. Rehaan Ahmad, Lino Le Van, Daniel Kim and Vibhu Sapra, same four papers.
- The field report adds the harness items (FreeHand comparison numbers, SWE-PreTrain, swarm governance, benchmark-quality review) and the Sydney attendance figure: 30,709 main-track submissions, up 42%.

It has its own page because the body is different. One article, one page still holds.
