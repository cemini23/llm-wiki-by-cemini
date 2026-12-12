---
title: "eval 2026-12-12 File 2 — ai-ugc-guide-skill .md (AI UGC video playbook, Context)"
type: source
related:
  - concepts/character-dna-templates.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | ai-ugc-guide-skill .md (skill name: ai-ugc; "The AI UGC Guide" by @maxxmalist) |
| Source type | Uploaded file — Markdown skill and prompt playbook, evaluated in the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | `uploaded:ai-ugc-guide-skill .md`. References https://vidlab.ai/SKILL.md and affiliate links for VidLab and GetHookd |
| License | **Not found.** No SPDX licence. The file contains commercial affiliate referral links |
| Stars / commits / issues | Not applicable. Standalone Markdown skill; December 2026 pricing vintage |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document) |

## Narrative

A prompt and production playbook for phone-filmed AI UGC video ads. It uses Nano Banana 3
at about $0.03 per image and Seedance 2.5 through the VidLab API with `VIDLAB_API_KEY`.

December 2026 pricing in the guide: 480p draft $0.09 per second, 720p $0.21 per second,
1080p $0.52 per second, with failed runs unbilled. The vidlab.ai homepage lists Seedance
2.5 from $0.059 per second. VidLab's own agent skill specifies `max_cost_usd` and
idempotency keys.

### Techniques worth keeping

1. **Anti-AI-gloss realism.** Ask for pores, uneven skin, flyaway hairs, sweatshirt lint, a
   lived-in room, a sharp deep-focus background and flat phone auto-exposure. Do not use
   "beautiful", "flawless", "cinematic" or "8K".
2. **Identity and object locking.** Make one master photo into a six-panel character sheet
   (full-body front, side and back; face front, profile and three-quarter) plus a four-view
   product sheet (front, three-quarter, side, top-down). Pass these in reference mode, not
   locked first-frame mode, which the author reports Seedance 2.5 rejects.
3. **Short four-part video prompt, under 250 words.** Bind the `@Image` and `@Video` roles
   and state what not to copy from a performance reference. Match the camera geometry to
   the photo in one continuous take. Give the exact spoken script at about three words per
   second, with a 0.5 s end stillness. Add explicit negatives: no music, no subtitles, no
   logos.
4. **Real screen-recording injection.** Attach a real app recording as `@Video 1`, or
   composite onto a dark screen in edit, instead of letting the model invent a user
   interface.
5. **480p first.** Draft at 480p, run a timestamped transcript QA gate against a skeptical
   viewer, and keep a single-variable A/B variant folder (`PIPELINE.md`). Keep truthfulness
   and AI-disclosure reminders.

### Why Context

- **Paid cloud dependency.** Nano Banana 3 and Seedance 2.5 are paid proprietary APIs. An
  agent that calls `VIDLAB_API_KEY` without a `max_cost_usd` guard can spend money without
  a ceiling.
- **No licence.** The file declares no SPDX licence and carries affiliate links. Do not
  install it as a global skill.
- **No harness leverage.** It does not improve coding, routing or code QA across projects.
- **Brand risk.** Synthetic UGC actors on a high-trust, ad-free product need clear AI
  disclosure and real product footage.

Index the distilled prompting patterns only, with the affiliate links removed. The
reference-sheet method is the one idea with general value; see
`@concepts/character-dna-templates.md` for the identity-anchor technique it extends.
