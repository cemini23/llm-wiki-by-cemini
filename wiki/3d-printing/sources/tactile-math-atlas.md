---
title: "Tactile Math Atlas — 3D-printable maths plates for blind and low-vision students"
type: source
related:
  - concepts/printable-educational-models.md
  - "@osint-wiki/sources/deep-multi-wiki-url-eval-2026-12-06.md"
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Tactile Math Atlas |
| Repository | `DresdenGman/Tactile-Math-Atlas` |
| Licence | **MIT**, plus a separate `LICENSE-MODELS.md` for the models |
| Stars | 1 |
| Created | 2026-12-03 |
| Language | Python |
| Location | GitHub, audited 2026-12-06 — no bulk copy held; see `cemini-egress-fi:/opt/cemini-bulk/research/osint/Deep Multi-Wiki URL Evaluation.docx` for the submission |
| Read status | skimmed (README and file listing) |

## Narrative

### What it is

Twenty-eight 3D-printable plates and four swap-in tiles that make mathematical graphs readable by hand, audible left to right, and explainable aloud. The coverage runs from `y = x` to the Riemann zeta function, with plates for AP Calculus, AP Statistics, and what a 90% forecast interval actually promises.

Every plate shares one layout, carries a spoken tour, and has a tone file that plays the curve. One command rebuilds every file from code — the meshes are generated, not hand-modelled.

### Why it is worth a page

This is a genuinely considered accessible-design project in a domain the printing wiki already covers: fabricated objects whose value is entirely in whether a person can use them. The multi-modal design — touch, sound, and speech for the same content — is the right pattern for accessibility work, because no single channel serves every user.

It also ships a `CITATION.cff`, a `NOTICE.md`, and a separate `LICENSE-MODELS.md`. Splitting the model licence from the code licence is a practice worth noting: the printable artefacts are the asset here, not the generator.

### The README is unusually honest, and that is the most transferable part

The project states plainly, above the fold, that every picture on the page is a render of a mesh rather than a photograph of a print, and that **nothing has been printed, measured, reviewed by a certified braille transcriber, walked with VoiceOver, TalkBack or NVDA, or tried with a blind or low-vision student.** It carries a `docs/USER_TESTING_PROTOCOL.md` describing the plan, and asks the reader to treat the plates as a design proposal until a real test is recorded.

That is the correct disclosure for assistive hardware, and it is rare. A model that has not been held by the person it is for has not been validated, however good the mesh looks. Compare this with any project that presents a render as a result.

### What it is not

- **Not tested.** By the author's own statement. Do not cite it as an accessibility success.
- **Not mature.** One star, three days old at audit.
- **Not a product link.** No Cemini project needs tactile maths plates. The value is methodological.

## Snippets

> "Every picture on this page is a render of a mesh, not a photograph of a print. Nothing here has been printed and measured, reviewed by a certified braille transcriber, walked with VoiceOver, TalkBack or NVDA by a person, or tried with a blind or low-vision student." [Source: `DresdenGman/Tactile-Math-Atlas` README, retrieved 2026-12-06]

> "A graph you can read with your hands, hear left to right, and have explained aloud." [Source: same README]

## Dead Ends

- **Reading the render as evidence of printability.** The author says it is not. Tolerance, layer adhesion and braille dot geometry are all unmeasured.
- **Treating a tactile model as validated without a blind or low-vision tester.** The project's own protocol is the standard to hold it to.
