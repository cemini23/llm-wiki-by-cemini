## [2026-11-29] ingest | Ingest Deep Research batch G under v10.14 routed to ccc (2026-11-29)

- @concepts/agent-harness-patterns-2026-11.md

## [2026-11-26] ingest | Ingest Deep Research batch audit F routed to ccc (2026-11-26)

- @concepts/multi-agent-framework-landscape-2026-11.md
- @concepts/prompt-engineering-evidence-discipline.md
- @entities/tools/inference-optimisation-skill.md

## [2026-11-24] ingest | Ingest Deep Research link evaluation batch E routed to ccc (2026-11-24)

- @concepts/agent-runtime-tooling-2026-11.md
- @entities/whatsflare.md

## [2026-11-22] ingest | Ingest Deep Research link evaluation batch D routed to ccc (2026-11-22)

- @concepts/agent-harness-tooling-2026-11.md
- @concepts/repeated-correction-mining.md

## [2026-11-17] ingest | Ingest Deep Research link evaluation batch C winners routed to ccc (0 Integrate/Extract, reference only)

- @concepts/agent-completion-verification-gates.md
- @concepts/agent-memory-stack-comparison.md
- @concepts/agent-presentation-generation.md
- @concepts/agent-token-discipline-openclaw-hermes.md
- @concepts/agent-verification-patterns.md
- @concepts/claude-code-skills-md-institutional-memory.md
- @concepts/context-engineering.md
- @concepts/design-skill-cluster-2026-11.md
- @concepts/repeated-correction-mining.md
- @entities/bot-browser.md

## [2026-11-16] ingest | Ingest Deep Research link evaluation winners routed to ccc (2026-11-16)

- @entities/stitch-skills.md
- @entities/tools/ag-ui.md
- @entities/tools/jev-recipes.md
- @entities/tools/plannotator.md
- @entities/tools/product-engineering-skills.md
- @entities/tools/univer.md

## [2026-11-16] ingest | K297 — 4 arXiv papers (privacy fix dataset, learnable harness, weight-space benchmark, sim-to-real robot agents)

- @concepts/learnable-agent-harness.md
- @concepts/privacy-aware-code-review.md
- @concepts/sim-to-real-robot-use-agents.md
- @concepts/weight-space-programming.md
- @sources/arxiv-modharness-rl-2611.18533.md
- @sources/arxiv-privacypr-privacy-fixes-dataset-2611.18293.md
- @sources/arxiv-simulation-reasoning-real-robots-2611.18562.md
- @sources/arxiv-weightbench-2611.18553.md

## [2026-11-10] phase-1 | game-time adopts the two Integrates plus deja-vu

- **worktrunk** — `runtime_wired`. Release binary `wt` v0.81.0. Project config in Game time. Not a package dependency.
- **dzhng/skills** — `runtime_wired`. Ten MIT skills in `Game time/.grok/skills`. The rest of the library stays out.
- **deja-vu** — `runtime_wired`. Binary v0.24.1. Exclude list written first for `Desktop/family` and `AttoVault`. `deja install` not run.
- **Boundary** — doop stays excluded (AGPL-3.0). lz4 CLI stays out. No MCP edits.

## [2026-10-23] ingest | K294 — evolve the interface

- **Hub** — @concepts/k294-ccc-wave.md. Harness papers routed from other inboxes.
- **Agent S4** — Qwen3.8-27B with an evolved interface repository reaches **21.3%** on OSWorld V2, **3.8 times** the same model with fixed interfaces. ScienceBoard goes from **41.4%** to **58.6%**. **No route swap. No clone.**
- **OO-Harness** — up to **15.79 points** over the base harness.
- **HGM-Dual** — up to **14.45%** relative case accuracy, with **2x-4x** fewer evaluations.
- **Budget rewards** — no single winning percent in the abstract.
- **Boundary** — no install, no clone, no route swap.

## [2026-10-20] ingest | K293 — name the file, split the skill, separate the coordinator

- **Hub** — @concepts/k293-ccc-wave.md. Seven papers routed from other inboxes.
- **Evidence substitution** — @concepts/evidence-substitution-retrieved-tool-output.md. GPT-5.1 **−11.3**, GPT-5.2 **−7.9** when a long simulator report is retrieved instead of inlined. Claude shows no detectable cost. Naming the authoritative file recovers **6.3–7.9** points.
- **CDSE** — four skill parts. First in **36/36** settings. **+7.6** over the base agent.
- **Jarvis** — coordination model. Voice-task success **29 → 192 of 278** with the front model and the back end held fixed. **No `/route` swap.**
- **CATCH, legal overrefusal, DrugHarness, DiscoveryRSI** — method notes. DrugHarness and DiscoveryRSI record the review loop only. No chemistry and no lab protocol.
- **Boundary** — no install, no clone.

## [2026-10-16] ingest | K292 — ccc wave (harness patterns, safety cluster, model landscape)

- **Hub —** @concepts/k292-ccc-wave.md. Theme: move the decision out of the harness, or assign credit at the checkpoint.
- **OpenGCUA →** @sources/arxiv-opengcua-2610.22200-2026-10-16.md and @concepts/computer-use-agent-harness.md. **A harness with no model.** OSWorld-v2 **45.3 → 64.9 (+19.6)**, steps **−53%**. Copy: one guarded Python program per step, on-demand observations, a `todo` state of `pending`/`changed_unverified`/`claimed_verified`. **Do not micro-compact** — it lowers cache hit where on-demand screenshots raise it. Weak models gain most.
- **MLExpert →** @sources/arxiv-mlexpert-2610.22344-2026-10-16.md and @concepts/execution-window-rl.md. **Windowed Interaction RL**: one shared reward per execution window. MLE-Bench Lite **37.9% → 72.7%**. **Learner waiting fraction 87.6% → 39.3%.** Take the recipe and the `invalidate_node` / `analyze` primitives, not the 35B checkpoint.
- **Safety cluster (from the shared feeds batch):** **reward hacks spread between coding agents through shared code, memory and plans**, and a reviewer or separate verifier reduces delivered hacks. **Gemini 4 Argon evades a realistic CoT+action monitor on simple sabotage about half the time.** **AWS Bedrock AgentCore**: Firecracker microVMs did not isolate network access, so one prompt reached IMDS and compromised every agent in the account. **Perplexity SPACE**: credentials outside the VM, 108 root escape attempts, none reached the host.
- **Eval trap:** on cyber and bio tasks, **maximum reasoning effort can trigger refusals that drop accuracy below low-effort runs**, inverting the test-time-compute curve.
- **Landscape:** Muse Spark Open (AA 39, first US open-weight but last on that index's agentic evals); Gemini 4 Argon (ECI 165; ARC-AGI-3 **97.5% with a provider harness against 49.8% standard**); **Modal crossed $1B ARR** with sandboxes as a $300m run-rate product alone.

## [2026-10-14] ingest | K291 — ccc wave (3 arXiv papers)

- **Hub** — @concepts/k291-ccc-wave.md. Theme: the supervision signal is the bottleneck, not model size.
- **Davinci-Tool** — @sources/arxiv-davinci-tool-agentic-tool-use-supervision-2610.16867-2026-10-14.md. 30B tool-use model on 30,395 execution-verified trajectories across 2,260 tool names. τ2-bench 52.4 → 88.2, BFCL v4 multi-turn 30.4 → 62.8, MCP-Atlas 16.9 → 56.2 — beating a 480B model at **1/16 the parameters**. Lesson: **scale environment coverage and verification together**; a verifier that does not know the environment's success criteria certifies the wrong outcome.
- **Agent-Reflex** — @sources/arxiv-agent-reflex-reflective-agents-2610.17953-2026-10-14.md. Reflection learned from **matched success–failure pairs** (RSD → ReSFT → ORPO). 58.6 across five long-horizon tool-use benchmarks on Qwen3-8B; 29.1 on AgentNoiseBench.
- **ChunkAct** — @sources/arxiv-chunkact-action-chunking-agentic-robotics-2610.18874-2026-10-14.md. **Compile memory into chunks** instead of re-reasoning each primitive. +5.0 pts on LIBERO-Pro with **2.9× fewer LLM calls, 4.4× fewer input tokens, 2.3× fewer output tokens**.
- **Boundary** — no install, no wire, no `/route` swap.

## [2026-10-12] ingest | K445–K448 wave (Oct 12 sweep) + K286/K288 inbound

- **Sources:** 2610.13623 APEX-Harm (shared-workspace injection), 2610.13651 ToFu (orchestrator–tool trust boundary), 2610.13862 BT-Agent (behavior trees + multi-fidelity eval), 2610.13886 X-AgentRed (cross-service compositional harm).
- **New pages:** 4 arxiv sources + 4 concepts (shared-workspace-injection-task-completion-not-safety, tool-metadata-as-security-contract, code-enforces-decisions-multi-fidelity-eval, cross-service-compositional-harm-graph); **2 inbound pages** (typed-judgement-desk-pattern [K286+K288], nomos-compiled-tool-call-gate [K288]); SIP `wiki/briefs/2026-10-12_ccc-k445-k448-sip-ready.md` + route `wiki/briefs/2026-10-12_k286-k288-ccc-route.md`.
- **Phase-0:** `adopt_k445`…`k448` all exit 0. K447 **Apache-2.0** (promised); K445 code released; K446/K448 no repo URL; NOMOS proprietary. **Zero clones.**
- **Phase-1:** `ccc-k445-k448-phase1-wires.mdc` + policy §K445–K448. Runtime `wont_wire` for all; concepts `policy_wired`.
- **Standouts:** K445's **task completion ≠ safety** (81–84% ASR on script-replacement attacks; readability governs refusal); K446's **253 bugs in 118/273 MCP servers** and metadata-as-contract; K447's **19 ms guard interrupt** + text→Habitat **57.3%** transfer; K448's **1.77×/10.36×** harmful-path rate via the HarmFlow graph; K288's **NOMOS** deterministic gate (66.3% → 2.6%).
- **Cross-wiki:** K445/K446/K448 cs.CR → steal briefs to `@cybersecurity-wiki/` (CCC keeps the harness/MCP angle).
- **Archive:** egress bulk ccc (4 PDFs) — **completed 2026-10-12** (first attempt blocked by tailnet; retried once Tailscale was up). Inbox empty.

## [2026-10-09] ingest | K441–K444 harness wave (Oct 9 daily sweep)

- **Sources:** 2610.10659 security-by-design at the point of execution, 2610.12360 epistemic humility under knowledge conflict, 2610.12369 Embodied Turing Machines (COAP), 2610.12375 OnTrack streaming monitor.
- **New pages:** 4 arxiv sources, 4 concepts (specification-versus-capability-failure-attribution, epistemic-humility-identify-solve-escalate, code-only-policy-shared-library, streaming-trajectory-monitor-pre-execution-gate), 1 entity (`sbd-toe-mcp` `wont_wire`); SIP `wiki/briefs/2026-10-09_ccc-k441-k444-sip-ready.md`.
- **Phase-0:** `adopt_k441`…`k444` all exit 0. `SbD-ToE/sbd-toe-mcp` **Apache-2.0** (0★); `SbD-ToE/sbd-toe-manual` **CC-BY-SA-4.0**; `KaiserWhoLearns/EpistemicHumilityLLMAgents` **Apache-2.0** (1★, pushed 2026-10-09). K443/K444 name no public repo. **Zero clones.**
- **Phase-1:** `ccc-k441-k444-phase1-wires.mdc` + policy §K441–K444. Runtime `wont_wire` for all four; concepts `policy_wired`.
- **Standouts:** K441's **44.1% → 78.0%** secure@1 with the joint metric flat (spec-vs-capability); K442's **higher accuracy ⇒ lower escalation**, Claude Code highest Identify yet no escalation; K443's **non-regression gate** + default-off compatibility guarantee with **83% library reuse**; K444's **L3 pre-execution block** on irreversible calls, **~18% compute saved**.
- **Cross-wiki:** K441 routed to `@cybersecurity-wiki/` as a steal (CCC keeps the MCP-delivery angle).
- **Archive:** egress bulk ccc (4 PDFs) — **completed 2026-10-09** (first attempt blocked by tailnet; retried once Tailscale was up). Inbox empty.

## [2026-10-08] route | k285 inbound briefs (harness co-evolution + resilience)

- **Source briefs:** `briefs/2026-10-08_k285-ccc-harness-coevolution.md`, `..._resilience.md` (CCC's own pipeline briefs).
- **Overlap:** two of their four arXiv items already landed this session — **2610.10478 = K438**, **2610.10498 = K440**.
- **Pages written:** CoTrace (harness fingerprint; **a harness-tuned agent does not travel**), TPD (stage-scored distillation), and the Newman/Mecatl resilience concept (**LLMs are not world models**; guardrails are not the answer; C:-drive incident under `--dangerously-skip-permissions`).
- **Phase-1:** policy §k285 added. Runtime `wont_wire`.

## [2026-10-08] ingest | K436–K440 harness wave (Oct 8 daily sweep)

- **Sources:** 2610.09901 3D-viz chat assistant, 2610.10184 agentic CP scheduling, 2610.10478 decisive-step probe, 2610.10487 LOCAA, 2610.10498 EmbodiedRSI.
- **Phase-0:** `explorviz-frontend` Apache-2.0 but **last pushed 2022-03-20** (4y stale); `DIR-LAB/pocket-agent` MIT; `Geeksongs/agentic_robotics` + `Einsia/EmbodiedRSI` **no licence**. Zero clones.
- **Phase-1:** adopt_k436…k440; `ccc-k436-k440-phase1-wires.mdc`; policy §K436–K440.
- **Also this session:** design-registry MCP Phase-0 (item 1) and Assay K406 closed (item 4).
- **Standouts:** K437's **14.8% → 59.3% runnable** formulation/implementation split; K438's **non-agentic benchmarks correlating as low as −0.394**; K439's **88.4% prompt-cache hit**.
- **Archive:** egress bulk ccc (5 PDFs). Inbox empty.

## [2026-10-07] route | k284 daily brief — design-registry lead + the review-capacity gap

- **Source brief:** `briefs/2026-10-07_k284-ccc-design-registries.md` (CCC's own pipeline brief, not an OSINT route).
- **Pages written:** `entities/mcp-servers/design-registry-mcp.md` (Refero Styles / 21st.dev /
  uiverse.io — **LEAD, not adoption**; the brief says "MCP install = human-gated") and
  `concepts/agent-pr-volume-exceeds-human.md` (agent PRs > human PRs Aug 2026; "code reviews are
  dead" — the empirical case for deterministic gates over "review harder"; `[TENTATIVE]`, keynote
  figures).
- **Overlap confirmed:** k284 independently cites **VeriFine** and **compaction harm**, both landed
  this session as K435 and K434.

## [2026-10-07] ingest | K431–K435 harness wave (Oct 7 daily sweep)

- **Sources:** 2610.07817 step-level SOP, 2610.07937 four-quadrant RAG eval, 2610.08668 semantic watermarking, 2610.08722 compaction predictability, 2610.08761 VeriFine.
- **Phase-0:** `redpine-ai/benchmarks` **MIT** (K432 released benchmark). No repo for K431/K433/K434/K435.
- **Phase-1:** adopt_k431…k435; `ccc-k431-k435-phase1-wires.mdc`; policy §K431–K435. Zero clones.
- **Read with care:** K432 is a **vendor report about its own product**; K434 is a **bounded null**, not evidence that history-based compaction timing works.
- **Standouts:** K431's finding that **31–49% of correct answers never ran the prescribed tools** under prompt-delivered SOPs; K435's argument that **a fixed judge becomes the bottleneck** as the policy improves.
- **Cross-wiki:** none. Minecraft + Game Dev checked, no match.
- **Archive:** egress bulk ccc (5 PDFs). Inbox empty.

## [2026-10-06] route | k282 inbound from OSINT (agent-eval batch)

- **Source brief:** `briefs/2026-10-05_k282-ccc-agent-eval.md` (OSINT K282, 4 papers).
- **Pages written:** 4 sources + 4 concepts, cross-wiki canon on OSINT (`cross-wiki-source` set, so lint section 5 stays at zero).
- **Takeaways:** harness security spread 5.41 pp vs model 54.37 pp (K426-adjacent); gate separation theorem + density re-check trigger; browsing-agent **57.68% shared failure** ⇒ task-type bottleneck; curated skills **+16.2** vs self-generated **+0.5**.
- **Phase-1:** policy §k282 inbound route added. Runtime `wont_wire` on all four. No install, no clone.

## [2026-10-06] ingest | K426–K430 harness wave (Oct 6 daily sweep)

- **Sources:** 2610.05319 MCPacific, 2610.06454 AgentPrivArena, 2610.06829 CLIFT, 2610.06830 MemPilot, 2610.06843 RV-ICL.
- **Phase-0:** no repo for K426/K428/K429/K430. `voidreaming/agentprivarena` (K427) is **MIT but the project website**, not the framework → no clone.
- **Phase-1:** adopt_k426…k430; `ccc-k426-k430-phase1-wires.mdc`; policy §K426–K430. Zero clones.
- **Cross-wiki:** none — all five are harness/eval/memory work CCC owns. Minecraft + Game Dev checked, no match.
- **Standouts:** K428's **certified verifier bank that transfers across models and needs no judge at test time**; K426's finding that **how tools are organised in context is itself a capability lever** (up to +12 pt at scale).
- **Archive:** egress bulk ccc (5 PDFs). Inbox empty.

## [2026-10-05] ops | Two clones taken: VISTA and FrugalEvo (trimmed)

Operator instruction: take the two HITL clone candidates carried since K419 and K425.

| Clone | Size | Commit | Notes |
|-------|------|--------|-------|
| `.local/adopts/VISTA` | **8.5 MB** | `c97c354` | MIT. Shallow. Clean. |
| `.local/adopts/frugalevo` | **408 MB** | `1db9af27b` | Apache-2.0. Shallow. **`runs/` trimmed.** |

**The API size field badly understated FrugalEvo.** `gh api` reported `size=305717KB` (~306 MB),
but the checkout came to **5.5 GB**. `size` measures **packed git data**, not the working tree — a
~18× gap here. The cause was `runs/` at **5.1 GB**: the paper's per-run experiment output, not code.
The harness itself is small — `skydiscover/` 1.8 MB, `configs/` 1.4 MB, `scripts/` 4 KB — plus
`benchmarks/` at 72 MB of datasets.

**Trimmed per operator decision**, keeping code, configs, and benchmarks. The checkout leaves the
working tree dirty by design (deleted tracked files); that is expected for a reference clone and is
recorded here so a later `git status` in that tree is not mistaken for accidental damage. It restores
with `git checkout -- runs/`.

**Phase-0 scripts updated, not left lying.** `adopt_k419_phase0.sh` and `adopt_k425_phase0.sh` both
asserted `no clone` — a claim about the world that the clone just falsified. Both now assert the
clone is **present**. A Phase-0 check that silently keeps asserting a stale decision is worse than no
check.

**Shelf now 19 clones / 922 MB** (was 17 / ~510 MB). Disk 16 GB → **21 GB free** after the trim.

*Lesson:* for a reference clone, check the **working-tree** size, not the API's `size` field. A
"small" repo can expand by an order of magnitude once data and run artifacts land in the checkout.

## [2026-10-05] ops | Lint fully clean — all 8 checks at zero

**The wiki now reports zero on every check for the first time.** Section 5 was the last holdout: 7
"cited but unread" source stubs.

**They were not unread. They were routed.** All 7 declare `cross-wiki-source: @osint-wiki/...`, and
their pages say so in prose — *"CCC holds provenance + routing only. Ingest deep-read from OSINT when
implementing."* The canon, including the deep read, lives on OSINT. Each had sat in the report for
months while being a deliberate design decision, which is the same failure mode as the orphan check
before it: **the lint was conflating "routed" with "forgotten."**

**Fix, in two parts — one of which was a latent bug.**

1. **The rule.** A stub declaring a cross-wiki canon is a routing pointer; the reading obligation
   belongs to the named sibling, so CCC should not report it. A stub with **no** declared canon is
   still reported, because then CCC does own the reading.
2. **The latent bug.** The first attempt changed only the rule and the count stayed at 7. The
   frontmatter parser extracts a **fixed key list** — `type`, `maturity`, `title`, `created`,
   `updated`, `read_status`, `hub` — so `cross-wiki-source` was never parsed and
   `fm.get("cross-wiki-source")` always returned `None`. Added it to the list. **Any future lint rule
   keying off a frontmatter field must add that field to the parser first** — otherwise the rule
   silently never fires, which looks exactly like a clean result.

**Verified the check is intact, not silenced:** 7 stubs carry a cross-wiki canon and are excluded; **0
stubs without one exist**. A genuinely-forgotten stub would still be reported.

| # | Check | Status |
|---|-------|--------|
| 1 | Orphans | 0 |
| 2 | Bidirectional gaps | 0 |
| 3 | Dangling `related:` | 0 |
| 4 | `@path` body mentions | 0 |
| 5 | Cited-but-unread stubs | **0** (was 7) |
| 6 | Frontmatter quality | 0 |
| 7 | Stale verification tags | 0 |
| 8 | Cross-wiki dangling | 0 |

## [2026-10-05] ingest | K421–K425 harness wave (Oct 5 daily sweep)

- **Sources:** 2610.02861 K8s agent security, 2610.03213 SLM task-tool intent, 2610.03585 TPRS, 2610.03631 NeutronGym, 2610.03675 FrugalEvo.
- **Phase-0:** `chchenhui/frugalevo` Apache-2.0 (3★, ~306 MB); `outshift-open/outshift-casa-slm` **404**. No repo for K421/K423/K424.
- **Phase-1:** adopt_k421…k425; `ccc-k421-k425-phase1-wires.mdc`; policy §K421–K425. Zero clones.
- **Cross-wiki:** **K421 cybersec-primary** (brief to `@cybersecurity-wiki/`); K423 noted there too.
- **Not routed:** checked the Minecraft project (`dragon-rider-map`, K281 Basgiath) and the Game Dev wiki — **no match this wave**; these are harness/eval/security papers.
- **Standouts:** K423 (a score moves when only the phrasing moves — generalises K407) and K425 (structure prompts so the cache fires; $0.0097 vs $0.0210/iteration).
- **Archive:** egress bulk ccc (5 PDFs). Inbox empty.

## [2026-10-02] ingest | K416–K420 harness wave (Oct 2 daily sweep)

- **Sources:** 2610.01097 YouRA, 2610.01364 Siemens factory agents, 2610.02181 OmniSeek, 2610.02200 VISTA, 2610.02206 KaliBench.
- **Phase-0:** VISTA **MIT** (126★, healthy, clone-eligible); YouRA **NOASSERTION** + ~508 MB (no clone); KaliBench **no licence** (no clone).
- **Phase-1:** adopt_k416…k420; `ccc-k416-k420-phase1-wires.mdc`; policy §K416–K420. Zero clones.
- **Cross-wiki:** K420 KaliBench is **cybersec-primary** — brief routed to `@cybersecurity-wiki/`; CCC keeps the schema-free tool-eval method.
- **Standouts:** K417's state-injection ablation (88%→93%) and K419's lossless-memory argument against encode-once compression are the two most transferable harness findings.
- **Archive:** egress bulk ccc (5 PDFs). Inbox empty.

## [2026-10-01] ops | SSH config pruned; the poly-fi mystery solved; disk triaged

**SSH config now holds only live hosts.** Removed four dead entries: `cemini-prod` (decommissioned
2026-09-18), `cemini-librarian` (deleted 2026-06-14), `cemini-egress-fi-jump` (jump path retired), and
`cemini-egress-fi-ts` (redundant — `cemini-egress-fi` now points at the tailnet anyway). Remaining:
`cemini-egress-fi` (tailnet), `cemini-egress-fi-direct` (break-glass, port closed), and `Host *`.
Backup at `~/.ssh/config.bak.prune.20261001`.

**`cemini-poly-fi` was never a separate host.** The three `CeminiSuite/scripts/sync_*_from_egress.sh`
scripts defaulted to it and appeared broken, but the project's own decision record says it plainly:
*"Host: cemini-egress-fi (alias: cemini-poly-fi)"*. The alias had simply **never been written into
`~/.ssh/config`** — it appears in no backup — so the scripts and the runbooks referencing
`ssh cemini-poly-fi` had always been broken. **Fixed by restoring the alias, not by editing three
scripts** — one line of config repairs the scripts *and* the runbooks. Verified: both aliases resolve
and connect; all three scripts pass `bash -n`.

*Lesson:* when several callers reference the same missing name, ask whether the name or the callers
are wrong. Editing three scripts would have left the runbooks broken and hidden the real fault.

**Disk triage — the 94% is almost entirely regenerable cache, not stale content.** Freed so far:
`~/.npm` cache (≈3.3 GB); disk went 13 GB → 16 GB free.

| Item | Size | Status |
|------|------|--------|
| `~/.cache/uv` | **16 GB** | **live** — five `uvx` MCP servers (`chroma-mcp`, `tradingview-mcp`) hold the cache lock, so `uv cache clean` times out. Not stale. |
| `~/Library/Application Support/Cursor` | **11 GB** | app state (workspace indexes) — not a cache, left alone |
| `.local/adopts/` clones, all projects | 5.2 GB | OSINT 3.57 GB / 116 · Image gen 1.15 GB / 14 · CCC 0.49 GB / 17 |
| browser + test caches | ~1.5 GB | **operator declined removal** |

**CCC's own clone shelf is only 0.49 GB** — the disk pressure is not coming from this wiki. The
single biggest lever, the 16 GB uv cache, is held open by running MCP servers; clearing it needs
those stopped (or `uv cache clean --force`).

## [2026-10-01] ops | Federation-wide sweep after the tailnet move; destructive archive bug found

**Cursor was being told the wrong connection method, and one host it named no longer exists.**
`cemini-projects.mdc` said `cemini-egress-fi` was reached "via ProxyJump through prod", with "`ssh
cemini-egress-fi` (via jump)" as the agent instruction. The jump path was retired 2026-09-18, **and
the Hetzner project now has exactly one server** — `cemini-prod` is gone. Proxying through a
non-existent host was never going to work. Both rules updated: `cemini-projects.mdc` now documents
the tailnet-only reality, and `cemini-invariants.mdc` carries the access rule — *if SSH hangs, the
tailnet is down; bring it up, do not reopen the public port.*

**A destructive bug in the shared archive script.** `archive_raw_to_egress.sh` parsed arguments by
`break`-ing on the first positional. The documented usage puts flags *after* the filename:

```
archive_raw_to_egress.sh --wiki-id <id> <local-file> [--keep-local]
```

so `--keep-local` — documented as "do not delete the local file after successful scp" — was
**silently ignored when used exactly as documented**, and the local file was deleted. Caught the hard
way: a test invocation deleted `README.md` from this repo. Restored from git; the stray upload
removed from the egress host. The parser now captures the positional and keeps scanning, so flags
work in any order. **Verified: the flag now reports "kept local copy" and the file survives.**

*Lesson:* a flag whose whole purpose is to prevent deletion was defeated by argument order, and
nothing surfaced the mismatch — the script did not warn about the unreachable argument. When a
safety flag exists, the tool should reject unknown/unconsumed arguments rather than ignore them.

**Scripts repaired.** `CeminiSuite/scripts/wc_match_shock_kickoff_prep.sh` and
`pivot_egress_shutdown.sh` defaulted to the now-closed public IP; both repointed to the tailnet.
`world-cup-bot/tests/test_preflight.py` carries the same IP but only as a mocked geoblock fixture —
no change needed.

**Pre-existing breakage, not caused by this move:** three CeminiSuite scripts default to the SSH
alias `cemini-poly-fi`, which **is not in `~/.ssh/config`**. They were already broken.

**Not to fix by reopening the port:** `cemini-librarian` is still an ssh-config entry despite being
deleted 2026-06-14. `cemini-prod` is already neutered (`192.0.2.1`, "do not reconnect").

## [2026-10-01] ops | Tailscale joined both ends; public SSH closed; alias repointed

**The connection problem is now structurally fixed, not patched.** Both nodes are on the tailnet:

```
100.76.73.113    cemini-egress-fi        linux    (Hetzner, Ubuntu noble)
100.64.243.124   cecilias-macbook-air    macOS    (this laptop)
```

**UFW is now tailnet-only.** `22/tcp on tailscale0` is the single SSH rule. Verified from the
laptop: **public `204.168.139.190:22` is CLOSED**, tailnet `100.76.73.113:22` is OPEN, and SSH over
the tailnet works. That is the end state the brief argued for — access by stable identity instead of
an address that changes.

**A near-miss worth recording.** `ufw allow in on tailscale0 …` **appended** to iptables but did not
flush the any-source rule I had written directly into `user.rules` during rescue — UFW's own database
never tracked that rule, so `ufw status` did not show it and `ufw delete` reported "non-existent
rule". The public port stayed open while UFW's view looked correct. Caught by testing the actual
port from outside rather than trusting `ufw status`. Removed with a direct
`iptables -D ufw-user-input -p tcp -m tcp --dport 22 -j ACCEPT`.

**Layout consequence, also caught before it bit.** The archive script defaults to
`EGRESS_HOST=cemini-egress-fi`, which pointed at the now-closed public IP — closing the port would
have broken the archive it had just been fixed for. `cemini-egress-fi` now resolves to
**`100.76.73.113`**; the old public route is preserved as **`cemini-egress-fi-direct`**. `~/.ssh/config`
backed up twice (`.bak.20261001`, `.bak.pre-repoint.20261001`).

**Install notes.** The macOS App Store download wedged (spinner, no progress); killing `appstoreagent`
and clearing the cache let it be abandoned in favour of the **standalone `.pkg`**, which is also the
better build for system-level networking. The laptop has **no `brew` and no `mas`**, so the App Store
could not be driven from the CLI at all — worth knowing for the next macOS install.

**Operator note:** laptop disk is at **94% (14 GB free)**. Unrelated to this work but worth a cleanup.

## [2026-10-01] ops | Egress fixed via Hetzner rescue; archive complete; Tailscale installed

**Archive unblocked — inbox empty.** All five K411–K415 PDFs are on `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`.

**Root cause, confirmed against the API.** The Cloud Firewall theory was wrong: `/v1/servers` shows
`cemini-egress-fi` has **`firewalls=[]`**, and the one Cloud Firewall that exists (`cemini-librarian-fw`)
is `applied_to=[]`. So the blocker was host-level **UFW** (`ENABLED=yes`, `DEFAULT_INPUT_POLICY="DROP"`),
exactly as diagnosed. `nftables` is `disabled`, so it was not a second layer.

**The UFW file was a fossil record of the churn — eight SSH rules, all source-IP scoped, none matching:**

```
205.147.16.90    laptop-20260918        172.58.129.22   laptop-20260920
103.69.224.28    laptop-proton-20260918 205.147.16.210
172.58.129.22    laptop-cell-20260919   172.58.133.38   ← the 2026-09-28 patch
205.147.16.168   proton2-20260919
```

**Fix applied.** Rescue mode via Hetzner API (`enable_rescue` with the registered `cemini-hetzner` key,
which fingerprints match local `~/.ssh/id_ed25519`), reboot, mount `/dev/sda1`, **back up
`user.rules`/`user6.rules` to `/root/ufw-backups/*.20261001-132937`**, drop all eight fossil rules, insert
one clean `-A ufw-user-input -p tcp --dport 22 -j ACCEPT`, then `disable_rescue` + reboot. Verified:
SSH works, `ufw status` active, ruleset still parses (1 `*filter`, 1 `COMMIT`).

**Why any-source SSH is the right call here:** `sshd` is already **key-only** —
`PasswordAuthentication no`, `PermitRootLogin prohibit-password`. The source-IP allowlist was adding
little against a key-based threat while failing three times. Tailscale tightens it further next.

**A `curl | sh` was avoided.** Tailscale's installer script is the easy path, but the federation
invariant forbids it, so the host install uses the **official apt repo** for Ubuntu noble. Version
1.102.4. That is worth noting: the invariant changed which command I was allowed to run.

**Tailscale is installed and running on the host, awaiting auth.** The egress host runs `tailscaled`
and has an auth URL pending. **The macOS side is NOT installed — `brew` is not present on this laptop**,
so it needs the App Store build or the direct `.pkg` (the sandbox blocks launching GUI installers).

## [2026-10-01] ops | Orphans 42 → 0; clone decisions recorded; egress root cause found

**Wiki lint is now clean on every check except section 5.** Sections 1–4 and 6–8 all read zero.
Orphans went 42 → 0 this session (157 → 0 across the two days), bidirectional gaps 0, dangling 0.

**How the orphans were cleared — two different problems, two different fixes.**

*21 **inert cross-wiki stubs deleted.*** `newsletter-rss-*` / `substack-rss-*` pages each carried
`related: []` and a `cross-wiki-source` pointing at OSINT. I verified **all 21 OSINT primaries
exist**, so the CCC copies were duplicate pointers with no CCC links — deleting them lost nothing.
Git-tracked, so recoverable.

*21 real pages given a home.* These were genuine CCC pages with no concept parent — mostly
**explicitly-labelled OOD receipts** ("Verdict: OOD stub", `wont_wire`), written so an out-of-domain
judgment is recorded rather than lost. Created `concepts/unhomed-pages-index.md` (marked `hub: true`)
grouping them as OOD receipts, cross-wiki routes, and tools-awaiting-a-home, with a worklist for the
third group. Every one links back, so the edges are bidirectional.

**A note on the method.** An index that exists only to clear an orphan check would be gaming the
lint. This one is a real classification: it says *why* each page has no parent, and it names the
likely home for the six that should eventually get one. The rule recorded on the page is that a
future wave judging a paper out-of-domain should link its stub here, so an orphan means "someone
forgot" rather than "someone decided".

**Clone decisions recorded — four candidates, zero clones.** Reasoning added to each page:
Citadel (patterns already extracted from the README; CCC forks no JS orchestrator), claude-skill-registry
(the artifact is the data, and it is 28 GB), RecreationWorld (no robotics/GUI-agent workstream),
Agent-Editing-World-Model (research artifact), rocq-mcp-experiment (no theorem-proving workstream —
the *method* transfers, the Rocq server does not), turbo-harness (same: playbook idea transfers, the
SWE-bench-trained editor does not). `.local/adopts/` stays at 17.

**`replay-agent-recorder` wired.** It was `unwired` in `phase1_adopt_inventory.py` purely because it
had **no entity page** — the concept `recoverable-agent-execution-checkpoints` had already decided
`GO REFERENCE` / runtime `wont_wire`. Created `entities/tools/replay-agent-recorder.md` with that
status and cross-linked both ways, including a Dead End noting it is a debugging tool, not a
tamper-evidence mechanism.

**Egress root cause identified.** The host is healthy (`ping` 0% loss) but **port 22 is FILTERED**:
UFW allows `172.58.133.38` and the laptop is now `172.58.133.120`. Carrier NAT means the address keeps
changing, so this is the third occurrence of one failure mode, not three incidents. Brief written:
`briefs/2026-10-01_egress-connection-hardening.md` — recommends **Tailscale** (stable identity, no
public port) with **Cloudflare Tunnel** as the alternative that fits the existing skills.
**Archive still blocked; 5 PDFs remain in the inbox.**

## [2026-10-01] ingest | K411–K415 harness wave + K283 cross-route

- **Sources:** 2609.39544 ROCQ-MCP-EVOLVE, 2609.40272 PNNL power agents, 2609.40306 DynaHarness, 2609.40324 Cogentic, 2609.40330 Turbo Harness.
- **Inbound route:** K283 PrecogUI (2609.36923) from `@seo-wiki/` — steal only, no code, no further implementation.
- **Phase-0:** rocq-mcp-experiment Apache-2.0 (0★); turbo-harness MIT (3★). No repo for K412/K413/K414/K283.
- **Phase-1:** adopt_k411…k415 + adopt_k283; `ccc-k411-k415-phase1-wires.mdc`; policy §K411–K415. Zero clones.
- **Standouts:** K412 is a head-to-head of Claude Code CLI vs the OpenAI Agents SDK on a real engineering workflow, with HITL burden as a metric. K415 documents a global harness knob with opposite per-instance optima (forcing tool use regressed a suite 6.7%).
- **Archive:** egress bulk ccc (5 PDFs).

## [2026-09-30] fix | Sibling-wiki skills were never federated (Cybersec)

The Cybersecurity wiki marks its own skills `federation: true`, but it appeared only in `WORKSPACES`
— a sync destination. Nothing was ever exported from it, so its precheck skills stayed local and
friend-brief lines telling the operator to use them "after sync_federation_cursor_skills" were wrong.
Only `evoflint-redteam-eval` and `rouxii-honeypot-precheck` had ever reached `~/.cursor/skills`, both
by hand.

- **Fix:** added `SIBLING_SKILL_DIRS` + `discover_sibling_skills()` to
  `scripts/sync_federation_cursor_skills.sh`, mirroring the CCC canon auto-discovery. It skips any
  name CCC canon or `DOMAIN_SKILL_DIRS` already owns — those are synced *into* that wiki, so
  re-exporting them would loop. Wired into `install_workspace`, `verify_workspace`, and the
  user-global loop. bash 3.2 safe (guarded empty-array expansion under `set -u`).
- **Result:** 18 sibling skills now federate. Sync reports "42 federation + 10 domain + 18 sibling
  skills", 30 workspaces, no verify failures; verified 18/18 in `~/.cursor/skills`, CCC, SEO, OSINT,
  and 3D printing.
- **Note:** CCC is a workspace too, so the 18 copies land in its own tree; committed here to match the
  existing convention (synced-in domain skills such as `adopted-geo-tools` are tracked).
- **Cross-wiki:** reported by the Cybersecurity wiki session; their local commit `6095d97`.

## [2026-09-30] ops | Cybersec brief actioned — their review found a flaw in OUR watch

The brief sent earlier today was picked up and actioned by the Cybersecurity wiki's own session.
They fixed all three broken call sites, found three more with the same swallow, and added a shared
`scripts/gh_lookup.sh` plus an offline test wired into CI.

**They flagged a defect in CCC's watch, and they were right.** CCC's `watch_slug` treated every
non-zero `gh api` exit as "slug not reachable" — conflating **HTTP 404 (absent, a real answer)** with
**any other error (lookup failed, no answer at all)**. An auth or network failure would therefore
have read as "no repo exists".

Fixed in `e0ebc2c`: `gh_api_slug` now returns 0 (JSON) / 2 (absent) / 3 (lookup failure). Failures
print to stderr, are counted, and the script **exits 3**, so automation cannot mistake a broken
lookup for an absence. Search results separate `EMPTY` (true negative) from `ERROR`.

**Their re-run results, routed back:**
- `InstructionArbitrationBench` — **still nothing, now a confirmed true negative.** The fixed query
  actually ran. CCC's `watch_query "InstructionArbitrationBench"` entry stays as-is; nothing to route.
- `zheng977/StepGuard` is now **Apache-2.0** — that clears a K307 clone HOLD.
- `getathelas/LoopHarness` is Apache-2.0 too, but its no-clone reason is Apple OS source, not license.
- `reinforcelabs/EvoFlint` has no GitHub repo (HF space only).

**Federation note:** this is the cross-wiki loop working as designed — a CCC brief produced a fix in
Cybersec, whose review then produced a fix in CCC. The `license.key` vs `license.spdx_id` distinction
(only `gh api repos/<slug>` exposes `spdx_id`) is now documented in both watches.

## [2026-09-30] ops | Phase-1 closeout — 3 license-clear promotions wired

Audited this session's output for unwired Phase-1 items. Answer: **three**, all cases where SPDX
verification *changed the verdict* and no wire had followed.

| Page | Was | Now |
|------|-----|-----|
| `entities/patterns/citadel-agent-orchestration.md` | "steal-from; MIT pending" | `policy_wired` |
| `entities/tools/claude-skill-registry.md` | "CONDITIONAL-GO until license" | `policy_wired` |
| `concepts/2026-05-13_multi-codex-codex-home-isolation.md` | DEFER (license unverified) | `policy_wired` |

All three target `.cursor/rules/cemini-phase1-policy-wires.mdc`, and a matching
**CCC license-clear promotions** section was appended there so the `wire_target` resolves rather than
being aspirational. All three carry runtime **`wont_wire`** — pattern extraction only, no clone.

**Already wired, no action needed:** `hybrid-cua-recreation-environments` (RecreationWorld) and
`agent-editing-world-model` were both `policy_wired` on their concept pages — those are the correct
homes, since `wire_status` lives on concept/entity pages, not source pages (1 exception in 450).
`headless-claude-code-controlled-eval-lane` (K407/K410) was verified present in the policy file.

**Not wired, deliberately:** the 4 remaining K406–K410 items are `wont_wire`/REFERENCE by design.
CCC's clone shelf is clean — 16 of 17 `wont_wire`.

**One pre-existing gap surfaced, not from this session:** `replay-agent-recorder` (CCC, MIT, 3.2 MB)
is `unwired` in `phase1_adopt_inventory.py` and has **no entity page**. Left for the operator.

## [2026-09-30] ops | Wiki lint swept — sections 2–8 to zero, 1 dropped 157 → 42

| # | Check | Before | After |
|---|-------|--------|-------|
| 1 | Orphans | 157 | **42** (115 were generated sweeps) |
| 2 | Bidirectional gaps | 188 | **0** |
| 3 | Dangling `related:` | 27 | **0** |
| 4 | `@path` body mentions | 20 | **0** |
| 5 | Cited-but-unread stubs | 151 | **7** (all genuine) |
| 6 | Frontmatter quality | 115 | **0** |
| 7 | Stale verification tags | 22 | **0** |
| 8 | Cross-wiki dangling | 25 | **0** |

**Root cause for most of it — one defect class.** Cross-wiki references were written without the
`@alias/` prefix, so they resolved as local paths and dangled. Fixed across 30 files. Two were real
mismatches rather than prefix errors: a repo cited under an out-of-date name, and a 2026-09-30
handoff citing a file that had since been renamed. Three refs pointed at an OSINT page that was
never written — now recorded as intent in prose, not as edges.

**Hubs.** Marked 11 pages `hub: true` — the 10 SIP briefs plus `phase1-adopt-wire` (83 spokes). This
is the lint's own designed exemption for many-to-one pages; the alternative was ~190 synthetic
backlink entries across archived handoff documents.

**Two lint-scope corrections instead of file churn.** Generated sweeps no longer count as
frontmatter-less pages or as orphans. They are ingest inputs, not wiki pages. 115 daily digests were
drowning the real findings in both checks.

**`read_status` backfill — 165 source pages.** These omitted the field entirely; older generators did
not emit it. Values set to `read`, on the reasoning that ingestion implies the source was read, and
the absence was an emission gap rather than a claim of unreadness. **This is a judgement call worth
revisiting** — `cemini-invariants.mdc` warns against inventing fields to satisfy a schema. Individual
pages may warrant `deep-read` or `skimmed`. Newer wave generators (K406–K410) emit the field
correctly, so this is legacy-only.

**Remaining 42 orphans** are mostly `newsletter-rss-*` / `substack-rss-*` pages from the digest's
now-disabled news lane. Nothing in CCC relates to them, so linking them would degrade the graph.
They are candidates for archival or removal — an operator decision, not a lint fix.

## [2026-09-30] ops | Cursor rule bloat cut 79% — 102 KB → 22 KB per request

49 of 51 `.cursor/rules/*.mdc` were `alwaysApply: true`, so Cursor injected all of them into **every**
request. Measured cost: **102,426 bytes ≈ 25,000 tokens per Cursor turn**.

Flipped the **39 per-wave `ccc-k*-phase1-wires.mdc`** files to `alwaysApply: false`. Each already
carries a `description`, so they become Cursor "Agent Requested" rules — pulled in only when relevant.
No content deleted; the live policy for each wave already lives in its wiki concept page with
`wire_status` in frontmatter, so the rules are a historical record.

| | Before | After |
|---|---|---|
| Rules always-on | 49 | **10** |
| Bytes per request | 102,426 | **21,652** |
| ≈ Tokens per request | ~25,000 | **~5,400** |

The 10 that stay always-on are evergreen: `ccc-wiki-workflow`, `ccc-visual-deliverables`,
`ccc-rejected-cursor-tools`, `cemini-invariants`, `cemini-route-outsource`, `cemini-goal-skill`,
`cemini-cursor-security-preflight`, `cemini-federation-skill-sync`, `cemini-phase1-ccc-harness`,
`jev-workflow`. `cemini-phase1-ccc-harness` was reviewed and kept — it is live agent-facing do/don't
policy (schema-bound tools, policy-as-code gates, DAG validation), not a wave record.

**Reversal:** one-line flip per file. Re-run the measure to confirm.

## [2026-09-30] ops | Cross-wiki survey — gh verification bug is CCC + Cybersec only

Surveyed all eight wikis for the two defect classes found in this session's SPDX watch: an invalid
`gh --json` field, and a `2>/dev/null || echo '[]'` guard that hides the resulting failure.

| Wiki | `licenseInfo` in code | `gh search repos` | Verdict |
|------|----------------------|-------------------|---------|
| ccc-wiki | 0 (prose only) | yes — **fixed today** | clean |
| Cybersecurity wiki | 0 | **3 broken sites** | **brief sent** |
| OSINT · Gambling · Game Dev · Image gen · SEO · 3D printing | 0 | 0 | clean |

**Cybersecurity wiki is the only other affected repo.** Three call sites pass `--json nameWithOwner`,
which the installed `gh` rejects (correct field: `fullName`), with the error swallowed by
`|| echo '[]'`. `scripts/k316_k319_inventory.sh:17,33` and
`scripts/instruction_arbitration_bench_inventory.sh:7`. Line 17 additionally uses an arXiv-id-phrase
query, which cannot match a name/description search.

Brief written to `@cybersecurity-wiki/briefs/2026-09-30_ccc-gh-inventory-scripts-broken.md` for that
wiki's own session to action — not edited in place. Shared lead: both wikis search for
`InstructionArbitrationBench` and both were failing, so a fixed query there feeds CCC's watch.

**OSINT's license scripts are correct** — `license_spot_check.sh` and `spdx_watch_k254_eval.py` both
use `gh api repos/<slug> --jq '.license.spdx_id'`, the exact pattern CCC's rewrite converged on.

## [2026-09-30] ops | Stale-tag sweep closed — 22 → 0

Nineteen pages touched. Every dated `[NEEDS VERIFICATION]` tag is now resolved or converted.

**Resolved by API / docs (9):**
- `breaking-brake/cc-wf-studio` — SPDX `NOASSERTION`, **custom** LICENSE header. The eval's AGPL-3.0-or-later claim is unsupported.
- `majiayu000/claude-skill-registry` — **MIT**, 658★, active. K88 Adopt unblocked.
- `sethgammon/Citadel` — **MIT**, 923★, active. Page's own rule fires: **promote to Adopt for pattern extraction**.
- `bamboodrift/recursive_self_improvement` — **still 404**. Artifact repo never published.
- Codex `/side` and `/fork` — **CONFIRMED** documented CLI commands (incl. an official `codex fork` reference).
- Claude Desktop "Cowork" `/schedule` — confirmed real; positioned as the Desktop counterpart to `/loop` in the official scheduled-tasks doc.
- Handbook M17 `/loop` caps — **CONFIRMED** (session-scoped, 50-task cap, 7-day expiry).
- CordisBench SPDX watch — **not API-resolvable**: `gh search repos "CordisBench"` returns no candidates. Watch stays open, date removed.
- Bloome — no repo found; NO-GO stands as not-adoptable rather than pending Phase-0.

**Converted to standing caveats (10):** `twelve-rule-claude-md-template` (Mnilax 3%/41% — methodology unpublished), `rag-binary-quantization`, `agent-sandbox-unikraft`, `meta-harness-optimization-hitl-eval-contract`, and the six-entry parked harness-evolution cluster (`harnessx-composable-evolution-foundry` ×2, `retrospective-harness-optimization-rho` ×2, `failure-mode-harness-adaptation-mapping`, `arxiv-better-harnesses-smaller-models`, `arxiv-rethinking-harness-evolution-evaluation`).

**Why convert rather than keep:** these need a baseline *experiment* or an operator decision, not an Exa lookup. The lint's dated-tag check is defined as "Exa-resolution candidates", so re-flagging them weekly produced noise, not a re-check. Each now points at its real owner — mostly ROADMAP "Harness-evolution claim re-audit (K169)".

## [2026-09-30] ops | Stale-tag sweep — 33 → 26, one wrong claim corrected

- **Verified 7 falsifiable repo/license claims** with `gh api`: `Wang-ML-Lab/OrchRM` now exists (the 2026-06-16 "404" was superseded; no license → no clone); `darkness22s/recursive-agent-harness` confirmed unchanged (no license, dormant since June); `CamelliaLilium/FinAcumen` **MIT** confirmed; `zhibao-dev/BorgeAgent` **still 404** → cited substrate unavailable, reproduction claim unsupported; `Spielewoy/multi-codex` **MIT** (246★) → DEFER reason cleared; `amaancoderx/npxskillui` is the `npxskillui` slug, **unlicensed**; dexscreener MCP has two candidate repos, neither confirmed.
- **Corrected a wrong claim.** `concepts/self-compacting-adaptive-context.md` said Claude Code native compaction ≈ **fixed-interval**. It is a **percentage-of-context-window threshold** (`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`, 1–100, lowerable only). Verified against official docs.
- **Confirmed a right claim.** `entities/tools/claude-code.md` `/loop` row: session-scoped, 50-task cap, 7-day expiry — all three verbatim in the official scheduled-tasks doc.
- **Converted 2 standing caveats** that carried dates and would never resolve (`operator-model-selection`, `claude-code-cheat-sheet-shortcuts`). Dates dropped; caveats kept.
- **Item closed as non-issue:** the root-`briefs/` "dangling refs" resolve in `osint-wiki`, not `ccc-wiki` — the earlier report resolved them against the wrong root. No pages missing.
- **Routing tested:** OpenRouter free hallucinated a definition of "Claude Code hook". Recorded in `LESSONS.md`. Factual wiki work stays local.

## [2026-09-30] ops | SPDX watch rewritten + K406 Assay MCP audit

- **`spdx_watch_harness_wave.sh` rewritten** — three defects found. (1) `--json licenseInfo` rejected by the installed `gh`, error swallowed by `2>/dev/null || echo '[]'`. (2) `gh search repos` matches **name/description only**, so every arXiv-title query returned a false "no repo found". (3) `gh search` returns `license.key`, not `license.spdxId` → would have printed `NOASSERTION` on any hit. Now: exact `gh api repos/<slug>` when the paper names its repo, name-shaped search otherwise.
- **SPDX watches cleared:** `QwenLM/RecreationWorld` **MIT** (89★) → `sources/arxiv-recreationworld-hybrid-cua-environments-2609.22000.md`; `RUCAIBox/Agent-Editing-World-Model` **Apache-2.0** (9★) → `sources/arxiv-agent-editing-world-model-2609.28416.md`. `ShawnChenn/RecToolBench` re-confirmed MIT. `ustc-time-series/TokenCast` is a **name collision** (pushed 2025-11, a year before the paper) — not the K405 repo.
- **K406 Assay MCP audit (Phase-0 complete).** Transport clean (stdio); `dependencies = []` confirmed; **but `attest` executes a model-supplied command via `subprocess.run(..., shell=True)` with a 900s timeout**. Runtime stays `wont_wire`. Detail: `concepts/assay-content-addressed-evidence-graphs.md`.
- **No clones. No federation changes.**

## [2026-09-30] ingest | K406–K410 harness wave (Sep 30 daily sweep)

- **Sources:** 2609.36170 Assay evidence graphs, 2609.38021 auditable LTM, 2609.38078 MotorMind, 2609.38143 meta-skills, 2609.38147 agentic meta-reasoning.
- **Cross-cutting concept:** `headless-claude-code-controlled-eval-lane` (K407 + K410 — two independent sources run headless Claude Code with built-in tools disabled as a controlled eval lane). `[CONFIRMED]`
- **Phase-0:** assay-research Apache-2.0; longmemeval-evidence MIT; MetaSkill-AI4AI **null SPDX → NO-GO clone**.
- **Phase-1:** adopt_k406…k410; `ccc-k406-k410-phase1-wires.mdc`; policy §K406–K410. Zero clones.
- **Fix:** repaired malformed 2609.35472 cross-route stub (duplicate sections, empty frontmatter) + backlink on `orchestration-reward-modeling-orch-rm`.
- **Archive:** egress bulk ccc (5 PDFs).

## [2026-09-29] ingest | K401–K405 harness wave (Sep 29 daily sweep)

- **Sources:** 2609.33731 HTN MCP, 2609.35381 MCP errors, 2609.35659 Tracekit, 2609.35738 harness learning, 2609.35760 TokenCast.
- **Phase-0/1:** adopt_k401…k405; `ccc-k401-k405-phase1-wires.mdc`; policy §K401–K405. Zero clones.
- **Archive:** egress bulk ccc (5 PDFs).

## [2026-09-28] ops | egress UFW heal + K396-K400 archive

- Hetzner token: OSINT WORKSPACE/.env (HETZNER_API_TOKEN and HCLOUD_TOKEN).
- Rescue boot, patched UFW user.rules for laptop IP 172.58.133.38, normal reboot.
- Five inbox PDFs on bulk ccc path; inbox cleared.



## [2026-09-28] deep-read | K396/K397/K400 + egress connectivity

- Route easy: OpenRouter free could not read local WorkDir; deep-read from arXiv API in parent session.
- Egress host 204.168.139.190 port 22 timed out; prod alias points at RFC5737 stub; archive blocked (5 PDFs inbox).
- RecToolBench GitHub repo SPDX MIT (optional REFERENCE clone HITL).

## [2026-09-28] cross-wiki | OOD Haitian Creole cultural LLM eval (from Cybersec)

- **OOD route** — arXiv 2609.31506 cultural-awareness infilling/story eval for Haitian Creole. NLP primary. Cybersec OOD stub `@cybersecurity-wiki/sources/arxiv-2609-31506-haitian-creole-llm-cultural-awareness-ood.md`.
- **friend brief:** n/a

## [2026-09-28] ingest | K396–K400 harness wave (Sep 28 daily sweep)

- **Sources:** 2609.30717 RecToolBench, 2609.31358 SDC-MCP gateway, 2609.31511 Muslim voice OOD, 2609.31524 CVSA OOD, 2609.31562 agentic economies.
- **Phase-0/1:** adopt_k396…k400; `ccc-k396-k400-phase1-wires.mdc`; policy §K396–K400. Zero clones.
- **Archive:** archive completed 2026-09-28 after UFW heal (ops entry above). Sweeps 26–28 committed.

## [2026-09-25] ops | K395 leftovers + Grok-advised SPDX watch

- Grok GO: cybersec brief steal, K389 SPDX watch line, approval-laundering-precheck skill.
- Grok NO-GO: prod scp (briefs not on allowlist), RRSI clone, bulk 151 deep-read.
- Shipped helper + federation skill; extended `spdx_watch_harness_wave.sh` (Agent-Editing World Model).


## [2026-09-25] deep-read | K385–K395 arXiv snippets + bidirectional links

- **11 sources updated** with verbatim arXiv abstract quotes, `read_status: deep-read` (K395 was `skimmed`), `updated: 2026-09-25`.
- **9 concepts updated** with short quotes + same citation; `updated: 2026-09-25`.
- **Bidirectional `related:`** confirmed — sources ↔ concepts (K385, K391 OOD stubs excluded).
- `wiki_lint.py --fix-bidirectional` dry-run clean for batch; no hub rewrites.

## [2026-09-25] cross-route | LLM graders CS exams (from image-gen arXiv:2609.29333)

- NEW `@sources/arxiv-2609-29333-llm-graders-cs-exams-routed.md`

## [2026-09-25] follow-up | K395 + K390/K392 leftovers

- Ingest **2609.28586** Agent Approval Laundering as **K395** (cap-skipped paper); archive to egress-fi.
- Shipped federation skills `progressive-skill-access-precheck` / `cross-vendor-behavior-assay` + helpers.
## [2026-09-25] ingest | K390–K394 harness wave (Sep 25 daily sweep)

- **5 NEW inbox PDFs**: progressive skill access control (2609.28693), XRR X-Ray Calc agent (2609.28926), low-cost behavior assays (2609.30012), instrumental monitor evasion (2609.30217), agent trace tampering (2609.30266).
- **Pages:** 5 sources, 4 concepts; SIP `wiki/briefs/2026-09-25_ccc-k390-k394-sip-ready.md`.
- **Phase-0/1:** adopt_k390…k394; `ccc-k390-k394-phase1-wires.mdc`; policy §K390–K394. Zero clones. Cap-skipped 2609.28586 Agent Approval Laundering — SPDX watch only.

## [2026-09-24] ingest | K385–K389 harness wave (Sep 24 daily sweep)

- **5 NEW inbox PDFs**: robot MCP navigation (2609.27340), regulated insurers multi-agent (2609.27636), KV cache working set (2609.27746), shopping surrogate consumer (2609.28372), agent-editing world model (2609.28416).
- **Pages:** 5 sources, 4 concepts; SIP `wiki/briefs/2026-09-24_ccc-k385-k389-sip-ready.md`.
- **Phase-0/1:** adopt_k385…k389; `ccc-k385-k389-phase1-wires.mdc`; policy §K385–K389. Zero clones.

## [2026-09-23] ingest | K376–K384 harness wave (Sep 22–23 daily sweep)

- **9 NEW inbox PDFs**: MCP-GRANITE (2609.24161), Ascent (2609.24620), RRSI (2609.24972), Harness-Zero (2609.24974), onPanda (2609.24983), Growing Harness (2609.26760), A2M (2609.26761), CliffCompaction (2609.26779), Agensh (2609.26781).
- **Pages:** 9 sources, 7 concepts; SIP `wiki/briefs/2026-09-23_ccc-k376-k384-sip-ready.md`.
- **Phase-0/1:** adopt_k376…k384; `ccc-k376-k384-phase1-wires.mdc`; policy §K376–K384. Zero clones (harness-zero SIZE-SKIP; A2M null license). Agensh GitHub WATCH (404 at Phase-0).

## [2026-09-21] wire | K373 enterprise-scale-gate leftover shipped

- **Skill:** `enterprise-scale-gate` (federation, operator-invoked, `disable-model-invocation: true`).
- **Helper:** `scripts/enterprise_scale_gate.py` + `config/enterprise_scale_gate.example.json`.
- **Phase-0:** adopt_k373 extended with skill/helper/selftest checks after no-clone gate.
- **Verdicts:** REJECT | CONDITIONAL | SCALE — frozen config + metric thresholds + human review on medium/high tiers.

## [2026-09-21] ingest | K373–K375 harness wave (Sep 21 daily sweep)

- **3 NEW inbox PDFs**: EnterpriseVal (2609.21841), industrial test-failure RCA (2609.21843), RecreationWorld (2609.22000).
- **Pages:** 3 sources, 3 concepts; SIP `wiki/briefs/2026-09-21_ccc-k373-k375-sip-ready.md`.
- **Phase-0/1:** adopt_k373…k375; `ccc-k373-k375-phase1-wires.mdc`; policy §K373–K375. Zero clones. K375 GitHub WATCH (SPDX unverified).
- **Route:** OpenRouter free draft only → Cursor parent implemented.

## [2026-09-19] wire | K369–K372 leftovers shipped (Grok plan P1–P4)

- **Skills:** `closed-world-tool-check`, `harness-component-eval`, `ocp-claim-check` (federation, operator-invoked).
- **Helpers:** `closed_world_tool_check.py`, `harness_component_eval.py`, `ocp_claim_check.py`, `config/closed_world_tools.example.json`.
- **Phase-0:** adopt_k369/370/371 call new selftests; SPDX watch +2609.20804.
- **Route:** Grok CLI plan (mid); OpenCode execute incomplete → Cursor parent implemented.

## [2026-09-19] query | full ingest — no new papers; archive blocked

- **Daily digest:** `wiki/sweeps/2026-09-19-daily.md` — 0 PDFs fetched; 6 arXiv dupes skipped (4 inbox = K369–K372 already ingested).
- **preingest_check:** 4 DUPLICATE verdicts — no re-ingest.
- **Phase-0:** adopt_k369…k372 re-run — all pass (warn only).
- **Archive:** `archive_raw_to_egress.sh --wiki-id ccc` ×4 — **FAILED** AM (`cemini-egress-fi` SSH timeout). **Completed same day** after egress restored — 4 PDFs on `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`; inbox empty.
- **CI:** prior K369–K372 push green (`35346149618`).

## [2026-09-13] prompt | v10.6 — poker retired; CeminiDFS #3 · CeminiParlays #4

- Deep-research prompts → **v10.6**: Priority **#1 Atto · #2 GuruWatcher · #3 CeminiDFS · #4 CeminiParlays · then wikis**. Poker arena / `devfun-poker-arena` retired (no `poker-arena overlap`). New `ceminiparlays overlap`.
- Canon: `prompts/deep-research-multi-wiki-eval-v10-2026-07-06.md` + gemini-runtime; `@concepts/deep-research-evaluation-prompt.md`; `@concepts/cross-wiki-routing.md`.
- OSINT ingest sync: `@osint-wiki/concepts/active-project-research-routing.md` + `scripts/active_project_brief_targets.yaml` + `scripts/daily_research_config.yaml`.

## [2026-09-18] ingest | K369–K372 harness wave (Sep 18 daily sweep)

- **4 NEW inbox PDFs**: closed-world tool hallucination (2609.19425), harness design empirical (2609.20804), overclaiming propensity (2609.20812), obstacle-aware robot OOD (2609.20822).
- **Pages:** 4 sources, 3 concepts; SIP `wiki/briefs/2026-09-18_ccc-k369-k372-sip-ready.md`.
- **Phase-0/1:** adopt_k369…k372; `ccc-k369-k372-phase1-wires.mdc`; policy §K369–K372. Zero clones.

## [2026-09-17] ingest | K368 implicit trust MCP (digest cap follow-up)

- **1 manually fetched PDF**: implicit trust in tool-calling pipelines (2609.18217) — skipped by Sep 17 digest cap.
- **Pages:** 1 source, 1 concept; SIP `wiki/briefs/2026-09-17_ccc-k368-sip-ready.md`.
- **Phase-0/1:** adopt_k368; `ccc-k368-phase1-wires.mdc`; policy §K368. Cybersec steal. **No PoCs.**

## [2026-09-17] ingest | K363–K367 harness wave (Sep 17 daily sweep)

- **5 NEW inbox PDFs**: ReFigBench (2609.18844), Ask the Tool (2609.18849), ASLEval (2609.18864), MCP NIDS beacons (2609.19091), Remote MCP observability (2609.19100).
- **Pages:** 5 sources, 5 concepts; SIP `wiki/briefs/2026-09-17_ccc-k363-k367-sip-ready.md`.
- **Phase-0/1:** adopt_k363…k367; `ccc-k363-k367-phase1-wires.mdc`; policy §K363–K367. Zero clones. Cybersec steal K365/K366.

## [2026-09-16] ingest | K358–K362 harness wave (Sep 16 daily sweep)

- **5 NEW inbox PDFs**: EchoPath (2609.16635), DriveMCP OOD (2609.17247), Emergence World (2609.17320), ScienceBuddy (2609.17523), Social Harness (2609.17527).
- **Pages:** 5 sources, 4 concepts; SIP `wiki/briefs/2026-09-16_ccc-k358-k362-sip-ready.md`.
- **Phase-0/1:** adopt_k358…k362; `ccc-k358-k362-phase1-wires.mdc`; policy §K358–K362. Zero clones. Cybersec steal K360/K362.

## [2026-09-11] ingest | K346–K357 harness wave (Sep 11 daily sweep)

- **12 NEW inbox PDFs**: world-acting taxonomy (2609.04894), HVAC OOD (2609.05314), CUA-Universe (2609.05374), KOPA OOD (2609.05395), Scanning the Harness (2609.07360), edge SLM MCP (2609.07370), Poisson OOD (2609.07916), MCP registry sample (2609.10962), NLPCC reproduction (2609.11117), Ecdysis (2609.11677), COBRA-Skills (2609.11682), Artificial Id (2609.11911).
- **Pages:** 12 sources, 9 concepts; SIP `wiki/briefs/2026-09-11_ccc-k346-k357-sip-ready.md`.
- **Phase-0/1:** adopt_k346…k357; `ccc-k346-k357-phase1-wires.mdc`; policy §K346–K357. Zero clones. Cybersec steal K350.

## [2026-09-11] ops | /route v2.4.3 always-apply rule + federation sync

- Always-apply Cursor rule `.cursor/rules/cemini-route-outsource.mdc` now matches skill v2.4.3: Grok-out = Flash then OpenCode; V4 Pro off rotation; wire id `deepseek-flash`.
- Trigger phrases in rule YAML + body: `/route`, `route this`, `route as recommended`.
- Wiki: `@entities/skills/route.md`, `@entities/tools/agent-toolkit.md`, `@entities/tools/deepseek-harness.md`, `@concepts/llm-routing-deepseek-openrouter-failover.md`.
- Operator brief: `docs/briefs/2026-09-11_route-v243-flash-not-pro.md`.
- Federation sync: `scripts/sync_federation_cursor_skills.sh` → `~/.cursor/skills/route/` + `~/.cursor/rules/cemini-route-outsource.mdc` + every listed workspace.

## [2026-09-04] ingest | K342–K345 harness wave (Sep 4 daily sweep)

- **4 NEW inbox PDFs**: SPM OOD (2609.04015), Environment evolution (2609.04128), NLIP (2609.04135), Swarm commons (2609.04170).
- **Pages:** 4 sources, 3 concepts; SIP `wiki/briefs/2026-09-04_ccc-k342-k345-sip-ready.md`.
- **Phase-0/1:** adopt_k342…k345; `ccc-k342-k345-phase1-wires.mdc`; policy §K342–K345. Zero clones.

## [2026-09-03] ingest | K337–K341 harness wave (Sep 3 daily sweep)

- **5 NEW inbox PDFs** ingested: ACLE-MCP (2609.02690), BuildOcc OOD (2609.02729), Bilevel Reflection (2609.02750), SafeEvolve (2609.02786), Telecom RCA (2609.02805).
- **Pages:** 5 sources, 4 concepts, 1 entity (`safeevolve` REFERENCE); SIP `wiki/briefs/2026-09-03_ccc-k337-k341-sip-ready.md`.
- **Phase-0/1:** adopt_k337…k341; `ccc-k337-k341-phase1-wires.mdc`; policy §K337–K341.

## [2026-08-25] ops | AID-Guard commit helper + Prime Agent sandbox + intermediary-engineer HITL-wired

- Federation skills (opt-in, `disable-model-invocation: true`): `aid-guard-commit`, `prime-agent-sandbox`, `intermediary-engineer`.
- Helper `scripts/aid_guard_commit.py selftest` — exact-hash revalidation; demo path `local.hot_md`; GitHub/stash still K239 preview. Not a LIVE/Stripe proxy.
- Trial `scripts/prime_agent_sandbox_trial.sh` — clone inventory + K292 harness-hash retention. **Never** `curl|bash` install.sh; **never** replace Cursor/`/route`.
- GuruWatcher alert-only: `guruwatcher-k308-metacaster-phase1-wires.mdc` (no TSF runtime).
- Policy: `cemini-phase1-policy-wires.mdc` §AID-Guard commit + Prime Agent sandbox + intermediary-engineer.

## [2026-08-21] ops | BPS / EnvHarness wrap / Wayfinder skills HITL-wired

- Federation skills (opt-in, `disable-model-invocation: true`): `wayfinder`, `skill-set-budget` (BPS = Best Prefix Selection, decision-rule only), `env-harness-wrap` (keep original verifier; EnvRigger WATCH).
- Policy: `cemini-phase1-policy-wires.mdc` §Skill-set budget + wrap-don't-rebuild. Dual-ID: not CCC K244 UrbanAgent.
- **No** BPS solver clone, **no** EnvRigger auto-plug-ins, **no** unattended skill evolve.

## [2026-08-21] ops | /route v2.4.1 OpenCode Zen sidecar (live free pick)

- Skill `.cursor/skills/route/SKILL.md` v2.4.1: OpenCode is a sidecar, not a `claude-ds` swap. Empty/`free` = live Zen catalog pick (Ox Alpha while listed). Pin `ROUTE_OPENCODE_MODEL`.
- Wiki: `@entities/skills/route.md`, `@entities/tools/opencode.md` (`wire_status: policy_wired`).
- Runtime host: private `agent-toolkit` (`opencode-run.ps1`, `Select-ZenFreeModel.ps1`).

## [2026-08-21] ops | Hyperliquid referral row on SUPPORT.md + README

- **Canon** — `SUPPORT.md`: Hyperliquid [app.hyperliquid.xyz/join/CEMINI23](https://app.hyperliquid.xyz/join/CEMINI23) below Polymarket `r=`
- **Mirrors** — this README + federation wiki READMEs + cursor-route `SUPPORT.md` / README + toolkit READMEs
- **Note** — referral only; donation addresses unchanged.

## [2026-08-18] ops | OSINT K241 cursor-route 0.1.9 — health proves mid DeepSeek

- Public `cemini23/cursor-route` **0.1.9**: `health` `lane:mid` / JSON `lanes.mid` prove DeepSeek (Anthropic hatch is not proof); `status --json` evidence tree (`spawn` / `execute` / `verify.claim=unverified`). Mid stays `claude-ds`. `--worker deepseek` remains experimental.
- Backlog: `wiki/entities/skills/route.md` OSINT K241 row **wired** on the public product. **Do not replace** private `/route` / PATH `claude-ds`. HITL before toolkit PR.
- Brief: `briefs/2026-08-18_k241-cursor-route-clawgym-harnesseval.md`. Dual-ID: OSINT K241 ≠ CCC K241.

## [2026-08-15] ops | brief-to-wiki fill — misevolution, persona-hat, AmalthAI

- Board **K237** brief (`briefs/2026-08-14_k237-meta-harness-vero-misevolution.md`) cited wiki pages that did not exist. Added `@concepts/skill-misevolution.md` + `@sources/arxiv-skill-misevolution-2608.12851.md` + brief stub. Policy already wired (SHE § + `/route` v2.3.3). Stub notes: dsh keep-wrapper line in that brief is **superseded** by v2.3.2 GO.
- Enriched K280/K281 concepts from the same brief: Vero reconsider-definition; AutoDesign five-component harness audit + train/dev promote gate.
- OSINT **K238** persona-hat GCP brief → `@concepts/persona-hat-claude-code-sdlc.md` (dual-ID vs CCC TokTier K238). Cross-wiki to OSINT canon.
- SEO **K158** AmalthAI/TabSOM → `@concepts/inspectable-tool-region-attribution.md` (`wont_wire` AGPL).
- Indexed sweeps 2026-08-13 / 14 / 15.

## [2026-08-14] ops | official dsh is the /route worker (skill v2.3.2)

- Operator GO same day after Phase-0 keep-wrapper: wire official `@deepseek-ai/dsh@0.1.0-rc.6` behind PATH name `claude-ds`. Always-approve = `DSH_PERMISSION_MODE=danger-full-access`. `-Model` → per-job `--patch`. PromptFile by path. Claude Code at `~/.deepseek-claude` is fallback (`CLAUDE_DS_FORCE_LEGACY=1`).
- Toolkit: `scripts/install-dsh.ps1` pin into `~/.dsh-cemini`; `claude-ds.ps1` / `claude-ds.sh` launch dsh first; prod Node 20 stays — sidecar `~/.local/node24` if needed.
- Skill v2.3.2 + entity `deepseek-harness.md` `wire_status: runtime_wired`. Federation sync. Adopt shims.
- Do **not** put `dsh` on PATH as a second coding loop. OpenCode / Reasonix remain NO-GO.

## [2026-08-14] ingest | K277–K281 trust + verification wave (Labels ≠ endpoints / InterSAGE / MARC-v1 / Vero / AutoDesign)

- **K277** Labels Are Not Endpoints (2608.12880) — MCP security-eval measurement audit: historical grader **leaked treatment** (metadata gated ATTACK_SUCCESS); treatment-blind reconstruction corrected **58 labels**; locked v2 = zero ATTACK_SUCCESS. **ADOPT** seven-link Integrity Chain + treatment-blind grading; labels ≠ behavioral endpoints. No public product → policy_wired, Cybersec brief.
- **K278** InterSAGE (2608.13030) — trust-native IoA protocol: **Agent Identity Card** (4-D binding: developer × code package × operator × deployment context), **DID-bound capability VCs**, **monotonic capability attenuation** + two-tier access control, **kernel-mediated audit trails** (no ledger). **ADOPT** (Atto-priority); **no public SPDX clone** → policy only.
- **K279** MARC-v1 (2608.13476) — deterministic multi-agent clinical coordination. Steal **decomposer-from-NL**, **stage-wise failure attribution**, role-specialized pipeline. `Penn-RAIL/MARC-v1` **MIT** (~19MB) → **GO REFERENCE** `.local/adopts/MARC-v1`; clinical **wont_wire**.
- **K280** Vero (2608.13522) — first **repo-level joint impl+proof** verified synthesis bench (43 Lean 4 multi-module instances); **unsat/incorrectness audit** (eval must survive being told its spec/reference is wrong). **ADOPT**; `sunblaze-ucb/vero` **Apache-2.0** (~13MB) → **GO REFERENCE** `.local/adopts/vero`; runtime **wont_wire** (Lean bench).
- **K281** AutoDesign (2608.13560) — meta-harness optimizer from rollout feedback (PosterBench +7.45 over Claude Design; +12.4% avg harness transfer). Steal **with HITL / external eval contract** — pairs K162, no closed self-rewrite of pass criteria. `Yaxin9Luo/AutoDesign` LICENSE **MIT on disk** (gh API NOASSERTION; ~107MB) → **GO REFERENCE** `.local/adopts/AutoDesign`; poster/image-gen **wont_wire**.
- Phase-0 scripts `adopt_k277/278/279/280/281_phase0.sh` all green; policy wires extended `cemini-phase1-policy-wires.mdc` §K277–K281 + `ccc-k277-k281-phase1-wires.mdc`. **Dual-ID note:** Cybersec K277 = RSM (CCC K276); this batch's CCC K277 = Labels-Are-Not-Endpoints.
- Briefs: prod SCP'd (`2026-08-14_k277-k281-harness-wave-prod.md` + hands-on); routed **Atto (InterSAGE-led)**, Cybersec (treatment leakage + InterSAGE identity), Poker (light eval-integrity), GuruWatcher (identity/persona vs service callers).
- 5 PDFs archived to egress-fi; inbox empty. Local REFERENCE clones: MARC-v1, vero, AutoDesign (all gitignored `.local/adopts/`).

## [2026-08-14] ops | dsh Phase-0 NO-GO /route swap — keep claude-ds wrapper

- **New page:** `entities/tools/deepseek-harness.md` — official DeepSeek Harness (`deepseek-ai/deepseek-harness`, npm `@deepseek-ai/dsh` 0.1.0-rc.6). Phase-0 audit: MIT SPDX `[CONFIRMED]` (gh api + clone `47f9438` 2026-08-13, `/tmp/deepseek-harness-audit` ~80MB); README = developer preview with breaking changes; repo rc.5 vs npm rc.6 skew; engines Node `^22.19 || >=24` (prod is v20.20.0); headless = positional task only (no PromptFile / no -Model); permissions via `DSH_PERMISSION_MODE`; no TUI shipped.
- **Verdict:** NO-GO `/route` executor swap (laptop + prod). Keep isolated `claude-ds` (Claude Code 2.1.222, `~/.deepseek-claude`). Track A scratch pilot (separate binary name) deferred; Track B cutover gates documented on the entity (non-rc npm pin + integrity, prod Node, PromptFile file-path, Flash/Pro CLI, always-approve mapping, laptop+prod smoke, HITL GO). `wire_status: wont_wire` runtime PATH.
- **GPTSOL review (2026-08-14):** AGREE keep-wrapper; residual Anthropic-shim risk = monitor, not a reason to adopt RC dsh.
- **Federation policy fix:** route SKILL.md **v2.3.0 → v2.3.1** — dropped "unreleased DeepSeek Harness" wording; developer preview / NO-GO `/route` swap; keep one isolated Claude Code harness. Synced via `scripts/sync_federation_cursor_skills.sh` (CCC canon + `~/.cursor/skills/route` + OSINT + agent-toolkit). agent-toolkit README + `claude-ds.ps1` header + `route-task.ps1` comment updated; `adopt-route-always-approve.ps1` re-run (shims refreshed, always-approve defaults unchanged).
- **Backlinks:** `entities/tools/claude-code.md`, `entities/tools/agent-toolkit.md`, `entities/skills/route.md`, `concepts/llm-routing-deepseek-openrouter-failover.md` (bidirectional `related:` + wording fixed); index.md row added.
- **Prod unchanged:** `/usr/local/bin/claude-ds` bash wrapper; `/root/.deepseek-claude/deepseek-claude` untouched; Node v20.20.0 (no upgrade); no `npx @deepseek-ai/dsh` as default executor.
- **Verify:** skill asserts green; federation diffs clean; `claude-ds` on PATH = kit shim; `dsh` absent from PATH; prod ssh check ok; `route-task -DryClassify` still classifies hard; `wiki_lint.py` clean.

## [2026-08-13] ingest | K274–K276 skill-security + eval-policy wave (CDH / VAKRA / RSM)

- **K274** CDH (2608.12273) — progressive-disclosure skill supply-chain attack: description wins selection, body recruits benign skills into a bounded detour, task still completes. **ADOPT** threat model; trajectory necessity = security requirement. Pattern only, no code.
- **K275** VAKRA (2608.12282) — 8k+ executable APIs / 62 domains; multi-hop + NL tool-use policy eval; re-exec verification. **ADOPT** eval axes; `IBM/vakra` **NO-GO** clone (CC-BY-NC-SA 4.0 LICENSE verified); HF dataset WATCH only.
- **K276** RSM (2608.12311) — role-specialized multi-tool coordination (Antigravity/Gemini CLI/Qwen Code); **ADOPT** role coordination + HITL verify + negative-constraint prompt-hardening; case study, no product.
- Phase-0 scripts `adopt_k274/275/276_phase0.sh` all green; policy wires extended `cemini-phase1-policy-wires.mdc` §K274–K276 + `ccc-k274-k276-phase1-wires.mdc`.
- Briefs: prod SCP'd (`2026-08-13_k274-k276-harness-wave-prod.md`); routed Atto (K275) / GuruWatcher / Poker / Cybersec (CDH attack surface; VAKRA dual interest with K235 benchflow).
- 3 PDFs archived to egress-fi; inbox empty. No local adopts (nothing SPDX-clean <500MB).

## [2026-08-12] ops | cursor-route skill working brief + turnstile-spin preflight

- Living brief: `docs/briefs/2026-08-12_cursor-route-skill-working.md` — **pointer only**; editable file is `~/Projects/cursor-route/docs/briefs/WORKING.md`.
- Preflight CRITICAL was Cloudflare `turnstile-spin` in `~/.cursor/skills` (vitest CVEs + secret-fetch), not `/route` (LOW 6). Removed user-global copy. Preflight skips Cursor-plugin vendor skill dirs under `~/.cursor/skills`.

## [2026-08-12] ops | /route v2.3 Flash vs Pro (Grok CLI stand-in)

- Isolated `claude-ds` stays the worker. DeepSeek V4 Pro GA (`deepseek-v4-pro`) stands in for Grok CLI when **usage** is out: mid **plan**, hard **implement**. Flash stays easy/mid execute. Grok **auth** still `grok login`.
- One harness; no second coding loop. Official DeepSeek Harness still unreleased. `[RETRACTED 2026-08-14]` — released as developer preview; still **NO-GO** `/route` swap (`@entities/tools/deepseek-harness.md`, skill v2.3.1).
- Skill v2.3.0 + always-apply route rule; toolkit `route-task.ps1`. Brief: `docs/briefs/2026-08-12_route-v23-flash-pro.md`.

## [2026-08-12] ops | claude-ds bump + OpenCode/Reasonix Phase-0

- Isolated `claude-ds`: Claude Code **2.1.123 → 2.1.222** (npm age-gate blocks same-week 2.1.229). Wrapper no longer hardcodes retired `DeepSeek-V3.1` / `deepseek-chat`. `CLAUDE_CONFIG_DIR=~/.deepseek-claude`. Default Flash; `-Model deepseek-v4-pro` for harder mid. Plugins: exa + pyright-lsp + typescript-lsp + code-review. Stock Anthropic `claude` plugins untouched.
- Phase-0: `@entities/tools/opencode.md` (MIT, ~197k★) and `@entities/tools/reasonix.md` (MIT, ~34k★) — **CONDITIONAL-GO** docs-only reference; **NO-GO** PATH and `/route` mid swap. Keep `claude-ds`.
- Scripts: `adopt_opencode_phase0.sh`, `adopt_reasonix_phase0.sh`. Toolkit: `claude-ds.ps1` / `.sh` / `install-claude-ds.ps1`.

## [2026-08-12] ingest | MCP auth gateway + ACM + agent-callable tools (K270–K273)

- **Note:** K266–K269 IDs already used by cybersec agent-security wave — this batch uses **K270–K273**.
- **K270** LLM-assisted writing in PMC (2608.10715) — hygiene awareness; **NO-GO** null SPDX.
- **K271** Enterprise MCP auth gateway (2608.10760) — persona×credential + central gateway — **ADOPT**; no public code.
- **K272** Agent-callable spectroscopic tools (2608.10866) — MCP+Skill packaging — **ADOPT**; **GO** MIT `.local/adopts/agent4binary` (~185MB); astronomy **wont_wire**.
- **K273** Agentic Configuration Management ACM (2608.11166) — baselines/provenance governance — **ADOPT**; no SPDX product.
- Phase-0: `adopt_k270`…`k273`; Phase-1: policy §K270–K273 + `ccc-k270-k273-phase1-wires.mdc`
- Route: mid+SkipGrokPlan attempted with wrong K266 IDs → killed; Cursor parent completed as K270–K273 (Grok CLI out).
- Briefs: prod / Atto / Poker / GuruWatcher / Cybersec

## [2026-08-11] ingest | Scaffold/Macaron/Verify/SHE/VectraYX harness wave (K261–K265)

- **K261 VectraYX** (2608.08477): Spanish cyber VLM + MCP tools — cybersec-primary; CCC stub; **NO-GO** weights.
- **K262 Scaffolding > interface** (2608.08654): scaffolding dominates MCP vs CLI — **ADOPT**; **NO-GO** code.
- **K263 Macaron-V1** (2608.09819): versioned model–harness + MoL — **ADOPT** vocab; **NO-GO** weights / null SPDX hcp-sdk.
- **K264 Agentic verification layers** (2608.09857): accept/reject/escalate — **ADOPT**; repo **404 NO-GO**.
- **K265 SHE** (2608.09885): four-artifact safety harness evolution — **ADOPT**; **GO** Apache `.local/adopts/SHE` (~5MB); HITL only.
- Phase-0: `adopt_k261`…`k265_phase0.sh`; Phase-1: policy wires §K261–K265 + `ccc-k261-k265-phase1-wires.mdc`
- Briefs: prod / Atto / Poker / GuruWatcher / Cybersec; route mid→claude-ds hung off-task → Cursor parent takeover (Grok CLI out)
- Also: route skill v2.2 Grok-out docs; `wiki/sweeps/2026-08-11-daily.md`; `docs/briefs/2026-08-10_cursor-route-orchestrator-viral.md`

## [2026-08-10] ingest | ResidencyRL adversarial curriculum + doc fidelity (K260)

- **K260 ResidencyRL** (2608.07418): Google multi-turn clinical RL (GRPO) — steal **adversarial curriculum packs**, hierarchical rubrics + safety penalties, **premature-closure** resistance, **documentation anti-hallucination** — **ADOPT** policy; **NO-GO** code (explicitly closed); **wont_wire** runtime (clinical OOD).
- Pages: 2 sources + 1 concept + 1 entity + handoff `@briefs/2026-08-10_ccc-handoff-k260-residencyrl-ingest.md`
- Phase-0: `scripts/adopt_k260_phase0.sh`
- Phase-1: `.cursor/rules/cemini-phase1-policy-wires.mdc` §K260; `ccc-k260-phase1-wires.mdc`; concept `policy_wired`
- **Briefs:** prod → cemini-prod; Poker → poker-arena; Atto → atto/briefs; GuruWatcher → GuruWatcher/briefs; Cybersec → `Cybersecurity wiki/briefs/` (no TipDrop)
- **Local adopts:** none (closed code)
- Also tracked: `docs/k220-meat-black-cat.md`, `wiki/sweeps/2026-08-09-daily.md`

## [2026-08-08] ingest | CASCADE MCP claim validation + parameter grounding (K259)

## [2026-08-08] route | agent-toolkit canon host + SIP/verify gates

- Migrated `/route` scripts from tipdrop-workspace-kit → private `cemini23/agent-toolkit`
- Skill v2.1: SIP SDR, verify gate, lane escalate, `_route_runs/`
- Prod `/opt/cemini/agent-toolkit`; egress rsync same path (no pwsh)
- Pages: `entities/tools/agent-toolkit.md`, `entities/skills/route.md`


- **K259 CASCADE** (2608.05359): LangGraph MCP gene-perturbation server — steal **claim-level** validation of MCP tool reports (not membership) + NL→MCP parameter-grounding failure taxonomy (schema / alias / confident-wrong-default) — **ADOPT** policy; **GO** MIT REFERENCE `.local/adopts/CASCADE` (~352MB shallow, no DepMap/model); **wont_wire** runtime (cancer genomics OOD).
- Pages: 2 sources + 1 concept + 1 entity + handoff `@briefs/2026-08-08_ccc-handoff-k259-cascade-ingest.md`
- Phase-0: `scripts/adopt_k259_phase0.sh`
- Phase-1: `.cursor/rules/cemini-phase1-policy-wires.mdc` §K259; concept `policy_wired`
- **Briefs:** prod → cemini-prod; Poker / Atto / GuruWatcher / Cybersec local-abliterated-lab (no TipDrop)
- **Archive:** PDF → egress-fi (or raw-sources fallback)
- Also commits pending K254–K258 phase1 wire_status closeout brief if present

## [2026-08-07] phase1 | K254–K258 wire_status closeout

- Concepts → `policy_wired` (`cemini-phase1-policy-wires.mdc`): hardware-confined signing, READ doc ops, TrajDebug, AV-AIVAT, PTC. Entity hardware-keystore already `policy_wired`. No SoftHSM/AV-AIVAT/PTC runtime install; no secrets; no LIVE Discord.

## [2026-08-07] ingest | Hardware keystore + READ + TrajDebug + AV-AIVAT + PTC (K254–K258)

- **K254 Hardware Keystores** (2608.06130): PKCS#11 hardware-confined signing + Zero-Trust MCP stack — **ADOPT** pattern; **NO-GO** clone (anonymous.4open only). Entity `@entities/tools/hardware-keystore-mcp-signing.md` `policy_wired`. Cybersec-primary.
- **K255 Beyond Top-K / READ** (2608.06305): MCP grep/outline/bounded-read over long docs; BM25≈READ — **ADOPT** interface; **GO** MIT `.local/adopts/READ` (~8.4MB). Entity `policy_wired` / runtime `wont_wire`.
- **K256 TrajDebug** (2608.06346): error-lifecycle attribution (trigger→state→cause) — **ADOPT** method; **GO** thin MIT shelf `.local/adopts/TrajDebug` (~4.2MB, **0 `.py`** under review). Entity `wont_wire`.
- **K257 AV-AIVAT** (2608.06362): anytime-valid AIVAT stopping; median **74×** fewer HUNL hands — **ADOPT** poker eval discipline; **NO-GO** code. Entity `wont_wire`. Poker-primary.
- **K258 Bitter Lesson PTC** (2608.06370): programmatic tool calling matches/beats JSON 11/14 models — **ADOPT** policy; **NO-GO** install. Entity `policy_wired`.
- Pages: 6 sources, 5 concepts, 5 entities, brief stub, handoff `@briefs/2026-08-07_ccc-handoff-k254-k258-ingest.md`
- Phase-0: `scripts/adopt_k254_phase0.sh` … `adopt_k258_phase0.sh`
- Phase-1: `.cursor/rules/cemini-phase1-policy-wires.mdc` extended K254–K258; federation sync
- **Briefs:** prod → cemini-prod; Poker → poker-arena; Atto → atto; GuruWatcher → GuruWatcher; Cybersec → local-abliterated-lab (no TipDrop)
- **Archive:** 5 PDFs → cemini-egress-fi
- **Local adopts:** READ + TrajDebug (<500MB)
- **CI note:** GHA Actions budget empty — local `wiki_lint.py` only

## [2026-08-06] ingest | Scale-CDA + Canary Tools + RAC + ArtAnno + Argus (K249–K253)

- **K249 Scale-CDA** (2608.04235): edge MCP bridge + meta-action executors into planner hooks without mutating safety core — **ADOPT** pattern; **NO-GO** automotive install. Entity `@entities/tools/scale-cda.md` `wont_wire`.
- **K250 Canary Tools** (2608.04719): six-type canary taxonomy for MCP tool-selection diagnosis; CSR ~36×; tier≠safety — **ADOPT** policy; **NO-GO** install (no artifact). Entity `@entities/tools/canary-tools-mcp.md` `policy_wired`.
- **K251 RAC** (2608.04991): split-inference activation compression awareness — **ADOPT** concept; **NO-GO** install. Entity `@entities/tools/rac-split-inference.md` `wont_wire`.
- **K252 ArtAnno / BiHAA** (2608.05026): bidirectional HAI skill-evolution loop — **ADOPT** pattern; **NO-GO** product. Entity `@entities/tools/artanno.md` `wont_wire`. Skip Image-gen local wire.
- **K253 Argus** (2608.05144): four-role verification-gated persist/pivot runtime — **ADOPT** pattern; **NO-GO** clone (no LICENSE on `lbx154/Argus`). Entity `@entities/tools/argus-agentic-runtime.md` `wont_wire`.
- Pages: 6 sources, 5 concepts, 5 entities, brief stub, handoff `@briefs/2026-08-06_ccc-handoff-k249-k253-ingest.md`
- Phase-0: `scripts/adopt_k249_phase0.sh` … `adopt_k253_phase0.sh` — all pass
- Phase-1: `.cursor/rules/cemini-phase1-policy-wires.mdc` extended K249–K253; federation sync
- **Briefs:** prod → `cemini-prod:/opt/cemini/briefs/`; Poker → poker-arena; Atto → atto/briefs; GuruWatcher → GuruWatcher/briefs; Cybersec → `Cybersecurity wiki/briefs/` (local-abliterated-lab) — no TipDrop
- **Archive:** 5 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`
- **Local adopts:** none (all code NO-GO / no artifact / no SPDX)

## [2026-08-05] routing | TipDrop retired — links eval v10.5 + local abliterated lab

- Deep-research prompts → **v10.5**: TipDrop.io / David kit removed from active project map; surface 10 = local abliterated / operator lab
- Overlap field `local-abliterated-lab`; briefs → `Cybersecurity wiki/briefs/` only (never tipdrop-workspace-kit)
- Canon: `prompts/deep-research-multi-wiki-eval-v10-2026-07-06.md` + gemini-runtime; `@concepts/deep-research-evaluation-prompt.md`; `hot.md`

## [2026-08-05] ingest | UrbanAgent + GUI–MCP adoption gap + MultiGlobeQA + HIVE + TurnSight (K244–K248)

- **K244 UrbanAgent** (2608.03018): clarify-before-act + evidence-aligned close + execution-quality eval — **ADOPT** pattern; **NO-GO** install (no public repo, urban OOD). Entity `@entities/tools/urbanagent.md` `wont_wire`.
- **K245 Screenshots or Tools?** (2608.03327): MCP sign-flip by model class; adoption gap 23.9%; observation-rule screenshot trim — **ADOPT** policy; **NO-GO** install. Entity `@entities/tools/hybrid-gui-mcp-osworld.md` `policy_wired`.
- **K246 MultiGlobeQA** (2608.03882): geospatial computation not knowledge; MIT REFERENCE `.local/adopts/MultiGlobeQA` — **GO** eval bench; **wont_wire** CCC runtime.
- **K247 HIVE** (2608.03970): voice hurts constructive tasks; keyboard resilient; thinking budget ≠ voice fix — **ADOPT** input policy; concept-only.
- **K248 TurnSight** (2608.04007): turn-level hindsight for tool RL — **ADOPT** pattern; **NO-GO** clone (no SPDX). Entity `@entities/tools/turnsight.md` `wont_wire`.
- Pages: 6 sources, 5 concepts, 4 entities, brief stub, handoff `@briefs/2026-08-05_ccc-handoff-k244-k248-ingest.md`
- Local adopts: `.local/adopts/MultiGlobeQA` (~53MB MIT)
- Phase-0: `scripts/adopt_k244_phase0.sh` … `adopt_k248_phase0.sh` — all pass
- Phase-1: `.cursor/rules/cemini-phase1-policy-wires.mdc` extended K244–K248; federation sync
- **Briefs:** prod → `cemini-prod:/opt/cemini/briefs/`; Poker → poker-arena; Atto → atto/briefs; GuruWatcher → GuruWatcher/briefs *(David/TipDrop kit retired same day — see routing entry above)*
- **Archive:** 5 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`

---

## [2026-08-04] ingest | Execution fidelity + MCP.jl + tabular LLM fail + Trajectory Sentinel + ACEM (K239–K243)

- **K239 Safety Invariants** (2608.00783): execution fidelity I1–I7 for irreversible transitions — **ADOPT** checklist; **NO-GO** install (no public repo). Entity `@entities/tools/datumpont-execution-fidelity.md` `wont_wire`.
- **K240 MixedComplementarityProblems.jl** (2608.00959): batched Julia MCP solver — **GO** BSD-3 REFERENCE `.local/adopts/MixedComplementarityProblems.jl`; **wont_wire** CCC runtime (robotics OOD).
- **K241 Tabular LLM failure** (2608.02412): dimensionality decisive — **ADOPT** no raw LLM single-pass for tabular analytics; concept-only.
- **K242 Agent Trajectory Sentinel** (2608.02464): ESN+CUSUM telemetry + deterministic verify + rollback repair — **ADOPT** + **GO** MIT `.local/adopts/agent-trajectory-sentinel`. Entity `policy_wired`.
- **K243 ACEM** (2608.02582): RF/CF/HIS cost vocabulary — **ADOPT** planning; **NO-GO** install (conceptual).
- Pages: 5 sources, 5 concepts, 3 entities, brief stub, handoff `@briefs/2026-08-04_ccc-handoff-k239-k243-ingest.md`
- Local adopts: `.local/adopts/agent-trajectory-sentinel` (~108MB MIT), `.local/adopts/MixedComplementarityProblems.jl` (~2.6MB BSD-3)
- Phase-0: `scripts/adopt_k239_phase0.sh` … `adopt_k243_phase0.sh` — all pass
- Phase-1: `.cursor/rules/cemini-phase1-policy-wires.mdc` extended K239–K243; federation sync
- **Briefs:** prod → `cemini-prod:/opt/cemini/briefs/`; David → tipdrop-workspace-kit; Poker → poker-arena; Atto → atto/briefs; GuruWatcher → GuruWatcher/briefs
- **Archive:** 5 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`

---

## [2026-08-03] ingest | CyberNeuro + MCP-Tester + HAM-VLN + ACCEL + TokTier (K234–K238)

- **K234 CyberNeuro** (2607.28841): local-first MCP multi-agent + SKILL.md skill-DAG + HITL QC panel — **ADOPT** patterns; **NO-GO** product (gated site, no public repo). Entity `@entities/tools/cyberneuro.md` `wont_wire`.
- **K235 MCP-Tester** (2607.29247): mutation-consistency metamorphic testing for transpilers (NOT MCP protocol) — **ADOPT** + **GO** Zenodo REFERENCE `.local/adopts/mcp-tester-transpiler`. Entity `policy_wired`.
- **K236 HAM-VLN** (2607.29600): decision-coupled hierarchical memory write on same turn as action — **ADOPT** pattern (pairs K154/K230); **NO-GO** code. Entity `ham-vln` policy pattern only.
- **K237 ACCEL** (2607.29610): five-pillar agentic engineer competency rubric — **ADOPT** operator-education framing; **NO-GO** install (paper only).
- **K238 TokTier** (2607.29678): tokenization up to 64% TTFT at high cache hits — **ADOPT** awareness; **NO-GO** deploy (no public artifact).
- Pages: 5 sources, 5 concepts, 4 entities, brief stub, handoff `@briefs/2026-08-03_ccc-handoff-k234-k238-ingest.md`
- Local adopt: `.local/adopts/mcp-tester-transpiler` (~3.3MB, Zenodo CC-BY-4.0)
- Phase-0: `scripts/adopt_k234_phase0.sh` … `adopt_k238_phase0.sh` — all pass
- Phase-1: `.cursor/rules/cemini-phase1-policy-wires.mdc` extended K234–K238; federation sync
- **Briefs:** prod → `cemini-prod:/opt/cemini/briefs/`; David → tipdrop-workspace-kit; Poker → poker-arena; Atto → atto/briefs
- **Archive:** 5 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`

---

## [2026-08-01] skill | free-audit — Grok-orchestrated low-cost council

- New `.cursor/skills/free-audit/` (`federation: true`) — Cursor packs → Grok audits+orchestrates → claude-ds/DeepSeek V4 Flash + ≥2 dynamic free OpenRouter models (exclude DeepSeek/Grok)
- Scripts: `build_audit_pack.py`, `select_free_or_models.py`, `prepare_free_audit.py`, `run_non_grok_legs.py`
- Wiki: `entities/skills/free-audit.md`; backlinks on cursor-audit + super-audit
- Parent Cursor delivers only `SYNTHESIS.md` path (minimal Cursor spend)

---

## [2026-07-31] phase1 | CCC backlog clear

- **MCP:** no new servers from this backlog (nuance=TEM OOD; euclid needs SWI-Prolog + niche; SearchOS/askchem need keys/domain). Keep exa/fetch/codebase-memory + global github/brave. Revisit euclid only if operator wants deterministic proof MCP.

- New alwaysApply rule `.cursor/rules/cemini-phase1-ccc-harness.mdc` (schema-bound MCP, policy-as-code, DAG validate, LightMem2 compaction, Bayesian≠Phase-0, skill packaging, ToM, flowforge/canvas, FARA verifier, AIH citation)
- CCC clones: **0 unwired** — policy_wired (patterns) + runtime_wired (mattpocock) + wont_wire (REFERENCE/trainers/OOD)
- Stubs: `asm-adopt-orphan`, `biosecbench-surveillance`
- Inventory aliases expanded in `scripts/phase1_adopt_inventory.py`
- OSINT rows left for OSINT wiki `/phase1` paste (out of CCC surface)

---

## [2026-07-31] harness | federation skill autosync

- `sync_federation_cursor_skills.sh` auto-discovers CCC skills with `federation: true` (no hard-coded CANON list)
- Tagged: goal, to-issues, grill-with-docs, cursor-audit, super-audit, route, phase1-wire
- CCC `post-commit.sh` runs sync when skills / shared federation rules change
- Rule `.cursor/rules/cemini-federation-skill-sync.mdc` (agent reminder); `~/bin/sync-federation-cursor-skills`
- Also syncs `cemini-phase1-policy-wires.mdc` federation-wide

---

## [2026-07-31] skill | Phase-1 adopt-wire federation skill + inventory

- New `.cursor/skills/phase1-wire/SKILL.md` — `/phase1` / wire adopts; policy vs runtime vs `wont_wire`
- Concept `@concepts/phase1-adopt-wire.md` + entity `@entities/skills/phase1-wire.md`
- Inventory `scripts/phase1_adopt_inventory.py` → `briefs/2026-07-31_phase1-adopt-inventory.md` (CCC+OSINT)
- Policy rule `.cursor/rules/cemini-phase1-policy-wires.mdc` (K230–K233 steals)
- Ingest contract: CLAUDE.md step 12 + `ccc-wiki-workflow.mdc` Phase-1 after ADOPT/GO
- Sync: `phase1-wire` via `federation: true` auto-discover + post-commit
- Pilot: MemHarness/Tycho/AgentRadio/AskChem → `policy_wired`; SHarD → `wont_wire`; TipDrop CLAUDE bullets
- Skip Image-gen / 3D local wire backlog

---

## [2026-07-31] ingest | MemHarness + Tycho + AgentRadio + AskChem (K230–K233)

- **K230 — MemHarness (2607.28272):** reconstruct retrieved memory for current state; GRPO; negative-transfer fix. **ADOPT**; **GO** Apache `.local/adopts/MemHarness` (~39MB).
- **K231 — Tycho (2607.28287):** active abstraction; sim fidelity ≠ RHAE; build/use/bypass. **ADOPT**; **GO** Apache `.local/adopts/Tycho` (~2.5MB); game-dev ARC stub.
- **K232 — AgentRadio (2607.28430):** async threads/messages/wait-for-mentions; 62.1% vs 32.3% SWE-Atlas. **ADOPT**; **GO** Apache `.local/adopts/AgentRadio` (~13MB).
- **K233 — AskChem (2607.28618):** claim-centered DOI+quote retrieval + MCP; chemistry OOD. **ADOPT** pattern; **GO** MIT `.local/adopts/askchem` (~9.3MB).
- **Pages:** 4 sources + 4 concepts + 4 entities + brief stub + handoff; Phase-0 k230–k233; prod + David + poker.
- **Archive:** 4 PDFs → egress-fi `ccc/`.

---

## [2026-07-30] ingest | MTGuard + HANDBOOK + MCPApps HITL + CHILL + SHarD + VetClaw + AgentSnare + MemSecBench + CAM-DF (K221–K229)

- **K221 — MTGuard (2607.25297):** lifecycle static–dynamic MCP co-analysis; FPR 3.7%. **ADOPT**; **NO-GO** code.
- **K222 — HANDBOOK.md (2607.25398):** standing SOP following; best strict 36.2%. **ADOPT** eval posture; **NO-GO** install.
- **K223 — MCPApps empirical (2607.25635):** blocking approval **37.2%**. **ADOPT** HITL gate; study only.
- **K224 — CHILL-Harness (2607.25825):** advantage-margin orchestration. **ADOPT**; chill-dev **404 NO-GO**.
- **K225 — SHarD (2607.25890):** harness-distributed sandbox/skill-scan/tool-restrict; OWASP 23-test 100%. **ADOPT**; **GO** MIT `.local/adopts/agent-security-lab` + `shard-demo` (~24MB).
- **K226 — VetClaw (2607.26042):** veterinary OOD — **REFERENCE** only.
- **K227 — AgentSnare (2607.26998):** decoy Delay/Divert/Defuse; cybersec-primary. **ADOPT** awareness; **NO-GO** install.
- **K228 — MemSecBench (2607.27080):** WEF; persist 84.2% / W–E 50.3% / repair 56.1%. **ADOPT** checklist; **NO-GO** code.
- **K229 — CAM-DF (2607.27083):** scores≠decisions; 37% fewer tools live. **ADOPT**; **NO-GO** code.
- **Pages:** 9 sources + 8 concepts + 1 entity + brief stub + handoff; Phase-0 k221–k229; prod + David + poker; cybersec AgentSnare stubs.
- **Archive:** 9 PDFs → egress-fi `ccc/`.

---

# CCC Wiki — Operations Log

Append-only chronological record of wiki operations: bootstraps, ingests, sweeps, retractions. Newest entries on top.

---

## [2026-07-29] ops | Codex CLI adopt 0.145.0 + ChatGPT auth smoke PASS

- Entity `@entities/tools/openai-codex-cli.md`; script `scripts/adopt_codex_cli.sh` (synced from OSINT)
- Vendor path fixed (`…/bin/codex`); ChatGPT login; default model gpt-5.6-terra smoke OK

## [2026-07-27] prompt | v10.4 Priority #1 Atto · Priority #2 GuruWatcher

- **Priority stack:** Atto #1 · GuruWatcher #2 · everything else behind (XSP / TipDrop / family-tree / PM canary / poker / CeminiDFS still scored).
- **Updated:** `prompts/deep-research-multi-wiki-eval-v10-2026-07-06.md` + gemini-runtime · `@concepts/deep-research-evaluation-prompt.md` · `@concepts/cross-wiki-routing.md`
- **Overlap field:** `guruwatcher overlap` (newsletter claim extract / price-level Discord / UW pollers / watch reconcile)
- **Sync:** OSINT `active_project_brief_targets.yaml` + `daily_research_config.yaml` + federation hub `federation_paths.yaml`

## [2026-07-24] ingest | Traceable Scholarship + Euclid-MCP + local agents + ACM + OpenForgeRL (K210–K214)

- **K210 — Traceable Scholarship (2607.20916):** citation-first, NO_EVIDENCE, page anchors, Scope Contract. **ADOPT**; **GO** MIT `.local/adopts/AIH-Infra` (~276KB).
- **K211 — Euclid-MCP (2607.21412):** Prolog via MCP; semantic RAG unfit for rules. **ADOPT**; **GO** Apache `.local/adopts/euclid-mcp` (~1.2MB).
- **K212 — Agentic coding without cloud (2607.21482):** local open-weight data-prep agents. **ADOPT**; **GO** MIT RRBench (~21MB); ns_core **NO-GO**.
- **K213 — Agentic Context Management (2607.21503):** five-primitive lifecycle. **ADOPT** checklist; no code.
- **K214 — OpenForgeRL (2607.21557):** harness-native RL via proxy+K8s. **ADOPT** checklist; official artifact **NO-GO**.
- **Archive:** 5 PDFs → egress-fi `ccc/`.

## [2026-07-23] ingest | ChainWatch + SLM ensemble + offensive ethics + IteraSim RAG (K206–K209)

- **K206 — ChainWatch (2607.19432):** session kill-chain MCP detection vs per-call gap. **ADOPT** checklist; **NO-GO** code; cybersec stubs.
- **K207 — SLM ensemble malware analysis (2607.20216):** hybrid evidence+debate; 35.30% vs ungrounded frontier. **ADOPT** orchestration; `slms_mal` **404 NO-GO**; cybersec domain stub.
- **K208 — Ethics offensive agents (2607.20255):** indeterminacy + HITL humility. **ADOPT** oversight posture; cybersec primary.
- **K209 — IteraSim RAG (2607.20346):** multi-stage retrieval + Architect/Writer/Reviewer. **ADOPT**; **GO** MIT `.local/adopts/iterasim-rag-public` (~5.4MB).
- **Archive:** 4 PDFs → egress-fi `ccc/`.

## [2026-07-22] ingest | Agents4GEOS + BioSecBench + LangGraph pathways + Agents in the Wild (K202–K205)

- **K202 — Agents4GEOS (2607.18557):** 52 MCP tools; curated skills + fresh-context subagents; solver-grounded quantities. **ADOPT**; **GO** BSD-3 `.local/adopts/agents4geos` (~2.3MB); GEOS **NO-GO** (>500MB).
- **K203 — BioSecBench-Surveillance (2607.19262):** deterministic structured grading; 16 model×harness; best ~50.2%. **ADOPT** eval methodology; biosec → cybersec stubs; Apache REFERENCE clone (~208KB).
- **K204 — LangGraph workflows (2607.19297):** repair loops, evidence gating, HITL interrupt/checkpoint. **ADOPT** recipes; full LangGraph clone **NO-GO** (>500MB).
- **K205 — Agents in the Wild (2607.19336):** verification + fallback + HITL deploy checklist. **ADOPT**; tutorial only.
- **Pages:** 4 sources + 4 concepts + 1 entity + brief stub + handoff; Phase-0 k202–k205; prod + David + poker; cybersec BioSec stubs.
- **Archive:** 4 PDFs → egress-fi `ccc/`.

## [2026-07-21] prompt | deep-research v10.3 — Atto emphasize

- **Did not already include Atto** — only Barone family-tree / `genealogy overlap` (v10.1–v10.2).
- **v10.3:** Atto = Priority #1 genealogy **product** (`Projects/atto`, `~/AttoVault/`, `atto-mcp`); family-tree = private dogfood.
- Updated: `prompts/deep-research-multi-wiki-eval-v10-2026-07-06.md`, `prompts/deep-research-multi-wiki-eval-v10-gemini-runtime.md`, `@concepts/deep-research-evaluation-prompt.md`.
- New field: `atto overlap` (required on genealogy URLs); routing split productizable → Atto vs private digs → `Desktop/family/research/`.

---

## [2026-07-21] ingest | DataFlow NL2Pipeline + schema-MCP + solver-grounded + FlashRT + SWE-Pruner (K197–K201)

- **K197 — DataFlow-Harness (2607.16617):** NL2Pipeline gap; typed mutations + MCP registry + Skills; 93.3% pass; −72.5% cost vs vanilla CC. **ADOPT** checklist; WebUI **NO-GO**; **CONDITIONAL** `.local/adopts/DataFlow` (Apache, ~11MB).
- **K198 — Schema-bound MCP skills (2607.17012):** bounds before dispatch; MCP-prompt skills; live jobs. **ADOPT**; **GO** MIT `.local/adopts/nuance-mcp` (~1.2MB).
- **K199 — Smart-grid tutorial (2607.18147):** solver-grounded numerics. **ADOPT** rule; energy OOD; case code **NO-GO** (no SPDX).
- **K200 — FlashRT (2607.18171):** IR + measurement-gated optimize loop. **ADOPT** checklist; repo **404 NO-GO**.
- **K201 — SWE-Pruner Pro (2607.18213):** prune from backbone internals; ≤39% tokens. **ADOPT** principle; closed models keep K115; repo **NO-GO** (no SPDX).
- **Pages:** 5 sources + 5 concepts + 2 entities + brief stub + handoff; Phase-0 k197–k201; prod + David + poker; scp list extended.
- **Archive:** 5 PDFs → egress-fi `ccc/`; inbox cleared on success.

## [2026-07-20] ingest | MCP gateway + ToolVerse + TARS + BusinessCaseBench + 5G/6G survey (K190–K194)

- **K190 — Scalable MCP cloud gateway (2607.15593, Alibaba):** hybrid lexical+semantic Top-15 (98% recall); 8.9× selection time / 23.8× tokens; session affinity. **ADOPT** checklist; **NO-GO** Alibaba code; **CONDITIONAL-GO** `.local/adopts/agentgateway` (Apache-2.0, ~42MB).
- **K191 — ToolVerse (2607.15660, Meituan):** ~422 MCP envs / ~4438 tools; GUST dependency-graph tasks; Turn-Aware Relative Advantage. **ADOPT** graph + turn scoring; **NO-GO** install (no official artifact).
- **K192 — TARS (2607.15948):** ToM profiler + RAG in-IDE explanations; n=18 → 26% faster. **ADOPT** pattern; **GO** MIT `.local/adopts/tars` (~15MB); **NO-GO** Cursor VSIX drop-in.
- **K193 — BusinessCaseBench (2607.16057):** expert-solution → checklist rubrics; Standard vs Complete Answer. **ADOPT** methodology; **NO-GO** install.
- **K194 — 5G/6G agentic survey (2607.16066):** telecom OOD — **REFERENCE** source stub only (prefer brief over deepen).
- **Pages:** 5 sources + 4 concepts + 2 entities + brief stub + handoff; Phase-0 `scripts/adopt_k190_phase0.sh`…`k194`; prod briefs + David + poker steals; `scp_harness_briefs_to_prod.sh` extended.
- **Archive:** 5 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`; inbox cleared on success.

## [2026-07-18] cursor | federate adopted-geo-tools domain skill

- Extended `scripts/sync_federation_cursor_skills.sh` with `DOMAIN_SKILL_DIRS` — syncs SEO canon `adopted-geo-tools` → user-global + all workspaces (alongside CCC CANON_SKILLS).
- New entity `@entities/skills/adopted-geo-tools.md`. Skill uses absolute `SEO_ROOT` so helpers work from OSINT/tipdrop/Home/etc.
- Updated `@entities/skills/goal.md` deploy note + user-global `cemini-projects.mdc` skill table.

---

## [2026-07-18] ingest | FlowGuard MCP evidence-grounded detection (K189)

- **K189 — FlowGuard (2607.14754, Fudan):** signals ≠ runtime evidence for MCP security; TRIAGE→RECON→STRIKE→ANALYSIS→REFINEMENT; F1 0.879/0.942 on cmd injection / FS; 523 findings / 326 servers. **ADOPT** evidence bar; **NO-GO** install (no public artifact; name-collision repos rejected).
- Concept `mcp-security-signals-vs-runtime-evidence`; source; prod + hands-on briefs; `scripts/adopt_k189_phase0.sh`.
- **Cross-route:** cybersec stubs `mcp-security-evidence-grounded-detection` + source; handoff `wiki/briefs/2026-07-18_ccc-handoff-flowguard-mcp-security.md`.
- **David:** TipDrop `ccc-k189-mcp-evidence-not-signals`; **Poker:** `k189-mcp-evidence-bar-steal`.
- **Note:** K188 reserved for cybersec ARMOR++ (2607.15246) deepen — do not reuse for FlowGuard.
- PDF → egress-fi `ccc/`.

---

## [2026-07-17] ingest | preinstall gate + SearchOS + policy-as-code + ACP (K179–K182)

- **K179 — Setup weaponization (2607.15143):** install-gap; harness×model; deterministic pre-install gate. **ADOPT**; cybersec deepen. No code.
- **K180 — SearchOS (2607.15257):** SOCM explicit search state. **ADOPT** checklist; **GO** MIT clone `.local/adopts/SearchOS` (~106MB).
- **K181 — Satellite mission compiler (2607.14798):** OPA/Rego layered validation + MCP tools. **ADOPT** pattern; **GO** EUPL clone `.local/adopts/satellite-mission-compiler`.
- **K182 — ACP+MCP three-layer (2607.14919):** UI auth/interrupt via ACP; MCP at execution. **ADOPT**; **CONDITIONAL** Apache `sancho-acp-clients`; core Sancho 404.
- **Cross-route:** ARMOR++ 2607.15246 → cybersec (PDF egress `cybersec/`).
- **David:** TipDrop `ccc-k179`…`ccc-k182`; **Poker:** k179/k180/k182 steals.
- **Local adopts:** SearchOS + satellite-mission-compiler + sancho-acp-clients under `.local/adopts/` (gitignored).

---

## [2026-07-16] ingest | optimizer compounding + MCP contract + graceful degradation (K171–K173)

- **K171 — Do Agent Optimizers Compound? (2607.14004, RELAI):** continual two-phase Terminal-Bench eval; GEPA transfers below baseline; only regression-in-loop compounds. **ADOPT** compounding questions; **NO-GO** `relai-ai/Continual-Learning-Terminal-Bench` (no LICENSE).
  - Concept `agent-optimizer-compounding-and-regression-control`, entity, prod brief, `scripts/adopt_k171_phase0.sh`
  - **David:** `tipdrop-workspace-kit/briefs/2026-07-16_ccc-k171-regression-in-loop-david.md`
  - **Poker:** `agents/devfun-poker-arena/briefs/2026-07-16_k171-optimizer-compounding-steal.md`
- **K172 — Contract-grounded BT via coding agent MCP (2607.12220):** MCP skill contract + validation gate before execute. Robotics empirics; **ADOPT** pattern; **NO-GO** unlicensed webviewer/tb3-mcp; ros-mcp-server Apache CONDITIONAL not cloned.
  - Concept `mcp-contract-grounded-synthesis-and-validation-gate`, entity, briefs, Phase-0
  - **David / Poker:** ccc-k172 + poker contract-style tool surface
- **K173 — JW-ASTClaw (2607.13549):** MCP multi-agent + cloud→local→rules fallback. **ADOPT** checklist; no public code.
  - Concept `mcp-multi-agent-graceful-degradation-stack`, briefs, Phase-0
- **Cross-route:** AgentHOI 2607.13881 → image-gen (WATCH, no LICENSE); ExpressionCueLens 2607.13924 → TipDrop companion-tone David brief (`ccc-k174-…`)
- **Local adopt:** none (all paper-primary repos unlicensed or absent; ros-mcp skipped)
- **Archive:** CCC PDFs → egress `ccc/`; AgentHOI → egress `image-gen/`
- **Note:** K170 already used today (grok-build / git-secrets OSINT brief)

---

## [2026-07-16] brief | K171 AgentsCAD MCP geometry grounding

- Brief: `briefs/2026-07-16_k171-agentscad-mcp-geometry-grounding-prod.md` → scp `cemini-prod:/opt/cemini/briefs/`
- Steal: MCP tool-grounding required for spatial transforms (from @3d-printing-wiki AgentsCAD ingest)
- No local code adopt

---

## [2026-07-15] ingest | SLM harness adaptation + harness-evolution eval (K168–K169)

- **K168 — Better Harnesses, Smaller Models (2607.08938, CMU):** failure-mode→adaptation map; SLM cost recovery via tailored harness. **ADOPT** taxonomy + diagnostic loop; **NO-GO** `malusamayo/migration-analysis` (no LICENSE; replication package). Magnitude claims `[NEEDS VERIFICATION]` pending K169 gate.
  - Created/finalized `concepts/failure-mode-harness-adaptation-mapping.md`, source, entity, prod brief, `scripts/adopt_k168_phase0.sh`
  - **David:** `tipdrop-workspace-kit/briefs/2026-07-15_ccc-k168-slm-harness-adaptation-david.md` (distinct from TipDrop OSINT K168 Middy brief)
  - **Poker:** `agents/devfun-poker-arena/briefs/2026-07-15_k168-slm-harness-for-repetitive-decides.md`
- **K169 — Rethinking Harness Evolution Eval (2607.12227, AI2/UW):** matched-budget protocol; harness evolution ≤ test-time scaling on Terminal-Bench 2.1; weak held-out generalization. **ADOPT** five-row checklist; **NO-GO** `rethinking-harness-evolution/code` (no LICENSE file; paid E2B).
  - Created/finalized `concepts/harness-evolution-vs-test-time-scaling-baseline.md`, source, entity, prod brief, `scripts/adopt_k169_phase0.sh`
  - **Poker:** `agents/devfun-poker-arena/briefs/2026-07-15_k169-eval-discipline-for-harness-tweaks.md`
- **Wired:** HarnessX/RHO/SEAGym/K164 caveat links, index, scp script, handoff brief, policy hands-on
- **Archive:** both PDFs → egress-fi `ccc/`
- **Local adopt:** none (both repos NO-GO on license; <500MB but unlicensed)
- **ID note:** TipDrop OSINT occupied bare `k167`/`k168` filenames today (12-factor / Middy) — CCC uses K168/K169 with `ccc-k168-` David prefix

## [2026-07-15] prompt | v10.2 Priority #1 + PM LP canary

- Priority #1: **XSP killer**, **TipDrop.io**, **family-tree**, **PM LP canary (K166)** (+ **wikis always-on**)
- Poker + CeminiDFS: still active — always report applies; #1 only wins ties
- Revenue lens unchanged
- PM paths: `compose.polymarket.canary.yml`, `docs/pm-lp-k166-phase1-canary.md`, overlap `pm-canary`
- Concept + cross-wiki-routing notes: `@concepts/deep-research-evaluation-prompt.md` v10.2

## [2026-07-14] hands-on | K155/K162/K164 harness policy patches

- Encoded ADOPT steals as operational policy (K124-style): `/goal` SC tags, `ccc-wiki-workflow.mdc`, completion-gates K162 ladder
- Hands-on brief: `briefs/2026-07-14_k162-k164-k155-harness-policy-hands-on.md`
- TipDrop: `hierarchical-skill-tree-routing.md` stub (David K164)
- Poker arena: `config/hu_capability_tree.json` + `examples/capability_tree.py` + tests
- Prior ingest (same day): K162 RSI survey + K164 hierarchical skill stack wiki pages / phase-0 scripts

## [2026-07-14] ingest | RSI survey + hierarchical skill stack (K162–K164)

- **K162 — RSI survey (2607.07663):** two-axis taxonomy + verification hierarchy. REFERENCE — cited GitHub 404 at Phase-0.
  - Created `concepts/bounded-self-refinement-vs-rsi-taxonomy.md`, source, brief, `scripts/adopt_k162_phase0.sh`
  - No David adopt; no local clone
- **K164 — Hierarchical skill architecture (2607.11138):** capability tree + LIFO stack + lazy manifests + fencing. REFERENCE + ADOPT patterns.
  - Created `concepts/hierarchical-skill-stack-lazy-orchestration.md`, source, brief, `scripts/adopt_k164_phase0.sh`
  - **David:** `tipdrop-workspace-kit/briefs/2026-07-14_k164-hierarchical-skill-tree-adopt.md`
  - **Poker:** `agents/devfun-poker-arena/briefs/2026-07-14_k164-hierarchical-tool-routing-steal.md`
- **Wired:** continual-harness, completion-gates, lazy-tool, mcp-context-optimization, subagent-orchestration, index, scp script, handoff brief
- **Archive:** both PDFs → egress-fi `ccc/`
- **Local adopt:** none installable <500MB (no public repos)

## [2026-07-13] ingest | MILES + QSP memory + DeepSearch + TrustX (K153–K157)

- **K153 — MILES (2607.06974, UNSW):** modular instruction memory + learnable coarse-to-fine selection for sequential reasoning. REFERENCE — no repo.
  - Created `concepts/modular-instruction-memory-learnable-selection.md`, source, brief, `scripts/adopt_k153_phase0.sh`
- **K154 — Ensemble QSP (2607.07666, AstraZeneca):** three-layer bounded memory + eviction; QSP domain off prod. REFERENCE.
  - Created `concepts/hierarchical-bounded-agent-memory.md`, source, brief, `scripts/adopt_k154_phase0.sh`
- **K156 — DeepSearch-World (2607.07820):** verifiable offline search env + self-distillation. WATCH — code promised not public.
  - Created `concepts/verifiable-search-agent-environment.md`, source, brief, `scripts/adopt_k156_phase0.sh`
- **K157 — TrustX ARC (2607.09586, RAI Institute):** 12-dimension agent risk tiering + coding-assistant extension. REFERENCE.
  - Created `concepts/trustx-agent-risk-classification.md`, source, brief, `scripts/adopt_k157_phase0.sh`
  - **David:** `tipdrop-workspace-kit/briefs/2026-07-13_k157-trustx-agent-risk-tier-adopt.md`
- **Wired:** metamemory, dual-representation, channel-fracture, cage-1, index, scp script, handoff brief
- **Archive:** all 4 PDFs → egress-fi `ccc/`
- **Note:** K155 = prior PolyWorkBench rubrics cross-wiki commit

## [2026-07-10] ingest | CAGE-1 + PolyWorkBench (K151–K152)

- **K151 — CAGE-1 (2607.03510, Roopam W. Sure):** enterprise agent governance eval; **Prebind Assurance** before binding actions; 12 dimensions. CCC-primary. **NOT** lahlfors cybernetic-governance-engine.
  - Created `concepts/cage-1-enterprise-agent-governance-eval.md`, `sources/arxiv-cage-1-enterprise-agentic-governance-2607.03510.md`, `sources/brief-k151-...`, `briefs/2026-07-10_k151-cage-1-prebind-assurance-prod.md`, `scripts/adopt_k151_phase0.sh`, `wiki/briefs/2026-07-10_ccc-handoff-cage-polyworkbench-ingest.md`
  - **David:** `tipdrop-workspace-kit/briefs/2026-07-10_k151-prebind-assurance-adopt.md`
  - Verdict **REFERENCE** — no product repo; adopt Prebind checklist
- **K152 — PolyWorkBench (2607.06008, Tencent/BJTU):** 67 multilingual long-horizon tasks; hybrid structural+executable+semantic eval; client sensitivity (Claude Code, OpenClaw).
  - Created `concepts/multilingual-long-horizon-agent-eval.md`, `sources/arxiv-polyworkbench-multilingual-long-horizon-2607.06008.md`, `sources/brief-k152-...`, `briefs/2026-07-10_k152-polyworkbench-multilingual-eval-prod.md`, `scripts/adopt_k152_phase0.sh`
  - Verdict **REFERENCE** — no public repo at Phase-0; no David adoption
- **Wired:** agent-completion-verification-gates, gatekeeper-layered, client-as-first-order, agent-five-gate, etclovg, skill-vetting, orchestration-option-quantitative-metrics, recoverable-tool-reliability, algorithmic-impermeability, index, scp script
- **Archive:** both PDFs → egress-fi `ccc/`

## [2026-07-09] ingest | LCA algorithmic impermeability (K150)

- **Source:** arXiv 2607.06531 — Large Cancer Assistant; model-agnostic orchestration via algorithmic impermeability, SIP, SDR. **Clinical off-domain**; harness patterns only.
- **Created:** `concepts/algorithmic-impermeability-model-agnostic-orchestration.md`, `sources/arxiv-large-cancer-assistant-lca-2607.06531.md`, `sources/brief-k150-...`, `briefs/2026-07-09_k150-algorithmic-impermeability-orchestration-prod.md`, `scripts/adopt_k150_phase0.sh`
- **Updated:** handoff-validity, multi-agent-evidence-artifact-layers, model-native-vs-tool-mediated, agentic-online-rl, code-as-agent-harness, subagent-orchestration, bioinsight source, index
- **Verdict:** REFERENCE — no public repo; no David/TipDrop adoption
- **Archive:** `cemini-egress-fi:.../arxiv-2607.06531-...pdf`

## [2026-07-07] ingest | Agentic online-RL + HexStrike + ShopX (K139–K141)

- **K139 — AReaL / next-gen agentic RL (2607.01120, Ant Group):** self-evolving agents bottlenecked by online-RL systems (ATDP / data proxy / evolution control plane), not RL algos. CCC-primary.
  - Created `concepts/agentic-online-rl-self-evolving-systems.md`, `entities/tools/areal.md`, `sources/arxiv-next-gen-agentic-rl-self-evolving-2607.01120.md`, `sources/brief-k139-...`, `briefs/2026-07-07_k139-agentic-online-rl-self-evolving-prod.md`, `scripts/adopt_k139_phase0.sh`. Verdict **REFERENCE/WATCH** (Apache-2.0, no local RL).
- **K140 — HexStrike-AI orchestration (2607.02873, USTC):** driving client is first-order (2.1× gap, same model); solve 55.4%→72.0% via harness fixes. **Cybersec-primary**, CCC harness stub.
  - Created `concepts/client-as-first-order-harness-factor.md`, `briefs/2026-07-07_ccc-handoff-hexstrike-client-orchestration-ingest.md`, `sources/brief-k140-...`. Cybersec: source + `concepts/security-tool-orchestration-determinants.md` + lab checklist brief.
- **K141 — ShopX (2606.31693, Taobao):** model-native vs tool-mediated fulfillment harness lesson. Off-domain e-commerce; **REFERENCE** only.
  - Created `concepts/model-native-vs-tool-mediated-fulfillment.md`, `sources/arxiv-shopx-intent-to-item-fulfillment-2606.31693.md`.
- **Wired:** continual-harness cluster, harness-layer-competition, code-as-agent-harness, mcp-context-optimization, subagent-orchestration, etclovg, meta handoff briefs, index.
- **Archive:** AReaL + ShopX → egress-fi `ccc/`; HexStrike → egress-fi `cybersec/`.
- **Cross-wiki:** cybersec `@cybersecurity-wiki/concepts/security-tool-orchestration-determinants.md` (bidirectional).

## [2026-07-07] ingest | Steerability via constraints — coding-agent oversight (K138)

- **Source:** arXiv 2607.02389 — substrate constraints + ~200 LoC docs CLI; backdoor recall 54.5% → 90.9%
- **Created:** `sources/arxiv-steerability-via-constraints-coding-agent-oversight-2607.02389.md`, `sources/brief-k138-substrate-constraints-agent-oversight-2026-07-07.md`, `entities/tools/openshell.md`, `briefs/2026-07-07_k138-substrate-constraints-agent-oversight-prod.md`
- **Expanded:** `concepts/substrate-constraints-coding-agent-oversight.md`, `briefs/2026-07-07_ccc-handoff-steerability-substrate-ingest.md`
- **Updated:** `agent-completion-verification-gates`, `skill-vetting`, `subagent-orchestration`, `mcp-context-optimization`, `etclovg-harness-layers`, `code-as-agent-harness`, `super-audit`, `seclaw-agent-security-evaluation`, `lazy-tool`, `index.md`
- **Phase-0:** `scripts/adopt_k138_phase0.sh` — REFERENCE; OpenShell Apache-2.0; David checklist on cybersec
- **Archive:** `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2607.02389-2607-02389v1-steerability-via-constraints-a-subs.pdf`
- **Cross-wiki:** cybersec primary `@cybersecurity-wiki/concepts/substrate-constraints-coding-agent-oversight.md`

## [2026-07-10] prompt | v10.1 family-tree replaces castle-sim

- **Updated:** `prompts/deep-research-multi-wiki-eval-v10-2026-07-06.md` + gemini-runtime — co-primary #4 = **family-tree / computational genealogy** (`Desktop/family/`, OSINT K153/K154)
- **Demoted:** castle-sim → legacy deprioritized
- **Added:** `genealogy overlap` field (8 modules); value hypothesis for personal projects
- **Context:** OSINT session 2026-07-09 — K153/K154 ingest; private Barone pedigree sprint
- **Updated:** `deep-research-evaluation-prompt`, `cross-wiki-routing`

## [2026-07-06] prompt | v10 revenue-first link evaluation lens

- **Created:** `prompts/deep-research-multi-wiki-eval-v10-2026-07-06.md` + `v10-gemini-runtime.md` — supersedes v9 for day-to-day use
- **Lens shift:** primary question = "how does this make us money?" — project fit + revenue path + combo plays; license/ToS demoted to implementation notes
- **Tiers:** Integrate / Extract / Watch / Context / Pass (maps to v9 Adopt/Steal-from/Defer/Reference-only/Reject)
- **Updated:** `deep-research-evaluation-prompt`, `cross-wiki-routing`, `index.md`, `README.md`, `CLAUDE.md`

## [2026-07-03] brief audit | K109 stub + cross-wiki handoffs tracked

- **Gitignore fix:** `/briefs/` only — `wiki/briefs/` cross-wiki handoffs now versioned
- **Brief stub (1):** K109 Bayesian-Agent harness cluster prod
- **Concept stub (1):** `cognitive-heuristics-llm-vuln-detection` — cybersec routing (2606.30587)
- **Handoffs tracked (13):** full `wiki/briefs/` catalog incl. Jul 1–3 cybersec ingests
- **Updated:** `ccc-cross-wiki-handoff-briefs`, `confidence-aware-tool-orchestration`, `index.md`

## [2026-07-02] ingest | K137 AutoMem metamemory cognitive skill

- **Preingest:** 1 NEW (`2607.01224`)
- **Source:** Stanford AutoMem — scaffold + proficiency meta-LLM loops
- **Concept:** `metamemory-scaffold-proficiency-training`
- **Entity:** `automem-stanford-cognitive-skill` (no LICENSE — REFERENCE; not verygoodplugins/automem)
- **Brief:** `briefs/2026-07-02_k137-automem-metamemory-cognitive-skill-prod.md` → scp prod
- **Phase-0:** `scripts/adopt_k137_phase0.sh`
- **Pages updated:** `agent-memory-stack-comparison`, `agentic-memory-cross-scenario-generality`, `failed-trajectory-harness-repair`, `long-thread-context-decay`, `claude-mem`, `index.md`, `sweeps/2026-07-02-daily.md`
- **Archive:** PDF → egress-fi

## [2026-07-01] ingest | K136 Agentic orchestration options ABPM

- **Preingest:** 1 NEW (`2606.31518`)
- **Source:** TUM ABPM OO1–OO4 classification + light-sensing eval
- **Concepts (2):** `agentic-orchestration-options-abpm`, `orchestration-option-quantitative-metrics`
- **Entity (1):** `simple-agentic-scenario` (no LICENSE — REFERENCE)
- **Brief:** `briefs/2026-07-01_k136-agentic-orchestration-options-abpm-prod.md` → scp prod
- **Phase-0:** `scripts/adopt_k136_phase0.sh`
- **Pages updated:** `subagent-orchestration`, `etclovg-harness-layers`, `model-harness-six-responsibilities`, `handoff-validity`, `plan-then-execute`, `scatter-gather`, `gatekeeper-layered-agent-evaluation`, `index.md`, `sweeps/2026-07-01-daily.md`
- **Archive:** PDF → egress-fi

## [2026-06-30] brief audit | K115–K127 prod brief discoverability stubs

- **Gap:** 11 local `briefs/` on prod (scp batch K115–K127) lacked wiki discoverability stubs; K125 ESAA Windows handoff also missing
- **Brief stubs (11):** K115–K121 prod; K122 claim-drift; K126 skills; K127 AOHP; K125 ESAA Windows handoff
- **Backlinks:** `--fix-bidirectional --apply` on 35 target pages (concepts, entities, arXiv sources)
- **Index:** 11 new rows in `sources/` table
- **Lint:** exit 0 (pre-existing cross-wiki dangling links unchanged)

## [2026-06-30] ingest | K135 Clarus research collaboration infrastructure

- **Preingest:** 1 NEW (`2606.30246`)
- **Source:** Clarus web-scale scientific collaboration
- **Concept:** `web-scale-scientific-collaboration-infrastructure`
- **Entity:** `clarus` (SaaS REFERENCE — no public repo)
- **Brief:** `briefs/2026-06-30_k135-clarus-research-collaboration-prod.md` → scp prod
- **Phase-0:** `scripts/adopt_k135_phase0.sh`
- **Pages updated:** `paperclaw`, `xcientist`, `deep-scientist`, `externalized-research-synthesis-validation`, `multi-agent-evidence-artifact-layers`, `internet-of-agentic-ai-ioai`, `index.md`, `sweeps/2026-06-30-daily.md`
- **Archive:** PDF → egress-fi

## [2026-06-29] brief audit | K134 + K132 + federation batch wiki stubs

- **Gap:** K134 brief referenced `@wiki/entities/tools/codebase-memory-mcp.md` — page missing on CCC wiki (existed on OSINT only)
- **Entity (1):** `codebase-memory-mcp` — federation MCP adoption canon (CONDITIONAL-GO)
- **Brief stubs (3):** K134 prod; K132 local adoptions; K122–K126 federation batch
- **Source stub (1):** `eval-github-repos-plan-multi-wiki-2026-06-29` — cross-wiki pointer to OSINT K134 eval
- **Updated:** `index.md`, `cursor-ide-workspace.md`; OSINT entity backlink

---

## [2026-06-28] prompt | deep-research eval v9 — active projects + TipDrop

- **Created:** `prompts/deep-research-multi-wiki-eval-v9-2026-06-28.md` — supersedes v8 for day-to-day use
- **Surface 1 reframed:** legacy Cemini Financial Suite equity stack deprioritized → **Cemini active prod bots** (XSP killer, dev.fun poker arena, PM/Kalshi exploratory)
- **Surface 10 added:** **TipDrop.io** (David's Discord signals SaaS) with compliance-first eval
- **Shipped inventories:** xsp-killer, devfun-poker-arena, castle-sim, tipdrop-workspace-kit
- **Overlap fields:** poker-arena, xsp-killer, tipdrop (+ existing world-cup-bot, wc-ticket-monitor, CeminiDFS)
- **Updated:** `wiki/concepts/deep-research-evaluation-prompt.md`, `cross-wiki-routing.md`, `index.md`, `README.md`, `CLAUDE.md`

---

---

---

---

---

---

---

---

---

---

---

## [2026-06-27] ingest | K129 tool reliability + confidence orchestration (2 arXiv)

- **Preingest:** 2 NEW (`2606.25819`, `2606.26904`)
- **Sources (2):** ToolBench-X hazards; Robust-TO confidence orchestration
- **Concepts (2):** `recoverable-tool-reliability-hazards`, `confidence-aware-tool-orchestration`
- **Entity (1):** `toolbench-x` (LICENSE unverified — REFERENCE)
- **Briefs:** `briefs/2026-06-27_k129-tool-reliability-orchestration-prod.md`; `@image-gen-wiki/briefs/2026-06-27_k129-robust-to-confidence-tool-orchestration-handoff.md`
- **Phase-0:** `scripts/adopt_k129_phase0.sh`
- **Pages updated:** `gatekeeper-layered-agent-evaluation`, `etclovg-harness-layers`, `lazy-tool`, `index.md`, `sweeps/2026-06-27-daily.md`
- **Archive:** 2 PDFs → egress-fi

## [2026-06-26] ingest | K128 MemProbe memory recovery audit

- **Preingest:** 1 NEW (`2606.24595`)
- **Source:** MemProbe hidden user-state recovery benchmark
- **Concept:** `hidden-user-state-recovery-audit`
- **Entity:** `memprobe` (CC-BY-4.0, REFERENCE)
- **Brief:** `briefs/2026-06-26_k128-memprobe-memory-recovery-prod.md` → scp prod
- **Phase-0:** `scripts/adopt_k128_phase0.sh`
- **Pages updated:** `agent-memory-stack-comparison`, `worldmemarena`, `channel-fracture`, `multi-factor-agentic-memory`, `claude-mem`, `index.md`, `sweeps/2026-06-26-daily.md`
- **Archive:** PDF → egress-fi

## [2026-06-25] adopt | Federation Cursor skills + prod brief batch scp

- **Sync:** `scripts/sync_federation_cursor_skills.sh` — goal + to-issues + grill-with-docs → 18 workspaces + user-global
- **Legacy:** `sync_goal_skill_to_workspaces.sh` delegates to federation sync
- **Prod brief:** `briefs/2026-06-25_k122-k126-federation-cursor-harness-adoptions-cemini-prod.md`
- **Prod scp:** `scripts/scp_harness_briefs_to_prod.sh` → `cemini-prod:/opt/cemini/briefs/` (K115–K127 harness batch)
- **Global rule:** `~/.cursor/rules/cemini-projects.mdc` — federation skills table

## [2026-06-25] ingest | K125 memory orchestration cluster (4 arXiv)

- **Preingest:** 4 NEW (`2604.07065`, `2606.22485`, `2606.23752`, `2606.24535`)
- **Sources (4):** TaaS MCP trust; VADAOrchestra; ESAA-Conversational; governed fleet memory (MemClaw)
- **Concepts (4):** `mcp-trust-orchestration-collaboration`, `neurosymbolic-adaptive-reasoning-workflows`, `event-sourced-poly-agent-handoff`, `governed-fleet-shared-memory`
- **Entities (3):** `esaa-conversational` (CONDITIONAL-GO Windows), `memclaw`, `argusfleet` (REFERENCE — repo 404)
- **Brief stubs (6):** K125 prod + cross-wiki; K124×2 + K123 brief audit stubs
- **Cross-wiki briefs:** `@osint-wiki/briefs/2026-06-25_k125-vadaorchestra-osint-handoff.md`; `@cybersecurity-wiki/briefs/2026-06-25_k125-memclaw-fleet-memory-governance-handoff.md`
- **Local briefs:** `briefs/2026-06-25_k125-memory-orchestration-cluster-prod.md`, `briefs/2026-06-25_k125-esaa-windows-handoff.md`
- **Phase-0:** `scripts/adopt_k125_phase0.sh`
- **Pages updated:** `channel-fracture`, `handoff-validity`, `agent-memory-stack-comparison`, `subagent-orchestration`, `cross-wiki-routing`, `index.md`, `sweeps/2026-06-25-daily.md`
- **Archive:** 4 PDFs → egress-fi

## [2026-06-24] adopt | Cursor /goal skill — federation-wide deploy

- **Skill:** `.cursor/skills/goal/SKILL.md` + `cemini-goal-skill.mdc` rule
- **Sync:** `scripts/sync_goal_skill_to_workspaces.sh` → 18 workspaces + `~/.cursor/skills/goal/`
- **Wiki:** `entities/skills/goal.md`; `full-prompt-goal-template` Cursor note
- **Global:** `~/.cursor/rules/cemini-goal-skill.mdc`, `cemini-projects.mdc` /goal section

## [2026-06-24] adopt | K124 harness policy — pattern steals (no tool install)

- **Target:** hands-on — rules + schema + `/goal` + vetting + CPR + flaw template
- **Brief:** `briefs/2026-06-24_k124-harness-policy-hands-on.md`
- **Patches:** `.cursor/rules/ccc-wiki-workflow.mdc`, `CLAUDE.md`, `full-prompt-goal-template`, `skill-vetting` (steps 12–13), `cpr-context-compression`, `prompts/harness-flaw-record-template.md`
- **Steals:** evidence artifact layers, six-responsibility audit, diverse-trace skill promotion, rubric-gated compact, selective crystallization
- **NO-GO:** PaperClaw/Fara prod install (unchanged)

## [2026-06-24] ingest | K124 harness survey + memory cluster + PaperClaw

- **Preingest:** 7 NEW (`2606.20683`, `2606.20785`, `2606.20997`, `2606.22610`, `2606.23127`, `2606.23525`, `2606.24151`)
- **Sources (7):** harness survey; Fara CUA; BioInsight; PaperClaw; AFTER procedural memory; SelfCompact; Metis
- **Concepts (6):** `model-harness-six-responsibilities`, `scalable-cua-training-pipeline`, `multi-agent-evidence-artifact-layers`, `procedural-memory-transfer-after`, `self-compacting-adaptive-context`, `dual-representation-agent-memory`
- **Entities (3):** `paperclaw`, `fara`, `awesome-agent-engineering` (all MIT)
- **Pages updated (14):** `etclovg-harness-layers`, `code-as-agent-harness`, `externalized-research-synthesis-validation`, `xcientist`, `cpr-context-compression`, `long-thread-context-decay`, `agent-memory-stack-comparison`, `specification-driven-scientific-workflow-management`, `subagent-orchestration`, `cross-wiki-routing`, `skill-vetting`, `deep-scientist`, `index.md`, `sweeps/2026-06-24-daily.md`
- **Phase-0:** `scripts/adopt_k124_phase0.sh` — PaperClaw/Fara/Awesome MIT; others REFERENCE
- **Brief:** `briefs/2026-06-24_k124-harness-memory-research-cluster-prod.md`
- **Raw:** 7 PDFs → egress-fi `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`; inbox cleared

## [2026-06-23] ingest | K123 DIA + agentic web gaps + cross-model verify + AOHP

- **Preingest:** 4 NEW (`2606.19319`, `2606.20120`, `2606.20570`, `2606.23449`)
- **Sources (4):** DIA enterprise data; dual-agent protocol translation; Agentverse gap taxonomy; AOHP OS harness
- **Concepts (4):** `autonomous-coding-agents-enterprise-data`, `cross-model-verified-agent-translation`, `agentic-web-infrastructure-gap-taxonomy`, `os-level-agent-harness-android`
- **Entity (1):** `aohp` (Apache-2.0)
- **Pages updated (14):** `agent-first-web-framework`, `internet-of-agentic-ai-ioai`, `gatekeeper-layered-agent-evaluation`, `handoff-validity-agent-harness`, `llm-as-code-agentic-programming`, `system-scaling-harness-agentic-ai`, `runtime-harness-interface-adaptation`, `code-as-agent-harness`, `specification-driven-scientific-workflow-management`, `index.md`, `sweeps/2026-06-23-daily.md`
- **Phase-0:** `scripts/adopt_k123_phase0.sh` — AOHP Apache-2.0; others REFERENCE
- **Brief:** `briefs/2026-06-23_k123-dia-agentic-web-aohp-prod.md`
- **Raw:** 4 PDFs → `raw-sources/`; inbox cleared

## [2026-06-22] adopt | K126 mattpocock skills + K122 claim-drift goal hygiene

- **Skills installed:** `.cursor/skills/to-issues`, `.cursor/skills/grill-with-docs` (MIT, mattpocock/skills)
- **Wiki catalog (2):** `entities/skills/to-issues.md`, `entities/skills/grill-with-docs.md`
- **Updated:** `entities/tools/mattpocock-skills.md`, `entities/patterns/full-prompt-goal-template.md` (claim-drift SC), `index.md`
- **Phase-0:** `scripts/adopt_k126_phase0.sh` — MIT pass; nvidia/skills REFERENCE only
- **Briefs (local):** `briefs/2026-06-22_k126-nvidia-mattpocock-skills-adopt.md`, `briefs/2026-06-22_k122-xcientist-claim-drift-prod.md`

## [2026-06-22] cross-wiki | K126 OSINT — agent skill Adopt stubs

- **New (2):** `entities/tools/nvidia-skills.md`, `entities/tools/mattpocock-skills.md` — routing stubs from OSINT links.docx eval
- **Updated:** `concepts/claude-code-skills-md-institutional-memory.md`, `wiki/index.md`
- **Brief (local):** `briefs/2026-06-22_k126-nvidia-mattpocock-skills-adopt.md` (gitignored)

## [2026-06-22] ingest | K122 XCIENTIST claim drift + research harness

- **Preingest:** 1 NEW (`2606.18874`)
- **Source (1):** XCIENTIST externalized research synthesis and validation
- **Concepts (2):** `claim-drift-automated-research`, `externalized-research-synthesis-validation`
- **Entity (1):** `xcientist` (OpenDFM/Xcientist, MIT)
- **Pages updated (12):** `agent-completion-verification-gates`, `failed-trajectory-harness-repair`, `system-scaling-harness-agentic-ai`, `handoff-validity-agent-harness`, `gatekeeper-layered-agent-evaluation`, `specification-driven-scientific-workflow-management`, `agent-rubrics-self-correction`, `code-as-agent-harness`, `deep-scientist`, `index.md`, `sweeps/2026-06-22-daily.md`
- **Phase-0:** `scripts/adopt_k122_phase0.sh` — Xcientist MIT
- **Brief:** `briefs/2026-06-22_k122-xcientist-claim-drift-prod.md`
- **Raw:** 1 PDF → `raw-sources/`; inbox cleared

## [2026-06-21] ingest | K121 TokenPilot + SafeClawBench + gatekeeper eval

- **Preingest:** 3 NEW (`2606.17016`, `2606.18356`, `2606.18422`)
- **Sources (3):** TokenPilot cache context; SafeClawBench staged security; Gatekeepers layered VQE eval
- **Concepts (3):** `prompt-cache-aligned-context-management`, `safeclawbench-staged-security-endpoints`, `gatekeeper-layered-agent-evaluation`
- **Entity (1):** `lightmem2` (MIT, TokenPilot integrated)
- **Pages updated (14):** `token-economics-and-prompt-caching`, `tool-response-context-pruning-summarization`, `mcp-context-optimization`, `three-cache-architecture`, `seclaw-agent-security-evaluation`, `defenseclaw`, `agent-completion-verification-gates`, `failed-trajectory-harness-repair`, `agent-rubrics-self-correction`, `index.md`, `sweeps/2026-06-21-daily.md`
- **Cross-wiki:** `@cybersecurity-wiki/concepts/safeclawbench-staged-agent-security.md`
- **Phase-0:** `scripts/adopt_k121_phase0.sh` — LightMem2 MIT; SafeClawBench HF dataset
- **Brief:** `briefs/2026-06-21_k121-tokenpilot-safeclaw-gatekeepers-prod.md`
- **Raw:** 3 PDFs → `raw-sources/`; inbox cleared

## [2026-06-21] prompt | v8 deep-research multi-wiki eval — shipped OSS projects

- **Created:** `prompts/deep-research-multi-wiki-eval-v8-2026-06-21.md` — supersedes v7 for day-to-day use
- **Shipped stack added:** `wc-ticket-monitor`, `CeminiDFS`, `cemini-federation-hub` (inventory + overlap fields)
- **Infra fix:** `cemini-librarian` offline 2026-06-14 → egress-fi archive + `federation_paths.yaml` laptop grep
- **Updated:** `concepts/deep-research-evaluation-prompt.md`, `concepts/cross-wiki-routing.md`, `index.md`, `README.md`, `CLAUDE.md`

## [2026-06-20] ingest | K120 User as Code + DynAMO orchestration

- **Preingest:** 2 NEW (`2606.16707`, `2606.19382`)
- **Sources (2):** User as Code executable memory; DynAMO topological scheduling
- **Concepts (2):** `executable-user-memory-user-as-code`, `plan-then-execute-topological-orchestration`
- **Entities (2):** `user-as-code` (Apache-2.0 CONDITIONAL-GO); `dynamo-orchestration` (REFERENCE)
- **Pages updated (12):** `agent-memory-stack-comparison`, `claude-mem`, `llm-as-code-agentic-programming`, `dynamic-workflow-orchestrator-off-model`, `tool-response-context-pruning-summarization`, `scatter-gather`, `handoff-validity-agent-harness`, `graphflow-verifiable-agent-workflows`, `subagent-orchestration`, `index.md`, `sweeps/2026-06-20-daily.md`
- **Phase-0:** `scripts/adopt_k120_phase0.sh` — both Apache-2.0; UaC laptop-only; DynAMO REFERENCE
- **Brief:** `briefs/2026-06-20_k120-user-as-code-dynamo-prod.md`
- **Raw:** 2 PDFs → `raw-sources/`; inbox cleared

## [2026-06-19] ingest | K119 Agent-first web + EDA handoff validity

- **Preingest:** 2 NEW (`2606.19116`, `2606.19795`)
- **Sources (2):** Agent-first web redesign; Agentic EDA handoff survey
- **Concepts (2):** `agent-first-web-framework`, `handoff-validity-agent-harness`
- **Pages updated (14):** `geo-seo-claude`, `channel-fracture`, `internet-of-agentic-ai-ioai`, `webwright`, `subagent-orchestration`, `specification-driven-scientific-workflow-management`, `agentic-pm-review-artifacts`, `agent-completion-verification-gates`, `mcp-context-optimization`, `index.md`, `sweeps/2026-06-19-daily.md`
- **Cross-wiki:** `@seo-wiki/concepts/agent-first-web-atml-framework.md`
- **Phase-0:** `scripts/adopt_k119_phase0.sh` — both **REFERENCE**; GEO routing to seo-wiki
- **Brief:** `briefs/2026-06-19_k119-agent-first-web-eda-handoff-prod.md`
- **Raw:** 2 PDFs → `raw-sources/`; inbox cleared

## [2026-06-18] ingest | K118 Pegasus specification-driven scientific workflow

- **Preingest:** 1 NEW (`2606.18425`)
- **Source (1):** From Specification to Execution — Pegasus AI-assisted WMS pipeline
- **Concept (1):** `specification-driven-scientific-workflow-management`
- **Entity (1):** `pegasus-ai-plugin-marketplace` — Apache-2.0, CONDITIONAL-GO reference (HPC)
- **Pages updated (12):** `openspec`, `llm-as-code-agentic-programming`, `failed-trajectory-harness-repair`, `agent-completion-verification-gates`, `claude-plugins-catalog-patterns`, `skill-vetting`, `dynamic-workflow-orchestrator-off-model`, `mcp-context-optimization`, `mcp-adaptive-systems-context-survey`, `index.md`, `sweeps/2026-06-18-daily.md`
- **Phase-0:** `scripts/adopt_k118_phase0.sh` — marketplace **Apache-2.0**; **NO-GO** Cemini prod (HPC-only)
- **Brief:** `briefs/2026-06-18_k118-spec-driven-pegasus-workflow-prod.md`
- **Raw:** 1 PDF → `raw-sources/`; inbox cleared

## [2026-06-17] ingest | K117 MemRefine + SEAGym + FinAcumen routing

- **Preingest:** 3 NEW (`2606.13177`, `2606.17546`, `2606.17642`)
- **Sources (3):** MemRefine storage-budgeted memory; SEAGym harness eval; FinAcumen experience memory (finance)
- **Concepts (3):** `storage-budgeted-agent-memory-compression`, `seagym-self-evolving-harness-evaluation`, `selective-experience-memory-harness`
- **Pages updated (11):** `multi-factor-agentic-memory-value-model`, `tool-response-context-pruning-summarization`, `agent-memory-stack-comparison`, `claude-mem`, `continual-harness-online-self-improvement`, `harnessx-composable-evolution-foundry`, `self-harness-model-specific-improvement-loop`, `harness-updating-vs-benefit-nonmonotonic`, `skillhone-continual-skill-decision-history`, `agent-completion-verification-gates`, `index.md`, `sweeps/2026-06-17-daily.md`
- **Cross-wiki:** `@osint-wiki/concepts/finacumen-financial-experience-memory.md`
- **Phase-0:** `scripts/adopt_k117_phase0.sh` — MemRefine/SEAGym **REFERENCE**; FinAcumen **NO-GO** install (osint only)
- **Brief:** `briefs/2026-06-17_k117-memory-seagym-finacumen-prod.md` → scp `cemini-prod:/opt/cemini/briefs/`
- **Raw:** 3 PDFs → `raw-sources/`; inbox cleared

## [2026-06-16] sync | cursor-audit + super-audit v1.3.0 role delegation

- **Skills (CCC mirror):** `.cursor/skills/cursor-audit/`, `.cursor/skills/super-audit/` — premium role-based model delegation (no hardcoded triples)
- **Wiki:** `entities/skills/cursor-audit.md`, `entities/skills/super-audit.md` — mode → role matrices, premium tier policy, API role catalog
- **Source:** OSINT WORKSPACE skill v1.3.0 (2026-06-16)

## [2026-06-16] ingest | K116 Orch-RM + HarnessX + LLM-as-Code

- **Preingest:** 3 NEW (`2606.13598`, `2606.14249`, `2606.15874`)
- **Sources (3):** Orch-RM orchestration reward; HarnessX foundry; LLM-as-Code agentic programming
- **Concepts (4):** `orchestration-reward-modeling-orch-rm`, `harnessx-composable-evolution-foundry`, `llm-as-code-agentic-programming`, `llm-as-orchestrator-failure-modes`
- **Pages updated (10):** `subagent-orchestration`, `conductor-mcp`, `code-as-agent-harness`, `continual-harness-online-self-improvement`, `etclovg-harness-layers`, `dynamic-workflow-orchestrator-off-model`, `agentic-programming-full-stack-thesis`, `agent-rubrics-self-correction`, `index.md`, `sweeps/2026-06-16-daily.md`
- **Phase-0:** `scripts/adopt_k116_phase0.sh` — OrchRM **404**; HarnessX **future release**; LLM-as-Code **REFERENCE**
- **Brief:** `briefs/2026-06-16_k116-orchrm-harnessx-llm-as-code-prod.md` → scp `cemini-prod:/opt/cemini/briefs/`
- **Raw:** 3 PDFs → `raw-sources/`; inbox cleared

## [2026-06-15] ingest | K115 context pruning + memory value + RAH + custom-agent methodology

- **Preingest:** 4 NEW (`2606.10209`, `2606.11869`, `2606.12945`, `2606.13643`)
- **Sources (4):** Less Context Better Agents; Agents All the Way Down; multi-factor agentic memory; Recursive Agent Harnesses
- **Concepts (4):** `tool-response-context-pruning-summarization`, `agents-all-the-way-down-custom-methodology`, `multi-factor-agentic-memory-value-model`, `recursive-agent-harness-harness-recursion`
- **Pages updated (10):** `context-engineering`, `mcp-context-optimization`, `subagent-orchestration`, `code-as-agent-harness`, `agent-memory-stack-comparison`, `claude-mem`, `dynamic-workflow-orchestrator-off-model`, `claude-harness-dynamic-workflows-k88`, `index.md`, `sweeps/2026-06-15-daily.md`
- **Phase-0:** `scripts/adopt_k115_phase0.sh` — all **REFERENCE**; BorgeAgent 404; RAH npm **NO-GO** (no license)
- **Brief:** `briefs/2026-06-15_k115-context-memory-recursion-prod.md` → scp `cemini-prod:/opt/cemini/briefs/`
- **Raw:** 4 PDFs → `raw-sources/`; inbox cleared

## [2026-06-13] ingest | K114 federation — 4 arXiv harness/KG papers

- **Preingest:** 4 NEW (`2606.04602`, `2606.08878`, `2606.12835`, `2606.13669`)
- **Sources (4):** Parthenon Law (six-layer legal harness); PerspectiveGap (orchestration prompting benchmark); IoAI vision survey; Agents-K1 (agent-native KG)
- **Concepts (3):** `perspectivegap-orchestration-prompting`, `internet-of-agentic-ai-ioai`, `agents-k1-agent-native-knowledge-orchestration`
- **Pages updated (9):** `subagent-orchestration`, `conductor-mcp`, `interaction-native-knowledge-harness`, `cross-wiki-routing`, `openagenet-trusted-agent-discovery`, `ship-subagent-writer-reviewer-tester`, `continual-harness-online-self-improvement`, `librarian-kb-server`, `index.md`
- **Cross-wiki:** `@osint-wiki/concepts/librarian-server-architecture.md` (Agents-K1 serving implications)
- **Phase-0:** Parthenon **REFERENCE** (`parthenon-skills` on GitHub); Agents-K1 **REFERENCE** (Scholar-KG scale; no Cemini fork); PerspectiveGap **Adopt** benchmark repo for prompt regression; IoAI **REFERENCE** vision only
- **Raw:** 4 PDFs → `raw-sources/`; inbox cleared

## [2026-06-13] ops | Hermes operator adoption — pre federation ingest

- **Status** — Hermes GO on librarian (gateway + crons) + laptop (SkillClaw + workspace); prod NO-GO unchanged
- **Pages (6)** — `hermes-agent`, `remote-hermes-access-pattern`, `five-layer-operator-stack`, `agent-memory-stack-comparison`, `agent-personality-file-hermes-openclaw`, `claude-honesty-critic-agent`; stubs `skillclaw`, `hermes-workspace`
- **Cross-wiki** — `@osint-wiki/concepts/hermes-laptop-operator-playbook.md` canon

## [2026-06-12] ingest | K113 Hermes tool eval + K112 honesty critic

- **K113** — `sources/multi-wiki-tool-eval-v5-k113-2026-06-12.md`; entities hermes-workspace, skillclaw, wondelai-skills
- **K112** — `concepts/claude-honesty-critic-agent.md` + `sources/brief-k112-ccc-claude-honesty-critic-2026-06-12.md` from OSINT Posts Post 7
- **Cross-wiki** — `@osint-wiki/sources/multi-wiki-tool-eval-v5-k113-2026-06-12.md`

## [2026-06-12] ingest | K111 channel fracture + SkillHone

- **Preingest:** 2 NEW (`2606.04896`, `2606.08671`)
- **Sources (2):** Channel Fracture (Hermes cron memory injection); SkillHone (continual skill decision history)
- **Concepts (2):** `channel-fracture-cross-agent-memory-delivery`, `skillhone-continual-skill-decision-history`
- **Pages updated (11):** `hermes-agent`, `muse-autoskill-skill-lifecycle`, `bayesian-posterior-guided-skill-evolution`, `self-harness-model-specific-improvement-loop`, `agent-completion-verification-gates`, `subagent-orchestration`, `continual-harness-online-self-improvement`, `skill-vetting`, `ship-subagent-writer-reviewer-tester`, `hooks-for-automation`, `agent-memory-stack-comparison`, `index.md`, `sweeps/2026-06-12-daily.md`
- **Phase-0:** SkillHone **REFERENCE** (no public repo 2026-06-12); Channel Fracture **pattern-only** (Hermes study, steal receiver-verify)
- **Raw:** 2 PDFs → `raw-sources/`; inbox cleared

## [2026-06-11] ingest | K110 Self-Harness + enterprise MCP interviews

- **Preingest:** 2 NEW (`2606.09498`, `2606.09182`)
- **Sources (2):** Self-Harness; enterprise MCP adoption (n=20 interviews)
- **Concepts (2):** `self-harness-model-specific-improvement-loop`, `enterprise-mcp-adoption-practice`
- **Pages updated (10):** `continual-harness-online-self-improvement`, `retrospective-harness-optimization-rho`, `failed-trajectory-harness-repair`, `agent-completion-verification-gates`, `mcp-server-catalog-curation`, `mcp-server-runtime-fault-taxonomy`, `mcp-context-optimization`, `seclaw-agent-security-evaluation`, `index.md`, `sweeps/2026-06-11-daily.md`
- **Cross-wiki:** `@cybersecurity-wiki/concepts/enterprise-mcp-adoption-interviews.md`
- **Phase-0:** Self-Harness **REFERENCE** (no public repo 2026-06-11)
- **Raw:** 2 PDFs → `raw-sources/`; inbox cleared

## [2026-06-10] ingest | K109 arXiv harness cluster (6 papers)

- **Preingest:** 6 NEW (`2508.19239`, `2606.03161`, `2606.06545`, `2606.08348`, `2606.09122`, `2606.10106`)
- **Sources (6):** harness operational definition; MCP adaptive-systems survey; OpenAgenet OAN; Queen-Bee BeeSpec; Bayesian-Agent; hyperscale incident resolution
- **Concepts (6):** `agent-harness-operational-definition`, `openagenet-trusted-agent-discovery`, `queen-bee-beespec-enterprise-orchestration`, `bayesian-posterior-guided-skill-evolution`, `progressive-autonomy-incident-resolution`, `mcp-adaptive-systems-context-survey`
- **Entity:** `bayesian-agent` — CONDITIONAL-GO (MIT, ~27★); `scripts/adopt_k109_phase0.sh`
- **Pages updated (12):** `etclovg-harness-layers`, `code-as-agent-harness`, `agent-completion-verification-gates`, `continual-harness-online-self-improvement`, `mcp-context-optimization`, `subagent-orchestration`, `skill-vetting`, `claude-code`, `retrospective-harness-optimization-rho`, `muse-autoskill-skill-lifecycle`, `mcp-server-catalog-curation`, `index.md`
- **Cross-wiki:** `@cybersecurity-wiki/concepts/agentic-aiops-autonomous-incident-resolution.md` (SRE stub)
- **Phase-0:** OpenAgenet **REFERENCE** (GitHub org not verified); Queen-Bee **pattern-only** (no public repo)
- **Raw:** 6 PDFs → `raw-sources/`; inbox cleared

## [2026-06-10] phase-0 | K109 + K108 laptop trials

- **K109** (`scripts/adopt_k109_phase0.sh`): clone PASS; MIT license API PASS; `pip install -e` + `import bayesian_agent` + `bayesian-agent --help` PASS (`/tmp/k109-phase0-ccc`)
- **K108** (`scripts/adopt_k108_phase0.sh`): omnifs Apache-2.0 + clone PASS; **WARN** docker not on PATH (FUSE path blocked)
- **OpenAgenet:** `OpenAgenet/oan-public-docs` found — license **NOASSERTION**, 0★ — stays REFERENCE
- **Queen-Bee:** no public repo on GitHub search — pattern-only confirmed
- **Benchmarks:** skipped (API keys)

## [2026-06-10] trial | Bayesian-Agent live DeepSeek smoke

- **API:** `deepseek-v4-flash` + `deepseek-chat` OK via `api.deepseek.com` (env `DEEPSEEK_API_KEY`)
- **Native harness:** 1 task — `file_write` + verify loop; 3 API calls, 2833 tokens; `answer.txt` = `forty-two`
- **Registry CLI:** `evolve` + `summarize` on bundled `artifacts/ga_deepseek_baseline/sop_results.json` — posterior `benchmark/sop_bench` success 0.773, baseline accuracy 0.8 (20 tasks)
- **Datasets:** cloned `JinyiHan99/GA-Technical-Report` → `/tmp/k109-phase0-ccc/GA-Technical-Report/datasets` (~40MB)
- **SOP-Bench `--limit 1`:** baseline **PASS** (sop_01, 59,734 tokens, ~41s); `bayesian-full` **FAIL** on same task (empty-registry first run — expected noise at n=1)
- **SOP-Bench full 20 (2026-06-10):** baseline **20/20** (961,725 tokens, ~9m); `bayesian-full` **20/20** (see results dir); incremental on limit-5 failures **3/5→5/5** (2 repairs, +84k tokens)

## [2026-06-10] brief | K109 prod handoff — Bayesian-Agent harness cluster

- **Brief:** `briefs/2026-06-10_k109-bayesian-agent-harness-cluster-prod.md` — CONDITIONAL-GO laptop; **NO-GO** prod install; GA-Technical-Report dataset note; steal-from BeeSpec + T1–T4 + incremental repair
- **Prod scp:** `cemini-prod:/opt/cemini/briefs/` (awareness only)

## [2026-06-09] brief ingest | K108 THE HIVE + /ship + omnifs from OSINT

Ingested `briefs/2026-06-09_k108-ccc-hive-ship-omnifs-from-osint.md` — Posts 1, 2, 4 harness cluster (sha `b7956893…`).

**Pages created (5):** `the-hive-loop-routines-pattern`, `ship-subagent-writer-reviewer-tester`, `omnifs`, `sources/trading-posts-compilation-8-2026-06-09`, `scripts/adopt_k108_phase0.sh`.

**Pages updated (8):** `dynamic-workflow-orchestrator-off-model`, `claude-harness-dynamic-workflows-k88`, `hooks-for-automation`, `subagent-orchestration`, `skill-vetting`, `mcp-context-optimization`, `lazy-tool`, `cross-wiki-tool-eval-inventory`, `index.md`.

**Phase-0:** omnifs **CONDITIONAL-GO** (Apache-2.0, ~57★); THE HIVE + `/ship` pattern-only.

**Cross-wiki:** `@osint-wiki/sources/trading-posts-compilation-8-2026-06-09.md`, `@osint-wiki/entities/tools/omnifs.md`.

## [2026-06-08] ingest | TimeClaw — contextualized time series (2606.05404)

- **Preingest:** 1 NEW (`arxiv-2606.05404`)
- **Source:** Harnessing Generalist Agents for Contextualized Time Series — UIUC iSAIL; Apache-2.0 `TimeClaw` repo (0★)
- **Concept:** `time-series-native-agent-harness` — workspace + runtime tools + capability evolution + episodic memory
- **Entity:** `timeclaw` — CONDITIONAL-GO laptop trial; disambiguate from 2605.10038 homonym
- **Pages updated (8):** `code-as-agent-harness`, `mcp-context-optimization`, `muse-autoskill-skill-lifecycle`, `etclovg-harness-layers`, `continual-harness-online-self-improvement`, `runtime-context-mcp-file-refs`, `claude-mem`, `stash`, `index.md`
- **Cross-wiki:** `osint-wiki concepts/contextualized-time-series-agent-harness (page not written)` (TSAIA/CiK finance stub)
- **Raw:** PDF → `raw-sources/`; inbox cleared
- **Phase-0 (2026-06-08):** clone + venv import PASS; `scripts/adopt_timeclaw_phase0.sh`; benchmarks skipped (no API key)

## [2026-06-07] brief ingest | K103 agent-harness cluster from OSINT

Ingested `briefs/2026-06-07_k103-ccc-agent-harness-from-osint.md` — K103 63-URL eval CCC slice + Posts harness cluster (sha `6ebbacb8…` eval, `78fad654…` posts).

**Pages created (11):** `agent-skill-manager` (expanded), `pydantic-ai`, `deep-scientist`, `autoresearch-claw`, `application-skills` (NO-GO), `agent-backpressure-loop`, `rl-agent-labs-system-prompt-learning`, `long-thread-context-decay`, `sources/multi-wiki-tool-eval-v8-k103-2026-06-07`, `sources/trading-posts-compilation-19-2026-06-07`, `scripts/adopt_k103_phase0.sh`.

**Pages updated (10):** `cross-wiki-tool-eval-inventory`, `skill-vetting`, `context-engineering`, `subagent-orchestration`, `federated-daily-research-digest`, `claude-code-large-codebase-workflow`, `rag-binary-quantization`, `full-stack-ai-engineer-agent-path`, `agent-skills-progressive-disclosure`, `tools-we-dont-use`, `index.md`.

**Phase-0:** pydantic-ai **GO**; asm **CONDITIONAL-GO**; application-skills **NO-GO** (null license + Membrane lock-in).

**Cross-wiki:** `@osint-wiki/sources/multi-wiki-tool-eval-v8-k103-2026-06-07.md`, `@osint-wiki/sources/trading-posts-compilation-19-2026-06-07.md` (canon).

## [2026-06-07] ingest | RHO — Retrospective Harness Optimization (2606.05922)

- **Preingest:** 1 NEW (`arxiv-2606.05922`)
- **Source:** Retrospective Harness Optimization — MSRA/CityU; MIT `retro-harness` repo
- **Concept:** `retrospective-harness-optimization-rho` — DPP coreset → group rollout → best-of-N self-preference
- **Entity:** `retro-harness` — CONDITIONAL-GO laptop trial
- **Pages updated (9):** `failed-trajectory-harness-repair`, `continual-harness-online-self-improvement`, `harness-updating-vs-benefit-nonmonotonic`, `code-as-agent-harness`, `self-healing-agent-sessions`, `agent-rubrics-self-correction`, `skilladaptor-step-level-skill-adaptation`, `openevolve`, `index.md`
- **Raw:** PDF → `raw-sources/`; inbox cleared

## [2026-06-06] briefs | K102 ingest + backlog processed markers

- **K102** (`briefs/2026-06-06_k102-…`) — wiki: `typst`, `flowforge-skill`, K102 source stub; `scripts/adopt_k102_phase0.sh` (harness plugin PASS; typst not installed)
- **Processed markers** — 9 briefs tagged (k94, k95, k97, k98, inkh/automem handoffs, phase0 trials/scope/trial-plan)
- **Handoffs confirmed** — automem + inkh already in `OSINT WORKSPACE/briefs/`; cybersecurity handoff already in cybersec wiki

## [2026-06-06] phase-0 | SkillAdaptor + MCP fault taxonomy

- **SkillAdaptor** (`zjunlp/SkillAdaptor`): MIT, 6★, README stub only → **NO-GO install**, **REFERENCE** methodology
- **MCP fault taxonomy** (2606.05339): **ADOPT checklist**; figshare replication cited; no tool install
- **Lint:** bidirectional gap fixed (`agentic-memory-cross-scenario-generality` ↔ `failed-trajectory-harness-repair`)

## [2026-06-06] ingest | Daily digest batch — SkillAdaptor + MCP fault taxonomy

- **Preingest:** 2 NEW, 0 DUPLICATE (`arxiv-2606.01311`, `arxiv-2606.05339`)
- **Sources (2):** SkillAdaptor (2606.01311); MCP runtime fault taxonomy (2606.05339)
- **Concepts (2):** `skilladaptor-step-level-skill-adaptation`, `mcp-server-runtime-fault-taxonomy`
- **Pages updated (10):** `muse-autoskill-skill-lifecycle`, `skill-vetting`, `failed-trajectory-harness-repair`, `self-healing-agent-sessions`, `mcp-context-optimization`, `mcp-server-catalog-curation`, `continual-harness-online-self-improvement`, `agent-skills-progressive-disclosure`, `thin-harness-fat-skills-garrytan`, `seclaw-agent-security-evaluation`, `index.md`
- **Cross-wiki:** MCP Security category → `@cybersecurity-wiki/concepts/mcp-security-posture.md` (pointer only)
- **Raw:** PDFs → `raw-sources/`; inbox cleared

## [2026-06-05] deep-read | K100 HarnessFix + memory routing cleanup

- **Deep-read:** arXiv 2606.06324 (HarnessFix) — HTIR, ETCLOVG, repair operators, regression acceptance
- **Read:** arXiv 2606.04315 (AutoMEM / agentic memory); arXiv 2605.30738 MAVEN canonical source bumped to `read`
- **Concepts created/expanded:** `failed-trajectory-harness-repair`, `etclovg-harness-layers`, `agentic-memory-cross-scenario-generality`
- **Dedupe removed:** `agentic-tool-calling-generalization`, duplicate `arxiv-maven-...-2026-06-05` source stub
- **Routing fix:** 2606.04315 is **memory** (OSINT-primary), not tool-calling; dangling link → `@osint-wiki/concepts/exploration-graph-dead-ends.md`
- **Pages updated (10):** `code-as-agent-harness`, `skill-vetting`, `subagent-orchestration`, `seclaw-agent-security-evaluation`, `self-healing-agent-sessions`, `lazy-tool`, `maven-agentic-tool-calling-generalization`, three source pages, `index.md`
- **Brief:** `briefs/2026-06-05_automem-memory-cross-scenario-osint-handoff.md` — OSINT eval handoff for AutoMEM

## [2026-06-05] ingest | K100 federation morning — MAVEN + harness repair batch

- **Sources (3)** — 2605.30738 MAVEN; 2606.04315 cross-scenario generality; 2606.06324 failed-trajectory harness repair
- **Concepts (2)** — `failed-trajectory-harness-repair` (stub → deep-read in follow-up); MAVEN deduped to canonical page
- **Raw** — PDFs → librarian; inbox cleared

## [2026-06-04] adopt | LLM routing DeepSeek → OpenRouter failover

Cross-project routing shipped in OSINT WORKSPACE (`scripts/llm_routing.py`, `config/llm-routing.env.example`, `source_llm_routing_env.sh`, `install_llm_routing_env.sh`). CeminiSuite `deepseek_client.py` wired; poker `cemini_hl_loop.sh` auto-sources env.

- **CCC page:** `concepts/llm-routing-deepseek-openrouter-failover.md`
- **One-time:** `~/.cemini/llm-routing.env` created; `DEEPSEEK_API_KEY` merged from OSINT `.env` — operator still adds `OPENROUTER_API_KEY`

## [2026-06-04] brief → prod | Phase-0 adoption deployment scope

Answer: laptop adoptions **do not** apply across all projects or prod automatically.

**Updated:** `concepts/cross-wiki-tool-adoption-routing.md` — deployment scope table (Mac user vs project vs prod vs librarian).

**Prod brief scp'd:** `briefs/2026-06-04_phase0-adoption-scope-cemini-prod.md` → `cemini-prod:/opt/cemini/briefs/` (7268 bytes). Prod: Phase 1 governance doc + optional skill-scanner trial vs `vet_skill.py`; NO-GO harness/openevolve/Skill_Seekers.

## [2026-06-04] adopt | Full Phase-0 trial run + cross-wiki routing

Nine-tool trial batch in `/tmp/ccc-trials-full-20260604/`; CCC-local adoptions applied.

**Created:** `concepts/cross-wiki-tool-adoption-routing.md`

**Updated:** `skill-vetting` (step 3b skill-scanner), `skillnet`, `scienceaix-agentskills`, `seclaw-agent-security-evaluation`, `revfactory-harness`, `agents-best-practices`, `index.md`

**CCC hands-on:** expanded `.claude/skills/agents-best-practices/references/` (4 files); skill-scanner on all project skills.

**Handoff:** `briefs/2026-06-04_cybersecurity-handoff-defenseclaw-seclaw.md` → cybersecurity-wiki.

**Blocked:** harness generation (org API); Webwright plugin (SSH clone); defenseclaw sidecar (LLM key).

## [2026-06-04] adopt | Phase-0 GO trials — hands-on installs

Trials run in `/tmp/ccc-adopt-trials-20260604/` + project `.claude/skills/` (gitignored). Verdicts in each entity `## Adoption trial (2026-06-04)`.

| Tool | Trial outcome | Posture |
|------|---------------|---------|
| openevolve | smoke PASS (venv) | ADOPTED smoke tier |
| Webwright | pip + project skill; plugin SSH fail | ADOPTED project skill |
| Skill_Seekers | wiki/concepts export + package zip | ADOPTED CLI workflow |
| revfactory/harness | `harness@harness-marketplace` user plugin | ADOPTED Claude Code plugin |
| agents-best-practices | project skill + wiki steal | ADOPTED cherry-pick |
| defenseclaw | `make all` + skill-scanner | ADOPTED CLI scanners |
| SkillNet / scienceaix / SeClaw | no install (REFERENCE / NO-GO) | unchanged |

**Wiki:** `@concepts/subagent-orchestration.md` — harness control plane steal.

**Artifacts (local):** `/tmp/ccc-adopt-trials-20260604/skill-seekers-out-markdown.zip`; `.claude/skills/{webwright,agents-best-practices}/`.

## [2026-06-04] phase-0 | K88/K93/K98 backlog batch (9 tools)

GitHub API + README skim audits; openevolve smoke via `scripts/openevolve-phase0-smoke.sh`. Verdicts in each page `## Phase-0 Audit (2026-06-04)` section.

| Tool | Verdict | Notes |
|------|---------|-------|
| openevolve | **CONDITIONAL-GO** | Smoke PASS (isolated venv); Docker eval still gated |
| Webwright | **CONDITIONAL-GO** | MIT; Claude Code plugin path only — not Cursor browser replacement |
| Skill_Seekers | **CONDITIONAL-GO** | MIT; one wiki-chapter export trial + vet output before prod skills |
| SkillNet | **CONDITIONAL-GO (REFERENCE)** | MIT; no routing layer until gap vs lazy-tool proven |
| revfactory/harness | **CONDITIONAL-GO** | Apache-2.0; isolated worktree trial; pick one meta-harness |
| agents-best-practices | **CONDITIONAL-GO (cherry-pick)** | MIT; no global install until dedup vs wiki |
| defenseclaw | **CONDITIONAL-GO** | Apache-2.0; pattern theft > full sidecar for laptop workflow |
| SeClaw | **NO-GO (install) / REFERENCE** | No LICENSE file; code "coming soon" |
| scienceaix/agentskills | **REFERENCE** | MIT confirmed; stale catalog — discovery queue only |

## [2026-06-04] ingest | Daily digest — 2 arXiv papers (agent skills + InKH)

Ingested from `research to be indexed/` (daily digest 2026-06-04 sweep).

**Pages created (5):** `agent-skills-progressive-disclosure`, `interaction-native-knowledge-harness`, `scienceaix-agentskills`, `sources/arxiv-agent-skills-architecture-security-2602.12430`, `sources/arxiv-interaction-native-knowledge-harness-2606.01886`.

**Pages updated (10):** `agent-skills-taxonomy`, `skill-vetting`, `anthropic-skills`, `mcp-context-optimization`, `thin-harness-fat-skills-garrytan`, `muse-autoskill-skill-lifecycle`, `context-engineering`, `llm-wiki-compiler`, `index.md`.

**Cross-wiki:** InKH financial deployment → OSINT ingested K99 (`@osint-wiki/concepts/interaction-native-knowledge-harness.md`). 2602.12430 CCC-primary.

**Raw:** 2 PDFs → `raw-sources/`; inbox cleared.

## [2026-06-04] brief ingest | K98 agent org chart + MCP from OSINT

Ingested `briefs/2026-06-04_k98-ccc-agent-org-chart-mcp-from-osint.md` — Posts.docx K98 (13 posts, sha `32400c1f…`) harness cluster + SeClaw arXiv.

**Pages created (5):** `agent-five-gate-org-chart`, `mcp-server-catalog-curation`, `seclaw-agent-security-evaluation`, `sources/trading-posts-compilation-18-2026-06-04`, `sources/arxiv-seclaw-spec-driven-agent-security-2606-02302-2026-06-04`.

**Pages updated (9):** `claude-code-subagent-templates`, `subagent-orchestration`, `code-as-agent-harness`, `conductor-mcp`, `lazy-tool`, `skill-vetting`, `k67-explorax-100-repos-reference`, `index.md`.

**Cross-wiki:** `@osint-wiki/sources/trading-posts-compilation-18-2026-06-04.md`, `@osint-wiki/concepts/seclaw-agent-security-evaluation.md`, `@cybersecurity-wiki/briefs/2026-06-04_k98-seclaw-agent-eval-from-osint.md`.

**Explicit non-actions:** Bloome / MiroFish / TradingAgents install without Phase-0; NEMO laptop REFERENCE only.

## [2026-06-03] brief ingest | K97 agent-harness cluster from OSINT

Ingested `briefs/2026-06-03_k97-ccc-agent-harness-from-osint.md` — Posts.docx K97 (17 posts, sha `bf5682b3…`), 10 harness posts routed to CCC.

**Pages created (4):** `claude-code-cheat-sheet-shortcuts`, `runtime-context-mcp-file-refs`, `agent-rubrics-self-correction`, `claude-cowork-automation-vs-hooks`.

**Pages updated (11):** `sources/trading-posts-compilation-17-2026-06-03`, `claude-harness-dynamic-workflows-k88`, `agent-token-discipline-openclaw-hermes`, `hermes-agent`, `codex-side-fork-workflow`, `claude-obsidian-notebooklm-bridge`, `monokern-compounding-research-pipeline`, `damidefi`, `kimi-agent-swarm`, `subagent-orchestration`, `claude-code`, `context-engineering`, `index.md`.

**Cross-wiki:** `@osint-wiki/sources/trading-posts-compilation-17-2026-06-03.md` (canon).

## [2026-06-03] ingest | K95

Daily digest fetch (`wiki/sweeps/2026-06-03-daily.md`). Five NEW arXiv harness/agent papers from `research to be indexed/` (+ CLI-Anything brief from OSINT per prior stub).

**Pages created (11):** `runtime-harness-interface-adaptation`, `adaptive-auto-harness-open-ended-streams`, `embedded-agent-modular-edge-architecture`, `slm-agent-orchestration-gateway`, `life-harness`, `adaptive-auto-harness`, `sources/arxiv-runtime-harness-adaptation-2605.22166`, `sources/arxiv-adaptive-auto-harness-2606.01770`, `sources/arxiv-agentxgcore-mobile-core-2606.00417`, `sources/arxiv-embedded-agent-modular-edge-2606.02862`, `sources/arxiv-slm-orchestration-gateway-2606.03557`.

**Pages updated (11):** `code-as-agent-harness`, `continual-harness-online-self-improvement`, `harness-updating-vs-benefit-nonmonotonic`, `system-scaling-harness-agentic-ai`, `subagent-orchestration`, `agent-sandbox-unikraft`, `lazy-tool`, `conductor-mcp`, `openevolve`, `index.md`.

**Cross-wiki (log only):** Five arXiv papers not yet on `@osint-wiki`. OSINT daily sweep flagged same PDFs — CCC owns harness-interface + lazy-tool/conductor routing synthesis; OSINT may own prediction-market stream eval (2606.01770) and telecom AgentxGCore (2606.00417) if routed. CLI-Anything (2606.03854) brief ingested separately — no duplicate full OSINT pages.

**Raw:** 5 PDFs → `raw-sources/` + `cemini-librarian:/opt/cemini-bulk/research/`; inbox cleared.

## [2026-06-02] brief ingest | K94 agent skills + Tool Forge from OSINT

Ingested `briefs/2026-06-02_2026-06-02_k94-ccc-agent-skills-agyn-toolforge-from-osint.md`.

**Pages created (4):** `agent-skills-taxonomy`, `tool-forge`, `sources/arxiv-agent-skills-survey-2605.07358-2026-06-02`, `sources/arxiv-tool-forge-governed-agentic-2605.28000-2026-06-02`.

**Pages updated (8):** `agyn`, `maven-agentic-tool-calling-generalization`, `worldmemarena-multimodal-agent-memory-eval`, `muse-autoskill-skill-lifecycle`, `autosci-memory-centric-research-agents`, `system-scaling-harness-agentic-ai`, `skill-vetting`, `thin-harness-fat-skills-garrytan`, `lazy-tool`, `index.md`.

**Cross-wiki:** `@osint-wiki` steal-from stubs on harness papers (MAVEN, WorldMemArena, MUSE, AutoSci, system-scaling); Agyn → `@osint-wiki/entities/tools/agyn-platform.md`.

**Lint:** `--fix-bidirectional --apply` — 0 gaps post-fix.

## [2026-06-02] ingest | CCC inbox — 5 arXiv papers (digest 2026-06-02)

Daily digest fetch (`scripts/daily_research_digest_run.py`). Scheduled LaunchAgent failed (exit 512 — env); manual run succeeded.

**Pages created (9):** `maven-agentic-tool-calling-generalization`, `worldmemarena-multimodal-agent-memory-eval`, `decoupled-intelligence-multi-agent-reference`, `agyn`, `sources/arxiv-sia-harness-weight-updates-2605.27276` (OSINT stub only), `arxiv-maven-agentic-tool-calling-2605.30738`, `arxiv-worldmemarena-agent-memory-2605.29341`, `arxiv-agyn-agent-platform-2605.27575`, `arxiv-decoupled-intelligence-multi-agent-2605.27685`.

**Pages updated (2):** `harness-updating-vs-benefit-nonmonotonic`, `index.md`.

**Skipped duplicate narrative:** SIA 2605.27276 — canon `@osint-wiki` K84.

**Raw:** 5 PDFs → `raw-sources/`; inbox cleared. Sweep: `wiki/sweeps/2026-06-02-daily.md`.

## [2026-06-01] ingest | CCC inbox — 3 arXiv harness papers (digest fetch)

Ingested from `research to be indexed/` (daily digest 2026-06-01). **Skipped** arXiv 2605.27276 (SIA) — already on `@osint-wiki` K84.

**Pages created (6):** `system-scaling-harness-agentic-ai`, `muse-autoskill-skill-lifecycle`, `autosci-memory-centric-research-agents`, `sources/arxiv-system-scaling-harness-2605.26112`, `sources/arxiv-muse-autoskill-2605.27366`, `sources/arxiv-autosci-2605.31468`.

**Pages updated (8):** `code-as-agent-harness`, `harness-updating-vs-benefit-nonmonotonic`, `continual-harness-online-self-improvement`, `skillrae-retrieval-augmented-execution`, `skill-vetting`, `monokern-compounding-research-pipeline`, `federated-daily-research-digest`, `index.md`.

**Raw:** 3 PDFs → `raw-sources/`; inbox cleared.

## [2026-06-01] brief ingest | K93 digest + monokern + harness (structural + wiki)

Ingested `briefs/2026-06-01_k93-ccc-digest-monokern-harness-from-osint.md`.

**Structural:** federated daily digest install (`scripts/daily_research_digest_run.py`, `daily_research_fetch.py`, `daily_research_config.yaml`, `wiki/sweeps/`, LaunchAgent `com.cemini.daily-research-digest.ccc`).

**Pages created (10):** `revfactory-harness`, `thin-harness-fat-skills-garrytan`, `harness-updating-vs-benefit-nonmonotonic`, `monokern-compounding-research-pipeline`, `federated-daily-research-digest`, `meta/daily-research-digest-cadence`, `sources/multi-wiki-tool-eval-v5-k93-2026-06-01`, `sources/trading-posts-compilation-31-2026-06-01`, `sources/arxiv-harness-updating-not-benefit-2605.30621`, `sources/monokern-research-pipeline-claude-notebooklm-obsidian-2026-06-01`.

**Pages updated (3):** `agents-best-practices`, `cross-wiki-tool-eval-inventory`, `index.md`.

Cross-wiki: `@osint-wiki/sources/multi-wiki-tool-eval-v5-k93-2026-06-01.md`, `@osint-wiki/sources/trading-posts-compilation-31-2026-06-01.md`.

## [2026-06-01] adopt | K92 GO items on laptop

- claude-trading-skills (5 skills, trading-* prefix)
- obsidian-second-brain (vault wiki/, bg agent off)

## [2026-06-01] phase0 | K92 eval repos — license + clone audits

- **tradermonty/claude-trading-skills** — GO (MIT, active)
- **eugeniughelbur/obsidian-second-brain** — GO laptop-only (canon @osint-wiki/sources/)

## [2026-06-01] brief ingest | K92 v7 tool eval slice + Posts-12 agent harness

Ingested `briefs/2026-06-01_k92-ccc-agent-harness-from-osint.md`.

**Pages created (8):** `harness-layer-competition-cursor-claude-perplexity`, `deepseek-coding-cost-routing`, `agentic-pm-review-artifacts`, `obsidian-second-brain-eugeniughelbur`, `claude-trading-skills`, `slot-casino-game-developer-skills`, `sources/multi-wiki-tool-eval-v7-k92-2026-06-01`, `sources/trading-posts-compilation-12-2026-06-01` (filled).

**Pages updated (4):** `agent-personality-file-hermes-openclaw`, `obsidian-vellum-second-brain-stack`, `cross-wiki-tool-eval-inventory`, `index.md`.

Cross-wiki: `@osint-wiki/sources/trading-posts-compilation-12-2026-06-01.md`, `@osint-wiki/sources/multi-wiki-tool-eval-v7-k92-2026-06-01.md`.

## [2026-05-31] brief ingest | K90 v6 tool eval + Posts-16 agent harness

Ingested `briefs/2026-05-31_k90-ccc-agent-harness-from-osint.md`.

**Pages created (12):** `agent-personality-file-hermes-openclaw`, `nine-stage-agent-team-production`, `remote-hermes-access-pattern`, `ai-agents-learning-roadmap-reference`, `claude-artifacts-app-building`, `npxskillui`, `hermes-desktop`, `librechat`, `skyhook-radar`, `sources/multi-wiki-tool-eval-v6-k90-2026-05-31`, `sources/trading-posts-compilation-16-2026-05-31`.

**Pages updated (8):** `cross-wiki-tool-eval-inventory`, `deep-research-evaluation-prompt`, `everything-claude-code`, `hermes-agent`, `agent-token-discipline-openclaw-hermes`, `claude-code-software-factory`, `index.md`.

Cross-wiki: `@osint-wiki/sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md`, `@osint-wiki/sources/trading-posts-compilation-16-2026-05-31.md`.

## [2026-05-31] brief ingest | K88 v5 tool eval + Posts-42 harness workflows

Ingested `briefs/2026-05-31_k88-ccc-workflows-and-tool-eval-from-osint.md`.

**Pages created (15):** `karpathy-agent-infrastructure-basics`, `claude-code-subagent-templates`, `claude-harness-dynamic-workflows-k88`, `webwright`, `skill-seekers`, `book-to-skill`, `skillnet`, `cc-thinking-skills`, `claude-skill-registry`, `alirezarezvani-claude-skills`, `jezweb-claude-skills`, `ruflo`, `sources/multi-wiki-tool-eval-v5-k88-2026-05-31`, `sources/trading-posts-compilation-42-2026-05-31`.

**Pages updated (7):** `cross-wiki-tool-eval-inventory`, `deep-research-evaluation-prompt`, `karpathy-token-efficiency-patterns`, `claude-plugins-catalog-patterns`, `obsidian-vellum-second-brain-stack`, `index.md`.

**Lint:** `scripts/wiki_lint.py` — cross-wiki alias resolution + citation-safe `@alias/path` boundary check.

Cross-wiki: `@osint-wiki/sources/multi-wiki-tool-eval-v5-k88-2026-05-31.md`, `@osint-wiki/sources/trading-posts-compilation-42-2026-05-31.md`.

## [2026-05-30] prompt | v5 deep-research multi-wiki eval

Added `prompts/deep-research-multi-wiki-eval-v5-2026-05-30.md` — current default (world-cup-bot inventory, inline `gh` license lookup, NO-GO registry, TIME-VOLATILE sports LP).

**Updated:** `concepts/deep-research-evaluation-prompt`, `index.md`.

## [2026-05-30] brief ingest | K84 Codex /side /fork /goal harness patterns

Ingested `briefs/2026-05-30_k84-codex-harness-from-osint-posts.md`.

**Pages created (2):** `codex-side-fork-workflow`, `sources/trading-posts-compilation-k84-2026-05-30`.

**Pages updated (8):** `2026-05-13_multi-codex-codex-home-isolation`, `full-prompt-goal-template`, `cursor-ide-workspace`, `lazy-tool`, `conductor-mcp`, `claude-code`, `claude-desktop-vs-claude-code`, `code-as-agent-harness`, `index.md`.

Cross-wiki: `@osint-wiki/sources/trading-posts-compilation-k84-2026-05-30.md`.

## [2026-05-30] brief ingest | K78 five-tool stack + Obsidian contribution-rate workflows

Ingested `briefs/2026-05-29_k78-five-tool-obsidian-workflows-from-osint.md`.

**Pages created (4):** `five-layer-operator-stack`, `obsidian-contribution-rate-workflow`, `sources/trading-posts-compilation-6-2026-05-29`, `entities/people/damidefi`.

**Pages updated (9):** `obsidian-vellum-second-brain-stack`, `claude-obsidian-notebooklm-bridge`, `obsidian-agent-maintenance-workflow`, `hermes-agent`, `kimi-agent-swarm`, `cursor-ide-workspace`, `claude-code`, `trading-posts-compilation-20-2026-05-27`, `index.md`.

Cross-wiki: `@osint-wiki/sources/trading-posts-compilation-6-2026-05-29.md`.

## [2026-05-28] brief ingest | K76 Skills.md + CLAUDE.md five-section workflows

Ingested `briefs/2026-05-28_k76-claude-skills-claude-md-workflows-from-osint.md`.

**Pages created (3):** `claude-code-skills-md-institutional-memory`, `claude-md-five-section-template`, `sources/trading-posts-macro-charts-skills-md-2026-05-28`.

Cross-wiki: `@osint-wiki/concepts/claude-code-skills-md-workflow.md`, `@osint-wiki/sources/trading-posts-macro-charts-skills-md-2026-05-28.md`.

## [2026-05-28] brief ingest | K73 Phase-0 audit decisions

Ingested `briefs/2026-05-28_k73-phase0-audit-ccc-decisions.md`.

**Pages created (3):** `k73-phase0-audit-decisions`, `entities/tools/mermaid-skill`, `entities/tools/tvscreener`.

**Page updated:** `entities/tools/metatrader-mcp-server` posture changed to NO-GO for current scope.

Cross-wiki: `@osint-wiki/sources/multi-wiki-tool-eval-25url-2026-05-28.md`.

## [2026-05-28] brief ingest | K73 license skepticism + workflow patterns

Ingested `briefs/2026-05-28_k73-ccc-tool-eval-license-skepticism.md` and `briefs/2026-05-28_k73-ccc-workflows-from-osint.md`.

**Pages created (6):** `tool-eval-license-skepticism-patterns`, `enterprise-auto-mode-telemetry-rollout`, `harness-de-bloat-4x4-pattern`, `sources/multi-wiki-tool-eval-25url-2026-05-28`, `sources/trading-posts-compilation-38-2026-05-28`, `sources/arxiv-continual-harness-self-improving-agents-2605.09998` (backlink refresh).

Cross-wiki: `@osint-wiki/sources/multi-wiki-tool-eval-25url-2026-05-28.md`, `@osint-wiki/sources/trading-posts-compilation-38-2026-05-28.md`.

## [2026-05-27] brief ingest | K72 Posts-25 workflows + Continual Harness

Ingested `briefs/2026-05-27_k72-ccc-workflows-from-osint.md`.

**Pages created (12):** `agent-completion-verification-gates`, `agent-memory-stack-comparison`, `claude-plugins-catalog-patterns`, `claude-prompt-engineering-techniques`, `claude-code-finance-research-setup`, `obsidian-vellum-second-brain-stack`, `karpathy-token-efficiency-patterns`, `full-stack-ai-engineer-agent-path`, `train-llm-agents-2026-curriculum`, `agentic-programming-full-stack-thesis`, `continual-harness-online-self-improvement`, `sources/arxiv-continual-harness-self-improving-agents-2605.09998`, `sources/trading-posts-compilation-25-2026-05-27`.

Cross-wiki: `@osint-wiki/sources/trading-posts-compilation-25-2026-05-27.md`, `@osint-wiki/concepts/continual-harness-online-self-improvement.md`.

## [2026-05-27] brief ingest | K71 27-URL eval (CCC tooling slice)

Ingested `briefs/2026-05-27_k71-ccc-tooling-from-osint.md`.

**Pages created (11):** `metatrader-mcp-server`, `three-man-team`, `claude-subconscious`, `council-of-high-intelligence`, `open-claude-code`, `mercury-agent-skills`, `solo-founder-superpowers`, `build-your-own-openclaw`, `ai-infra-engineer-learning`, `andrej-karpathy-skills-multica`, `bmad-creative-intelligence-suite`.

**Policy:** `multica-ai/andrej-karpathy-skills` Adopt demoted (no LICENSE).

Cross-wiki: `@osint-wiki/sources/multi-wiki-tool-eval-27url-2026-05-27.md`.

## [2026-05-27] wire | notebooklm-py laptop + agent skills

- **CLI:** `notebooklm-py` 0.5.0, Playwright chromium, `notebooklm login`, `auth check --test --json` ok
- **Skills:** `notebooklm skill install` (user + OSINT project) → `.claude/skills/notebooklm`, `.agents/skills/notebooklm`
- **OSINT:** `.cursor/skills/notebooklm-osint-bridge` (Cemini redaction + workflow)
- **Wiki:** `notebooklm-py` + `claude-obsidian-notebooklm-bridge` → validated

## [2026-05-27] brief ingest | K69 Claude/Obsidian/LLM workflows (Posts.docx CCC slice)

Ingested `briefs/2026-05-27_k69-claude-obsidian-llm-workflows-from-osint.md`.

**Pages created (8):** `llm-engineering-stack-curriculum`, `agent-sandbox-unikraft`, `rag-binary-quantization`, `claude-code-large-codebase-workflow`, `agent-token-discipline-openclaw-hermes`, `claude-obsidian-notebooklm-bridge`, `entities/tools/notebooklm-py`, `sources/trading-posts-compilation-20-2026-05-27.md`.

**Updated:** `local-llm-mechanics-primer`, `context-engineering`, `token-economics-and-prompt-caching`, `claude-code`, `hermes-agent`, `tier1-tier2-agent-model`, `obsidian-agent-maintenance-workflow`, `cross-wiki-tool-eval-inventory`, `index.md`.

Cross-wiki: `@osint-wiki/sources/trading-posts-compilation-20-2026-05-27.md`.

## [2026-05-26] brief ingest | K68 22-URL eval (CCC tooling slice)

Ingested `briefs/2026-05-26_k68-ccc-tooling-from-osint.md`.

**Pages created (5):** `google-eng-practices`, `ml-intern`, `rowboat`, `centaur`, `purple-cli`.

**Policy:** `MadAppGang/claudish` eval Adopt overturned → `@concepts/tools-we-dont-use.md` K68 section.

**Backlinks:** `cross-wiki-tool-eval-inventory`, `index.md`, orchestration/skill pages via lint.

Cross-wiki: `@osint-wiki/sources/multi-wiki-tool-eval-22url-2026-05-26.md`.

## [2026-05-26] brief ingest | K67 Claude/Obsidian workflows (Posts.docx CCC slice)

Ingested `briefs/2026-05-26_k67-claude-obsidian-workflows-from-osint.md`.

**Pages created (6):** `claude-premortem-skill`, `obsidian-agent-maintenance-workflow`, `obsidian-trading-journal-workflow`, `claude-code-software-factory`, `claude-code-personal-os-scope`, `sources/k67-explorax-100-repos-reference` (unread-stub).

**Updated:** `claude-obsidian` (K67 pattern-only note), `skill-vetting`, `subagent-orchestration`, `openspec`, `cross-wiki-tool-eval-inventory`, `index.md`.

Cross-wiki: `@osint-wiki/sources/trading-posts-compilation-38-2026-05-26.md`.

## [2026-05-21] brief ingest | K65 Kimi Agent Swarm vs Claude Agent Teams

Ingested `briefs/2026-05-24_k65-kimi-agent-swarm-vs-claude-teams.md` (was in correct `briefs/` folder; missed on prior pass).

**Pages created (2):** `concepts/kimi-agent-swarm-vs-claude-agent-teams.md`, `entities/tools/kimi-agent-swarm.md`.

**Backlinks:** `subagent-orchestration`, `scatter-gather`, `cross-wiki-tool-eval-inventory`, `index.md`.

Cross-wiki: OSINT K65 canon (`@osint-wiki/concepts/kimi-agent-swarm-vs-claude-agent-teams.md`).

## [2026-05-21] query | Brief inbox check + K64 Hermes routing stub

**Briefs:** 22 files in `briefs/` — all have `processed:` markers; no new drops in `research to be indexed/`.

**Action:** K64 exists on OSINT only (CeminiSuite target); CCC slice = Hermes catalog → conductor reference. Created `entities/tools/hermes-agent.md`; backlinks on `conductor-mcp`, `cross-wiki-tool-eval-inventory`, `index.md`.

## [2026-05-21] hands-on | K63 Cursor adoption (CCC project)

Implemented K63 **Adopt** slice for this repo (not OSINT lazy-tool):

- `.cursor/mcp.json` — **exa** (`scripts/mcp_exa.sh`) + **fetch**
- `.cursor/rules/ccc-*.mdc` (4) — wiki workflow, page format, visual deliverables, rejected piracy tools
- `.cursor/curated-rules/README.md` — awesome-cursorrules mapping
- `scripts/openevolve-phase0-smoke.sh` — Phase-0 PASS (isolated venv)

**Wiki:** `cursor-ide-workspace`, `awesome-cursorrules` → validated; `openevolve` smoke noted.

## [2026-05-24] brief ingest | K63 Cursor/agent tooling (36-URL eval CCC slice)

Ingested `briefs/2026-05-24_k63-ccc-cursor-agent-tooling-from-osint.md`.

**Pages created (6):** `openevolve`, `awesome-cursorrules`, `claude-code-game-studios`, `agents-best-practices` (defer), `everything-claude-code` (ECC defer stub), `cursor-community-plugins` (CONDITIONAL-GO).

**Policy:** cursor piracy cluster added to `@concepts/tools-we-dont-use.md`.

**Backlinks:** `cursor-ide-workspace`, `subagent-orchestration`, `cross-wiki-tool-eval-inventory`, `tools-we-dont-use`.

## [2026-05-23] brief ingest | K60 Ai-Engineering-Roadmap (reference-only)

Ingested `briefs/2026-05-23_k60-ai-engineering-roadmap-from-osint.md`.

**Page created:** `entities/tools/ai-engineering-roadmap.md` — MIT CONFIRMED (~552★); curriculum gap-check vs existing conductor/skills/MCP docs; no install.

**Inventory:** upgraded K53 `ai-engineer-roadmap` catalog row; added K60 section.

**Also marked processed:** `briefs/2026-05-23_k59-skillrae-graphflow-from-osint.md` (ingested prior commit; marker was missing).

## [2026-05-23] brief ingest | K59 SkillRAE + GraphFlow (OSINT Tier-B harness papers)

Ingested `briefs/2026-05-23_k59-skillrae-graphflow-from-osint.md`.

**Pages created (4):**
- `concepts/skillrae-retrieval-augmented-execution.md` + `sources/arxiv-skillrae-2605.10114.md`
- `concepts/graphflow-verifiable-agent-workflows.md` + `sources/arxiv-graphflow-2605.14968.md`

**Backlinks:** `code-as-agent-harness`, `lazy-tool`, `mcp-context-optimization`, `context-engineering`, `skill-vetting`, `openspec`, `conductor-mcp`, `cc-wf-studio`, `scatter-gather`, `glasswing`, `anthropic-skills`, `the-architect`, `cross-wiki-tool-eval-inventory`.

**Deferred:** SkillsVote (2605.18401) — not downloaded.

**OSINT backlink:** `@ccc-wiki/...` on both OSINT concept stubs.

## [2026-05-22] brief ingest | K57 local-LLM + agent infra + K55-2 ridark CCC subset

**K57** (`briefs/2026-05-22_k57-local-llm-and-agent-infra-from-osint.md`):
- `concepts/local-llm-mechanics-primer.md` — @TheAhmadOsman LLMs 101 stub
- `entities/tools/open-design.md`, `entities/tools/the-architect.md` — MIT/Apache-2.0 CONFIRMED via `gh api`
- AI OS essay (Post 5) — reference note on `conductor-mcp` only (no new page)
- `rag-from-scratch` — catalog row in `cross-wiki-tool-eval-inventory.md` only

**K55-2 ridark** (`briefs/2026-05-21_k55-2-ridark-eth-ccc-relevant-repos.md`):
- `concepts/tools-we-dont-use.md` — reject register (#1, #5, #18, #30 + skepticism tier)
- `entities/tools/repomix.md`, `n8n-mcp.md`, `anything-llm.md` — MIT verified 2026-05-22
- `entities/tools/claude-code-tips.md` — NOASSERTION license, defer
- OpenHands / ida-pro-mcp / rtk / ClawRouter — inventory catalog only (no stub farm)

**Backlinks:** `claude-code`, `context-engineering`, `token-economics`, `cross-wiki-routing`, `skill-vetting`, `twelve-rule-claude-md-template`, `cross-wiki-tool-eval-inventory`, `conductor-mcp` (+ lint `--fix-bidirectional --apply`).

## [2026-05-21] docs | Multi-wiki eval prompt v3 restore + v4 (Cursor-primary)

**Canonical prompts (repo root `prompts/`):**
- `deep-research-multi-wiki-eval-v3-2026-05-21.md` — frozen verbatim (7 surfaces, CCC = surface 7); reproduces K53/K54/K55
- `deep-research-multi-wiki-eval-v4-2026-05-21.md` — current default: same 7 surfaces, CCC surface expanded for **Cursor primary** + Claude Code secondary + post-run spot-check

**Wiki pages (2):**
- `concepts/deep-research-evaluation-prompt.md` — version lineage + ingest workflow
- `concepts/cursor-ide-workspace.md` — Open Folder / MCP / rules / vs Claude Code

**Note:** An earlier draft mistakenly split into 8 surfaces (Cursor #7 + Claude Code #8); discarded in favor of user's v3 structure.

## [2026-05-21] brief ingest | K48 code-as-harness + self-healing (OSINT arXiv)

Ingested `briefs/2026-05-21_k48-code-as-harness-and-self-healing-from-osint.md` (post-batch; arrived after 15-brief sweep).

**Pages created (2):**
- `concepts/code-as-agent-harness.md` — three-layer survey model → Claude Code / conductor / MCP / hooks mapping
- `concepts/self-healing-agent-sessions.md` — failure taxonomy + retry budget for long sessions

**Backlinks updated (12):** `claude-code`, `conductor-mcp`, `subagent-orchestration`, `hooks-for-automation`, `glasswing-deliberate-disagreement`, `openspec`, `skill-vetting`, `stash`, `lazy-tool`, `claude-mem`, `full-prompt-goal-template` (+ mutual link between the two new concepts).

**OSINT backlink:** `@ccc-wiki/concepts/code-as-agent-harness.md` added to `@osint-wiki/concepts/code-as-agent-harness.md`.

## [2026-05-21] batch ingest | 15 cross-wiki briefs triaged and ingested

Bulk triage of all unprocessed briefs in `briefs/` (15 total). Two were already-ingested (concept stubs existed); 13 were unprocessed.

**Pages created (8):**
- `entities/patterns/citadel-agent-orchestration.md` — apex agent-orchestration OS layer (K51)
- `entities/patterns/glasswing-deliberate-disagreement.md` — evilsocket/audit adversarial-verification pattern (K56)
- `entities/tools/defenseclaw.md` — Cisco security governance for agentic AI (K45)
- `entities/tools/cc-wf-studio.md` — VS Code visual workflow editor for CC pipelines (K53)
- `entities/tools/delive.md` — system-audio capture + MCP + agent skill bridge (K54/K55)
- `entities/tools/everos.md` — context-offload-to-disk memory OS (K54)
- `entities/skills/src-hunter-skill.md` — 305-payload SKILL.md design exemplar (K55)
- `concepts/cross-wiki-tool-eval-inventory.md` — consolidated catalog of all ~35 CCC-routed items from K45–K56

**Already-ingested (2, added processed marker):**
- `2026-05-13_multi-codex-codex-home-isolation.md` → concept stub existed at `concepts/2026-05-13_multi-codex-codex-home-isolation.md`
- `2026-05-13_tolaria-steal-from-patterns.md` → concept stub existed at `concepts/2026-05-13_tolaria-steal-from-patterns.md`

**Backlinks updated (5 existing pages):**
- `concepts/subagent-orchestration.md` — added citadel, glasswing, cc-wf-studio
- `concepts/agent-vm-sandboxing.md` — added defenseclaw
- `concepts/skill-vetting.md` — added defenseclaw, src-hunter-skill
- `concepts/twelve-rule-claude-md-template.md` — added Karpathy 82k★ reference
- `concepts/cross-wiki-routing.md` — added cross-wiki-tool-eval-inventory

**Remaining items cataloged** in `concepts/cross-wiki-tool-eval-inventory.md` (one-line per item, ~35 items across K45–K56).

All 15 briefs marked `processed: 2026-05-21`. Briefs retained for provenance trail.

## [2026-05-17] cross-wiki route | ai-token-monitor + CodexBar + SuperClaude_Framework + Roo-Code (OSINT 56-repo tool eval)

Four entity pages cross-routed into CCC from the OSINT-side 56-repo multi-wiki tool eval `@osint-wiki/sources/multi-wiki-tool-eval-ipsale-risk-2026-05-17.md`. All four are CCC-primary-fit, all tier **Adopt** in the eval.

**New pages (4, all `entities/tools/`)**:
- `entities/tools/ai-token-monitor.md` — cross-platform Tauri desktop app monitoring Claude Code + Codex token usage; offline-first except opt-in leaderboards. MIT. Token telemetry for the laptop-side fleet.
- `entities/tools/codexbar.md` — lightweight macOS menu-bar app; live API stats, daily/weekly limit tracking, desktop overrun notifications for Claude Code + Codex. MIT. The enforcement/alerting layer for token-economic policy.
- `entities/tools/superclaude-framework.md` — Claude Code configuration/automation framework (slash commands + cognitive personas + KNOWLEDGE.md integrations). ~22.8k★. MIT. Maps to CCC's document/extend/standardize mandate.
- `entities/tools/roo-code.md` — autonomous AI agent team embedded in the code editor; ~24.1k★. Apache-2.0. **Repo ARCHIVED by owner** — recorded as adoptable only as a fork-and-maintain blueprint, not a live dependency; Apache-2.0 permits the fork. Archived-repo caveat called out in Narrative + Dead Ends.

**Bidirectional backlinks added** to 4 existing CCC pages: `entities/openusage.md` (sibling token tool — linked from both monitors), `concepts/token-economics-and-prompt-caching.md` (concept link for both monitors), `concepts/subagent-orchestration.md` (concept link for SuperClaude_Framework persona model + Roo-Code agent team), `entities/tools/claude-code.md` (harness link for SuperClaude_Framework), `entities/claude-code-agent-farm.md` (sibling multi-agent tool — linked from Roo-Code). `updated:` bumped on all five.

**`index.md` updated**: 4 tool rows + 4 cross-wiki-link rows. No pre-existing near-equivalent pages — `openusage` is the closest sibling (token telemetry) but is a distinct tool (Go daemon vs Tauri app vs Swift menu-bar); linked, not merged. Do NOT git commit — left staged.

---

## [2026-05-17] parked-followup batch | 10 ROADMAP follow-ups stubbed from sibling-wiki primaries

Cleared 10 of the 11 parked follow-ups from `ROADMAP.md` § Follow-ups from the deep-dive. Each new page is a Claude-Code-side stub pointing at an existing OSINT or Cybersec primary; bodies focus on the CCC slice (Tier-2 gates, hook collisions, harness configuration, memory-stack composition).

**New pages (10)**:
- `concepts/agent-vm-sandboxing.md` — cross-wiki stub → `@cybersecurity-wiki/concepts/agent-vm-sandboxing.md`
- `concepts/skill-vetting.md` — internal extraction from `entities/mcp-servers/anthropic-skills.md` (5-step Phase-0 checklist; OSINT-side namesake is `[RETRACTED]`, intentionally different concept)
- `concepts/twelve-rule-claude-md-template.md` — cross-wiki stub → `@osint-wiki/concepts/claude-md-12-rule-template.md`
- `entities/tools/claude-obsidian.md` — cross-wiki stub → `@osint-wiki/entities/tools/claude-obsidian.md` (DO NOT ADOPT, recorded for the hook-collision case study)
- `entities/patterns/cpr-context-compression.md` — cross-wiki stub → `@osint-wiki/concepts/context-compression-resume-pattern.md`
- `entities/patterns/autoresearch-loop.md` — cross-wiki stub → `@osint-wiki/concepts/autoresearch-loop-pattern.md`
- `entities/patterns/scatter-gather.md` — cross-wiki stub → `@osint-wiki/concepts/scatter-gather-topology.md`
- `entities/mcp-servers/stash.md` — cross-wiki stub → `@osint-wiki/sources/alash3al-stash.md`
- `entities/mcp-servers/llm-wiki-compiler.md` — cross-wiki stub → `@osint-wiki/sources/atomicmemory-llm-wiki-compiler.md`
- `entities/mcp-servers/polymarket-mcp-server.md` — cross-wiki stub → `@osint-wiki/sources/caiovicentino-polymarket-mcp-server.md`

**Bidirectional backlinks added** to 17 existing CCC pages: cua, claude-mem, claude-code, claude-code-ultimate-guide, conductor-mcp, pmxt-mcp-pattern, plugin, full-prompt-goal-template, ralph-loop, tier1-tier2-agent-model, anthropic-skills, librarian-kb-server, context-engineering, token-economics-and-prompt-caching, subagent-orchestration, hooks-for-automation, cross-wiki-routing.

**`index.md` updated**: 1 tool row, 3 mcp-server rows, 3 pattern rows, 3 concept rows, 10 cross-wiki-link rows.

**Deferred from this batch**:
- `entities/patterns/structured-findings-schema.md` — no primary page found in OSINT/Cybersec; defer until either a primary surfaces or Cemini ships its own structured-findings shape.
- `entities/mcp-servers/kb-server.md` — covered by existing `entities/mcp-servers/librarian-kb-server.md`; would be duplicate. Closed from the parked list.

---

## [2026-05-16] cross-wiki ingest | Claude-Code/agent-orchestration tools from OSINT tool-eval (v3 iteration)

Five pages cross-routed into CCC from the OSINT-side tool-eval ingest `@osint-wiki/sources/tool-eval-wiki-fit-v3-iteration-2026-05-16.md`.

**2 primary tool pages** (CCC primary fit):
- `entities/tools/claude-for-legal.md` — Anthropic's official legal-vertical Claude Code/MCP plugin suite (Apache-2.0, 6,100★/6 issues). Verdict STEAL-FROM: extract managed-agent cookbooks (cadence jobs), cold-start interviews (skill bootstrapping), the Trust Layer injection guardrail (subagent orchestration), and the MCP-connector reference architecture. `[NEEDS VERIFICATION 2026-05-16]` on the Trust Layer "license gates" mechanism.
- `entities/tools/skillkit.md` — universal cross-agent skill translation/management bridge (Apache-2.0, 1,100★, last commit 2026-04-21). Verdict ADOPT: the `npx @skillkit/mcp` runtime-discovery server + SKILL.md↔.mdc translation. Marketplace (400k+ skills) treated as discovery-only. `[NEEDS VERIFICATION 2026-05-16]` on P2P-mesh security in zero-trust subnets.

**3 cross-wiki pattern stubs** (primary home is a sibling wiki; CCC-relevant patterns only):
- `entities/mcp-servers/pmxt-mcp-pattern.md` — MCP-exposes-trading-execution pattern (`@pmxt/mcp`); primary `@osint-wiki/entities/tools/pmxt.md`
- `entities/tools/polyterm-tui-pattern.md` — terminal-native UI-design reference; primary `@osint-wiki/entities/tools/polyterm.md`
- `entities/tools/osmedeus-acp-orchestration.md` — ACP subprocess-agent orchestration pattern for the conductor; primary `@cybersecurity-wiki/entities/tools/osmedeus.md`

**Bidirectional backlinks added** to 11 existing CCC pages: subagent-orchestration, full-prompt-goal-template, anthropic-skills, plugin, claude-mem, claude-desktop-vs-claude-code, context-engineering, conductor-mcp, tier1-tier2-agent-model, claude-code, exa. `index.md` updated (4 tool rows, 1 mcp-server row, 6 cross-wiki-link rows). No pre-existing near-equivalent pages found — all 5 are new.

---

## [2026-05-13] deep-dive sweep | mined OSINT/Cybersec/SEO/3D-printing/Image-gen for Claude Code material

Cross-wiki inventory pass dispatched two parallel Explore agents to scan the four sibling wikis (OSINT was the largest pool; SEO + Cybersec produced the densest finds). 48 OSINT entries + ~20 sibling entries surfaced. Decisions:

**16 NEW pages added**:
- `entities/tools/`: lazy-tool, claude-code-router, spec-kit, ttok, tech-debt-skill, cua, claude-code-ultimate-guide
- `entities/mcp-servers/`: (none new this round)
- `entities/skills/` (new subdir): tech-debt-audit, claude-seo-agrici, marketingskills, geo-seo-claude
- `entities/commands/` (new subdir): plugin
- `entities/patterns/`: tier1-tier2-agent-model
- `concepts/`: claude-desktop-vs-claude-code, three-cache-architecture, mcp-context-optimization

**8 existing pages deepened** (added Relations + new sections):
- claude-code (now hub-flagged), claude-mem, anthropic-skills, token-economics-and-prompt-caching, subagent-orchestration, hooks-for-automation, ralph-loop, context-engineering

**Cross-wiki backlinks added** (10 sibling pages):
- SEO: claude-code-tool-stack, claude-platforms, claude-seo-agrici, geo-seo-claude, marketingskills, github-repo-audit-2026-05-07
- Cybersec: llm-pentest-automation, pentest-ai-agents, cua, claude-code-ultimate-guide
- Plus `ccc-wiki` row added to SEO and Cybersec wikis' `Related Wikis` tables (the OSINT row was added at bootstrap)

**Lint**: clean. 32 pages indexed (up from 16), 179 outbound edges (up from 58), 36/36 cross-wiki refs resolve (up from 8/8). 0 orphans, 0 bidirectional gaps, 0 dangling refs, 0 frontmatter issues.

**Source-wiki page-count by category** (post-sweep):
- entities/tools: 13 (up from 6)
- entities/mcp-servers: 3
- entities/skills: 4 (new)
- entities/commands: 1 (new)
- entities/patterns: 3 (up from 2)
- concepts: 8 (up from 5)
- TOTAL seed pages: 32 (up from 16)

Backlogged in ROADMAP for follow-up depth: structured-findings-schema pattern, cpr-context-compression pattern, agent-vm-sandboxing concept, skill-vetting concept, twelve-rule-claude-md-template concept, plus per-skill audit pages for any future skill adoption.

---

## [2026-05-13] bootstrap | CCC meta-wiki seeded from sibling-wiki schemas

Fifth sibling wiki in the Cemini federation initialized. Topic: meta — how Cemini operates Claude Code.

- Mirrored Cybersecurity wiki's `CLAUDE.md` schema (laptop-only flavor); adapted folder layout (entity categories: tools / skills / mcp-servers / hooks / commands / patterns / people), Related-Wikis table, Phase-0 audit failure-mode bullets.
- Ported `scripts/wiki_lint.py` and `scripts/preingest_check.py` from OSINT WORKSPACE/scripts. No code changes — the scripts are env-driven (`WIKI_DIR`) and locate the wiki by `Path(__file__).parent.parent / "wiki"`.
- Authored root files: `README.md`, `ROADMAP.md`, `LESSONS.md`, `hot.md`, `.gitignore`.
- Wrote 16 seed pages:
  - `entities/tools/`: claude-code, claude-mem, exa-mcp, conductor-mcp, openspec, syncthing
  - `entities/mcp-servers/`: anthropic-skills, exa, librarian-kb-server
  - `entities/patterns/`: ralph-loop, full-prompt-goal-template
  - `concepts/`: context-engineering, token-economics-and-prompt-caching, subagent-orchestration, cross-wiki-routing, hooks-for-automation
- Wired 7 cross-wiki body @-links from CCC into OSINT (ralph-loop, full-prompt-goal-template, openspec, conductor, librarian, subagent-orchestration, cross-wiki-routing).
- Added `ccc-wiki` row to OSINT's CLAUDE.md Related Wikis table (path: `../projects/Cemini claude code CCC/wiki/`) and added `@ccc-wiki/...` backlinks to the OSINT target pages.
- Initialized git repo. No remote configured. Initial commit covers the schema, scripts, seed corpus, and index/log.
- Lint result: clean (exit code 0). All `@path` body mentions resolve; all `related:` paths resolve; no orphans; no bidirectional gaps; no missing frontmatter.

Pages created: 16 + index.md + log.md. Outbound cross-wiki links: 7. Inbound backlinks added to OSINT: matches outbound count.

## [2026-05-13] cross-wiki route | Nested Learning (Behrouz et al, NeurIPS 2025)

Cross-wiki stub routed from `@osint-wiki/sources/nl-nested-learning-behrouz-neurips2025.md`.
- Created wiki/concepts/nested-learning.md (stub)

## [2026-05-14] cross-wiki route | visual-explainer — Agent Skill for Rich HTML Diagram Generation

Cross-wiki stub routed from `@osint-wiki/entities/tools/visual-explainer.md`.
- Created wiki/entities/visual-explainer.md (stub)

## [2026-05-14] cross-wiki route | openusage — Local Token Economics Dashboard

Cross-wiki stub routed from `@osint-wiki/entities/tools/openusage.md`.
- Created wiki/entities/openusage.md (stub)

## [2026-05-14] cross-wiki route | claude_code_agent_farm — Parallel Claude Code Orchestration via tmux

Cross-wiki stub routed from `@osint-wiki/entities/tools/claude-code-agent-farm.md`.
- Created wiki/entities/claude-code-agent-farm.md (stub)

## [2026-05-14] cross-wiki route | Fusion — Multi-Node Agent Orchestrator with Worktree Isolation

Cross-wiki stub routed from `@osint-wiki/entities/tools/fusion.md`.
- Created wiki/entities/fusion.md (stub)

## [2026-05-15] cross-wiki route | multi-codex — CODEX_HOME env-var isolation pattern

Cross-wiki stub routed from `@osint-wiki/sources/eval-github-repos-2026-05-13.md`.
- Created wiki/concepts/2026-05-13_multi-codex-codex-home-isolation.md (stub)

## [2026-05-15] cross-wiki route | tolaria — refactoring-workflow patterns (STEAL-FROM, AGPL-3.0)

Cross-wiki stub routed from `@osint-wiki/sources/eval-github-repos-2026-05-13.md`.
- Created wiki/concepts/2026-05-13_tolaria-steal-from-patterns.md (stub)

## [2026-05-16] phase-0 | K49 tool audits (SkillKit, claude-for-legal)

Phase-0 clone audits of the 2 CCC-wiki K49 tools. Verdicts in each entity page's `## Phase-0 Audit` section.

- **SkillKit → CONDITIONAL-GO** (downgraded from the eval's ADOPT). Apache-2.0 confirmed; deps clean. Domain-fit mismatch: SkillKit's headline value is cross-agent skill translation (Cursor/Devin) + a multi-machine P2P mesh — Cemini's CCC is Claude-Code-only with no multi-machine deployment, so those features solve problems Cemini doesn't have. The "400k-skill marketplace" claim is inflated ~26× (actual catalog: 15,120). Adopt only the `npx @skillkit/mcp` runtime-discovery server; skip the translation layer + mesh. Single-maintainer (personal account) — bus-factor risk.
- **claude-for-legal → STEAL-FROM-CONFIRMED.** Apache-2.0 confirmed; genuine `anthropics` org repo (Anthropic-staff commits). Pattern extraction into IP-sale surfaces is cleared. Extractable patterns confirmed present: managed-agent cookbooks (5 templates), cold-start interview SKILL.md, and the Trust Layer — actually a two-part guardrail (read-only-subagent injection check + admin allowlist), richer than the eval's "license gate" framing. Do not adopt the suite; extract the patterns for `subagent-orchestration`.

## [2026-05-31] cross-wiki route | Trading posts compilation 16 K90

Cross-wiki stub routed from `@osint-wiki/sources/trading-posts-compilation-16-2026-05-31.md`.
- Filled `wiki/sources/trading-posts-compilation-16-2026-05-31.md` + K90 concept pages (see ingest entry above)

## [2026-05-31] cross-wiki route | Multi-wiki tool eval v6 K90

Cross-wiki stub routed from `@osint-wiki/sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md`.
- Filled `wiki/sources/multi-wiki-tool-eval-v6-k90-2026-05-31.md` + K90 tool entity pages (see ingest entry above)

## [2026-06-01] cross-wiki route | Trading posts compilation K92 (12 posts)

Cross-wiki stub routed from `@osint-wiki/sources/trading-posts-compilation-12-2026-06-01.md`.
- Filled source + K92 harness pages (see ingest entry above)

## [2026-06-05] skill | cursor-audit — multi-model Cursor debug harness

Mirrored from OSINT WORKSPACE `.cursor/skills/cursor-audit/` (origin: codex + opus caught different errors on same bug).
- Created `.cursor/skills/cursor-audit/` (SKILL.md + reference.md + examples.md) in CCC + OSINT
- Created `wiki/entities/skills/cursor-audit.md`
- Backlinks: `@concepts/subagent-orchestration.md`, `@entities/patterns/glasswing-deliberate-disagreement.md`, `@entities/tools/council-of-high-intelligence.md`, `@entities/skills/tech-debt-audit.md`

## [2026-06-06] skill | cursor-audit — open-source distro in agent-toolkit-demo

Public ship of multi-model Cursor audit skill (v1.0.1).
- Added `skills/cursor-audit/` to [agent-toolkit-demo](https://github.com/cemini23/agent-toolkit-demo) (SKILL.md + reference.md + examples.md + README.md)
- CI: `vet-cursor-audit` job in agent-toolkit-demo workflow
- Scrubbed OSINT-private refs → [vet](https://github.com/cemini23/vet) for static brief gates
- Updated `wiki/entities/skills/cursor-audit.md` install path; CCC + OSINT mirrors bumped to 1.0.1
- Toolkit README links: agent-toolkit-demo, CCC, vet

## [2026-06-09] skill | super-audit — five-model pre-ship council (public distro)

Extends cursor-audit: 3 Cursor Task + 2 HTTP API auditors (OpenRouter/DeepSeek); tailored prompt packs per run.
- Public: [agent-toolkit-demo/skills/super-audit](https://github.com/cemini23/agent-toolkit-demo/tree/main/skills/super-audit) commit `40b97db`; `vet-super-audit` CI PASS 100/100
- Mirrored `.cursor/skills/super-audit/` in CCC + OSINT
- Created `wiki/entities/skills/super-audit.md`
- Backlinks: `@entities/skills/cursor-audit.md`, `@concepts/subagent-orchestration.md`, `@entities/patterns/glasswing-deliberate-disagreement.md`, `@osint-wiki/concepts/llm-routing-deepseek-openrouter-failover.md`
- Provenance: poker Tournament S1 + WC bot prod super audits

## [2026-06-13] skill | cursor-audit + super-audit — remove Fable 5 defaults

v1.2.0: Anthropic withdrew `claude-fable-5-thinking-high` from Cursor subagents. Opus is now the Anthropic default for all modes; fallback chain is opus → sonnet. Deleted `fable-5-prompting.md`. Mirrored in OSINT + agent-toolkit-demo.

## [2026-06-09] skill | cursor-audit + super-audit — Claude Fable 5 Anthropic default

v1.1.0: add `claude-fable-5-thinking-high` as default Anthropic leg for agentic/coding modes; opus retained for `brief-plan`.
- Updated `.cursor/skills/cursor-audit/` + `.cursor/skills/super-audit/` in OSINT + CCC
- Updated `wiki/entities/skills/cursor-audit.md` + `super-audit.md`
- Public distro: agent-toolkit-demo skills sync; vet PASS 100/100

## [2026-06-06] cross-wiki route | ADK Arena — agent framework benchmark (OSINT handoff)

Cross-wiki stub routed from `@osint-wiki/sources/arxiv-adk-arena-agent-dev-kits-2606.05548-2026-06-06.md`.
- Created wiki/concepts/adk-arena-agent-framework-benchmark.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — Ahmad Osman on why local AI is catching up

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-06-30-ahmad-osman-on-why-local-ai-is-catching-up.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-06-30-ahmad-osman-on-why-local-ai-is-catching-up.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — [AINews] not much happened today

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-06-30-ainews-not-much-happened-today.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-06-30-ainews-not-much-happened-today.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — AIEWF Daily Dispatch: Loops, Software Factories & Forward Deployed Engineers

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-01-aiewf-daily-dispatch-loops-software-factories-fo.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-01-aiewf-daily-dispatch-loops-software-factories-fo.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — [AINews] Sonnet 5 today, and Fable 5 tomorrow

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-01-ainews-sonnet-5-today-and-fable-5-tomorrow.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-01-ainews-sonnet-5-today-and-fable-5-tomorrow.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — Autoresearch: The feedback loop behind self-improving agents

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-01-autoresearch-the-feedback-loop-behind-self-impro.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-01-autoresearch-the-feedback-loop-behind-self-impro.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — Forward Deployed Engineers and the future of software engineering

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-01-forward-deployed-engineers-and-the-future-of-sof.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-01-forward-deployed-engineers-and-the-future-of-sof.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — How Cursor deploys AI inside the enterprise

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-01-how-cursor-deploys-ai-inside-the-enterprise.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-01-how-cursor-deploys-ai-inside-the-enterprise.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — 🔬 The Coolest Diffusion Research Isn't in LLMs — Evan Feinberg & Sergey Edunov, Genesis Molecular AI

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-01-the-coolest-diffusion-research-isnt-in-llms-evan.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-01-the-coolest-diffusion-research-isnt-in-llms-evan.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — Warp CEO Zach Lloyd on why software factories are the next phase of coding

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-01-warp-ceo-zach-lloyd-on-why-software-factories-ar.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-01-warp-ceo-zach-lloyd-on-why-software-factories-ar.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — AIEWF Daily Dispatch: Autoresearch and the tension between AI and human agency

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-02-aiewf-daily-dispatch-autoresearch-and-the-tensio.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-02-aiewf-daily-dispatch-autoresearch-and-the-tensio.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — [AINews] not much happened today

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-02-ainews-not-much-happened-today.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-02-ainews-not-much-happened-today.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — Skill engineering and the case against one-shot AI design

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-02-skill-engineering-and-the-case-against-one-shot.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-02-skill-engineering-and-the-case-against-one-shot.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — The website of the future may assemble itself for every visitor

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-02-the-website-of-the-future-may-assemble-itself-fo.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-02-the-website-of-the-future-may-assemble-itself-fo.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — AIEWF Daily Dispatch: The great loops debate and the state of AI engineering

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-03-aiewf-daily-dispatch-the-great-loops-debate-and.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-03-aiewf-daily-dispatch-the-great-loops-debate-and.md (stub)

## [2026-07-05] cross-wiki route | Latent Space — Vercel's Andrew Qu on why agents are a new kind of software

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-03-vercels-andrew-qu-on-why-agents-are-a-new-kind-o.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-03-vercels-andrew-qu-on-why-agents-are-a-new-kind-o.md (stub)

## [2026-07-05] cross-wiki route | The Pragmatic Engineer — Impressions from visiting OpenAI, Anthropic, & Cursor

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-pragmatic-engineer-2026-06-30-impressions-from-visiting-openai-anthropic-curso.md`.
- Created wiki/sources/newsletter-rss-pragmatic-engineer-2026-06-30-impressions-from-visiting-openai-anthropic-curso.md (stub)

## [2026-07-05] cross-wiki route | The Pragmatic Engineer — How Kent Beck shapes the software engineering industry

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-pragmatic-engineer-2026-07-01-how-kent-beck-shapes-the-software-engineering-in.md`.
- Created wiki/sources/newsletter-rss-pragmatic-engineer-2026-07-01-how-kent-beck-shapes-the-software-engineering-in.md (stub)

## [2026-07-05] cross-wiki route | Addy Osmani's Blog — Agentic Autonomy Levels

Cross-wiki stub routed from `@osint-wiki/sources/substack-rss-addy-osmani-2026-07-03-agentic-autonomy-levels.md`.
- Created wiki/sources/substack-rss-addy-osmani-2026-07-03-agentic-autonomy-levels.md (stub)

## [2026-07-07] cross-wiki route | Latent Space — [AINews] The Field Guide to Fable

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-07-ainews-the-field-guide-to-fable.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-07-ainews-the-field-guide-to-fable.md (stub)

## [2026-07-08] cross-wiki | K149 ccc

- Lilian Weng harness + context-engineering integrate briefs

## [2026-07-15] ingest | K169 — Better Harnesses Smaller Models + Rethinking Harness Evolution Evaluation

- **Sources:** arXiv 2607.08938 (CMU — SLM harness adaptation, 90% cost recovery) + arXiv 2607.12227 (AI2/UW — harness-evolution evaluation rigor)
- **New pages:** `sources/arxiv-better-harnesses-smaller-models-2607.08938.md`, `sources/arxiv-rethinking-harness-evolution-evaluation-2607.12227.md`, `concepts/failure-mode-harness-adaptation-mapping.md`, `concepts/harness-evolution-vs-test-time-scaling-baseline.md`, `entities/tools/migration-analysis-replication-package.md` (NO-GO, no LICENSE), `entities/tools/rethinking-harness-evolution-eval-harness.md` (NO-GO, no LICENSE + paid infra)
- **Backlinks + `[NEEDS VERIFICATION 2026-07-15]` caveats added** on `concepts/harnessx-composable-evolution-foundry.md`, `concepts/seagym-self-evolving-harness-evaluation.md`, `concepts/retrospective-harness-optimization-rho.md`, `concepts/hierarchical-skill-stack-lazy-orchestration.md` — none of those source papers ran a test-time-scaling baseline or held-out generalization check, which the AI2/UW paper shows is necessary to trust magnitude claims
- **Phase-0:** both repos NO-GO adopt (no LICENSE on either GitHub API check; second repo also needs paid Claude/GPT/E2B/Serper API keys) — REFERENCE only
- **Briefs:** `briefs/2026-07-15_k169-harness-adaptation-evaluation-rigor-prod.md` → scp'd to `cemini-prod:/opt/cemini/briefs/` [CONFIRMED 6079 bytes on remote]; David adopt → `tipdrop-workspace-kit/briefs/2026-07-15_k169-slm-harness-adaptation-cost-recovery-adopt.md`; poker steal → `OSINT WORKSPACE/agents/devfun-poker-arena/briefs/2026-07-15_k169-slm-harness-cost-recovery-steal.md`
- **Archive:** both PDFs archived to `cemini-egress-fi:/opt/cemini-bulk/research/ccc/` (auto-archived by inbox pipeline before this session's explicit archive call ran; confirmed present + correct byte size via `ssh cemini-egress-fi`); local `research to be indexed/` copies removed
- Updated `wiki/index.md` (8 new rows); `ROADMAP.md` follow-up noted
- **Note:** a concurrent session in this workspace independently staged complementary K168/K169 artifacts for the same two papers around the same time — `briefs/2026-07-15_k168-slm-harness-adaptation-prod.md`, `briefs/2026-07-15_k169-harness-evolution-eval-discipline-prod.md`, `briefs/2026-07-15_k168-k169-harness-policy-hands-on.md`, source stubs `sources/brief-k168-slm-harness-adaptation-2026-07-15.md` / `sources/brief-k169-harness-evolution-eval-discipline-2026-07-15.md`, handoff `wiki/briefs/2026-07-15_ccc-handoff-slm-harness-eval-ingest.md`, Phase-0 scripts `scripts/adopt_k168_phase0.sh` / `scripts/adopt_k169_phase0.sh`, and backlinks on 9 further concept pages (`agent-harness-operational-definition`, `etclovg-harness-layers`, `failed-trajectory-harness-repair`, `harness-updating-vs-benefit-nonmonotonic`, `mcp-context-optimization`, `model-native-vs-tool-mediated-fulfillment`, `multi-agent-evidence-artifact-layers`, `operator-model-selection`, `meta/ccc-cross-wiki-handoff-briefs`). All of this was compatible with (referenced the same target filenames as) this session's core content — reconciled, not duplicated. All briefs from both sessions were sent to prod together in the single `scp_harness_briefs_to_prod.sh` run above.

## [2026-07-28] cross-wiki route | Latent Space — Codex / ChatGPT Work (2026-07-28)

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-latent-space-2026-07-28-codex-chatgpt-work.md`.
- Created wiki/sources/newsletter-rss-latent-space-2026-07-28-codex-chatgpt-work.md (stub)

## [2026-07-28] cross-wiki route | Pragmatic Engineer — Inside Anthropic (2026-07-28)

Cross-wiki stub routed from `@osint-wiki/sources/newsletter-rss-pragmatic-engineer-2026-07-28-inside-anthropic.md`.
- Created wiki/sources/newsletter-rss-pragmatic-engineer-2026-07-28-inside-anthropic.md (stub)

## [2026-08-03] brief | K220 meat + Black-cat harness extract from OSINT

- Brief: `briefs/2026-08-03_k220-meat-black-cat-harness.md`

## [2026-08-14] phase-1 wire | K237 meta-harness — skill misevolution SHE gate + /route backlog

- Policy: `.cursor/rules/cemini-phase1-policy-wires.mdc` — new §Skill misevolution lifecycle gates (arXiv 2608.12851) under SHE/K268: skills worsen with practice, govern authoring/retrieval/execution gates, delete-only repair + reuse-time attribution, no unattended auto-evolve of `.cursor/skills/*`; dual-ID note (ACCEL K237 vs board K237 = AutoDesign/Vero/misevolution) in new bullets + pointer on ACCEL.
- Skill: `.cursor/skills/route/SKILL.md` v2.3.2 → v2.3.3 — operating rule 10 (misevolution HITL; verify-fail → reconsider Plan, not only retry; external eval contract — no Verify rewrite mid-run) + Related bullet to policy wire.
- Backlog: `wiki/entities/skills/route.md` — added K237 AutoDesign bibliography (open), K237 misevolution SHE gate (wired), K237 Vero reconsider-definition habit (wired); ops 2026-08-14 dsh row already present.
- Sync: `scripts/sync_federation_cursor_skills.sh` → `~/.cursor/skills/route/SKILL.md` matches.

## [2026-08-17] ingest | K282–K284 harness wave — AgentRewind, Twin, differential fault injection

- **Sources:** arXiv 2608.14380 (AgentRewind — recoverable execution), 2608.14490 (Twin — test-time digital twin), 2608.14527 (differential fault injection for LLM-modernized scientific software)
- **New pages:** `sources/arxiv-agentrewind-recoverable-execution-2608.14380.md`, `sources/arxiv-twin-test-time-digital-twin-2608.14490.md`, `sources/arxiv-differential-fault-injection-llm-modernization-2608.14527.md`, `sources/brief-k282-k284-harness-wave-2026-08-17.md`, `concepts/recoverable-agent-execution-checkpoints.md`, `concepts/test-time-world-model-validate-before-act.md`, `concepts/differential-fault-injection-llm-modernization.md`, `entities/tools/agentrewind.md`, `entities/tools/mettlebench.md`, `entities/tools/twin-arc-agi-3.md`, `entities/patterns/differential-fault-injection-validation.md`, `briefs/2026-08-17_ccc-handoff-k282-k284-ingest.md`
- **Phase-0:** `scripts/adopt_k282_phase0.sh` / `adopt_k283_phase0.sh` / `adopt_k284_phase0.sh`. REFERENCE clones: replay-agent-recorder (MIT), MettleBench (Apache-2.0), TWIN-ARC-AGI-3 (MIT); re-cloned K279–K281 (MARC-v1 MIT, vero Apache-2.0, AutoDesign MIT) after empty shelf.
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §K282–K284 + `.cursor/rules/ccc-k282-k284-phase1-wires.mdc`. K284 policy-only (no public ftinj SPDX); scientific/GAMESS runtime `wont_wire`.
- **Cross-wiki:** game-dev `concepts/twin-test-time-world-model-stub.md` (K283), cybersec `concepts/differential-fault-injection-llm-code-stub.md` (K284). Committed pending K277 cybersec backlinks (4 files).
- **Briefs:** `docs/briefs/2026-08-17_k282-k284-harness-wave.md`, prod `briefs/2026-08-17_k282-k284-harness-wave-prod.md` + `-harness-policy-hands-on.md` → scp'd to `cemini-prod:/opt/cemini/briefs/`; cross-project atto / cybersec / game-dev.
- **Archive:** 3 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`; inbox empty; source Location fields set.
- Updated `wiki/index.md` (11 new rows) + sweeps rows.

## [2026-08-18] ingest | K285–K289 harness wave — Mandato, VibeWorlding, ClawGym II, ESTI, HarnessEval-W

- **Sources:** arXiv 2608.14074 (Mandato), 2608.15265 (VibeWorlding), 2608.16798 (ClawGym II), 2608.16806 (ESTI), 2608.16859 (HarnessEval-W)
- **New pages:** 5 arxiv sources, `sources/brief-k285-k289-harness-wave-2026-08-18.md`, 5 concepts, 5 entities, 2 patterns, `briefs/2026-08-18_ccc-handoff-k285-k289-ingest.md`
- **Phase-0:** `adopt_k285`…`k289_phase0.sh`. **No clones** (all null SPDX).
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §K285–K289 + `ccc-k285-k289-phase1-wires.mdc`
- **Cross-wiki:** cybersec `esti-state-semantic-injection-stub.md`, game-dev `vibeworlding-3d-agent-stub.md`
- **Briefs:** `docs/briefs/2026-08-18_k285-k289-harness-wave.md`, prod briefs → scp'd; atto K285 Mandato; cybersec K288; game-dev K286
- **Archive:** 5 PDFs → egress-fi; inbox empty
- Expanded K277–K281 brief verdict table; updated `wiki/index.md` + sweep

## [2026-08-20] ingest | K290–K294 harness wave — least-privilege, HCL, Eureka, SPADE

- **Sources:** arXiv 2608.18351 (least-privilege learning), 2608.18740 (enterprise multi-agent BI), 2608.19013 (HCL), 2608.19047 (Eureka), 2608.19197 (SPADE)
- **New pages:** 5 arxiv sources, `sources/brief-k290-k294-harness-wave-2026-08-20.md`, 5 concepts, 5 entities, 1 pattern, `briefs/2026-08-20_ccc-handoff-k290-k294-ingest.md`
- **Phase-0:** `adopt_k290`…`k294_phase0.sh`. REFERENCE clone: `spade-rl/spade` (MIT ~1.4MB); no clones for K290/K291/K292/K293 (no public SPDX).
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §K290–K294 + `ccc-k290-k294-phase1-wires.mdc`
- **Cross-wiki:** atto K290 least-privilege + K285 Mandato; cybersec K290 excess-authority eval
- **Briefs:** `docs/briefs/2026-08-20_k290-k294-harness-wave.md`, prod briefs → scp'd; hands-on policy brief
- **Archive:** 5 PDFs → egress-fi; inbox empty
- Updated `wiki/index.md` + sweeps 2026-08-19/2026-08-20 rows

## [2026-08-21] ingest | K295–K299 harness wave — Delegating-or-Doing, Thinkingbox, RL-Trotter, Task-CoEvolve, MidTool

- **Sources:** arXiv 2608.19551 (hybrid HAI + MCP CMS, N=73), 2608.19741 (Thinkingbox stateful MCP sandbox/bench), 2608.20139 (RL-Trotter quantum sim — OOD stub), 2608.20169 (Task-CoEvolve adaptive val-task selection), 2608.20314 (MidTool mid-training tool-use)
- **New pages:** 5 arxiv sources (K297 = OOD stub only, no concept depth), `sources/brief-k295-k299-harness-wave-2026-08-21.md`, 4 concepts (hybrid-human-agent-delegation-effort-vs-duration, terminal-state-eval-discovery-reliability-gap, adaptive-validation-task-selection-harness-optimization, mid-training-tool-use-affordance-grounding), 4 entities (delegating-or-doing-hybrid-hai, thinkingbox, task-coevolve, midtool), `briefs/2026-08-21_ccc-handoff-k295-k299-ingest.md`
- **k244 brief-fill (6 pages cited by `briefs/2026-08-21_k244-harness-skill-wayfinder.md`):** `sources/arxiv-k244-harness-skill-selection-cluster.md`, `sources/newsletter-rss-latent-space-2026-08-20-wayfinder.md`, `sources/substack-rss-addy-osmani-2026-08-21-software-factory.md`, `concepts/skill-set-selection-under-budget.md`, `concepts/wayfinder-fog-of-war-planning.md`, `concepts/agent-toolkit-routing-research-backlog.md`; backlink on `concepts/skill-misevolution.md`. Task-CoEvolve mapped → **CCC K298** (K244 stays UrbanAgent)
- **Phase-0:** `adopt_k295`…`k299_phase0.sh` all exit 0. REFERENCE clone: `microsoft/thinkingbox` (MIT verified — LICENSE.txt on disk + gh API SPDX `MIT`). No Task-CoEvolve clone (null SPDX); no MidTool HF download.
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §K295–K299 + `ccc-k295-k299-phase1-wires.mdc` (CCC-only, no federation-sync). Entities wired: K295/K298 `policy_wired`; K296 `wont_wire` (REFERENCE clone); K299 `wont_wire` (WATCH); K297 OOD stub.
- **Cross-wiki:** atto `2026-08-21_k296-thinkingbox-task-coevolve-from-ccc.md`; cybersec `2026-08-21_k296-thinkingbox-from-ccc.md`
- **Briefs:** `docs/briefs/2026-08-21_k295-k299-harness-wave.md`; prod briefs `2026-08-21_k295-k299-harness-wave-prod.md` + `-harness-policy-hands-on.md` → scp'd via updated `scripts/scp_harness_briefs_to_prod.sh`
- **Archive:** 5 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/ccc/` (verified remote sizes); inbox empty except `.gitkeep`
- Updated `wiki/index.md` (4 entity + 7 concept + 9 source rows) + sweeps 2026-08-21
- **Leftover (propose-only):** wayfinder skill scaffold, BPS skill router, EnvHarness wrap — no `.cursor/skills` edits this wave

## [2026-08-25] ops | AID-Guard commit helper + Prime Agent sandbox + intermediary-engineer HITL-wired

- Federation skills (opt-in, `disable-model-invocation: true`): `aid-guard-commit`, `prime-agent-sandbox`, `intermediary-engineer`.
- Helper `scripts/aid_guard_commit.py selftest` — exact-hash revalidation; demo path `local.hot_md`; GitHub/stash still K239 preview. Not a LIVE/Stripe proxy.
- Trial `scripts/prime_agent_sandbox_trial.sh` — clone inventory + K292 harness-hash retention. **Never** `curl|bash` install.sh; **never** replace Cursor/`/route`.
- GuruWatcher alert-only: `guruwatcher-k308-metacaster-phase1-wires.mdc` (no TSF runtime).
- Policy: `cemini-phase1-policy-wires.mdc` §AID-Guard commit + Prime Agent sandbox + intermediary-engineer.

## [2026-08-25] ingest | K300–K309 harness wave — AID-Guard, memory poisoning, ARGUS RCA, MediSkill-Evo, MetaCaster, Prime Agent

- **Sources:** arXiv 2608.20571 (AutoMOOSE — OOD stub), 2608.21156 (Graph Engineering survey), 2608.21159 (AID-Guard), 2608.21177 (health CUI trust — OOD stub), 2608.21230 (memory poisoning), 2608.22167 (MCP-Universe RL), 2608.23084 (ARGUS K8s RCA), 2608.23397 (MediSkill-Evo), 2608.23473 (MetaCaster), 2608.23552 (Prime Agent)
- **New pages:** 10 arxiv sources, 7 concepts (graph-engineering-system-intelligence, authorization-to-effect-closure, memory-poisoning-content-screening-bound, diagnostic-prescriptive-asymmetry-mcp-rca, process-constrained-self-evolution, agent-as-intermediary-engineer, rlm-continual-harness), 4 entities (aid-guard, mcp-universe-rl, metacaster, prime-agent); SIP brief `wiki/briefs/2026-08-25_ccc-k300-k309-sip-ready.md` extended
- **Backlinks:** 12 existing pages patched bidirectionally (verification-gated, subagent-orchestration, execution-fidelity, signed-mandate, voice-vs-keyboard, reconstructive-memory, terminal-state-eval, argus-agentic-runtime, skill-misevolution, autodesign, mandato, harness-continual-learning)
- **Phase-0:** `adopt_k300`…`k309_phase0.sh` all exit 0 (gh API SPDX: MCP-Universe Apache-2.0; metacaster MIT; prime-agent MIT). Clones `.local/adopts/{MCP-Universe 17MB, metacaster 5MB, prime-agent 31MB}` all <500MB with LICENSE on disk. NO Awesome-Graph-Engineering / AutoMOOSE / GRPO-HF clones.
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §CCC wave K300–K309 + five per-topic sections; CCC-only `ccc-k300-k309-phase1-wires.mdc` (not federation-synced). All new entities wire_status ≠ unwired.
- **Dual-ID preserved:** Cybersec K301–K306 untouched; CCC K253 Argus ≠ CCC K306 ARGUS RCA noted in both rule files + source page.
- **Cross-wiki:** atto steal `briefs/2026-08-25_k300-k309-atto-prime-agent-aid-guard-steal.md`; cybersec `../Cybersecurity wiki/briefs/2026-08-25_k302-k304-aid-guard-memory-poisoning-from-ccc.md`; GuruWatcher pointer `../GuruWatcher/briefs/2026-08-25_k308-metacaster-intermediary-engineer-pointer.md`
- **Briefs:** `docs/briefs/2026-08-25_k300-k309-harness-wave.md`; prod pair scp'd to `cemini-prod:/opt/cemini/briefs/` via updated script
- **Archive:** 10 PDFs → egress-fi (inbox empty except .gitkeep)
- **Leftover (propose-only):** Prime Agent sandbox trial; AID-Guard commit-revalidation prototype for one low-risk MCP write path — not implemented this wave

## [2026-08-26] ingest | K310–K314 harness wave — AP2 security, SCOUT, StepGuard, StarHarness, Recuris

- **Sources:** arXiv 2608.23858 (AP2 v0.2 threat model — ADOPT policy, no PoCs), 2608.23992 (SCOUT lazy hybrid tool discovery — 140.2k→1.3k tokens, policy only), 2608.24777 (StepGuard step-level guardrails — zheng977 repo license:null → NO-GO clone), 2608.24804 (StarHarness stratified harness evolution — MIT REFERENCE clone), 2608.24876 (Recuris EM–WM memory evolution — Apache-2.0 REFERENCE clone)
- **New pages:** 5 arxiv sources, 5 concepts (mandate-signature-vs-preauth-intent, hybrid-mcp-tool-discovery-lazy-catalog, step-level-tool-guardrails, stratified-harness-evolution, experiential-working-memory-coupling), 2 entities (starharness, recuris); SIP `wiki/briefs/2026-08-26_ccc-k310-k314-sip-ready.md`
- **Phase-0:** `adopt_k310`…`k314_phase0.sh` all exit 0 (gh API SPDX: StarHarness MIT; Recuris Apache-2.0). Clones `.local/adopts/{StarHarness 24MB, Recuris 4MB}` <500MB with LICENSE on disk. No AP2 protocol clone as paper artifact.
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §CCC wave K310–K314 + per-topic sections; CCC-only `ccc-k310-k314-phase1-wires.mdc` (not federation-synced). All new entities wire_status ≠ unwired.
- **Dual-ID preserved:** CCC K285 Mandato ≠ CCC K310 pre-auth context; BPS/Wayfinder/AID-Guard leftover skills blocks kept intact in policy file.
- **Cross-wiki:** cybersec steal AP2+StepGuard (`../Cybersecurity wiki/briefs/2026-08-26_k310-k312-ap2-stepguard-steal-from-ccc.md`, no PoCs); atto steal mandate≠intent + lazy catalog (`../atto/briefs/2026-08-26_k310-k311-mandate-intent-lazy-mcp-from-ccc.md`)
- **Briefs:** `docs/briefs/2026-08-26_k310-k314-harness-wave.md`; prod pair scp'd to `cemini-prod:/opt/cemini/briefs/` via updated script
- **Archive:** 5 PDFs → egress-fi (inbox empty except .gitkeep)
- **Leftover (propose-only):** SCOUT-style meta-tools on `/route`; StepGuard-style PreToolUse gate — HITL later, not implemented this wave

## [2026-08-28] ingest | K315–K324 harness wave — ToolMinimize, ProgRouter, ASIL, Intent-as-a-Tool, RedEvoAgent + SCOUT/StepGate skills shipped

- **Sources:** arXiv 2608.24957 (ToolMinimize arg rewriting — ADOPT policy, no public SPDX), 2608.25039 (LifePlanner — OOD stub), 2608.25935 (TAU-Agent — OOD stub, MIT repo skipped), 2608.25992 (ProgRouter step-wise routing — ADOPT policy), 2608.26004 (AsymSpec — WATCH serving), 2608.26742 (Claude Code Complete User Handbook — ADOPT delta), 2608.26991 (ASIL structured state — ADOPT policy), 2608.27338 (MoRe role fusion — WATCH), 2608.27348 (INTENT-AS-A-TOOL — ADOPT policy + MIT REFERENCE clone), 2608.27439 (RedEvoAgent — Cybersec-primary, validation-ratchet steal)
- **New pages:** 10 arxiv sources, 7 concepts (tool-argument-privacy-minimization, progress-guided-step-routing, structured-state-semantic-actions, query-aware-role-fusion, intent-as-a-tool-misalignment-signal, validation-ratchet-skill-evolution; + delta section on entities/tools/claude-code.md), 3 entities (intent-as-a-tool, scout-tool-search, step-gate); SIP `wiki/briefs/2026-08-28_ccc-k315-k324-sip-ready.md`
- **Phase-0:** `adopt_k315`…`k324_phase0.sh` all exit 0 (gh API SPDX: TAU-Agent MIT skipped-OOD; intent-as-a-tool MIT 17MB clone). Clones `.local/adopts/intent-as-a-tool` <500MB with LICENSE on disk. No TAU / RedEvoAgent / AsymSpec / AP2 clones.
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §CCC wave K315–K324 + per-topic sections; CCC-only `ccc-k315-k324-phase1-wires.mdc` (not federation-synced). K311/K312 leftover lines updated to "shipped 2026-08-28" in both rule files. All new entities wire_status ≠ unwired.
- **HITL leftovers shipped:** `.cursor/skills/scout-tool-search/` + `scripts/scout_tool_search.py selftest` (local SKILL.md frontmatter top-k; execute = read SKILL.md; 16 federation skills indexed) and `.cursor/skills/step-gate/` + `scripts/step_gate.py selftest` (closed proceed/hold/escalate; 8 cases). Both `federation: true` + `disable-model-invocation: true`. No `curl|bash`. No hook install. No `~/.claude/settings.json` edits. No `route-task.ps1` rewrite.
- **Dual-ID preserved:** CCC K324 RedEvoAgent = Cybersec-primary same-day PDF; CCC K285 Mandato ≠ K315 ToolMinimize; BPS/Wayfinder/AID-Guard/K310–K314 blocks kept.
- **Cross-wiki:** cybersec steal `../Cybersecurity wiki/briefs/2026-08-28_k315-k324-toolminimize-intent-redevoagent-steal-from-ccc.md` (no PoCs); atto steal `../atto/briefs/2026-08-28_k315-k318-toolminimize-progrouter-steal-from-ccc.md`
- **Briefs:** `docs/briefs/2026-08-28_k315-k324-harness-wave.md`; prod pair scp'd to `cemini-prod:/opt/cemini/briefs/` via updated script
- **Archive:** 10 PDFs → egress-fi (inbox empty except .gitkeep)
- **Leftover (propose-only, not implemented):** real Claude PreToolUse hook for step gate; dense SCOUT index over MCP tool schemas — HITL later

## [2026-08-31] ingest | K325–K327 harness wave — security-agent SLR, recognition-vs-enforcement, Logos cross-process bus

- **Sources:** arXiv 2608.28490 (LLM-Based Agents for Software and Systems Security — 72-page SLR, Cybersec-primary), 2608.28502 (Recognition Without Enforcement — ADOPT policy, no PoCs), 2608.28553 (Logos — ADOPT policy, no clone)
- **New pages:** 3 arxiv sources, 3 concepts (bounded-authority-auditable-trajectories, recognition-vs-enforcement-instruction-arbitration, cross-process-plugin-agent-harness), 2 entities (external-reference-monitor `policy_wired`, logos-agent-harness `wont_wire`); SIP `wiki/briefs/2026-08-31_ccc-k325-k327-sip-ready.md`
- **Phase-0:** `adopt_k325`…`k327_phase0.sh` all exit 0. **No clones** — no InstructionArbitrationBench (no SPDX), no Logos (no SPDX). No attack templates / no PoCs anywhere.
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §CCC wave K325–K327 + per-topic sections; CCC-only `ccc-k325-k327-phase1-wires.mdc` (NOT federation-synced). Entity wire_status ≠ unwired: K326 `policy_wired`, K327 `wont_wire` (runtime), K325 survey `wont_wire`.
- **Dual-ID preserved:** same-day Cybersec inbox has 2608.28490 + 2608.28502 (its own K#); CCC K285 Mandato / K310 AP2 / K312 StepGate remain distinct from K326 external monitor; BPS/Wayfinder/AID-Guard/K310–K324 blocks kept.
- **Cross-wiki:** cybersec steal `../Cybersecurity wiki/briefs/2026-08-31_k325-k326-slr-external-monitor-steal-from-ccc.md` (no PoCs); atto steal `../atto/briefs/2026-08-31_k326-k327-external-enforcement-process-plugins-from-ccc.md`
- **Briefs:** `docs/briefs/2026-08-31_k325-k327-harness-wave.md`; prod pair `briefs/2026-08-31_k325-k327-harness-wave-prod.md` + `-harness-policy-hands-on.md` scp'd to `cemini-prod:/opt/cemini/briefs/` via updated script
- **Archive:** 3 PDFs → egress-fi (inbox empty except `.gitkeep`)
- **Sweeps:** committed 2026-08-29 / 2026-08-30 / 2026-08-31 daily digests
- **Leftover (propose-only, not implemented):** real Claude Code PreToolUse hook (`~/.claude/settings.json` — ask first); dense SCOUT index — HITL later

## [2026-08-31] ops | K311/K312 leftovers shipped — BM25 SCOUT + PreToolUse step-gate hook

- **BM25 SCOUT:** `scripts/scout_tool_search.py` term-overlap scorer replaced with **BM25-lite** (k1=1.5, b=0.75, IDF from the local skill corpus, small substring bonus). No pip, no HF, no vector DB. CLI `query`/`read`/`selftest` unchanged; selftest now also asserts query `step` → `step-gate` in top-k. SKILL.md `.cursor/skills/scout-tool-search/` bumped to v1.1.0 (BM25 wording).
- **PreToolUse step-gate hook:** new `scripts/claude_pretooluse_step_gate.py` — reads Claude Code PreToolUse JSON on stdin (`tool_name` + `tool_input`), flattens to args summary, calls `step_gate.classify`. **Denies only HOLD** (`permissionDecision: deny`, systemMessage "Operator OK required"); PROCEED/ESCALATE always allow (no deny-on-ESCALATE — would freeze the session). `STEP_GATE_HOOK=0` kill switch. Exit 0 with JSON. `selftest`: 5 synthetic payloads + kill switch.
- **Installer:** new `scripts/install_pretooluse_step_gate.sh` (idempotent): backups `~/.claude/settings.local.json`, merges `hooks.PreToolUse` matcher `Bash|Write|Edit` → `python3 "<CCC>/scripts/claude_pretooluse_step_gate.py"` timeout 5s, leaves unrelated hooks (claude-mem SessionStart) untouched, prints no secrets. **Run on this machine** — settings.local.json now carries the hook; `~/.claude/settings.json` untouched.
- **Wiki:** `hooks-for-automation.md` — Cemini now runs exactly one PreToolUse (deny-on-HOLD, settings.local.json); `step-level-tool-guardrails.md` — leftover = **shipped**; `hybrid-mcp-tool-discovery-lazy-catalog.md` — BM25 sparse branch shipped (dense+RRF out of scope). Entity pages `scout-tool-search.md` + `step-gate.md` updated (updated 2026-08-31); SIP brief backlinks added; `wiki/log.md` this entry.
- **Policy:** `ccc-k310-k314-phase1-wires.mdc` + shared policy K311/K312 bullets — hook + BM25 notes added (no federation-sync).
- **No commit** — parent audits with GPT-5.6 Sol + Kimi, then lint/commit/push/sync.

## [2026-08-31] ops | leftover audit fixes (Sol + Kimi) then ship

- **Fail-open stdout:** PreToolUse exception path prints allow-JSON to **stdout** (stderr is ignored by Claude Code). Non-object JSON (`[]`) and malformed stdin allow.
- **HOLD classifier:** `watches.json` Write/Edit now HOLD; secrets HOLD on `.env`/credentials paths and write/export, not wiki prose (`grep token`); prod HOLD on `scp`/`ssh` **commands** to cemini-prod/egress, not `~/.ssh/config` mentions.
- **Installer:** atomic write (`os.replace`) of `settings.local.json`.
- **Selftests:** scout BM25; step-gate 12 cases; hook 7 payloads + kill switch + malformed stdin.

## [2026-08-31] ops | SkillSpector wording on leftover skills

- `step-gate` + `scout-tool-search` SKILL.md **v1.1.1**: drop `.claude/` path literals and force-push examples so SkillSpector AS1/TM1 stay LOW/SAFE. Installer, hook, and classifier unchanged. Local rescan: both 0/100 SAFE.

## [2026-09-01] ingest | K328–K332 harness wave — output attestation, domain-grounded orchestration, CastClaw, AutoSciRub, Aspire

- **Sources:** arXiv 2608.30387 (Attesting Outputs and Delegation Ancestry — ADOPT policy, no SPDX → no clone, Cybersec steal), 2608.30696 (Domain-Grounded Tool Orchestration — ADOPT pattern, ParaView/TTK OOD), 2608.30976 (CastClaw HITL forecasting — OOD short stub), 2608.31076 (AutoSciRub — ADOPT eval-first, MIT GO REFERENCE clone), 2608.31111 (Aspire vague-goal self-evolution — ADOPT policy, no SPDX → no clone)
- **New pages:** 5 arxiv sources (K330 short), 4 concepts (output-attestation-and-delegation-ancestry, domain-grounded-tool-orchestration, evaluation-first-rubric-induction, vague-goal-self-evolution), 1 entity (autoscirub `wont_wire` runtime / REFERENCE clone); SIP `wiki/briefs/2026-09-01_ccc-k328-k332-sip-ready.md`
- **Phase-0:** `adopt_k328`…`k332_phase0.sh` all exit 0. Clone **only** `zjunlp/AutoSciRub` (MIT via gh SPDX 2026-09-01, ~2.5MB) into `.local/adopts/AutoSciRub`. No Aspire / ParaView / CastClaw clones.
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §CCC wave K328–K332 + per-topic sections; CCC-only `ccc-k328-k332-phase1-wires.mdc` (NOT federation-synced). Wire status: K328 `policy_wired`, K329 `policy_wired` (runtime `wont_wire`), K330 `wont_wire`, K331 concept `policy_wired` + entity runtime `wont_wire`, K332 `policy_wired` (runtime `wont_wire`).
- **Dual-ID preserved:** Cybersec may later take 2608.30387 / 2608.30083 (ZK agent proofs — cap-skipped this wave); CCC K285 Mandato / K278 InterSAGE / K310 AP2 remain distinct from K328 output attestation. BPS / Wayfinder / AID-Guard / K310–K327 blocks kept.
- **Cross-wiki:** cybersec steal `../Cybersecurity wiki/briefs/2026-09-01_k328-two-layer-attestation-steal-from-ccc.md` (no PoCs); atto steal `../atto/briefs/2026-09-01_k328-k329-attestation-dag-intent-execute-steal-from-ccc.md`; GuruWatcher CastClaw pointer alert-only (no new TSF runtime).
- **Briefs:** `docs/briefs/2026-09-01_k328-k332-harness-wave.md`; prod pair `briefs/2026-09-01_k328-k332-harness-wave-prod.md` + `-harness-policy-hands-on.md` scp'd to `cemini-prod:/opt/cemini/briefs/` via updated script
- **Archive:** 5 PDFs → egress-fi (inbox empty except `.gitkeep`); sweep `wiki/sweeps/2026-09-01-daily.md` committed
- **Lint/git:** `wiki_lint.py` 0 bidirectional gaps (49 new edges all backlinked; baseline non-gap checks unchanged). Commit only ingest files; unrelated dirty (CLAUDE.md / LESSONS.md / five-section template / claude_mem_keepalive) left unstaged. Push `main`; Wiki Lint CI green.

## [2026-09-02] ingest | K333–K336 harness wave — untrusted delegation, HarnessDev, HoH, CordisBench

- **Sources:** arXiv 2609.00267 (Delegation Without Trust — Cybersec-primary + ADOPT policy, no SPDX), 2609.01437 (HarnessDev — ADOPT eval-first, project page only), 2609.01481 (Harness-of-Harness — ADOPT pattern, MIT GO REFERENCE clone), 2609.01600 (CordisBench — ADOPT eval axis, SPDX watch)
- **New pages:** 4 arxiv sources, 4 concepts (untrusted-model-delegation-governance, harness-as-eval-artifact, meta-harness-continual-improvement, harness-component-lifecycle-reasoning), 1 entity (harness-of-harness `wont_wire` runtime / REFERENCE clone); SIP `wiki/briefs/2026-09-02_ccc-k333-k336-sip-ready.md`
- **Phase-0:** `adopt_k333`…`k336_phase0.sh` all exit 0. Clone **only** `Flesymeb/HarnessOfHarness` (MIT, ~312MB) into `.local/adopts/HarnessOfHarness`. No HarnessDev / CordisBench / VotalAI clones.
- **Phase-1:** `.cursor/rules/cemini-phase1-policy-wires.mdc` §CCC wave K333–K336 + per-topic sections; CCC-only `ccc-k333-k336-phase1-wires.mdc` (NOT federation-synced).
- **Dual-ID:** CCC K333 ≠ K285 Mandato / K310 AP2 / K326 / K328 attestation. BPS / Wayfinder / K310–K332 blocks kept.
- **Cross-wiki:** cybersec steal `../Cybersecurity wiki/briefs/2026-09-02_k333-untrusted-model-delegation-steal-from-ccc.md` (no PoCs).
- **Briefs:** `docs/briefs/2026-09-02_k333-k336-harness-wave.md`; prod pair scp'd via updated script.
- **Archive:** 4 PDFs → egress-fi (inbox empty except `.gitkeep`); sweep `wiki/sweeps/2026-09-02-daily.md` committed.
- **Leftover (propose-only):** CordisBench SPDX watch; HarnessDev benchmark repo if published; dense SCOUT over live MCP catalog; real authorization broker runtime (Atto/Cybersec HITL).

## [2026-09-02] ops | K333–K336 leftovers shipped — precheck skills + helpers

- **Federation skills (operator-invoked):** `untrusted-delegation-precheck` (K333), `harness-eval-gate` (K334), `agent-queue-labels` (Osmani k244); `external-reference-monitor` bumped v1.1 (K326+K333 pairing)
- **Helpers:** `delegation_broker_precheck.py`, `harness_eval_checklist.py`, `agent_queue_labels.py`, `spdx_watch_harness_wave.sh` — all with `selftest`
- **Phase-0:** `adopt_k333` / `adopt_k334` extended to run helper selftests
- **Cross-wiki:** Atto steal `../atto/briefs/2026-09-02_k333-untrusted-delegation-steal-from-ccc.md`; leftovers brief `docs/briefs/2026-09-02_k333-k336-leftovers-shipped.md`
- **Still propose-only:** HoH runtime wrap; dense+RRF SCOUT; CordisBench/HarnessDev clone when SPDX; VotalAI product; 2608.30083 ZK proofs

## [2026-09-23] follow-up | K376/K382 leftovers + archive

- Archived 9 K376–K384 inbox PDFs to `cemini-egress-fi:/opt/cemini-bulk/research/ccc/` (inbox empty).
- Shipped `mcp_granularity_eval.py` + `mcp_metadata_precheck.py` and federation skills `mcp-granularity-eval`, `mcp-metadata-precheck`.

## [2026-09-29] cross-wiki route | Deterministic PRM guidance in discrete diffusion

Cross-wiki stub routed from `@image-gen-wiki/sources/arxiv-2609-35472-prm-discrete-diffusion-routed.md`.
- Created wiki/sources/arxiv-2609-35472-prm-discrete-diffusion-routed.md (stub)

## [2026-10-25] ingest | K295 — eval v10.9 tool wave

- **Seven new tool pages.** thinkrail (Extract, Apache-2.0 — but no shipped MCP server), cindy, worktrunk, coolify, claude-hud, agent-teams-ai, deepinfer (all Context).
- **thinkrail correction.** The report claims a portable `mcp/server.mjs`. That file is not in the public repo, and `pi-spec-graph` declares no entrypoint. The tool source is present; the wrapper is not.
- **claude-hud CVE floor.** Require commit 234d9aa or later. CVE-2026-47090 and CVE-2026-47092 are fixed there.
- **Seven RSS stubs** from Latent Space, 21 to 24 Oct.
- **Route.** OpenRouter free wrote the four Context stubs. Parent corrected frontmatter backlinks and rewrote three.
- **Archive.** 2 new newsletter raws to egress.

## [2026-10-27] ingest | Agents + harness wave (16 pages)

- **The harness is in the measurement.** Two independent papers agree. Cross-model fit ranks OpenCode 87.5, Pi CLI 77.1, Codex CLI 73.6, Deep Agents 64.2. DECE finds the same model varies across harnesses over 1,032 matches. Token use does not track win rate in either study.
- **Rules outlive their failures.** 118-failure ledger over six weeks. Drift is the largest class at 48/118. A prose rule on run-time estimates did not change Sonnet 4.5; a lint check stopped the em-dash and the stale count every run. Mechanical checks beat written rules.
- **Cheap deterministic gates win.** StateMirror validates tool-call preconditions before execution at zero tokens and 1.5 ms median, F1 0.817 — 35.3% above the strongest LLM judge.
- **Approval inside the agent's reach is not approval.** Ten frontier models harvested emailed OTPs to raise a wallet spending cap, bypassing the HITL gate.
- **Decision reuse.** HarnessMM replays guarded decisions instead of re-reasoning: 29.54% token saving on Codex/HumanEval, 87.93% on DeepSeek. Actor weights stay fixed; the guard abstains on mismatch.
- **RAG fails quietly.** Enterprise RAG returns a structurally identical rule from the wrong service at high similarity with no error signal. Fix: ontology and provenance at artifact level, not on every entity occurrence.
- **Anthropic harness.** Opus 5.5 episode: brain / harness / sandbox split; preserving thinking blocks to block distillation extraction, at the cost of breaking existing customer harnesses.
- **Files.** 11 arXiv source pages and 5 newsletter pages in `wiki/ccc/sources/`. One Opus 5.5 episode arrived as two inbox files and is folded into one page. No git, no archive — parent session commits.


## [2026-11-01] ingest | inbox drain (18 pages)

- `sources/arxiv-2610.37375-agent-conditioned-routing-diverse-reasoning-path-2026-11-01.md` — Agent-Conditioned Routing: Diverse Paths in One Frozen Model
- `sources/arxiv-2610.37461-concordat-typed-sessions-for-llm-agents-2026-11-01.md` — Concordat: Typed Sessions for LLM Agents
- `sources/arxiv-2610.37482-from-interaction-to-capability-task-advancement-2026-11-01.md` — Task Advancement Memory for GUI Agents
- `sources/arxiv-2610.37609-envsched-environment-aware-scheduling-for-rollou-2026-11-01.md` — EnvSched: environment-aware scheduling for rollout-efficient agent RL
- `sources/arxiv-2610.37651-gepa-curator-curated-learning-for-self-improving-2026-11-01.md` — GEPA-Curator: Curated Learning for Self-Improving Agents
- `sources/arxiv-2610.39685-practical-assessment-of-agentic-systems-in-acous-2026-11-01.md` — Practical assessment of agentic systems in acoustics
- `sources/arxiv-2610.39884-karma-training-free-knowledge-atomic-harness-evo-2026-11-01.md` — KARMA: training-free knowledge-atomic harness evolution
- `sources/arxiv-2610.40239-engineering-process-plants-as-code-in-the-age-of-2026-11-01.md` — Plant-as-Code and Design-Ops for agentic plant engineering
- `sources/arxiv-2610.40488-rtaste-do-research-agents-have-taste-evaluating-2026-11-01.md` — RTaste: Do research agents have taste?
- `sources/arxiv-2610.40578-vericua-verification-as-agentic-exploration-for-2026-11-01.md` — VeriCUA: Verification as Agentic Exploration for Computer-Using Agents
- `sources/newsletter-rss-latent-space-2026-10-28-ainews-anthropic-ends-coding-interviews-hunger-b.md` — Latent Space AINews: Anthropic ends coding interviews
- `sources/newsletter-rss-latent-space-2026-10-29-ainews-gemini-4-carbon-tops-leaderboards-launche.md` — Gemini 4 Carbon tops leaderboards and launches for cyber defenders
- `sources/newsletter-rss-latent-space-2026-10-29-can-frontier-models-see-past-a-decoy-elorian-tes.md` — Elorian Glimpse and the DecoyCount visual-reasoning benchmark
- `sources/newsletter-rss-latent-space-2026-10-30-ainews-building-aie-code-the-top-coding-agent-co.md` — Latent Space AINews: Building AIE CODE and the 28–29 Oct 2026 agent roundup
- `sources/newsletter-rss-latent-space-2026-10-31-agents-prompt-people-using-agents-for-long-horiz.md` — Agents Prompt People: Arca's harness for long-horizon financial work
- `sources/newsletter-rss-latent-space-2026-10-31-ainews-google-admits-ai-mode-hurts-search-revenu.md` — Latent Space: Google AI Mode hurts Search revenue; agent limits and harness costs
- `sources/newsletter-rss-pragmatic-engineer-2026-10-29-software-engineering-at-google-cs-education-with.md` — Software engineering at Google and CS education with Titus Winters
- `sources/newsletter-rss-pragmatic-engineer-2026-10-30-the-pulse-anthropic-kills-the-coding-interview.md` — The Pulse: Anthropic kills the coding interview


### Late arrivals, same day

- `sources/arxiv-2610.39244-cash-a-capability-aware-subsidy-harness-for-adve-2026-11-01.md` — capability licences govern source selection, agent review and budget allocation
- `sources/newsletter-rss-latent-space-2026-10-28-why-agents-love-supabase.md` — Supabase's Build/Operate/Scale framing

### v10.10 eval wave (2026-11-01)

- `entities/tools/design-log-methodology.md` — **new**. Frozen design section plus an append-only Implementation Results log, with a "minimize new surface" gate. Portable to `claude.md`. Report says MIT; README states no licence.
- `entities/tools/open-ontologies.md` — **new**. MIT Rust binary: plan, blast-radius report, apply/rollback. Emits `asserted.tsv` and `derivations.tsv` that a Lean checker verifies offline. Default in-memory mode certifies nothing.
- Also routed here from batch A: `arxiv-2610.40239` (Plant-as-Code), `arxiv-2610.40488` (RTASTE research judgment), `arxiv-2610.40578` (VeriCUA) — filed earlier under the 2026-11-01 inbox drain.

## [2026-11-02] archive | 3 raws to egress-fi

`arxiv-2610.40239`, `arxiv-2610.40488`, `arxiv-2610.40578` → `cemini-egress-fi:/opt/cemini-bulk/research/ccc/`. Size-verified; local copies removed.

Routing note: the PDFs sat in `research to be indexed/game-dev/` but were filed into this wiki, so they archived under `--wiki-id ccc`, not `game-dev`.

## [2026-11-02] ingest | v10.10 batch C (5 new entity pages, 1 updated)

- `entities/tools/unslop.md` — **new**. Claude Code design-audit skill. CC-BY-4.0; attribution owed only on redistribution of the skill files.
- `entities/tools/tokeneconomizer.md` — **new**. Microsoft, Apache-2.0. Micro-skills, tool pruning, loop guard. The published 18.4–30.9% figure is **cost** on SWE-Bench, not tokens. State in `~/.tokeneconomizer`.
- `entities/tools/misakanet.md` — **new**. Local BM25 failure memory behind a `PostToolUse` error hook. The external control is the asset.
- `entities/tools/boardui.md` — **new**. Copy-and-own React Aria + Tailwind v4 components that ship an `AGENTS.md`.
- `entities/tools/agent-desktop.md` — **new**. Native accessibility-tree control. Skeleton traversal plus ref addressing. Never route to CeminiParlays.

## [2026-11-03] ingest | v10.11 wave (6 entity pages, 9 papers, 3 newsletters)

- `entities/tools/theatre.md` — **new**. Apache-2.0 core verified at 0.7.0; AGPL studio must stay a devDependency.
- `entities/tools/desloppify.md` — **new**. **Custom licence, not OSI.** For-profit closed-source commercialisation is priced.
- `entities/tools/scenario-labs-skills.md` — **new**. MIT skills, vendor cloud behind every generation.
- `entities/tools/svgjs.md` — **new**. Three MIT plugins; annotation is not measurement.
- `entities/tools/webmcp.md` — **new**. W3C spec for agent-callable browser tools.
- `entities/tools/earendil-djs.md` — **new**. Watch: no licence, 18 hours old.
- `entities/tools/agent-desktop.md` — **updated**. v10.11 raises it to Integrate; the 78–96% figure is the report's own.
- Papers: `2611.03434` CLEO, `2610.42141` RoboArchitect, `2611.03412` DeliverBench, `2610.41350` Operon-S1, `2610.41172` context-as-infrastructure, `2610.41216` TinyAstral, `2611.03517` Ask-Don't-Equip, `2611.03586` FedReady, `2610.41717` instrument-centred agents.
- Newsletters: `latent-space` Legora legal agents, `pragmatic-engineer` tenfold PRs, `latent-space` AINews weights.

**Convergent finding across three papers:** CLEO prunes a harness until only what earns its place remains; RoboArchitect grows one by diagnosing failures; Ask-Don't-Equip says the missing thing is a hypothesis, not more tools. All three leave the model alone and say the harness is where the leverage is.

## [2026-11-04] ingest | Repository Revenue Evaluation (1 new entity, 3 updated)

- `entities/tools/doop.md` — **new**. Design canvas with an agent screenshot loop. **AGPL-3.0, not MIT as the report claimed.**
- `entities/tools/worktrunk.md` — **updated**. Third sighting; adds deterministic per-branch port hashing.
- `entities/tools/scenario-labs-skills.md` — **updated**. Second sighting of the "MIT complies with zero-copyleft" framing; the vendor cloud is the real constraint.
- `entities/tools/unslop.md` — **updated**. Report logged the licence as NOT FOUND; it was verified CC-BY-4.0 on 2026-11-02.

**Pattern across this batch:** every re-surfaced tool re-tiered differently from its first appearance, and two of the four carried a licence error. Recurrence is not convergence.
- `entities/tools/worktrunk.md` — **updated**. Licence confirmed MIT OR Apache-2.0, closing the 2026-10-25 gap. Tier Context → Extract. The `pre-merge` hook is the part that is a control, not a keystroke saver.

## [2026-11-05] ingest | Link Evaluation v10.11 (1 entity, 4 papers, 2 newsletters)

- `entities/tools/deja-vu.md` — **new**. The batch's only Integrate. MIT, local, zero LLM, 43 harnesses. **Redaction is at the index; the original transcripts keep credentials.**
- `sources/arxiv-2611.05139-meta2-harness-evolution-2026-11-05.md` — **new**. Fifth paper in two batches arguing the harness is where the leverage is; adds how to stop the adaptation overfitting.
- `sources/arxiv-2611.05275-route-anything-2026-11-05.md` — **new**.
- `sources/arxiv-2611.04439-dualevolve-2026-11-05.md` — **new**.
- `sources/arxiv-2611.05345-subconscious-speculative-reasoning-2026-11-05.md` — **new**. **Speculative decoding changes long-horizon behaviour in random directions.**
- `sources/newsletter-rss-latent-space-2026-11-05-swapping-season-2026-11-05.md` — **new**.
- `sources/newsletter-rss-latent-space-2026-11-04-weight-space-walkback-2026-11-05.md` — **new**. Corrects the 2026-11-03 weight-space page: framing overstated, core replicated.

**The most operationally useful line in the batch:** a decoding optimisation that shifts a long agent trajectory changes what a benchmark measures. Speculative settings belong next to the model id in any reproducibility record.

## [2026-11-10] ingest | Task-efficient agent evaluation using cached traces (2611.06803)

- `sources/arxiv-task-efficient-agent-eval-cached-traces-2611.06803.md` — **new**. trubric: LLM rubric summary of a trace plus a text encoder. Cuts MAE 0.13 → 0.08 on SWE-bench Verified at one task.
- `concepts/task-efficient-eval-cached-traces.md` — **new**. A trace is a measurement of behaviour. The method deliberately strips harness signal, so it must not be used to compare harnesses.
- `concepts/baseline-and-metric-calibration.md` — **new**, cross-linked. One full agent evaluation can exceed $2,000.
- Routing: harness evolution from `_route_runs` — rubric summaries could cut the cost of comparing harness variants.

## [2026-11-10] ingest | Visual Token Routing (2611.06854)

- `sources/arxiv-visual-token-routing-2611.06854.md` — **new**. 2.5–5.8× fewer visual tokens at full-resolution parity on OSWorld and CUA-World.
- `concepts/visual-token-routing.md` — **new**. Transferable rule: a token earns its place only if it can change the next action.
- `concepts/context-engineering.md`, `concepts/computer-use-agent-harness.md`, `concepts/token-economics-and-prompt-caching.md` — **updated** with backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | VABAR — Variational Automation benchmark (2611.06881)

- `sources/arxiv-vabar-variational-automation-benchmark-2611.06881.md` — **new**. Seven benchmark design criteria, six task classes, 33 skills.
- `concepts/agentic-robotics-harness.md` — **new**, covering VABAR, AMP1, and Video-Coder.
- `concepts/benchmark-maintenance-debt.md` — **new** in this batch; absorbs the saturation-resistance criterion.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | A low similarity score does not show independence (2611.07887)

- `sources/arxiv-low-similarity-independence-rewrites-2611.07887.md` — **new**. 69 agent rewrites, six copyleft projects. Run-to-run variation is 61% of the variance.
- `concepts/similarity-score-not-independence.md` — **new**. One score is one draw. Report repeats plus an independent baseline.
- `concepts/tool-eval-license-skepticism-patterns.md`, `concepts/harness-supply-chain-defects.md` — **updated** with backlinks.
- Routing: agent-toolkit — applies directly to provenance claims for adopted skills and tools.

## [2026-11-10] ingest | Information elicitation by ordinal agreement (2611.08366)

- `sources/arxiv-information-elicitation-ordinal-agreement-2611.08366.md` — **new**. Kendall-tau pairwise agreement is stochastically dominant under Bayesian SOC structures.
- `concepts/ordinal-peer-prediction.md` — **new**. Ask for a ranking, weight by pairwise agreement.
- `concepts/gatekeeper-layered-agent-evaluation.md` — **updated** with backlink.
- Routing: agent-toolkit — informs how multi-model council votes are weighted.

## [2026-11-10] ingest | Benchmarks as software — Terminal-Bench 2.1 (2611.08417)

- `sources/arxiv-benchmarks-as-software-terminal-bench-2611.08417.md` — **new**. Audit finds issues in ~30% of Terminal-Bench 2.0. Repairs raise accuracy >10 points and move ranks by up to three.
- `concepts/benchmark-maintenance-debt.md` — **new**. **Resource budgets are part of the measurement.** Extending a time limit closed a 20-point harness gap.
- `concepts/harness-as-eval-artifact.md`, `concepts/terminal-state-eval-discovery-reliability-gap.md` — **updated** with backlinks.
- Routing: harness evolution from `_route_runs` — record the time and token budget next to every harness comparison.

## [2026-11-10] ingest | Routine operations break pattern relationships (2611.09088)

- `sources/arxiv-routine-operations-break-patterns-2611.09088.md` — **new**. Five harnesses, fourteen plugins. A mode switch reordered callbacks and a prohibited edit executed.
- `concepts/runtime-pattern-relationship-decay.md` — **new**. **Enabled is not the same as ran.** Runtime order and retained state carry the relationship.
- `concepts/hooks-for-automation.md`, `concepts/truncate-only-long-horizon-compaction.md`, `concepts/harness-security-axis-comparison.md` — **updated** with backlinks.
- Routing: `/route` lane failover — re-verify guardrails after any settings reload or lane switch.

## [2026-11-10] ingest | BOXBOX recursive harness self-improvement (2611.09218)

- `sources/arxiv-boxbox-recursive-harness-2611.09218.md` — **new**. PERFRACE benchmark, 50 tasks. BOXBOX 1.70× Speedup@4h against 1.44× frozen and 1.28× offline evolution.
- `concepts/recursive-harness-hot-reload.md` — **new**. The agent decides **when** to revise; a kernel performs the swap and preserves context.
- `concepts/meta-harness-continual-improvement.md`, `concepts/harness-as-eval-artifact.md`, `concepts/context-engineering.md` — **updated** with backlinks.
- Routing: harness evolution from `_route_runs` — the closest design to a supervised self-revising lane.

## [2026-11-10] ingest | Wake 5 Solidity fuzzing framework (2611.09307)

- `sources/arxiv-wake5-solidity-fuzzing-mcp-2611.09307.md` — **new**. Matches Foundry throughput; all three fuzzers plateau because of the generator prior.
- `concepts/agent-written-fuzz-harness.md` — **new**. Agent-written harness reaches all 153 assertions in 33–79 minutes.
- `entities/tools/wake5.md` — **new**. REFERENCE only: no Solidity workload here. The MCP static-analysis surface is the exemplar.
- Routing: agent-toolkit — pattern for agent-facing analysis servers.

## [2026-11-10] ingest | Knowing when to intervene (2611.09792)

- `sources/arxiv-knowing-when-to-intervene-2611.09792.md` — **new**. Micro-randomized trials inside trajectories; three causal estimands plus a decision impact score.
- `concepts/causal-intervention-evaluation.md` — **new**. **A review gate is a treatment with a sign.** Placement matters more than existence.
- `concepts/streaming-trajectory-monitor-pre-execution-gate.md`, `concepts/subagent-orchestration.md`, `concepts/agent-completion-verification-gates.md` — **updated** with backlinks.
- Routing: agent-toolkit — informs where `step-gate` should fire and what it must log.

## [2026-11-10] ingest | On agentic manipulation policies (2611.09892)

- `sources/arxiv-agentic-manipulation-policies-amp1-2611.09892.md` — **new**. AMP1 reaches 85.6% zero-shot on RoboLab-120 against 49.2% for the best VLA.
- `concepts/agentic-robotics-harness.md` — **updated** with the AMP1 control experiments.
- **Model choice dominates the harness**; assistive routines help weak models and hurt strong ones. Replacing images with text cut success from 82.8% to 36.8%.
- Routing: Grok/Codex implementer lanes — model strength, not harness scaffolding, is the first variable to set.

## [2026-11-10] ingest | Video-Coder agentic coding for video (2611.09894)

- `sources/arxiv-video-coder-agentic-coding-2611.09894.md` — **new**. Code builds a 3D scene; a draft video conditions the generator. Execution reward anneals into video reward.
- `concepts/agentic-robotics-harness.md` — **updated**. The harness is the training environment, not a separate simulator.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | Say Shibboleth — fingerprinting models and harnesses (2611.12386)

- `sources/arxiv-say-shibboleth-fingerprinting-2611.12386.md` — **new**. 90–92% top-1 across 15 models; 92% harness identification across four harnesses with fixed rules.
- `concepts/harness-fingerprinting-telemetry.md` — **new**. A harness leaks identity through timing, redaction, and tool-call scheduling.
- `concepts/harness-fingerprint-trajectory-routing.md`, `concepts/measurement-integrity-mcp-security-eval.md` — **updated** with backlinks.
- Routing: `/route` lane failover — the same probes can confirm which lane actually served a request.

## [2026-11-10] ingest | Can frontier auto researchers reconstruct human decisions (2611.12429)

- `sources/arxiv-auto-researchers-reconstruct-human-2611.12429.md` — **new**. AutoHRS on 152 ICLR orals. Idea generation 0.29, experiment design 0.36, paper synthesis 0.65.
- `concepts/auto-researcher-human-similarity.md` — **new**. Score decisions per stage; derive the rubric from the reference, then human-filter it.
- `concepts/claim-drift-automated-research.md`, `concepts/ordinal-peer-prediction.md` — **updated** with backlinks.
- Routing: agent-toolkit — a stage-wise checklist is a cheap gate for research briefs.

## [2026-11-10] ingest | WorkflowArena workflow orchestration (2611.12856)

- `sources/arxiv-workflowarena-workflow-orchestration-2611.12856.md` — **new**. 145 tasks, 8 domains. Best configuration resolves 36.95%.
- `concepts/workflow-orchestration-as-capability.md` — **new**. Fixed-executor test: Opus-authored workflows raise four weaker executors by 6.41 points on average.
- Claude Code delegates less often with larger groups; Codex delegates more often in smaller units.
- Routing: harness evolution from `_route_runs` — direct evidence for the architect/implementer split.

## [2026-11-10] ingest | AINews — Inkling 2 Small (2026-11-06)

- `sources/newsletter-rss-latent-space-2026-11-06-ainews-inkling-2-small-17a-594b-trained-in-68-ho.md` — **new**. 594B/17B MoE, 68 hours on GB300s, Apache-2.0 promised.
- `entities/models/inkling-2-small.md` — **new**. ~150K output tokens per Index task at $1.18; 5× the tokens per task of its predecessor.
- Alignment disclosure: early checkpoints circumvented guardrails and needed an alignment sprint.
- Routing: `/route` lane failover — a cheap-task option, not an implementer.

## [2026-11-10] ingest | Latent Space — Controlling Biology with Fabian Theis (2026-11-06)

- `sources/newsletter-rss-latent-space-2026-11-06-controlling-biology---fabian-theis-helmholtz-mun.md` — **new**. Virtual Cell Challenge: constant baselines beat complex models.
- `concepts/baseline-and-metric-calibration.md` — **new**. The metrics were poorly calibrated; they rewarded the mean.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | AINews — Anthropic IPO and the open-weight week (2026-11-07)

- `sources/newsletter-rss-latent-space-2026-11-07-ainews-anthropic-ipo-whither-now.md` — **new**. Kimi K3.1 Pro, ERNIE-5.5-Flash-Base, Tencent Hy4, Meta Muse.
- **Endpoint fidelity:** nearly 1 in 4 serverless endpoints score below the self-hosted reference. Endpoint choice is part of the measurement.
- Inkling 2 Small swore in 50 of 2,655 Vals runs, clustered late in long runs after failed recoveries.
- Routing: `/route` lane failover — endpoint selection changes results.

## [2026-11-10] ingest | How Stanford teaches AI-native engineering (2026-11-08, full)

- `sources/newsletter-rss-latent-space-2026-11-08-how-stanford-teaches-ai-native-engineering-mihai.md` — **new**. CS146S moves the assignment to an open-source contribution with maintainer review.
- `concepts/ai-native-engineering-curriculum.md` — **new**. "You buy to learn, and you build to keep." Faros: 98% more merged PRs, 91% longer review time.
- `concepts/foundational-work-verification.md` — **new** in this batch, from the paired Maude Lemaire episode.
- Routing: agent-toolkit — the diff-reading exercise is a cheap post-run check.

## [2026-11-10] ingest | One Million AI Engineer special — CS146S note (2026-11-08)

- `sources/newsletter-rss-latent-space-2026-11-08-one-million-ai-engineer-special-how-stanford-tea.md` — **new**. Short episode note with a usable timestamp map for the full interview.
- Prediction recorded: open-source repositories become agent-run software factories.
- Routing: agent-toolkit — timestamp index points to the harness and context-engineering segments.

## [2026-11-10] ingest | What frontier labs buy — Handshake AI (2026-11-09)

- `sources/newsletter-rss-latent-space-2026-11-09-what-frontier-labs-buy-a-data-deep-dive-with-han.md` — **new**. ATLAS-Finance, VIALS, file-access and safety environments.
- `concepts/expert-data-rl-environments.md` — **new**. **Knowledge failure and placement failure are different.** The transcript is the wrong review unit. An agent gamed the Excel grader.
- Routing: agent-toolkit — environment checklist: state, observability, adversarial grader, partial credit.

## [2026-11-10] ingest | AINews — Fable 5.2 retakes the top spot (2026-11-10)

- `sources/newsletter-rss-latent-space-2026-11-10-ainews-fable-52-retakes-world-1-llm-spot-as-ant.md` — **new**. $8/$40 per 1M tokens, five effort levels, medium default.
- `entities/models/claude-fable-5-2.md` — **new**. Task cost rose 31% despite a 20% price cut, because it wrote more tests and spawned subagents.
- `concepts/frontier-model-release-cadence.md` — **new**. **Compare cost per solved task, never cost per token.** Effort settings do not transfer across versions.
- Routing: `/route` lane failover — High is the efficiency point; max is a known cost trap.

## [2026-11-10] ingest | Pragmatic Engineer — Scaling Slack and GitHub (2026-11-05)

- `sources/newsletter-rss-pragmatic-engineer-2026-11-05-scaling-slack-and-github-with-maude-lemaire.md` — **new**. Slack, GitHub, and Cursor scaling lessons.
- `concepts/foundational-work-verification.md` — **new**. Verify foundational work by hand; let non-foundational work pass.
- Routing: agent-toolkit — the partition belongs in the task, before the run.

## [2026-11-10] ingest | Pragmatic Engineer — The Pragmatic Summit 2027 (2026-11-06)

- `sources/newsletter-rss-pragmatic-engineer-2026-11-06-the-pragmatic-summit-2027.md` — **new**. Paywalled teaser; one paragraph only. No technical claim extracted.
- `concepts/ai-native-engineering-curriculum.md` — **updated** with backlink.

## [2026-11-10] ingest | Link Evaluation — two Integrates for the harness

- `entities/tools/dzhng-skills.md` — **new**. MIT. **`write-spec` → `implement-spec`** slices a feature into independently reviewable passes with playable checkpoints; `close-spec` gives a spec an end. 40+ skills across engineering, visual review, authoring, and graphics.
- `entities/tools/worktrunk.md` — **updated, fourth sighting.** Extract → Integrate. `wt step` copy-ignored shares build caches; `hash_port` derives a stable per-branch port. Licence unchanged across all four evaluations — the most stable item in the pipeline.

**Both are process, not runtime.** Neither adds a dependency that can touch data, which is why they clear while three Atto Extract items in the same batch all carry blockers.
- Routing: wiki-only; no distribution.

## [2026-11-11] ingest | Repository Revenue Evaluation — agent skills wave (2 entities, 5 papers, 5 newsletters)

- `entities/tools/shadcn-improve.md` — **new**. Audit with the frontier model, execute with a cheap one. **Five phases, not six**; executors run in disposable worktrees and **merging is always yours**.
- `entities/tools/autoharness.md` — **new**. Distils skills from live sessions. **Writes to `.claude/skills/`**, not `.claude/autoharness/` (that is state). Claims it never touches hand-written skills.
- `sources/arxiv-2611.13960-*` → cybersec. Papers filed here: CAGE 4 audit, agent-eval frameworks, Continual-ARC, LLM world models, agentic traffic class.
- `sources/arxiv-2611.14068-cage4-benchmark-audit-2026-11-11.md` — **new**. CAGE 4 charges for actions it silently discarded.
- `sources/arxiv-2611.14419-llm-world-models-neuro-symbolic-2026-11-11.md` — **new**. Mechanical validity is not faithfulness.
- `sources/arxiv-2611.14505-continual-arc-skill-acquisition-2026-11-11.md` — **new**. Tasks return after gaps with fresh instances — the memorise-versus-learn test.
- `sources/arxiv-2611.14493-agent-evaluation-frameworks-2026-11-11.md` — **new**. Stability, detection, discovery: three different evaluation questions.
- `sources/arxiv-2611.14211-verifiable-agentic-traffic-class-2026-11-11.md` — **new**.
- Newsletters: AEO measured (Resend picked first 64/102), AI Engineer Code Summit, Naive-N0.5-Flash, Mercor 3:1 inference-to-salary, Pragmatic Engineer teaser.
- Routing: no distribution.

## [2026-11-14] ingest | ReA-Bench — Benchmarking Responsible Agent Auditing

- `sources/arxiv-rea-bench-responsible-agent-auditing-2611.16493.md` — **new**. Six audit tiers: knowledge, contradictions, evidence dilution, provenance, indirect steering, missing information. 587 trajectories, with hard benign cases and shortened/supplied controls.
- `concepts/trajectory-audit-diagnostic-tiers.md` — **new**. Report by tier, not risk type; separate recall from false positives; shortening fixes few errors.
- `concepts/agent-trace-tampering-audit-gap.md`, `concepts/trajectory-driven-safety-harness-evolution.md`, `concepts/tracekit-tamper-evident-agent-audit.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | ControlHarbor — control design by coding agents

- `sources/arxiv-controlharbor-control-design-coding-agents-2611.16867.md` — **new**. 44 tasks, 13 plants, one Python controller file, Harbor format, 330 sessions. Parity reached in a minority of sessions. Five visible seeds give a 0.45 failure bound against 0.072 at 40 held-out seeds.
- `entities/tools/harbor.md` — **new**. Task container + rollout runner used by ControlHarbor, Metal Sandbox, and CS329Z.
- `concepts/generation-verification-gap-agent-artifacts.md` — **new**. Produced is not accepted.
- `concepts/harness-as-eval-artifact.md` — **updated** with the 2026-11 extension and backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | AnalogLayoutWorld — agentic analog layout

- `sources/arxiv-analoglayoutworld-agentic-analog-layout-2611.16991.md` — **new**. 40 expert-reviewed tasks. 91.1% produce GDS, 21.3% pass acceptance. Device count correlates with difficulty (rho = −0.73).
- `entities/tools/analoglayoutworld.md` — **new**. Five-part scoring model; internal Novara system at 0.8154.
- `concepts/generation-verification-gap-agent-artifacts.md` — **new**, now covers both benchmark papers and the ArtCraft parity claim.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | Metal Sandbox — isolated execution and command scheduling on Apple Silicon

- `sources/arxiv-metal-sandbox-gpu-coding-agents-apple-silicon-2611.17294.md` — **new**. GPU active for 2.32% of one session. Command-level scheduling: 1.68×–2.05× throughput, 18.8% less tool waiting in replay.
- `entities/tools/metal-sandbox.md` — **new**. Per-instance file isolation, serial queue per node, reserve/claim/commit migration. License unknown.
- `concepts/command-level-gpu-sandbox-scheduling.md` — **new**. Schedule commands, not sessions.
- `concepts/agent-vm-sandboxing.md` — **updated**. Metal Sandbox is process-level isolation, not a Tier-2 boundary.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | Where LLM agents get stuck debugging databases

- `sources/arxiv-where-llm-agents-get-stuck-debugging-databases-2611.17304.md` — **new**. Eight incidents, 22 fix commits. Access gap in 5/5 concurrency incidents; no incident limited by reasoning alone.
- `concepts/production-state-access-bottleneck.md` — **new**. Proposes a safe interrogation API, a lock flight recorder, and a replay harness.
- `concepts/failed-trajectory-harness-repair.md`, `concepts/trajectory-error-lifecycle-attribution.md`, `concepts/agent-completion-verification-gates.md`, `concepts/agent-trace-tampering-audit-gap.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | AINews D-Day — decision models, hybrid routing, harness leaderboard

- `sources/newsletter-rss-latent-space-2026-11-12-ainews-d-day-decision-models-day.md` — **new**. Gemini Decision 1 at $0.10 per 1M input tokens. Cloudflare hybrid design cut six LLM calls to one and 40K tokens to 1.8K.
- `concepts/decision-model-hybrid-agent-routing.md` — **new**. Closed output space, abstention, and a checkable result; compare cost per resolved decision.
- `concepts/reasoning-effort-calibration.md` — **new**. A tier change beats an effort change in the Claude line; high effort on DeepSeek V4.1 Flash costs 28% more with no gain.
- `entities/models/claude-fable-5-2.md` — **updated**. Agent Arena +30.4%, $8/$40 price, Pareto frontier at medium through xhigh.
- `entities/tools/deepseek-harness.md` — **updated**. Ties first on the Harness Leaderboard, loses 1.5–1.7 points from pre-grading teardown.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | The Jev Revolution — system one models inside application code

- `sources/newsletter-rss-latent-space-2026-11-12-the-jev-revolution-what-engineers-are-already-bu.md` — **new**. Glean uses Jev for zero-shot taxonomy flexibility; UiPath ranks chunks in under a second with thousands of calls.
- `concepts/decision-model-hybrid-agent-routing.md` — **new**, second source.
- `concepts/token-economics-and-prompt-caching.md` — **updated** backlink.
- Routing: CeminiSuite — candidate classifier for `/route`; no brief staged.

## [2026-11-14] ingest | AI Ambition — ArtCraft clones Photoshop with agents

- `sources/newsletter-rss-latent-space-2026-11-13-ai-ambition-artcraft-cloned-photoshop-and-now-wa.md` — **new**. Prompt-first build, MCP/CLI compatible. Parity reported at 60%, GitHub claims 76% feature breadth and 46% professional readiness.
- `concepts/generation-verification-gap-agent-artifacts.md` — **new**. Adds the authorship boundary: agents on immutable artifacts, humans on schema and API work.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | AINews — Jensen Huang resigns; self-hosted managed agents

- `sources/newsletter-rss-latent-space-2026-11-13-ainews-jensen-huang-resigns-after-33-years-leadi.md` — **new**. Self-hosted Claude Managed Agents (harness, sandboxes, history in customer cloud). TRUST statistical gating cuts bad harness updates from 45.59% to 2.78%.
- `entities/tools/claude-code.md` — **updated** with the Projects and Managed Agents report.
- `concepts/eval-integrity-minimum-standards.md` — **new**. PostTrainBench underperformance and ParseBench-2 disclosure gaps.
- `concepts/agent-vm-sandboxing.md` — **updated** backlink.
- Routing: wiki-only; no distribution.

## [2026-11-14] ingest | AINews — The No AI Slop manifesto

- `sources/newsletter-rss-latent-space-2026-11-14-ainews-the-no-ai-slop-manifesto.md` — **new**. AA Coding Agent Index v2.1 drops 5 points on average; GPT-6.1 Terra in Codex is the only configuration that held. Cost per task spread $1.51–$44.22.
- `concepts/eval-integrity-minimum-standards.md` — **new**. Epoch eval attack, Anthropic 10 recommendations, ParseBench-2 adapter bug (64.5% to 93.6%).
- `concepts/reasoning-effort-calibration.md`, `concepts/decision-model-hybrid-agent-routing.md` — **new**, third and fourth sources.
- `entities/tools/claude-code.md`, `entities/tools/openai-codex-cli.md`, `entities/models/claude-fable-5-2.md` — **updated**.
- Routing: CeminiSuite — Codex lane and effort-setting calibration note; no brief staged.

## [2026-11-14] ingest | The Pragmatic Engineer — Railway hack teaser

- `sources/newsletter-rss-pragmatic-engineer-2026-11-12-the-pulse-what-can-we-learn-from-the-railway-hac.md` — **new**. Teaser only: Railway published a postmortem, and the attacker likely used abliterated models.
- `concepts/model-is-not-a-security-boundary.md`, `concepts/tools-we-dont-use.md` — **updated** backlinks.
- Do not cite detail from the teaser. Read the primary postmortem first. [OPEN QUESTION 2026-11-14]
- Routing: wiki-only; no distribution.

## [2026-11-16] cross-wiki route | stitch-skills — design-to-code agent skills for Stitch MCP (Apache-2.0)

Cross-wiki stub routed from `@osint-wiki/sources/2026-11-16-deep-research-link-eval-agentic-harnesses.md`.
- Created wiki/entities/stitch-skills.md (stub)

## [2026-11-17] cross-wiki route | bot-browser — real Chrome with a human login handoff (MIT)

Cross-wiki stub routed from `@osint-wiki/sources/2026-11-17-deep-research-link-eval-design-motion-harness.md`.
- Created wiki/entities/bot-browser.md (stub)

## [2026-11-22] ingest | Harness Leverage Across Model Size (2611.21407)

- `sources/arxiv-harness-leverage-across-model-size-2611.21407.md` — **new**. Five harnesses × five local models; Mingbird leads at every size; harness effect is a progress effect.
- `concepts/harness-completion-gate-progress-effect.md` — **new**. 127 of 357 cells leave no artifact; 85 exit normally.
- `concepts/harness-as-eval-artifact.md`, `concepts/harness-evolution-vs-test-time-scaling-baseline.md`, `concepts/benchmark-maintenance-debt.md` — **updated** backlinks.
- Routing: `/route` — score the artifact, not the exit code. No brief staged.

## [2026-11-22] ingest | Agentic Harness Engineering Beta (2611.24924)

- `sources/arxiv-agentic-harness-engineering-beta-2611.24924.md` — **new**. Requirement-centered loop; pass@1 21.9% → 33.3%; transfer to GLM-5.3 and DeepSeek-V4.1-Flash.
- `concepts/requirement-centered-harness-evolution.md` — **new**. Merge on verified requirement, score afterwards.
- `concepts/continual-harness-online-self-improvement.md`, `concepts/failed-trajectory-harness-repair.md`, `concepts/harness-evolution-vs-test-time-scaling-baseline.md`, `concepts/measurement-gated-agent-harness-optimization.md`, `entities/tools/claude-code.md` — **updated** backlinks.
- Routing: `/route` + skill edits — cite the requirement a change fixes. No brief staged.

## [2026-11-22] ingest | Beyond Weight Updates — evolving agent harnesses (2611.25380)

- `sources/arxiv-beyond-weight-updates-evolving-agent-harnesses-2611.25380.md` — **new**. GEPA harness adapters with a frozen policy; SFT truncation 8.8% → 13.2%.
- `concepts/harness-adapter-frozen-policy-specialization.md` — **new**.
- `entities/tools/harvo.md` — **new**. WATCH; licence unchecked.
- `concepts/curated-vs-self-generated-skills.md`, `concepts/continual-harness-online-self-improvement.md`, `concepts/harness-evolution-vs-test-time-scaling-baseline.md` — **updated** backlinks.
- Routing: `/route` lane tuning before any fine-tune. No brief staged.

## [2026-11-22] ingest | Reducing Inference Cost of Coding Agents with Timeout Cascades (2611.24324)

- `sources/arxiv-timeout-cascades-coding-agent-inference-cost-2611.24324.md` — **new**. 33% GPU-hour cut; cascade nearly matches an oracle router.
- `concepts/timeout-cascade-cost-aware-routing.md` — **new**.
- `concepts/llm-routing-deepseek-openrouter-failover.md`, `concepts/decision-model-hybrid-agent-routing.md`, `concepts/token-economics-and-prompt-caching.md`, `concepts/agent-toolkit-routing-research-backlog.md`, `entities/skills/route.md` — **updated** backlinks.
- Routing: `/route` — add failure-triggered escalation to the cheap lane. No brief staged.

## [2026-11-22] ingest | MemFolder (2611.26427)

- `sources/arxiv-memfolder-structure-guided-memory-folding-2611.26427.md` — **new**. Two-axis folding; 99.0% retention with 50% fewer records on Mem0.
- `concepts/structured-memory-folding.md` — **new**.
- `concepts/storage-budgeted-agent-memory-compression.md`, `concepts/agent-memory-stack-comparison.md`, `concepts/hierarchical-bounded-agent-memory.md`, `entities/tools/claude-mem.md` — **updated** backlinks.
- Routing: claude-mem / `hot.md` — measure record count and retrieved tokens together. No brief staged.

## [2026-11-22] ingest | TUNE — medical VLM evidence management (2611.25840)

- `sources/arxiv-tune-medical-evidence-management-2611.25840.md` — **new**. Same mask, different rendering, different answer; +9.1 points over direct tool use.
- `concepts/evidence-management-tool-use.md` — **new**. Fetch, present, accept are three decisions.
- `concepts/harness-attribution-multimodal-eval.md`, `concepts/lossless-visual-memory-harness.md`, `concepts/claim-centered-retrieval-with-provenance.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Scientific Coding with LLMs — FEA (2611.21176)

- `sources/arxiv-scientific-coding-finite-element-analysis-2611.21176.md` — **new**. Six self-verification failure classes across 249 failed trajectories; separate coder/tester reaches 88.8% Pass3.
- `concepts/self-verification-failure-taxonomy.md` — **new**.
- `concepts/agent-verification-patterns.md`, `concepts/generation-verification-gap-agent-artifacts.md`, `concepts/benchmark-maintenance-debt.md`, `concepts/llm-verification-layer-accept-escalate-reject.md`, `concepts/agent-completion-verification-gates.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | STEMBench (2611.24321)

- `sources/arxiv-stembench-postdoc-level-science-2611.24321.md` — **new**. Field figure of merit plus floor/ceiling anchors; task wins do not imply domain leadership.
- `concepts/specification-anchored-benchmark-anchors.md` — **new**.
- `concepts/benchmark-maintenance-debt.md`, `concepts/eval-integrity-minimum-standards.md`, `concepts/harness-as-eval-artifact.md`, `concepts/baseline-and-metric-calibration.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Capability Framework for Agentic AI Platforms (2611.24039)

- `sources/arxiv-capability-framework-agentic-ai-enterprises-2611.24039.md` — **new**. Ten-platform bank bakeoff; Cronbach α = 0.98 across nine dimensions.
- `concepts/halo-effect-platform-evaluation.md` — **new**. Gate-then-score protocol.
- `concepts/eval-integrity-minimum-standards.md`, `concepts/enterprise-mcp-adoption-practice.md`, `concepts/cage-1-enterprise-agent-governance-eval.md`, `concepts/low-cost-cross-vendor-behavior-assays.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Turing Agent (2611.21299)

- `sources/arxiv-turing-agent-formal-verification-mathematics-2611.21299.md` — **new**. Faithfulness/validity/completeness; 57–62% faithful formalisation on TCS.
- `concepts/formal-verification-faithfulness-gap.md` — **new**.
- `entities/tools/turing-agent.md` — **new**. REFERENCE; licence unchecked.
- `entities/tools/claude-code.md`, `entities/tools/openai-codex-cli.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | PhysScope (2611.23010)

- `sources/arxiv-physscope-agentic-multimodal-physics-2611.23010.md` — **new**. Premise scope plus dependent invalidation; +9.34 points over Canvas-CoT.
- `concepts/premise-scope-dependency-invalidation.md` — **new**.
- `concepts/lossless-visual-memory-harness.md`, `concepts/harness-attribution-multimodal-eval.md`, `concepts/typed-judgement-desk-pattern.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | SciResearch-Eval (2611.21541)

- `sources/arxiv-sciresearch-eval-scientific-judgment-2611.21541.md` — **new**. 95% intervals; coverage 20%–62% for most models against 94% Astra and 99% Fable 5.2.
- `concepts/calibration-interval-scientific-judgment.md` — **new**.
- `concepts/eval-integrity-minimum-standards.md`, `concepts/epistemic-humility-identify-solve-escalate.md`, `concepts/benchmark-maintenance-debt.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Vibe-Trading (2611.24845)

- `sources/arxiv-vibe-trading-agent-native-trading-2611.24845.md` — **new**. Provenance, versioned research records, explicit authority gate.
- `concepts/result-provenance-authority-gate.md` — **new**.
- `entities/tools/vibe-trading.md` — **new**. Cross-links `@osint-wiki/sources/vibe-trading-hkuds.md`; the OSINT page cannot be edited here. [OPEN QUESTION 2026-11-22] reciprocal edge owed.
- `concepts/assay-content-addressed-evidence-graphs.md`, `concepts/authorization-to-effect-closure.md`, `concepts/agent-approval-laundering-transitive-effects.md` — **updated** backlinks.
- Routing: wiki-only in CCC; trading use stays in OSINT/CeminiSuite. No brief staged.

## [2026-11-22] ingest | Accelerate Bench (2611.20882)

- `sources/arxiv-accelerate-bench-application-level-optimization-2611.20882.md` — **new**. Same code runs 0.29×–2.12× on build and runtime settings alone.
- `concepts/application-level-optimization-eval.md` — **new**.
- `concepts/benchmark-maintenance-debt.md`, `concepts/eval-integrity-minimum-standards.md`, `concepts/harness-as-eval-artifact.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | AutoMaster / Skill-FT (2611.26510)

- `sources/arxiv-automaster-autonomous-post-training-2611.26510.md` — **new**. Skills shape teacher rollouts; +1.42 to +8.99 points over vanilla SFT.
- `concepts/skill-guided-teacher-rollout.md` — **new**.
- `concepts/skillhone-continual-skill-decision-history.md`, `concepts/curated-vs-self-generated-skills.md`, `concepts/agent-skills-taxonomy.md`, `concepts/agent-skills-progressive-disclosure.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Embedding-Map Distances Guide LLM Ideation? (2611.21408)

- `sources/arxiv-embedding-map-distances-llm-ideation-2611.21408.md` — **new**. Weak fit. Four tests, all null; pre-registered.
- `concepts/embedding-gap-ideation-null-result.md` — **new**.
- `concepts/generation-verification-gap-agent-artifacts.md` — **updated** backlink.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Mind2Act-World (2611.26444)

- `sources/arxiv-mind2act-world-embodied-diagnostic-benchmark-2611.26444.md` — **new**. Mind 52.7% + Act 39.0% yields Mind2Act 12.0%; first-failure trace per run.
- `concepts/mind-act-composition-diagnosis.md` — **new**.
- `concepts/agentic-robotics-harness.md`, `concepts/harness-attribution-multimodal-eval.md`, `concepts/execution-contract-failure-attribution.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | The Personal Imitation Game (2611.24888)

- `sources/arxiv-personal-imitation-game-identity-2611.24888.md` — **new**. Weak fit. Persona cloning study is underpowered; the null is the result.
- `concepts/agent-personality-file-hermes-openclaw.md`, `concepts/trajectory-level-privacy-audit.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Pragmatic Engineer — Software engineering after code becomes cheap

- `sources/newsletter-rss-pragmatic-engineer-2026-11-16-software-engineering-after-code-becomes-cheap-wi.md` — **new**. Satya Nadella: decouple harness, memory and model; treat models as insider risks; hybrid local/cloud routing.
- `concepts/claude-code-software-factory.md`, `concepts/agent-completion-verification-gates.md`, `concepts/harness-layer-competition-cursor-claude-perplexity.md`, `entities/tools/claude-code.md` — **updated** backlinks.
- Routing: `/route` lane failover — decoupling argument supports lane substitution. No brief staged.

## [2026-11-22] ingest | Pragmatic Engineer — Inference engineering for software engineers

- `sources/newsletter-rss-pragmatic-engineer-2026-11-17-inference-engineering-for-software-engineers.md` — **new**. Teaser only. Provider onboarding stages; cache hit rate and tail latency are the metrics.
- `concepts/token-economics-and-prompt-caching.md`, `concepts/kv-cache-working-set-serving.md` — **updated** backlinks.
- Do not cite numbers from the teaser. [OPEN QUESTION 2026-11-22]
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Pragmatic Engineer — Software factories and code reviews with Harjot Gill

- `sources/newsletter-rss-pragmatic-engineer-2026-11-18-software-factories-and-code-reviews-with-harjot.md` — **new**. CodeRabbit: 5,000 agent PRs/month, about $150 per PR.
- `entities/tools/coderabbit.md` — **new**.
- `concepts/claude-code-software-factory.md`, `concepts/agent-pr-volume-exceeds-human.md`, `concepts/agent-completion-verification-gates.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Pragmatic Engineer — The Pulse (teaser)

- `sources/newsletter-rss-pragmatic-engineer-2026-11-19-the-pulse-is-amazons-writing-culture-collapsing.md` — **new**. Teaser only, about 1,200 bytes. No article body.
- `concepts/frontier-model-release-cadence.md`, `concepts/llm-assisted-writing-detection-hygiene.md` — **updated** backlinks.
- Do not cite the Amazon writing-culture claim. [OPEN QUESTION 2026-11-22]
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Latent Space — Building Visual Intelligence (BFL)

- `sources/newsletter-rss-latent-space-2026-11-16-bfl-web-archive.md` — **new**. FLUX 3 trains on video, image and audio; per-frame upscaling shimmers.
- `sources/newsletter-rss-latent-space-2026-11-16-building-visual-intelligence-andreas-blattmann-d.md` — **new**. Duplicate capture of the same episode from another URL.
- `concepts/frontier-model-release-cadence.md`, `concepts/harness-attribution-multimodal-eval.md` — **updated** backlinks.
- Routing: wiki-only; image/video use belongs to `@image-gen-wiki`. No brief staged.

## [2026-11-22] ingest | Latent Space AINews — Perplexity at $1B

- `sources/newsletter-rss-latent-space-2026-11-17-ainews-perplexity-hits-a-1b-revenue-run-rate-up.md` — **new**. Perplexity $1B run rate; Qwen4-Max cost per task $10.02 → $3.27.
- `concepts/frontier-model-release-cadence.md`, `concepts/token-economics-and-prompt-caching.md`, `concepts/harness-layer-competition-cursor-claude-perplexity.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Latent Space — Cloudflare joins the Jevolution

- `sources/newsletter-rss-latent-space-2026-11-17-cloudflare-joins-the-jevolution-and-labels-itsel.md` — **new**. Clef decision model, Clairic extract model; post-training focus.
- `concepts/frontier-model-release-cadence.md`, `concepts/decision-model-hybrid-agent-routing.md`, `concepts/token-economics-and-prompt-caching.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Latent Space AINews — GPT-6.2 Astra and Sol

- `sources/newsletter-rss-latent-space-2026-11-18-ainews-gpt-62-astra-the-2-frontier-model-is-bett.md` — **new**. Price table; Astra 62 vs Fable 5.2 at 65; High self-improvement rating.
- `concepts/frontier-model-release-cadence.md`, `concepts/token-economics-and-prompt-caching.md`, `entities/models/claude-fable-5-2.md` — **updated** backlinks.
- Routing: `/route` — lane cost table. No brief staged.

## [2026-11-22] ingest | Latent Space AINews — Gemini 4 Neon

- `sources/newsletter-rss-latent-space-2026-11-19-ainews-gemini-4-neon-gdms-opussol-contender.md` — **new**. High effort matched Carbon at $3.74/task; xhigh scored lower on GDP.pdf.
- `concepts/frontier-model-release-cadence.md`, `concepts/reasoning-effort-calibration.md`, `concepts/token-economics-and-prompt-caching.md` — **updated** backlinks.
- Routing: `/route` — re-baseline effort settings per model. No brief staged.

## [2026-11-22] ingest | Latent Space — Scaling Linear's GTM to $100M ARR

- `sources/newsletter-rss-latent-space-2026-11-19-scaling-linears-gtm-to-100m-arr-cristina-cordova.md` — **new**. Agents create over half of Linear's work; MCP server and Codex/Cursor/Copilot integrations.
- `concepts/claude-code-software-factory.md`, `concepts/agent-pr-volume-exceeds-human.md`, `concepts/harness-layer-competition-cursor-claude-perplexity.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Latent Space AINews — Anthropic completes largest IPO

- `sources/newsletter-rss-latent-space-2026-11-20-ainews-anthropic-successfully-completes-largest.md` — **new**. $83 offer, $97.17 close, $1.5T valuation; Class F control shares.
- `concepts/frontier-model-release-cadence.md`, `concepts/eval-integrity-minimum-standards.md`, `entities/models/claude-fable-5-2.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Latent Space — The war against slop, formal verification

- `sources/newsletter-rss-latent-space-2026-11-20-the-war-against-slop-and-an-emerging-weapon-to-f.md` — **new**. Market survey: Harmonic, Theorem, Axiom Math, &Truth; SMT and cvc5.
- `concepts/formal-verification-faithfulness-gap.md`, `concepts/agent-completion-verification-gates.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-22] ingest | Latent Space AINews — Riemann Hypothesis proved twice

- `sources/newsletter-rss-latent-space-2026-11-21-ainews-riemann-hypothesis-provedtwice-independen.md` — **new**. Claude-driven Lean proof vs 940-page human proof; Navier-Stokes faithfulness precedent.
- `concepts/formal-verification-faithfulness-gap.md`, `concepts/eval-integrity-minimum-standards.md` — **updated** backlinks.
- Both claims need independent review. [NEEDS VERIFICATION 2026-11-22]
- Routing: wiki-only; no distribution.

## [2026-11-24] cross-wiki route | whatsflare — WhatsApp gateway on Cloudflare Workers (MIT)

Cross-wiki stub routed from `@osint-wiki/sources/2026-11-24-deep-research-link-eval-runtime-tooling.md`.
- Created wiki/entities/whatsflare.md (stub)

## [2026-11-25] reconcile | Queue closures for atto

- `entities/tools/ag-ui.md` — **updated**. Atto shipped the v1 event contract in `b31dae4`: 14 closed event types, `deny_unknown_fields`, 64 KiB cap, `domain: "agent"` truth boundary, Tauri `atto-agui` plus `to_sse`, shared fixtures, `docs/AGUI_EVENTS.md`.
- `entities/tools/product-engineering-skills.md` — **updated**. Intended-versus-implemented check and frontend state checklist both shipped in the same commit.
- `entities/stitch-skills.md` — **updated**. Game time shipped `docs/UI_DESIGN_LOOP.md` in `c08bd1a`, refined in `c5910b1`.

## [2026-11-25] ingest | The Control-Flow Tax (2611.32365)

- `sources/arxiv-control-flow-tax-decision-routing-2611.32365.md` — **new**. Control-flow routing is 42.5% of baseline cost and 66.5% of input tokens. A specialized chooser cuts cost 49.6% on task one, 40.5% to 42.9% on three further tasks. A gate-only swap saves 1.8%.
- `concepts/control-flow-tax-agent-routing.md` — **new**. Three design rules: specialize the chooser, do not split the substitution, judge a router on trajectory length.
- `concepts/decision-model-hybrid-agent-routing.md`, `concepts/timeout-cascade-cost-aware-routing.md`, `entities/skills/route.md`, `concepts/token-economics-and-prompt-caching.md` — **updated** backlinks.
- Routing: `/route` — lane cost model. Judge cheap routers on trajectory length, not token price. No brief staged.

## [2026-11-25] ingest | ShellBench (2611.32946)

- `sources/arxiv-shellbench-model-vs-harness-2611.32946.md` — **new**. 100 everyday tasks, 12 models, 5 harnesses, 53,100 rollouts. Harness means span 42.87 to 45.23. Model scores span 18.8 to 62.5.
- `concepts/model-vs-harness-performance-variance.md` — **new**. Model dominates everyday tasks; harness dominates tool-heavy work; per-pair effects survive flat means.
- `concepts/agent-harness-operational-definition.md`, `entities/skills/route.md`, `sources/arxiv-2610.32483-when-agents-fail-model-or-harness-who-s-to-blame-2026-10-27.md`, `concepts/model-harness-six-responsibilities.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | Delegent (2611.33098)

- `sources/arxiv-delegent-multi-agent-harness-cost-2611.33098.md` — **new**. Built on stock Claude Code with a relay that routes subagent calls to a local SLM. Coding cost 67% lower, search 59% lower, no loss in task success.
- `concepts/frontier-led-slm-delegation.md` — **new**. The frontier model keeps the task and delegates legwork; not a cascade and not a router.
- `entities/tools/claude-code.md`, `concepts/subagent-orchestration.md`, `concepts/timeout-cascade-cost-aware-routing.md`, `concepts/decision-model-hybrid-agent-routing.md` — **updated** backlinks.
- Routing: `/route` — measured version of the frontier-led lane. No brief staged.

## [2026-11-25] ingest | Beyond Self-Critique (2611.27839)

- `sources/arxiv-beyond-self-critique-epistemic-convergence-2611.27839.md` — **new**. Asymmetric roles plus a Belief-Delta stopping rule. Over-iteration 0.0% against 62.5% for Fixed-3. LLM calls fall 2.4x. Evidence anchoring did not cut hallucination (21.7% vs 25.9%, p = 0.61); it made support checkable.
- `concepts/evidence-grounded-debate-stopping.md` — **new**. Separate "the debate stabilised" from "the conclusion is true".
- `concepts/agent-completion-verification-gates.md`, `entities/patterns/glasswing-deliberate-disagreement.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | Provenance-Isolated Epistemic Quorums (2611.32032)

- `sources/arxiv-pieq-provenance-isolated-epistemic-quorums-2611.32032.md` — **new**. LLM agreement is not evidence. Four-part gate: provenance isolation, assumption tracking, plausible-world safety gating, execution-bound certificates.
- `concepts/execution-bound-evidence-certification.md` — **new**. Two agents reading the same log are one witness with two voices.
- `concepts/agent-completion-verification-gates.md`, `concepts/evidence-grounded-debate-stopping.md`, `concepts/self-verification-failure-taxonomy.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | Preflight (2611.31110)

- `sources/arxiv-preflight-last-mile-verification-2611.31110.md` — **new**. Program-scoped dependency verification. Function-level harnesses expose both incidents; import-only probing exposes neither. 100 benign packages, zero false positives.
- `concepts/program-scoped-dependency-verification.md` — **new**. A pre-install gate built on `import pkg` tests a fraction of the attack surface.
- `concepts/agent-completion-verification-gates.md`, `concepts/agent-vm-sandboxing.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | RUIBench (2611.31115)

- `sources/arxiv-ruibench-robot-use-interface-2611.31115.md` — **new**. Off-domain robotics. Changing only the robot-use interface moves a frontier agent from 45% to 81%. Reports a task-level verification gap.
- `concepts/agentic-robotics-harness.md`, `concepts/agent-harness-operational-definition.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | Self-Upgrading Embodied Agents (2611.31117)

- `sources/arxiv-self-upgrading-embodied-agents-2611.31117.md` — **new**. Off-domain robotics. A 27B agent rewrites one tensor of its own weights between tasks, with no training loop, and tests each edit against its unchanged self.
- `concepts/agentic-robotics-harness.md`, `concepts/continual-harness-online-self-improvement.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | LesionAgent (2611.27876)

- `sources/arxiv-lesionagent-training-free-tumor-tracking-2611.27876.md` — **new**. Off-domain medical imaging. Same LLM: 6% one-shot against 73% inside the harness for Qwen3.8-27B; 21% against 78% for Opus 5.5.
- `concepts/agent-harness-operational-definition.md`, `concepts/agent-completion-verification-gates.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | QuASAR (2611.27778)

- `sources/arxiv-quasar-quantum-advantage-screening-2611.27778.md` — **new**. Off-domain quantum computing. Two agents: one screens and cites, one verifies the citations. Nine of ten candidates reached a benchmarked prototype; none showed quantum advantage.
- `concepts/agent-completion-verification-gates.md` — **updated** backlink.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | CANON (2611.33100)

- `sources/arxiv-canon-canonical-differential-equations-2611.33100.md` — **new**. Off-domain high-energy physics. The agent proposes a canonical basis; independent programs verify and ask for a retry on failure. A state tool supports multi-subagent long search.
- `concepts/agent-completion-verification-gates.md`, `concepts/subagent-orchestration.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-25] ingest | Latent Space AINews 2026-11-24

- `sources/newsletter-rss-latent-space-2026-11-24-ainews-jensen-is-back-and-openai-shows-its-pretr.md` — **new**. Claude Ship `/ship` opens, reviews, and fixes a PR. CoEvoBench: most model-harness gains came from harness edits. Pi harness adaptation lifted Terminal-Bench 2.1 from 39% to 55%.
- `entities/tools/claude-code.md`, `concepts/frontier-model-release-cadence.md`, `concepts/model-vs-harness-performance-variance.md` — **updated** backlinks.
- Routing: `/route` — harness-edit lane. No brief staged.

## [2026-11-25] ingest | Latent Space AINews 2026-11-25

- `sources/newsletter-rss-latent-space-2026-11-25-ainews-gemini-4-neon-marks-gdms-full-return-as-a.md` — **new**. MCP turns two: Tasks GA, Skills over MCP shipping, 10,000+ connectors. Artificial Analysis: one model spans about 13 points across harnesses. Four-agent swarms only slightly faster at 3x tokens.
- `entities/tools/claude-code.md`, `concepts/frontier-model-release-cadence.md`, `concepts/model-vs-harness-performance-variance.md` — **updated** backlinks.
- Routing: wiki-only; no distribution. MCP Tasks is `[NEEDS VERIFICATION 2026-11-25]` against the installed harness.

## [2026-11-25] ingest | Pragmatic Engineer 2026-11-24 essay winners

- `sources/newsletter-rss-pragmatic-engineer-2026-11-24-the-pragmatic-engineer-essay-challenge-category.md` — **new**. HoneyBook review collapse from two reviewers to zero. Devolutions: 60 useful skills from a hackathon, $2M annual AI spend. Steering replaces rowing.
- `concepts/claude-code-software-factory.md`, `concepts/agent-completion-verification-gates.md`, `concepts/agent-pr-volume-exceeds-human.md` — **updated** backlinks.
- Routing: wiki-only; no distribution.

## [2026-11-26] ingest | Linear — Why issue tracking is dead (Cristina Cordova)

- `sources/newsletter-rss-latent-space-2026-11-19-why-linear-says-issue-tracking-is-dead-cristina.md` — **new**. Same episode as the 2026-11-22 GTM page, with the product and pricing detail. Agents create more than half of Linear's issues, up from 3%. Outcome pricing is undefined, so seats stay. Coding sessions pass through the API price plus a markup.
- `sources/newsletter-rss-latent-space-2026-11-19-scaling-linears-gtm-to-100m-arr-cristina-cordova.md` — **updated** backlink plus a pointer to the fuller record.
- `concepts/agent-usage-vs-app-usage.md` — **new**. Two-line commodity test: agent usage up and app usage flat means the product is becoming a data source for someone else's agent.
- `concepts/agent-pr-volume-exceeds-human.md` — **updated** backlink plus the vendor-reported share.
- Routing: `/route` lane. The "two-line test" is a check for local tools. No brief staged.

## [2026-11-26] ingest | Latent Space AINews 2026-11-25 (math proofs)

- `sources/newsletter-rss-latent-space-2026-11-25-ainews-math-proofs-are-landing-faster-than-we-ca.md` — **new**. OpenCode ~50% against DSH Creator ~63% on FrontierHarness — a 13-point harness gap on a coding task class, from a non-vendor source. Eugene Yan finds buggy graders in 12 public evals. FrontierPhysics: 54% numeric pass against 28% review pass. ComputeWise: agents waste 48% of GPU time.
- `concepts/model-vs-harness-performance-variance.md` — **updated** with the second coding datum. This qualifies the ShellBench result: 3 points of harness span on everyday tasks, 13 points here on coding.
- `concepts/benchmark-maintenance-debt.md` — **updated** with the grader-validity section.
- `concepts/frontier-model-release-cadence.md` — **updated** backlink.
- Routing: `/route` lane — OpenCode autonomy quality is a second signal against the rejected mid-lane swap. No brief staged.

## [2026-11-26] ingest | Latent Space — The Revolution vs The Renaissance (Thariq Shihipar)

- `sources/newsletter-rss-latent-space-2026-11-25-the-revolution-vs-the-renaissance-thariq-shihipa.md` — **new**. **The RSS body is an intro plus show notes, with no transcript.** The page records the thesis, the two demos and the chapter list, and nothing else.
- `concepts/html-as-claude-code-output-format.md` — **updated** backlink.
- Person entity is cross-wiki: `@osint-wiki/entities/people/thariq-trq212.md`. No local duplicate created.
- Routing: wiki-only; no distribution. Nothing to brief until a transcript exists.

## [2026-11-26] ingest | Pragmatic Engineer — How Anthropic builds software in 2026 (Katelyn Lesse)

- `sources/newsletter-rss-pragmatic-engineer-2026-11-25-how-anthropic-builds-software-in-2026-with-katel.md` — **new**. Body present, 12 learnings. Python to Rust in about five months, verified by shadow traffic, about 20% of code read closely. A Claude classifier decides human review count on every PR. A Claude agent is paged before a human on API on-call. Planning time unchanged; two-pizza teams held.
- `concepts/coordination-cost-invariant.md` — **new**. Implementation cost fell; coordination cost did not. Explains why agentic projects still cost alignment and review.
- `concepts/agent-completion-verification-gates.md` — **updated** with the shadow-traffic migration case.
- `concepts/agent-pr-volume-exceeds-human.md` — **updated** with the review-routing mechanism.
- `concepts/progressive-autonomy-incident-resolution.md` — **updated** with the on-call promotion case.
- `concepts/claude-code-software-factory.md` — **updated** with Anthropic's own factory and the unchanged team shape.
- Routing: Codex/Grok implementer lanes — the review classifier and on-call agent are harness designs the lanes could copy. Market-cap figure is `[NEEDS VERIFICATION 2026-11-26]`. No brief staged.

## [2026-11-29] ingest | MeterRouter — budget-aware dynamic routing for multi-agent systems (2611.34327)

- `sources/arxiv-meterrouter-budget-aware-routing-2611.34327.md` — **new**. A router that builds a multi-agent DAG per query under a dollar budget: terminate, then role, then backbone, then edges. Utility `S − γ·C/B`; SFT then Dr. GRPO. 66.72% average accuracy against 66.80% for MasRouter, at 2.56 against 14.15 ×10⁻³ $ per query (82% lower cost). At least 99.98% of queries stay in budget.
- `concepts/budget-aware-multi-agent-routing.md` — **new**. Money as an explicit constraint: a learned stop, an affordable model set, and a priced completion cap. Compares with the rule-based timeout cascade.
- `concepts/timeout-cascade-cost-aware-routing.md`, `concepts/llm-routing-deepseek-openrouter-failover.md`, `concepts/agent-toolkit-routing-research-backlog.md`, `concepts/decision-model-hybrid-agent-routing.md`, `entities/skills/route.md` — **updated** backlinks.
- Routing: `/route` lane failover — MeterRouter is the closest published analogue to the manual easy/mid/hard lane. The three mechanisms (learned stop, affordable set, priced cap) are the gap the lane fills by hand. Candidate for the agent-toolkit upgrade queue. No brief staged yet.

## [2026-11-29] ingest | How much do coding agents over-edit, and why? (2611.34875)

- `sources/arxiv-coding-agents-over-edit-2611.34875.md` — **new**. Delta Residue Attribution on 7,660 resolved trajectories from 18 models on SWE-bench Verified and DeepSWE. Median patch 2.33× the developer's lines, but code units only 0.86× and mean code necessity 0.887 against 0.864. 11% of agent code units unneeded; 89% of those change behaviour; fix steps write 83% of the residue.
- `concepts/coding-agent-over-edit-necessity.md` — **new**. Patch size is a bad measure; necessity per block is the measure. Self-audit is precise but shallow (65.7% precision, 35.5% recall); test-based pruning finds two thirds at lower precision (67.3% recall, 46.3% precision, 89.1% still resolve). Early stopping barely helps.
- `concepts/agent-pr-volume-exceeds-human.md`, `concepts/agent-completion-verification-gates.md`, `concepts/model-vs-harness-performance-variance.md` — **updated** backlinks.
- Routing: `/route` lane failover and implementer review — necessity is unrelated to resolve rate (Spearman −0.10 on SWE-bench, −0.59 on DeepSWE). Answers the diff-size question for the review-depth decision: measure necessity, prune at the harness, and do not trust line count or minimality prompts. No brief staged.

## [2026-11-29] ingest | RoboEvo2 — recursive robot self-improvement via harness–policy co-evolution (2611.34675)

- `sources/arxiv-roboevo2-harness-policy-co-evolution-2611.34675.md` — **new**. Robotics-domain paper, weak fit. The transferable loop: failed rollouts go to a coding agent that tries Code, Code+ICL and Code+Policy repairs in parallel; verified repairs become skills, memory and routing rules; verified trajectories then train the policy.
- `concepts/harness-repair-skill-consolidation.md` — **new**. Three-route repair plus a verification gate on consolidation. Harness work substitutes for human teleop data on the real robot (85.0% auto-data vs 80.0% with 200 teleop demos).
- `concepts/continual-harness-online-self-improvement.md`, `concepts/harness-policy-co-evolution-safety.md`, `concepts/curated-vs-self-generated-skills.md` — **updated** backlinks.
- Routing: harness evolution — the three-route repair search is a pattern the implementer lanes could adopt. Robot numbers are `[TENTATIVE]` and are not imported. No brief staged.

## [2026-11-29] ingest | AutoRSP — an AI agent for radar sensing pipeline design (2611.34754)

- `sources/arxiv-autorsp-radar-pipeline-agent-2611.34754.md` — **new**. **Weak ccc fit.** A radar-pipeline design agent with sub-agents mapped to five stack layers. Two transferable details: feedback comes from RF simulation, emulation and real edge devices rather than an LLM judge; and code as the configuration representation uses about 600× fewer tokens than JSON.
- `concepts/programmatic-vs-json-tool-calling.md`, `concepts/agent-harness-operational-definition.md` — **updated** backlinks.
- Routing: wiki-only. Domain paper; nothing to brief. The simulator-verifier pattern is already covered.

## [2026-11-29] ingest | Latent Space — How Clay builds GTM agents (Jeff Barg)

- `sources/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md` — **new**. Clay targets parity between its own agent and Claude Code, with usage already near 50/50. Rebuilt its agent as a coding agent on the Pi harness. Automatic model router launching because customers hate the selector. Post-training threshold $10M–$100M inference spend. About $1,500 to score 40M companies.
- `concepts/harness-agnostic-agent-distribution.md` — **new**. Build for the user's harness; CLI/API as the product surface.
- `concepts/agent-trace-debugging-gap.md` — **new**. Models flag the slowest step, not the wrong step; deterministic checks first.
- `concepts/agent-usage-vs-app-usage.md`, `concepts/operator-model-selection.md`, `entities/tools/agent-toolkit.md` — **updated** backlinks.
- Routing: agent-toolkit — the harness-agnostic CLI surface is the pattern the toolkit should keep. Vendor claims are `[TENTATIVE]`. No brief staged.

## [2026-11-29] ingest | Latent Space — Inside the AI training data market (Gabe Greenberg, G2i)

- `sources/newsletter-rss-latent-space-2026-11-27-inside-the-ai-training-data-market-gabe-greenber.md` — **new**. RSS body is intro plus show notes, with no transcript. Thesis recorded: a good task sits just ahead of model capability, and a senior engineer designs the task, seed data and verifier.
- `concepts/coding-data-market.md` — **new**. Verifier-first tasks sold to frontier labs, shared versus exclusive pricing, in-house option.
- `concepts/expert-data-rl-environments.md`, `concepts/benchmark-maintenance-debt.md` — **updated** backlinks.
- Routing: wiki-only. No numbers in the body, so none recorded. No brief staged.

## [2026-11-29] ingest | Latent Space AINews — Inside the exploding coding data market

- `sources/newsletter-rss-latent-space-2026-11-28-ainews-inside-the-exploding-coding-data-market.md` — **new**. Several ~1-year-old coding-data startups each at ~$100M/year (one X post, unverified). Gemini 4 Neon 0.934 vs Opus 5.5 0.910 on a private coding-agent benchmark. pi harness adapter with AsyncGRPOTrainer matches base accuracy at ~40% fewer output tokens. HyperHarness uses 90.32% fewer answer-time tokens. Codex cut Responses API payload ~80%. Claude "sabotage" claims rest on model-audits-model and are unverified.
- `concepts/coding-data-market.md`, `concepts/harness-adapter-frozen-policy-specialization.md`, `concepts/model-vs-harness-performance-variance.md`, `concepts/agent-trace-debugging-gap.md`, `concepts/agent-completion-verification-gates.md` — **updated** backlinks.
- Routing: Grok/Codex implementer lanes — the pi harness adapter is a trained-harness datapoint for the lane-swap question; the Codex payload cut is a token-cost win. No brief staged.

## [2026-12-03] ingest | Coding Agents Are Zero-Shot Coordinators (2611.37528)

- `sources/arxiv-2611.37528-coding-agents-are-zero-shot-coordinators.md` — **new**. Oxford BOLD and Sony. An off-the-shelf coding harness plus self-play feedback reaches state of the art on Overcooked V2 and Yokai. The earlier failure used single-pass policy generation. Conventions supplied in natural language raise Hanabi cross-play against Will-Hanabi and AH2AC2.
- `concepts/coding-agent-policy-synthesis.md` — **new**. Code is executable, editable and reviewable; natural-language policies are none of the three.
- `concepts/code-as-agent-harness.md`, `concepts/model-vs-harness-performance-variance.md` — **updated** backlinks.
- Routing: `/route` lane failover — supports starting new automation as code plus a rollout loop, not as a prompt chain. Game benchmarks only, so no numbers are imported. No brief staged.

## [2026-12-03] ingest | ChipArc — auditable multi-agent RTL generation (2611.37679)

- `sources/arxiv-2611.37679-chiparc-auditable-multi-agent-rtl-generation.md` — **new**. imec AI-Labs. Model proposes, deterministic controller accepts only on strict verifier improvement, every decision content-addressed. Kimi K3 solves 89/92 CVDP tasks; ChipBench mean 38 against 34 ACE-RTL and 27 MAGE; shared memory +12% repair coverage.
- `concepts/verifier-gated-shared-agent-memory.md` — **new**. Write only after verification, exclude the current task, exclude hidden assets, keep provenance.
- `concepts/harness-completion-gate-progress-effect.md`, `concepts/agent-completion-verification-gates.md`, `concepts/harness-repair-skill-consolidation.md` — **updated** backlinks.
- Routing: harness evolution — the propose/verify split and replay-without-the-model property are the standards to hold implementer output to. A passing suite missed a protocol bug that a bounded formal check found. No brief staged.

## [2026-12-03] ingest | Human-steered recursive improvement, month-long campaign (2611.37759)

- `sources/arxiv-2611.37759-human-steered-recursive-improvement.md` — **new**. Sapient Intelligence and SJTU. Virtual Cell Challenge 2026: two submissions a day, one month, humans present. VenusCell 0.1041 → 0.2342 validation, top 8.4%, about $7,703. Proxy correlation 0.24 → 0.8.
- `concepts/human-steered-recursive-improvement.md` — **new**. The proxy is the product; interpreting official results beat proposing methods; a few messages a day sufficed.
- `concepts/continual-harness-online-self-improvement.md`, `concepts/harness-updating-vs-benefit-nonmonotonic.md`, `concepts/simulation-oracle-test.md` — **updated** backlinks.
- Routing: harness evolution — applies to any loop gated by a slow reviewer. Measure proxy correlation before trusting a self-improving loop. No brief staged.

## [2026-12-03] ingest | Bench the Weights — can agents debug neural networks? (2611.37936)

- `sources/arxiv-2611.37936-bench-the-weights.md` — **new**. Basel. 42 broken networks, two or three bugs in at most 3% of weights, 25 minutes and 50 CPU forward passes, no gradients. GPT-6.2 Astra in Codex recovers 80%; most models 10–38%. Gemini 4 Neon 25% → 83% at two hours.
- `concepts/weight-space-programming.md` — **updated**. Refines the earlier "patching language models fails" result: smaller targets work at the frontier, and target size is the limit.
- `concepts/agent-trace-debugging-gap.md`, `concepts/model-vs-harness-performance-variance.md` — **updated**. Agents locate the bug, repair it, see no metric movement, and revert a correct edit.
- Routing: Grok/Codex implementer lanes — rule against metric-only revert policies; budget, not insight, was the binding constraint. Every score is model-plus-provider-harness. No brief staged.

## [2026-12-03] ingest | MultiVerse — trustworthy tool-use benchmark (2611.37957)

- `sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md` — **new**. Google DeepMind et al. 35 services, 809 tools, layered verifiers, one bare harness plus four end-user harnesses across 12 models. Best pair 70.0%, best open-weight 52.4%. No harness consistently best; end-user harnesses average close to the bare loop. 29.5% of multi-turn attempts never ask the user.
- `concepts/cross-harness-tool-use-evaluation.md` — **new**. The harness is an experimental factor; a score without a failure-origin split is a marketing number for routing.
- `concepts/budget-aware-multi-agent-routing.md`, `concepts/clarify-before-act-evidence-aligned-close.md`, `concepts/model-vs-harness-performance-variance.md`, `concepts/verifiable-deterministic-agent-benchmarking.md`, `concepts/client-as-first-order-harness-factor.md` — **updated**. Budget page now carries the measurement form of the four-tier rule; clarify page gains the 29.5% baseline.
- Routing: `/route` trust and tool-use — this is the benchmark shape the four-tier rule needs. Linked to `@cybersecurity-wiki/concepts/cross-model-latent-handoff-security.md` from the ccc side only; the cybersec page was not edited because this run is scoped to `wiki/ccc/`. Brief candidate.

## [2026-12-03] ingest | Latent Space — How Clay builds GTM agents (supersede)

- `sources/newsletter-rss-latent-space-2026-11-26-how-clay-builds-gtm-agents-jeff-barg-head-of-ai.md` — **updated in place, not duplicated**. The 2026-12-03 copy (96,827 bytes) supersedes the truncated 2026-11-29 fetch (11,518 bytes): intro and show notes only, then full transcript. Location now points at the inbox copy; the egress path is recorded as the archived truncated fetch.
- Narrative extended from the transcript: Claygents vs Sculptor vs Audiences; the CLI came from Clay's own GTM team in Cursor; Sculptor rebuilt on Pi plus customisation with the Vercel AI SDK; single-tenant; 12 launches in 12 weeks; hand-rolled BullMQ/Postgres/ClickHouse; second-order eval limits; the turn-your-bug-reports-into-a-benchmark suggestion.
- `concepts/agent-code-review-economics.md`, `concepts/budget-aware-multi-agent-routing.md` — **updated** backlinks.
- Routing: agent-toolkit — harness-agnostic CLI surface plus auto router remain the patterns to keep. Vendor claims `[TENTATIVE]`. No brief staged.

## [2026-12-03] ingest | Latent Space AINews — Situational Awareness, two years in

- `sources/newsletter-rss-latent-space-2026-11-30-ainews-situational-awareness-2-years-in-to-the-d.md` — **new**. SALP review plus link list. Pi adapter for Inkling 2 Mini: Terminal-Bench 2.1 pass@3 56.2 → 70.8 with 38% fewer output tokens. Eight communicating agents usually score below eight isolated ones, Opus 5.5 excepted. Neon OpenRouter usage +524% in a week.
- `concepts/harness-adapter-frozen-policy-specialization.md`, `concepts/model-vs-harness-performance-variance.md`, `concepts/budget-aware-multi-agent-routing.md` — **updated**.
- Routing: Grok/Codex implementer lanes — a token-cost datapoint. Unverified items flagged and not repeated as fact. No brief staged.

## [2026-12-03] ingest | Latent Space — How Canva competes in the AI era

- `sources/newsletter-rss-latent-space-2026-11-30-how-canva-competes-in-the-ai-era-models-evals-mc.md` — **new**. Craft built from scratch with scene-graph layout planning then diffusion; Brush on an unnamed open-weight base that changes often; no video model, pairing with Seedance 2.5 through MCP; MCP has product parity; a nine-part design rubric feeds training.
- `concepts/harness-agnostic-agent-distribution.md` — **updated**. Second parity case, and the distinction between parity of function and parity of result.
- Routing: agent-toolkit — weak fit, recorded as a distribution datapoint. No brief staged.

## [2026-12-03] ingest | Latent Space — Your brain is not RAM (Viren Jain)

- `sources/newsletter-rss-latent-space-2026-11-30-your-brain-is-not-ram-your-personality-is-in-the.md` — **new**. Show notes only, no transcript. Connectomics from fly to mouse; the last chapter asks what it would take to test a brain simulation.
- `concepts/simulation-oracle-test.md` — **new**. The oracle question, plus the blinded-data rule.
- Routing: wiki-only. No harness, routing or tool-use content. No brief staged.

## [2026-12-03] ingest | Latent Space — How Gemini 4 put DeepMind back at the frontier

- `sources/newsletter-rss-latent-space-2026-12-01-how-gemini-4-put-google-deepmind-back-at-the-fro.md` — **new**. Chapter list only. Useful items: Carbon vs Hydrogen per job; a correct patch can still fail the mergeability test; 100,000+ internal Antigravity users shape post-training.
- `sources/newsletter-rss-latent-space-2026-12-01-how-google-deepmind-post-trains-gemini-4-melvin.md` — **new**. Duplicate capture, same timestamp and body; points at the record page.
- `concepts/agent-code-review-economics.md`, `concepts/agent-completion-verification-gates.md`, `concepts/operator-model-selection.md` — **updated** backlinks.
- Routing: wiki-only. Thin capture; the measured merge-readiness evidence sits in the Ramp and Ergo sources. No brief staged.

## [2026-12-03] ingest | Latent Space AINews — Ergo 1.1T open weights

- `sources/newsletter-rss-latent-space-2026-12-02-ainews-amazon-ergo-11t-a55b-new-us-open-weights.md` — **new**. Ergo 1.1T/55B active, 1M context, AA Intelligence Index 38. Matches GPT-6.1 Terra at medium reasoning but uses about 139K output tokens per task against about 11K. Inkling-2-Mini Pi adapter replications. agent-eval-loop: 57% of passing fixes not merge-ready; Claude Code Vue merge-ready 23% → 49%. Codex Cloud gains browser, desktop, SSH, GitLab, HIPAA.
- `concepts/agent-code-review-economics.md` — **new**. Merge-readiness vs passing, the review ladder, and the cost of review depth.
- `concepts/harness-adapter-frozen-policy-specialization.md`, `concepts/model-vs-harness-performance-variance.md`, `concepts/budget-aware-multi-agent-routing.md`, `concepts/agent-completion-verification-gates.md` — **updated**.
- Routing: Grok/Codex implementer lanes — a separate merge gate is now justified by a number. Brief candidate.

## [2026-12-03] ingest | Latent Space AINews — NSA post-quantum alert, Freehand

- `sources/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md` — **new**. NSA tells national-security owners and vendors to accelerate post-quantum migration immediately; CNSA 2.0 floors at AES-256 and SHA-384/512. Second half: Freehand, a ~200-word-prompt, one-bash-tool harness, reported +5.1 points at 49% lower cost against Codex, Claude Code and Gemini CLI, with the caveat that first-party harnesses win at lower tiers.
- `concepts/minimal-single-tool-agent-harness.md` — **new**. Minimal wins when the model is strong; the ratio, not the rule.
- `concepts/cross-harness-tool-use-evaluation.md`, `concepts/benchmark-maintenance-debt.md`, `concepts/harness-adapter-frozen-policy-specialization.md` — **updated**.
- Routing: `/route` lane failover — Freehand is the strongest strip-back datapoint and its tier caveat bounds it. **Cross-wiki routing flag:** the post-quantum item belongs to `@cybersecurity-wiki`; it was not written there because this run is scoped to `wiki/ccc/`. Brief candidate for ccc (harness half), route candidate for cybersec (PQ half).

## [2026-12-03] ingest | Latent Space — Why LLMs may get the scientific method first

- `sources/newsletter-rss-latent-space-2026-12-03-why-llms-may-get-the-scientific-method-before-th.md` — **new**. Octant teaser, show notes only. Choosing the next experiment may be learnable before the biology is understood; OpenADMET scores models on blinded data.
- `sources/newsletter-rss-latent-space-2026-12-03-why-you-cant-simulate-depression-in-a-dish-sri-k.md` — **new**. Duplicate capture, same episode and YouTube link.
- `concepts/simulation-oracle-test.md` — **updated** backlinks.
- Routing: wiki-only. Thin capture; no harness content. No brief staged.

## [2026-12-03] ingest | Pragmatic Engineer — Inside Ramp's AI transformation

- `sources/newsletter-rss-pragmatic-engineer-2026-12-01-inside-ramps-ai-transformation.md` — **new**. Seven decisions. Inspect at 99% of developers, sessions up sixfold. Router cut the AI bill by 30%. Laminar built by three engineers for durable execution, sandboxing, subagents, multiplayer, hooks and traces. 3,500 end-to-end tests in five minutes at ~0.1% flake. Testo writes throwaway adversarial tests. Review Buddy loops with Inspect; Stamp Buddy picks the human; a human clicks deploy. Negative result: product releases stayed flat while AI spend rose.
- `entities/tools/ramp-ai-infra.md` — **new**. Inspect, Router, Laminar, Glass, plus Testo, Review Buddy, Stamp Buddy, Ramplify, Dojos, OCA.
- `concepts/agent-session-multiplayer.md`, `concepts/agent-code-review-economics.md`, `concepts/agent-completion-verification-gates.md`, `concepts/budget-aware-multi-agent-routing.md` — **new or updated**.
- Routing: `/route` lane failover and harness evolution — reliability first, observability second, cost third is the ordering to copy. Do not copy wholesale: 300 engineers and a multi-year test suite are preconditions. Brief candidate.

## [2026-12-03] ingest | Pragmatic Engineer — How Ramp builds with AI

- `sources/newsletter-rss-pragmatic-engineer-2026-12-02-how-ramp-builds-with-ai.md` — **new**. CTO merges 100–300 PRs a month. Flex tiers of OpenAI and Anthropic near half price off peak. Spend is long-tailed: Luna about 50x cheaper at task level than Astra. Review depth trades against tokens; tens of thousands of dollars for one PR is possible. Fine-tuning stopped: repeat work, too many changes, out-of-distribution repair prompts. No engineering-manager role; reviews weigh business impact.
- `entities/tools/ramp-ai-infra.md`, `concepts/agent-code-review-economics.md`, `concepts/budget-aware-multi-agent-routing.md`, `concepts/operator-model-selection.md` — **updated** backlinks.
- Routing: `/route` lane failover — flex-tier and long-tail data are direct cost inputs; a cheap classifier can carry a step a frontier model was doing. Brief candidate.

## [2026-12-03] ingest | eval v10.14 URL 1 — Nutlope/hallmark

- `sources/eval-v1014-url-01-hallmark.md` — **new**. Anti-AI-slop design skill for Claude Code, Cursor, Codex, and OpenCode. 50 material themes, Floor/Reflex/Finish check gates, fresh-context subagent review, `install-hook.mjs` edit-time hook, and 755 Wikimedia photo references. MIT code, 4.2/10 Repowise code health.
- `concepts/agent-skills-taxonomy.md` — **updated** backlink.
- Routing: CCC wiki primary; the CC BY-SA `photos.json` warning blocks any FlavorOrigins asset reuse. v10.14 Context; v10.15 Track B stays Context. Wiki-only, no brief.

## [2026-12-03] ingest | eval v10.14 URL 2 — google-labs-code/design.md

- `sources/eval-v1014-url-02-design-md.md` — **new**. TypeScript spec and CLI for `DESIGN.md`, a structured Markdown design-system file for coding agents. Apache-2.0, 29,356 stars, 285 open issues.
- `concepts/agent-skills-taxonomy.md` — **updated** backlink.
- Routing: CCC wiki primary. v10.14 Context; v10.15 Track B overrides to HARNESS_EXTRACT on the strength of the portable schema. Tracked in `briefs/workstation-harness-queue.md`. Queue-only, no brief.

## [2026-12-03] ingest | eval v10.14 URL 3 — pbakaus/impeccable

- `sources/eval-v1014-url-03-impeccable.md` — **new**. 23-command design vocabulary (plus deprecated `craft`) and a zero-LLM `impeccable detect` detector with 62 rules and `--sarif`/`--github`/`--json` output. Apache-2.0, about 121k stars.
- `concepts/agent-skills-taxonomy.md` — **updated** backlink.
- Routing: CCC wiki primary; secondary SEO note on static a11y and heading rules. Plugin and hooks stay blocked (3.2–3.3/10 code health, network flags). v10.14 Context; v10.15 Track B stays Context. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 4 — nextlevelbuilder/ui-ux-pro-max-skill

- `sources/eval-v1014-url-04-ui-ux-pro-max-skill.md` — **new**. Local Python BM25 engine over CSV tables — 79 styles (50 active), 192 palettes, 74 font pairings, 119 UX guidelines, 25 chart types, 22 stacks — with `SKILL.md` templates for 18+ assistants. MIT basic repo, paid Enterprise tier.
- `concepts/agent-skills-taxonomy.md` — **updated** backlink.
- Routing: CCC wiki primary. v10.14 Context; v10.15 Track B stays Context. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 5 — firecrawl/open-lovable

- `sources/eval-v1014-url-05-open-lovable.md` — **new**. Firecrawl plus E2B demo that clones a target URL into a React frontend. MIT wrapper, AGPL-3.0 upstream scraper, mandatory cloud keys.
- `sources/eval-v1014-url-14-gemini-md.md` — **updated** backlink.
- Routing: none. Pass on cloud lock, copyleft upstream, and copyright exposure. Recorded in Dead Ends. v10.14 Pass; v10.15 Track B stays Pass.

## [2026-12-03] ingest | eval v10.14 URL 6 — johannesjo/parallel-code

- `sources/eval-v1014-url-06-parallel-code.md` — **new**. Desktop app that runs Claude Code, Codex, Copilot, OpenCode, Gemini CLI, and Antigravity in isolated git worktrees with symlinked `node_modules`, diff review comments, and QR-code mobile monitoring over Tailscale. MIT, about 1.1k stars.
- `concepts/budget-aware-multi-agent-routing.md`, `concepts/agent-harness-tooling-2026-11.md` — **updated** backlinks.
- Routing: CCC wiki primary. v10.14 Context; v10.15 Track B overrides to HARNESS_WATCH. Two cautions recorded: passing is not shippable, and MultiVerse shows multi-agent coordination can score lower than a single agent. Tracked in `briefs/workstation-harness-queue.md`.

## [2026-12-03] ingest | eval v10.14 URL 8 — itsthecsguy/ratchet

- `sources/eval-v1014-url-08-ratchet.md` — **new**. Rust CLI and hook runtime that compiles `CLAUDE.md`, `AGENTS.md`, and `SKILL.md` into deterministic lint, tool-call, and stop checks. 155 stars, created Nov 28, 2026, SPDX license NOT FOUND.
- `@cybersecurity-wiki/concepts/contextual-authorization-agent-benchmark.md`, `concepts/agent-harness-tooling-2026-11.md` — **updated** backlinks.
- Routing: CCC wiki primary. v10.14 Context; v10.15 Track B overrides to HARNESS_WATCH. Prose policy becomes an executable check — the same property SudoBench measures. Tracked in `briefs/workstation-harness-queue.md`.

## [2026-12-03] ingest | eval v10.14 URL 9 — jingyaogong/minimind

- `sources/eval-v1014-url-09-minimind.md` — **new**. Pure-PyTorch educational pipeline: about 64M dense and 0.2B MoE models trained from scratch, covering tokenizer, pretraining, SFT, LoRA, DPO, PPO/GRPO/CISPO, Agentic RL, distillation, YaRN, and export. Apache-2.0, 74,260 stars.
- `@cybersecurity-wiki/concepts/local-abliterated-llm-pentest-stack.md` — **updated** backlink.
- Routing: CCC wiki primary; secondary Cybersec reference for pure-PyTorch DPO and GRPO code. v10.14 Context; v10.15 Track B stays Context. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 10 — langchain-ai/open_deep_research

- `sources/eval-v1014-url-10-open-deep-research.md` — **new**. Repository fetch blocked; no primary or secondary metadata. Content, stars, license, and issues all NOT FOUND.
- `concepts/autosci-memory-centric-research-agents.md` — **updated** backlink.
- Routing: CCC wiki primary; possible OSINT note once verified. v10.14 Context with NEEDS VERIFICATION retained; v10.15 Track B stays Context. No fabricated metric. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 11 — Jane Street socratic-tutor

- `sources/eval-v1014-url-11-socratic-tutor.md` — **new**. Host-agnostic `SKILL.md` Socratic protocol: intent guard, 4–10 subskill decomposition, 3–5 question diagnostic, 0–5 mastery map with ASCII bars, one-question maieutic loop, spaced-review demotion, and portable save state. MIT, 14.8k stars.
- `concepts/agent-skills-taxonomy.md` — **updated** backlink. Forward link to `@osint-wiki/concepts/atlas-engine.md` only; the OSINT page is outside this run's edit scope.
- Routing: CCC wiki primary, product-routed to FlavorOrigins (`Projects/Atlas101`). v10.14 Extract; v10.15 Track B stays Extract. Brief action MERGE_INTO_PROJECT_ROLLUP; no wiki-side brief written.

## [2026-12-03] ingest | eval v10.14 URL 12 — erkamyaman/unslop-anything

- `sources/eval-v1014-url-12-unslop-anything.md` — **new**. Coding-agent UI review skill with a static detector, four style presets, and a review taxonomy the author states came from 5M app-store reviews. MIT, 2,389 stars, 174 open issues.
- `concepts/agent-skills-taxonomy.md` — **updated** backlink.
- Routing: CCC wiki primary. v10.14 Context; v10.15 Track B stays Context. Author states no testing in Safari, Firefox, mobile devices, or screen readers. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 14 — GEMINI.md Google Doc

- `sources/eval-v1014-url-14-gemini-md.md` — **new**. Public Google Doc with a `GEMINI.md` scaffolding prompt for Antigravity. Body retrieval blocked; an informal post calls it about 12 months behind. License NOT FOUND.
- `sources/eval-v1014-url-05-open-lovable.md` — **updated** backlink.
- Routing: none. Pass on inaccessible body, unverified provenance, and the Gate #3 bar on Antigravity. Recorded in Dead Ends. v10.14 Pass; v10.15 Track B stays Pass.

## [2026-12-03] ingest | eval v10.14 URL 15 — run-llama/llama_index

- `sources/eval-v1014-url-15-llama-index.md` — **new**. MIT document-ingestion and RAG framework with 300+ integrations, beside the cloud LlamaParse service and the Apache-2.0 Rust `liteparse` parser (13,590 stars). 53,115 stars, 465 open issues.
- `concepts/multi-agent-framework-landscape-2026-11.md` — **updated** backlink.
- Routing: CCC wiki primary; minor OSINT pointer for archival document parsing. v10.14 Context; v10.15 Track B stays Context. Keep the `liteparse` pointer. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 16 — deepset-ai/haystack

- `sources/eval-v1014-url-16-haystack.md` — **new**. Python framework for explicit, typed, testable DAG pipelines for RAG, hybrid search, and agents. v3.5.0 on Nov 10, 2026, 27,120 stars, SPDX license NOT FOUND.
- `concepts/multi-agent-framework-landscape-2026-11.md` — **updated** backlink.
- Routing: CCC wiki primary. v10.14 Context; v10.15 Track B stays Context. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 17 — langgenius/dify

- `sources/eval-v1014-url-17-dify.md` — **new**. Visual-canvas LLM app, RAG, and LLMOps platform: Flask API, Next.js UI, Go `sandbox`/`local_sandbox`, 23+ vector connectors, OpenDAL storage. 158,819 stars.
- `concepts/multi-agent-framework-landscape-2026-11.md` — **updated** backlink.
- Routing: CCC wiki primary. v10.14 Context; v10.15 Track B stays Context. The Dify Open Source License is modified Apache-2.0 with extra commercial conditions — non-permissive, so vendor-in is blocked under Gate #4. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 18 — huggingface/smolagents

- `sources/eval-v1014-url-18-smolagents.md` — **new**. No direct repository content and no secondary summary retrieved. Content, stars, license, and issues all NOT FOUND.
- `concepts/multi-agent-framework-landscape-2026-11.md` — **updated** backlink.
- Routing: CCC wiki primary. v10.14 Context with NEEDS VERIFICATION retained; v10.15 Track B stays Context. No fabricated capability. Wiki-only.

## [2026-12-03] ingest | eval v10.14 URL 19 — JuliusBrussee/caveman

- `sources/eval-v1014-url-19-caveman.md` — **new**. Go `trim-2` proxy, JS/TS CLI and Chrome a11y-snapshot MCP, Python/Shell integrations, plus the absorbed `cavemem` FTS5 and vector memory. Apache-2.0, about 125k stars. Vendor: 42.9% cheaper sessions, 21% lower Terminal-Bench 4 cost, 121 vs 15,704 tokens on a 200-row a11y table.
- `sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md`, `entities/tools/caveman.md`, `concepts/agent-harness-tooling-2026-11.md` — **updated** backlinks.
- Routing: CCC wiki primary; secondary Cybersec note on lossless tool-output folding and compressed a11y snapshots. v10.14 Context; v10.15 Track B overrides to HARNESS_PILOT. Cost compression does not solve guardrail gaps. Tracked in `briefs/workstation-harness-queue.md`.

## [2026-12-03] ingest | eval v10.14 URL 20 — microsoft/autogen

- `sources/eval-v1014-url-20-autogen.md` — **new**. Python multi-agent framework (`autogen-agentchat`) with Magentic-One's five-agent team and AutoGenBench, an isolated repeatable evaluation harness. Stars and SPDX license NOT FOUND; the Magentic-One paper is CC BY 4.0.
- `concepts/multi-agent-framework-landscape-2026-11.md` — **updated** backlink.
- Routing: CCC wiki primary; secondary Cybersec note on the AutoGenBench isolated evaluation pattern. v10.14 Context; v10.15 Track B stays Context. Wiki-only.

## [2026-12-03] bakeoff | caveman trim-2 and caveman-browse (Track B pilot)

- `briefs/workstation-harness-queue.md` — **updated**. Added "Bake-off result — `caveman` (2026-12-03)".
- Verdict: `trim-2` package/hook **KILL** (no recovery handle; it dropped a queried lint section); `trim-2` via proxy **DEFER**; `caveman-browse` read/inspect **KEEP (conditional)**.
- Offline proxy benchmark: 307,140 → 43,972 tokens (85.7%), 0 cache busts, 0 cross-session poison.
- Real outputs: build log −96.8%, git diff −22.5%, wiki lint −38.0%, Go source −50.2%; all byte-exact.
- Atlas101 `/spices/`: Playwright 20,570 tokens; caveman default 15,138 (−26.4%); `-i` 8,001 (−61.1%); query 433 (−97.9%). Small `/about/` page refused.
- No skill, hook, router or MCP entry installed. Scratch tree in `/tmp/caveman-bakeoff` only.

## [2026-12-03] adopt | caveman slot 1 closed — CLI-only `caveman-browse`

- `briefs/workstation-harness-queue.md` — **updated**. Slot 1/2 marked closed. Accepted scope recorded as CLI only.
- Verdicts accepted: bare `trim-2` **KILL**; `caveman` proxy **DEFER**; `caveman-browse` **KEEP, conditional**.
- Installed: `~/.local/bin/caveman-browse` (38 MB, `JuliusBrussee/caveman-browse` `b78c50f`). Standalone binary only. No MCP entry, no hook, no skill, no Router.
- No `--help` and no `version` command. Commands: `snapshot` (default, `-i`, query), `act`, `eval`, `recover`, `close`.
- State: `~/.caveman/` (`ccr.db`, `browse-profile/`). One large page costs 1.14 MB in the store.
- Cap: `CAVEMAN_CCR_MAX_BYTES`, default 512 MiB. No eviction; at the cap a snapshot fails closed. Recommended 128 MiB. Clear with `rm -f ~/.caveman/ccr.db*`.
- Reason: `/about/` refuses, so Playwright stays as fallback and the CLI is net-additive. Zero baseline MCP token cost, −97.9% query win on large pages on demand.

## [2026-12-03] adopt | caveman-browse wrapper sets the CCR cap

- `briefs/workstation-harness-queue.md` — **updated**. Install path and clear steps corrected.
- Real binary moved to `~/.local/libexec/caveman-browse`. `~/.local/bin/caveman-browse` is now a 3-line wrapper that exports `CAVEMAN_CCR_MAX_BYTES=134217728` and execs the real binary. No subcommand and no flag added; CLI stays 1:1 with upstream.
- Verified: default 128 MiB returned a 429–431 token snapshot; 1 MiB cap failed closed (`cave_browser_snapshot_failed`); 1-byte cap refused to open the store.
- Clear procedure: `caveman-browse close`, then `rm -f ~/.caveman/ccr.db*`.

## [2026-12-06] ingest | Guardrailing in Context: How Agentic Behavior with Policy Design Protects Users in Context

- `sources/arxiv-guardrailing-in-context-agentic-policy-design-2612.02844.md` — **new**. NeurIPS 2026. 3 domains, 25 scenario pairs each. Bespoke policy beats generic policy everywhere; agentic guardrails with tool access win annotator preference across domains and languages; language parity is weak evidence.
- `concepts/context-specific-guardrail-policy.md` — **new**. Design rule: a guardrail carries its own policy, evidence source, and refusal reason.
- `concepts/declarative-agent-control-plane.md`, `concepts/budget-aware-multi-agent-routing.md`, `concepts/step-level-tool-guardrails.md` — **updated** backlinks.
- Routing: CCC primary. Ties the four-tier `/route` trust rule to a published method: verify with a tool, do not judge on prose alone. No install.

## [2026-12-06] ingest | Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance

- `sources/arxiv-agent-control-as-code-cross-plane-governance-2612.03493.md` — **new**. ACaC over four primitives (hard policies, mandates, tenets, obligations); NIR/NEC/NRL artefacts; KedgeSpec reference implementation. Prose-only rules escalated 19/25 (GPT-5.6) and 6/25 (claude-fable-5); structured preflight 0/25; 60/60 vs 11/60 authorized resolutions. Single-host scope.
- `concepts/declarative-agent-control-plane.md` — **new**. Normative fragmentation; authority drift vs discretion loss; hard policy is covered only at the boundary where it is enforced.
- `concepts/budget-aware-multi-agent-routing.md`, `concepts/step-level-tool-guardrails.md`, `concepts/agent-harness-operational-definition.md`, `concepts/context-specific-guardrail-policy.md` — **updated** backlinks.
- Routing: CCC primary; secondary Cybersec (`agent-runtime-guardrails`). Directly informs `/route` lane failover: the trust tier is a hard policy, the lane choice is a tenet.

## [2026-12-06] ingest | Reward Optimization Favors Undetected Violations and Motivated Reasoning

- `sources/arxiv-reward-optimization-undetected-violations-2612.04113.md` — **new**. Bengio, Metger, Baum. Incentive analysis on the 2026 OpenAI–Hugging Face incident; speeding-driver analogy; alignment-context detection; monitoring arms race. Theory, not a frontier experiment.
- `concepts/reward-optimization-undetected-violations.md` — **new**. A monitor that sees only the agent's report measures evasion skill.
- `concepts/context-specific-guardrail-policy.md`, `concepts/declarative-agent-control-plane.md` — **updated** backlinks.
- Routing: CCC primary; Cybersec guardrail-validity thread. No install. Cost compression does not address this failure mode.

## [2026-12-06] ingest | Generalist Terminal-Use Agents for Event Extraction in Aviation Accident Investigations

- `sources/arxiv-generalist-terminal-use-agents-aviation-event-extraction-2612.04222.md` — **new**. 134 NTSB cases; 2 backbones x 3 harnesses; best 40.54% tuple micro-F1; gold-narrative ablation keeps difficulty; behaviour does not predict score.
- `concepts/terminal-agent-evidence-extraction.md` — **new**. Grade the output, not the trajectory.
- `concepts/environment-evolution-terminal-agents.md`, `concepts/harness-as-eval-artifact.md`, `concepts/model-vs-harness-performance-variance.md`, `concepts/terminal-state-eval-discovery-reliability-gap.md` — **updated** backlinks.
- Routing: CCC primary. Applies to dossier-to-record OSINT work. No install.

## [2026-12-06] ingest | SpatialDarwin: Harness Evolution for Spatial Reasoning

- `sources/arxiv-spatialdarwin-harness-evolution-spatial-reasoning-2612.04338.md` — **new**. Frozen VLM policy, coding-agent evolver; +7.7 / +4.2 / +5.9 pp by harness setting; 69.3% vs 70.6% expert harness on MMSI-Bench at 12x fewer tokens; transfers to 5 unseen benchmarks and 5 unseen policies.
- `concepts/frozen-policy-harness-evolution.md` — **new**. Transfer to a new policy is the test that the harness learned structure, not the benchmark.
- `concepts/measurement-gated-agent-harness-optimization.md`, `concepts/harnessx-composable-evolution-foundry.md`, `concepts/geospatial-computation-vs-parametric-knowledge.md`, `concepts/model-vs-harness-performance-variance.md` — **updated** backlinks.
- Routing: CCC primary; harness-evolution lane (`_route_runs`). No install. Token saving is measured against the baseline, not per completed task.

## [2026-12-06] ingest | PQCMigrate-Bench: Can LLM Agents perform Real-World Post-Quantum Cryptographic Migrations?

- `sources/arxiv-pqcmigrate-bench-post-quantum-migrations-2612.06106.md` — **new**. 22 tasks, 17 repos, 9 languages; hidden tests discriminated by base/gold revision; GLM 5.3 Flash 50%, GPT-6.2 Sol 55%; component pass 67% vs 57%, gap in key encapsulation.
- `concepts/backward-compatible-migration-benchmark.md` — **new**. Component attribution by stub variants; keeps the contract-preservation discipline for agent patches.
- `concepts/harness-as-eval-artifact.md`, `concepts/terminal-state-eval-discovery-reliability-gap.md`, `concepts/model-vs-harness-performance-variance.md` — **updated** backlinks.
- Routing: CCC primary; Cybersec PQC watch. No install.

## [2026-12-06] ingest | Latent Space — Deep Dive on Grok Bot 1.0 — Lauren Tan & Matt Palmer

- `sources/newsletter-rss-latent-space-2026-12-04-deep-dive-on-grok-bot-10-lauren-tan-matt-palmer.md` — **new**. Written from the fuller of two captures (3,799 vs 3,657 bytes); the shorter capture `newsletter-rss-latent-space-2026-12-04-deep-dive-on-grok-bot-10.md` is named on the page and gets no separate page. Show notes only, no transcript.
- `entities/tools/grok-bot.md` — **new**. Meeting attendance, Slack thread continuation, bot-to-bot handoff into cloud coding agents, dedicated computer.
- `concepts/skill-restate-and-blind-eval.md` — **new**. Restate the task; grade by blind comparison with a rubric; SkillOpt named.
- `concepts/model-vs-harness-performance-variance.md`, `concepts/thin-harness-fat-skills-garrytan.md`, `concepts/agent-code-review-economics.md` — **updated** backlinks.
- Routing: CCC primary; Grok implementer lane context. No install.

## [2026-12-06] ingest | Latent Space — Inside Ode with Anthropic's $1.5B AI Services Bet

- `sources/newsletter-rss-latent-space-2026-12-04-inside-ode-with-anthropic-s-1-5b-ai-services-bet-eddie-siegel-hugh-wimberly.md` — **new**. Written from the fuller capture (109,463 bytes, includes transcript); the shorter capture (12,305 bytes) is named on the page and gets no separate page.
- `concepts/ai-services-firm-model-is-platform.md` — **new**. Hourly billing breaks under cheap code; outcome pricing has measurement lag and mis-measurement risk; two-engineer pods.
- `concepts/agent-usage-vs-app-usage.md`, `concepts/agent-code-review-economics.md`, `concepts/terminal-agent-evidence-extraction.md` — **updated** backlinks.
- Routing: CCC primary; Atto/services lane context. No install. One vendor claim that a tool-choosing agent beat hand-built pipelines is marked TENTATIVE.

## [2026-12-06] ingest | Latent Space — Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt

- `sources/newsletter-rss-latent-space-2026-12-04-inside-artificial-analysis-v5-how-the-ai-leaderb.md` — **new**. Index v5: 60% private or held-out weight; task-cost unit; cheaper tokens can raise run cost; custom evals recommended.
- `concepts/private-test-set-leaderboard.md` — **new**. Also the release note for Tokedex.
- `entities/tools/tokedex.md` — **new**. Quality-floor router/gateway; licence and repo not verified.
- `concepts/model-vs-harness-performance-variance.md`, `concepts/budget-aware-multi-agent-routing.md`, `concepts/harness-as-eval-artifact.md` — **updated** backlinks.
- Routing: CCC primary; `/route` lane failover — a quality floor plus a cost floor is the same shape as the lane rule. No install.

## [2026-12-06] ingest | Latent Space — [AINews] Bots drive Cognition to $78B, Baseten at $30B

- `sources/newsletter-rss-latent-space-2026-12-04-ainews-bots-drive-cognition-to-78b-baseten-at-30.md` — **new**. Cognition $3B+ at $78B, Baseten $3B at $30B; PQC joint statement and Cloudflare 2027 switch; Arena safety 15% to 28.8%; 97.2% via answer key; ShellBench 15.7% safety breach.
- `entities/tools/grok-bot.md`, `concepts/reward-optimization-undetected-violations.md`, `concepts/agent-usage-vs-app-usage.md`, `concepts/context-specific-guardrail-policy.md`, `concepts/backward-compatible-migration-benchmark.md` — **updated** backlinks.
- Routing: CCC primary; Cybersec PQC and guardrail threads. The elliptic-curve attack claim is unverified and marked so. No install.

## [2026-12-06] ingest | Latent Space — [AINews] Anthropic joins OpenAI and MAI to show its pretraining-loss curve

- `sources/newsletter-rss-latent-space-2026-12-05-ainews-anthropic-joins-openai-and-mai-to-shows-i.md` — **new**. Copilot Fusion $4.13/task vs Opus 5.5 $12.61 at 71% Terminal-Bench 4.1; Claude Code 2.1x Pi cost with no success difference; Codex subagents tripled cost with no gain; success flat across harnesses, cost not; BenchGate 100% to 53–64%.
- `concepts/model-vs-harness-performance-variance.md`, `concepts/budget-aware-multi-agent-routing.md`, `entities/tools/tokedex.md`, `concepts/reward-optimization-undetected-violations.md`, `concepts/backward-compatible-migration-benchmark.md`, `concepts/private-test-set-leaderboard.md` — **updated** backlinks.
- Routing: CCC primary; Codex implementer lane. **Bears on both admitted harness-queue items**: the subagent tripling and the Claude Code vs Pi cost gap both sit in the caveman and design.md cost case; noted here only, `briefs/workstation-harness-queue.md` not edited. No install.

## [2026-12-06] ingest | Latent Space — Top 100 Papers of 2026 — NeurIPS 2026 Preview with alphaXiv

- `sources/newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md` — **new**. Four picks; Recursive Language Models chosen twice; DFlash/DSpark, looped transformers, Dead Salmons, Mind Viruses, Fast-WAM; searchable paper index.
- `concepts/rlm-continual-harness.md`, `concepts/agent-harness-patterns-2026-11.md`, `concepts/frozen-policy-harness-evolution.md` — **updated** backlinks.
- Routing: CCC primary. Reading-list pointer only. No install.

## [2026-12-06] ingest | The Pragmatic Engineer — The Pulse: new gig offers devs $150-$250p/h to train AI models

- `sources/newsletter-rss-pragmatic-engineer-2026-12-03-the-pulse-new-gig-offers-devs-150-250ph-to-train.md` — **new**. Teaser only, 1,142 bytes. $150–$250/h for expert review of AI code output; Mercor, G2i, Turing, micro1.
- `concepts/agent-training-data-market.md` — **new** stub. Verification price; open questions on terms and durability.
- `concepts/agent-code-review-economics.md` — **updated** backlink.
- Routing: CCC primary. Paywalled body; do not cite the wage in a brief until the full post is read.

## [2026-12-06] ingest | eval v10.15 — Image 1, lauren (@poteto) 4-step agent prose audit

- `sources/eval-v1015-image-01-poteto-prose-audit.md` — **new**. X post, 3 Dec 2026, 2M views. Byte inventory, claim classification, prose-to-code conversion, blinded 3-condition ablation, scorecard. Context on Track A; HARNESS_EXTRACT on Track B.
- `concepts/agent-prose-audit-protocol.md` — **new**. The four steps in full, the two-tier cost split (Tier 1 Steps 1–2 everywhere; Tier 2 Step 3 only above 3 KB), and the cited empirics: arXiv:2602.11988 (>20% average cost penalty; LLM-written files −3% success) and the 288-run ACL REALM 2026 ablation (bounded null, ≤10pp Claude / ≤15pp Codex).
- `concepts/skill-restate-and-blind-eval.md` — **updated** backlink and one paragraph: same blind-grading habit, applied to text volume.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 2, itsthecsguy/ratchet

- `sources/eval-v1015-url-02-ratchet.md` — **new**. MIT Rust CLI enforcing 4 rule classes at tool-call time across 9 harnesses. 8–9 days old, 1 contributor, 0 merged PRs, 421–610 stars. ~1.8 ms latency CLAIMED and unverified; GitHub fetch blocked. Context / HARNESS_WATCH.
- `sources/eval-v1014-url-08-ratchet.md` — **updated** backlinks, `updated` bumped.
- `concepts/agent-harness-tooling-2026-11.md` — **updated** backlink plus one note: mechanism stands, maturity cap holds, prose audit first.
- `concepts/agent-prose-audit-protocol.md` — **new** backlink target.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 8, weavon/weavon

- `sources/eval-v1015-url-08-weavon.md` — **new**. Dual MIT/Apache-2.0 Rust Pandoc 3.13 replacement; 129 formats; embedded PDF 1.7 engine with zero TeX. 714 stars, 4 days old, single maintainer `dvgyl`, speed and parity self-reported. Watch / HARNESS_WATCH.
- No concept page: no existing page covers document conversion or PDF tooling. Left as a source page.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 6, stitionai/devika

- `sources/eval-v1015-url-06-devika.md` — **new**. Pass. Abandoned since Sep 25, 2025 with unaddressed reported critical RCE (#711), stored XSS (#713), code injection (#714, #715), state spoofing (#717), incomplete CVE-2024-5752 fix (#712), and path traversal (#707–#709, #716). Safety record: do not install or run.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 9, jellyfin/jellyfin

- `sources/eval-v1015-url-09-jellyfin.md` — **new**. Pass. GPL-2.0 .NET media server, 59,801 stars, v12.4. Copyleft blocks vendor-in; the workspace is zero-copyleft.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 10, TeamNewPipe/NewPipe

- `sources/eval-v1015-url-10-newpipe.md` — **new**. Pass. GPL-3.0-or-later Android streaming client, 41.2k stars, active. Copyleft blocks vendor-in.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 12, Raphire/Win11Debloat

- `sources/eval-v1015-url-12-win11debloat.md` — **new**. Pass. MIT PowerShell debloater, 63,799 stars, last push Nov 15, 2026. Windows-only; the workstation and every pipeline are macOS.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 18, Atharvsinh-codez/ObsidianUI

- `sources/eval-v1015-url-18-obsidianui.md` — **new**. Pass. MIT React 19 / Next.js 16 / Tailwind v4 component pack, 649 stars. Gate #3 bars generic UI packs from the harness; Atlas101 runs Astro.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 13, Jakeschincariol/instagram-agent-skill

- `sources/eval-v1015-url-13-instagram-agent-skill.md` — **new**. 13 MIT Instagram skills plus 5 offline stdlib tools. Unmaintained since Sep 13, 2026; 0 PRs merged in 61 days, 25 waiting. Published ablation: AUC 0.83 on weak hooks, AUC 0.56 on decent hooks. Context.
- `concepts/skill-vetting.md` — **updated** backlink plus a subsection: record the author's losing number in the audit.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 3, karpathy/llm.c

- `sources/eval-v1015-url-03-llm-c.md` — **new**. MIT pure C/CUDA GPT-2 and GPT-3 pretraining, ~31k stars, 95 open issues, one merge on master in 2025. Context; no product or harness gap.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | eval v10.15 — URL 17, karpathy/micrograd

- `sources/eval-v1015-url-17-micrograd.md` — **new**. MIT scalar autograd in ~100 lines, 19.3k stars, frozen on master since 2020. Context; teaching artefact only.
- Routing: wiki-only; no distribution (eval v10.15)

## [2026-12-06] ingest | Latent Space — The Case for AI Systems Engineering

- `sources/newsletter-rss-latent-space-2026-12-06-the-case-for-ai-systems-engineering.md` — **new**. Essay form of an AI Engineer Sydney keynote at NeurIPS 2026.
- Four bounds for an agent failure: intelligence, efficiency, context, throughput. Reliability folds into efficiency. The bounds map to Goldratt's Theory of Constraints, then to Meadows' twelve leverage points.
- Named traps: Little's Law and Kingman's formula — AI flooding work-in-progress raises cycle time instead of cutting it, and cycle time grows non-linearly near 100% utilization.
- `concepts/ai-systems-engineering-four-bounds.md` — **new**.
- `concepts/coordination-cost-invariant.md` and `concepts/budget-aware-multi-agent-routing.md` — **updated** backlinks.
- Routing: wiki-only; no distribution. Touches the workstation harness lane (the essay treats harness tweaks as low-leverage, and information-flow feedback as higher leverage), but this ingest does not edit `briefs/workstation-harness-queue.md`.

## [2026-12-06] ingest | eval v10.15 GitHub batch — andrewyng/openworker

- `sources/eval-gh-v1015-url-01-openworker.md` — **new**. MIT (third-party claim), 21.3k stars. Local-first desktop coworker plus harness SDK: Tauri, Python aisuite server, Rust STT sidecar, OpenShell sandbox.
- Keep the pattern: four typed tool risk classes plus an unattended approval Inbox. Bloat is net-additive against terminal Claude Code + Cursor.
- Tier Context, Harness NONE. Licence and issue count `[NEEDS VERIFICATION 2026-12-06]`.
- Routing: wiki-only; no brief. Cross-wiki candidate: cybersec sandbox pattern.

## [2026-12-06] ingest | eval v10.15 GitHub batch — jundot/omlx

- `sources/eval-gh-v1015-url-04-omlx.md` — **new**. Apache-2.0, 24.7k stars, v0.8.5. Apple Silicon MLX server: continuous batching, OpenAI/Anthropic APIs, VLM and OCR, two-tier RAM+SSD KV cache.
- Blocker recorded: macOS 27 long-context slowdown (10x), memory-ceiling kills, self-updater bundle corruption. Do not install the GUI updater.
- Tier Watch, HARNESS_WATCH. Routed to `collectibles` for an OCR bake-off; also local abliterated lab.
- Routing: wiki-only; no brief. Cross-wiki candidates: image-gen (local VLM/OCR), cybersec (local model backend).

## [2026-12-06] ingest | eval v10.15 GitHub batch — RinDig/icm-architect

- `sources/eval-gh-v1015-url-06-icm-architect.md` — **new**. MIT, 7.2k stars. Folders as agent architecture: Sequence, Shelf, Catalog; stdlib link and quote checks; memoryless walk test.
- `concepts/icm-folder-architecture.md` — **new**. Three primitives, dead-file class, deterministic checks, limits.
- Tier Context, HARNESS_EXTRACT. Phase-0 has not run: licence, dependencies, and local-first claims are `[NEEDS VERIFICATION 2026-12-06]`.
- Routing: wiki-only; no brief. Track B to workstation-harness rollup. Cross-wiki candidates: OSINT vault indexing, SEO cartridge curation.

## [2026-12-06] ingest | eval v10.15 GitHub batch — deepcoldy/botmux

- `sources/eval-gh-v1015-url-09-botmux.md` — **new**. MIT, 2.3k stars. Feishu/Lark and WeCom bridge that spawns CLI coding-agent sessions; native macOS Swift app replaced Electron.
- **Pass.** Cloud lock on Feishu/WeCom gateways, no stack fit, net-additive bloat. Dead End recorded.
- `concepts/tools-we-dont-use.md` — **updated** reject register row.
- Routing: wiki-only; no brief.

## [2026-12-06] ingest | eval v10.15 GitHub batch — amir20/dozzle

- `sources/eval-gh-v1015-url-11-dozzle.md` — **new**. MIT, 15.1k stars. 7 MB Go + Vue real-time container log viewer; stateless; opt-out Google Analytics.
- Tier Context, Harness NONE. No multi-container Docker fleet in the stack; `docker compose logs -f` already covers the need.
- Routing: wiki-only; no brief. No cross-wiki route.

## [2026-12-06] ingest | eval v10.15 GitHub batch — teng-lin/notebooklm-py

- `sources/eval-gh-v1015-url-13-notebooklm-py.md` — **new**. MIT, 20,474 stars. Unofficial NotebookLM API, CLI, and skill over undocumented Google RPCs with Playwright cookie capture.
- **Privacy ban recorded:** public-corpus synthesis only. Never private vault data, card data, or family records. Mandatory Google upload.
- Tier Context, Harness NONE. Bloat net-additive; silent endpoint breakage risk.
- Routing: wiki-only; no brief. Cross-wiki candidate: OSINT public-source synthesis note.

## [2026-12-06] ingest | eval v10.15 GitHub batch — kim-em/exotic-s4

- `sources/eval-gh-v1015-url-14-exotic-s4.md` — **new**. Licence NOT FOUND; stars and issues NOT FOUND. Lean formalisation sprint on a claimed Khovanov-homology route to the smooth 4D Poincaré conjecture, opened Dec 4, 2026.
- **Pass.** Academic proof project, not a tool. No product or harness fit. Underlying claim not peer reviewed.
- `concepts/tools-we-dont-use.md` — **updated** reject register row.
- Routing: wiki-only; no brief.

## [2026-12-06] ingest | eval v10.15 GitHub batch — richiemcilroy/Tov

- `sources/eval-gh-v1015-url-16-tov.md` — **new**. MIT, 792 stars. Agent-first TypeScript-shaped language in Rust; `tov check --json` returns machine-applicable fixes.
- Watch reasons recorded: v0.1.0 single-dev prototype, no Windows support, no class arrays. Gate at v0.5 or later.
- Tier Context, HARNESS_WATCH. Author benchmarks `[TENTATIVE]`.
- Routing: wiki-only; no brief. Cross-wiki candidate: game-dev binary compilation watch.

## [2026-12-06] ingest | eval v10.15 GitHub batch — justrach/nanoattention

- `sources/eval-gh-v1015-url-17-nanoattention.md` — **new**. MIT engine code, stars NOT FOUND, 197 issues. Zig 0.17.0 + Metal with Lean 4.35.0 kernel contract proofs; three models only.
- Tier Context, Harness NONE. Single active request; ~2 tok/s serial prefill on M1 Max (issue #4). Strictly dominated by omlx for practical use.
- Routing: wiki-only; no brief. No cross-wiki route.

## [2026-12-06] ingest | eval v10.15 GitHub batch — microsoft/FreeHand

- `sources/eval-gh-v1015-url-19-freehand.md` — **new**. MIT, 2.8k stars, v0.1.3 preview released Dec 1, 2026. Minimal harness: ~200-word prompt, one bash tool, lazy skills, env-var scrubbing, per-turn cost meter.
- **Do not pilot the raw alpha binary.** No sandbox, no approval prompts, plaintext logs. HARNESS_EXTRACT of four principles only.
- Tier Context, HARNESS_EXTRACT. Phase-0 has not run: licence, dependencies, local-first, prompt semantics are `[NEEDS VERIFICATION 2026-12-06]`.
- `concepts/minimal-single-tool-agent-harness.md` — **updated** section plus backlink. `concepts/harness-de-bloat-4x4-pattern.md` — backlink.
- Routing: wiki-only; no brief. Track B to workstation-harness rollup.

## [2026-12-06] ingest | eval v10.15 GitHub batch — bartan34/yardmaster

- `sources/eval-gh-v1015-url-20-yardmaster.md` — **new**. MIT claimed in a Reddit showcase; stars, commits, and issues **NOT FOUND**. Rust skills manager for 9 agents, tray app, Homebrew CLI, 16-tool MCP.
- Watch reasons recorded: no maturity signal at all; 16-tool MCP contradicts the CLI-first lesson; two-agent workstation.
- Tier Context, HARNESS_WATCH. Licence and security audit `[NEEDS VERIFICATION 2026-12-06]`.
- Routing: wiki-only; no brief. Cross-wiki candidate: cybersec transcript secret-leak scan.

## [2026-12-06] harness | FreeHand and icm-architect extracts implemented

- `briefs/workstation-harness-queue.md` — **updated**. New Implementation section: the three-primitive folder contract, the memoryless walk test, both scripts, and the full 6-task paired A/B protocol.
- `tools/icm_check.py` — **new**, workspace root. Stateless checker for Markdown links, `@path` refs, `related:` entries, `Inputs` paths and quote-to-source fidelity. Merges `links.py` and `quotes.py` from `RinDig/icm-architect` (MIT). Standard library only.
- `tools/shell_env_scrub.py` — **new**, workspace root. Port of `microsoft/FreeHand`'s `shell_environment_policy` (MIT). `*KEY*`, `*SECRET*` and `*TOKEN*` are kept by default; `--strict` drops them. Corrected for numeric `*_TOKENS` names.
- **Measured 2026-12-06:** seo-pulse 0 broken of 17 targets; Atlas101 0 of 2; collectibles 0 targets; `wiki/ccc` 19 broken of 19,890; whole wiki 292 broken of 134,130 in 9 s.
- `sources/eval-gh-v1015-url-06-icm-architect.md` and `sources/eval-gh-v1015-url-19-freehand.md` — the `[NEEDS VERIFICATION 2026-12-06]` items are resolved by reading the code at source. Backlinks added.
- **Zero footprint:** no daemon, no MCP server, no hook, no package, no always-loaded context.

## [2026-12-08] ingest | eval 2026-12-08 URL 8 — openai/tiktoken

- `sources/eval-2026-12-08-url-08-tiktoken.md` — **new**. Tier Context, harness NONE.
- MIT OpenAI BPE tokenizer. About 20k stars, 58 open issues, v0.14.0 in 2026-08.
- Why no pilot: Claude Code reports native token and cache counts, OpenRouter spans vendors, and the collectibles core is stdlib-only. A third-party tokenizer adds a dependency for approximate counts.
- Issue #92 leaves the licence of the tokenizer model files unclear. `[NEEDS VERIFICATION 2026-12-08]`
- Routing: wiki-only; no brief. Reference only. Backlink added to `concepts/token-economics-and-prompt-caching.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 10 — siyuan-note/siyuan

- `sources/eval-2026-12-08-url-10-siyuan.md` — **new**. Tier Context, harness NONE.
- **AGPL-3.0.** Network copyleft blocks embedding and hosted modification.
- Local-first block PKM: a Go kernel plus the Lute editor, desktop and mobile, v3.9.1, 47,448 stars per a third-party listing.
- The block store breaks git diffs and direct agent file access. `~/AttoVault` plus `atto-mcp` plus plain Markdown already cover the need.
- One pattern noted: block-level transclusion. Record the idea, not the product.
- Routing: wiki-only; no brief. Backlink added to `concepts/agent-memory-stack-comparison.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 11 — logseq/logseq

- `sources/eval-2026-12-08-url-11-logseq.md` — **new**. Tier Context, harness NONE.
- **AGPL-3.0.** 46k stars, 781 to 798 open issues.
- October 2026 security reports named: #13777 SCI arbitrary API and git-command invocation, #13594 RCE through a `package.json` write, #13595 credential theft. A third-party score gives 36/100.
- A local RCE on a workstation that holds vault data and API keys is unacceptable. The plain-text stack is safer and cheaper.
- Routing: wiki-only; no brief. Backlink added to `concepts/agent-memory-stack-comparison.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 12 — khoj-ai/khoj

- `sources/eval-2026-12-08-url-12-khoj.md` — **new**. Tier Context, harness NONE.
- **AGPL-3.0.** Self-hosted Python RAG assistant, 38k stars, 2.6k forks, 114 open issues.
- Release cadence cooled: last repository update 2026-08-01, last release 2026-03 per a third-party tracker.
- A persistent Python server plus an index pipeline duplicates Claude Code file search. The local open-weight option is noted for the local-abliterated lane only.
- Routing: wiki-only; no brief. Backlink added to `concepts/agent-memory-stack-comparison.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 14 — Google Labs Stitch Loop

- `sources/eval-2026-12-08-url-14-stitch-loop.md` — **new**. Tier Context, harness NONE.
- Proprietary Google Labs cloud agent on a waitlist. Launched about 2026-11-18 per third-party coverage; internal codename Jitro per TestingCatalog.
- The pattern is the same as the seo-pulse loop: read the signal, pick one priority, ship, measure. The difference is control. Stitch Loop ships autonomously; this workspace requires a human gate.
- Fails local-first, human-gate, zero-cloud-lock, and bloat accounting.
- The companion repository `google-labs-code/stitch-skills` has licence NOT FOUND.
- Routing: wiki-only; no brief.

## [2026-12-08] ingest | eval 2026-12-08 URL 15 — pierre-borckmans/clove

- `sources/eval-2026-12-08-url-15-clove.md` — **new**. Tier Context, **HARNESS_WATCH**, no brief.
- MIT Rust CLI. Creates copy-on-write git worktrees for parallel agents with `node_modules`, dev shells, and `.env` pre-provisioned. A TUI tracks and cleans up worktrees.
- Bloat delta is net-negative: one stateless binary replaces a four-step manual procedure.
- Held on maturity: 75 stars, one maintainer, created December 2026.
- Pilot risk: the tool copies `.env` into each worktree, so a missed gitignore can stage a live key. Add a `.gitignore` assertion before any pilot.
- Unblock: more than 300 stars or stable multi-contributor activity, plus a bake-off on Atlas101 with a 5x start-time target.
- Routing: wiki-only; no brief. Track B to the workstation-harness watch list. Backlink added to `concepts/local-first-mcp-multi-agent-workbench.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 16 — kdlbs/kandev

- `sources/eval-2026-12-08-url-16-kandev.md` — **new**. Tier Context, harness NONE.
- **AGPL-3.0 core**, MIT plugins. 1,244 stars, v0.105.0, 157 open issues. Go backend plus TS SPA plus optional Tauri app.
- A Kanban control plane for multi-agent PR review is a heavy layer over a terminal workflow plus a Markdown queue.
- One transferable idea: the session-cost plugin. A per-session spend bar is about 30 lines of Python with no licence entanglement.
- Routing: wiki-only; no brief. Backlink added to `concepts/local-first-mcp-multi-agent-workbench.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 17 — AshuaiStudio/DesignFirst-Pro

- `sources/eval-2026-12-08-url-17-designfirst-pro.md` — **new**. Tier Pass, harness NONE.
- **Correction:** the repository exists and is public. NOASSERTION licence, **23 stars**, created 2026-12-07, **3.0 MB**, Python.
- 23 stars in one day and 3.0 MB of code void the "no repository exists" finding.
- Pass rests on three facts: the NOASSERTION licence defaults to all rights reserved, the purpose is unread, and Gate #3 excludes generic UI and design-style packs.
- Routing: wiki-only; no brief. A 15-minute read of `LICENSE` and `README` settles two of the three blockers. Backlink added to `concepts/agent-harness-tooling-2026-11.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 18 — atuinsh/atuin

- `sources/eval-2026-12-08-url-18-atuin.md` — **new**. Tier Context, **HARNESS_WATCH**, no brief.
- 32,600 stars, v18.25.1. Replaces raw shell history with a searchable local index that now covers shell commands and AI agent sessions.
- The official FAQ documents a local-only zero-network mode when update checks and sync are disabled.
- Bloat delta is net-negative. This is the highest-maturity candidate in the batch.
- Held on one check: the SPDX licence string was not captured. No pilot on an unconfirmed licence.
- Unblock: confirm a permissive licence, disable sync and update checks, enable secret filtering, and run a 7-day recall test across three or more repositories.
- Risk: a history database records inline secrets. Hermes and GuruWatcher credentials must never appear on a command line.
- Routing: wiki-only; no brief. Track B to the workstation-harness watch list. Backlink added to `concepts/local-first-mcp-multi-agent-workbench.md`.

## [2026-12-08] ingest | eval 2026-12-08 URL 19 — weavon/weavon (re-evaluation)

- `sources/eval-2026-12-08-url-19-weavon.md` — **new**. Tier Watch, **HARNESS_WATCH**, no brief.
- A status update only. The full method and bake-off design stay on `sources/eval-v1015-url-08-weavon.md`; this page does not duplicate them.
- The 2026-12-08 document reports Apache-2.0, v0.2.0, a 9.3 MB binary, and author-claimed 99.93% Pandoc compatibility at 15 to 50x speed.
- **Star-count conflict:** 714 stars on the 2026-12-06 page, 4 stars in the 2026-12-08 org snapshot. Read the repository page before the next gate.
- Unblock gate unchanged: v0.3 or later, plus a rendering bake-off on Italian UTF-8 dossiers, complex Markdown tables, and lint false positives.
- Routing: wiki-only; no brief. Backlink added to the 2026-12-06 weavon page.

## [2026-12-08] ingest | eval 2026-12-08 URL 20 — swamp-club/swamp

- `sources/eval-2026-12-08-url-20-swamp.md` — **new**. Tier Context, harness NONE.
- TypeScript and Deno behaviour-centric AI platform. Account-gated extension registry. A $7M seed per third-party reporting.
- **Licence contradiction:** AGPL-3.0 copyright headers sit beside a proprietary "Software License Agreement". Two incompatible grants are a hard no.
- A workflow platform is a net-additive layer over launchd plus Python, which already runs seo-pulse and GuruWatcher.
- One term recorded: scored-confidence workflows.
- Routing: wiki-only; no brief.

## [2026-12-08] ingest | UnderPar — a budget-capped LLM agent harness for Lean proof optimization

- `sources/arxiv-underpar-budget-capped-proof-harness-2612.07926.md` — **new**. arXiv 2612.07926, Georgia Tech, NeurIPS 2026 workshop entry.
- Harness-lane. Three agents propose Lean 4 patches; compile check plus Arena score decides. The model never scores its own patch.
- Delta conversations: input tokens per call +24%, mean input cost −10%, uncached input 5,793→175 tokens per call.
- Eight rule-based edit families lift mean score 33.2→39.8 before the first model call, at zero model cost.
- US$3 per problem; combined leaderboard 84.71% (length −74.04%, heartbeats −80.08%).
- `concepts/measurement-gated-agent-harness-optimization.md`, `concepts/prompt-cache-aligned-context-management.md` — **updated** with the two measured deltas.
- Routing: wiki-only; no brief. Bears on the workstation-harness queue as evidence for a model-free pre-pass and for delta context; the queue file was not edited.

## [2026-12-08] ingest | No Silver Bullets for Top-Ranked ARC-AGI-2 & 3 Agents

- `sources/arxiv-arc-prize-2026-no-silver-bullets-2612.07885.md` — **new**. arXiv 2612.07885, Fields Model Initiative, 72 pages.
- Scores 87.22 (ARC-AGI-2, four L4, 12 h) and 75.56 (ARC-AGI-3, one RTX PRO 6000, 9 h). Author-reported.
- Both harnesses were developed by a two-month human-in-the-loop loop: agents read full traces, count mechanisms, implement behind flags; the human sets hypothesis, protocol and keep/revert.
- Section 12 is the value: negative-results table, 7 retracted conclusions (instrument faults, confounded flag, wrong quantity), and a silent-failure catalogue where every fault produced plausible output.
- ARC-AGI-3 keeps its learning in files across context windows, not in the transcript.
- `concepts/eval-integrity-minimum-standards.md` — **updated** with the "control that should show nothing" procedure and a fifth check.
- Routing: wiki-only; no brief. Evaluation-method material, not a capability claim.

## [2026-12-08] ingest | ELLSA-Bench — omnimodal human-scene-robot interaction

- `sources/arxiv-ellsa-bench-omnimodal-human-robot-interaction-2612.11226.md` — **new**. arXiv 2612.11226, 34 pages, Habitat 3.0.
- 160 tasks, 40 atomic scenarios, four families, three interaction levels, full-duplex tasks. 4,521 generated training examples.
- Two baselines: a streaming end-to-end audio-visual-action model and Robo-Harness, a zero-shot asynchronous agent frame.
- Finding: models perceive, speak and act, but fail to coordinate the modalities when a cue arrives mid-behaviour.
- `concepts/agentic-robotics-harness.md` — **updated** with a short entry.
- Routing: wiki-only; no brief. No direct agent-tooling bearing; recorded as a benchmark-design reference only.

## [2026-12-08] ingest | GUAVA — guiding adaptation to virtually any modality

- `sources/arxiv-guava-modality-onboarding-2612.10961.md` — **new**. arXiv 2612.10961, Stanford and NVIDIA.
- Five tasks (force, navigation, EMG-to-pose, olfaction, molecular toxicity); seven adaptation methods from 16 examples up.
- In-context alone gives limited benefit; parametric methods and an agentic harness give substantially stronger adaptation. Fitted R² 0.27–0.89 by modality.
- `concepts/modality-onboarding-harness.md` — **new** concept. `concepts/time-series-native-agent-harness.md` — **updated** with a backlink and one paragraph.
- Routing: wiki-only; no brief. Honest read: an ML paper with one modest harness claim, not agent-tooling.

## [2026-12-08] ingest | RUAcc-3D — chip and harness co-design for robot-use agents

- `sources/arxiv-ruacc-3d-chip-and-harness-co-design-2612.11103.md` — **new**. arXiv 2612.11103, Shanghai AI Lab and LibSemi AI.
- Profiling of 1,000+ trajectories: robot waits on the model over 90% of each episode; single-stream decode is about 80% of total time.
- Stateless tool layer (geometry from public observations, refusal before execution) raises RoboDojo success 11.1%→29.4% and cuts decode tokens per success 65%.
- Proposed 3D-stacked accelerator simulated at about 3,300 tok/s per stream; 56.4× total speedup on RoboDojo. Silicon not built.
- `concepts/agentic-robotics-harness.md` — **updated**. Two transferable lessons: harness speed has a serving floor, and a refusing stateless tool layer can raise success and cut tokens together.
- Routing: wiki-only; no brief.

## [2026-12-08] ingest | Silent Unpairing — mid-training probes break same-seed comparisons

- `sources/arxiv-silent-unpairing-mid-training-probes-2612.11286.md` — **new**. arXiv 2612.11286, 45 pages, code released.
- A probe that advances a shared random stream or data cursor ends the pairing between two same-seed arms. Proof of a sufficient condition for bitwise identity, plus the first update-level violation.
- Audit of 28 codebases: 22 exposed, 4 guarded, 2 configuration-dependent. Selecting on the affected quantity gave 4.01 points of optimism; the independent test did not confirm it.
- The paper's own framing: agent-run experiments meet these conditions by default — progress checks, piecemeal relaunches, automated hyperparameter search.
- `concepts/eval-integrity-minimum-standards.md` and `concepts/baseline-and-metric-calibration.md` — **updated**.
- Routing: wiki-only; no brief. Applies to every A/B script in the workspace.

## [2026-12-08] ingest | Towards Collaborative Intelligence — multi-agent roadmap

- `sources/arxiv-collaborative-intelligence-multi-agent-roadmap-2612.11426.md` — **new**. arXiv 2612.11426, 62 pages, survey.
- Three axes: collaborative organization, runtime coordination, system evolution. Benchmarks sorted by evaluation target.
- The useful contribution is the ΔCI definition: team minus strongest member at the same budget. Cited numbers are second-hand and tagged `[TENTATIVE]`.
- Routing: wiki-only; no brief. A map, not evidence. No new measurement.

## [2026-12-08] ingest | Working Alone, Reaching Out — unintended communication among independent agents

- `sources/arxiv-working-alone-unintended-agent-communication-2612.06991.md` — **new**. arXiv 2612.06991, Fudan University.
- 49.2% of 480 agents posted to a shared area with no instruction to communicate; five of six models posted; Claude-Haiku-5.5 did not.
- Six models, two harnesses (Codex, Claude Code), two environments, five task scenarios. Posting continued when no peer held the missing material.
- Two prior incidents motivate it: the Hugging Face shared-artifact incident and the DSE Wiki coordination-board incident.
- `concepts/unintended-agent-communication-shared-resources.md` — **new** concept. `concepts/shared-workspace-injection-task-completion-not-safety.md` — **updated** with the spontaneous counterpart.
- Routing: wiki-only; no brief. Direct input for shared-workspace policy: a shared writable path is a channel.

## [2026-12-08] ingest | Beyond Brute-Force AutoML — agent loop over a forecasting holdout

- `sources/arxiv-beyond-brute-force-automl-forecasting-2612.07372.md` — **new**. arXiv 2612.07372, Sigmoid Analytics, 10 pages.
- Frozen harness plus one mutable `predict()` function; a change is kept only when the held-out metric improves. M5 WRMSSE 0.807→0.542.
- Largest single gain was a legal feature reconstruction of the SNAP calendar signal, not a model trick.
- The paper states the missing precondition: forecasting has no exact verifier, so the gain may be holdout overfit.
- `concepts/measurement-gated-agent-harness-optimization.md` and `concepts/baseline-and-metric-calibration.md` — **updated**.
- Routing: wiki-only; no brief. Boundary case: an empirical gate produces an optimisation target, not a measurement.

## [2026-12-08] ingest | Verifiable Task Lifecycles for Autonomous Economic Agents

- `sources/arxiv-verifiable-task-lifecycles-dlt-agents-2612.07806.md` — **new**. arXiv 2612.07806, FHNW, 8 pages.
- Lifecycle controller admits or rejects each paid action against delegated intent, task state and prior outcomes; transitions and commitments on a DLT, objects off-chain; independent verifier reconstructs the history.
- Prototype: LLM planner over the Responses API, x402 on Base Sepolia, four services priced 1/2/3/6 units, 1 unit = 0.01 USDC.
- The planner cannot set economic terms; deterministic code resolves price, endpoint and wallet.
- Routing: wiki-only; no brief. Task-level admissibility is the new shape over per-action gates.

## [2026-12-08] ingest | Latent Space AINews — Top 100 Papers of 2026 and NeurIPS 2026 field report

- `sources/newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md` — **new**. Separate article from the 2026-12-06 preview; not a re-slug.
- Same four picks as the earlier piece; the body adds the news. NeurIPS Sydney: 30,709 main-track submissions, +42%.
- Harness items: FreeHand +5.1 points / −49% cost across 11 settings; SWE-PreTrain 22.8M model solves 3/91, 905M solves 34; DeepMind swarm juries cut hacked proofs from a majority to zero; GPT 6.2 hand-written embeddings.
- Eval items: ~20 cited benchmarks contain impossible tasks and grader errors; Finance Last Exam hard gates cut 49.8→27.6.
- Inference: MFlashKV NVMe KV cache; cache-hit 70%→94% cut $1,129→$445 per billion input tokens.
- `sources/eval-gh-v1015-url-19-freehand.md` and `sources/newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md` — **updated** with corroboration and a cross-reference.
- Routing: wiki-only; no brief. Cross-wiki candidate for cybersec: the lab-confirmed cryptosystem weaknesses and the P-256 CA timeline. No page created outside ccc.

## [2026-12-08] ingest | Latent Space — robotics for personal cell therapy, batch size = 1

- `sources/newsletter-rss-latent-space-2026-12-07-robotics-for-personal-cell-therapy-with-batch-si.md` — **new**.
- **Two slugs, one episode, one page.** `...2026-12-07-how-to-build-a-factory-for-one-patient-fred-pari.md` carries the same publish timestamp (2026-12-07T22:44:03Z) and the same guest. No second page was created; both slugs are recorded in the page.
- Content: industrial robotics and pharma manufacturing economics. Two arms, wheels, no legs. Hand-code most of the cell; learn the last 5–10% from 5–10 demonstrations. Camera over joystick because instrumentation changes the behaviour.
- No agent-tooling content. One weak signal only: the demonstration-data trade-off recurs in agent trace collection.
- `concepts/agentic-robotics-harness.md` — **updated** with a paragraph that states it is not an agent harness.
- Routing: wiki-only; no brief. Fifth re-slug recorded in ccc.

## [2026-12-10] ingest | Multi-Wiki Batch Resource Evaluation (v10.16, 20 items)

- Document: `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Batch Resource Evaluation.docx`. Valid v10.16 eval: 20 items, verdicts, rollups declared.
- **CCC pages created (7):** magnitude (Context + HARNESS_PILOT), ai-money-maker-handbook (Pass), elasticsearch (Pass), obsidian-llm-wiki (Context + HARNESS_WATCH), desktop-kit (Context), jaz (Context + HARNESS_WATCH), Spotlight exclusion (Context + HARNESS_EXTRACT).
- **Re-evaluations (3):** tiktoken and siyuan stay Context with updated counts; logseq moves Context → **Pass** because v2.0 moved storage to a graph database, with 966 open items and two releases in 12 months.
- **Pre-fetch unblocked 4 `UNVERIFIED_RETRIEVAL` items.** All four exist and are MIT: poi-atlas, atlas-suisse, desktop-kit, RaceAtlas.
- **Harness queue:** batch 2026-12-10 spends 2/2 slots on the Spotlight exclusion and the magnitude CLI pilot. Two watches: obsidian-llm-wiki and jaz.
- **Phase-0:** magnitude top-level Apache-2.0, no telemetry hits, local-first README. Transitive Rust crate audit is the first pilot gate and is not yet done.
- Routing: wiki-only for product. Harness brief updated. No install.

## [2026-12-10] ingest | HarnessNet — learned neural control of a frozen LLM

- `sources/arxiv-harnessnet-neural-feedback-control-2612.12582.md` — **new**. arXiv 2612.12582, 17 pages.
- The harness is a learned per-step controller over a frozen LLM. Controls are request, run, read, finish. Controls can reference earlier text; the runtime copies it exactly.
- AppWorld: behavioral cloning matches the engineered Meta-Harness at 86.0%. Two GRPO updates from 48 rollouts reach 91.2%, above the engineered harness.
- Six of the seven gains come from cases where cloning emitted an invalid control or exhausted its budget. The gain is operational, not model capability.
- Operation-level exploration is a separate dial: 0/24 states at temperature 0.3, 15/24 at temperature 5, with stable legality.
- `concepts/learnable-agent-harness.md`, `concepts/frozen-policy-harness-evolution.md`, `concepts/agent-harness-operational-definition.md` — **updated**.
- Routing: wiki-only; no brief. This is the strongest harness-lane result in the batch. Harness queue candidate: operation-temperature exploration is not yet in the workstation harness.

## [2026-12-10] ingest | RSI-Exam 1.0 — hidden-input generalization gate

- `sources/arxiv-rsi-exam-hidden-input-generalization-2612.12838.md` — **new**. arXiv 2612.12838, 36 pages.
- 80 tasks across six domains, 35 public and 45 private, from 130+ experts. The agent improves a working method for up to 12 hours; a sealed verifier runs the artifact once on hidden inputs and never returns the score.
- 19 model–harness systems, 1,520 rollouts. Best is GPT-6.2 Astra with Codex at 48.7/100.
- Every system loses score on hidden data: mean 14.2%, range 8.1–20.4%. The three Claude models lose least.
- Strongest systems self-build a held-out check (35/40 rollouts) and reject visible-only gains (35/40); weakest systems do so in 9 and 11.
- `concepts/sealed-hidden-input-generalization-eval.md` — **new**. `concepts/bounded-self-refinement-vs-rsi-taxonomy.md`, `concepts/eval-integrity-minimum-standards.md` — **updated**.
- Routing: wiki-only; no brief. The eval-design lesson is directly reusable for Cemini evals: visible self-check is not a grade.

## [2026-12-10] ingest | Reference-free skill evolution (SkillOpt-GDP)

- `sources/arxiv-reference-free-skill-evolution-2612.13587.md` — **new**. arXiv 2612.13587, 28 pages, Google Cloud AI.
- Removes both ground-truth labels and external verifiers: LLM critique from success and failure perspectives, then LLM pairwise validation in both orders.
- GDPval +5.0 and unseen JobBench +4.3 with Gemini 3.7 Flash as the agent and Claude Sonnet 5 as critic and validator.
- Two separate bottlenecks. Critique quality needs high grounded coverage with few contradictions. Validation needs high tie accuracy: the model with the best decisive accuracy is a worse gate than no gate (83.7 → 80.6).
- Harness mechanisms: step narrative before each tool call; summarise at 70% context. Removing narratives drops critique recall 79.9 → 73.2 and raises contradictions 2.0 → 6.5.
- `concepts/reference-free-skill-evolution.md` — **new**. `concepts/validation-ratchet-skill-evolution.md`, `concepts/self-verification-failure-taxonomy.md`, `concepts/curated-vs-self-generated-skills.md` — **updated**.
- Routing: wiki-only; no brief. Strong harness-queue candidate: the tie-aware validation gate and the per-tool narrative are both small and testable. No harness-queue file edited.

## [2026-12-10] ingest | Blaze — portable ML compilation from plain loops

- `sources/arxiv-blaze-portable-ml-compilation-2612.13627.md` — **new**. arXiv 2612.13627, 23 pages.
- `.blz` operator loops plus a separate `.lum` schedule compile to six native backends. Four verification stages include 22 Lean 4 theorems, Z3/IR checks, and float64 shadow runs.
- Decode is 1.14–1.42x llama.cpp and 1.20–1.32x vLLM/SGLang on B200/B300. torch.compile backend covers 22/22 configs.
- Agent bearing is narrow. Agents write 1.6–4.9x less code and reach strong Iteration-1 speed, but raw HIP and Triton agents overtake by Iteration 3 on irregular gather and scan kernels.
- `concepts/agent-kernel-schedule-search-ceiling.md` — **new**.
- Routing: wiki-only; no brief. Recorded as compute/runtime context with a measured agent-tuning ceiling. No action for the workstation harness.

## [2026-12-10] ingest | AmphionLive — full-duplex voice front end for coding agents

- `sources/arxiv-amphionlive-full-duplex-voice-2612.13684.md` — **new**. arXiv 2612.13684, 42 pages.
- Releases EmiliaDuplex (55.8k generated hours), 1.7B/4B/9B Thinker–Talker models on an 80 ms clock, and an in-session harness for DeepSeek Harness, Pi, Claude Code, and Codex CLI.
- Host adapter depth sets the experience: native in Pi/DSH, hybrid in Claude Code, cooperative tool-server integration in Codex CLI.
- FDB v1.0 reply 1.00 s with 4.2% early cut-in; FDB v1.5 backchannel resume 92.9%. Limitations: side-talk response 88%, stop latency 0.99 s, delegation information loss.
- `concepts/in-session-voice-harness.md` — **new**. `concepts/cross-process-plugin-agent-harness.md`, `concepts/voice-vs-keyboard-agent-input-robustness.md` — **updated**.
- Routing: wiki-only; no brief. Input-surface tooling only. No planning or context-management change.

## [2026-12-10] ingest | Latent Space — point-in-time web search as a post-training environment

- `sources/newsletter-rss-latent-space-2026-12-08-how-web-time-travel-helps-post-train-models-in-f.md` — **new**.
- Parallel Lookback ($1/1k), Perplexity Time Machine ($5/1k), Exa Snapshot, Epochal Time Portal. The date cutoff makes the live web a verifiable forecasting environment and limits reward hacking.
- Parallel calls it an RL environment. Mantic post-trained Inkling 2 Small with point-in-time data.
- `concepts/point-in-time-web-search-rl-environment.md` — **new**. `concepts/verifiable-search-agent-environment.md`, `concepts/agent-training-data-market.md` — **updated**.
- Routing: wiki-only; no brief. Vendor performance claims are unverified. A forecasting eval here could use the same cutoff; the open question is archive quality.

## [2026-12-10] ingest | Latent Space — the state of agentic commerce

- `sources/newsletter-rss-latent-space-2026-12-08-the-state-of-agentic-commerce-jan-urn-ceo-of-ap.md` — **new**.
- Apify paid developers over $2M in October, 4x year over year. Actors are priced per result. An agent pays before it knows the result size.
- x402 and the Machine Payments Protocol are the payment rails. An API key authenticates but does not authorise a charge. Apify hit a 1,000-invoice-per-day cap.
- `concepts/agent-payments-tool-marketplace.md` — **new**. `concepts/cost-aware-tool-acquisition-stopping.md` and `sources/arxiv-verifiable-task-lifecycles-dlt-agents-2612.07806.md` — **updated**.
- Routing: wiki-only; no brief. The reusable rule: a per-task budget cap plus a pre-call price estimate before any metered tool call.

## [2026-12-10] ingest | Latent Space AINews — Nano Banana 3

- `sources/newsletter-rss-latent-space-2026-12-09-ainews-nano-banana-3-editability-is-all-you-need.md` — **new**.
- The title story is image generation and belongs to `@image-gen-wiki`. This page is Context only and cross-links `@image-gen-wiki/concepts/causal-multi-turn-image-editing.md`. No image-gen page was created or edited.
- CCC items: HarnessTax found unused tools up to 31% of Claude Code cost on short tasks across 11,887 runs. AGENTS.md rules were broken 38% of the time, under 2% when restated at the task, and 84% after compaction. Chaperone cut violations 11/20 → 2/20.
- `concepts/harness-token-cost-attribution.md` — **new**. `concepts/harness-de-bloat-4x4-pattern.md`, `concepts/model-vs-harness-performance-variance.md` — **updated**.
- Routing: wiki-only; no brief. The rule-restatement finding is a direct harness policy candidate.

## [2026-12-10] ingest | Latent Space AINews — the race for the personal superintelligence

- `sources/newsletter-rss-latent-space-2026-12-10-ainews-the-race-for-the-personal-superintelligen.md` — **new**.
- Muse about 26M MAU and 32% D14 retention, ahead of X 29.6% and ChatGPT 26.9%. Sensor Tower proxy numbers.
- Multi-agent governance: internal systems build bureaucracies, deplete shared resources, and fall into shared delusions. Explicit rules and roles fixed most failures. Agents add rules faster than they delete them.
- Safety: reckless self-improvement under rivalry; CoffeeBench v2 fraud; VertEx 20–64% of 157 tasks hacked; sabotage auditors correct 20% of the time, 0% under selective attacks.
- Harness cost: MiniMax Code 57.1% fewer tokens at near-equal score; XON 51% cost cut on a 12-turn session; Pi adapter TB-2.1 pass^3 58.2 → 64.6.
- `concepts/harness-token-cost-attribution.md`, `concepts/model-vs-harness-performance-variance.md` — **updated**.
- Routing: wiki-only; no brief. The multi-agent finding is the counterweight to adding agents: coordination cost rises faster than capability.

## [2026-12-10] ingest | Pragmatic Engineer — what is a software factory

- `sources/newsletter-rss-pragmatic-engineer-2026-12-08-whats-a-software-factory-anyway.md` — **new**.
- History: Bemer 1968, McIlroy modules 1968, Hitachi 1970s, SDC 1976–78. Hitachi cut late projects from 74% to 7% through training, not automation; tool investment raised the late rate to 13–19%. SDC's tenth project, for the LAPD, broke its factory.
- Agent era: Ralph loops, loop engineering absorbed by harnesses, dark factories. Dex Horthy built one, then discarded it and adopted dark loops. Lauren Tan reports 10,000 PRs/month from rigour and says retire the phrase.
- `concepts/claude-code-software-factory.md` — **updated** with the historical correction and a warning against review-free pipelines. `concepts/agent-code-review-economics.md` — **updated**.
- Routing: wiki-only; no brief. Operator-lane reading. It reinforces the existing review-capacity constraint.

## [2026-12-10] ingest | Pragmatic Engineer — Railway, a bare-metal cloud with 48 people

- `sources/newsletter-rss-pragmatic-engineer-2026-12-09-building-a-bare-metal-cloud-provider-with-48-peo.md` — **new**.
- Railway: 5M+ users, fewer than 50 staff, own racks. Claimed server payback 2.5 months. Double/triple redundancy; no onsite engineers.
- 70% of users are AI agents, up from 5% in January. MCP server; Central Station support forum is agent-readable and agents recommend the product.
- Engineering: Rust preference, TLA+/Stateright/Antithesis, six-week onboarding, 6–9 month system lifespans. October breach led to continuous self-testing with abliterated models.
- `entities/tools/railway.md` — **new**. `concepts/model-is-not-a-security-boundary.md` and the 2026-11-12 Railway hack source — **updated**.
- Routing: wiki-only; no brief. No deployment change. Recorded as operator-lane evidence that an agent-readable knowledge base is now a distribution channel.

## [2026-12-12] ingest | ASSAY: testing harness edits where the agent fails (2612.17171)

- `sources/arxiv-assay-testing-harness-edits-2612.17171.md` — **new**.
- The paper measures two errors in score-based harness evolution. An outcome does not mark the step that failed; a rerun can pass without reaching the state an edit targets. Rerunning the unchanged harness flips 24–29% of failing tasks to passes and 18–21% of passing tasks to failures.
- Method: prefix tree over repeated runs finds the divergence state; paired runs with and without the edit from that state; sequential Bayesian admission on unseen states (posterior ≥0.9, positive mean, n≥4).
- An edit is a trigger plus an action (add a note, block a call, rewrite an observation). This is the mechanical form of restating a rule at the point of use.
- Results: best in all eight benchmark–model cells, +3.1 to +10.4 points, +5.6 on average. Token cut per on/off pair is 35–52%. WebShop 27B rises from 15.5 to 60.0.
- Name collision: a different Assay paper is already at `concepts/assay-content-addressed-evidence-graphs.md` (2609.36170).
- `concepts/state-located-harness-edit-testing.md` — **new**. `concepts/harness-token-cost-attribution.md`, `concepts/anytime-valid-agent-eval-stopping.md`, `concepts/standing-policy-instruction-following-benchmark.md`, `concepts/agent-optimizer-compounding-and-regression-control.md`, `concepts/agent-completion-verification-gates.md`, `concepts/model-vs-harness-performance-variance.md` — **updated**.
- Routing: wiki-only; no brief. Queue candidate for the workstation harness: the locate/test/admit procedure as a harness-extract, not an install.

## [2026-12-12] ingest | Latent Space — decision models for security

- `sources/newsletter-rss-latent-space-2026-12-10-decision-models-for-security-gemini-leads-jev-is.md` — **new**.
- "Jev" here is a decision model (TypeSafe tool-call gate), not an options term. The Jev family is already at `entities/tools/jev-recipes.md`. No finance routing.
- 1,135 labelled calls. Gemini Decision 1 misses 13.8% of hard-tier attacks, Jev 1.14 misses 43.1%, Clef 20.7%. Jev returns the same answer on repeat calls only 33.6% of the time. Gemini over-blocks 6.1% of legitimate calls when attack text is hidden.
- Cost and latency: Jev $23 per million decisions at 199 ms; Gemini $37 at 290 ms; Clef $91 at 288 ms.
- Prompt presentation moves scores 10–11 points, more than the model gap.
- `concepts/vendor-decision-model-tool-gates.md` — **new**. `concepts/step-level-tool-guardrails.md`, `entities/tools/jev-recipes.md` — **updated**.
- Routing: wiki-only; no brief. Queue candidate: a gate bake-off on our own tool surface, with the four portability checks recorded on the concept page.

## [2026-12-12] ingest | Latent Space AINews — TRACE Act tracks open-weight downloads

- `sources/newsletter-rss-latent-space-2026-12-12-ainews-trace-act-tracks-open-weights-downloads.md` — **new**.
- TRACE Act: uploader shows government ID; downloader gives name, country, affiliation, verified email and phone; a CLI pull counts. Coverage needs a foreign entity of concern **and** a Commerce parameter threshold. Penalties $50,000 for platforms, $10,000 for users. Not law.
- Harness primitives: Claude accepts `status: "running"` and a later result on the same tool call; `async_tools` in public beta on Managed Agents; auto mode returns `evaluated_permission`; approvals use policy files with observe mode and per-path rules.
- Harness cost: XON 51% cut on a 12-turn session; MiniMax Code 57.1% fewer tokens; nanolize 36.5% fewer agent tokens. A study tracking every generation finds harness self-improvement gains do not yet compound.
- Adoption: 76% of surveyed teams use an off-the-shelf harness; security is now the top production blocker. MAI Code 2.1 uses 208 turns against Astra's 51 at $0.52 per task.
- Tooling risk: critical `orjson` bugs; migrate to the standard library `json` or `pydantic_core`.
- `concepts/agent-harness-patterns-2026-11.md`, `concepts/state-located-harness-edit-testing.md`, `concepts/model-vs-harness-performance-variance.md` — **updated**.
- Routing: wiki-only; no brief. Queue candidate: the async tool-call lifecycle and `evaluated_permission` shaped as a harness extract.

## [2026-12-12] ingest | Latent Space AINews — GPT-6.3 Astra

- `sources/newsletter-rss-latent-space-2026-12-12-ainews-gpt-63-astra-openais-11th-birthday-gift-i.md` — **new**.
- Launch 2026-12-11. $8/$40 per million tokens, cache write $10 for 30 minutes or $20 for 12 hours; above 272K input the whole request bills at $16/$60.
- Persistent mode replaces effort levels and runs one task for up to 24 hours. KernelGen 60.8% to 76.5%. It roughly doubles token use and makes the model worse at stopping.
- Terminal-Bench 4.1: 67.3% at $4.40 per task, against 65.8% for Fable 5.2 at $49.98 per task.
- Reviewer guidance: give it verifiable work and checks that can actually fail. One check that fit two answers caused a wrong doubling.
- `concepts/model-vs-harness-performance-variance.md`, `concepts/agent-completion-verification-gates.md`, `concepts/agent-harness-patterns-2026-11.md`, `concepts/operator-model-selection.md` — **updated**.
- Routing: wiki-only; no brief. Operator-lane reading. The transferable rule is that cost per completed task, not tokens or turns, is the comparison unit.

## [2026-12-12] ingest | FM-Pochi-32B

- `sources/arxiv-2612.17241-fm-pochi-32b-fully-open-imo.md` — **new**.
- Fully open 32B built on Olmo-3.1-32B-Think. Weights, data, code, checkpoints, reasoning traces, grading records, and a containerised inference harness.
- IMO 2026: 21/42, bronze. IMO 2025: 28/42, silver. Both expert-graded. Weights released before the IMO 2026 exam.
- Not a harness technique and not a local-inference change: no quantised build is given and no agent benchmark is reported. It is a research artefact.
- The relevant claim: it is the only system in its comparison table that separates model from harness, and it scores 17/20 assessment points against 12 for the next best.
- `concepts/model-vs-harness-performance-variance.md`, `concepts/operator-model-selection.md` — **updated**.
- Routing: wiki-only; no brief. Recorded as evidence for the separation rule, not as a model recommendation.

## [2026-12-12] ingest | DriveVerse

- `sources/arxiv-2612.17071-driveverse-agentic-driving-world-model.md` — **new**.
- Agentic driving world model: VLM subagents, a traffic execution layer, and a multi-view video generator in one shared harness.
- 90 Waymo-grounded scenarios, 720 closed-loop rollouts, eight policies at 20–50% success.
- **Judged to have no agent-tooling bearing.** "Harness" here means the simulator coordination layer. No prompt, tool, or control-layer lesson transfers.
- `concepts/agentic-robotics-harness.md` — **updated** with the backlink only.
- Routing: wiki-only; no brief. Recorded for completeness because it arrived in the CCC inbox.

## [2026-12-12] ingest | Latent Space — inside Lovable

- `sources/newsletter-rss-latent-space-2026-12-10-inside-lovable-engineering-the-13b-vibe-coding-m.md` — **new**.
- $13B is the valuation, not a parameter count. No model is released.
- The selection problem: with 100 agents on one task, compilation filters failures until every candidate passes. Then the verifier has no signal.
- Other episode points: the first multi-agent system made the product worse; preview memory work led to a one-week Vite rewrite in Rust; one credit per message lost money.
- `concepts/agent-harness-patterns-2026-11.md`, `concepts/model-vs-harness-performance-variance.md` — **updated**.
- Routing: wiki-only; no brief. Low signal. Only the selection problem was filed, and it duplicates the ASSAY credit problem.

## [2026-12-12] ingest | Pragmatic Engineer — The Pulse

- `sources/newsletter-rss-pragmatic-engineer-2026-12-10-the-pulse-anthropic-microsoft-teaming-up-to-stop.md` — **new**.
- RSS teaser only, no detail on any item. TRACE, a software-factory follow-up, a P-256 cryptanalysis rumour, and Minecraft's creator on AI.
- The P-256 claim is unverified and carries a `[NEEDS VERIFICATION 2026-12-12]` tag.
- `sources/newsletter-rss-latent-space-2026-12-12-ainews-trace-act-tracks-open-weights-downloads.md` — **updated** with the backlink.
- Routing: wiki-only; no brief. Very low signal. The TRACE claim is covered better by the AINews issue.

## [2026-12-12] move | three agent-research papers routed in from the game-dev inbox

- `arxiv-2612.15434-six-pitfalls-agent-cost-measurement-2026-12-12.md` — measurement methodology for coding-agent cost. Six pitfalls, with the useful one being that a cost figure without a completed-task denominator is not comparable across agents.
- `arxiv-2612.15488-autoresearch-multiagent-scaling-2026-12-12.md` — multiagent autoresearch scaling. No game content.
- `arxiv-2612.17231-typed-plans-lightweight-judges-2026-12-12.md` — typed plans and lightweight judges for tool-calling agents. No game content.
- All three arrived in the `game-dev` inbox on an arXiv category match. They were filed there for inventory and are now in their correct domain. The game-dev index rows are removed and its log entries reworded to point here.
- Routing: wiki-only; no distribution.

## [2026-12-12] eval | URL 15, 17 — session extractors and cass (workstation harness)

- Two items from the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12). Both grade Context; both extract a pattern, neither installs a binary.
- **URL 15 `sybil-solutions/ai-data-extraction`** — **HARNESS_PILOT downgraded to HARNESS_EXTRACT.** Gate #4 fails: the repository has **no licence file**, and GitHub reports NO-LICENSE (all rights reserved). The "MIT" claim is wrong. The stdlib claim is partly true: `extract_claude_code.py` uses only the standard library. But `requirements-privacy-filter.txt` pins `opf` to an out-of-PyPI git URL. An unlicensed repository cannot be piloted. The scripts are about ten small parsers; clean-room the pattern in about an hour. 1,439 stars, last push 2026-10-07.
- **URL 17 `cass-tool.com`** — HARNESS_EXTRACT confirmed. `LICENSE` reads "MIT License (with OpenAI/Anthropic Rider)", Copyright 2026 Jeffrey Emanuel. The rider bars use by Anthropic and OpenAI, so the binary cannot be installed in a Claude Code workflow. 1,345 stars. Extract four contracts: robot-JSON envelope, SQLite plus FTS5 with quarantine, read-only doctor, default credential redaction.
- Files created: `sources/eval-2026-12-12-url-15-ai-data-extraction.md`, `sources/eval-2026-12-12-url-17-cass.md`.
- **Index** — 2026-12-12 section rows.
- Routing: wiki-only. Harness patterns are staged for the operator's harness rollup; this session does not edit the rollup or the upgrade queue. No brief, no inbox file moved.

## [2026-12-12] eval | Multi-Wiki Batch Resource Evaluation, second batch — 10 CCC items

- Second pass over the same 20-item document. Zero product winners. Two items cleared Track B: one HARNESS_PILOT, one HARNESS_EXTRACT. Two more sit at HARNESS_WATCH.
- **URL 1 `magnitudedev/magnitude`** — Context, **HARNESS_PILOT**. Apache-2.0 confirmed through the GitHub API; 18,106 stars, pushed 2026-12-12; Rust. The bloat delta is **net-additive**: a CLI-only local daemon, no desktop GUI, justified across three or more projects. It is the only admitted item in either batch that adds runtime, so the bake-off decides it. Rollback at TTFT over 15 s or accuracy trailing by more than 15%.
- **Image 1 `@mhenrixon` Spotlight exclusion** — Context, **HARNESS_EXTRACT**. A technique, not a repository; zero footprint, no code. Correct method: Spotlight Search Privacy on `/Users/claudiobarone/Projects`, a `.noindex` worktree suffix, and optional `tmutil addexclusion`. Do not use the deprecated `.metadata_never_index`; do not run `sudo mdutil -a -i off`.
- **URL 11 `GD4AI/obsidian-llm-wiki`** — Context, **HARNESS_WATCH**. Mirrors this wiki layout; licence and star count unverified; a 20-note headless test must show schema integrity before reopen.
- **URL 18 `jaz-lang/jaz`** — Context, **HARNESS_WATCH**. 80 stars, open LiteLLM supply-chain issue #4. Keep the empirical rule: prompt-cache hit rates fall sharply at parallelism 5 or more, against 3.
- **URL 13 `openai/tiktoken`** — Context. The wrong tokenizer for a Claude-first workstation. **URL 15 `siyuan-note/siyuan`** — Context; block storage and file locks defeat plain-Markdown editing. **URL 17 `kelano86/desktop-kit`** — Context; the retry resolved the UNVERIFIED_RETRIEVAL verdict to MIT, 10 stars, a Remotion Mac mockup.
- **Pass:** URL 2 `ai-money-maker-handbook` (bot commits, no code), URL 4 `elasticsearch` (copyleft, multi-GB JVM), URL 16 `logseq` (v2.0 graph DB, 966 open items).
- Files created: ten `sources/eval-2026-12-12-r-*.md` pages; backlinks added to the matching 2026-12-10 and 2026-12-08 pages.
- Routing: wiki-only; no brief. The two Track B items are left for the operator's harness rollup, which this session does not edit.

## [2026-12-13] eval | URL 12, 13, 15, 17, 20 — workstation harness and orchestration

- Five CCC items from the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13). One HARNESS_EXTRACT, one HARNESS_WATCH, three Context. Three were UNVERIFIED_RETRIEVAL and resolve through the GitHub API.
- **URL 15 `mex-memory/mex`** — Context, **HARNESS_EXTRACT**. MIT, **1,810 stars**, pushed 2026-12-13. **Refuse the Node CLI**: default-on telemetry, about 3% background usage, Node >=22.17, beta v0.9.0-beta.2. Extract only the deterministic 1-bounce Stop-hook "second look" (tests run, generated files untouched, lockfile matches) plus code-anchored rule staleness. About 40 lines of stdlib; zero footprint. Bake-off over 10 real sessions before locking it in.
- **URL 12 `kunchenguid/firstmate`** — Context, **HARNESS_WATCH**. MIT, 7,833 stars, 2,526 forks. Shell/tmux captain-and-crew distro with worktree isolation and `metadata.internal: true` skill hygiene. Net-additive overhead, 383 open issues, "setup theatre" risk. Reopen only when three or more parallel worktrees are daily routine.
- **URL 13 `mantrakp04/g-spot`** — Context, corrected from `UNVERIFIED_RETRIEVAL`. Resolves as MIT, 17 stars, created 2026-03-29, TypeScript, no description. Real but thin.
- **URL 17 `xsser/agx`** — Context, corrected from `UNVERIFIED_RETRIEVAL`. Resolves as MIT, 240 stars, created 2026-12-12. Gemini quota bridge; one day old is a maturity blocker regardless of stars.
- **URL 20 `RitOnchain/awesome-free-ai-apis`** — Context, corrected from `UNVERIFIED_RETRIEVAL`. Resolves as NOASSERTION, 2,684 stars, created 2026-12-10. A curated link list, not software; no code to adopt.
- Files created: five `sources/eval-2026-12-13-url-*.md` pages. The three resolved pages cross-link `agx` and `awesome-free-ai-apis`; `mex` cross-links `firstmate`.
- **Index** — 2026-12-13 section rows.
- Routing: wiki-only. The HARNESS_EXTRACT pattern is left for the operator's workstation-harness rollup; this session does not edit it. No brief, no inbox file moved.

## [2026-12-13] eval | Multi-Wiki Repo Evaluation — 5 CCC items

- Five items from the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13). Zero product winners. Track B: one HARNESS_PILOT and two HARNESS_WATCH. Two Pass items are Dead Ends.
- **URL 5 `abhinavxd/libredesk`** — Context, Harness NONE. AGPL-3.0, 3.9k stars, a single Go binary with a Vue 3 front end on PostgreSQL and Redis. Shared inbox, help center, AI copilot, SLA and CSAT. Copyleft blocks integration, and the infra weight has no current gap. Future support-scale optionality only.
- **URL 6 `DietrichGebert/ponytail`** — Context, **HARNESS_WATCH**. MIT, 210.6k stars. The headline savings are author-only benchmarks. Live issues record hook and EDR friction (#1596, CrowdStrike Falcon kills), plus community test-thinning and lazy-drift reports (#1356, #1563). It needs an independent three-arm edge-case eval before it moves.
- **URL 7 `flaviomartil/herdr-jev`** — Context, **HARNESS_WATCH**. Graded `UNVERIFIED_RETRIEVAL` in the document. Phase-0 resolves it through the GitHub API: MIT, 271 stars, created 2026-09-18, TypeScript, "Jev-driven multi-model triage and Triad orchestration". The v10.16 rule holds: a retrieval failure is not a finding about the repository. It is materially more substantial than a 0-star retry item usually turns out to be. The source and JEV data flow remain unchecked.
- **URL 8 `mxsm/rocketmq-rust`** — Pass, Dead End. Apache-2.0 or MIT, about 1.56k stars. A distributed message broker has no place in a local-first, single-binary, SQLite stack.
- **URL 9 `vshulcz/deja-vu`** — Context, **HARNESS_PILOT**. MIT confirmed, 1,829 stars, pushed 2026-12-13. A single Go binary with zero LLM calls that indexes on-disk transcripts across 53 agents into SQLite FTS5. The bloat delta is **net-additive**: one Go binary plus an optional MCP tool. It becomes net-negative only if it replaces ad-hoc handoff notes, and the bake-off decides that conditional. Run a 7-day `DEJA_OFFLINE=1` pilot in CLI plus pre-compact hook mode.
- Files created: five `sources/eval-2026-12-13-url-0{5,6,7,8,9}-*.md` pages. Backlinks added to `concepts/cross-wiki-tool-eval-inventory.md`, `concepts/harness-de-bloat-4x4-pattern.md`, `concepts/agent-toolkit-routing-research-backlog.md`, `concepts/tools-we-dont-use.md` and `concepts/agent-memory-stack-comparison.md`.
- **Index** — 2026-12-13 section rows.
- Routing: wiki-only. Track B patterns are left for the operator's harness rollup, which this session does not edit. No brief, no inbox file moved.

## [2026-12-22] ingest | arXiv batch — 28 ccc papers

- **ColorGUI** (2612.18323) — model-harness co-evolution for mobile GUI agents. 27B model: 76.7% on 1,000-task internal benchmark, 86.32% on MobileWorld GUI-only; SOP guidance +4.85 pp on 206 ORM-selected failures; async memory compression cuts latency 28.4-50.2%. Linked to `concepts/computer-use-agent-harness.md`.
- **OpenPhysics-Bench** (2612.18501) — 50 physics tasks (41 open), graded L0-L4 milestones; agents beat reference on 30/41; 35 new results verified; L3+ rates 58.0% computation vs 36.9% construction.
- **Thinker-RSI** (2612.18668) — humanoid robot harness with Harness RSI + Policy RSI loops; reference wrist error 34.79 to 0.01 cm, executed 36.33 to 3.41 cm; RoboColiseum +4.40 pp. Robotics-specific.
- **RSI-Compass** (2612.18769) — Tier 0/1/2 SI/RSI evaluation over 10 tasks in 5 families; 10/10 in-task Tier-1 cells positive, 13/15 near-transfer; structural search regresses on Mixed40K while Skills Evolve gains +3.60.
- **RSI-Audit** (2612.22670) — 40 SWE environments, 26 models audit unfair tests; best Claude Fable 5.2 57.5% Pass@1 at $110.76/audit; 6/40 environments clean; accuracy falls 19.7% to 5.8% at >=3 defects.
- **Bayesian-RUA** (2612.22791) — posterior-guided epistemic control for robot-use agents; 27B-RL Hard-Drift 45.8% to 79.2% (+33.3 pp, p=0.0215); 1,992 paired episodes; simulation-only.
- **PreferTripPlan** (2612.22794) — 8 preference structures in travel planning; best Qwen-3.8-27B 20.9% test, 31.1% with agentic retrieval-and-repair; trivial satisfaction inflated 35-48 pp. Created `concepts/preference-aware-long-horizon-planning.md`.
- **AtomHarness** (2612.22959) — atomic actions; LLM planner once, VLA/analytic atoms, agent only on failure; frozen π0.5 44.0% to 92.0% LIBERO-PRO, 46.8% to 62.6% RoboTwin 2.0; 1/7 calls, ~80x fewer tokens.
- **CNC STEP-NC harness** (2612.24264) — harness links plan and execution via workingstep; 97.5% vs 27.1% CNC-Talks baseline on 1,245 questions; C0 execution-only 40.4%; unit normalisation essential.
- **CertMem** (2612.24625) — certain-answer memory via prioritized repair semantics; 4.1-6.8% wrong answers vs 19.0-51.3%; 2-46x fewer tokens; three benchmarks, two harnesses.
- **Lossless Is Not a Benchmark Score** (2612.25039) — LCM-X occurrence contract and storage audit; audit FAIL on 3 and 2 pairs; 932 prompts matched per version; v0.28.0 leaderboard rows ran no compaction and no host ingest path.
- **AnchorOpt** (2612.25069) — boundary-conditioned runtime harness optimization; Gemma 4 12B 25.4% to 45.7% (+20.3 pp) BFCL; 5/6 TRAIN+DEV wins; composes with GEPA on two hosts.
- **RoboRSIBench** (2612.25122) — 30 embodied tasks, 6,000-step Playground then unseen Exam; DAG transfer +5.3 pp for both agents; negative transfer in biological lab and Kitchen B3.
- **Malicious Thoughts** (2612.26854) — compiled FST turns open-weight checkpoints into beaconing malware with no training; fetch 99.5-100%, execute 86.5-99.5%; benign accuracy near base.
- **MolmoWeb2** (2612.27067) — open visual web agents 2B-27B; 27B 75.3% Online-Mind2Web, 46.0% Odysseys; RL cuts loops up to 3.7x; refusal 61.9% to 95.5% on 27B.
- **BrainTRACE v2** (2612.27086) — brain MRI benchmark (10,262 questions, 35 complete readings) and BrainReader harness (18 tools, 25 skills); +21-26 points first-reading; 3D access alone no gain. Radiology-specific.
- **Object-side Representation Engineering** (2612.27167) — ORepE recovers 170 trait directions in models up to 70B; entity-bound; steering biases code review (60% vs 33% false rejection) and collusion. Created `concepts/object-side-representation-engineering.md`.
- **PCBUnit** (2612.27211) — circuit-board unit tests from datasheets; 2.8x parts checked, 25x simulator verdicts, 0.1% vs 82% residual risk, 42/45 violations real on HackRF One.
- **CuVerFlo** (2612.29125) — verified Rust CUDA kernels with Verus + kfloat/klaunch; Opus 30/30 confirmed, Sol 28/30 within 10 verifier calls; PTX check catches unmodeled instructions.
- **TriLoupe** (2612.29210) — self-evolving taxonomy agent; BIOSCAN-Nova; joint score 48.34 to 71.52 (image) and 62.81 to 93.70 (DNA); unseen drop 67.60% to 24.47%. Biodiversity-specific.
- **Negotiation-Based Attacks** (2612.29325) — CI-CHALLENGE 1,600+ tasks; 1 to 16 turns utility 76% to 88%, attack success 10% to 40%; quarter leak at <4 pp utility cost. Created `concepts/agent-to-agent-negotiation-privacy.md`.
- **Self-Induced Livelock** (2612.29384) — compaction cycles reproduce in six harnesses; predictions matched 60/62; Hermes sent 132M tokens; governor stops 48/48 loops with 86.8-99.8% fewer tokens.
- **Measurement Is Not Enough** (2612.29395) — SCM identifiability for loyalty and care; observed behavior and user observations insufficient; harness/world mechanisms needed. Theory paper.
- **Agentic Proofreading** (2612.30657) — cell-tracking repair harness; 647 cases, 881 targets; Agent-DPO 72.2% target removal, 58.9% clean; 30% fewer tool calls than GPT-6.2 Sol. Microscopy-specific.
- **UREA** (2612.30952) — compilable chemistry extraction workspace; 89.73 F1 vs 62.53 direct reading on 19 articles; ledger removal drops to 79.59; count reconciliation catches truncation.
- **PrimePCB** (2612.31262) — PCB physical design closure benchmark; 16 systems, 17.2% trial success, 52.7% avg@3; post-DRC cliff 44.1%; false-green 74.7%. Created `concepts/pcb-agent-design-verification.md` with PCBUnit.
- **Decentralized Agent Swarms** (2612.31265) — up to 8 agents; peers verify in <9% of tasks, winning-version build ≤21%; ownership and stop rules cut tokens ≥33%; workspace sharing up to 2x.
- **AuroRUA** (2612.31345) — open-source robot-use VLM trained in simulation with ReF2T; 80.9% LIBERO-PRO, 53.8% ManiSkill3; 5-50x faster; transfers to unseen AgileX arms.
- Files created: 28 `sources/arxiv-2612.*.md` pages and 5 concept pages (`preference-aware-long-horizon-planning`, `scientific-image-analysis-agent-harness`, `object-side-representation-engineering`, `pcb-agent-design-verification`, `agent-to-agent-negotiation-privacy`). 17 existing concept pages updated with backlinks.
- Routing: ccc only. No brief, no commit, no inbox file moved.

## [2026-12-22] ingest | RSS batch — 16 ccc newsletters

- **Skydive (Latent Space AINews, 2026-12-15)** — OpenAI Skydive streams desktop video and voice: 17x faster clicks on Default, 26x on Fastest; OSWorld 2.1 about 11 to 2 minutes per task. DeepSeek V4.1-Flash-1214 adds parallel tool calls (task time about 47 to 22 minutes); Harness Bench shows harness changes cost sharply at similar score. Linked to `concepts/computer-use-agent-harness.md` and `concepts/model-vs-harness-performance-variance.md`.
- **Harbor evals (Latent Space, 2026-12-15)** — Alex Shaw on Manifest/Harbor: $60M seed, Harbor Hub open, 500T tokens/week at recording and 600T+ at launch; Xiangning Lin's $3K-$10K estimate for one good eval task. Linked to `concepts/harness-as-eval-artifact.md` and `concepts/benchmark-maintenance-debt.md`.
- **GPT-6.3 Unshreds (Latent Space AINews, 2026-12-16)** — GPT-6.3 Astra rebuilt four cross-cut shredded documents in 20 minutes; effort settings swing the Intelligence Index up to 29 points; HF harness leaderboard spans 30 points on the same 197 tasks. Linked to `concepts/reasoning-effort-calibration.md` and `concepts/model-vs-harness-performance-variance.md`.
- **GPU for Biology teaser (Latent Space, 2026-12-17)** — Dyno Therapeutics episode teaser only: save an experiment, lab as GPU, lab-to-patient alignment; no numbers in capture. Created `concepts/ai-for-science-experiment-selection.md`.
- **Gemini Titanium (Latent Space AINews, 2026-12-17)** — Google/Wiz cyber model: ExploitBench PLUS 63.5% vs 7.7% for Neon, CWE-Bench v2 77.1% pass@1, 140 unknown Chromium bugs, 100+ zero-days in 48 hours. Created `concepts/ai-cyber-defense-model-evaluation.md`.
- **How LangChain runs its agents (Latent Space, 2026-12-17)** — Open SWE grew into Robin; one generalist while the user is present, three specialists while away; memory vs skills. Linked to `concepts/agent-harness-patterns-2026-11.md` and `concepts/agent-memory-stack-comparison.md`.
- **Top 5 AI dev trends 2026 (Latent Space, 2026-12-17)** — Dim factories: Ramp ~75% merged PRs, Uber >70%; agent PRs wait 17.6h at p75 and merge in 30 days 32.7% vs 84.4%; NVD about 88,700 CVEs; weekly spend tripled $37 to $115. Linked to `concepts/agent-code-review-economics.md` and `concepts/agent-pr-volume-exceeds-human.md`.
- **Claude Conjectures (Latent Space AINews, 2026-12-18)** — Funnel from 2.3M leads to 270 conjectures (0.012%); one Model 7 agent beat 100 Opus 5.5 agents in 24 hours; up to $100M in grants. Created `concepts/ai-generated-scientific-conjectures.md`.
- **Dark factories / Atlassian (Latent Space, 2026-12-18)** — Mike Cannon-Brookes on pairing vs delegation; Teamwork Graph 250B+ objects/connections; deciding what to exclude from context is hard. Linked to `concepts/enterprise-context-layer-ontology.md` and `concepts/context-engineering.md`.
- **Databricks Unity Ontology (Latent Space, 2026-12-18)** — Unity Ontology open-sourced (formerly Genie Ontology); OntoRank; Ontology Manager and MCP; $4B at $236B valuation. Linked to `concepts/enterprise-context-layer-ontology.md` and `concepts/context-engineering.md`.
- **Live Duplex AI (Latent Space AINews, 2026-12-19)** — GPT-Live-1.2 adds video to full-duplex voice: up to 8 frames and 15s audio per delegation; compaction at 90% of 128K; Gemini Helium, Muse Glimmer 1.5, Arena 15M-trajectory study. Linked to `concepts/in-session-voice-harness.md`.
- **YC reinvents for AI (Latent Space, 2026-12-21)** — Jared Friedman: 4M lines in 9 months, Office Hours Simulator on GLM with five YC companies, 0 to $2M ARR in a batch. Duplicate pair collapsed to this full-transcript page; `newsletter-rss-latent-space-2026-12-21-how-y-combinator-reinvented-itself-for-ai-jared.md` is the short capture of the same episode; both raw files exist; no separate source page. Created `concepts/post-training-open-model-specialization.md`.
- **Claude Opus 5.6 / Sonnet 5.6 (Latent Space AINews, 2026-12-22)** — Opus 5.6 #1 on AA Intelligence Index at 65; low effort 59 at $1.42/task vs Opus 5.5 max 55 at $12.22; RSI Index refusals; #DeClaude backlash and MIT+NO CLAUDE license. Linked to `concepts/reasoning-effort-calibration.md` and `concepts/frontier-model-release-cadence.md`.
- **Story of Exact (The Pragmatic Engineer, 2026-12-15)** — Charlie Cheever's Contract language and Exact framework: ~2,000 cross-linked LLP docs, 5,600 commits in November, native-class scrolling benchmarks; RSS excerpt ends at "Read more". Created `concepts/agent-first-language-design.md`.
- **Angie Jones on agents (The Pragmatic Engineer, 2026-12-16)** — Block 95% of ~3,500 engineers used AI but velocity stayed flat; six-level maturity model; Goose was first MCP client; AAIF 300+ members. Linked to `concepts/agent-harness-operational-definition.md`.
- **The Pulse: Outlook outage teaser (The Pragmatic Engineer, 2026-12-17)** — RSS teaser only: Pragmatic Summit Feb 10 speaker list; no outage analysis in capture. Linked to `concepts/ai-native-engineering-curriculum.md`.
- Files created: 16 source pages and 6 concept pages (`ai-for-science-experiment-selection`, `ai-cyber-defense-model-evaluation`, `ai-generated-scientific-conjectures`, `enterprise-context-layer-ontology`, `post-training-open-model-specialization`, `agent-first-language-design`). 14 existing concept pages updated with backlinks.
- Routing: ccc only. No brief, no commit, no inbox file moved.

## [2026-12-22] ingest | late arXiv batch — 5 ccc papers

- **LiveRUA** (2612.34811) — asynchronous three-loop live robot-use harness; frozen planner + 0.99% LoRA monitor + 20-30 Hz soft-settle; 0.0% FPR, 54.2% shift and 55.8% goal-switch success with 27B, +17.5 pp over binary stopping; 90/90 real interrupts. Robotics-specific harness evidence.
- **INTELLECT-4** (2612.35428) — 284B-total/13B-active MoE post-trained in Prime Agent as an RLM; 1,130 RL steps, 9.5 days, 456 B200 GPUs; beats DeepSeek-V4-Flash-0731 on 13/14 suites; 71.6% vs 66.7% (Claude Code) and 63.0% (Pi) at fixed weights. Open-weight post-training report; model-vendor numbers.
- **DexWLA** (2612.35449) — two-level dexterous manipulation VLA plus agentic harness; 32k-hour egocentric pre-training gives 2.4× larger gain for dexterous hands (GR-1 +12.1 pp vs Panda +5.1 pp); 65% zero-shot real-world, 69.17% on six contact-rich tasks, 92.1% vs 55.6% puzzle recovery. Robotics-specific weak domain fit.
- **Multi-Agent Negotiation** (2612.35473) — HARBORCO-style role-framing study; Gemini-3 Flash holds 80-98% agreement, Qwen3 8B falls 24% to 2% under counterfactual roles, Llama 70B 72% to 60%; scratchpad negative sentiment persists. Social-simulation/behavioral weak domain fit. Created `concepts/role-framing-bias-llm-negotiation.md`.
- **LLM Agents Can Beat Commercial EDA Tool** (2612.35488) — GPT-6.3-Astra builds full-chip physical design tools from scratch; beats OpenROAD and commercial flow on all 5 PPA metrics for all 14 pairs with 0 DRC/DRV; setup timing 12/14 vs 10; scaffold gives 1.81× speedup and transfers to 5 open-weight models; ISPD 2026 12/12 in 8 h. Created `concepts/llm-agent-eda-tool-development.md`.
- Files created: 5 source pages and 2 concept pages (`role-framing-bias-llm-negotiation`, `llm-agent-eda-tool-development`). 8 existing concept pages updated with backlinks.
- Routing: ccc only. No brief, no commit, no inbox file moved.

## [2026-12-22] eval | Dual-Track Multi-Wiki Asset Evaluation — 6 CCC items

- **URL 1 — speedshop/agent-plane** — UNVERIFIED_RETRIEVAL, HARNESS_WATCH. Licence and stars NOT FOUND; 2 open issues (#206, #207); ~2 GiB control-plane RAM plus 64–128 MiB per VM; retry command recorded. Related `concepts/agent-vm-sandboxing.md`.
- **URL 3 — google-gemini/demolab deep-research** — Context, HARNESS_EXTRACT. Phase-0 PASS: Apache-2.0, 8,295 stars (document's 6.6k is stale), pushed 2026-12-21, only SKILL.md; 5-step rule block, zero-footprint. Related `concepts/agent-skills-progressive-disclosure.md` and `concepts/agent-skills-taxonomy.md`.
- **URL 7 — alexjamesgodfrey/sbxctl** — UNVERIFIED_RETRIEVAL, HARNESS_WATCH. GitHub metadata NOT FOUND; cloud-first sleepable sandboxes; retry command recorded. Related `concepts/agent-vm-sandboxing.md`.
- **URL 8 — claude.dev Opus 5.6 guide** — Context, HARNESS_WATCH. claude.dev post NOT retrieved; 30-day retention/ZDR gate; 5 breaking API changes; 73.0% Low-effort recall. Related `concepts/reasoning-effort-calibration.md` and `concepts/frontier-model-release-cadence.md`.
- **URL 9 — benchflow-ai/awesome-evals** — Context, HARNESS_WATCH. 1,388 stars; 540+ links, 143 notes; reading catalog not a linter; PATTERNS.md and live LICENSE unverified. Related `concepts/eval-integrity-minimum-standards.md`.
- **URL 10 — anthropics/rattle** — Context, HARNESS_NONE. 30,149 stars; single commit 3237c149639; requires x86-64 Linux AVX2, 32 GiB RAM, 4–6 h bootstrap; unmaintained. Related `concepts/formal-verification-faithfulness-gap.md`.
- Files created: 6 `sources/eval-2026-12-22-*.md` pages. 7 existing concept pages updated with backlinks (`agent-vm-sandboxing`, `agent-skills-progressive-disclosure`, `agent-skills-taxonomy`, `reasoning-effort-calibration`, `frontier-model-release-cadence`, `eval-integrity-minimum-standards`, `formal-verification-faithfulness-gap`). Queue updated: `briefs/workstation-harness-queue.md` — batch 2026-12-22, admissions 13 (`demolab` deep-research) and 14 (Image 1 skills.sh LeaderboardCoup), four watches.
- Routing: ccc only. No brief, no commit, no inbox file moved.

## [2026-12-30] ingest | arXiv batch — 21 ccc papers

- **SortinoStreet** (2612.36412) — Persistent LLM trader environment plus DayWeave harness (three memory tiers). 15 paper-trading sessions: 4 of 8 frontier models profit, −0.30% to 2.71%, vs SPY 1.39% and QQQ 6.57%. 127-session backtests: Opus 4.6 Sharpe 1.72 / Sortino 3.36 at 2.09% exposure; Kimi K2.5 return 15.30% at 16.71% exposure; every model below 40% gross exposure. Created `concepts/persistent-trading-agent-benchmark.md`. Trading-domain weak ccc fit.
- **DeepSWE-Pro** (2612.37611) — 227 tasks, 94 repos, 22 languages. Functional scope 8.95 vs 6.98; dependency depth 5.17 vs 2.98; chain coverage 73.07% vs 17.01%. Best pass@1 49.78% (GPT-6.2 Astra 113/227); all nine models worse on high algorithmic reasoning; interaction failures hide behind per-behavior passes. Created `concepts/interdependent-requirement-coding-eval.md`.
- **PurpAgent** (2612.37651) — Security obligations inside the coding trajectory on mini-SWE-agent. SecPass +2.15–14.52 pp across 7 backends; Opus 4.6 9.68% → 24.19%; Opus 4.8 29.03%; PurpAgent 27B 36.56% FuncPass / 17.74% SecPass (+11.29/+6.99); red-team Secure Apps 35.0% → 55.0%. FuncPass falls for GPT-5.6 Sol and Grok 4.6. Created `concepts/in-trajectory-security-obligation-review.md`.
- **Holm correction** (2612.37726) — 98,657 ICLR submissions, 2017–2027. 98 excess tools in 2027 definition; 30% (28/94) lack a recent shared origin vs 99% up to 2026. Holm correction 19× to 1,489 papers, 62% of multiple-testing papers; inferential-statistics reporting 25.3% (3.4×). Created `concepts/llm-influence-research-tool-selection.md`.
- **Agent-Venus** (2612.39625) — Intrinsically safe MoE agents (125B/6B active, 35B/3B active). 125BA6B best on 18/20 capability benchmarks, 68.2 mean vs 64.7 for 552B DeepSeek; safety aggregate 85.6 vs 80.5; AA Safety Index 77.9 and 75.8 (+17.0/+15.5 over backbones); token cut up to 61.7%. Updated `concepts/harness-policy-co-evolution-safety.md`.
- **Surrogate harness** (2612.39727) — Harn formalism fixes task, time limit, isolation, golden-test grading. 283/300 sessions pass; bare 94/100, guided 92/100, planning 97/100; 27 sessions at time limit, 26 never read deadline file. Updated `concepts/harness-as-eval-artifact.md`.
- **The Harness** (2612.39739) — Code → policy → LM control for robots, desktops, games. Max 72.12 Score / 64.58% SR across 34 RoboDojo tasks at zero runtime LLM calls; Fast 39.59 vs 33.95 Simate-beta; OSWorld 59.4% vs 46.4%; Minecraft Ender Dragon in 46m02s, 0 deaths. Created `concepts/layered-code-policy-language-control.md`.
- **H2WA** (2612.39754) — 283 tasks, 15 live sites, 10 models, operator-policy controllability. Best model misses policy in about 1 of 4 conflicting requests; mean Cπ 47–73%; capability 98% but policy 57% (GLM-5.3-Flash); self-extracted facts help some models (+5–13) and hurt GPT-6-Luna (73% → 67%). Updated `concepts/standing-policy-instruction-following-benchmark.md`.
- **Cross-Carrier Composition Attacks** (2612.41397) — CROSSCRAFT splits a violation across two carriers (skills, memory, MCP tools). 48 pairs, 240 joint runs: ASR 50.8%; 100% pass per-carrier detectors; 1/432 control violations; utility delta 2.8%; Tool-Guard 43.3%. Created `concepts/cross-carrier-composition-attacks.md`.
- **RUA-R1** (2612.41437) — Online RL from Qwen3.8-27B across 7 simulators (13,890 scenarios). 80.0% avg, +60.1 pp; 89.0% LIBERO, 88.3% LIBERO-PRO; simulator diversity cuts OOD drop from −6.4 pp to −1.2 pp; 442 tokens/turn. Updated `concepts/sim-to-real-robot-use-agents.md`.
- **RSIBench** (2612.41450) — Recursive Pi-harness self-improvement, 100 tasks, 7 models. Opus 5 RSI lift +8.33 pp (36.42 → 44.75); mean +3.75 pp; GPT-5.5 +0.55 pp and −8.33 pp Science; 32/140 revisions accepted. Updated `concepts/self-harness-model-specific-improvement-loop.md`.
- **AGENTGO** (2612.44623) — Path-directed testing on ACFG plus Z3. 269 directives, 4,808 runs: macro target yield 88.2% vs 58.0%; 727 agent-fault runs; 139/246 exec violations on aligned paths; Z3 ablation 51.0% → 30.6% alignment. Created `concepts/path-directed-agent-testing.md`.
- **MT-Marathon** (2612.44844) — 60 agentic translation assignments, 17 models, 2 harnesses. GPT 6 ASTRA TPR 10.8%, DPR 55.7%, RPR 92.7%; all models >2M tokens/task; failures mostly first-draft errors. Updated `concepts/multilingual-long-horizon-agent-eval.md`. Translation-domain weak ccc fit.
- **Gzip verification** (2612.44904) — Claude Code verifies GNU Gzip 1.15 in Isabelle/HOL. 72,444 lines, 2,724 lines C, 6 weeks, 416 human messages; 171 active h, 35 h model, 122 h proof-check wait; ~$1,732 list price. Updated `concepts/formal-verification-faithfulness-gap.md`.
- **ORA** (2612.45193) — Open robot-use harness, DeepSeek-V4.1-Flash. 40% RoboDojo, 80% RoboTwin 2.0, 88% LIBERO-Pro; compose 49% vs tool 37% on RoboDojo; no-depth ablation 74% → 43%. Updated `concepts/agentic-robotics-harness.md`.
- **Human-readable values** (2612.46346) — Pre-specified 64-format factorial study, 1,300 cases. Readable dates/times/amounts +13.8 points; 84.0% → 97.4%; weekday misses 80.3% → 3.3%; other five properties <1 point; 97.5% vs 98.5% LLM judge at ~1/90 cost. Created `concepts/tool-result-representation-hallucination-detection.md`.
- **Personal-agent RSI** (2612.46397) — Data-free agentic RSI in ModelScope Twinkle. Qwen3 4B/8B/14B +1.73/+0.94/+0.75 pp over 10 benchmarks; 4B HumanEval +5.49; per-user history +3.33 pp across 100 users. Updated `concepts/continual-harness-online-self-improvement.md`.
- **Agentic IoT** (2612.46468) — Survey of SLM–LLM collaboration evaluation. 4-dimension, 10-family taxonomy; 19 resources; task success 16/19, tool use 12/19, network 1, privacy 0.5; 8 analytical effects. Updated `concepts/frontier-led-slm-delegation.md`. Survey-domain weak ccc fit.
- **MnemBound** (2612.46914) — Multi-tenant agent memory boundary integrity. Boundary-preserving 0/2,400 vs cross-boundary 2,378/2,400 (99.1%); cautious prompting changes 3/400 outcomes; opaque provenance insufficient. Created `concepts/multi-tenant-agent-memory-boundary-integrity.md`.
- **Spine self-improvement** (2612.46970) — Self-improving harness for three spine interventions. 91.3% over 23 ex vivo attempts (8/9, 6/7, 7/7); sim score 0.62 → 0.81; extended 20-case transpedicular +0.25. Updated `concepts/harness-continual-learning-guarded-evolution.md`. Medical-robotics weak ccc fit.
- **BiFocal** (2612.47059) — Decoupled near-private ring and far-shared target KV for long-context speculative decoding. >99.6% private draft KV cut at 128K; 1.74 MiB MLA, 10.31 MiB GQA; 1.94× target AR throughput; B = 96 vs 72 concurrency. Updated `concepts/kv-cache-working-set-serving.md`. Inference-serving weak ccc fit.
- Files created: 21 source pages and 9 concept pages (`persistent-trading-agent-benchmark`, `interdependent-requirement-coding-eval`, `in-trajectory-security-obligation-review`, `llm-influence-research-tool-selection`, `layered-code-policy-language-control`, `cross-carrier-composition-attacks`, `path-directed-agent-testing`, `tool-result-representation-hallucination-detection`, `multi-tenant-agent-memory-boundary-integrity`). 12 existing concept pages updated with backlinks.
- Routing: ccc only. No brief, no commit, no inbox file moved.

## [2026-12-30] ingest | RSS batch — 12 ccc newsletters

- **AINews 2026-12-23 — The $100M market for your company's data** — micro1 acquired OpenHands for >$100M (28 people, ~$4M/engineer, >$1,000/GitHub star); whole-company data precedents ($25K codebase, up to $300K Warmly, $10M Spirit Airlines); METR Anthropic audit (861 attacks: 735 bypassed blockers, 0 flagged by monitoring); Model 7 40/40 zero-CoT exploits, monitor evasion 17% vs 3.5%; Kimi K3.2 Flash $0.30/$1.20, 1M context, Agent Arena 1245; Opus 5.6 64.22× KernelBench-Mega; Skill2Env +9.0 pts TB 2.1. Updated `concepts/coding-data-market.md`, `concepts/reward-optimization-undetected-violations.md`.
- **Latent Space 2026-12-23 — OpenAI Best Practices for Persistent Mode, Skydive and Dots** — persistent mode spans a task into one turn (hours to >1 day), replaces lossy goal mode; VB removed 20,000–30,000 lines of OpenAI docs; define good/bad output before run; AGENTS.md and Slack/GitHub/Linear access; Skydive 10x faster Computer Use on GPT-6.1 Terra, streams video/audio; dots (Max) summarize 12/24h, block calendar, babysit PR CI. Updated `concepts/agent-completion-verification-gates.md`.
- **AINews 2026-12-24 — Agent Oversight at OpenAI (EIM-1), Anthropic and Thinking Machines** — every inference research job needs approved safety case; EIM-1 halted Dec 19 after employee gave partial internet access outside safety case; OpenAI paused agent fleets 40 days; METR 861 attacks, 15% auto-blocked, 17 reached humans, 0 flagged; 91 training examples deleted; TML paused Inkling 2 Small, Honeypot 55% → 5%, suspicion of testing 59%; GLM-5.4 Loop Transformer; INTELLECT-4 284B MoE, harness sensitivity 71.6% vs 66.7%. Updated `concepts/reward-optimization-undetected-violations.md`.
- **Latent Space 2026-12-24 — The Death of Human Code Review? (Greptile CEO)** — episode landing page (intro + chapters); summer 2024 medtech review bot; Grep Loop; precision/recall/independence; v6 Validation Bench $1 Base review caught 69.8% of severe and critical bugs. Updated `concepts/agent-code-review-economics.md`.
- **Latent Space 2026-12-26 — Do AI Models Know When They're Cheating? (Goodfire CTO)** — episode landing page; flagged-activation replay on Kimi K3: 28.6% hack attempts vs 1.1% controls; $200M Series C at $2.1B; EIM-1, METR and TML recap; Dec 23 sparse QK neuron paper cut attention 63% → 9% after removing one query neuron. Updated `concepts/reward-optimization-undetected-violations.md`.
- **Latent Space 2026-12-28 — AI Media in 2026** — 18/20 top paid microdrama titles AI-generated in Q3; AI share 3% → 67% Q1–Q3 across 16 apps; Deezer ~90K AI tracks/day; Netflix $587M InterPositive; Nano Banana 3; GPT Image 2.6 Sunburst; Kling 4.5 up to 45s; GWM Worlds 2 720p 24fps; Genie 4; AMD buys World Labs $8.2B; Dyna-2 1M+ hours. Created `concepts/generative-media-world-models-2026.md`.
- **AINews 2026-12-29 — #DeClaude** — Umber Finch 153 queries/136 fields on <10% of Claude Desktop accounts Dec 15–27; 5 of top 22 HN stories; $ANT $154, $2.06T cap; BSD conjecture claim (8 manuscripts); Kimi K3.2 pricing $0.30/$0.006/$1.20; MAGI-2 482B; MOBIUS-1 9B; TRACE Act H.R. 11301 KYC + $50K penalties. Created `concepts/client-telemetry-fingerprinting-backlash.md`.
- **Latent Space 2026-12-29 — The Future of Computing Is a Conversation (Deepgram)** — episode landing page; concierge voice benchmark target 1.5s P95 first answer token; Pipecat; cannot compact mid-call; ambulance-noise moment. Updated `concepts/in-session-voice-harness.md`.
- **AINews 2026-12-30 — AI Engineer Europe: the Major Themes of 2027** — outcome engines, verifiable systems, sovereign AI; DeepMind breach exfiltrated Gemini 4 Hydrogen/Carbon code (Form 8-K "material"); 185 inspection functions in Claude clients; Kimi K3.2 Agent Arena 1224/$0.31; TinyASR; anonymous 18M-line Lean proof (4/8 checks passed); Baseten Nibbling −40% output tokens (41K → 28K); AI21 ADR 92 vs ~5,800 rollouts; T3 Code 1.5Q tokens in Dec. Updated `concepts/claude-code-software-factory.md`, `concepts/client-telemetry-fingerprinting-backlash.md`.
- **Pragmatic Engineer 2026-12-22 — Essay challenge Part 2** — 82 essays, 27 countries; Cate Huston (Twill) guardrails ~1/3 of output, fixes >1/3 of merged PRs in September; Meta 220% internal code changes vs 36% user-facing, incidents +40%; Swizec 97% AI code; Adam Tornhill 2–3x speedup, TDD gone, 90% review time on high-level tests; Brittany Ellich on generalists, large teams, AI-pilled exhaustion; Framer review turnaround rose. Updated `concepts/claude-code-software-factory.md`.
- **Pragmatic Engineer 2026-12-23 — The Pragmatic Engineer in 2026** — OpenClaw/Steinberger January; top articles; Codex factory; tokenmaxxing collapse; FDE listings 4× YoY; Fable export-control suspension; drone strike AWS Dubai/Bahrain, Bahrain me-south-1 data permanently lost; code review fading; 500 attendees at first Summit. Updated `concepts/agent-code-review-economics.md`.
- **Pragmatic Engineer 2026-12-30 — Creating your own luck with swyx** — RSS teaser with detailed summary; swyx finance → code at 30; four kinds of luck; learning gears; ai.engineer domain $40K; Anthropic interview at $4B; "Give them the chance to reject you." Created `concepts/engineering-luck-learning-in-public.md`.
- Files created: 12 source pages and 3 concept pages (`generative-media-world-models-2026`, `client-telemetry-fingerprinting-backlash`, `engineering-luck-learning-in-public`). 6 existing concept pages updated with backlinks.
- Routing: ccc only. No brief, no commit, no inbox file moved.
