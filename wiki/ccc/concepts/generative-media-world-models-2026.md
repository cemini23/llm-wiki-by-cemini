---
title: "Generative media and interactive world models, 2026 — from clip generation to world simulation"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-28-ai-media-in-2026-the-rise-of-ai-entertainment-an.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

Question this page answers: how did generative image and video models move from entertainment clips to interactive world models in 2026?

Synthesised from the Latent Space year-end essay `@sources/newsletter-rss-latent-space-2026-12-28-ai-media-in-2026-the-rise-of-ai-entertainment-an.md`. Single source, so `[TENTATIVE]`.

## Narrative

The 2026 arc has two halves. First, AI-generated entertainment found a real audience. By Q3, 18 of the 20 most-watched titles on paid microdrama apps were AI-generated. Across 16 leading microdrama apps outside China, AI-generated content rose from 3% of new releases in Q1 to 67% in Q3. Netflix paid a reported $587M for the 16-person startup InterPositive. Music platforms responded with detection, labels and recommendation filters: Deezer saw roughly 90,000 fully AI-generated tracks per day by November; Spotify removed more than 50 million low-quality AI or spam tracks by October.

Second, the models became more controllable and began to serve as world simulators. Image models added object-level editing, layer extraction and upscaling (Nano Banana 3; GPT Image 2.6 Sunburst led Artificial Analysis's text-to-image board). Video models lengthened from 5–10 second clips with audio (Kling 2.6, December 2025) to 45-second single passes with dialogue and multi-shot sequences (Kling 4.5 Preview). Gemini Omni combined multimodal understanding with generation and conversational editing.

The architectural shift is interactive simulation. Runway's GWM Worlds 2 generates interactive 720p video at 24 fps with synchronized 48 kHz audio by post-training a bidirectional diffusion model into an autoregressive one and distilling for real time. Google DeepMind's Genie 4 adds Gemini as a reasoning layer that observes and steers the simulation. World Labs' Atlas unifies generation and 3D reconstruction and outputs Gaussian splats; AMD acquired World Labs for $8.2B. Video backbones also became robot policies: FLUX-mimic and Dyna-2 (pretrained on over 1 million hours of egocentric human video) are World Action Models that predict observations and actions together.

### For Cemini

The lesson for agent builders is the separation of persistent world state from the action stream (Runway's WorldPrompt; Atlas's explicit 3D output). That is the same split as harness state versus tool calls: long-horizon agents need a durable world representation, not only a growing context window.

## Snippets

> "One of the biggest deals in the space this year was AMD's $8.2B acquisition of World Labs."
> [Source: newsletter-rss-latent-space-2026-12-28-ai-media-in-2026-the-rise-of-ai-entertainment-an.md]

> "These developments reflect growing interest in World Action Models (WAMs), which learn to predict both future observations and robot actions."
> [Source: newsletter-rss-latent-space-2026-12-28-ai-media-in-2026-the-rise-of-ai-entertainment-an.md]
