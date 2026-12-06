---
title: "eval v10.15 URL 11 — amir20/dozzle (real-time Docker web log viewer)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|------|
| Source type | URL — GitHub repository |
| Title | amir20/dozzle |
| URL | https://github.com/amir20/dozzle |
| License | MIT |
| Stars / commits / issues | 15.1k stars, 671 forks. Last commit NOT FOUND; v11.1.3 was noted on 2026-09-30. 1 open issue (a Renovate dependency dashboard). |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A lightweight real-time web log viewer for containers: about 7 MB compressed. It targets Docker, Swarm, Kubernetes, Colima, and Podman, with a Go backend and a Vue frontend.

It is stateless. It streams live logs and does not persist them. It has a multi-host Agent Mode and optional file or forward-proxy authentication.

### Why it is Context

The product track records **NONE — already covered**. None of the active products run a multi-container Docker fleet:

- Atlas101 is static Astro on Cloudflare
- seo-pulse uses macOS `launchd`
- GuruWatcher runs a 15-minute timer on `cemini-egress-fi`
- collectibles and atto are local Python and vault stacks

The harness track records nothing. A container log UI does not change token efficiency, determinism, routing, or multi-repository velocity. `docker compose logs -f` already works with zero footprint.

### Cost of adoption

Three costs, for zero gain:

1. A persistent container gains access to `/var/run/docker.sock`.
2. It opens a web port that needs localhost binding or reverse-proxy auth.
3. It sends anonymous Google Analytics by default. The `--no-analytics` flag must be set explicitly.

### When it would matter

Keep it as an operations reference only. If the local abliterated model lab grows into a multi-container Docker topology, a browser log view could beat `journalctl` for cross-container correlation. That is a future condition, not a current gap.

Routing: wiki-only; no brief. No cross-wiki route.
