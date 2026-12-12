---
title: Vat Photopolymerization Overcuring and the Penetration-Depth Limit
type: concept
related:
  - sources/arxiv-tilted-vat-photopolymerization-lattice-2612.17221.md
  - concepts/volumetric-additive-manufacturing.md
maturity: draft
updated: 2026-12-12
---

## Raw Concept

Question this page answers: why do small pores close in SLA/DLP parts, and what sets the smallest printable gap?

Opened on the 2026-12-12 ingest of @sources/arxiv-tilted-vat-photopolymerization-lattice-2612.17221.md. This is background for a non-FDM process. It does not describe a filament printer.

## Narrative

### The mechanism

Resin cures by accumulated light dose. Dose adds up across layers, and it also scatters sideways from neighbouring pixels. Inside a confined void the dose has nowhere to leave, so the resin overcures and the pore closes.

The optical limit is the Beer-Lambert penetration depth h_a:

I(z) = I0 exp(-z / h_a).

A common engineering rule sets the minimum printable gap near 2.3 h_a. For a resin with h_a = 85 µm, that predicts a floor of about 196 µm.

### What breaks the rule

The rule assumes stagnant resin. If fresh resin replaces the over-exposed resin in the void before each exposure, dose cannot accumulate. The Purdue group gets there by tilting the vat about 11° for roughly 0.2 g of drainage, and by adding a wait before each layer. They report 20 µm vertical gaps and 40 µm lateral pores at 50% relative density.

### Why an FDM reader should care

The lesson generalises beyond resin: the limit of a small feature is often set by a transport process, not by the nominal resolution. For FDM the equivalent transport problems are cooling, pressure advance and stringing, and the equivalent small-feature failures are gap fill, thin walls and bridging.

Do not carry the numbers across. A 20 µm gap is a photopolymer result and has no FDM counterpart.

### Related non-FDM shelves

- @concepts/volumetric-additive-manufacturing.md — processes that escape the layer entirely.
- This page — layer-wise resin, with a transport fix.

## Snippets

> "the minimum printable gap distance in vat photopolymerization is fundamentally limited by the resin's penetration depth." [Source: arxiv-2612.17221-tilted-vat-photopolymerization-for-high-density.pdf p.6]
