---
title: "eval 2026-12-13 URL 20 — RitOnchain/awesome-free-ai-apis (curated free-API list, retrieval resolved, Context)"
type: source
related:
  - sources/eval-2026-12-13-url-17-agx.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | RitOnchain/awesome-free-ai-apis |
| Source type | URL — GitHub repository. Section "URL 20" inside the batch evaluation document (batch 2026-12-13) |
| URL | https://github.com/RitOnchain/awesome-free-ai-apis |
| License | **NOASSERTION** (GitHub API, 2026-12-13): a licence file may exist but GitHub cannot identify it. The document recorded the licence as NOT FOUND |
| Stars / commits / issues | **2,684 stars**, created **2026-12-10**, Python (GitHub API, 2026-12-13). Description: "Curated factory of every free AI API: 89 veri…". The document saw only the initial commit `be44c5d`, eight hours old |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

### Original verdict

The evaluation assigned **UNVERIFIED_RETRIEVAL** and `RETRY_LOCAL_PREFETCH`. Only one
10-line example file (`examples/python/basic.py`, initial commit `be44c5d`, eight hours
prior) was retrieved. It showed a minimal OpenAI Python SDK call against Groq with
`GROQ_API_KEY`. The root README, `providers/README.md`, and the LICENSE were not retrieved.

Under the v10.16 rule, a retrieval failure is not a finding about the repository. It is a
fetch-path problem. The verdict was neither Pass nor Dead Ends.

### Resolution

The GitHub API on 2026-12-13 resolves the repository. It is real: **2,684 stars**, created
**2026-12-10**, Python, licence **NOASSERTION**, description "Curated factory of every free
AI API: 89 veri…".

That settles existence and star count. It also settles the important point: **this is a
curated link list, not software.** The repository is a catalogue of free-tier AI API
endpoints plus example snippets. A 2.7k-star awesome-list carries no code to adopt. Its value
is discovery only.

### Why it stays Context

- **No code.** There is nothing to integrate or extract beyond the list itself.
- **Privacy.** Sensitive pipelines cannot send data to free third-party hosted APIs. This
  includes the atto private vaults and the Collectibles local card images.
- **Deterministic collectors.** seo-pulse avoids metered or account-gated LLM inference in
  its collectors.
- **Terms.** Free-tier APIs commonly impose tight rate limits, require per-provider accounts,
  and log prompts for training. Terms change without notice.

Use it only as a read-only index to see whether any zero-cost, permissive-terms endpoint beats
the current OpenRouter routing. Do not route private data through any listed endpoint.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The licence the `providers/README.md` list assumes. GitHub
  reports NOASSERTION; the licence file was not read.
