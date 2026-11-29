---
title: "video-explainer — code-rendered explainer videos with local caption alignment (MIT)"
type: entity
related:
  - "@osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md"
  - "@osint-wiki/concepts/agent-link-evaluation-gates-v1013.md"
updated: 2026-11-29
maturity: draft
---

## Raw Concept

Surfaced by
@osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md, URL 2,
**Extract** tier. Routed to FlavorOrigins.

The question this page answers: **how does a static atlas get a video without a video
editor?**

## Narrative

### What it does

Turns a topic, document, codebase, or URL into an explainer video. MIT, 673 stars,
pushed 2026-11-25. Bundles the Inter font under the SIL Open Font License.

The mechanics that matter: scenes are **rendered from code** — HTML, Canvas, WebGL,
Three.js templates — rather than assembled in a timeline editor. Captions are aligned
at word level locally. Source attribution is carried into the render.

### Why it fits FlavorOrigins

The atlas is map-forward: cartridges, boundary maps, GI records, flavour wheels. A
static site explains none of that in motion. An explainer clip of "how the Spirits
cartridge resolves a GI boundary" is the natural top of the funnel for hospitality
study tools and affiliate conversion.

The alternative is a person with a video editor, which costs hours per clip and blocks
on a skill nobody here has practised.

### Why code-rendered is the right shape

A rendered-from-code scene is **regenerable**. When a cartridge updates, the clip
re-renders from the same template with the new data. A timeline-edited video is a dead
artifact the moment the underlying record changes.

That is the same argument as the Astro static build: content is compiled, not hand-placed.

### The dependency caution

Atlas101 currently declares **zero runtime dependencies**. `video-explainer` is a Node
and TypeScript toolchain, so it must run as an **offline build step**, never as a site
dependency. The published atlas stays static HTML.

### Phase-0, 2026-11-29

| Check | Result |
|-------|--------|
| Licence | MIT [CONFIRMED — GitHub API]; Inter font under SIL OFL |
| Maturity | 673 stars, pushed 2026-11-25 |
| Cloud requirement | local render; no upload stated |
| Local gap | Atlas101 ships no video tooling [CONFIRMED — only launch copy mentions video] |

### What to take

The **template structure** and the word-level caption alignment, not the whole
generator. A handful of scenes — cartridge overview, GI boundary resolution, flavour
wheel — covers the funnel.

### Status

Extract. Queued for FlavorOrigins.

## Snippets

> Turn any topic, doc, codebase, or URL into a crisp explainer.
> [GitHub repository description, retrieved 2026-11-29]

## Dead Ends

- **Adding it to the Astro build.** Atlas101 has zero runtime dependencies; this is an
  offline render step.
- **Hand-editing a rendered clip.** It stops regenerating when the cartridge changes.
