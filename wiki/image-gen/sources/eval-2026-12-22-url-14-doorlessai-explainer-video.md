---
title: "eval 2026-12-22 URL 14 — doorlessai/explainer-video (Watch, code-rendered explainer video)"
type: source
related:
  - concepts/code-proxy-video-control.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | doorlessai/explainer-video |
| Source type | URL — GitHub repository. URL 14 is one section inside the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22) |
| URL | https://github.com/doorlessai/explainer-video |
| Licence | **MIT** via third-party sources (qai.io, bestofai.io, findarepo.com). The SKILL.md frontmatter omits the license key |
| Stars / commits / issues | Fast burst: 1.5k (qai.io, Dec 15), 2.3k (findarepo.com, Dec 16, +992/day), 3,064 (bestofai.io, Dec 17), +4,476 in 16 days (trendshift.io). Last commit 2026-12-14 (adc18b0, 23 commits in 1 active week; v1.0.0 released Dec 4). Issue count NOT FOUND |
| Tier | **Watch** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

An Agent Skill (`skills/explainer-video`) plus a Node.js / Three.js / Canvas local rendering engine. It advertises 132 deterministic animation templates. 32 templates target developer 3D launches, CLI demos and Shorts. Other styles include Vox Maps, Kurzgesagt, Fern and 3Blue1Brown. The engine produces 16:9 and 9:16 1080p MP4 with narration, captions, Foley and -14 LUFS audio at "$0 AI video cost". A third-party caveat notes that agent tokens and local hardware are not free.

The README embeds a promotion for the commercial "Renoise" AI video service ($0.033/s) and instructs `npx skills add doorlessai/explainer-video`. The repo moved from `kaomei/explainer-video` on Dec 15, 2026.

A QAI automated audit (commit 94d8889, Dec 15, 2026) flags a Medium finding: a hidden or unreferenced code file, R33 `scripts/quick-render.sh`. It also notes the missing license field in SKILL.md frontmatter, shell execution, network access and bundled scripts. The evaluation rejects `Mng-dev-ai/explainer-video` and sibling `doorlessai/stickman-video-director` as different repositories.

**Verdict.** Watch; HARNESS NONE; WIKI_ONLY_NO_BRIEF. It is a plausible future marketing-video asset generator: 20s Vox-map-style Shorts for FlavorOrigins spirits or spices, an Atto demo clip, or a Game-Time trailer. It is not a core product gap. The shipped stack is already covered, and Opus 5.6 now advertises native code-driven video generation. Adoption is blocked by the unresolved QAI finding and the 2-week burst maturity. It fails Gate #3 for HARNESS.

Before any future local use: clone manually (never `npx skills add`, see Image 1), inspect `scripts/quick-render.sh` and TTS/network calls, verify zero unexpected outbound endpoints, and compare with native Opus 5.6 code-rendered video.

**Cross-wiki routing.** Image-gen wiki (primary: code-rendered video and motion templates). `@game-dev-wiki` (trailer option). `@ccc-wiki` (skill-audit example alongside Image 1).

**Limits and open items.**

- `[NEEDS VERIFICATION 2026-12-22]` Source audit of `scripts/quick-render.sh`, outbound network/TTS endpoints, and the open issue count.
- The MIT licence is verified via third-party sources only, not from a repository LICENSE file.

## Snippets

> Agent Skill (skills/explainer-video) + Node.js/Three.js/Canvas local rendering engine advertising 132 deterministic animation templates [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 14]

> QAI automated audit (commit 94d8889, Dec 15, 2026) flags "Medium — Hidden or unreferenced code file R33: scripts/quick-render.sh", missing license field in SKILL.md frontmatter (repo-level license is MIT), shell execution, network access, and bundled scripts [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 14]

> MIT-licensed and fast-growing (+4,476 stars in 16 days72), doorlessai/explainer-video is a legitimate marketing-video Watch candidate for future FlavorOrigins, Atto, or Game-Time launches, not an active product-stack gap worth staging a brief today. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 14]

> Before any future local use, manually clone (never npx skills add post-Image 1), inspect scripts/quick-render.sh and TTS/network calls [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 14]
