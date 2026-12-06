---
title: "eval v10.15 URL 16 — openai/gpt-oss (Apache-2.0 MoE reasoning weights)"
type: source
related:
  - concepts/local-abliterated-llm-pentest-stack.md
  - sources/eval-v1015-url-04-mozilla-llamafile.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | openai/gpt-oss |
| Source type | URL — GitHub repository |
| URL | https://github.com/openai/gpt-oss |
| License | Apache-2.0 — permissive open weights. Commercial use, modification and redistribution are permitted. |
| Stars / commits / issues | 20.6k stars (+24 in 7 days) / active, pushed within 90 days, 132 commits / 28–30 open issues, 138–146 open PRs |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — a section in that document, not a separate file |
| Evaluated | 2026-12-06 (eval v10.15) |

## Narrative

### What it is

OpenAI's official open-weight reasoning model suite, plus a reference inference and eval repository. Two models ship:

| Model | Total / active parameters | Footprint | Reported competitor (OpenAI evals, via Milvus) |
|---|---|---|---|
| gpt-oss-120b | 117B total / 5.1B active MoE | one 80 GB H100 | near-parity with o4-mini on AIME, Codeforces and TauBench |
| gpt-oss-20b | 21B total / 3.6B active MoE | 16 GB VRAM | competes with o3-mini |

Both use the Harmony response format. Reference backends are Python, PyTorch, Triton, Metal, vLLM and Ollama. A companion repository, openai/gpt-oss-safeguard, adds Apache-2.0 policy-reasoning safety models.

Milvus testing reports weak non-English output. The cause the eval records is English-first training.

### Caveat — do not deploy the reference server

The eval rates the reference inference and eval repository as buggy. It lists 28 to 30 open issues, several of them backend and eval defects: issue #271 (Triton CPU KV-cache), #279, #314 (silent fabricated `call_1234` tool IDs), #313 (broken `abcd_grader` regex) and #341.

**Consume the weights through a mature runtime, not through this codebase.** vLLM, Ollama or llama.cpp is the recommended path. Pair the weights with @sources/eval-v1015-url-04-mozilla-llamafile.md for portable offline use.

### Revenue lens

- Revenue hypothesis: low. Strong Apache-2.0 local reasoning weights for authorized offline testing and abliteration in Priority #3 local-abliterated-lab.
- Revenue confidence: low. Revenue timeline: 90 days.
- Project fit: local-abliterated-lab. Weak non-English accuracy rules it out for Italian civil-record genealogy in Projects/atto/.
- Shipped-stack gap beaten: NONE — ALREADY COVERED. The lab already runs local inference models.
- Integration play: combo-with-llamafile.

### Tier under the dual-track rubric

Context. Harness verdict NONE. A 20B local weight set could act as a cheap offline cross-vendor judge. OpenRouter already gives stronger, lower-friction judge access without local VRAM contention.

The 16 GB VRAM footprint of gpt-oss-20b matches the "~16 GB" row on the size-class table in @concepts/local-abliterated-llm-pentest-stack.md. That makes 20b the practical laptop baseline; 120b needs a single H100.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE. Apache-2.0 weights and code, local-first.
- Business risk: unfixed reference-script bugs, including silent fabricated tool IDs. English-first training degrades non-English output.
- [NEEDS VERIFICATION 2026-12-06]: confirm Harmony response-format compatibility in the chosen local GGUF or vLLM runner before use in the lab.

### Routing

Cross-wiki routing: Cybersec wiki primary, CCC wiki secondary. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "Weak non-English performance makes it unsuitable for Italian civil-record genealogy in Projects/atto/" [Source: eval v10.15 URL 16, retrieved 2026-12-06]
