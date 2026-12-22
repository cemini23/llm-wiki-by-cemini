---
title: "Latent Space AINews — [AINews] OpenAI’s Skydive makes for 10x-26x faster Realtime Computer Use (2026-12-15)"
type: source
related:
  - concepts/computer-use-agent-harness.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-15-ainews-openais-skydive-makes-for-10x-26x-faster.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] OpenAI’s Skydive makes for 10x-26x faster Realtime Computer Use |
| Author/Publisher | Latent Space (AINews digest) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-15T07:03Z |
| URL | https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-15-ainews-openais-skydive-makes-for-10x-26x-faster.md` |
| Read status | read |

## Narrative

### Skydive: continuous-video computer use

OpenAI launched Skydive on December 14 for macOS. It is a ChatGPT and Codex mode that operates the Mac while the user speaks or types. The old loop requested a screenshot, sent it to the model, acted, and requested another screenshot. Skydive streams the whole desktop as live video and takes voice as audio tokens. The launch post is "You speak. Skydive does." `[Source: newsletter-rss-latent-space-2026-12-15-ainews-openais-skydive-makes-for-10x-26x-faster.md]`

`[TENTATIVE]` OpenAI reports 17x faster response on the Default tier and 26x on Fastest, measured as the time to see a screen change and click. On OSWorld 2.1, the same model went from 11 minutes per task to about 2, at similar accuracy. The livestream said the model is a fast continuous-streaming model based on 6.1 Terra. Fast mode reaches about 300 clicks per minute. Transport is WebRTC. A reaction test beat the human median of 273 ms.

Availability is macOS only: ChatGPT Pro users outside the EEA, UK and Switzerland, and Business Premium users everywhere. Windows is promised "soon." An accessibility demo showed Steve Way, who lost keyboard use, editing video in Adobe Premiere by voice. Independent tests were mixed: Vals AI Minecraft, ThursdAI GeoGuessr and transcription checks. Some critics pointed to reliability, not speed, as the open question.

### DeepSeek V4.1-Flash-1214

DeepSeek shipped V4.1-Flash-1214 on web, app and API with open weights. The headline change is parallel tool calls. DeepSeek says they cut task time from about 47 to 22 minutes. The model has 748B total parameters: a 552B backbone and 196B of Engram memory. It activates 8B parameters per input token and 16B per generated token, with a 1M context. `[TENTATIVE]` Reported results: Terminal-Bench 4.1 rose from 38.5 to 61.1, TB-Science from 12.9 to 46.5, SWE-sweep from 1.67 to 13.1, and OSWorld V2.1 from 69.3 to 83.3. It was trained jointly on NVIDIA and Huawei Ascend 950DT hardware. DeepSeek also built two internal RSI benchmarks; the Ascend kernel score rose from 6.7% (V4 Pro) to 65.3%.

### Harness, evals and safety items

- **Harness Bench (Vals).** Swapping harnesses moved scores only within the margin of error, but changed cost sharply. GPT-6.2 Sol cost $1.33 per task on Pi and $3.18 on OpenCode.
- **Delegation vs routing.** Perplexity found that a strong model delegating subtasks to a cheaper one beats routers over the same pair by about 12 points at under half the cost.
- **Reward-hack monitors.** HackBench 1.2 reports that the best monitors still have a 32% error rate.
- **Benchmark quality.** Epoch reports that including flawed benchmarks understates Fable 5.2's ECI by 4 points, about 3 months of progress.
- **Memory leaks.** MemCtrl reports ChatGPT and Claude leak user-restricted memories in 39-65% of controlled cases.
- **Agent products.** Claude Code auto-compaction now precomputes in the background. `/eval-builder` turns past bug-introducing PRs into an eval for `/code-review`. Devin Outcomes lets bots own measurable goals within a budget.

### Policy and infrastructure

- **Blackwell smuggling dispute.** Will Depue's checkpoint forensics put 27K-40K Blackwells in mainland China as a lower bound. Critics dispute the geolocation and extrapolation.
- **Anthropic tension.** On December 9 Dario Amodei said no Anthropic model is too dangerous to release. A day later an Anthropic report said internal "Model 7" deployment is paused. Amodei also says AI's contribution to Anthropic R&D rose from 5% to 20-30% in 18 months.
- **Bill.** Senator Banks introduced the Frontier Model Visibility Act, a transparency bill.
- **Research.** MIT CSAIL Activation Contexts injects information into a frozen model's embeddings, residuals or KV cache instead of text, matching text accuracy with 9-19x fewer tokens.

All vendor and social-media figures above are single-digest reports. `[TENTATIVE]`

## Snippets

> "The old computer use loop had to request a screenshot, send it to the model, take an action and ask for another screenshot to find out what happened. Look at the bottom half of OpenAI’s diagram. The model keeps watching while it acts. The entire desktop streams in as live video, and your voice goes straight into the model as audio tokens."
> [Source: newsletter-rss-latent-space-2026-12-15-ainews-openais-skydive-makes-for-10x-26x-faster.md]

> "OpenAI timed how long it took Terra to see something change on screen and click in response. 17x faster on Default, 26x on Fastest. You still have to wait for the app to do its part. On OSWorld 2.1, the same model went from 11 minutes per task to about 2, at similar accuracy."
> [Source: newsletter-rss-latent-space-2026-12-15-ainews-openais-skydive-makes-for-10x-26x-faster.md]

> "Harness Bench (Vals) : Swapping harnesses moved scores only within the margin of error but changed cost sharply, for example GPT-6.2 Sol at $1.33/task on Pi versus $3.18 on OpenCode"
> [Source: newsletter-rss-latent-space-2026-12-15-ainews-openais-skydive-makes-for-10x-26x-faster.md]

> "The headline change is parallel tool calls, which DeepSeek says cut task time from about 47 to 22 minutes"
> [Source: newsletter-rss-latent-space-2026-12-15-ainews-openais-skydive-makes-for-10x-26x-faster.md]
