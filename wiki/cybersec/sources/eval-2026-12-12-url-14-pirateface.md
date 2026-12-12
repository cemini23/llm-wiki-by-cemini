---
title: "eval 2026-12-12 URL 14 — pirateface.co (model-weight torrent mirror, Context)"
type: source
related:
  - concepts/local-abliterated-llm-pentest-stack.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | pirateface.co |
| Source type | URL — web platform plus Python client, evaluated in the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://pirateface.co/ |
| License | **Not found for the web platform.** The Python client `pirateface/pirateface_hub` is claimed MIT by the maintainer on Reddit. The `LICENSE` file was not read |
| Stars / commits / issues | Stars not found. PyPI v0.2.45 released 2026-11-29. Two open issues on `pirateface_hub` |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document) |

## Narrative

A decentralized BitTorrent magnet index for AI model weights. The tagline is "Turn AI
into torrents that live forever". It mirrors more than 669k Hugging Face models under
Apache-2.0 and MIT licences, plus select exceptions. It verifies every file with SHA-256
against the upstream Hugging Face hash.

The front end is React and Next.js behind Cloudflare. The domain was registered on
2026-07-01.

The Python package `pirateface` (PyPI v0.2.45, 2026-11-29; Python 3.12 to 3.13) depends on
`libtorrent`, `huggingface-hub` and `tqdm`. It hooks `huggingface_hub` and falls back to
Hugging Face automatically; `PF_HF_FIRST=1` reverses the order. A weekly offline mirror of
the magnet index runs with `pf index --sync`. No account is needed to browse, download or
seed. An optional account unlocks discussions, torrent publishing and paid ZK Inference
credits.

The site actively mirrors abliterated and uncensored checkpoints. Community reports
describe Hugging Face takedowns of selected uncensored checkpoints.

### Why Context

- **Fallback, not replacement.** The primary path stays the local cache and Hugging Face.
  Pirate Face is an emergency source when an upstream repository disappears.
- **Maturity.** The domain is about five months old and depends on Cloudflare.
- **Privacy.** BitTorrent peers see the downloader IP address. Any use needs a VPN or an
  isolated egress.

Keep the platform read-only: a magnet and hash directory. Do not hook the package into a
production Python environment.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` The MIT claim for `pirateface_hub` comes from a Reddit
  post. Read the repository `LICENSE` file before any local install.
- `[OPEN QUESTION 2026-12-12]` The `libtorrent` and `huggingface_hub` hook behaviour was
  not audited. Test it in a disposable lab VM only.
