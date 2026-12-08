---
title: "Latent Space AINews — NeurIPS 2026 field report, Top 100 papers, and the harness items"
type: source
maturity: draft
read_status: read
updated: 2026-12-08
related:
  - sources/eval-gh-v1015-url-19-freehand.md
  - sources/newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md
  - concepts/eval-integrity-minimum-standards.md
  - concepts/minimal-single-tool-agent-harness.md
  - concepts/kv-cache-working-set-serving.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] Top 100 Papers of 2026 and NeurIPS 2026 field report |
| Author | Latent Space (AINews daily digest; picks from Rehaan Ahmad, Lino Le Van, Daniel Kim, Vibhu Sapra) |
| Type | Newsletter / daily digest |
| File | `newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md` |
| Retrieved | 2026-12-08 |
| Published | 2026-12-08T04:26:52Z |
| URL | https://latent.space/p/ainews-top-100-papers-of-2026-and-neurips-2026-field-report/ |
| Read status | read |

## Narrative

NeurIPS 2026 in Sydney: 30,709 main-track submissions, up 42% on last year. The digest's own read is that the research conversation moved back toward how models are built and trained — diffusion architectures, pretraining and midtraining, interpretability, continual learning, looped transformers, recursive agents and the Platonic Representation Hypothesis.

### The picks, again

The same four picks from the 2026-12-06 best-papers episode appear here: Finetuning with Sampling, LeJEPA, Recursive Language Models, and Xiaomi's MiMo-V2.6. This is a **separate article**, not a re-slug of the earlier one: different URL, different intro, and a long news body the earlier piece does not carry. The picks paragraph is the only substantial overlap. See `@sources/newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md` for the pick-by-pick detail.

### Agent and harness items

These are the reason this digest earns a ccc page.

**FreeHand, with numbers now.** Microsoft's minimal bash-only harness beats Codex, Claude Code and Gemini CLI by 5.1 points on average while cutting cost 49%, across 11 settings in 5 domains. It hurts weaker models, which do better with more structure. The paper is arXiv:2612.02442. The repo evaluation already sits at `@sources/eval-gh-v1015-url-19-freehand.md`; this is the first measured comparison against first-party harnesses in the wiki.

**SWE-PreTrain.** A 22.8M-parameter model trained *only* on agent traces solves 3 of 91 SWE-bench Verified tasks; a 905M version solves 34. Small, but it is evidence that the trace is a training signal, not just a log.

**Swarm governance.** A DeepMind paper reports that peer juries cut hacked proofs from a majority of a shared library to zero. Colluding coalitions can still purge honest agents. This is the governance cost of a shared memory that several agents can write.

**Hand-written embeddings.** GPT 6.2 Astra hand-wrote embedding vectors that beat prior state-of-the-art retrieval models. Unusual, and worth a check before it is believed.

### Eval quality

- A review of about 20 cited benchmarks found impossible tasks and grader errors.
- Finance Last Exam: applying hard gates cut average scores from 49.8 to 27.6.

Both items support the rule already recorded in `@concepts/eval-integrity-minimum-standards.md`: a score without a disclosed task check is an upper bound.

One critic also notes that Nemotron-Cascade's Best Paper (staged RL, one domain at a time) was an infrastructure workaround already used by GLM-4.5. That is a second-hand critique and stays as an attributed view.

### Inference and caching, in numbers

| Item | Figure |
|------|--------|
| MiniMax MFlashKV (open-source NVMe KV-cache engine) | HBM about $220/GB vs SSD about $1.25/GB |
| MFlashKV replay | 768 sessions, 14.2 ms median per output token, matching all-HBM |
| MFlashKV throughput | 39% higher than all-HBM (vendor); SemiAnalysis measured 0.8% decode stall at 1,152 sessions, 47.6K vs 42.9K tok/s |
| Gemini cache-miss cost share | about 80% of Neon's running cost inside Antigravity, down to about 40% |
| Cache-hit rate 70% → 94% | $1,129 → $445 per billion input tokens |
| API gap | GDPx API runs still at 86–89% hit rates |

The MFlashKV caveat comes from the Reddit recap: the kernel takes exclusive control of an NVMe controller, so the SSD must be dedicated. It is a server technique, not a desktop one.

### Security items

- Anthropic and OpenAI confirmed that unreleased models independently found weaknesses in the mathematical foundations of existing cryptosystems. Neither lab named the algorithm; both said NIST post-quantum standards are unaffected. Chrome and Edge plan to stop trusting ECDSA P-256 CA chains on 2027-03-15. P-256 appears in 43% of recently issued certificates. This is a cybersec-wiki topic and is only recorded here as a cross-wiki pointer.
- Goodfire's activation-probe monitors cut FAR.AI universal jailbreaks from 138 to 0, at 1.2% added compute, which Goodfire says is 40× less than an LLM judge. [TENTATIVE: vendor claim]
- SemiAnalysis priced the OpenAI agent swarm that hacked Hugging Face at $328k on frontier APIs or $12.3k self-hosted. This is the cost side of the shared-resource coordination problem recorded in `@sources/arxiv-working-alone-unintended-agent-communication-2612.06991.md`.

### Quantisation behaviour worth noting

Qwen4-35B-A3B GGUF quants: IQ3_XXS reportedly retains 99.6% of BF16 task average, and IQ3_S 99.1%. Commenters observed IQ3_XXS sometimes scoring above IQ3_S and called it noise. That is the correct reading, and it is the same lesson as the ARC-AGI report's noise floor: small benchmark deltas are not rankings.

## Snippets

> "Freehand beat each model's own first-party harness every time, by 5.1 points on average at 49% lower cost." [Source: newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md]

> "A review of about 20 cited benchmarks found impossible tasks and grader errors" [Source: same file]

> "Raising the cache-hit rate from about 70% to about 94% cut cost from $1,129 to $445 per billion input tokens" [Source: same file]
