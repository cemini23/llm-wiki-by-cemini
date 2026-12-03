---
title: "Latent Space — How Canva competes in the AI era: models, evals, MCP"
type: source
related:
  - concepts/harness-agnostic-agent-distribution.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-03
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How Canva Competes in the AI Era: Models, Evals & MCP |
| Interviewee | Stef Corazza, Head of AI Research, Canva |
| Publisher | Latent Space |
| Published | 2026-11-30 |
| File | `newsletter-rss-latent-space-2026-11-30-how-canva-competes-in-the-ai-era-models-evals-mc.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-11-30-how-canva-competes-in-the-ai-era-models-evals-mc.md` |
| URL | https://latent.space/p/canva/ |
| Read status | skimmed (full RSS body) |

## Narrative

A short vendor interview. The useful part is the product-surface argument, not the model marketing.

### Scale and pressure

Canva had 260M monthly active users at the end of 2025 and is worth roughly $33B, about three times Figma. It is under competitive pressure from frontier labs, which now ship design tooling directly.

### Three model moves

- **Craft** — an image generation and editing model, built from scratch, project start at the end of 2025. It plans a layout as a **scene graph** with spatial and hierarchical relations, then runs diffusion to pixels.
- **Brush** — a vision-language model for design editing, built on an **unnamed open-weights base** that Corazza says changes frequently.
- **No video model from scratch.** Canva pairs with external video models instead, for example Seedance 2.5 from ByteDance, reached through MCP.

All figures are single-source. `[TENTATIVE]`

### Evals as part of the model

Corazza's line is direct: "sometimes people think you build the model and then you build the evals… actually the evals are an integral part in building the model". Craft uses a **nine-part design rubric** that includes readability and contrast, and that rubric feeds training.

That is the same claim made by the human-steered autoresearch paper from a different angle: the grader is part of the system, and improving the grader changes the result.

### Cost position

DesignArena lists Craft at 3 cents per image, against $0.053 for OpenAI's leading image models and $0.035 for Microsoft MAI-Image-2.7. Craft launched fourth on the DesignArena image leaderboard and has since fallen to twelfth. Corazza's counter-argument is that the spread across the top ten models is now smaller than the spread in human taste.

### The distribution move

Canva made its MCP generally available and states that MCP and API expose the **same functionality** as the user-facing product. That accepts the loss of first touch: an agent may reach Canva without the user ever opening Canva.

### Fit here

- A clean example of a SaaS product becoming an agent-reachable surface with product parity.
- Weak fit otherwise. There is no harness work to adopt.

## Snippets

> "Sometimes people think you build the model and then you build the evals. But actually the evals are an integral part in building the model, because it's a constant feedback loop." [Source: newsletter-rss-latent-space-2026-11-30-how-canva-competes-in-the-ai-era-models-evals-mc.md]

> "There's no difference in terms of functionality" between MCP or API and the user-facing product. [Source: same]
