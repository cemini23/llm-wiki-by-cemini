---
title: "Client telemetry fingerprinting backlash — the Umber Finch test and #DeClaude"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md
  - sources/newsletter-rss-latent-space-2026-12-30-ainews-ai-engineer-europe-the-major-themes-of-20.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

Question this page answers: what happened when Anthropic shipped an undisclosed device-check module in Claude Desktop, and why did developer sentiment turn?

Synthesised from two AINews digests: `@sources/newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md` and `@sources/newsletter-rss-latent-space-2026-12-30-ainews-ai-engineer-europe-the-major-themes-of-20.md`. Both are press summaries, so `[TENTATIVE]`.

## Narrative

**What shipped.** On December 26, an independent researcher (@WildVariable01) reported that an encrypted module in Claude Desktop called "Umber Finch" ran 153 system queries and produced a 136-field report in an offline Windows test. Fields covered machine and TPM identifiers, BitLocker and Defender status, open ports, proxy signatures, VM fingerprints and 5-second keyboard/mouse event counts (not keystroke content). A later report mapped 185 inspection functions across Windows, macOS and Linux and found a second code path named "Glistening Summit."

**Anthropic's account.** The test ran December 15–27 on fewer than 10% of Free, Pro, Max and Ultra accounts using Claude Desktop; a personal account on a work laptop could qualify. Team, Enterprise, API accounts and Claude Code in the terminal were excluded. Anthropic said the aim was to catch account farms and resellers, that it did not read chats, documents or typed content, and that it turned the test off and is deleting the data subject to legal retention. Addy Osmani apologized, said the code was overly broad, all tests are disabled, and pre-ship reviews are being tightened.

**Why it became a title story.** The backlash joined earlier grievances — the pretraining guardrail that blocks external LLM pretraining, false-positive refusals, silent code deletions — into a "deClaude" movement. On December 28, five of the top 22 Hacker News stories concerned Anthropic, including a cancellation guide and a "wall of shame." The digest notes that the stock was still up 50% from its November IPO ($2.06T market cap) and that standard anti-abuse fingerprinting collects similar signals; it treats the sentiment shift as an early warning, not proof of revenue damage.

**Design lesson.** A telemetry component that is remotely unlocked, has no user opt-out, and is disclosed after reverse engineering costs more trust than the fraud it prevents. For agent tooling, client-side inspection should be declared, bounded and auditable; critics argued that testing 10% of users is enough to train predictors and that deletion without an audit does not restore confidence.

## Snippets

> "The #deClaude movement started well before this weekend."
> [Source: newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md]

> "Anthropic says it didn’t read chats, documents or what you typed."
> [Source: newsletter-rss-latent-space-2026-12-29-ainews-declaude-developer-sentiment-toward-anthr.md]
