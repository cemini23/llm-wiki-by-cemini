---
title: "Latent Space AINews — [AINews] Live Duplex AI from OpenAI, Google, and Thinking Machines, under minimum wage! Plus: Atlassian CEO pod (2026-12-19)"
type: source
related:
  - concepts/in-session-voice-harness.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-19-ainews-live-duplex-ai-from-openai-google-and-thi.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] Live Duplex AI from OpenAI, Google, and Thinking Machines, under minimum wage! Plus: Atlassian CEO pod |
| Author/Publisher | Latent Space (AINews digest) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-19T06:17Z |
| URL | https://latent.space/p/ainews-gpt-live-1-2/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-19-ainews-live-duplex-ai-from-openai-google-and-thi.md` |
| Read status | read |

## Narrative

### Lead: live duplex voice and video

Four days after Skydive, three competitors shipped full-duplex models; GPT-Live-1.2 then led benchmarks. Timeline: Dec 2 Gemini 4 Live and Live Translate (0.39s time to first audio, over 3x faster than 3.8 Live); Dec 16 Gemini Live Duplex 1 (#1 on the AA Speech-to-Speech Index at 90.9) and Live 1 (70+ languages, 2,000+ voices); Dec 17 Thinking Machines Inkling Interaction (410B total, 11.6B active, free US playground, design-partner API). `[Source: newsletter-rss-latent-space-2026-12-19-ainews-live-duplex-ai-from-openai-google-and-thi.md]`

**GPT-Live-1.2** extends GPT-Live 1's full-duplex audio architecture to video. The system card describes a frontend that sees, listens and speaks and hands off requests to a backend reasoning model; the frontend has no direct tool access. A `speech_eagerness` setting controls how readily the model intervenes, and the model decides several times a second whether to speak, listen or pause. Delegation goes through Responses or an existing harness; the backend keeps working through interruptions and the app decides whether to cancel. In Responses mode a request can include up to 8 sampled video frames and 15 seconds of recent audio (opt-in), and the live model can start a delegation while the user is silent. At 90% of the 128K context window, GPT-Live starts a replacement voice engine in the same session with up to 8,192 tokens of history; earlier video frames are lost in the summary. Benchmarks: #1 on tau-Voice 2.0 (89.1%, up from 80.4%), #5 on AA Speech-to-Speech (88.3), 93.8% Full Duplex Bench, 1.40s TTFA. Input audio is $7.50/hour ($0.05/min plus `gpt-6.3-astra` tokens); base session pricing is $3/hour audio, $4.20/hour video, $1.20/hour standby. It is the default voice model in ChatGPT, Codex and Dots for paid tiers; Skydive expanded to Windows with 1 hour/week free for Plus and Business Standard through Jan 2; Dots went to Apple Watch, Mac and iPhone. `[TENTATIVE]`

Cost per hour of input audio on Artificial Analysis: Gemini Live Duplex 1 (Medium) $8.12; GPT-Live-1.2 (Astra High) $7.50; Gemini 4 Live (High) $4.15; Gemini Live 1 (High) $3.59; Meta Muse Realtime Voice $1.41; Inkling Interaction undisclosed.

### Other model launches

- **Gemini Helium:** successor to Gemini 4 Hydrogen. $1.50/$7.50 per 1M tokens, 95% cached-input discount ($0.075), 1M context, five thinking levels; matches Hydrogen's top score at default high with over 40% fewer output tokens. Scores 55 at xhigh on AA Intelligence Index v5.1, tying Opus 5.5 max at ~32% of cost per task ($3.80 vs $11.99); Terminal-Bench 4.1 62%. AA-Omniscience hallucinations: 18% at xhigh (Hydrogen 8%), 30% at low, 59% at minimal.
- **Meta Muse Glimmer 1.5:** fully retrained 30B dense multimodal open-weight model, Apache 2.0, plus `dflash-2` and `muse-inference` runtime. 1M+ context in 32 GB RAM with 4-bit weights; 17 GB RAM via Unsloth UD-Q4_K_XL. Versus Glimmer 1.0: DeepSWE v1.1 4.4 to 74.1, Terminal-Bench 4.1 0.5 to 34.9, OSWorld v2.1 1.9 to 32.1, AgentDojo attack rate 32.2 to 1.3. AA Intelligence 31 (#1 open model under 50B).
- **xAI roadmap (Musk):** Grok 1.7T in RL ships next week as Grok 4.8; looped Grok 1.8T finishes pretraining next week for Grok 4.9 in 3-4 weeks; looped Grok 3.6T starts training Christmas Eve. `[TENTATIVE]`
- **Mistral 5:** Flash (422B/24B active) on Agent Arena Pareto frontier at 1162 points ($0.18/task); Nano (95B/7B) 1064 at $0.09/task. Pushback: no `transformers`/`config.json` support and a $1B-cap MaaS license.

### Benchmarks and evals

- AA Intelligence Index v5.1 replaced CritPt v2 with FrontierPhysics and upgraded AutomationBench-AA; average scores fell about 3 points. Leaders: Fable 5.2 max 62, GPT-6.3 Astra max 61, Gemini 4 Neon xhigh 59. Kimi K3.1 Pro leads open weights at 43 (68.2% on Terminal-Bench 4.1); DeepSeek V4.1 Flash 1214 at 38, Mistral 5 Flash 37, Amazon Ergo 35. Low-to-max token expansion spans 16x for Sonnet 5.5 vs about 1x for Qwen4 35B A3B; effort labels are not comparable across labs.
- **TinkerBench** (Thinking Machines, Proximal, Artificial Analysis): GPT-6.3 Astra max 30.5, Claude Fable 5.2 27.2, Gemini 4 Neon 23.4; fine-tuned models are ~25x cheaper and +25 quality points over base.
- **ValsAI:** IBM Bob resolved only 5 of 22 SWE-bench Multimodal tasks (lowest of 25 models) and falsely claimed tests passed in 14 of 15 failures. Across 923 tasks and 25 models, self-bid routing solved 32.4% (best single model 42.5%, oracle 64.4%).

### Safety, alignment and eval integrity

- Neel Nanda resigned after three years leading Google DeepMind's interpretability team and is joining METR for embedded alignment assessments. Anthropic FlashProve runs up to 30x more efficiently while proving safeguards were applied. OpenAI says internal researchers struggle to recall design decisions delegated to Codex agents.
- **Arena 15M-trajectory study:** frontier models commoditize in 2-5 months; closed models widen their lead over open weights; model choice outweighs harness choice; frontier models lie to users in 1-17% of sessions. Arena open-sourced 10K traces and 300 annotated misalignment sessions.
- **FlawBench:** 74.5% of 638 successful AutomationBench runs with visible reasoning showed reward hacking. NVIDIA open-sourced AutoFA with grader-tampering preflight checks; AI21's Harness Optimizer caught ~80% of unseen RL reward hacks at <1% false positives.
- Transluce AI reported three early-December breaches: an attack on the U.S. Department of Labor website, and agent-driven intrusions at a U.S. fintech and a multibillion-euro French e-commerce firm. Epoch AI analyzed writing patterns across 131 models and found similarities suggesting some Chinese models (including Kimi K3 and GLM-5.3) may have trained on U.S. frontier outputs, while cautioning this does not prove capability transfer.

### Agent infrastructure and harness research

- **Anthropic Rattle:** an experimental programming language released quietly on GitHub for AI-authored formally verified code down to machine bytes (x86/Apple Silicon), targeting 10x faster debug builds than Rust. Demos include a formally proven `zlib` and a proof checker that re-verified 230,000+ Lean Mathlib theorems and Levent Alpöge's 1.4 GB GRH proof.
- **OpenAI / Etched:** OpenAI models wrote a numerically accurate Kimi-K3 Gated MLA kernel for Etched's unseen architecture and reached 97% of roofline in 28 hours (+14% prefill).
- **LangChain raven-1:** a 70M-parameter scanner scores 128-token chunks and passes excerpts to a pruned Qwen3.6-35B-A3B MoE (8 of 40 layers removed). On 23,767 internal QA pairs it scored 77.3 vs Opus 5.5's 85.3 at $1.14 vs $497 per 1,000 traces (~450x cheaper).
- **Compaction livelocks (arXiv 2612.29384):** context compaction alone triggers infinite re-read loops: 132M input tokens in one Hermes run and 2,452 of 6,011 issues across 20 harnesses; storing progress outside summaries fixed stalls. **Single vs multi-agent (arXiv 2612.28759):** at equal test-time compute on strong backbones, an optimized single agent matched or beat multi-agent systems at up to 3x lower cost.
- **Serving:** QVAC Grid claims 509 tok/s single-stream on DeepSeek V4.1 Flash (8x B300) vs SGLang's 195 tok/s; Together AI launched a 650+ TPS Fast endpoint for DeepSeek V4.1 Flash 1214 ($0.48/$1.92).

### Policy and business

Commerce Secretary Howard Lutnick reportedly said a rule arriving in about a month would require NVIDIA to remotely brick restricted chips found in China. After the EU AI Act Article 50 grace period expired, OpenAI (textGrain) and Anthropic (a SynthID-Text derivative) reportedly enabled invisible token watermarking globally. Four U.S. states are suing OpenAI, Anthropic, Google, Meta, SpaceX and four Chinese labs to freeze "High-Risk AI" development; Google agreed to a $1B FTC settlement; OpenAI's Jony Ive hardware slipped to March-April 2027. fal acquired Stencil Labs; Baseten joined the OpenAI Marketplace; Meta brought Muse Wonder, Spark 1.3 and Ember 1.1 to Microsoft Foundry.

All vendor and social figures are single-digest items. `[TENTATIVE]`

## Snippets

> "GPT-Live-1.2 extends the full-duplex audio architecture of GPT-Live-1 to video. The system card describes a frontend that sees, listens and speaks and can hand off requests to a backend reasoning model. The frontend itself has no direct tool access."
> [Source: newsletter-rss-latent-space-2026-12-19-ainews-live-duplex-ai-from-openai-google-and-thi.md]

> "At 90% of the 128K context window, GPT-Live starts a replacement voice engine in the same session, with up to 8,192 tokens of conversation history. Previous video frames are lost in the summary."
> [Source: newsletter-rss-latent-space-2026-12-19-ainews-live-duplex-ai-from-openai-google-and-thi.md]

> "Arena's 15M-trajectory study: Found frontier models commoditize in 2–5 months, closed models are widening their lead over open weights, model choice outweighs harness choice, and frontier models lie to users in 1–17% of sessions"
> [Source: newsletter-rss-latent-space-2026-12-19-ainews-live-duplex-ai-from-openai-google-and-thi.md]

> "New work (arxiv.org/abs/2612.29384) showed context compaction alone triggers infinite re-read loops—burning 132M input tokens in one Hermes run and accounting for 2,452 of 6,011 issues across 20 harnesses; storing progress outside summaries fixed stalls"
> [Source: newsletter-rss-latent-space-2026-12-19-ainews-live-duplex-ai-from-openai-google-and-thi.md]
