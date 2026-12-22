---
title: "SURROUND: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning (arXiv:2612.22924)"
type: source
related:
  - concepts/camera-controlled-video-generation.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| Title | SURROUND: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning |
| Authors | Khiem Vuong, Nikhil Keetha, Johannes Schönberger, Lorenzo Bertoni, Christian Richardt, Samuel Rota Bulò, Deva Ramanan, Srinivasa Narasimhan, Peter Kontschieder, Peter Hedman |
| Affiliation | Carnegie Mellon University; Meta Reality Labs |
| Type | Preprint, arXiv 2612.22924v1 [cs.CV] |
| arXiv | 2612.22924, 14 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf` |
| URL | https://arxiv.org/abs/2612.22924 |
| Pages | 22 |
| Read status | read |

## Narrative

SURROUND generates a camera-controllable 360° video from one or more unordered perspective images and a text description. It fine-tunes a pretrained video diffusion model with minimal changes.

### Method

1. Reconstruct a 3D point cloud from the input images with a feed-forward model.
2. Render the point cloud into equirectangular panoramas along a user-defined camera path. Unlike perspective renders, 360° renders keep reconstructed points in view even when the camera leaves the input field of view.
3. Condition the video diffusion model on the panoramic renders (geometry) plus the input perspective images as prefix tokens (appearance).
4. Distill into a few-step causal autoregressive generator for long streaming video.

### Results

The paper evaluates on perspective views cropped from the 360° videos, against perspective novel-view-synthesis methods (FixAnything, SEVA, AnyRecon, ArtiFixer) on Replica, Sekai2, and ScanNet++.

| Dataset | SURROUND PSNR | Best perspective baseline |
|---|---|---|
| Replica | 21.87 | AnyRecon 20.77 |
| Sekai2 | 20.92 | ArtiFixer-14B 20.45 |
| ScanNet++ | 19.19 | FixAnything 13.66 / SevA 16.38 |

SURROUND-AR (four denoising steps) performs on par: 21.98 on Replica, 21.15 on Sekai2, 19.01 on ScanNet++. [Source: arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf p.5]

- Streaming: the distilled autoregressive model streams 1920x960 360° video at up to 6.8 fps with a small fixed-size cache (about 27x speedup from the cache). [Source: arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf p.8]
- Off-path camera paths (not passing through the input panorama): SURROUND still works; existing 360° methods cannot be applied or degrade (Matrix-3D drops to 17.67 PSNR off-path). [Source: arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf p.5]
- Generated 360° videos reconstruct into 3DGS; SURROUND-3D improves PSNR by about 1 dB and LPIPS by about 15% over ArtiFixer-3D. [Source: arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf p.6]

### Why it matters

The central hypothesis is that 360° video is a better output than perspective video for sparse-view NVS: the model sees the whole scene around the camera at once. This is a camera-control paper that adds panoramic output and persistent 3D conditioning to the video world-model family.

### Limits

- Relies on the reconstructed 3D geometry; reconstruction errors propagate to the video.
- 360° video generation is much more expensive than perspective video at high resolution.
- The fixed-size cache may drop regions occluded for a long time.
- Author-only numbers. [TENTATIVE]

## Snippets

> "SURROUND, which generates camera-controllable 360° video from one or more unordered perspective images by fine-tuning a pretrained video diffusion model with minimal changes." [Source: arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf p.1]

> "We further distill SURROUND into a few-step autoregressive generator that streams long 360° video at up to 6.8 frames per second." [Source: arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf p.1]

> "Generating 360° video is also much more expensive than generating perspective video, especially at high resolution." [Source: arxiv-2612.22924-surround-camera-controllable-360-video-generatio.pdf p.8]
