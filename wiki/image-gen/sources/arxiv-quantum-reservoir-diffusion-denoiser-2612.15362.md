---
title: "Quantum Reservoir Computing as a Diffusion Denoiser (arXiv:2612.15362)"
type: source
tags: [paper, diffusion, denoiser, quantum, reservoir-computing, negative-result]
keywords: [QRC, D-Wave, simulated quantum annealing, ridge readout, Fashion-MNIST, BloodMNIST, Uhlmann fidelity]
related:
  - concepts/quantum-reservoir-diffusion-denoiser.md
maturity: draft
read_status: read
updated: 2026-12-12
---

## Raw Concept

- Title: Quantum Reservoir Computing as a Denoiser for Diffusion-Based Quantum-State Reconstruction and Image Generation
- Authors: Giovanni S. Franco, Felipe Mahlow, Rafael Simões do Carmo, Pedro M. Prado, Renato Dias de Souza, Felipe Fernandes Fanchini (UNESP; UFSCar; Hospital Israelita Albert Einstein)
- Type: arXiv preprint, quant-ph, 2612.15362v1, 9 Dec 2026
- Location: `research to be indexed/image-gen/arxiv-2612.15362-quantum-reservoir-computing-as-a-denoiser-for-di.pdf`
- Retrieved: 2026-12-12
- Read-status: read

## Narrative

The method is simple to state. Swap the neural denoiser in a diffusion model for a fixed quantum reservoir. The reservoir sees the noisy sample and the time step. A classical ridge regression reads out the clean estimate. Only the readout trains; the quantum part never optimises. The authors test simulated annealing, a real D-Wave QPU and simulated digital circuits.

### Readings

**Quantum states.** This is the natural home for the method. A Pauli-vector representation of a state is a short numeric vector, which is exactly what a small reservoir and a linear readout can handle. Mean squared Uhlmann fidelity:

| Readout | TFIM (N=2) | Circular (N=1) | Correlated errors | Mixed states |
|---|---|---|---|---|
| Classical ridge | 0.9566 | 0.7095 | 0.7860 | 0.9238 |
| SQA | 0.9618 | 0.7195 | 0.7902 | 0.9402 |
| D-Wave QPU | 0.9610 | 0.7065 | 0.7913 | 0.9420 |
| Digital QRC (ZZ) | 0.9653 | 0.7298 | 0.8064 | 0.9490 |
| Digital QRC (full Pauli) | **0.9673** | **0.7388** | **0.8292** | **0.9537** |

The best gain is 4.32 points on correlated two-qubit errors. The authors mark it as a feature-representation effect and do not separate the extra observables from the larger feature count.

**Images.** The image task runs in the 10-dim latent space of a frozen autoencoder, on Fashion-MNIST and BloodMNIST. This is the weak half.

| Readout | FMNIST FID | FMNIST KID (×10⁻³) | BloodMNIST FID | BloodMNIST KID (×10⁻³) |
|---|---|---|---|---|
| Classical ridge | 58.52 | 37.24 | 304.82 | 361.34 |
| Digital QRC (full Pauli) | **56.31** | **36.05** | **293.40** | **304.73** |
| Digital QRC (ZZ) | 61.16 | 40.43 | 299.06 | 337.79 |
| SQA | 73.91 | 55.97 | 312.70 | 368.67 |
| D-Wave QPU | 91.81 | 74.29 | 327.43 | 408.67 |

- The digital full-Pauli reservoir beats a linear ridge readout by 2.2 FID points on Fashion-MNIST. That is a small gain on a 10-dim latent and a very easy dataset.
- The ZZ readout is *worse* than ridge, so the gain is not "add reservoir features".
- The annealing readouts run, but they lose to ridge on both image sets. On real hardware the result is clearly negative.
- The authors compare against ridge and an MLP, not against a small convolutional or transformer denoiser. An MLP is reported as competitive. There is no test against a normal diffusion denoiser at all.
- Statistics: three seeds. The full-Pauli and SQA state gains pass a Holm-corrected paired t test (p = 0.0326, 0.0332). The QPU image losses are significant against it (adjusted p = 0.0360 and 0.0127). Nothing passes the exact paired sign-flip test.

### Verdict

For image generation, this is a **theoretical curiosity, not a practical method**. The best case is a 2-point FID gain on Fashion-MNIST latents against a linear baseline, and the hardware path is worse than doing nothing. The paper does not claim a speed or energy advantage either, which is the usual reason to use quantum hardware.

For quantum-state reconstruction, the method is a fair fit, and the paper is a reasonable small-system study. The useful transfer is conceptual: a frozen feature map plus a linear readout is a real denoiser, and it can be enough on low-dimensional data. [TENTATIVE — one source, three seeds]

## Snippets

> "The ZZ readout, despite using additional reservoir features, is worse than ridge on both metrics." [Source: arxiv-2612.15362-quantum-reservoir-computing-as-a-denoiser-for-di.pdf p.13]

> "SQA yields FID 73.91 and KID 55.97 × 10⁻³, while the QPU yields 91.81 and 74.29 × 10⁻³. Both annealing readouts therefore run within iterative latent generation but underperform ridge on this benchmark." [Source: arxiv-2612.15362-quantum-reservoir-computing-as-a-denoiser-for-di.pdf p.13]

## Dead Ends

- Quantum hardware as a faster denoiser. On D-Wave, FID and KID are worse than a classical linear readout on both image sets. No latency or energy claim is made. Do not route a production pipeline through a QPU on this evidence.
- Small latent test, large conclusion. The image task is a 10-dim autoencoder latent on Fashion-MNIST and BloodMNIST. A gain there does not scale to a real VAE or DiT latent.
