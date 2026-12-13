---
title: "eval 2026-12-13 URL 19 — servil-software-factory/git-bolt (BLAKE3 Git integrity overlay, retrieval resolved, Context)"
type: source
related:
  - concepts/agent-execution-provenance.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | servil-software-factory/git-bolt |
| Source type | URL — GitHub repository. Section "URL 19" inside the batch evaluation document (batch 2026-12-13) |
| URL | https://github.com/servil-software-factory/git-bolt |
| License | **Apache-2.0** (GitHub API, 2026-12-13). The document recorded the licence as NOT FOUND |
| Stars / commits / issues | **104 stars**, created **2026-11-28**, Rust (GitHub API, 2026-12-13). Description: "Transparent overlay that stamps every Git commit…". The document had only a lib.rs listing for v1.2.1 |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

### Original verdict

The evaluation assigned **UNVERIFIED_RETRIEVAL** and `RETRY_LOCAL_PREFETCH`. Direct GitHub
retrieval failed without an explicit 404, 410, or DNS error. A lib.rs crate listing described
git-bolt (v1.2.1, Rust bin+lib) as a "transparent BLAKE3 integrity overlay for Git". Bluesky
posts described per-teammate opt-in via `cargo install git-bolt`, where "one adopter anchors
shared history for everyone". The README, SPDX LICENSE, source tree, and anchoring mechanics
were unconfirmed.

Under the v10.16 rule, a retrieval failure is not a finding about the repository. It is a
fetch-path problem. The verdict was neither Pass nor Dead Ends.

### Resolution

The GitHub API on 2026-12-13 resolves the repository. It is real: **Apache-2.0**, **104
stars**, created **2026-11-28**, Rust, description "Transparent overlay that stamps every Git
commit…". That settles existence, licence, and maturity signals.

The repository is about two weeks old. It is real and active, not abandoned.

### What it is (as resolved)

A tamper-evident integrity overlay. It stamps each Git commit with a BLAKE3 hash, so a
tampered history can be detected. That is the same evidence-integrity idea that the
provenance concept page records: a verifiable trail for agent and human commits.

### Why it stays Context

- **No harness gain.** A Git integrity overlay does not cut agent tokens, improve routing,
  or convert `CLAUDE.md` prose into checks.
- **Anchoring privacy unanswered.** It is unconfirmed whether "anchoring" transmits hashes to
  an external server or keeps them in local Git notes and refs. On private repositories a
  remote anchor leaks metadata. Confirm the local-first path before any install.
- **Fresh.** About two weeks old; small star count.

Revisit if it adds lightweight tamper-evident commit checks and keeps anchoring local.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` Whether the overlay anchors with local Git notes and refs
  only, or transmits hashes to an external timestamp or cloud server. The README and source
  tree were not read.
