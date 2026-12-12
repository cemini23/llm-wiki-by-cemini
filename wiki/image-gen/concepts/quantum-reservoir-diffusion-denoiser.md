---
title: Quantum Reservoir Computing as a Diffusion Denoiser
type: concept
related:
  - sources/arxiv-quantum-reservoir-diffusion-denoiser-2612.15362.md
maturity: draft
updated: 2026-12-12
---

## Raw Concept

Question this page answers: can a fixed quantum system replace the trained neural denoiser in a diffusion model?

Opened on the 2026-12-12 ingest of @sources/arxiv-quantum-reservoir-diffusion-denoiser-2612.15362.md. Verdict at the top: a real method on quantum-state data, a curiosity on images.

## Narrative

### The architecture

Reservoir computing separates a fixed, complex feature map from a cheap trained readout. Put a quantum circuit or annealer in the feature-map slot, and the trained part is one ridge regression. No gradient flows into the quantum device.

In a diffusion model the denoiser sees (noisy sample, time step) and predicts the clean sample. A QRC denoiser replaces the network with:

1. Encode the input and the time step into the reservoir. Annealing puts them in local Ising fields. Digital encoding puts them in qubit X and Y components.
2. Run the fixed dynamics. Read spin means and correlations, or Pauli expectations.
3. Fit a linear ridge readout to the clean target.

### Where it works

Short numeric vectors with physical structure. A two-qubit state is 15 Pauli coordinates, and a linear readout can recover it well. The source reports 0.9673 fidelity against 0.9566 for ridge on TFIM ground states, and 0.9537 against 0.9238 on mixed states.

### Where it does not

Images. The source tests a 10-dim autoencoder latent. A digital full-Pauli reservoir gains about 2 FID points over a linear readout on Fashion-MNIST. The same architecture on a D-Wave QPU loses badly: FID 91.81 against 58.52 for ridge.

The missing comparison matters more than the reported one. The baselines are ridge and an MLP. There is no comparison with a convolutional or transformer denoiser at the same parameter budget. A 10-dim latent is also far below any production VAE or DiT latent.

### How to read a quantum-ML claim here

Ask four questions in order:

1. What is the classical baseline? If it is linear regression, a small gain proves little.
2. What is the data dimension? A 10-dim latent is a toy.
3. Is the hardware result better than the simulation? Here it is worse.
4. Is there a speed or energy claim? Here there is none, so the usual motivation is absent.

### Status

[OPEN QUESTION 2026-12-12] Does a QRC readout stay competitive on a 64- or 128-dim latent with a real dataset? Untested.

[OPEN QUESTION 2026-12-12] Can the hardware path improve with more annealing time or a better observable set? The source finds no monotonic gain with either.

## Snippets

> "features from all reservoir implementations, including the D-Wave processor, can be incorporated into both reconstruction and generation." [Source: arxiv-2612.15362-quantum-reservoir-computing-as-a-denoiser-for-di.pdf p.1]
