---
title: "eval 2026-12-10 URL 1 — magnitudedev/magnitude (HARNESS_PILOT, rolled back on memory)"
type: source
related:
  - sources/eval-2026-12-10-image-01-spotlight-exclusion.md
  - sources/eval-2026-12-10-url-11-obsidian-llm-wiki.md
  - sources/eval-2026-12-10-url-02-ai-money-maker-handbook.md
  - sources/eval-2026-12-12-r-url-01-magnitude.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | magnitudedev/magnitude |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki Batch Resource Evaluation (batch 2026-12-10) |
| URL | https://github.com/magnitudedev/magnitude |
| License | **Apache-2.0** — `LICENSE` read at source. Downloaded GGUF weights keep their upstream model licences |
| Stars / commits / issues | 15,761 stars (GitHub API). 207 MB. Rust. Pushed 2026-12-10. 119 releases per the document |
| Tier | **Context** |
| Harness verdict | **HARNESS_PILOT** — CLI only, bounded. **CLOSED 2026-12-12: rolled back after Gate 2 memory failure** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx` |
| Retrieved | 2026-12-10 |
| Read status | skimmed (evaluation document, GitHub API, README, licence) |

## Narrative

### What it is

An open-source local inference engine in Rust. It spreads sparse MoE GGUF models across GPU VRAM, system RAM and read-only NVMe streaming, with predictive expert prefetching, per-chip kernel tuning, speculative decoding and shared prefix caches. It connects to Claude Code, Codex, Cline, OpenCode and other agent clients, and exposes an OpenAI-compatible local API.

### Phase-0 result — 2026-12-10

| Check | Result |
|---|---|
| Top-level licence | **Apache-2.0**, confirmed from the licence file |
| Local-first | README: prompts, files and models stay on the machine; no token costs, API keys or internet once a model is downloaded |
| Telemetry | Code search for telemetry, analytics, posthog and sentry returned no hits |
| Maturity | 15.7k stars, 119 releases, active push on 2026-12-10 |
| Transitive licence walk | **PASS — 2026-12-12.** 511 runtime crates, 9 build/dev-only, 0 missing licence. Three MPL-2.0 runtime crates (`colored`, `option-ext`, `smartstring`) and `self_cell` Apache-2.0 OR GPL-2.0-only. No GPL-only, AGPL, LGPL, SSPL or proprietary crate |
| Parallel implementation | None. The workstation has no local inference engine; it routes to hosted models |

### Why HARNESS_PILOT and not Integrate

Track A is Context: no customer-facing stack needs a local engine, and Collectibles OCR still depends on Qwen2.5-VL on RunPod. Track B clears Gate #3: zero mandatory cloud, permissive top-level licence, real maturity, and a concrete cross-project leverage claim (token-cost cut plus shared prefix caches for concurrent Claude Code sessions).

The bloat delta is **net-additive**, not zero. A local daemon is new runtime weight. It is justified only if the bake-off shows a measurable cost cut at parity accuracy across three or more active projects.

### Bounded pilot gate

1. Install the CLI only. Skip the desktop GUI.
2. Audit the Rust crate licences before the first install. Abort on any GPL, AGPL, SSPL or ODbL crate.
3. Benchmark TTFT, multi-turn agent-loop latency and coding pass-rate on 10 live project tasks, Q4 against Q2, against the current OpenRouter lane.
4. Roll back if TTFT exceeds 15 s, host responsiveness degrades, or coding accuracy trails by more than 15%.
5. Do not point the Cybersecurity wiki lab at it until abliterated GGUF family support is confirmed.

### Gate 2 result — memory_shortage, rolled back (2026-12-12)

CLI-only **0.3.28** installed from the standalone installer. `Qwen3.5 4B (UD-Q4_K_XL)` pulled at **4.8 GB** in `~/.magnitude` (models 4.3 GB, CLI 144 MB, releases 374 MB).

The model refused to load:

```
Not enough system memory right now. This model needs 5.5 GB of system memory
and 3.9 GB is available. Quit apps you aren't using, or choose a smaller model.
```

| Metric | Value |
|---|---|
| Minimum RAM at 32K `softCapMaxTokens` | 5.5 GB |
| Free RAM under normal load | 3.9–4.9 GB |
| KV flex | Partial: 9.9 GB at 256K fell to 5.5 GB at 32K |
| Failure mode | Clean `memory_shortage`; zero swap, no OOM |
| Inference | Never ran; no TTFT or decode tok/s |

The npm `@magnitudedev/cli` package is **0.0.15**, deprecated, and has no `serve` command; the 0.3.28 standalone installer supersedes it.

**Rollback:** service stopped, `~/.magnitude` removed, PATH blocks removed from `.zshrc` and `.zprofile` with `.bak` backups. Free disk after cleanup: about 19.65 GiB.

**Verdict:** the 16 GB Mac cannot run this 4B Q4 model at 32K under normal workstation load. A retry needs either freed memory (close apps) or a smaller model, and the smaller catalog option (LFM3 1.7B) was already rejected for coding quality.

### Open questions

- `[NEEDS VERIFICATION 2026-12-10]` Independent reproduction of the speed claims. The vendor tables omit TTFT and long-prompt loop latency.
- `[OPEN QUESTION 2026-12-10]` Q2 quality on real coding tasks. The document reports no quality score for the 2-bit quants.
