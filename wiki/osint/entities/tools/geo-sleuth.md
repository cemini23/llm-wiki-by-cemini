---
title: "geo-sleuth — auditable photo geolocation from signage and skyline (MIT)"
type: entity
related:
  - "@osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md"
  - "@osint-wiki/concepts/agent-link-evaluation-gates-v1013.md"
updated: 2026-11-29
maturity: draft
---
## Raw Concept

Surfaced by
@osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md, URL 18,
**Extract** tier. Routed to Atto.

The question this page answers: **where was an undated family photograph taken, and
can we prove it?**

## Narrative

### What it does

An agent skill that estimates a photo's location from visible evidence:

- **Signage text** — Apple Vision plus RapidOCR, both local.
- **Skyline matching** — mountain and hill-town profiles against **AWS Terrarium**
  elevation tiles.
- **Visual feature comparison** — DINOv2, CLIP, and SIFT descriptors.

The output is a set of **auditable location hypotheses** for human review, not a single
confident answer.

### The shape is the value

For genealogy the question is rarely "where is this". It is "is this the same town as
the 1911 record". A tool that returns ranked hypotheses with the evidence attached —
this sign, this ridgeline — lets a researcher confirm or reject. A tool that returns one
answer invites a wrong place name into a tree.

That matches Atto's human-gate invariant: the tool proposes, the person decides.

### The condition

Signage reading and feature matching run locally. The skyline step fetches **AWS
Terrarium elevation tiles**, which are public terrain data.

That is a read of public data, not a send of the photograph. It stays inside Atto's
local-only rule. It must still be stated, because a future reader will assume "local"
means "no network", and this one makes a network call.

If a stricter posture is needed later, the tile fetch can be cached offline for the
regions in scope.

### Phase-0, 2026-11-29

| Check | Result |
|-------|--------|
| Licence | MIT [CONFIRMED — GitHub API] |
| Maturity | 7.8k stars, pushed the day of the check |
| Cloud requirement | partial — public elevation tiles only, no image upload |
| Local gap | atto ships no EXIF or photo-location tooling [CONFIRMED] |

### Status

Extract. Queued for Atto, conditional on the tile fetch being documented.

## Snippets

> An agent skill that finds where a photo was taken.
> [GitHub repository description, retrieved 2026-11-29]

## Dead Ends

- **A single confident location.** It invites a wrong place name into a tree.
- **Calling this "fully local" without the tile caveat.** The skyline step uses network
  terrain data.
