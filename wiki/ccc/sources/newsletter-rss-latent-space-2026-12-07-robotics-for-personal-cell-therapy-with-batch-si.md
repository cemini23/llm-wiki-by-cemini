---
title: "Latent Space — robotics for personal cell therapy, batch size = 1 (Fred Parietti, Multiply Labs)"
type: source
maturity: draft
read_status: read
updated: 2026-12-08
related:
  - concepts/agentic-robotics-harness.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Robotics for Personal Cell Therapy with batch size = 1 — Fred Parietti, Multiply Labs |
| Author | Latent Space (interview with Fred Parietti, cofounder and CEO, Multiply Labs) |
| Type | Podcast episode notes |
| File | `newsletter-rss-latent-space-2026-12-07-robotics-for-personal-cell-therapy-with-batch-si.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-07-robotics-for-personal-cell-therapy-with-batch-si.md` |
| Retrieved | 2026-12-08 |
| Published | 2026-12-07T22:44:03Z |
| URL | https://latent.space/p/multiply/ |
| Read status | read (show notes only; the video is not transcribed here) |

## Narrative

An interview about manufacturing economics. A batch of tablets is five million units; a personalised cell therapy is a batch of one, so the patient carries the full cost of the technician's time. Fred Parietti wants a treatment that costs as much as a house to cost as much as a car, with $50,000 as a stated goal.

**Robot shape.** Two arms, wheels, and vertical travel for the arms. No legs, because the room has no stairs.

**The data argument.** This is the only part with any general interest. Multiply hand-codes most of the work. Learning from demonstration pays for **the last 5–10% of unusual tasks**. Two constraints shape how the demonstrations are collected:

- A joystick gives rich data, but it changes the behaviour you want to learn, and a busy scientist will not repeat one task a thousand times.
- A camera captures less information and lets the expert work as usual. Parietti takes that trade. He says 5–10 demonstrations can be enough.

**Pricing.** Multiply charges for usage, so it holds a stake in how many patients its customers can serve.

### Honest assessment

There is **no agent-tooling content** in this episode. It is industrial robotics, pharma manufacturing and pricing. It does not discuss LLM agents, harness design, tools or evaluation.

It is kept in ccc as a wiki-only record for one reason: the demonstration-data trade-off (instrument the expert, or let the expert work normally) recurs in agent trace collection, where the same choice appears as "record with a harness hook" versus "ask the user to narrate". No claim is made that the two are the same problem.

### Two slugs, one episode

The same episode was captured twice on 2026-12-07 with identical publish timestamps:

- `/p/multiply/` — this page's URL, the richer capture.
- `/p/how_to_build_a_factory_for_one_patient_fred_parietti_multiply_labs/` — file `newsletter-rss-latent-space-2026-12-07-how-to-build-a-factory-for-one-patient-fred-pari.md`.

No second page was created. One episode, one page. This is the fifth such re-slug recorded in ccc, after the Outlier Weekly "874 expressions" piece, the Grok Bot and ODE pairs, and the 2026-12-06 NeurIPS preview.

## Snippets

> "Ferraris should be rare. Cell therapy should not be rare." — Fred Parietti [Source: newsletter-rss-latent-space-2026-12-07-robotics-for-personal-cell-therapy-with-batch-si.md]
