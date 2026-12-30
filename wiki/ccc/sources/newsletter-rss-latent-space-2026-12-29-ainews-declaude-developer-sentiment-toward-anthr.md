---
title: "Latent Space — [AINews] #DeClaude — Developer sentiment toward Anthropic hits a new low... as $ANT passes $2 Trillion (2026-12-29)"
type: source
related:
  - concepts/client-telemetry-fingerprinting-backlash.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] #DeClaude — Developer sentiment toward Anthropic hits a new low... as $ANT passes $2 Trillion |
| Author/Publisher | Latent Space (AINews digest) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-29T06:27:20Z |
| URL | https://latent.space/p/ainews-declaude/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md` |
| Read status | read |

## Narrative

### Top story: #DeClaude and the Umber Finch test

The digest opens with a contradiction: $ANT closed at $154 ($2.06T market cap, +50% from the November IPO) and Opus/Sonnet 5.6 are generally seen as SOTA, yet the #deClaude movement is loud enough to be the title story. The editors note that a positive social shift at the end of 2025 preceded the run from $180B to $1.5T, so they take the reverse shift seriously. `[Source: newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md]` `[TENTATIVE]`

On Saturday, @WildVariable01 reported that an encrypted module in Claude Desktop called Umber Finch made 153 system queries and produced a 136-field report in an offline Windows test. Anthropic MTS Addy Osmani acknowledged it, and Anthropic disclosed a small test run December 15–27 on fewer than 10% of Free, Pro, Max and Ultra accounts using Claude Desktop (a personal account on a work laptop could qualify). Team, Enterprise, API accounts and Claude Code in the terminal were excluded. The check collected device identifiers, antivirus status, and whether the user used a VPN or proxy. Anthropic said it did not read chats, documents or typed content, turned the test off, and is deleting the data subject to legal retention.

By Monday, five of the top 22 Hacker News stories were about Anthropic: #1 "Time to DeClaude" (797 points), #3 a tool to find traces of Umber Finch, #4 "Fraude," an Anthropic wall of shame with 26 primary sources and 26 community reports, #20 an unproven accusation that Anthropic stole researchers' work (Martin Steinegger told Yonhap that Anthropic staff emails overlapped with ideas he discussed in Claude), and #22 Addy Osmani confirming the device check (the aim was to catch account farms and resellers). The digest notes that plenty of Windows apps collect similar signals to catch abuse.

### Frontier releases

- **OpenAI BSD conjecture claim:** Greg Brockman announced a claimed proof of the full Birch and Swinnerton-Dyer conjecture with supporting theory: eight new manuscripts on GitHub after a December 19 rank-conjecture release. Mathematicians report two new frameworks, "synthetic arithmetic intersection theory" and "synthetic arithmetic cohomology."
- **Kimi K3.2 Flash:** launched on the Kimi API for coding, reasoning and agentic work with a 1M-token context and native image/video input: $0.30/MTok input, $0.006/MTok cached input, $1.20/MTok output.
- **MAGI-2 Base (SandAI):** open-sourced 482B-parameter (~27B active) video-and-audio model supporting T2V, R2V and I2V; 540p/720p video and 44.1 kHz stereo audio in 16 steps without CFG; day-0 vLLM-Omni support.
- **MOBIUS-1 Flash:** 9B Apache-2.0 loop-transformer decision model; 93.1% on Decision Bench in vendor runs; 70 ms per decision; INT4 weights fit in 6.4 GiB; one 2,000-token read answered 64 questions in 222 ms versus 4.5 s for separate calls.
- **Robotics:** Unitree open-sourced Dex5-S pen-spinning and teleoperation skills; vLLM-Omni added day-0 support for Dexmal DM1-Flash; Hypa reported 62.3% on RoboDojo-Sim. Unverified leaks claimed an upcoming Grok 4.8 checkpoint between Opus 5.5 and 5.6.

### Evals, local models, inference and research

- GPT-6.3 Astra (max) recreated 42/200 large software projects from scratch on ProgramBench; Opus 5.6 took #1 on InferenceBench as the first model to write megakernels. On BB Arena (100 zero-source environments), Opus 5.6 led at 44/100 despite 38 refusals; DeepSeek-V4.1-Flash-1214 scored 37/100 with zero refusals.
- Unsloth released Dynamic v3.5 GGUFs for Qwen4-35B (16 GB RAM). Daniel Han flagged time-limit bias in agent evals: Terminal-Bench 2.1 jumped from 30.6% at 50 tok/s to 49.4% at 200 tok/s. Salvatore Sanfilippo called Mistral 5 Nano preview the strongest <100B model he has tested. DeepSeek-V4.1-Flash-1214 closed 2026 as the #2 open-weight model on Agent Arena (1154 pts, $0.16 median task cost).
- Serving: MiniMax M4 (2.74T total / 66B active) hit ~900 tok/s/user on GB300 NVL72 for a single session and 130+ at 960 concurrent sessions; SGLang reached 174.6K tok/s/GPU at 2,432 sessions. Zyphra ZOE served GLM-5.3 on MI300X with 3.0x faster generation, 6.0x lower p90 TTFT and 4.0x revenue per GPU-hour versus stock SGLang.
- Compression and on-device: a developer ran Qwen4-35B-A3B over 1,016,824 tokens locally on a Galaxy Z Fold 8 NPU, keeping 10.2 MB of active KV cache on the NPU and streaming cold history from UFS 4.0 (~0.7 s reload). Miles Cranmer used GPT-6.3 Astra and PySR to find a 154-byte MNIST classifier (weights included) at 95% accuracy.
- Harness post-training: Hugging Face released Qwen4-35B-A3B-dsh-adapted for DeepSeekHarness (33–41% fewer output tokens at low/high effort). A paper evolving five harness modules across 10k MCP tasks raised solve rates from 52.4% to 79.5% and lifted Qwen3.6-27B on SkillsBench from 49.26 to 62.92. An AWS study found verifiers returning computed values plus diagnosis fixed 35/35 numerical errors versus 0/35 for flag-and-advice feedback.
- 2026 milestones: Sebastian Raschka counted 102 open-weight LLM releases. DeepSeek engineers reported Huawei attention kernels past 98% tensor utilization. SemiAnalysis counted quarterly model releases doubling twice: 61 in Q2, 118 in Q3, 228 in Q4 across 88 companies; median named size fell from 12B in 2025 to 2B in Q4; Anthropic's nine-month compute spend rose from $4.4B to $18.8B.

### Developer tools, telemetry and policy

- Codex Cloud added live iPhone and iPad app building and previews without Xcode; Google AI Studio teased free deployment from any coding agent; Perplexity's coding harness crossed 3T tokens in 10 days and made DeepSeek V4.1 Flash and Amazon Ergo 1.0 free orchestrators through January 31; T3 Code passed 1M users; Pi Roam community plugins reached ~1,499 repos; Harvey reported 63% DAU/MAU and >250T tokens processed.
- Umber Finch detail: 153 system queries and a 136-field payload covering machine/TPM identifiers, BitLocker/Defender status, open ports, proxy signatures and 5-second keyboard/mouse event counts (without keystroke content). Prominent engineers uninstalled Claude Desktop; vx-underground called the queries standard anti-abuse fingerprinting.
- Guardrails: a Foldseek patent dispute (Anthropic allegedly used Martin Steinegger's tool to find DNA-cutting enzymes while Claude blocks his vaccine-design prompts); Clément Delangue said frontier API guardrails blocked his team while defending against a 17,000-action AI agent attack, forcing an open-source model.
- Policy: the bipartisan TRACE Act (H.R. 11301) would require KYC details for downloads of models from China, Russia, Iran or North Korea, plus derived artifacts (GGUF, fine-tunes, merges), with fines up to $50,000 per platform violation; Yann LeCun warned it would effectively kill open-source AI. Singapore prosecutors filed criminal charges against Megaspeed in the Nvidia GPU diversion case. Nathan Lambert noted Chinese labs remain severely compute-constrained while OpenAI researchers reportedly access ~5,000 H100-equivalents on demand.

## Snippets

> "On Saturday, @WildVariable01 reported that an encrypted module in Claude Desktop called Umber Finch made 153 system queries and produced a 136-field report in an offline Windows test."
> [Source: newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md]

> "Anthropic says it didn’t read chats, documents or what you typed."
> [Source: newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md]

> "This is a weird headline to write with $ANT closing at $154 ($2.06T mkt cap, +50% from the Nov IPO)"
> [Source: newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md]

> "Greg Brockman announced a claimed proof of the full BSD conjecture along with supporting theory development"
> [Source: newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md]
