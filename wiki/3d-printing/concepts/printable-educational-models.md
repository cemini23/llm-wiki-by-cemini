---
title: Printable educational and accessible models
type: concept
related:
  - sources/tactile-math-atlas.md
maturity: draft
created: 2026-12-06
updated: 2026-12-06
---

## Raw Concept

Question this page answers: what distinguishes a printable model that teaches something from one that merely looks like it does?

## Narrative

### The rule

A render is not evidence. A printed and measured part is evidence. A part held and used by the person it was made for is the only evidence that counts for an educational or accessibility model.

This matters more here than in most printing work, because the artefact's entire purpose is the experience of using it. A bracket that fits is verified by fitting. A tactile graph that has never been touched by a blind reader is a design proposal, however good the mesh.

### Design patterns that hold up

- **Multi-modal by default.** Tactile shape, an audio channel, and a spoken description of the same content. No single channel serves every user, and the redundancy is the accessibility feature rather than a nicety.
- **One layout across a set.** If a learner has to relearn the reading convention for each plate, the cognitive cost eats the benefit.
- **Generated from code, not hand-modelled.** A generator means the set can be corrected and rebuilt. Hand-modelled meshes rot.
- **Split the model licence from the code licence.** The printable artefact is the asset. A separate licence for it makes reuse legible.

### The disclosure standard

For assistive models, state plainly what has *not* been done. The reference example is @sources/tactile-math-atlas.md, whose README says above the fold that nothing has been printed, measured, reviewed by a certified braille transcriber, or tried with a blind or low-vision student — and links the protocol that would change that.

A project that discloses this gap is more trustworthy than one that presents a render as a result, because it has told you where the evidence stops.

### Where this fits here

Nothing in this workspace ships educational models. The value is the pattern: when a printed artefact is for a person rather than a fixture, the acceptance test is a person. The same logic applies to any fixture printed for someone else's hands.

## Snippets

> "Nothing here has been printed and measured, reviewed by a certified braille transcriber, walked with VoiceOver, TalkBack or NVDA by a person, or tried with a blind or low-vision student. Treat the plates as a design proposal." [Source: `DresdenGman/Tactile-Math-Atlas` README, retrieved 2026-12-06]

## Dead Ends

- **Judging an accessibility model by its mesh quality.** Geometry is the cheapest part. Tolerance, dot spacing, layer orientation and reading effort are the parts that decide whether it works.
- **Shipping a model set without a tester.** Without a blind or low-vision reader in the loop, the design is an assertion.
