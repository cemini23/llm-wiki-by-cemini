---
title: "Rigid-Panel Animatronic Mouth for Animation (arXiv:2612.13795)"
type: source
tags: [paper, animatronics, fabrication, hard-surface, design, 3d-printing]
keywords: [rigid panels, visemes, Will Cogley, Bottango, Fusion 360, servo, R2-D2]
related:
  - concepts/printed-morphology-robots.md
  - concepts/novice-cad-workflows.md
maturity: draft
read_status: read
updated: 2026-12-12
---

## Raw Concept

- Title: Designing a Rigid-Panel Robot Mouth for Animation and Practical Effects
- Author: Isabel Whelchel (Texas A&M University), capstone project
- Type: arXiv preprint, cs.RO, 2612.13795v1, 8 Dec 2026
- Location: `research to be indexed/3d-printing/arxiv-2612.13795-designing-a-rigid-panel-robot-mouth-for-animatio.pdf`
- Retrieved: 2026-12-12
- Read-status: read

## Narrative

This is a fabrication design case, not a process study. The question is narrow and useful: can a robot mouth form readable human mouth shapes with no flexible skin and no bending material?

### The mechanism

Animatronic faces usually move a silicone skin with internal actuators. Remove the skin and the expression mostly disappears. The author replaces skin deformation with rigid panels that slide over a flexible guide.

The inspiration is the airport baggage carousel and the escalator: a chain of rigid plates follows a track and makes a curve without any plate bending. In the mouth, lip panels attach to a rubber band and are pulled by servos. The curve comes from panel displacement, not from material strain.

An earlier attempt used an auxetic hinge. It moved only in one stretch and one retract direction, so it made an "o" shape and nothing else. That attempt failed the viseme requirement.

### The build

- Baseline: Will Cogley's open-source animatronic mouth. The author widens the model, removes the cat snout proportions and adds a middle actuator on the top and bottom.
- Servos: the original tied both top actuators to one servo. The rebuild drives each actuator independently. The tongue servo is repurposed for the lower jaw.
- Teeth: a pointed "bear trap" shape. The author states that human-like teeth on a non-human face raise the uncanny response.
- Control: Bottango, which imports the Fusion model and runs keyframe animation with Bezier interpolation. This removes the need to write servo code.
- Parts: printed, separated, assembled, with the in-between panels glued to a rubber band.

### Result

- Easy visemes: "aah", "eee", "oh".
- Hard visemes: "mm" (panels meet exactly and cannot compress), "ooh" (panels cannot angle outward), "vuh" (needs a second jaw motion).
- Expressions: snarl and fear work well. Smile and frown need individual cheek-servo control.
- No tongue. "l" and "th" are possible but look wrong.

### Limits

The paper reports no printer, no material, no print settings and no dimensional measurements. It is a single build, evaluated by the author's eye on photographs. It offers no force, life or repeatability data. The viseme assessment is qualitative.

What does transfer is the mechanical pattern: put the bend in a flexible guide and keep the visible surface rigid. For a printed part, that means two material roles in one assembly, and a design that accepts sliding clearance. It is also a clean example of CAD choice mattering: the author moved from Maya to Fusion because the part had to move and print. [TENTATIVE — one source, no process data]

## Snippets

> "The solution takes inspiration from everyday machines like escalators and airport baggage carousels, where rigid panels move along a flexible base to create curved shapes without bending themselves." [Source: arxiv-2612.13795-designing-a-rigid-panel-robot-mouth-for-animatio.pdf p.1]

> "The auxetic structure is only really able to move in two directions, one stretching motion and one retracting motion, which results in the middle hole creating a shape similar to a human mouth making an 'o' shape." [Source: arxiv-2612.13795-designing-a-rigid-panel-robot-mouth-for-animatio.pdf p.8]

## Dead Ends

- Auxetic hinge mouth. It made one "o" shape and nothing else. The author discarded it. Keep the result: a two-state hinge is not a viseme mechanism.
