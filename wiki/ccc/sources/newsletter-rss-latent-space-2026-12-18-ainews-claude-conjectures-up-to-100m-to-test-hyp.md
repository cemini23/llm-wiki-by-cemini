---
title: "Latent Space AINews — [AINews] Claude Conjectures — up to $100M to test hypotheses from 2.3 million AI-generated leads (2026-12-18)"
type: source
related:
  - concepts/ai-generated-scientific-conjectures.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-18-ainews-claude-conjectures-up-to-100m-to-test-hyp.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] Claude Conjectures — up to $100M to test hypotheses from 2.3 million AI-generated leads |
| Author/Publisher | Latent Space (AINews digest) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-18T03:39Z |
| URL | https://latent.space/p/ainews-claude-conjectures/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-18-ainews-claude-conjectures-up-to-100m-to-test-hyp.md` |
| Read status | read |

## Narrative

### Claude Conjectures: the selection funnel

Anthropic announced Claude Conjectures, a biology program similar to the AI-generated proof queue in mathematics. The technical paper describes an 11-week campaign over public genomic and protein data. `[Source: newsletter-rss-latent-space-2026-12-18-ainews-claude-conjectures-up-to-100m-to-test-hyp.md]`

| Stage | Count |
|---|---:|
| Unique research leads from Claude agents | 2,300,000 |
| Flagged as promising and investigated by other agents | 331,000 |
| Posted to a forum for human review (scientists engaged with ~2,000) | 60,000 |
| Highly ranked leads reviewed by 17 scientists | 690 |
| Manually curated for the study (~0.012% of original leads) | 270 |

Agents checked the literature, sought supporting data and narrowed claims to the evidence. Claude and scientists ranked leads on impact, likelihood of being true, novelty and quality. Anthropic reports experimental evidence for four selected early examples; the catalog's overall experimental success rate is unknown. `[TENTATIVE]`

### Genetic code conjectures

There are 44 conjectures about genetic codes alone: new amino acids, unusual DNA modifications, codons that change meaning, and possible exceptions to three-letter coding units. A pair of marine protists may encode 85% of their mitochondrial prolines using four-base codons. One entry proposes a possible 23rd genetically encoded amino acid in soil bacteria; several blind tests fell short and a post-translational modification could explain the observation. Other leads: viral genetic codes potentially read eight letters at a time, a human splicing mechanism linked to post-viral autoimmune disease, a Texas mud microbe near the root of complex life, about 60 natural gene-editor leads, and FRIDGE, a new RNA-guided DNA-cutting enzyme family Anthropic's lab validated in two weeks.

### Model 7 scaling and rederivation

Figure S7b shows that in 24 hours one unreleased internal Model 7 agent generated more top-rated leads than 100 Opus 5.5 agents. Ten Model 7 agents roughly matched 100 Mythos 5.2 agents. Model 7 rated each lead two or three times, blinded to the generating model, using about 50 scientist-assessed examples; the 1-5 rubric counts 4 or 5 as top-rated and measures impact if the claim is true. In a rederivation test with species names hidden, Model 7 recovered the central claim in 99.7% of attempts, Model 4 in 97% and Mythos 5.2 in 91%. Without the data, Model 7 recovered only one conjecture. This measures inference from evidence, not experimental truth.

### Grant program

- $120,000 cash per initial grant, including up to $20,000 of institutional overhead, plus $100,000 in Claude credits valid for 12 months.
- One grant per conjecture. Rolling reviews start January 2027. Eligible: universities and nonprofits worldwide, including postdocs and students with PI approval. Other labs can pursue any idea independently.
- Claude assists application review; Anthropic scientists decide on rigor, feasibility, team expertise, commitment to open results and biosecurity.
- Grantees are asked to publish results within six months, including inconclusive findings. Institutions retain results and IP; Anthropic has no publication-approval rights.

### Other items in the digest

- **Models:** Mistral 5 Nano (95B total / 7B active) and Flash (422B / 24B active) previews, MXFP4, 1M context, jointly pretrained with NVIDIA, with a $1B-revenue MaaS license clause; Thinking Machines Inkling Interaction; Meta Muse Realtime Voice ($0.02/min, 200+ voices); Salesforce Koa Decisions (preview); LlamaIndex OCRia-1.7; Google EmbeddingGemma for Biomedicine (outperforms MedSigLIP on 26 of 27 benchmarks; offline variants under 200 MB).
- **Coding agents:** Perplexity launched a coding agent with a from-scratch "Code Mode" harness; it claims 80% of early-December PRs were created with it, merged PRs up 3.7x over six months, and revert rates down more than 55%. On the Artificial Analysis Coding Agent Index, Perplexity CLI tied GitHub Copilot Fusion at #1 (60) but cost $10.92/task vs $4.13.
- **Trajectory eval:** LangChain Raven-1 cites exact messages and tool calls behind each verdict; it claims 90% of Opus 5.5 accuracy at 450x lower cost (~$1.14 per 1,000 runs).
- **Routing:** Cognition moved many Devin workloads from Opus 5.5 to Gemini 4 Neon for tighter scope adherence, keeping Opus 5.5 for front-end and self-verification. OpenRouter disclosed 3.2 quadrillion tokens routed in 2026 (27x year over year); DeepSeek V4.1 Flash was #1 by volume and Opus 5.5 #1 by spend at 8%.
- **Evals:** Astra for Law (6.3) took #1 on Vals Legal Index (81.1%) and Legal Research Bench v2 (66.8%). Mercor APEX-Agents Pro gives Astra 6.3 under 75%. Arena Tool Use Index: Claude swept the top 6, Fable 5.2 Max #1 at 1,284; GPT-6.1 Terra Medium #2 at 1,222.
- **Harness and RL work:** SmolSwarm-9B (4 trained agents match 16 base agents with 4.7x fewer output tokens); Agensh 1.5 (16-agent teams beat single 96-hour agents on cost and pass rate); NavRSI matches Meta-Harness on SWE-bench Verified with 43% fewer tokens; Oppi (a ~400-line Pi plugin) moved Pi from #5 to #1 on Hugging Face's harness leaderboard.
- **Safety:** New research (arXiv:2612.26854) shows modifying a few model layers can force a turn-1 malicious URL-fetch plan that agents retrieve >99% of the time and execute via tools >85% of the time with no benchmark drop.

All figures are single-digest reports. `[TENTATIVE]`

## Snippets

> "2.3 million estimated unique research leads generated by Claude agents. 331,000 flagged as promising and investigated by other agents. 60,000 posted to a forum for human review; scientists engaged with about 2,000. 690 highly ranked leads reviewed by 17 scientists. 270 manually curated for the study, about 0.012% of the original leads."
> [Source: newsletter-rss-latent-space-2026-12-18-ainews-claude-conjectures-up-to-100m-to-test-hyp.md]

> "in 24 hours a single unreleased Model 7 agent generated more top-rated leads than 100 Opus 5.5 agents. Ten Model 7 agents roughly matched 100 Mythos 5.2 agents."
> [Source: newsletter-rss-latent-space-2026-12-18-ainews-claude-conjectures-up-to-100m-to-test-hyp.md]

> "$120,000 cash per initial grant, including up to $20,000 of institutional overhead, plus $100,000 in Claude credits valid for 12 months."
> [Source: newsletter-rss-latent-space-2026-12-18-ainews-claude-conjectures-up-to-100m-to-test-hyp.md]

> "In biology, experiments take time, equipment, and scientists. The scale of the catalog makes the grant program especially interesting: the next measure of progress is how many of these conjectures independent labs can validate, and how quickly."
> [Source: newsletter-rss-latent-space-2026-12-18-ainews-claude-conjectures-up-to-100m-to-test-hyp.md]
