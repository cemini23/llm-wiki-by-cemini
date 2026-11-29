---
title: "Automotive CAN-bus toolchain — what each layer does, and which licences block"
type: concept
related:
  - "@osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md"
  - "@osint-wiki/concepts/agent-link-evaluation-gates-v1013.md"
updated: 2026-11-29
maturity: draft
---

## Raw Concept

Six of the twenty URLs in the 2026-11-29 batch are automotive or embedded vehicle-bus
tools. The question this page answers: **what is the CAN stack made of, and which parts
can be reused?**

Source: @osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md.

## Narrative

### The six, by layer

| Tool | Layer | Licence | Reuse |
|------|-------|---------|-------|
| `can-utils` | CLI capture and replay | **GPL-2.0 / LGPL / BSD mixed** | No — copyleft |
| `SavvyCAN` | Visual frame inspection, trigger, replay | MIT | Yes |
| `python-can` | Python scripting, log playback | **LGPL-3.0-only** | Careful — weak copyleft |
| `cantools` | DBC and ARXML signal parsing | MIT | Yes |
| `opendbc` | Vehicle CAN signal mappings | **NOT FOUND** | No — all rights reserved |
| `openpilot` | Full driving stack | **NOT FOUND** | No — all rights reserved |

### The layering, for anyone new to this

A vehicle bus carries **frames** — an ID and up to eight bytes. A frame means nothing
until a **DBC file** maps its bits into named signals with scaling and units. So the
work splits cleanly:

1. **Capture the frames** — `can-utils`, `SavvyCAN`.
2. **Decode them into signals** — `cantools`, using `opendbc` maps for a given vehicle.
3. **Script against them** — `python-can`.

An assessment that only captures frames has raw bytes. One that decodes them has
speed, steering angle, and door state.

### The licence finding

This cluster is the cleanest example yet of why Gate 1 reads the whole tree.

- **`can-utils` carries three licences in one repository** — GPL-2.0, LGPL, and BSD.
  The strictest part governs reuse, so nothing from it can be vendored into a shipped
  product. It can still be run as an installed system tool.
- **`python-can` is LGPL-3.0-only** — usable as an external dependency, not vendorable.
- **`opendbc` and `openpilot` show no licence at all.** Default copyright applies. The
  tempting one is `opendbc`, because the signal maps are the expensive part; they are
  also the part that cannot be copied.

Running an installed tool and vendoring its code are different acts. This page records
which is which.

### Where this is useful

The operator lab, for authorised vehicle assessment. Nothing in Priority #1–#3 touches
a vehicle bus, so all six are Context.

The reusable knowledge is the **DBC decode layer** — `cantools` plus a signal map is
enough to turn a capture into evidence.

## Snippets

> Mixed GPL-2.0 / LGPL / BSD — foundational CLI reference for automotive/embedded
> CAN-bus capture and replay.
> [Source: Multi-Wiki Batch Link Evaluation.docx, URL 9]

## Dead Ends

- **Vendoring `can-utils`.** Three licences in one tree; the strictest governs.
- **Copying `opendbc` signal maps.** No licence means no permission.
- **Confusing "installed" with "vendored".** The first is use, the second is copying.
