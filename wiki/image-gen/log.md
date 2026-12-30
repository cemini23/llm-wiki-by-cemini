## [2026-11-29] ingest | Ingest Deep Research batch G under v10.14 routed to image-gen (2026-11-29)

- @entities/tools/video-explainer.md

## [2026-11-26] ingest | Ingest Deep Research batch audit F routed to image-gen (2026-11-26)

- @entities/models/minimax-h3-pose-transfer-lora.md

## [2026-11-24] ingest | Ingest Deep Research link evaluation batch E routed to image-gen (2026-11-24)

- @concepts/local-inference-runtimes.md

## [2026-11-22] ingest | Ingest Deep Research link evaluation batch D routed to image-gen (2026-11-22)

- @entities/models/inkling-2-mini.md

## [2026-11-16] ingest | Ingest Deep Research link evaluation winners routed to image-gen (2026-11-16)

- @entities/tools/claude-video.md

## [2026-11-16] ingest | K297 — 2 arXiv papers (pixel-space video DiT, distilled-generator diversity collapse)

- @concepts/diversity-collapse-in-distilled-generators.md
- @concepts/pixel-space-video-diffusion.md
- @sources/arxiv-jvt-pixel-space-video-diffusion-2611.18549.md
- @sources/arxiv-rediverse-diversity-collapse-2611.18550.md

## [2026-10-20] ingest | K293 — OpenVLHarness

- **Hub** — @concepts/k293-image-gen-wave.md.
- **Source** — @sources/arxiv-openvlharness-2610.26860-2026-10-20.md. Tools plus a memory of images, tables, and links. **+9.7–12.6** points over matched no-tool baselines on 22 benchmarks. More inference on the base model, with no tools, is only a modest gain. **REFERENCE. No clone.**

## [2026-10-16] ingest | K292 — OmniVerifier-C1

- **Hub —** @concepts/k292-image-gen-wave.md.
- **Source —** @sources/arxiv-omniverifier-c1-2610.22355-2026-10-16.md. **Decompose a prompt into K sub-questions; score = fraction satisfied.** GenEval SD3.5-medium 0.66 → **0.77**. **Pairwise beats pointwise when a reference exists** (Maze 67.8 → 85.3, Sudoku 77.7 → 90.0).
- **Concept —** @concepts/decomposed-graded-verifier.md. Graded beats binary; **excessive decomposition is a failure mode.** Code only, no weights.

## [2026-10-14] ingest | K291 — image-gen wave (5 papers in scope)

- **Hub** — @concepts/k291-image-gen-wave.md.
- **InstantFusion** — @sources/arxiv-instantfusion-shared-latent-interface-2610.13944-2026-10-14.md. Independently trained generators share latent spatial organisation; a shared latent interface lets denoising **transition across frozen generators** with no per-model-pair mapping.
- **GAD** — @sources/arxiv-gad-geometry-attention-distillation-2610.18779-2026-10-14.md. Video attention cannot find cross-frame correspondences; distilling a frozen geometry model's attention gives **≥ +30%** matching accuracy on Wan2.2 5B with no inference modules added.
- **Physics-aware deepfake detection** — @sources/arxiv-physics-aware-deepfake-detection-2610.18485-2026-10-14.md. Speech energy tracks speaker-to-camera distance; generation breaks the coupling. Complements lip-sync detectors.
- **Finite-sample conditional diffusion** — @sources/arxiv-finite-sample-conditional-diffusion-2610.13851-2026-10-14.md. Statistical and discretisation error bounded **together**; KL $	ilde O_p(n^{-2β/(d_x+d_y+2β)})$.
- **One-shot TTS personalization** — @sources/arxiv-on-policy-one-shot-tts-personalization-2610.17838-2026-10-14.md. Fixed off-policy targets are the cause of blank outputs; gains come from **on-policy supervision, not target diversity**.
- **Skipped as out of scope** — WAVE-0 (`2610.18568`), GreenWAM (`2610.18774`), GTP (`2610.18677`). Robotics VLA and world models, filed here but not generative-media work.
- **Boundary** — no install, no wire, no image or print local wire.

## [2026-10-12] ingest | SFG · KVeil · Emo-BPO · E3-System (+ 6 SKIP) + incoming K288 gesture brief

Full inbox ingest of **10 NEW** arXiv PDFs (2026-10-10 → 10-12 sweeps). **1 WATCH-full**, **3 WATCH-thin**, **6 SKIP**. Also closed **one incoming cross-wiki brief** from OSINT (K288, co-speech gesture benchmark) and consolidated a recurring theme into a new concept page.

### Inbox (2610.* batch)

- **NEW** `@sources/arxiv-2610-13941-sfg-semantic-feedback-guidance.md` + `@concepts/image-to-text-feedback-guidance.md` — in an MMDiT the image stream writes back into the text stream, and that **image-to-text feedback preserves what is already in the image, including its errors**. Suppressing it (Semantic Feedback Guidance) raises FLUX GenEval 0.6661 to **0.7479**, and the **iSFG variant costs zero extra NFE** at ~3% wall-time — an unusually cheap inference-time intervention. Transfers to HunyuanVideo T2V and I2V. **Code ships but there is no LICENSE file and no ComfyUI node.** Grounds two MMDiT-internals pages the wiki already keeps. **WATCH-full.**
- **NEW** `@sources/arxiv-2610-13733-kveil-unlearnable-videos.md` — **defensive**: imperceptible perturbations stop reference-based I2V and video-LoRA from reproducing an identity; WAN2.2 face score 16.79 to **82.66**. First place in both phases of the ECCV 2026 LifeGenIP challenge. **Apache-2.0 code.** It is the **video analogue of the tracked CAP anti-personalization entry** (`@sources/arxiv-privacy-cross-image-anti-personalization-2504-12747.md`). **Routing note: it stays in image-gen, not cybersec** — the perturbation targets the *generator*, not a classifier, so it is not detection-evasion. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-12958-emo-bpo.md` — a name that overpromises: "preference optimization" but **not RL** and not DPO. Two contrastive score branches in a **Grad-TTS diffusion** model, combined as guidance. Genuinely new as a mechanism — it shapes the denoising score field rather than an activation vector, and models the emotion-*contrastive* direction the three tracked steering entries only approximate. Nothing released. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-12993-e3-system.md` — **the skeptical finding is the headline**: EmoData (1,012 hours, six languages, 5,681 speakers) is **described at length but not released**, with no URL, no licence and no stated terms. A genuinely open thousand-hour emotion dataset would be a real asset; this paper does not demonstrate one. **Do not create a dataset page from it.** The Style-RAG and timbre/style-disentanglement ideas are worth keeping. **WATCH-thin.**
- **SKIP** `@sources/arxiv-2610-12410-alignment-generalization-skip.md` — "alignment" is **LLM behavioural alignment**; zero vision content.
- **SKIP** `@sources/arxiv-2610-13673-rough-burgers-skip.md` — pure SPDE/probability theory; no data, code or ML.
- **SKIP** `@sources/arxiv-2610-12431-trajectory-diffusion-skip.md` — robotics; the diffusion model is not the contribution.
- **SKIP** `@sources/arxiv-2610-13420-nanofab-variance-skip.md` — a real conditional DDPM, but domain-locked to semiconductor process variability.
- **SKIP** `@sources/arxiv-2610-13662-asr-tts-augmentation-skip.md` — **"uses TTS" is not "is about TTS"**; the deliverable is an ASR WER delta.
- **SKIP** `@sources/arxiv-2610-13522-robot-failure-dynamics-skip.md` — Cosmos 3 world model, but robotics end to end with gated weights.

### Incoming brief closed (1)

- **NEW** `@sources/arxiv-2610-11669-gesture-benchmark.md` + `@concepts/metric-validity-vs-human-judgement.md` ← `briefs/2026-10-10_k288-gesture-eval.md` (OSINT K288). A co-speech gesture benchmark whose central finding is that **a standard metric (SC) correlates with nothing humans notice** across 101 participants, while semantic scoring and composite predictors do work. Landed in the OSINT inbox and routed here as the video/avatar lane; the PDF did not reach this inbox, so the page is written from the brief.

**Why that brief produced a concept page rather than just a source page.** This is now the **third** independent instance of the same finding in this wiki — after the TTS signal-cleanliness metrics that ranked synthetic audio *above* the real gold recording (`@concepts/tts-objective-eval-metric-panel.md`) and ASR-roundtrip screening masking reading errors (`@concepts/asr-roundtrip-tts-eval-limits.md`). Three subfields, one pattern, discovered independently. `@concepts/metric-validity-vs-human-judgement.md` consolidates them with the practical test: **build a known-best control before trusting any metric**, and prefer the metric that survives it.

### Housekeeping

- **Updated** `sweeps/2026-10-10-daily.md`, `2026-10-11-daily.md` and `2026-10-12-daily.md` — frontmatter added to all three (they were missing it; cleared 3 hard lint errors carried into the session). Chain 10-09 → 10-10 → 10-11 → 10-12 backlinked. The 10-10 and 10-11 sweeps fetched no papers of their own.
- **Naming collision recorded** — **SFG (Semantic Feedback Guidance)** is *not* **SGF+ (Self Gradient Forcing Plus, arXiv:2610.10429)**, already in the wiki. Reversed letters, different papers, different modalities. Both pages now carry the warning.
- **Updated** — bidirectional backlinks across `concepts/federated-daily-research-digest.md`, `concepts/contextual-token-interpretability.md`, `concepts/mllm-dit-video-fusion.md`, `entities/models/flux-1-dev.md`, `sources/arxiv-privacy-cross-image-anti-personalization-2504-12747.md`, `entities/models/wan-2-2.md`, `concepts/likeness-collision-verification.md`, `concepts/emotional-activation-steering-tts.md`, `concepts/prompt-relative-activation-steering.md`, `concepts/persona-audio-stack.md`, `entities/voice-models/cosyvoice2.md`, `concepts/tts-objective-eval-metric-panel.md`, `concepts/asr-roundtrip-tts-eval-limits.md`, `concepts/reconstruction-based-t2v-benchmarking.md`, `sources/arxiv-2610-10415-steerspeech.md`.
- **Updated** `index.md` — 13 rows.
- **Archived** all 10 PDFs to `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/` (verified by exact size, local copies removed); inbox empty.
- **Lint** 0 hard errors.
- **Phase-1** — none. `phase1-wire` hard-stops Image-gen local wires; no ADOPT/GO item needed a wire on CCC, OSINT, TipDrop, Atto, GuruWatcher, Basgiath, poker, Cybersec, Game-dev, Gambling, SEO or CemiSuite.
- **Task routing** — external executors remain sandbox-blocked (grok cannot write its hooks registry), so the digest work ran on in-process subagents. Same limitation as every session since 2026-09-30.

## [2026-10-09] ingest | SGF+ · Memory Forcing · MORCA · GRACE (+ 8 WATCH-thin / 1 ROUTE / 3 SKIP)

Full inbox ingest of **16 NEW** arXiv PDFs — a double batch spanning the 2026-10-08 and 2026-10-09 sweeps (the 10-09 sweep re-listed the 10-08 files still pending). **4 WATCH-full**, **8 WATCH-thin**, **1 ROUTE-cybersec**, **3 SKIP**. Routed one paper to cybersec and recorded a fourth Basgiath metric hook. **No incoming briefs pending** — the cross-wiki backlog was checked and is clear.

### The four WATCH-full items

- **NEW** `@sources/arxiv-2610-10429-sgf-plus.md` + `@concepts/decoupled-gradient-flows-autoregressive-video.md` — SGF+ **measures** a conflict that was previously only suspected: in autoregressive video, one parameter set both writes context into the KV cache and denoises the next frames, and the two roles' gradients **systematically oppose** each other (mean angle 104/106 degrees; all 512 sampled pairs negative cosine). The fix is role-separated parameters kept forward-coupled, trained on the original objective with no auxiliary losses. Five seconds of training rollout extends to **24 hours** of generation with no long-video fine-tune. **Ships Apache-2.0 code and weights** on a Wan2.1-T2V-1.3B student — the most permissive release in the batch. Caveats: it is a training-time change, and inference at 27.96 GB sits just over a 24 GB card.
- **NEW** `@sources/arxiv-2610-11756-memory-forcing.md` + `@concepts/mid-horizon-kv-memory-video.md` — names **mid-horizon forgetting**: a streaming video model keeps only a sink and a rolling FIFO, so anything that scrolls out can never be re-attended. The fix partitions the cache into **sink / archive / working** at unchanged total size, evicting into archive by dissimilarity, and stores raw keys so a **bank-aware RoPE** can re-assign temporal indices outside the trained range. Weights are pending and training is 32x A800, so it is not reproducible today. **The retention claim is shown qualitatively, not scored** — recorded as unquantified.
- **NEW** `@sources/arxiv-2610-10457-morca-cache-scheduling.md` — a learned cache scheduler whose useful inversion is the objective: it optimises **final-video quality** under a speedup **budget**, so you ask for a speedup and it spends the budget, rather than hand-tuning a threshold. Wan2.2 gains +2.22 dB PSNR over SeaCache at 1.8x. Public code, and measured on an **RTX 4090** for the 1.3B model. Missing licence is the one blocker.
- **NEW** `@sources/arxiv-2610-10524-grace-latent-compression.md` — compresses the video VAE while aligning the compressed latent **inside the frozen DiT**, so the generator's own behaviour defines good compression. 8x fewer tokens, 11.1–15.5x faster on Wan2.1. The notable inversion: **reconstruction is worse than a single-latent baseline yet generation is better**.

### WATCH-thin (8)

`@sources/arxiv-2610-10415-steerspeech.md` (third TTS steering paper in ten days — learned rank-16 transform with a monotonic-alpha loss), `@sources/arxiv-2610-11437-edict-timbre-editing.md` (**title correction: single-speaker TTS, not dubbing**; KV-cache rebuild per segment), `@sources/arxiv-2610-11461-srsp-style-planning.md` (reward a planner by the frozen synthesiser's token likelihood), `@sources/arxiv-2610-10264-crossedit.md` (authors decline to release checkpoints citing deepfake risk), `@sources/arxiv-2610-12442-lego-exo-to-ego.md` (**a soft but aligned condition beats a sharp misplaced one**), `@sources/arxiv-2610-12412-worldcast.md` (clients exchange only state; first fully decoupled multi-view world model), `@sources/arxiv-2610-12459-worldguide.md` (learned termination token), `@sources/arxiv-2610-10163-identity-captions.md` (face-gallery matching, but movie-clip artifacts are consent-restricted).

### ROUTE + SKIP

- **ROUTE** `@sources/arxiv-2610-10334-face-deid-routed.md` — face de-identification benchmark. The finding worth carrying: **generative de-identification silently destroys rPPG**, so it trades a visible identity cue for a hidden physiological one; only 3 of 12 methods suppress more than 80% of identities. Routes to cybersec (`briefs/2026-10-09_face-deid-from-image-gen.md`), with a kept cross-link to `@concepts/likeness-collision-verification.md` because it bears on right-of-publicity risk.
- **SKIP** `@sources/arxiv-2610-11956-rafc-skip.md` — robotics; the one generalisable finding is that a **misaligned future is worse than no future** (54.8% vs 54.0%), so a conditioning signal needs a rejection path.
- **SKIP** `@sources/arxiv-2610-10009-pde-wellposedness-skip.md` — pure PDE analysis; "diffusion" means Cahn-Hilliard mass diffusion, not diffusion models.
- **SKIP** `@sources/arxiv-2610-11897-ssh-cavity-skip.md` — **SSH = Su-Schrieffer-Heeger, not Secure Shell**; cavity QED theory.

### Basgiath (Minecraft) — brief #4 written

Memory Forcing's **leave-and-return retrieval** is exactly the world-gen round-trip test — walk away, come back, is the terrain still the same place — and none of the three existing Basgiath briefs cover it (LoGo reads rendered output for popping, S2PD counts rule violations, the Physics Exam brief supplies the harness structure). **Wrote it as brief #4** (`../dragon-rider-map/briefs/2026-10-09_leave-and-return-round-trip-check.md`): fingerprint landmarks on first visit, leave, return, diff — reported as a **retention-over-horizon curve** rather than a pass/fail, because a binary hides where the memory actually runs out. Delta-from-short-to-long-horizon is likewise a reusable stability score. **WorldCast** additionally offers a concept-level architecture reference: its "exchange only state, render locally" design is what synchronised multiplayer worlds look like, and its lineage cites Solaris, a Minecraft multiplayer world model. Both are recorded here, and the leave-and-return check became **brief #4**: `../dragon-rider-map/briefs/2026-10-09_leave-and-return-round-trip-check.md`. WorldCast stays a recorded architecture reference, not a brief.

### Housekeeping

- **Updated** `sweeps/2026-10-08-daily.md` and `sweeps/2026-10-09-daily.md` — frontmatter added to both (they were missing it; cleared 2 hard lint errors carried into the session). Chain 10-07 → 10-08 → 10-09 backlinked.
- **Mapping correction during lint** — the 10-09 sweep re-lists the eight 10-08 files because they were still pending when it ran, so the first eight source pages initially cited the wrong sweep. Repointed to 10-08 and moved `@concepts/decoupled-gradient-flows-autoregressive-video.md` into the 10-08 sweep accordingly.
- **Updated** — bidirectional backlinks across `concepts/federated-daily-research-digest.md`, `entities/models/wan-2-2.md`, `concepts/autoregressive-video-foresight-training.md`, `concepts/serial-to-parallel-diffusion-schedule.md`, `concepts/one-step-autoregressive-video-distillation.md`, `concepts/latent-spatial-memory-video-world-models.md`, `concepts/implicit-memory-retrieval-video-world-models.md`, `concepts/budget-aware-diffusion-caching.md`, `concepts/vae-latent-space-downstream-diffusion.md`, `concepts/world-models-video-generation.md`, `concepts/multi-agent-cross-view-video-world-models.md`, `entities/models/hunyuanvideo-1-5.md`, `concepts/camera-controlled-video-generation.md`, `concepts/query-warped-video-motion-control.md`, `concepts/emotional-activation-steering-tts.md`, `concepts/prompt-relative-activation-steering.md`, `entities/voice-models/qwen3-tts.md`, `entities/voice-models/cosyvoice2.md`, `concepts/persona-audio-stack.md`, `concepts/joint-audio-visual-instruction-editing.md`, `concepts/likeness-collision-verification.md`, `concepts/multi-angle-dataset-prep.md`.
- **Updated** `index.md` — 18 rows.
- **Archived** all 16 PDFs to `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/` (verified by exact size, local copies removed); inbox empty.
- **Lint** 0 hard errors.
- **Phase-1** — none. `phase1-wire` hard-stops Image-gen local wires; no ADOPT/GO item needed a wire on CCC, OSINT, TipDrop, Atto, GuruWatcher, Basgiath, poker, Cybersec, Game-dev, Gambling, SEO or CemiSuite.
- **Task routing** — external executors were tested and are still sandbox-blocked (grok cannot write its hooks registry), so the digest work ran on in-process subagents. Same limitation as every session since 2026-09-30.

## [2026-10-08] ingest | Loud and Clear · Physics Exam · BASA · Local Style Control (+ 2 ROUTE-cybersec) + Basgiath brief #3

Full inbox ingest of **8 NEW** arXiv PDFs (2026-10-07 sweep). **4 WATCH-full**, **2 WATCH-thin**, **2 ROUTE-cybersec**, **0 SKIP**. Opened the third **Basgiath (Minecraft)** brief and routed two attack/forensics papers to cybersec. **No new incoming briefs this session** — the cross-wiki backlog was already clear.

### Inbox (2610.* batch)

- **NEW** `@sources/arxiv-2610-07647-loud-and-clear-intelligibility-steering.md` + `@concepts/prompt-relative-activation-steering.md` — training-free activation steering on **Qwen3-TTS** to induce Lombard-style hyper-articulation for intelligibility in noise. The mechanism is the contribution: **Prompt-Relative Activation Steering** targets an *absolute* projection relative to the prompt baseline rather than applying an accumulating increment, which stops the token-over-token drift that plagues naive steering in autoregressive models. WER drops **7-22% at 1 dB SNR** across four languages with speaker similarity at 89-95%, matching a *trained* baseline with no training. **No code, no weights, no licence.** **WATCH-full.**
- **NEW** `@sources/arxiv-2610-08791-world-models-physics-exam.md` — a **reference-free, measurement-based** physics benchmark for video generation: 40 tasks over nine domains, with observables extracted programmatically (SAM2, CoTracker3, ROI photometry) rather than judged by a VLM. That is genuinely new against the wiki's VideoPhy2 / PhyWorldBench / Principia lineage. Best model **Seedance-2.5 at 57.76/100**; every model scores zero on melting ice. **No repo, dataset or licence** confirmed — homepage 404s. **WATCH-full.**
- **NEW** `@sources/arxiv-2610-08772-basa-sparse-attention.md` + `@concepts/sparse-attention-without-custom-kernels.md` — BASA gets sparsity from **computation structure** (shifted local windows) instead of a custom kernel, so stock SDPA suffices. FLUX 2.443x measured against a 2.713x ceiling; Wan2.1 4.52x at 90% sparsity with VBench quality essentially held. **The honest caveat, recorded on both pages: "backend-agnostic" means kernel- and framework-free, NOT hardware-portable** — everything ran on one A100. It also needs rank-128 LoRA distillation, so it is not training-free. **WATCH-full.**
- **NEW** `@sources/arxiv-2610-08704-local-content-style-control.md` — lifts ControlNet strength and IP-Adapter image scale from scalars to **per-location spatial maps**, giving a 2x2 retouching vocabulary (free regeneration, content-lock, style-relax, identity-preserve). Training-free on SDXL-Lightning, fits 24GB. CC-BY paper but **no code**, and neither ComfyUI nor A1111 exposes a spatial IP-Adapter weight map, so adoption needs a custom node. **WATCH-full.**
- **NEW** `@sources/arxiv-2610-07575-pronunciation-rl-japanese-tts.md` — computes the GRPO reward in the **kana domain** because orthographic character error rate is a poor proxy for Japanese kanji polyphony. Kana CER falls 9.65% to 7.17% and converges in 4k steps instead of 18k. The transferable idea is the *domain-matching principle*, not the pipeline: Japanese-only, proprietary base model, no code or weights. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-08780-depthworld.md` — robot world model with a calibration pipeline producing DROID-3D (71,100 episodes). The reusable trick is **depth-as-a-tile inside a frozen VAE latent**, which adds a modality without retraining the VAE and improves RGB by +1.48 dB PSNR. Code and weights ship, but the model wants robot rigs with three calibrated cameras. **WATCH-thin.**
- **ROUTE** `@sources/arxiv-2610-08331-stca-av-vlm-attack-routed.md` — spatial + temporal PGD perturbations composed against black-box autonomous-driving VLMs; Qwen2.5-VL attack success 45% to 84.2%. **Attack methodology, not generation** — no diffusion or image generator anywhere in the pipeline. Routes to cybersec.
- **ROUTE** `@sources/arxiv-2610-08417-lipda-lipsync-forensics-routed.md` — LipDA detects and *attributes* lipsync forgeries via lip-motion vs head-pose inconsistency. AUC 99.42, attribution 97.5% across 15 generators. **Image-gen footnote worth keeping: LatentSync is correctly attributed 97.5% of the time, and ComplexSync and FlowAct-R2 are absent from the test set**, so their forensic robustness is untested. Also noted: LipDA's attribution leans on generator leakage, so read the numbers as "fingerprints are distinctive", not "forgeries are detectable in the wild". Routes to cybersec.

### Basgiath (Minecraft) — brief #3, a harness pattern this time

The Physics Exam benchmark's **structure** maps onto the unattended terrain validator better than its metrics do: define each test as (stated assumptions + fixed initial input + measurable criteria), extract observables programmatically, map residual to a score, and **gate scoring on an observability screen** so unmeasurable cases are excluded rather than failed. Wrote `../dragon-rider-map/briefs/2026-10-08_physics-exam-harness-pattern.md`. This is the third Basgiath brief and the first that is a *harness architecture* rather than a metric — it complements S2PD's transition-validity check and LoGo's voxel reprojection check. The paper's own metrics (pendulum periods, Snell's law) do not transfer; only the architecture does.

### Incoming briefs

**None this session.** The cross-wiki backlog was checked and is clear — the last inbound OOD route was `k401` (2026-10-06), closed in the previous session. Two outbound briefs were written this session (see routing below).

### Housekeeping

- **Updated** `sweeps/2026-10-07-daily.md` — frontmatter added (it was missing; cleared a hard lint error carried into the session). Chain 10-06 to 10-07 backlinked.
- **Updated** — bidirectional backlinks across `concepts/federated-daily-research-digest.md`, `concepts/persona-audio-stack.md`, `concepts/emotional-activation-steering-tts.md`, `entities/voice-models/qwen3-tts.md`, `concepts/best-of-k-speaker-verified-tts.md`, `concepts/style-content-dual-reference-generation.md`, `concepts/input-stable-sparse-attention-video.md`, `concepts/budget-aware-diffusion-caching.md`, `entities/models/wan-2-2.md`, `concepts/world-models-video-generation.md`, `concepts/video-generation-physical-executability.md`, `entities/lipsync/latentsync.md`, `concepts/asr-roundtrip-tts-eval-limits.md`.
- **Updated** `index.md` — 10 rows.
- **Archived** all 8 PDFs to `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/` (verified by exact size, local copies removed); inbox empty.
- **Lint** 0 hard errors.
- **Phase-1** — none. `phase1-wire` hard-stops Image-gen local wires; no ADOPT/GO item needed a wire on CCC, OSINT, TipDrop, Atto, GuruWatcher, Basgiath, poker, Cybersec, Game-dev, Gambling, SEO or CemiSuite. The two cybersec routes are reference routes, not runtime wires.

## [2026-10-07] ingest | S2PD · TTS metric panel · ChronoWorld · RealtimeWAM · UniSlider · AuraSE (+ 1 SKIP / 1 ROUTE) + 2 incoming briefs

Full inbox ingest of **8 NEW** arXiv PDFs (2026-10-06 sweep). **2 WATCH-full**, **4 WATCH-thin**, **1 SKIP**, **1 ROUTE-cybersec**. Also closed **2 incoming cross-wiki briefs** from cybersec and opened a second **Basgiath (Minecraft)** brief.

### Inbox (2610.* batch)

- **NEW** `@sources/arxiv-2610-06847-s2pd.md` + `@concepts/serial-to-parallel-diffusion-schedule.md` — S2PD denoises **serially at high noise, then in parallel at low noise**, so causal structure is decided where causality matters. Conway invalid transitions per rollout **9.4 to 0.0**; chess 51.0 to 12.3; ~**2x faster** than the causal baselines it beats. **Code, datasets and weights released** — the only such release in this batch, and the reason it is WATCH-full. Schedule change, not a model change, so it is distinct from the wiki's DMD/DMAD distillation entries. **Basgiath hook: yes** (see below).
- **NEW** `@sources/arxiv-2610-06057-turkish-tts-eval.md` + `@concepts/tts-objective-eval-metric-panel.md` — an 18-metric panel over four zero-shot TTS systems against the same speaker's gold recordings. The decisive finding: **several systems score higher than the real recording** on signal-cleanliness metrics (DNSMOS-Pro 4.225 vs gold 3.601), so those metrics are floors, not rankings. **Speaker similarity is the only dimension where gold was reliably highest** — the one trustworthy rank. Also: one system won zero metrics in aggregate yet collapsed specifically on short input, so length must be stratified. **WATCH-full** for the methodology.
- **NEW** `@sources/arxiv-2610-06687-chronoworld.md` — 4D world generation on **Wan2.1 I2V** adding **Spatiotemporal Epipolar Causal Attention** (epipolar + causal masks as attention bias) and a 4D-Gaussian consistency graph with prune/retrieve. Beats MotionCtrl/CameraCtrl/GEN3C/DeepVerse/Neoverse; FVD-4D 177.41 vs 216.67. **No weights**; 8x A100. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-06617-realtimewam.md` — robotic world-action model; teacher-anchored consistency distillation plus cross-expert wavefront pipelining. **12.2 ms on H100, 27.2 ms on RTX 4090D**, ~25x. Code + checkpoints released via ModelTC/LightX2V. Not a video generator (it outputs arm actions), so tracked for the acceleration pattern only. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-06831-unislider.md` — rank-32 LoRA on **Flux.2-Klein-4B** that makes perceptual distance linear in slider value; monotonicity 5x better than the next best; wins 82% of 2AFC. Backbone-specific, 2 h train per backbone, **no code released**. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-06632-aurase-speech-enhancement.md` — names four speech-hallucination modes (word changes, phonetic insertion, weak-speech dropping, speaker drift) and attacks them with a transcript-anchored MMDiT plus inference policy optimization. **No code, no weights.** Trained on noisy-real, so clean synthetic TTS input is out of distribution — hallucination risk rises rather than falls. **WATCH-thin.**
- **ROUTE** `@sources/arxiv-2610-06339-babelfake-routed.md` — BabelFake, 399k clips / 1,323 h / 5 languages, consent-sourced audio-visual **detection** benchmark. Best detector AUC 79.79; **detectors degrade sharply when visual fakes keep authentic audio**. Not a generation resource and every manipulation method it uses is already catalogued here, so it routes to cybersec (`briefs/2026-10-07_babelfake-from-image-gen.md`). Image-gen Phase-1: none.
- **SKIP** `@sources/arxiv-2610-06765-arbor-medical-lora-skip.md` — ARBOR routes LoRA rank-one atoms by **clinical specialty/operation tags**. The routing criterion is text-token taxonomy with no vision-DiT analogue; diffusion LoRA already has AdaLoRA for module-level rank allocation. LLM-only.

### Incoming briefs closed (2)

Both were **out-of-domain routes from cybersec**, arriving in *that* wiki's inbox and correctly pushed here. Neither paper was in this wiki, and neither PDF reached this inbox — the pages are written from the routing briefs, which is stated on each page.

- **NEW** `@sources/arxiv-2610-02045-form-and-void-agent.md` + `@concepts/staged-composition-agent.md` ← `k394-ood-routing-image-gen`. FaV-A generates entangled positive/negative-space artwork with a three-stage mask-free pipeline. **The transferable pattern: each stage consumes the previous stage's *artifact*, not a restatement of it** — that is what holds a boundary one prompt cannot. Closed-API Gemini, no automatic metric, so it is a technique to reimplement rather than a tool.
- **NEW** `@sources/arxiv-2610-06844-contextual-reader-dit.md` + `@concepts/contextual-token-interpretability.md` ← `k401-ood-routing-image-gen`. MM-DiT contextual tokens encode the emerging scene, stay readable **even with an empty prompt**, and their readability correlates with human preference; Contextual Alignment improves output. Note this paper was **cap-skipped by the 10-06 sweep** (8-file limit) — the brief is why it is now covered at all.

### Basgiath (Minecraft) — second brief, and this one is checkable

S2PD's **invalid-transitions-per-rollout** metric — parse output into symbolic states, define permitted transitions, count violations — is a direct fit for the unattended world-gen test bench. Bedrock terrain is already symbolic, so it is easier here than in the video case. Wrote `../dragon-rider-map/briefs/2026-10-07_s2pd-transition-validity-bench.md`. Unlike the 10-06 LoGo hook, **S2PD ships code and weights**, so it is testable today. The brief recommends writing the permitted-transition rule list first, since that list is the actual definition of a valid world.

### Housekeeping

- **Updated** `sweeps/2026-10-06-daily.md` — frontmatter added (it was missing; this cleared a hard lint error carried into the session). Chain 10-05 to 10-06 backlinked.
- **Bug caught during lint** — cross-wiki refs were written as `@cybersecurity-wiki/wiki/sources/...`; the alias already resolves to `.../wiki/`, so the extra segment produced 4 dangling cross-wiki links. Fixed to `@cybersecurity-wiki/sources/...`.
- **Updated** — bidirectional backlinks across `concepts/federated-daily-research-digest.md`, `entities/models/wan-2-2.md`, `concepts/video-generation-physical-executability.md`, `concepts/camera-controlled-video-generation.md`, `concepts/multi-view-3d-consistent-world-models.md`, `concepts/world-models-video-generation.md`, `entities/models/mowam.md`, `concepts/asr-roundtrip-tts-eval-limits.md`, `concepts/persona-audio-stack.md`, `concepts/best-of-k-speaker-verified-tts.md`, `concepts/causal-multi-turn-image-editing.md`, `concepts/mllm-mid-generation-video-correction.md`, `concepts/agentic-video-editing-orchestration.md`, `concepts/mllm-dit-video-fusion.md`, `concepts/one-step-autoregressive-video-distillation.md`.
- **Updated** `index.md` — 14 rows.
- **Archived** all 8 PDFs to `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/` (verified by exact size, local copies removed); inbox empty.
- **Lint** 0 hard errors.
- **Phase-1** — none. `phase1-wire` hard-stops Image-gen local wires; no ADOPT/GO item needed a wire on CCC, OSINT, TipDrop, Atto, GuruWatcher, Basgiath, poker, Cybersec, Game-dev, Gambling, SEO or CemiSuite. The BabelFake route to cybersec is a reference route, not a runtime wire.

## [2026-10-06] ingest | DriftTTS · masked-diffusion TTS scaling · LoGo · ProAR · World Embedding Benchmark (+ 4 SKIP / 1 ROUTE) + 5 incoming briefs

Full inbox ingest of **10 NEW** arXiv PDFs (2026-10-02 → 10-05 sweeps). **0 WATCH-full**, **6 WATCH-thin**, **3 SKIP**, **1 ROUTE-game-dev**. Also closed **5 unprocessed cross-wiki incoming briefs** and opened the first **Basgiath (Minecraft)** brief.

### Inbox (2610.* batch)

- **NEW** `@sources/arxiv-2610-03390-drifttts.md` — DriftTTS, the first "drifting" (distribution-matching) TTS: no pretrained teacher, no distillation, no adversarial discriminator. Blind MOS 4.18 vs Matcha-TTS 3.96 at 4 NFE; 1.58x decoder speedup. **But LJSpeech single-speaker only — no zero-shot cloning**, so it cannot replace Fish-Speech / CosyVoice2 / IndexTTS-2. No licence stated. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-03320-masked-diffusion-tts-test-time-compute.md` + `@concepts/best-of-k-speaker-verified-tts.md` — zero-shot TTS **scaling study** (not a SOTA model). Core finding: refinement steps close 86.2% of the reachable intelligibility range but only 46.4% of the identity range (1.86x asymmetry); best-of-8 **speaker-verified search** beats 16-step refinement on identity (+0.0365 SIM). Two operator constraints: **62% of the residual identity gap is the codec**, and the **optimal prompt length is 3 s** (longer hurts). The reranking heuristic is the usable output. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-03636-logo-video-consistency.md` — LoGo adds **voxelized local-global credit assignment** to a 3D-consistency reward, so failures are localized instead of collapsed to one scalar; beats its own global-only ablation and VideoGPA/World-R1. Bases (Lingbot2 / Lyra2 / UniWorld 14B) are **outside the Wan lineage**; 64xH100; release claimed but no repo URL printed. **WATCH-thin.** Portable asset = the voxel consistency *metric*.
- **NEW** `@sources/arxiv-2610-03664-proar.md` — ProAR makes AR video goal-directed via a **goal-frame Outcome** anchor plus a **Transition** alignment (same forward pass, unlike Video-Mirai). Built on **Wan2.2-TI2V-5B** (already in this wiki's lineage); VBVR mean 0.663 to 0.801; trains ~4x faster. No weights released; B200-scale training. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-03632-world-embedding-benchmark.md` — physical information in **video embeddings**; alignment-vs-recoverability trade-off (physics adaptation lifts cross-family to 98.2% but degrades regression). **Correction recorded: no Minecraft, no Habitat** — the sims are OpenFOAM / FEniCSx / Chrono / Meep. **WATCH-thin.**
- **SKIP** `@sources/arxiv-2610-03326-traj-mc-skip.md`, `@sources/arxiv-2610-03665-pivot-sd-skip.md` — both are masked-diffusion **language** models. The word "diffusion" is the trap; a visual DiT has no token-masking trajectory, so neither transfers. Pivot-SD is token-weighted SFT, **not** score distillation.
- **SKIP** `@sources/arxiv-2610-03622-cornav-skip.md` — construction-site robot navigation; no generative model at any layer.
- **SKIP** `@sources/arxiv-2610-02092-tess-meta-network-skip.md` — meta-network data selection for **LLMs** (Alpaca/Dolly, Llama-3-8B, Qwen2.5-7B). No image or video modality, so it does not touch this wiki's image/video dataset-curation track.
- **ROUTE** `@sources/arxiv-2610-02023-sphere-routed.md` — SPHERE (VR indoor scene generation, Unity + Objaverse). LLM spatial-preference learning + human-in-the-loop RL; not a diffusion model and not runnable on media hardware. Routed to **game-dev** (`briefs/2026-10-06_sphere-vr-scene-routing.md` on that wiki). Image-gen Phase-1: none.

### Basgiath (Minecraft) hook — first one opened

LoGo's voxel-space 3D-consistency **metric** is a real fit for Basgiath's stated need for an unattended world-gen test bench: per-voxel reprojection error localizes terrain holes and popping, where a global scalar cannot. Wrote `../dragon-rider-map/briefs/2026-10-06_logo-voxel-consistency-metric.md`. **Caveat recorded in the brief:** the metric, not the implementation, transfers; LoGo trains on 64 H100s against unreleased 14B backbones. ProAR has a speculative conceptual hook only (recorded, not actionable).

### Incoming briefs closed (5)

- **NEW page** `@entities/persona-ops/moneyprinterturbo.md` ← `2026-08-20_moneyprinterturbo-video-gen-size-skip.md`. Distinct from the existing `@entities/persona-ops/moneyprinter.md` (different repo, same theme). MIT, **SIZE-SKIP ~536 MB** → `wont_wire`.
- **Marked processed, page already existed** — `2026-08-19_k242-watermarks-remover` (→ `entities/tools/watermarks-remover.md`), `2026-09-09_k258-ls-image-notes` (→ `entities/models/mai-image-2-6.md`), `2026-09-11_k259-vidhalloc` (→ `sources/arxiv-2609-09895-vidhalloc.md` + `entities/benchmarks/vidhalloc.md`).
- **Marked processed, no page** — `2026-08-11_k231-infographic-svg` (antvis/Infographic SVG streaming). Reference-only: an SVG data-viz library is not generative media, and the SVG lineage belongs to Atto. Matches the 2026-05-21 precedent for dead-end/reference-only briefs.

### Housekeeping

- **Updated** `sweeps/2026-10-03/04/05-daily.md` — frontmatter added (all three were missing it; this cleared 3 hard lint errors carried into the session). Chain 10-02 → 10-03 → 10-04 → 10-05 backlinked.
- **Bug caught during lint** — the DriftTTS source file is `arxiv-2610-03390-drift**tt**s.md` (drift + TTS). Three pages initially referenced `...-driftts.md`, producing 3 dangling links and 1 missing @path. Fixed by aligning the references to the real filename.
- **Updated** — bidirectional backlinks across `concepts/persona-audio-stack.md`, `concepts/waveform-native-flow-matching-tts.md`, `concepts/emotional-activation-steering-tts.md`, `concepts/world-models-video-generation.md`, `concepts/camera-controlled-video-generation.md`, `concepts/autoregressive-video-foresight-training.md`, `entities/models/wan-2-2.md`, `concepts/federated-daily-research-digest.md`, `entities/persona-ops/*`.
- **Updated** `index.md` — 12 rows.
- **Archived** all 10 PDFs to `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/` (verified by exact size, local copies removed); inbox empty.
- **Lint** 0 hard errors.
- **Phase-1** — none. `phase1-wire` hard-stops Image-gen local wires; no ADOPT/GO item needed a wire on CCC, OSINT, TipDrop, Atto, GuruWatcher, Basgiath, poker, Cybersec, Game-dev, Gambling, SEO or CemiSuite.

## [2026-10-02] ingest | DMAD · HiPhy · GenCine · Moore/Escher · ATR · Articulatory TTS (+ 2 SKIP) + 3 incoming briefs

Full inbox ingest of **8 NEW** arXiv PDFs (2026-10-02 sweep). **1 WATCH-full**, **6 WATCH**, **2 SKIP**. Also folded **3 unprocessed cross-wiki incoming briefs** into wiki pages.

### Inbox (2610.* batch)

- **NEW** `@sources/arxiv-2610-02188-dmad.md` + `@concepts/adversarial-distribution-matching-distillation.md` — DMAD recasts DMD as classification; two discriminator heads replace the score critic and online teacher; Proposition 1 proves the logit gradient equals DMD's. **Wan2.1 4-step VBench 84.70 (1.3B) / 85.15 (14B)** beat DMD2, rCM and the 50-step teacher; ~4.2x cheaper per generator update. No code/weights yet, no licence. **WATCH-full.**
- **NEW** `@sources/arxiv-2610-02197-hiphy.md` — first **multi-principle** physical RL for T2V; per-principle temporally-ordered sub-stage reward streams + GRPO on a frozen backbone; VideoPhy2 PC 88.6 vs Wan2.1 49.1; H200-scale training, not released. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-02180-generative-cinematographer.md` — lifts one image to a 3D point cloud, authors camera path + 3D motion handles; Wan2.1-Fun-14B + VACE-style side branch; gains over Wan-Move marginal, no release. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-02210-moore-escher-penrose.md` + `@concepts/constrained-braided-diffusion-sampling.md` — **corrected classification**: the title reads as maths art but this is a generative-model paper. Conformal map + Penrose-consistent generalized inverse (T·T†·T = T, idempotent projection) + braided source/transformed denoising on a frozen T2I (FLUX). Qualitative only, no code, no licence. **WATCH.**
- **NEW** `@sources/arxiv-2610-00825-align-then-reason.md` — reference-free lip-sync **judge** scoring candidate text against silent video (content + timing); mean AUC 0.920 vs 0.610; frontier models fail temporal axes. Netflix-proprietary data, no code/weights. Complements, does not replace, SyncNet LSE-C/D. **WATCH-thin.**
- **NEW** `@sources/arxiv-2610-00735-articulatory-source-filter-tts.md` — vocal-tract kinematics (EMA) as filter control; ties XTTS on WER at 33M params but loses spectral fidelity to StyleTTS2/HierSpeech++; demo page only. **WATCH-thin.**
- **SKIP** `@sources/arxiv-2610-01378-speech-provenance-skip.md` — provenance schema + audit of a private care-handoff TTS corpus. Not detection, not watermarking, no tool, no code, no licence.
- **SKIP** `@sources/arxiv-2610-02136-mirto-skip.md` — clinical brain-MRI UAD evaluation protocol; diffusion appears only as detector under test. No sibling wiki covers clinical neuroimaging.

### Incoming briefs folded (3)

- **NEW** `@sources/arxiv-2607-19315-erank-image-richness.md` ← `briefs/2026-07-22_k144-erank-image-richness-from-seo.md` — ERank effective-rank richness for dataset selection; `wont_wire` (no public code; prune direction is task-dependent).
- **NEW** `@sources/arxiv-2607-21582-instruction-factor-bias.md` ← `briefs/2026-07-26_k146-instruction-factor-bias-from-seo.md` — Factor Dominance Rate diagnostic; `wont_wire` (robotics policy result; transfer is analogical).
- **NEW** `@sources/arxiv-2608-13513-tabsom-tabular-to-image.md` ← `briefs/2026-08-14_k158-tabsom-tabular-to-image-from-seo.md` — **SKIP**: tabular-to-image encoding for CNN classification, no generative-media application. Page kept as routing record.
- **Already processed** — `briefs/2026-08-13_k157-agentic-i2v-self-improvement-from-seo.md` and `briefs/2026-08-13_from-cyber-ood-i2v-agentic-optimization.md` both converge on arXiv:2608.12290, already covered by `@sources/arxiv-2608-12290-agentic-i2v.md` + `@entities/models/agentic-i2v.md`. Marked processed.

### Housekeeping

- **Updated** `sweeps/2026-10-01-daily.md` + `sweeps/2026-10-02-daily.md` — frontmatter added (both were missing it; the 10-01 sweep had an empty inbox). Sweep chain 09-30 → 10-01 → 10-02 backlinked.
- **Updated** `entities/models/wan-2-2.md`, `concepts/one-step-autoregressive-video-distillation.md`, `entities/models/longlive-plug.md`, `concepts/plug-and-play-distillation-lora.md`, `concepts/grpo-i2v-post-training.md`, `concepts/video-generation-physical-executability.md`, `concepts/camera-controlled-video-generation.md`, `concepts/multi-shot-audio-video-evaluation.md`, `concepts/persona-audio-stack.md`, `concepts/multi-angle-dataset-prep.md`, `concepts/federated-daily-research-digest.md` — bidirectional backlinks.
- **Updated** `index.md` — 13 rows.
- **Archived** all 8 PDFs to `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/` (verified by exact size, local copies removed); inbox empty.
- **Lint** 0 hard errors.
- **Phase-1**: none — `phase1-wire` hard-stops Image-gen local wires; no item required a wire on another surface.

## [2026-09-30] ingest | LongLive-Plug · EmoRES-TTS · RGOR · CLeaR · FracGen (+ 3 SKIP)

Full inbox ingest of **8 NEW** arXiv PDFs (2026-09-30 sweep). **2 WATCH-full**, **3 WATCH-thin**, **3 SKIP**. All 8 PDFs **archived to egress-fi** (`cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`, verified by size, local copies removed). Run via the Terminal panel because the Bash sandbox blocks outbound network.

- **NEW** `@sources/arxiv-2609-38154-longlive-plug.md` — NVIDIA once-for-all distillation: CFG + few-step + long-context LoRAs trained once, merged into 54 downstream video models; 20–50 steps → 4; ~80 H100-h base cost. **WATCH-full.**
- **NEW** `@entities/models/longlive-plug.md` — entity; **Apache-2.0**, ~2.7k stars, weights at HF `Efficient-Large-Model/longlive-plug`. **Clone deferred** (network denied).
- **NEW** `@concepts/plug-and-play-distillation-lora.md` — the decoupled-functional-LoRA technique; contrasts with coupled CausVid / Self-Forcing adapters.
- **NEW** `@sources/arxiv-2609-38157-emores-tts.md` — Meta FAIR training-free emotion steering. **WATCH-full (technique).**
- **NEW** `@entities/voice-models/emores-tts.md` — **CC BY-NC 4.0** (non-commercial) and a thin layer over un-vendored CoCoEmo → `wont_wire` for the commercial persona track.
- **NEW** `@concepts/emotional-activation-steering-tts.md` — shared/residual steering-vector decomposition; layer indices (IndexTTS-2 1/6/8, CosyVoice2 14/17) are backbone-specific.
- **NEW** `@sources/arxiv-2609-38019-rgor-beyond-lip-sync.md` — lipsync on LatentSync-1.6; **negative finding**: released Wav2Lip/LatentSync/MuseTalk inference code references the edited frame, inflating paired metrics (LatentSync LPIPS 0.334→0.262 corrected). No code or weights. **WATCH-thin.**
- **NEW** `@sources/arxiv-2609-38136-clear-style-transfer.md` — NeurIPS 2026 training-free style transfer; repo has **no LICENSE** → adoption NO-GO. **WATCH-thin.**
- **NEW** `@sources/arxiv-2609-38152-fracgen.md` — JHU Wan 2.1-1.3B LoRA with height-concatenated physics-map latents; no code/weights. **WATCH-thin.**
- **SKIP** 2609.38042 (radio-astronomy HISA CNN), 2609.38104 (PPT LLM decoding, no code), 2609.38172 (PRISM humanoid robotics; V2V is the closed Seedance 2.0 cloud API). No sibling wiki wants any of the three.
- **Updated** `entities/models/wan-2-2.md`, `entities/voice-models/indextts-2.md`, `entities/voice-models/cosyvoice2.md`, `entities/lipsync/latentsync.md`, `entities/lipsync/complexsync.md`, `concepts/style-content-dual-reference-generation.md`, `concepts/video-generation-physical-executability.md`, `concepts/one-step-autoregressive-video-distillation.md`, `concepts/activation-steering-video-generation.md`, `concepts/federated-daily-research-digest.md`, `sweeps/2026-09-29-daily.md` — bidirectional backlinks.
- **Updated** `sweeps/2026-09-30-daily.md` — frontmatter added; this cleared the pre-existing 1-page "no frontmatter" hard lint error carried into the session.
- **Updated** `index.md` — 9 rows.
- **Lint** 0 hard errors (bidirectional gaps 0, dangling 0, missing @path 0, cross-wiki dangling 0, no-frontmatter 0).
- **Phase-1**: none — `phase1-wire` hard-stops Image-gen local wires. No ADOPT/GO item required a wire on another surface.

## [2026-09-29] ingest | FlowAct-R2 · RefGAP · DynaTokens · GeoVerse (+ 4 TTS / 1 ROUTE CCC)

Full inbox ingest of **8 NEW** arXiv PDFs from 2026-09-29 sweep. **7 WATCH**, **1 ROUTE** (PRM → CCC stub). Archived to egress-fi. Phase-0: SEmoEdit MIT stub — **defer clone**. Image-gen Phase-1: **none**. Cybersec **09-28 trio** briefs routed to cybersec-wiki.

## [2026-09-29] cross-wiki | OOD RISE T2I red-team (from Cybersec)

- **OOD route** — arXiv 2609.34920 RISE iterative strategy evolution for modern T2I. Image-gen primary. Cybersec OOD `@cybersecurity-wiki/sources/arxiv-2609-34920-rise-t2i-redteam-ood.md`.

## [2026-09-28] ingest | ComplexSync · DyMD · TemplateCraft (+ 4 WATCH / 3 ROUTE / 5 SKIP)

Full inbox ingest of **12 NEW** arXiv PDFs (4 from 09-26/27 sweep + 8 from 09-28 sweep). **Archive: FAILED** (egress-fi SSH timeout) — PDFs remain in `research to be indexed/`; retry when tunnel up. Lint 0 hard. Phase-1: **none**.

### WATCH — 5
ComplexSync · CacheReforge · Heterogeneous-attention video · DyMD · TemplateCraft

### ROUTE — 3
Cybersec: EvasionBench · TTS detection evidence · passive image-origin limits

### SKIP — 4
EHR IR · SemMSA · Khmer TN · McKean dynamics

## [2026-09-25] schema | ccc-wiki alias + Grok-gated follow-ups

Added `ccc-wiki` to `CLAUDE.md` Related Wikis; `@ccc-wiki/...` cross-link on LLM graders ROUTE source. Grok CLI: **NOW** alias only; **DEFER** ViRDM clone, RunPod paid bootstrap, Type-D batch, handoff template; **SKIP** EditVoice demo listen. RunPod `bringup.sh` not executed (no operator spend OK).

## [2026-09-25] deep-read | WanPE · EditVoice · AV-GRPO · ViRDM · Looped TTS (+ CCC cross-route)

Deep-read on five WATCH sources (arXiv HTML). ViRDM Phase-0 **GO** for `neu-vi/ViRDM` (Apache-2.0, code-only). CCC stub written locally (OpenRouter route-task could not fetch arXiv).

## [2026-09-25] ingest | WanPE · EditVoice · AV-GRPO · ViRDM (+ 1 TTS / 1 ROUTE / 2 SKIP)

Full inbox ingest of **8 NEW** arXiv PDFs. Archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Phase-0: **no clones** (LLM graders GitHub 404; no SPDX repos on WATCH set).

### WATCH-full — 5
ViRDM · Looped flow-matching TTS · AV-GRPO · EditVoice · WanPE

### ROUTE — 1
CCC: LLM graders CS exams

### SKIP — 2
Polymer BSW · Augur synthetic decision lab

### Sweep + index
`2026-09-25-daily.md` ingested + inbox cleared. Fixed broken `wiki/index.md` stub lines (duplicate orphans).

## [2026-09-24] ingest | EmphTTS · MotionSpec · AR video memory (+ 4 WATCH / 2 SKIP)

Full inbox ingest of **8 NEW** arXiv PDFs. Archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Phase-0: **no clones** (Whisper prune repo null SPDX; Awesome-AR-Video-Memory is list-only MIT).

### WATCH-full — 4
Speaker unlearning ZS-TTS · EmphTTS · MotionSpec · AR video memory

### WATCH-thin — 2
Whisper encoder prune · PointCast

### SKIP — 2
Neuromodulation fMRI · Robot denoising control

### Sweep
`2026-09-24-daily.md` ingested + inbox cleared.

## [2026-09-23] ingest | WorldCrafter · VideoX-Qwen · Nemotron VoiceChat (+ 11 WATCH / 4 ROUTE / 6 SKIP)

Full inbox ingest of **24 NEW** arXiv PDFs. All archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Phase-0: **no clones** (WorldCrafter NOASSERTION; Nemotron no canonical SPDX repo).

### WATCH-full — 11
Listen Before You Speak · Nemotron VoiceChat · Structure Before Sampling · Morpho-VITS · Corrective Forcing · WorldCrafter · VideoGen-Agent · VideoX-Qwen · QuantWM · Code Plans Diffusion Renders · Not Quite My Tempo

### WATCH-thin — 3
Dictionary G2P · Generative Tutorial · Trust-aware TTS

### ROUTE
CCC: ExpBoN · Available Guardrails | Cybersec: GenTraceBench · Medical privacy audit

### SKIP — 6
HerHealthEval · NGC55 stream · planar diffusion · GraphSVR · crystal · battery

### Sweeps
2026-09-20 → 2026-09-23 frontmatter + ingested.

## [2026-09-19] ingest | LACI TTS · MSR video · Sound of Contact · SANI (+ 2 ROUTE / 1 SKIP)

Full inbox ingest of **9 NEW** arXiv PDFs (preingest: 9 NEW / 0 duplicate). All 9 archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Phase-0: **no clones** (`MiniMax-H3-Reason` repo has null SPDX).

### WATCH-full (source + entity) — 4
- **NEW** `@sources/arxiv-2609-16989-taming-long-form-tts.md` + **NEW** `@entities/voice-models/laci-long-form-tts.md` — LACI long-form TTS. **WATCH**.
- **NEW** `@sources/arxiv-2609-18323-minimax-h3-reason.md` + **NEW** `@entities/benchmarks/minimax-h3-reason.md` — MiniMax-H3 physical reasoning eval. **WATCH, no clone**.
- **NEW** `@sources/arxiv-2609-18393-msr-video.md` + **NEW** `@entities/models/msr-video.md` — MSR multi-subject LTX video. **WATCH HIGH**.
- **NEW** `@sources/arxiv-2609-19137-sound-of-contact.md` + **NEW** `@entities/models/sound-of-contact.md` — force-aware A/V manipulation. **WATCH**.

### WATCH source + concept — 1
- **NEW** `@sources/arxiv-2609-18466-spatially-adaptive-noise-injection.md` + **NEW** `@concepts/spatially-adaptive-noise-injection.md` — spatially adaptive diffusion noise. **WATCH**.

### WATCH-thin — 1
- **NEW** `@sources/arxiv-2609-18007-gender-stereotyping-t2i.md` — gender bias across SD generations. **WATCH**.

### ROUTE
- **ROUTE CCC** zeroth-order preference alignment 19144 · SAFARI automotive HARA 20584

### SKIP
- 18000 galaxy/nebular astrophysics

### Sweeps + meta
- Sweeps `2026-09-17` → `2026-09-18` frontmatter + ingested.
- Briefs (gitignored): `briefs/2026-09-19_inbox-adoption-phase0.md` + 2 ROUTE briefs.

## [2026-09-16] ingest | GeoLAM · SlotDiT · PhysStream · pronunciation TTS (+ 2 SKIP / 1 ROUTE)

Full inbox ingest of **8 NEW** arXiv PDFs (preingest: 8 NEW / 0 duplicate). All 8 archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Phase-0: **no clones** (no public GitHub repos found).

### WATCH-full (source + entity) — 4
- **NEW** `@sources/arxiv-2609-17099-geolam.md` + **NEW** `@entities/models/geolam.md` — geometry-grounded latent actions. **WATCH**.
- **NEW** `@sources/arxiv-2609-17234-self-distilled-pronunciation-tts.md` + **NEW** `@entities/voice-models/self-distilled-pronunciation-tts.md` — pronunciation/accent control. **WATCH**.
- **NEW** `@sources/arxiv-2609-17414-slotdit.md` + **NEW** `@entities/models/slotdit.md` — object-centric DiT video. **WATCH HIGH**.
- **NEW** `@sources/arxiv-2609-17521-physstream.md` + **NEW** `@entities/models/physstream.md` — streaming physics-grounded video. **WATCH HIGH**.

### WATCH-thin (source only) — 1
- **NEW** `@sources/arxiv-2609-17509-lace-codec.md` — LACE dynamic frame-rate speech codec. **WATCH**.

### ROUTE
- **ROUTE CCC** ToMAS theory-of-mind benchmark 16986 (Zenodo data; brief `briefs/2026-09-16_tomas-from-image-gen.md`)

### SKIP
- 16579 physical parameters (sci-ML) · 17194 MyoFlow (biomedical sEMG)

### Sweeps + meta
- Sweeps `2026-09-12` → `2026-09-16` now carry YAML frontmatter with `ingested: 2026-09-16` and `inbox_cleared: true`.
- Briefs (gitignored): `briefs/2026-09-16_inbox-adoption-phase0.md` + ToMAS CCC brief.

## [2026-09-11] ingest | DSAQuant · TBDub · identity bench · Vidu S2 · KABURI-TTS (+ 38 WATCH/ROUTE/SKIP)

Full inbox ingest of **43 NEW** arXiv PDFs (preingest: 43 NEW / 0 duplicate). All 43 archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Clones (code only, no weights): **DSAQuant** Apache-2.0, **KABURI-TTS** Apache-2.0, **TBDub** Apache-2.0. **VoxReason** not cloned (NOASSERTION).

### WATCH-full (source + entity)
- **NEW** `@sources/arxiv-2609-02623-direction-following-tts.md` + **NEW** `@entities/voice-models/direction-following-tts.md` — direction-following TTS. **WATCH**.
- **NEW** `@sources/arxiv-2609-03203-voxreason.md` + **NEW** `@entities/benchmarks/voxreason.md` — listener-free speech-reasoning eval. **WATCH, no clone**.
- **NEW** `@sources/arxiv-2609-04031-dsaquant.md` + **NEW** `@entities/models/dsaquant.md` — video-diffusion QAT. **WATCH / GO clone**.
- **NEW** `@sources/arxiv-2609-04120-boom-vvt.md` + **NEW** `@entities/models/boom-vvt.md` — mask-free video try-on. **WATCH**.
- **NEW** `@sources/arxiv-2609-04151-persistent-identity-preservation.md` + **NEW** `@entities/benchmarks/persistent-identity-preservation.md` — identity preservation bench. **WATCH HIGH**.
- **NEW** `@sources/arxiv-2609-04200-principia.md` + **NEW** `@entities/benchmarks/principia.md` — relational physics tests. **WATCH**.
- **NEW** `@sources/arxiv-2609-04649-readit-guidance.md` + **NEW** `@entities/models/readit-guidance.md` — ReaDiT guidance. **WATCH**.
- **NEW** `@sources/arxiv-2609-04867-prism-bench.md` + **NEW** `@entities/benchmarks/prism-bench.md` — audio-centric T2AV bench. **WATCH**.
- **NEW** `@sources/arxiv-2609-04911-tourphysics.md` + **NEW** `@entities/models/tourphysics.md` — physics world models. **WATCH**.
- **NEW** `@sources/arxiv-2609-06144-tbdub.md` + **NEW** `@entities/lipsync/tbdub.md` — production visual dubbing. **WATCH HIGH / GO clone**.
- **NEW** `@sources/arxiv-2609-07200-kaburi-tts.md` + **NEW** `@entities/voice-models/kaburi-tts.md` — activity-conditioned JP TTS. **WATCH / GO clone**.
- **NEW** `@sources/arxiv-2609-08505-temporal-state-transport.md` + **NEW** `@entities/models/temporal-state-transport.md` — temporal state transport. **WATCH**.
- **NEW** `@sources/arxiv-2609-08755-kairos-video-language-dataset.md` + **NEW** `@entities/benchmarks/kairos-video-language.md` — KAIROS dataset. **WATCH** (name collides with `@entities/models/kairos.md`).
- **NEW** `@sources/arxiv-2609-09123-mask-forcing.md` + **NEW** `@entities/models/mask-forcing.md` — mask forcing. **WATCH**.
- **NEW** `@sources/arxiv-2609-10022-deterministic-prompting-tts.md` + **NEW** `@entities/voice-models/deterministic-prompting-tts.md` — speaker-stable TTS. **WATCH**.
- **NEW** `@sources/arxiv-2609-10199-seeing-the-voice.md` + **NEW** `@entities/voice-models/seeing-the-voice.md` — Deaf-centric TTS design. **WATCH**.
- **NEW** `@sources/arxiv-2609-11507-subject-aware-attention-video.md` + **NEW** `@entities/models/subject-aware-attention-video.md` — multi-subject video. **WATCH HIGH**.
- **NEW** `@sources/arxiv-2609-11638-vidu-s2.md` + **NEW** `@entities/models/vidu-s2.md` — Vidu S2. **WATCH HIGH**, closed product.

### WATCH-thin (source only)
- **NEW** `@sources/arxiv-2609-03502-thai-tts-synthetic.md` · `@sources/arxiv-2609-11724-eloquence-mlc-slm.md` · `@sources/arxiv-2609-11725-ncde-acoustic-tts.md`

### k256–k259 filed from existing briefs
- **NEW** `@sources/arxiv-2609-05171-weagent-mmgenedit.md` (k256), `@entities/models/hyperframes.md` (k257, SIZE-SKIP ~402 MB), `@entities/models/mai-image-2-6.md` (k258, RSS only), `@entities/benchmarks/vidhalloc.md` + `@sources/arxiv-2609-09895-vidhalloc.md` (k259, detector peak 34.63%).

### ROUTE
- **ROUTE CCC** epistemic warrant 04127 · distill globally 05363 · instruction supervision 08204 · ActReview 09076 · everything in moderation 09081 · FOMUL unlearning 10439 · MindTopo 11900
- **ROUTE cybersec** audio-deepfake localisation 10051 · speech-deepfake attacks 11763 (detection-eval notes only)

### SKIP
- 03211 perovskite · 03989 electron spin · 04183 VLM dense captioning · 04455 Brain2Speech · 05021 Fisher information · 05247 bulk/surface diffusion · 05314 HVAC · 05327 quantum circuits · 05354 porous media · 10456 brain nanoimaging · 10532 tadpole galaxies · 11639 LoaDiff · 11657 Lévy SDEs

### Sweeps + meta
- Sweeps `2026-09-04` → `2026-09-11` (09-07 absent) now carry YAML frontmatter with `ingested: 2026-09-11` and `inbox_cleared: true`.
- Briefs (gitignored): `briefs/2026-09-11_inbox-adoption-phase0.md` + 9 ROUTE briefs.
- `@concepts/federated-daily-research-digest.md` related list extended with the new source paths.

## [2026-09-03] ingest | RIFT · MeRoPE · H3-World · CameraEditor · Gaussian Core LoRA (+ 2 SKIP)

Full inbox ingest of **8 NEW** arXiv PDFs (sweep 2026-09-02). All 8 archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Clone: **RIFT** Apache-2.0 (~222 MB).

### WATCH
- **NEW** `@sources/arxiv-2609-00742-rift.md` + **NEW** `@entities/models/rift.md` — AI video detection. **WATCH / GO code**.
- **NEW** `@sources/arxiv-2609-01246-ready-to-speak.md` + **NEW** `@entities/voice-models/ready-to-speak.md` — TTS-friendly LLM alignment. **WATCH**.
- **NEW** `@sources/arxiv-2609-01252-merope.md` + **NEW** `@entities/models/merope.md` — camera RoPE video. **WATCH HIGH**.
- **NEW** `@sources/arxiv-2609-01433-gaussian-core-lora.md` + **NEW** `@entities/adapters/gaussian-core-lora.md` — concept erasure LoRA. **WATCH**.
- **NEW** `@sources/arxiv-2609-01479-cameraeditor.md` + **NEW** `@entities/models/cameraeditor.md` — camera image editing. **WATCH**.
- **NEW** `@sources/arxiv-2609-01560-h3-world.md` + **NEW** `@entities/models/h3-world.md` — language world control. **WATCH HIGH** (null SPDX).

### SKIP
- **SKIP** offline DDO 01493 · SDARE-Bench 01548

## [2026-09-01] ingest | RASA · DreamX-Creator · LayerRecall · NoisEasier · CAER (+ 11 SKIP/ROUTE)

Full inbox ingest of **16 NEW** arXiv PDFs (sweep 2026-09-01). All 16 archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Clones: **RASA** Apache-2.0 (~191 MB), **FaceRec-IdentityConsistency** MIT (~252 MB), **DreamX-Creator** Apache-2.0 stub (~6.1 MB); no weights fetched.

### WATCH
- **NEW** `@sources/arxiv-2608-28219-rasa.md` + **NEW** `@entities/models/rasa.md` — cross-identity character animation. **WATCH HIGH / GO code**.
- **NEW** `@sources/arxiv-2608-28404-vatix.md` + **NEW** `@entities/models/vatix.md` — video diffusion scaling laws. **WATCH**.
- **NEW** `@sources/arxiv-2608-28460-layerrecall.md` + **NEW** `@entities/models/layerrecall.md` — long-horizon memory router. **WATCH HIGH**.
- **NEW** `@sources/arxiv-2608-28549-geonext.md` + **NEW** `@entities/models/geonext.md` — video gen as geometry learner. **WATCH**.
- **NEW** `@sources/arxiv-2608-30194-noiseasier.md` + **NEW** `@entities/models/noiseasier.md` — T2V test-time noise opt. **WATCH HIGH**.
- **NEW** `@sources/arxiv-2608-30776-lcar-acoustic-reranking.md` — ASR hallucination reranking. **WATCH**.
- **NEW** `@sources/arxiv-2608-30897-caer.md` + **NEW** `@entities/models/caer.md` — causal world-model reweighting. **WATCH HIGH**.
- **NEW** `@sources/arxiv-2608-31053-identity-lcd-face.md` + **NEW** `@entities/models/identity-lcd-face.md` — identity LCD face. **WATCH HIGH / GO code**.
- **NEW** `@sources/arxiv-2608-31106-dreamx-creator.md` + **NEW** `@entities/models/dreamx-creator.md` — native 2K AV. **WATCH HIGH / GO stub**.

### ROUTEd / SKIP
- **ROUTE cybersec** `@sources/arxiv-2608-28490-llm-agents-security-routed.md`
- **ROUTE OSINT** `@sources/arxiv-2608-30957-defi-fx-routed.md`
- **SKIP** transport 28022 · ARC-CT 28455 · xTRUCE 28532 · Navier-Stokes 30715 · codec RL 31035

## [2026-08-31] ingest | EmoSay · BrailleBench SKIP · INTENT-AS-A-TOOL ROUTE CCC

Cap-skipped trio from Aug 28 digest (3 NEW). All 3 archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. No clone.

### WATCH
- **NEW** `@sources/arxiv-2608-26566-emosay.md` + **NEW** `@entities/voice-models/emosay.md` — emotional TTS for XR affective communication. **WATCH**. No code.

### ROUTEd / SKIP
- **ROUTE CCC** `@sources/arxiv-2608-27348-intent-as-a-tool-routed.md` → `briefs/2026-08-31_intent-as-a-tool-from-image-gen.md` — intent tools for agentic misalignment tracking; MIT repo not cloned here (CCC K323 REFERENCE).
- **SKIP NLP** `@sources/arxiv-2608-27268-braillebench-skip.md` — Braille LLM comprehension bench.

### Sweeps
- Committed `@sweeps/2026-08-29-daily.md` (3 fetched) + `@sweeps/2026-08-30-daily.md` (dup-skip day) with YAML frontmatter.

## [2026-08-28] ingest | FireRedAudio · Sidecar · 4DStreamCtrl · VGA-BenchV2 · PAWBench (+ 11 SKIP/ROUTE)

Full inbox ingest of **16 NEW** arXiv PDFs (sweeps 26 empty / 27 partial / 28 full batch). All 16 archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Clone: **FireRedAudio** Apache-2.0 (~8.7 MB, no weights).

### WATCH
- **NEW** `@sources/arxiv-2608-24168-fireredaudio.md` + **NEW** `@entities/voice-models/fireredaudio.md` — unified 9B audio LM; sibling to FireRedTTS3. **WATCH HIGH / GO code**.
- **NEW** `@sources/arxiv-2608-25452-vga-benchv2.md` + **NEW** `@entities/benchmarks/vga-benchv2.md` — video aesthetics + gen quality bench. **WATCH**.
- **NEW** `@sources/arxiv-2608-25479-4dstreamctrl.md` + **NEW** `@entities/models/4dstreamctrl.md` — online 4D streaming control (Tencent Hunyuan). **WATCH HIGH**. Pages only.
- **NEW** `@sources/arxiv-2608-27280-sidecar.md` + **NEW** `@concepts/sidecar-semantic-story-reuse.md` — training-free semantic story reuse. **WATCH HIGH**. No code.
- **NEW** `@sources/arxiv-2608-27345-pawbench.md` + **NEW** `@entities/benchmarks/pawbench.md` — probabilistic WM eval. **WATCH**.
- **NEW** `@sources/arxiv-2608-27360-voice-clone-anonymizer.md` — XTTSv2 anonymization paradox. **WATCH** (persona privacy angle).

### ROUTEd / SKIP
- **ROUTE cybersec** `@sources/arxiv-2608-24707-lost-in-speech-routed.md`, `@sources/arxiv-2608-26971-tempjail-routed.md`
- **SKIP** Voigt 25578 · precipitation 25858 · fair face 25862 · VBVR-Pro 26105 · phoneme TTS 26697 · SD normativity 26980 · CLAP robotics 27406 · Lotka 27431

### Sweeps
- Committed `@sweeps/2026-08-26-daily.md` (empty inbox), `@sweeps/2026-08-27-daily.md`, `@sweeps/2026-08-28-daily.md` with YAML frontmatter.

## [2026-08-25] ingest | JoyAI-Echo-1.5 · ChebBooster · face NVS · FixAnything (+ 4 SKIP)

Overnight digest (8 NEW / 3 DUP already ingested as AESR-batch leftovers). All 8 archived to egress-fi. Lint 0 hard. Image-gen Phase-1: **none**. Clone: **ChebBooster** MIT. JoyAI-Echo **not** cloned (LTX-2 Community License).

### WATCH
- **NEW** `@sources/arxiv-2608-23383-joyai-echo-15.md` + **NEW** `@entities/models/joyai-echo.md` — JD long-horizon AV + 6-DoF world variant. **WATCH HIGH**. `jd-opensource/JoyAI-Echo` LTX-2 Community License — not cloned.
- **NEW** `@sources/arxiv-2608-23410-next-scale-face-nvs.md` + **NEW** `@entities/models/next-scale-face-nvs.md` — Meta/EPFL next-scale AR face NVS. **WATCH**. No code.
- **NEW** `@sources/arxiv-2608-23429-chebbooster.md` + **NEW** `@entities/models/chebbooster.md` — Chebyshev timestep skip. **WATCH HIGH / GO code**. `Kiramei/ChebBooster` MIT cloned `.local/adopts/ChebBooster`. Complements SparsePR / LinCa.
- **NEW** `@sources/arxiv-2608-23549-fixanything.md` + **NEW** `@entities/models/fixanything.md` — CMU 3D-consistent render refine via video diffusion. **WATCH**. Project page only.

### SKIP
- **SKIP robotics** `@sources/arxiv-2608-22800-triplet2track-skip.md`
- **SKIP NLP** `@sources/arxiv-2608-22872-asr-rag-skip.md`
- **SKIP medical** `@sources/arxiv-2608-23432-oar-radiotherapy-skip.md`
- **SKIP driving** `@sources/arxiv-2608-23486-geowam-skip.md`

Cap-skipped (not fetched): AudioNoisePrints 2608.22186; Action-Aligned Retrieval 2608.23503; Safety-Direction Penalty 2608.23497; Arabic NLP 2608.23421.

## [2026-08-25] ingest | AESR · InfinityEdit (+ 6 SKIP/ROUTE)

Full inbox ingest of 8 NEW arXiv PDFs (preingest 8 NEW / 0 LIKELY / 0 DUP). Sweeps 2026-08-22 and 2026-08-23 were empty-inbox days (dup-skip); 2026-08-24 is this batch. All 8 inbox PDFs archived to egress-fi `image-gen/`; inbox empty of this batch. Lint 0 hard errors. Image-gen Phase-1 local wire: **none**. Local clone: **InfinityEdit** Apache-2.0 code only (no Helios-Distilled weights). AESR not cloned (null SPDX).

### WATCH
- **NEW** `@sources/arxiv-2608-20749-aesr.md` + **NEW** `@entities/models/aesr.md` — PKU agentic prompt + VLM semantic repair for ID T2V; ACM MM 2026 IPVG Track 1 #1. **WATCH HIGH**. `oceanflowlab/AESR` **no LICENSE** — not cloned. Cloud Seedance2/Ark APIs.
- **NEW** `@sources/arxiv-2608-20910-infinityedit.md` + **NEW** `@entities/models/infinityedit.md` — ZJU/Alibaba lightweight edit-ignition adapter for *infinite* streaming video editing. **WATCH HIGH / GO code**. `YunzeTong/InfinityEdit` Apache-2.0 cloned `.local/adopts/InfinityEdit`. Helios-Distilled HF **not fetched**. Complements Stream4D (4D *reward* vs this *edit adapter*).

### ROUTEd / SKIP
- **ROUTE cybersec** `@sources/arxiv-2608-20770-motionphys-routed.md` → `briefs/2026-08-25_motionphys-from-image-gen.md` — optical-flow physics detector; same class as EAV-DFD.
- **SKIP math** `@sources/arxiv-2608-20795-lotka-volterra-skip.md` — Lotka–Volterra bistable fronts.
- **SKIP KG** `@sources/arxiv-2608-20804-tkg-spectral-diffusion-skip.md` — FreqDiff TKG extrapolation.
- **SKIP pedagogy** `@sources/arxiv-2608-20822-tts-dialogue-lessons-skip.md` — TTS classroom dialogue × learner style.
- **SKIP social science** `@sources/arxiv-2608-20996-bertopic-topic-competition-skip.md` — BERTopic + NetLogo Weibo.
- **SKIP clinical** `@sources/arxiv-2608-21325-llm-psychotherapy-skip.md` — Sword Health psychotherapy moves.

### Phase-0 / Phase-1
- Image-gen local wire: **none**. On-domain `wire_status: deferred`; SKIP/ROUTE `wont_wire`.
- Local clone: InfinityEdit code only. Further implementation: cybersec ingest MotionPhys; operator may eval InfinityEdit on CUDA later without this wiki installing Helios. Re-check AESR if SPDX lands.

### Archive
- All 8 inbox PDFs → egress-fi `image-gen/`; local inbox empty of this batch.

## [2026-08-21] ingest | Stream4D · VGI-BENCH · Unwarping Lens (+ k244 fill, 5 SKIP/ROUTE)

Full inbox ingest of 8 NEW arXiv PDFs (preingest 8 NEW / 0 LIKELY / 0 DUP) plus k244 brief fill for arXiv:2608.18628. All 8 inbox PDFs archived to egress-fi `image-gen/`; inbox empty of this batch. Lint 0 hard errors. Image-gen Phase-1 local wire: **none**. Local clone: **none**.

### WATCH
- **NEW** `@sources/arxiv-2608-19556-stream4d.md` + **NEW** `@entities/models/stream4d.md` — UCLA/Tsinghua 4D reconstruction reward + motion prior for streaming AR video (Wan2.1). **WATCH HIGH**. `banyuanhao/Stream4D` is GitHub Pages only — not cloned.
- **NEW** `@sources/arxiv-2608-19583-vgi-bench.md` + **NEW** `@entities/benchmarks/vgi-bench.md` — 27 tasks / 810 instances; Seedance 2.0 51.0%. **WATCH**. Do **not** clone `Seldon-Foundation/VGIBench` (name collision: different VLM video-QA bench).
- **NEW** `@sources/arxiv-2608-20212-unwarping-lens.md` + **NEW** `@entities/models/jfsnet-unwarping-lens.md` — Google/CTU physics-grounded video glasses removal (JFSnet). **WATCH HIGH**. No public GitHub. Cloud teacher (Nano Banana) — not a local adopt.

### k244 fill
- **NEW** `@sources/arxiv-2608-18628-safety-overrides-vision.md` + **NEW** `@concepts/agent-safety-executable-evaluation.md` — Gupta/Chakraborty; VLMs refuse while still seeing. **REFERENCE / `wont_wire`**. Fills dangling related: on the k244 pointer brief.

### ROUTEd / SKIP
- **ROUTE CCC** `@sources/arxiv-2608-20290-phantom-gains-routed.md` → `briefs/2026-08-21_phantom-gains-from-image-gen.md` — measured-null self-improve audit; `chengxuphd/phantom-gains` Apache-2.0 **not cloned here**.
- **SKIP driving** `@sources/arxiv-2608-20129-av-orchestration-skip.md` — CARLA LLM+PPO+PID.
- **SKIP legal** `@sources/arxiv-2608-20204-contractscrub-skip.md` — Thomson Reuters; CC-BY-NC-SA.
- **SKIP physics** `@sources/arxiv-2608-20324-hydrodynamic-frames-skip.md` — nucl-th transport coefficients.
- **SKIP LLM** `@sources/arxiv-2608-20338-conceptguard-skip.md` — dual-use unlearning; not T2I de-censor.

### Phase-0 / Phase-1
- Image-gen local wire: **none**. On-domain `wire_status: deferred`; SKIP/ROUTE/k244 `wont_wire`.
- Local clone: **none**. Further implementation: CCC may clone Phantom Gains; Image-gen only if glasses-removal or Stream4D code+SPDX ships.

### Archive
- All 8 inbox PDFs → egress-fi `image-gen/`; local inbox empty of this batch.

## [2026-08-20] ingest | SparsePR · VA-Judger · X2Streaming-TTS · EfficientSync · CamWorldQA (+ 6 SKIP)


Full inbox ingest of 11 arXiv PDFs (8 planned + 3 overnight). All 11 archived to egress-fi `image-gen/`; inbox empty of this batch. Lint 0 hard errors. k242 watermarks-remover closed into a wiki entity (Extract / `wont_wire`; OSINT shelf, not re-cloned).

### WATCH / GO
- **NEW** `@sources/arxiv-2608-18484-sparsepr.md` + **NEW** `@entities/models/sparsepr.md` — Texas A&M training-free sparse attn (Response-Coupled Partitioning + Probe-Fitted Residual Reconstruction). **WATCH HIGH / GO code**: `PardisTaghavi/SparsePR` Apache-2.0 cloned `.local/adopts/SparsePR` (~7.0 MB). HF weights not fetched. Linux/H100 `deferred`. No Image-gen Phase-1.
- **NEW** `@sources/arxiv-2608-18607-va-judger.md` + **NEW** `@entities/benchmarks/va-judger.md` — first joint AV reward model; VAPref-10K; LTX-2 RL. **WATCH**. `ShareLab-SII/VA-Judger` **not cloned** (null SPDX / no LICENSE).
- **NEW** `@sources/arxiv-2608-18661-x2streaming-tts.md` + **NEW** `@entities/voice-models/x2streaming-tts.md` — true token-level causal TTS (commitment + speech-state inheritance). **WATCH**. Cited GitHub **404**. Fish-Speech stays Layer-1.
- **NEW** `@sources/arxiv-2608-18710-camworldqa.md` + **NEW** `@entities/benchmarks/camworldqa.md` — camera-controlled world video MOS bench (720 clips / 6 trajectories). **WATCH**. Paper-only.
- **NEW** `@sources/arxiv-2608-18832-efficientsync.md` + **NEW** `@entities/lipsync/efficientsync.md` — deformation reference-texture mixing; 166 FPS. **WATCH HIGH**. Project page only. LatentSync stays batch 2D; PersonaLive stays live-portrait candidate.

### SKIP
- **SKIP medical** `@sources/arxiv-2608-17926-perfact-mri-skip.md` — 3D brain MRI report facts (`wont_wire`).
- **SKIP NLP** `@sources/arxiv-2608-18689-aslema-nadi-skip.md` — NADI 2026 Tunisian Derja SLU (`wont_wire`; no sibling ROUTE).
- **SKIP robotics** `@sources/arxiv-2608-19059-lt-mem-skip.md` — DGIST LT-Mem lifelong scene-understanding Tri-Memory (embodied AI, `wont_wire`).
- **SKIP sci-ML** `@sources/arxiv-2608-19116-janus-materials-skip.md` — Microsoft/MIT disordered-materials sampler. **Not** Janus-Pro VLM.
- **SKIP sci-ML** `@sources/arxiv-2608-19119-mdtim-time-series-skip.md` — SNU MDTIM masked-diffusion tabular imputation (`wont_wire`).
- **SKIP math** `@sources/arxiv-2608-19193-fourier-inverse-source-skip.md` — localized Fourier extension inverse-source reconstruction (`wont_wire`).

### Carry / Phase-0
- **NEW** `@entities/tools/watermarks-remover.md` — k242 MIT Extract; OSINT `.local/adopts/watermarks-remover` (~1.8 MB). Image-gen `wont_wire`. Awareness only — no C2PA evasion recipes. Not re-cloned here.
- Image-gen local wire: **none**. On-domain `wire_status: deferred`; SKIP + watermarks `wont_wire`.
- Local clone: SparsePR code only. No VA-Judger. No HF weights. No watermarks-remover in this repo.

### Archive
- All 11 PDFs → egress-fi `image-gen/`; local inbox empty of this batch.

## [2026-08-19] ingest | FireRedTTS3 · DynaForcing · LinCa · MDD · OYS · EditBridge (+ Hydra-0 ROUTE)

Full inbox ingest of 8 NEW arXiv PDFs (preingest 8 NEW / 0 LIKELY / 0 DUP). All 8 archived to egress-fi `image-gen/`; inbox empty of this batch. Lint 0 hard errors.

### WATCH / GO
- **NEW** `@sources/arxiv-2608-17492-fireredtts3.md` + **NEW** `@entities/voice-models/fireredtts3.md` — Xiaohongshu continuous AR TTS + Instruct voice-design/edit. **WATCH / GO code**: `FireRedTeam/FireRedTTS3` Apache-2.0 cloned `.local/adopts/FireRedTTS3` (1.5 MB). HF weights not fetched. README research-only cloning disclaimer. Fish-Speech stays Layer-1.
- **NEW** `@sources/arxiv-2608-17695-magnitude-direction-decoupling.md` + **NEW** `@concepts/magnitude-direction-decoupling.md` — Huawei FM video: lightweight magnitude + cached direction + CFG reuse. **WATCH** paper-only. Not dumped into SQuad.
- **NEW** `@sources/arxiv-2608-17707-dynaforcing.md` + **NEW** `@entities/lipsync/dynaforcing.md` — Self-Forcing viseme freeze; 45.2 FPS streaming avatar. **WATCH HIGH**. No GitHub. PersonaLive stays CONDITIONAL-GO production candidate.
- **NEW** `@sources/arxiv-2608-17973-linca.md` + **NEW** `@entities/models/linca.md` — learnable invertible feature cache; 5–7× claimed. `QHR69/LinCa` README-only, **null SPDX** — not cloned.
- **NEW** `@sources/arxiv-2608-18040-oys-tuned-sampling.md` + **NEW** `@concepts/tuned-diffusion-sampling-oys.md` — Bayesian timestep BO vs Align Your Steps. **WATCH**.
- **NEW** `@sources/arxiv-2608-18063-editbridge.md` + **NEW** `@entities/models/editbridge.md` — UHR edit bridge. Project page only.
- **NEW** `@sources/arxiv-2608-18076-capability-centric-image-data.md` + **NEW** `@concepts/capability-centric-image-data.md` — Alibaba data engines + curriculum. **WATCH** data-ops.

### ROUTEd / SKIP
- **ROUTE game-dev** `@sources/arxiv-2608-18077-hydra-0-routed.md` → `briefs/2026-08-19_hydra-0-from-image-gen.md` — NVIDIA robot action-flow WM (`wont_wire`).

### Phase-0 / Phase-1
- Image-gen local wire: **none**. On-domain `wire_status: deferred`; Hydra `wont_wire`.
- Local clone: FireRedTTS3 code only (1.5 MB). No LinCa. No HF weights.

### Archive
- All 8 PDFs → egress-fi `image-gen/`; local inbox empty of this batch.

## [2026-08-18] ingest | ISL TTS · AnyTalk · SQuad · PersonaShot (+ 2 SKIP, 1 ROUTE SEO, 1 ROUTE game-dev)

Full inbox ingest of 8 NEW arXiv PDFs (preingest 8 NEW / 0 LIKELY / 0 DUP). All 8 archived to egress-fi `image-gen/`; inbox empty of this batch. Lint 0 hard errors.

### WATCH / GO
- **NEW** `@sources/arxiv-2608-15910-isl-expressive-tts.md` + **NEW** `@concepts/iterative-self-learning-expressive-tts.md` — Edinburgh/KTH Invert-Classify + iterative pseudo-label loop bootstraps explicit prominence/emotion tags. **WATCH** (label/control-surface technique; not a clone-model swap). No GitHub.
- **NEW** `@sources/arxiv-2608-16143-anytalk.md` + **NEW** `@entities/lipsync/anytalk.md` — KAIST 3D blendshape speech animation via video-diffusion CsF + blendshape uplift; AnyTalkRT 110 FPS distill. **WATCH HIGH** lipsync/persona. Project page only — no GitHub URL. 2D production stays LatentSync.
- **NEW** `@sources/arxiv-2608-16513-mllm-semantic-correction-t2v.md` + **NEW** `@concepts/mllm-mid-generation-video-correction.md` — training-free Semantic Assessment Supervisor + Semantic Modification Assistant inside the sampler. **WATCH** paper-only. Not dumped into `@concepts/mllm-dit-video-fusion.md` (token-bridge arch).
- **NEW** `@sources/arxiv-2608-16585-squad-attention-distillation.md` + **NEW** `@entities/models/squad.md` — Qualcomm SQuad distills Wan 2.2 5B softmax to O(n√n) + DMD2 6 NFE; VBench 83.08→83.20, attn latency ~11×. **WATCH HIGH** efficiency. No GitHub (do not hunt Qualcomm internals).
- **NEW** `@sources/arxiv-2608-16717-personashot.md` + **NEW** `@entities/benchmarks/personashot.md` — SJTU/Tencent person-centric multi-shot bench (~1000 segments, 16 physical/affective/cinematic metrics). **WATCH HIGH** persona-video. Project page only; dataset not downloaded.

### ROUTEd / SKIP
- **ROUTE SEO** `@sources/arxiv-2608-16284-transanytext-routed.md` → `briefs/2026-08-18_transanytext-from-image-gen.md` — JD.com HTML-patch VLM+inpaint e-commerce text localization (`wont_wire`).
- **ROUTE game-dev** AnyTalk → `briefs/2026-08-18_anytalk-from-image-gen.md` — 3D character blendshape path (image-gen keeps lipsync entity, `deferred`).
- **SKIP** `@sources/arxiv-2608-16473-energy-oracle-skip.md` (scientific ML) · `@sources/arxiv-2608-16703-chemotaxis-dead-cores-skip.md` (math.AP).

### Phase-0 / Phase-1
- Image-gen local wire: **none**. New on-domain entities `wire_status: deferred`; routed/SKIP `wont_wire`.
- Local clone: **none** — GitHub search negative for AnyTalk / SQuad / PersonaShot / TransAnyText / ISL. No datasets downloaded.

### Archive
- All 8 PDFs → egress-fi `image-gen/`; local inbox empty of this batch.

## [2026-08-17] ingest | VoiceChat-TTS · ForgeWM · BiVidGen · CRAFT (+ 2 SKIP, 2 ROUTE)

Full inbox ingest of 8 NEW arXiv PDFs (preingest 8 NEW / 0 LIKELY / 0 DUP). All 8 archived to egress-fi `image-gen/`; inbox empty of this batch.

### WATCH / GO
- **NEW** `@sources/arxiv-2608-13831-voicechat-tts.md` + **NEW** `@entities/voice-models/voicechat-tts.md` — NVIDIA streamable TTS from LLM token streams; barge-in control tokens; no KV-cache reset. **WATCH**. `NVIDIA-NeMo/Speech` Apache-2.0 but ≈ 518 MB (over clone cap); 11B OpenMDW/research-only weights not fetched. Distinguish modular VoiceChat-TTS vs 11B duplex S2S sibling.
- **NEW** `@sources/arxiv-2608-14022-forgewm.md` + **NEW** `@entities/models/forgewm.md` — four-stage BidSFT→TF-AR→CD→DMD on Wan2.1-1.3B / Matrix-Game 2; 1/2/4-step students + draft-preserving replay. **WATCH stack / GO code**. `asdfo123/ForgeWM` Apache-2.0 ✅ cloned `.local/adopts/ForgeWM` (182 MB). No HF weights / 89 GB LMDB.
- **NEW** `@sources/arxiv-2608-14043-mllm-dit-video-fusion.md` + **NEW** `@concepts/mllm-dit-video-fusion.md` — MSR BiVidGen three findings (EMA tokens / causal AR / explicit cond). **WATCH** paper-only. Video analog of llm-as-image-conditioning — not dumped into the T2I page.
- **NEW** `@sources/arxiv-2608-14403-craft-attention-personalization.md` + **NEW** `@entities/adapters/craft.md` — ReFL LoRA on FLUX.2-klein-9B from 10K ref+masks, no composed targets. **WATCH** HIGH persona. Project page only — no GitHub.

### ROUTEd
- **NEW** `@sources/arxiv-2608-14016-gameplay-vlm-narration-skip.md` → Game-dev `briefs/2026-08-17_gameplay-vlm-narration-from-image-gen.md` — 3×3 mosaic VLM + duration TTS; linked repo 404
- **NEW** `@sources/arxiv-2608-14391-ra-bench-crisis-video-routed.md` → Cybersec `briefs/2026-08-17_ra-bench-crisis-video-from-image-gen.md` — 17886 clips / 9 generators / LastMile; no SPDX; 93.8 GB dataset not cloned. Detection OOD bullet on `@concepts/generative-ai-era-deepfake-landscape.md`

### SKIP peripherals
- Polar-low SAR / CREST (remote-sensing) · math.NA Lagrangian–Eulerian comment

### Phase-0 / Phase-1
- Image-gen local wire: **none**. New on-domain entities `wire_status: deferred`; routed/SKIP `wont_wire`.
- Local adopt: **ForgeWM code only**. No NeMo/Speech, no RA-Bench data, no ForgeWM weights.

### Briefs / routing
- Image-gen `briefs/2026-08-17_inbox-adoption-phase0.md` (local-only)
- No atto / poker / guruwatcher / cemini-prod SCP. TipDrop/David retired — no mirror.

### Archive
- All 8 PDFs → egress-fi `image-gen/`; local inbox empty of this batch.

## [2026-08-15] fill | routed 12536/13450 narratives + concept bullets

Thickened the 2026-08-15 routed stubs from briefs: Indic SDD centroid/OOD-TTS claims + Autoware negative result (build integration, not prompt design). Added 2026-08-15 language-axis section on `@concepts/generative-ai-era-deepfake-landscape.md` and Layer 1 Detection OOD on `@concepts/persona-audio-stack.md`. F5/XTTS entity backlinks. Removed quoted `@cybersecurity-wiki/` from 13069 YAML `related:` (body pointer only). Cybersec briefs filled (gitignored). No new clones.

## [2026-08-15] ingest | Indic SDD OOD-TTS + AV threat → cybersec (+ 2 SKIP)

Full inbox ingest of 4 NEW arXiv PDFs (preingest clean). Flash route hung; parent takeover from SIP.

### ROUTEd
- **NEW** `@sources/arxiv-2608-12536-indic-speech-encoders-routed.md` → Cybersecurity `briefs/2026-08-15_indic-sdd-ood-tts-from-image-gen.md` — frozen speech encoders × 22 Indic langs; OOD TTS generalisation (centroid proximity, not natural-speech distance)
- **NEW** `@sources/arxiv-2608-13450-av-threat-analysis-routed.md` → Cybersecurity `briefs/2026-08-15_av-llm-threat-analysis-from-image-gen.md` — LLM-assisted AV CWE threat analysis

### SKIP peripherals
- Retinal foundation-model image gen (medical) · Gricean LLM knowledge-boundary retreat (NLP)

### Phase-0 / Phase-1
- No GitHub URLs in PDFs → no SPDX / no clones.
- Image-gen local wire: **none**. Local adopt: **none**.

### Briefs / routing
- Image-gen `briefs/2026-08-15_inbox-no-adopt-phase0.md` (local-only)
- No atto / poker / guruwatcher / cemini-prod SCP

### Archive
- All 4 PDFs → egress-fi `image-gen/`.

## [2026-08-14] ingest | full inbox FastThaiG2P · VoxAudio · HPSD · CMD · V-RAE (+ Ente → atto, FlowLOB → guruwatcher)

Full ingest of the 2026-08-14 digest window: **8 NEW / 0 dup** (preingest clean). All 8 archived to egress-fi `image-gen/`; inbox empty. Operator override: **Ente → Atto steal of the day** (non-inbox product scan).

### WATCH / CONDITIONAL
- **NEW** `@sources/arxiv-2608-12814-fastthaig2p.md` + **NEW** `@entities/voice-models/fastthaig2p.md` — AWS Thai G2P for TTS (IPA + Kokoro conventions; 0.15 ms/utt; StyleTTS-2 demo at 0.25 RTF ONNX CPU). **CONDITIONAL** (Thai-persona-gated) — `awslabs/FastThaiG2P` **Apache-2.0** ✅, ~13 MB. No clone per LESSONS.md; install path in adoption brief.
- **NEW** `@sources/arxiv-2608-12951-voxaudio.md` + **NEW** `@entities/sfx-models/voxaudio.md` — vocalized T2A (intelligible speech in soundscape) via causal AR flow matching + multi-reward NFT; VoxCorpus/VoxBench temporal-grounding eval. **WATCH**; project-page only → no SPDX.
- **NEW** `@sources/arxiv-2608-13205-hpsd.md` + **NEW** `@concepts/hybrid-policy-self-distillation-video.md` — TI2V self-distillation to internalize I2V-mode quality into base T2V; off-policy SFT failure. **WATCH**; project-page only → no SPDX.
- **NEW** `@sources/arxiv-2608-13391-context-matched-distillation.md` + **NEW** `@concepts/context-matched-video-distillation.md` — NVIDIA CMD: causal teacher matches student information set for few-step + online-control AR video. **WATCH**; project-page only → no SPDX.
- **NEW** `@sources/arxiv-2608-13556-v-rae.md` — frozen-VFM video latents + **tFVD** diagnostic; **folded into existing `@entities/models/videorae.md`** (2607.14088 sibling — no duplicate entity). rFVD 2.13 K600 / 6× faster convergence [TENTATIVE]. **WATCH**; project-page only.

### ROUTEd
- **NEW** `@sources/arxiv-2608-13069-behavioral-reprogramming-routed.md` → Cybersecurity `briefs/2026-08-14_behavioral-reprogramming-from-image-gen.md` (thin; PEFT/DPO persona bounds → local-abliterated-lab context)
- **NEW** `@sources/arxiv-2608-13096-flowlob-routed.md` → GuruWatcher `briefs/2026-08-14_flowlob-lob-generation-research.md` (**research-only**, 10-step flow-matching LOB sim; no orders, no prod SCP)
- **NEW** `@sources/ente-photos-routed.md` (operator override, non-inbox) → Atto `briefs/2026-08-14_ente-e2ee-photos-locker-steal.md` (**required**) — E2EE photos/Locker vault for family scans + jure-sanguinis vital records; AGPL-3.0 + ~721 MB → no clone; self-host museum+MinIO pattern; AGPL isolation for productization; no living-person PII in Atto fixtures; contrasts Cloudflare Access redacted share

### SKIP
- `arxiv-2608-13250` Follow the Norm (normative datasets / rationale logging; isom-ds repo NOASSERTION → no clone)

### Phase-0 / Phase-1
- `gh` SPDX: FastThaiG2P Apache-2.0 ✅ (13 MB) · Ente AGPL-3.0 (721 MB, no clone) · isom-ds/aies26-ai-norms NOASSERTION. Others project-page only (no repo in PDF).
- Image-gen local wire: **none** (federation skip). New entities `wire_status: deferred`; Ente `wont_wire`.
- Local adopt: **none** (FastThaiG2P CONDITIONAL + LESSONS.md no-local-clone; Ente size/AGPL). Documented in `briefs/2026-08-14_inbox-adoption-phase0.md`.
- Federation stub `sources/arxiv-2608-13463-mllm-routed-ensembles-routed.md` (cybersec digest) — backlinks fixed, committed with this ingest.

### Archive
- All 8 PDFs → egress-fi `image-gen/`; local inbox empty. 2026-08-14 digest window fully ingested (8/8 + override).

## [2026-08-13] ingest | residual inbox Phoenix TTS · MiDashengLM-Gen · Avatar-Forever · XYZFlow · agentic-I2V + 3 SKIP

Evening residual ingest of the **8 remaining mid-run digest PDFs** (second half of the 2026-08-13 window). preingest clean: 8 NEW / 0 dup. All 8 archived to egress-fi `image-gen/`; inbox empty of this batch.

### WATCH / GO
- **NEW** `@sources/arxiv-2608-11737-phoenix-tts.md` + **NEW** `@entities/voice-models/phoenix-tts.md` — Didi L-Lab flow-matching-driven speech tokenization (zero-shot TTS + VC, 110K h, WER below ground truth). **WATCH**; no public repo → no SPDX check. Persona-audio content-fidelity angle (vs SemBridge / Fish-Speech / CosyVoice2).
- **NEW** `@sources/arxiv-2608-11804-midashenglm-gen.md` + **NEW** `@entities/sfx-models/midashenglm-gen.md` — Xiaomi unified audio-scene gen (LLM + per-token conditional flow matching, 768-dim latents). **GO (code)** — `xiaomi-research/midashenglm-gen` Apache-2.0 ✅, 302 KB; **WATCH (stack)** — weights HF ≈ 11 GB → above 500 MB local-adopt threshold. Seed-TTS WER 12.15→2.79%.
- **NEW** `@sources/arxiv-2608-12107-avatar-forever.md` + **NEW** `@entities/models/avatar-forever.md` — PolyU+ByteDance real-time infinite audio-driven avatars (RRT + ForeverCache, 22B base, 27.2 FPS H100). **WATCH**; code repo `leeruibin/avatarforever` paper-only (no LICENSE). Portable techniques: RRT + chunk-wise feature caching → `@concepts/budget-aware-diffusion-caching.md`.
- **NEW** `@sources/arxiv-2608-12276-xyzflow.md` + **NEW** `@entities/models/xyzflow.md` — multidimensional shortcut flows (temporal + spatial / Next Shortcut Prediction) for efficient T2I, 7.2–8.5× speedups. **WATCH**; `Sphere-AI-Lab/xyzflow` real code ~34 MB but **no LICENSE → no SPDX** → no GO. Re-check when license lands.
- **NEW** `@sources/arxiv-2608-12290-agentic-i2v.md` + **NEW** `@entities/models/agentic-i2v.md` — Google "Agentic Self-Improvement" for black-box I2V adherence (mLLM prompt opt + DSG/CMQ evals, Bayesian seed/CFG search). **WATCH**; no code. Reusable QA loop for persona-video I2V adherence.

### SKIP peripherals
- `arxiv-2608-12203` GeoFlow driving-video (AV peripheral; geometry-aligned priors) · `arxiv-2608-12254` globular-cluster stellar stream (astronomy) · `arxiv-2608-12275` CHANG-ES XL NGC 891 magnetic fields (astrophysics) — all thin SKIP sources, no persona/gen hook.

### Phase-0 / Phase-1
- `gh` Phase-0 on GitHub URLs: MiDashengLM-Gen Apache-2.0 verified + 11 GB weights measured; XYZFlow no SPDX; Avatar-Forever pre-code. Phoenix + agentic-I2V paper-only (GH search negative).
- Image-gen local wire: **none** (federation skip). All 5 new entities `wire_status: deferred`.
- Local adopt: **none** (GO code exists only for MiDashengLM-Gen but unusable without 11 GB weights + GPU). Documented in `briefs/2026-08-13_residual-inbox-phase0.md`.

### Briefs / routing
- `briefs/2026-08-13_residual-inbox-phase0.md` — local-only Phase-0 record.
- No cybersec routing (no attack/defense primary this batch). No atto / poker / guruwatcher / cemini-prod SCP. TipDrop/David retired — no mirror.

### Archive
- All 8 PDFs → egress-fi `image-gen/`, local inbox cleared of this batch. 2026-08-13 digest window fully ingested (16/16).

## [2026-08-13] ingest | 4 cybersec routes (speech-DoS · NullEdit · SafeCA · VidForensics-M1) + ASR-roundtrip TTS-eval WATCH

Full inbox ingest of 8 NEW arXiv PDFs (preingest clean: 8 NEW / 0 dup). 8 additional PDFs arrived in inbox during the session (tonight's digest) — **left pending** for next ingest, not part of this batch.

### WATCH / REFERENCE
- **NEW** `@sources/arxiv-2608-10606-asr-roundtrip-tts-eval.md` + **NEW** `@concepts/asr-roundtrip-tts-eval-limits.md` — CDRD masked-false-negative failure mode in ASR-roundtrip TTS eval (MiMo 46/110 masked; CosyVoice 51; Qwen3-ASR recovers 40 vs Paraformer 2) — **WATCH / REFERENCE** for persona-TTS QA
- **NEW** `@sources/arxiv-2608-11013-wsv-video-captioning.md` — zero-shot video captioning via T2V-synthesized latents — **WATCH** (gen-adjacent synthetic-data technique)

### ROUTEd → Cybersecurity wiki briefs
- **NEW** `@sources/arxiv-2608-10405-speech-dos-routed.md` → `2026-08-13_speech-e2e-dos-from-image-gen.md` (E2E speech-LLM DoS via EOS-suppressing acoustic perturbations)
- **NEW** `@sources/arxiv-2608-10870-nulledit-routed.md` → `2026-08-13_nulledit-image-protection-from-image-gen.md` (inference-time stealthy image protection; image-gen anti-personalization touchpoint)
- **NEW** `@sources/arxiv-2608-10933-safeca-routed.md` → `2026-08-13_safeca-t2v-jailbreak-defense-from-image-gen.md` (cross-attention T2V jailbreak defense; joins @concepts/representation-space-video-safety-steering.md)
- **NEW** `@sources/arxiv-2608-11201-vidforensics-m1-routed.md` → `2026-08-13_vidforensics-m1-from-image-gen.md` (meta-detection RL + temporal grounding for AI-generated video forensics)

### SKIP peripherals
- `arxiv-2608-11073` amorphous-solids irreversibility (physics) · `arxiv-2608-11114` TORF probabilistic TS forecasting (osint-wiki routing considered, generic method, no finance steal)

### Phase-0 / Phase-1
- No GitHub URLs in any PDF → no `gh api` license/SPDX check possible or needed. All WATCH/ROUTE items are code-less (no repos/weights in PDFs).
- Image-gen local wire: **none** (federation skip). No new entities → no `wire_status` additions.
- Local adopt: **none** (no GO code, no SPDX). Documented in `briefs/2026-08-13_inbox-no-adopt-phase0.md`.

### Briefs / routing
- `briefs/2026-08-13_inbox-no-adopt-phase0.md` — local-only Phase-0 record
- 4 cybersec briefs — not atto/poker/guru/prod (no steal fit this batch). No cemini-prod SCP.
- TipDrop/David retired — no mirror.

### Archive
- All 8 PDFs → egress-fi `image-gen/`, local inbox cleared of this batch. 8 new `_(new tonight)_` PDFs remain in `research to be indexed/`.

## [2026-08-10] ingest | SemBridge/MMAG/MirrorWorld WATCH + PS-FNVD→cybersec (+ NL→LTL route + 4 SKIP)

Full inbox ingest of 10 NEW arXiv PDFs (preingest clean).

### GO / CONDITIONAL / WATCH
- **NEW** `@sources/arxiv-2608-07462-sembridge.md` + `@entities/voice-models/sembridge.md` — continuous-latent semantic-token TTS; **WATCH** (skeleton GH; LICENSE 404 vs Apache badge)
- **NEW** `@sources/arxiv-2608-06900-mmag.md` + `@entities/benchmarks/mmag.md` — mixed speech/music/SFX control bench; **WATCH / REFERENCE**
- **NEW** `@sources/arxiv-2608-07463-mirrorworld.md` + `@entities/models/mirrorworld.md` — mirror reflection video; **WATCH**
- **NEW** `@sources/arxiv-2608-06770-surg-uniworld.md` + `@entities/models/surg-uniworld.md` — Wan2.2 multimodal control experts; **WATCH pattern** (surgical OOD)

### ROUTEd
- **NEW** `@sources/arxiv-2608-06732-ps-fnvd-routed.md` → Cybersecurity `briefs/2026-08-10_ps-fnvd-t2v-fake-news-from-image-gen.md` (HunyuanVideo pure-synthesis FNVD)
- **NEW** `@sources/arxiv-2608-06287-nl-to-ltl-routed.md` → Cybersecurity (primary already present 2026-08-07)

### SKIP peripherals
- GB/T-Bench · Stoicheia · HEA vacancy · SimWAM (MIT AV planner — OOD)

### Phase-0 / Phase-1
- SemBridge: WATCH (no runnable code; SPDX gap). MMAG/MirrorWorld/Surg: WATCH (project pages only).
- PS-FNVD: cybersec REFERENCE; no SPDX; no dataset clone.
- Image-gen local wire: **none** (federation skip). Entities `wire_status: deferred`.

### Briefs / routing
- `briefs/2026-08-10_sembridge-mmag-mirrorworld-adoption.md` — local-only
- Cybersec PS-FNVD brief — not atto/poker/guru/prod
- NL→LTL cybersec brief already existed (`2026-08-07_k251-nl-ltl-prod.md`); optional prod scp of that awareness brief
- No atto / poker / guruwatcher / TipDrop

### Local adopt (<500 MB)
- None (SemBridge empty; PS-FNVD media gated; SimWAM OOD; others no code)

### Archive
- All 10 PDFs → egress-fi `image-gen/` then clear local inbox.

## [2026-08-07] ingest | EmoWorld WATCH + AffectDF→cybersec (+ 6 SKIP)

Full inbox ingest of 8 NEW arXiv PDFs (preingest clean).

### GO / CONDITIONAL / WATCH
- **NEW** `@sources/arxiv-2608-06231-emoworld.md` + `@entities/models/emoworld.md` — frozen Wan2.2 Video DiT affective steering (VAS/SAS/TAS); **WATCH** (no public code)
- **ROUTE** `@sources/arxiv-2608-05507-affectdf-routed.md` → Cybersecurity `briefs/2026-08-07_affectdf-emotional-speech-deepfake-from-image-gen.md` — emotional speech deepfake bench (CC BY-NC); CosyVoice/F5-TTS attack surface note

### SKIP peripherals
- Adaptive-WAM (AV Wan early-exit; code TBA) · GeniWorld (robot WM) · VIDP · Ultraneuron · Monte Carlo bosonic · SG-TULA Langevin

### Phase-1
- Image-gen local wire: **none**. EmoWorld `wire_status: deferred`.

### Briefs / routing
- `briefs/2026-08-07_emoworld-emotional-video-adoption.md` — local-only (TipDrop/David retired)
- AffectDF → cybersec brief (not atto/poker/guru/prod)
- No cemini-prod SCP

### Local adopt (<500 MB)
- None (no GO code; AffectDF corpus ~260h NC — do not clone)

### Archive
- All 8 PDFs archived to egress-fi (retry after SSH recovery). Pending local dir cleared.


## [2026-08-06] ingest | EmpaAva CONDITIONAL-GO + HelloWorld/ReSem-Face WATCH (+ 5 SKIP)

Full inbox ingest of 8 NEW arXiv PDFs (preingest clean).

### GO / CONDITIONAL / WATCH
- **NEW** `@sources/arxiv-2608-04709-empaava.md` + `@entities/persona-ops/empaava.md` — Apache-2.0 Tri-Agent 3D GS live avatar; **CONDITIONAL-GO code** cloned `~/Desktop/projects/EmpaAva_System` (~42 MB); GaussianAvatars/VHAP **CC BY-NC-SA** — monetized render blocked unless replaced; weights deferred to David
- **NEW** `@sources/arxiv-2608-05070-helloworld.md` + `@entities/models/helloworld.md` — interactive social characters in video WMs; **WATCH** (code coming soon / no SPDX)
- **NEW** `@sources/arxiv-2608-04820-resem-face.md` — identity-preserving face inpainting; **WATCH** (no public code)

### SKIP peripherals
- PSR future-state retrieval · galaxy tides · MobileWAM · Slang-Q · Skill Entropy

### Phase-1
- Image-gen local wire: **none**. EmpaAva/HelloWorld/ReSem `wire_status: deferred` (operator CUDA when ready).

### Briefs / routing
- `briefs/2026-08-06_empaava-helloworld-resem-adoption.md` — local-only (TipDrop/David kit mirror retired 2026-08-05)
- No atto / poker / guruwatcher / cemini-prod / cybersec

### Local adopt (<500 MB)
- EmpaAva_System code-only only (~42 MB). No gen weight clones.

## [2026-08-05] ingest | SPADE CONDITIONAL + DAIEN/GROW/MultiCompose WATCH + Omega-S NO-GO (+ 3 SKIP)

Full inbox ingest of 8 NEW arXiv PDFs (preingest clean).

### GO / CONDITIONAL / WATCH
- **NEW** `@sources/arxiv-2608-03335-spade.md` + `@entities/models/spade.md` — BSD-3 CUDA sparse attn for Wan/Hunyuan; **CONDITIONAL-GO David CUDA** (no laptop clone)
- **NEW** `@sources/arxiv-2608-03011-daien-tts.md` + `@entities/voice-models/daien-tts.md` — env-aware F5-TTS; **WATCH** (demo site only)
- **NEW** `@sources/arxiv-2608-03215-grow-tts-rl.md` + `@entities/voice-models/grow-tts.md` — flow-matching TTS RL; **WATCH** (empty GH)
- **NEW** `@sources/arxiv-2608-03708-multicompose.md` + `@entities/models/multicompose.md` — multi-subject attribute bind; **WATCH** (README stub)
- **NEW** `@sources/arxiv-2608-03887-omega-s.md` — LLM forgetting penalty; **NO-GO commercial** (AGPL + USPTO pending)

### SKIP peripherals
- RoboReact · GVCCTurbo · Jetson bimanual ACT

### Phase-1
- Image-gen local wire: **none**. SPADE/DAIEN/GROW/MultiCompose `wire_status: deferred` → TipDrop. Omega-S `wont_wire`.

### Briefs / routing
- `briefs/2026-08-05_spade-daien-grow-multicompose-adoption.md` → TipDrop kit
- No atto / poker / guruwatcher / cemini-prod / cybersec

### Local adopt (<500 MB)
- None (SPADE CUDA-only; GROW/MultiCompose empty; DAIEN demo samples; Omega-S AGPL+patent).

## [2026-08-04] ingest | TRA/EchoCache/MoRoute/WaiT WATCH + BWM/WorldExam + DiffAttack→cybersec (+ skips)

Full inbox ingest of 16 NEW arXiv PDFs (preingest clean). Mix of Aug 2–4 drops.

### GO / CONDITIONAL / WATCH
- **NEW** `@sources/arxiv-2608-02504-token-radius-attention.md` + `@entities/models/token-radius-attention.md` — Wan/Hunyuan TRA; **WATCH** (claimed GH 404)
- **NEW** `@sources/arxiv-2608-02474-echocache.md` + `@entities/models/echocache.md` — A2V EchoCache; **WATCH** (GH 404)
- **NEW** `@sources/arxiv-2607-29545-moroute.md` + `@entities/models/moroute.md` — multimodal VLM→DiT routing; **WATCH**
- **NEW** `@sources/arxiv-2607-28760-wait-frequency-aware-flow.md` + `@concepts/frequency-aware-flow-matching.md` — Meta FAIR WaiT; **WATCH**
- **NEW** `@sources/arxiv-2607-29302-bwm-world-model.md` + `@entities/models/bwm.md` — Apache Wan2.2 robot WM; **WATCH TipDrop** (no laptop clone)
- **NEW** `@sources/arxiv-2608-02603-worldexam.md` + `@entities/benchmarks/worldexam.md` — reactivity bench; **WATCH**
- **NEW** `@sources/arxiv-2608-02235-tts-domain-eval.md` — TTS eval REFERENCE (Urdu MIT repo skipped)
- **NEW** `@sources/arxiv-2608-02293-creator-traffic-allocation.md` — creator platform traffic → TipDrop ops
- **NEW** `@sources/arxiv-2608-02406-kl-entropy-diffusion.md` — theory REFERENCE
- **ROUTED** `@sources/arxiv-2607-28936-diffattack-fr-evasion.md` → cybersec brief

### SKIP peripherals
- scDiffusion · ModelEquivBench · OSAGEN · agentic-engineer education · dysarthric ASR · AURORA-LM

### Phase-1
- Image-gen local wire: **none** (federation skip). Entities `wire_status: deferred` → TipDrop David brief.
- Cybersec: DiffAttack defensive brief only.

### Briefs / routing
- `briefs/2026-08-04_tra-echocache-moroute-wait-adoption.md` → TipDrop kit
- Cybersec: `briefs/2026-08-04_diffattack-fr-evasion-from-image-gen.md`
- No atto / poker / guruwatcher / cemini-prod

### Local adopt (<500 MB)
- None (TRA/EchoCache repos 404; BWM robotics-primary; WorldExam incomplete/no SPDX; Urdu not persona-default).

## [2026-08-01] ingest | CS-RNR opponent exploit routed → poker (SKIP gen)

Full inbox ingest of 1 NEW arXiv PDF (preingest clean). Digest false positive.

### ROUTEd / SKIP
- **NEW** `@sources/arxiv-2607-28520-cs-rnr-opponent-exploit-routed.md` — CS-RNR certified safe opponent exploitation (Leduc / Liar's Dice). **Phase-0: SKIP gen stack.** Primary: `@gambling-wiki/sources/arxiv-2607-28520-cs-rnr-safe-opponent-exploitation.md` + Poker Arena brief `2026-08-01_cs-rnr-safe-exploit-steal.md` (CONDITIONAL research / WATCH code — no public repo).

### Briefs / routing
- Poker Arena → `OSINT WORKSPACE/agents/devfun-poker-arena/briefs/`
- Gambling wiki source page + opponent-modeling backlink
- No TipDrop / atto / cemini-prod / cybersec

### Local adopt (<500 MB)
- None (no code).

## [2026-07-31] ingest | RefCaptioner CONDITIONAL + FreqForcing/EgoGenesis/F2S/Qwen-Audio-Gen WATCH (+ 8 SKIP)

Full inbox ingest of 16 NEW arXiv PDFs (preingest clean). Mix of Jul 30–31 drops.

### GO / CONDITIONAL / WATCH
- **NEW** `@sources/arxiv-2607-28509-refcaptioner.md` + `@entities/benchmarks/refcaptioner.md` — multi-ref grounded captions; **CONDITIONAL-GO code** cloned `~/Desktop/projects/RefCaptioner` (~6 MB); weights deferred to David CUDA
- **NEW** `@sources/arxiv-2607-27110-freqforcing.md` + `@entities/models/freqforcing.md` — SSA long AR video; **WATCH** (inference TODO)
- **NEW** `@sources/arxiv-2607-27036-video-repr-regularization.md` + `@concepts/video-representation-regularization.md` — erank vs compounding error; **WATCH**
- **NEW** `@sources/arxiv-2607-28243-egogenesis.md` + `@entities/models/egogenesis.md` — egocentric WAM; **WATCH**
- **NEW** `@sources/arxiv-2607-26742-face-to-speech.md` + `@concepts/face-to-speech-synthesis.md` — StyleTTS2 Face Adapter; **WATCH** (no public code)
- **NEW** `@sources/arxiv-2607-27011-qwen-audio-3-gen.md` + `@entities/voice-models/qwen-audio-3-gen.md` — unified DiT speech/music/SFX; **SKIP local / WATCH** (hosted preview)
- **NEW** `@sources/arxiv-2607-28394-hoi-foundation-survey.md` + `@concepts/hand-object-interaction-generation.md` — **REFERENCE**
- **NEW** `@sources/arxiv-2607-28581-road-3d.md` + `@entities/models/road-3d.md` — **CONDITIONAL TipDrop CUDA** (no laptop clone)

### SKIP peripherals
- quantum Brownian · floorplan FLoc · Pegasus embodied · spatial MLLM · rotational diffusion · large action spaces · MIND medical · Markov geometry

### Briefs / routing
- `briefs/2026-07-31_refcaptioner-freqforcing-qwen-audio-gen-adoption.md` → TipDrop kit
- No atto / poker / cemini-prod / cybersec

### Local adopt (<500 MB)
- RefCaptioner code-only (~6 MB). No gen weight clones (ops rule).

## [2026-07-25] ingest | TFA help-seeking + LLM sycophancy peripherals (SKIP)

## [2026-07-29] ingest | PDD + Wonder + GARFIELD + supertonic.embed (+ CSAM LoRA fingerprint REFERENCE)

Full inbox ingest of 8 NEW arXiv PDFs (preingest clean).

### GO / CONDITIONAL / WATCH
- **NEW** `@sources/arxiv-2607-26004-pdd.md` + `@concepts/parallel-decoding-distillation.md` — NVIDIA PDD 4–8 NFE on Wan/LTX/Qwen-Image; **WATCH** until FastGen drop
- **NEW** `@sources/arxiv-2607-26037-wonder.md` + `@entities/models/wonder.md` — Adobe interactive world model; **WATCH** (code coming soon)
- **NEW** `@sources/arxiv-2607-25984-schroedingers-cat.md` + `@entities/models/garfield.md` — CompVis GARFIELD; **CONDITIONAL research non-commercial**
- **NEW** `@sources/arxiv-2607-25351-voice-style-inverse-opt.md` + `@entities/voice-models/supertonic-embed.md` — style inversion; **CONDITIONAL-GO CUDA** (consent); updated financial-speech supertonic DEFER note
- **NEW** `@sources/arxiv-2607-25750-csam-lora-weight-detect.md` + `@concepts/lora-weight-fingerprint-moderation.md` — UK AISI defensive REFERENCE; cybersec brief cross-routed

### SKIP peripherals
- colloids · clinical LLM · perovskite

### Briefs / routing
- `briefs/2026-07-29_pdd-wonder-supertonic-embed-adoption.md` → TipDrop kit
- Cybersec: `briefs/2026-07-29_aisi-lora-weight-fingerprint-from-image-gen.md`
- No atto / poker / cemini-prod

### Local adopt (<500 MB)
- None (CUDA-only / non-commercial / code-not-ready). Ops: no gen clones on wiki laptop.


## [2026-07-28] ingest | FilmBench/FilmOps + TaoMate + Qwen-Audio-3.0 + MXAttention (+ 3 SKIP)

Full inbox ingest of 8 NEW arXiv PDFs (preingest clean).

### GO / CONDITIONAL / WATCH
- **NEW** `@sources/arxiv-2607-24241-filmbench.md` + `@entities/benchmarks/filmbench.md` + `@entities/benchmarks/filmops.md` — FilmBench cinematic bench; FilmOps Apache-2.0; **CONDITIONAL-GO code** cloned `~/Desktop/projects/FilmOps` (~17 MB); weights ~62 GB deferred to David CUDA
- **NEW** `@sources/arxiv-2607-24359-taomate.md` + `@entities/models/taomate.md` — Apache long-form AV digital human on LTX-2.3; **CONDITIONAL-GO CUDA only** (72 GB); no laptop clone
- **NEW** `@sources/arxiv-2607-23938-qwen-audio-3-0-tts.md` + `@entities/voice-models/qwen-audio-3-tts.md` — hosted Flash/Plus DashScope; **SKIP local** (no weights); updated Qwen3-TTS sibling note
- **NEW** `@sources/arxiv-2607-24377-mxattention.md` + `@concepts/mxfp4-attention-video.md` — MXFP4 attention UOS+PNQ; Ascend MindIE-SD → **SKIP CUDA today / WATCH**
- **NEW** `@sources/arxiv-2607-23027-singlish-tts.md` — Chatterbox/CosyVoice3 accent method; **SKIP install**; notes on chatterbox + cosyvoice2

### SKIP peripherals
- `@sources/arxiv-2607-24378-bayesian-feature.md` — EEG stats
- `@sources/arxiv-2607-24422-ijcb-afmfr.md` — biometric FR competition
- `@sources/arxiv-2607-24468-tumor-gompertz.md` — medical math

### Briefs / routing
- `briefs/2026-07-28_filmops-taomate-qwen-audio-adoption.md` → TipDrop kit via `route_david_adoption_brief.py`
- No poker / cemini-prod briefs

### Local adopt (<500 MB)
- FilmOps code-only only. No gen weight clones (ops rule).


Daily sweep full ingest for 2026-07-25 (2 PDFs). Both false positives for generative-media stack.

### Created (peripheral SKIP)

- `wiki/sources/arxiv-2607-21549-tfa-online-support.md` — HCI / TFA victim support
- `wiki/sources/arxiv-2607-21558-beyond-sycophancy-llm-moral.md` — LLM moral alignment

### Updated

- `wiki/sweeps/2026-07-25-daily.md`, `wiki/index.md`

### Brief / routing

- None — no CONDITIONAL-GO / TipDrop install path
- No poker / prod SCP
- No local clones (operator rule: TipDrop/David only)

### Archive

- 2 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-24] ingest | Faster IndexTTS-2 + Progressive Seed Pruning + SANA-Video 2.0 watches

Daily sweep full ingest for 2026-07-24 (8 PDFs).

### Created (in-scope)

- `wiki/sources/arxiv-2607-21042-faster-indextts-2.md` — **CONDITIONAL-GO** (NVIDIA deploy; Bilibili license)
- `wiki/sources/arxiv-2607-21591-progressive-seed-pruning.md` + `entities/models/progressive-seed-pruning.md` — **CONDITIONAL-GO** (MIT)
- `wiki/sources/arxiv-2607-21553-sana-video-2-0.md` + `entities/models/sana-video-2.md` — **WATCH**
- `wiki/sources/arxiv-2607-21594-worldweaver.md` + `entities/models/worldweaver.md` — **WATCH**
- `wiki/sources/arxiv-2607-21434-adaptive-identity-anchoring.md` — **WATCH**
- `wiki/sources/arxiv-2607-21580-graphvid.md` — **WATCH**

### Created (peripheral SKIP)

- `wiki/sources/arxiv-2607-21091-metasurfaces-silicon-photonics.md`
- `wiki/sources/arxiv-2607-21352-double-screening-pinn.md`

### Updated

- `wiki/sweeps/2026-07-24-daily.md`, `wiki/index.md`
- `entities/voice-models/indextts-2.md` — Faster deploy + Bilibili license CONFIRMED
- hubs: persona-audio, hybrid-linear/SANA, world-models, budget-aware DiT, identity/consistency

### Brief / routing

- `briefs/2026-07-24_faster-indextts-psp-adoption.md` → TipDrop kit
- No poker / prod SCP

### Local adopt

- `~/Desktop/projects/faster-indextts-2` (~69 MB)
- `~/Desktop/projects/PSP` (~260 MB)
- `~/Desktop/projects/WorldWeaver` (~20 MB placeholder)

### Archive

- 8 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-23] ingest | Self Gradient Forcing + Vera/StreamHOI/StellarTTS watches + peripherals

Daily sweep full ingest for 2026-07-23 (8 PDFs).

### Created (in-scope)

- `wiki/sources/arxiv-2607-20368-self-gradient-forcing.md` + `entities/models/self-gradient-forcing.md` — **CONDITIONAL-GO** (Apache-2.0 code)
- `wiki/sources/arxiv-2607-20247-vera-identity-faithful-s2v.md` + `entities/models/vera-identity-s2v.md` — **WATCH** (priority identity S2V)
- `wiki/sources/arxiv-2607-20174-streamhoi.md` — **WATCH**
- `wiki/sources/arxiv-2607-19859-stellartts.md` — **WATCH**
- `wiki/sources/arxiv-2607-20048-importance-aware-obs-pruning.md` — **WATCH**

### Created (peripheral SKIP)

- `wiki/sources/arxiv-2607-20288-nonlocal-spectral-math.md`
- `wiki/sources/arxiv-2607-20327-pyrodash-slm-llm.md`
- `wiki/sources/arxiv-2607-20410-lkvalues.md`

### Updated

- `wiki/sweeps/2026-07-23-daily.md`, `wiki/index.md`
- hubs: persona-audio/consistency, video-identity, world-models/AR foresight, DiT accel, Wan/Homie/Tango, Fish-Speech/CosyVoice, PixArt-Σ

### Brief / routing

- `briefs/2026-07-23_self-gradient-forcing-adoption.md` → TipDrop kit
- No poker / prod SCP

### Local adopt

- `~/Desktop/projects/Self_Gradient_Forcing` (~5 MB code; weights deferred — Wan2.1 1.3B/14B)

### Archive

- 8 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-22] ingest | X-Translator S2ST + FilmWorld/AppearancePointers/PhyParam watches

Daily sweep full ingest for 2026-07-22 (7 PDFs).

### Created (in-scope)

- `wiki/sources/arxiv-2607-17544-x-translator-s2st.md` + `entities/voice-models/x-translator.md` — **CONDITIONAL-GO** (demo; license unknown)
- `wiki/sources/arxiv-2607-19038-filmworld-novel-to-film.md` + `entities/models/filmworld.md` — **WATCH**
- `wiki/sources/arxiv-2607-19344-appearance-pointers.md` + `entities/models/appearance-pointers.md` — **WATCH**
- `wiki/sources/arxiv-2607-18924-phyparam-physical-video.md` — **WATCH**
- `wiki/sources/arxiv-2607-19139-dit-template-token-registers.md` + `concepts/dit-template-token-semantic-registers.md` — **WATCH**
- `wiki/sources/arxiv-2607-18789-moving-alphabet-t2v-data.md` — **REFERENCE**

### Created (peripheral SKIP)

- `wiki/sources/arxiv-2607-19326-malora-mara-llm-peft.md`

### Updated

- `wiki/sweeps/2026-07-22-daily.md`, `wiki/index.md`
- hubs: persona-audio/consistency, world-models, DiT accel, Wan/FLUX/Qwen, Fish-Speech/CosyVoice/IndexTTS, ComfyUI, Homie

### Brief / routing

- `briefs/2026-07-22_x-translator-s2st-adoption.md` → TipDrop kit
- No poker / prod SCP

### Local adopt

- `~/Desktop/projects/X-Translator` (~2.2 MB)

### Archive

- 7 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-21] ingest | HOMIE HOCVP + CFT/Harness/FlowMimic watches + peripherals

Daily sweep full ingest for 2026-07-21 (8 PDFs).

### Created (in-scope)

- `wiki/sources/arxiv-2607-18217-homie-video-personalization.md` + `entities/models/homie.md` — **CONDITIONAL-GO** (Apache-2.0 code)
- `wiki/sources/arxiv-2607-17833-cft-image-relighting.md` + `entities/models/cft-relighting.md` — **WATCH** (placeholder repo)
- `wiki/sources/arxiv-2607-17900-harness-tts.md` — **WATCH**
- `wiki/sources/arxiv-2607-18227-flowmimic-mask-free-editing.md` — **WATCH**
- `wiki/sources/arxiv-2607-18171-flashrt-agent-harness.md` — **WATCH** (GitHub 404)
- `wiki/sources/arxiv-2607-17615-re-sonance-dysarthric-aac.md` — **REFERENCE**

### Created (peripheral SKIP)

- `wiki/sources/arxiv-2607-18106-av-failure-importance-sampling.md`
- `wiki/sources/arxiv-2607-18130-mhc-peft-llm.md`

### Updated

- `wiki/sweeps/2026-07-21-daily.md`, `wiki/index.md`
- `wiki/concepts/{persona-consistency-methods,video-identity-inheritance,reference-plus-lora-stacking,persona-audio-stack,albedo-guided-instance-video-editing,task-isolated-unified-video-editing,ditango-parallel-diffusion-attention,lora-taxonomy}.md`
- `wiki/entities/models/{wan-2-2,omnitryon,tamf-vton}.md`, `uis/comfyui.md`, `voice-models/cosyvoice2.md`, `persona-ops/fish-speech.md`, `inference/chitu-diffusion.md`

### Brief / routing

- `briefs/2026-07-21_homie-video-personalization-adoption.md` (`david: true`) → TipDrop kit
- No poker / prod SCP

### Local adopt

- Code-only clone: `~/Desktop/projects/HOMIE` (~17 MB)
- Weights deferred (Wan2.1-14B + HOMIE + Qwen3-VL >>500 MB)

### Archive

- 8 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-20] ingest | DiTango/ChituDiffusion + TANGO/FVAttn/AVF + peripherals

Daily sweep full ingest for 2026-07-20 (8 PDFs).

### Created (in-scope)

- `wiki/sources/arxiv-2607-15650-ditango-chitudiffusion.md` + `entities/inference/chitu-diffusion.md` + `concepts/ditango-parallel-diffusion-attention.md` — **CONDITIONAL-GO** (MIT code)
- `wiki/sources/arxiv-2607-15849-tango-test-time-noise-guided-ar-video.md` + `entities/models/tango-ar-video.md` — **WATCH** (code soon)
- `wiki/sources/arxiv-2607-16190-fvattn-sparse-attention-video.md` — **WATCH** (no code)
- `wiki/sources/arxiv-2607-16107-audio-visual-flamingo.md` + `entities/models/av-flamingo.md` — **WATCH/REFERENCE** (NVIDIA NC)
- `wiki/sources/arxiv-2607-15694-voice-clone-attribution-geometry-floor.md` — **REFERENCE**
- `wiki/sources/arxiv-2607-15711-ddr-difficulty-aware-real-isr.md` — **WATCH** (no code)

### Created (peripheral SKIP)

- `wiki/sources/arxiv-2607-15643-penalty-scaling-nipg-shallow-water.md` — math.NA
- `wiki/sources/arxiv-2607-15846-dstar-dit-accelerator.md` — ASIC/HW

### Updated

- `wiki/sweeps/2026-07-20-daily.md`, `wiki/index.md`
- `wiki/concepts/{input-stable-sparse-attention-video,budget-aware-diffusion-caching,generative-ai-era-deepfake-landscape,persona-legal-landscape,persona-audio-stack,autoregressive-video-foresight-training,world-models-video-generation,frozen-dit-video-super-resolution,multi-shot-audio-video-evaluation,long-video-rag-retrieval}.md`
- `wiki/entities/models/{wan-2-2,flux-1-dev,flux-2-klein,z-image-turbo,qwen-image-2512}.md`, `uis/comfyui.md`, `persona-ops/fish-speech.md`, `voice-models/nemotron-audex.md`

### Brief / routing

- `briefs/2026-07-20_chitudiffusion-ditango-adoption.md` (`david: true`) → TipDrop kit via `route_david_adoption_brief.py`
- No poker / prod SCP

### Local adopt

- Code-only clone: `~/Desktop/projects/ChituDiffusion` (~60 MB)
- Weights deferred (FLUX/Wan >>500 MB); TANGO/FVAttn/AVF not adoptable yet

### Archive

- 8 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-18] ingest | teLLMe driving causal + PPA LLM self-consistency (peripheral)

Daily sweep full ingest for 2026-07-18 (2 PDFs). Both out-of-scope for persona generative stack.

### Created (peripheral)

- `wiki/sources/arxiv-2607-15254-tellme-why-urban-driving-causal.md` — **REFERENCE** (thin world-models adjacency)
- `wiki/sources/arxiv-2607-15277-partition-prompt-aggregate-llm-self-consistency.md` — **SKIP**

### Updated

- `wiki/sweeps/2026-07-18-daily.md`, `wiki/index.md`
- `wiki/concepts/world-models-video-generation.md` — teLLMe peripheral pointer

### Brief / routing

- **None** — no TipDrop / poker / prod (no install paths)

### Local adopt

- none

### Archive

- 2 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-17] ingest | D2DF/MeanFlowNFT + TAMF/Dialogs/RW-Voice-EQ + peripherals

Daily sweep full ingest for 2026-07-17 (8 PDFs).

### Created (in-scope)

- `wiki/sources/arxiv-2607-14976-d2df-one-step-video-object-removal.md` + `entities/models/d2df.md` + `concepts/one-step-video-object-removal.md` — **CONDITIONAL-GO** (code)
- `wiki/sources/arxiv-2607-15273-meanflownft-forward-process-rl.md` + `entities/models/meanflownft.md` — **WATCH**
- `wiki/sources/arxiv-2607-14807-tamf-vton-mask-free-virtual-try-on.md` + `entities/models/tamf-vton.md` — **WATCH** (no code)
- `wiki/sources/arxiv-2607-14310-dialogs-russian-speech-corpus.md` + `entities/datasets/dialogs-russian-speech.md` — **REFERENCE**
- `wiki/sources/arxiv-2607-14846-rw-voice-eq-bench.md` + `entities/benchmarks/rw-voice-eq-bench.md` — **REFERENCE**
- `wiki/sources/arxiv-2607-14753-lalms-spoofing-aware-asv.md` — **REFERENCE** (deepfake)
- `wiki/sources/arxiv-2607-15278-hierarchical-denoising-visual-reasoning.md` — **REFERENCE**

### Created (peripheral SKIP)

- `wiki/sources/arxiv-2607-14984-synthetic-medical-images-bias.md`

### Updated

- `wiki/sweeps/2026-07-17-daily.md`, `wiki/index.md`
- `wiki/concepts/{grpo-i2v-post-training,video-try-on-anything,persona-audio-stack,generative-ai-era-deepfake-landscape,world-models-video-generation,video-identity-inheritance,albedo-guided-instance-video-editing,task-isolated-unified-video-editing}.md`
- `wiki/entities/models/{wan-2-2,cogvideox-1-5,omnitryon}.md`, `persona-ops/fish-speech.md`
- `wiki/sources/arxiv-tagrpo-i2v-grpo-2601-05729.md`

### Brief / routing

- `briefs/2026-07-17_d2df-meanflownft-adoption.md` (`david: true`) → TipDrop kit via `route_david_adoption_brief.py`
- No poker / prod SCP

### Local adopt

- Code-only clones: `~/Desktop/projects/D2DF` (~41 MB), `~/Desktop/projects/MeanFlowNFT` (~74 MB)
- Weights deferred (CogVideoX / Wan / SD3.5 >>500 MB)

### Archive

- 8 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-16] ingest | ZipL/AutoSIFT/VideoRAE/VGIF + peripherals

Daily sweep full ingest for 2026-07-16 (8 PDFs).

### Created (in-scope)

- `wiki/sources/arxiv-2607-12496-zipl-dialog-latent-flow-matching.md` + `entities/voice-models/zipl-dialog.md` — **WATCH**
- `wiki/sources/arxiv-2607-12706-autosift-style-infilling-tts.md` + `entities/voice-models/autosift.md` — **WATCH**
- `wiki/sources/arxiv-2607-13527-vgif-score-video-instruction-eval.md` + `entities/benchmarks/vgif-score.md` — **WATCH** (placeholder repo)
- `wiki/sources/arxiv-2607-14088-videorae-vfm-representation-autoencoder.md` + `entities/models/videorae.md` — **WATCH**
- `wiki/sources/arxiv-2607-14076-interactive-world-models-game-engines.md` — **REFERENCE**

### Created (peripheral SKIP)

- `wiki/sources/arxiv-2607-13563-nexus-native-mesh-diffusion.md`
- `wiki/sources/arxiv-2607-13391-nonequilibrium-markov-particles.md`
- `wiki/sources/arxiv-2607-13425-attention-head-reweighting-llm.md`

### Updated

- `wiki/sweeps/2026-07-16-daily.md`, `wiki/index.md`
- `wiki/concepts/persona-audio-stack.md`, `vae-latent-space-downstream-diffusion.md`, `world-models-video-generation.md`, `multi-shot-audio-video-evaluation.md`, `streaming-force-controlled-video-generation.md`
- `wiki/entities/models/{wan-2-2,ltx-2,moworld,sana-wm}.md`, `voice-models/dia.md`, `benchmarks/geot2v-bench.md`
- `wiki/sources/video-generation-survey-2026.md`

### Brief / routing

- **None** — no TipDrop / poker / prod (no public install paths; David rule: wiki-only WATCH)
- **Local adopt:** none

### Archive

- 8 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-15] ingest | Contravariance Theory (peripheral NeuroAI)

Daily sweep full ingest for 2026-07-15.

### Created

- `wiki/sources/arxiv-2607-08561-contravariance-theory-strong-alignment.md` — Yamins/Nayebi NeuroAI theory; Phase-0 **SKIP** / peripheral REFERENCE

### Updated

- `wiki/sweeps/2026-07-15-daily.md` — ingested marker; inbox cleared
- `wiki/index.md`

### Brief / routing

- None — no TipDrop / poker / prod (no install path; keyword false positive on "strong alignment")
- **Local adopt:** none

### Archive

- 1 PDF → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-14] ingest | M4V Multimodal Mamba efficient T2V

Daily sweep full ingest for 2026-07-14.

### Created

- `wiki/sources/arxiv-2506-10915-m4v-multimodal-mamba-t2v.md` — M4V / MM-DiM; Phase-0 **WATCH** (weights pending)
- `wiki/entities/models/m4v.md`
- `wiki/concepts/multimodal-diffusion-mamba-efficient-t2v.md` — sibling to hybrid linear attention

### Updated

- `wiki/sweeps/2026-07-14-daily.md` — ingested marker; inbox cleared
- `wiki/entities/models/wan-2-2.md` — Wan2.1 MM-DiM graft note
- `wiki/concepts/hybrid-linear-attention.md`, `wiki/concepts/video-generation-energy-scaling-laws.md`, `wiki/concepts/synthetic-media-compute-economics.md`
- `wiki/sources/video-generation-survey-2026.md` — backlink
- `wiki/index.md`

### Brief / routing

- **No David adoption brief** — M4V has no install path (no public code/weights); per @concepts/david-adoption-brief-routing.md a WATCH-only research finding does not warrant a brief. Wiki shelf only (source + entity + concept pages above).
- **Local adopt:** none (no public weights/code)

### Correction (2026-07-14, same-day)

- An initial automated pass wrote `briefs/2026-07-14_m4v-multimodal-mamba-adoption-watch.md` (`david: true`) and mirrored it to `tipdrop-workspace-kit/briefs/`. Both copies were removed — WATCH-only findings with no install path should stay wiki-only, not become a David brief. Verified via GitHub MCP that `huangjch526/M4V` holds only `README.md` + `abs.png` (no code/weights), confirming the WATCH verdict and sharpening the source/entity pages accordingly.

### Archive

- 1 PDF → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/` (confirmed present, 11,635,227 bytes)

---

## [2026-07-13] ingest | MoWorld + unlearning survey + PLURAL + speech-swift

Daily sweep full ingest for 2026-07-13.

### Created

- `wiki/sources/arxiv-2607-06216-moworld-flash-world-model.md` — MoWorld WATCH (weights pending)
- `wiki/entities/models/moworld.md`
- `wiki/sources/arxiv-2607-07907-multimodal-unlearning-survey.md` — REFERENCE
- `wiki/concepts/multimodal-machine-unlearning.md`
- `wiki/sources/arxiv-2607-08034-plural-value-alignment-dataset.md` — REFERENCE
- `wiki/entities/voice-models/speech-swift.md` — Phase-0 WATCH (Apache-2.0 Mac toolkit)

### Updated

- `wiki/sweeps/2026-07-13-daily.md` — ingested marker; inbox cleared
- `wiki/concepts/world-models-video-generation.md`, `wiki/concepts/persona-audio-stack.md`, `wiki/concepts/de-censoring-techniques.md`
- `wiki/entities/persona-ops/fish-speech.md`, `wiki/entities/voice-models/qwen3-tts.md`
- `wiki/index.md`

### Brief / routing

- `briefs/2026-07-13_speech-swift-moworld-adoption-watch.md` → TipDrop kit mirror
- Checked `active_project_brief_targets.yaml`: `david-persona-image-gen`; no prod SCP
- **David/TipDrop:** speech-swift Mac WATCH; MoWorld WATCH (no weights)

### Archive

- 3 PDFs → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`

---

## [2026-07-12] meta | David adoption brief routing → TipDrop shared kit

- Created `wiki/concepts/david-adoption-brief-routing.md` — mirror lane for persona adoption briefs
- Added `scripts/route_david_adoption_brief.py` — copies `briefs/*-adoption*.md` → `../projects/tipdrop-workspace-kit/briefs/*-david.md`
- OSINT `scripts/active_project_brief_targets.yaml` row: `david-persona-image-gen`
- Backfilled 5 adoption briefs (2026-07-04 … 2026-07-12) to kit

---

## [2026-07-12] ingest | Nemotron Audex unified audio LLM

Daily sweep full ingest for 2026-07-12.

### Created

- `wiki/sources/arxiv-2607-05196-nemotron-audex-unified-audio-intelligence.md` — Audex technical report; Phase-0 **REFERENCE** (NVIDIA NC license)
- `wiki/concepts/unified-audio-text-llm-no-text-regression.md` — unified vs modular audio stack
- `wiki/entities/voice-models/nemotron-audex.md` — HF weights + license audit

### Updated

- `wiki/sweeps/2026-07-12-daily.md` — frontmatter, ingested marker
- `wiki/concepts/persona-audio-stack.md`, `wiki/entities/persona-ops/fish-speech.md` — Audex positioning; Fish remains default
- `wiki/entities/voice-models/qwen3-tts.md` — Flash variant news [TENTATIVE]
- `wiki/entities/sfx-models/stable-audio-open.md` — Audex TTA training cite
- `wiki/concepts/persona-monetization-models.md` — Fanvue R8 ARR corroboration
- `wiki/index.md` — new rows

### Brief / routing

- `briefs/2026-07-12_audex-fish-stack-unchanged.md` — TipDrop kit mirror (`route_david_adoption_brief.py`); no prod SCP

---

## [2026-07-11] ingest | HunyuanVideo-HOMA, safety degradation, ComfyUI-MCP

Daily sweep full ingest for 2026-07-11.

### Created

- `wiki/sources/arxiv-2506-08797-hunyuanvideo-homa.md` — HOMA weak HOI video; Phase-0 **WATCH** (no public weights)
- `wiki/concepts/hunyuanvideo-homa-weak-hoi-video.md` — persona prop/merch demo use case
- `wiki/sources/arxiv-2505-14215-safety-degradation-ai-agents.md` — retrieval agent safety; **REFERENCE** for persona-ops
- `wiki/concepts/retrieval-agent-safety-degradation.md` — SillyTavern / RAG mitigation checklist
- `wiki/entities/custom-nodes/comfyui-mcp.md` — MCP control plane; Phase-0 **WATCH**

### Updated

- `wiki/sweeps/2026-07-11-daily.md` — frontmatter, ingested marker
- `wiki/entities/models/hunyuanvideo-1-5.md`, `wiki/concepts/video-identity-inheritance.md` — HOMA hooks
- `wiki/entities/uis/comfyui.md` — ComfyUI-MCP row
- `wiki/entities/persona-ops/sillytavern.md`, `wiki/concepts/persona-ops-stack.md`, `wiki/concepts/persona-failure-modes.md` — retrieval safety
- `wiki/entities/persona-ops/fish-speech.md` — Fish S2 news re-triage
- `wiki/concepts/persona-monetization-models.md` — Fanvue AI labeling [TENTATIVE]
- `wiki/index.md` — new rows

### Brief / routing

- `briefs/2026-07-11_homa-mcp-adoption-watch.md` — wiki-only; no prod SCP

---

## [2026-07-04] ingest | CPE, QWERTY, MatchingPose, Qwen3-TTS/OpenAudio triage

Daily sweep full ingest for 2026-07-10.

### Created

- `wiki/sources/arxiv-2607-05711-fourtune-4bit-diffusion-post-training.md` — FourTune W4A4G4 LoRA post-training; Phase-0 **WATCH** (no public repo)
- `wiki/concepts/fourtune-w4a4g4-diffusion-lora-training.md` — persona LoRA training efficiency concept
- `wiki/sources/arxiv-2607-05748-harvey-backdoor-removal.md` — HARVEY backdoor defense; **SKIP** (peripheral)
- `wiki/sources/arxiv-2607-06281-straight-path-flow-matching-imvc.md` — IMVC clustering; **DISCARD** (peripheral)
- `wiki/entities/custom-nodes/comfyui-angelo.md` — FLUX.2 Klein click-to-refine; Phase-0 **GO (smoke-test)**
- `wiki/entities/training-tools/heretic.md` — abliteration CLI; Phase-0 **REFERENCE** (AGPL-3.0)

### Updated

- `wiki/sweeps/2026-07-10-daily.md` — frontmatter, ingested marker
- `wiki/entities/uis/comfyui.md`, `wiki/entities/models/flux-2-klein.md`, `wiki/entities/models/flux-1-dev.md` — Angelo + FourTune hooks
- `wiki/concepts/lora-taxonomy.md`, `wiki/concepts/de-censoring-techniques.md` — FourTune + Heretic cross-links
- `wiki/concepts/persona-monetization-models.md` — Fanvue $200M ARR news triage [TENTATIVE]
- `wiki/index.md` — new rows

### Brief / routing

- `briefs/2026-07-10_angelo-fourtune-adoption.md` — wiki-only; no prod SCP

---

Daily sweep full ingest for 2026-07-09.

### Created

- `wiki/sources/arxiv-2607-04553-lights-camera-carbon-video-energy-scaling.md` — T2V/T2VA energy scaling laws; Phase-0 **REFERENCE**
- `wiki/concepts/video-generation-energy-scaling-laws.md` — operator planning concept for batch video Wh/resolution tradeoffs
- `wiki/sources/arxiv-2607-06173-mobilewan-mobile-video-diffusion.md` — Qualcomm MobileWan Wan2.2-5B mobile distillation; Phase-0 **WATCH** (no weights)
- `wiki/concepts/mobile-wan-chunkwise-video-distillation.md` — recurrence + head-prune mobile video concept
- `wiki/sources/arxiv-2607-07173-spara-dcal-subject-driven-personalization.md` — SPaRa–DCAL persona LoRA paper; Phase-0 **WATCH** (no repo), DCAL procedure **GO**
- `wiki/concepts/stage-aware-lora-distribution-calibrated-selection.md` — stage-aware LoRA + calibrated multi-candidate selection

### Updated

- `wiki/sweeps/2026-07-09-daily.md` — frontmatter, ingested marker, inbox cleared
- `wiki/entities/models/wan-2-2.md` — MobileWan watch + energy scaling hooks
- `wiki/concepts/synthetic-media-compute-economics.md` — energy scaling law cross-link
- `wiki/concepts/persona-consistency-methods.md`, `wiki/concepts/lora-taxonomy.md`, `wiki/concepts/video-identity-inheritance.md` — SPaRa–DCAL hooks
- `wiki/entities/persona-ops/fish-speech.md` — Fish Audio S2 word-level emotion news triage (TENTATIVE, S2 Pro stays default)
- `wiki/index.md` — new source + concept rows

### Brief / routing

- Created local adoption brief `briefs/2026-07-09_dcal-persona-video-energy-adoption.md`.
- Checked `active_project_brief_targets.yaml`: wiki-only; no prod SCP.

---

Daily sweep full ingest for 2026-07-04.

### Created

- `wiki/sources/arxiv-2606-29604-causal-perturbative-elicitation-llm.md` — CPE paper; LLM weight-space behavior elicitation; Phase-0 **WATCH** (`amack315/cpe`, no license metadata, 1★)
- `wiki/concepts/causal-perturbative-elicitation-llm.md` — CPE concept page, positioned as persona-ops research-watch rather than current DM-stack adoption
- `wiki/sources/arxiv-2607-01869-qwerty-query-warped-video-motion-control.md` — QWERTY paper; training-free Wan/CogVideoX query-warped motion control; Phase-0 **WATCH** (no public repo)
- `wiki/concepts/query-warped-video-motion-control.md` — inference-time DiT query-warping concept for mask/object and optical-flow/camera control
- `wiki/sources/hf-flux2-klein-9b-matchingpose.md` — HF model-card source for Flux.2 Klein MatchingPose
- `wiki/entities/adapters/flux2-klein-matchingpose.md` — Phase-0 **GO (smoke-test)** adapter entity; trigger `matchingpose9b`

### Updated

- `wiki/sweeps/2026-07-04-daily.md` — added frontmatter, ingested marker, and manual-row decisions
- `wiki/entities/voice-models/qwen3-tts.md` — resolved stale May verification stubs: Apache-2.0, `QwenLM/Qwen3-TTS`, 12Hz 0.6B/1.7B release set, 10 languages
- `wiki/entities/persona-ops/fish-speech.md` + `wiki/concepts/persona-audio-stack.md` — OpenAudio S1-mini classified as lightweight experiment, not Fish-Speech S2 Pro replacement
- `wiki/entities/models/wan-2-2.md`, `wiki/entities/models/cogvideox-1-5.md`, `wiki/concepts/camera-controlled-video-generation.md`, `wiki/concepts/video-identity-inheritance.md` — QWERTY watch hooks
- `wiki/entities/models/flux-2-klein.md`, `wiki/entities/adapters/pulid.md`, `wiki/entities/adapters/flux2-klein-9b-faceswap.md`, `wiki/concepts/persona-consistency-methods.md`, `wiki/entities/uis/comfyui.md`, `wiki/concepts/model-selection-workflow.md` — MatchingPose adoption path
- `wiki/index.md` — added new source, concept, and adapter rows

### Brief / routing

- Created local adoption brief `briefs/2026-07-04_flux2-matchingpose-qwen3tts-adoption.md`.
- Checked `active_project_brief_targets.yaml`: this sweep does **not** map to XSP/PM/poker/DFS/castle/WC lanes; default posture is wiki-only, so no prod SCP.

---
# Wiki Log

Append-only chronological operations log. Each entry: date + operation + summary + pages touched.

---

## [2026-07-02] phase-0 | HunyuanImage 3.0 + RayPE + UCM + Obliviate + ASG

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-07-02_phase-0-hunyuanimage-raype-ucm-obliviate-asg.md`.

- **HunyuanImage 3.0** (`Tencent-Hunyuan/HunyuanImage-3.0`) — **GO (catalog)** — 3.1k★; ≥3×80 GB
- **RayPE** (2606.27345) — **WATCH** — Wan2.2 addon; no repo
- **UCM** (2602.22960) — **WATCH** — world-model PE warping; no repo
- **Obliviate** (2606.28643) — **REFERENCE** — AR concept erasure
- **ASG** (`mbzuai-oryx/Ask-Solve-Generate`) — **CONDITIONAL-GO** — Apache-2.0; 4★

Operator brief: `briefs/2026-07-02_hunyuanimage-3-catalog-operator.md`

---

## [2026-07-02] ingest | daily digest inbox — 5 PDFs

Per `wiki/sweeps/2026-07-02-daily.md`. preingest_check: 5/5 NEW. PDFs archived to egress-fi.

### Sources created (5)

- `wiki/sources/arxiv-2509-23951-hunyuanimage-3-0-technical-report.md`
- `wiki/sources/arxiv-2602-22960-ucm-camera-control-memory-world-models.md`
- `wiki/sources/arxiv-2606-27345-raype-ray-space-positional-encoding-3d-video.md`
- `wiki/sources/arxiv-2606-27376-ask-solve-generate-self-evolving-multimodal.md`
- `wiki/sources/arxiv-2606-28643-obliviate-autoregressive-concept-erasure.md`

### Entity created (1)

- `entities/models/hunyuanimage-3-0.md`

### Concepts created (4)

- `concepts/ray-space-positional-encoding-video.md`
- `concepts/ucm-time-aware-pe-warping-world-models.md`
- `concepts/autoregressive-concept-erasure-obliviate.md`
- `concepts/self-evolving-unified-multimodal-training.md`

### Enhanced

- `concepts/camera-controlled-video-generation.md`, `concepts/world-models-video-generation.md`
- `concepts/de-censoring-techniques.md`, `concepts/censorship-tier-taxonomy.md`
- `entities/models/wan-2-2.md`, `entities/models/hunyuanvideo-1-5.md`, `entities/models/hydra-x.md`

### Meta

- `wiki/index.md`, `wiki/sweeps/2026-07-02-daily.md`, `hot.md`

---

## [2026-07-01] phase-0 | SVOO · IPA · MSTEdit · SHINE skip

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-07-01_phase-0-svoo-ipa-mstedit.md`.

- **SVOO** (`Mutual-Luo/SVOO`) — **GO** — Apache-2.0; Wan2.1/2.2 sparse attention; ICML 2026
- **IPA** (`mdswyz/IPA`) — **CONDITIONAL-GO** — MIT; VACE hand post-training; stub README
- **MSTEdit** (2605.15523) — **WATCH** — no repo; CC BY-NC 4.0; FLUX-Fill text edit
- **SHINE** (`MuLabPKU/SHINE`) — **NO-GO** — LLM hypernetwork LoRA; not image-gen track

Operator brief: `briefs/2026-07-01_wan-speedup-hand-quality-operator.md`

---

## [2026-07-01] ingest | daily digest manual-fetch — SVOO, IPA, MSTEdit (3 PDFs)

Per `wiki/sweeps/2026-07-01-daily.md`. Overnight sweep fetched 0 (OpenReview-only hits); manual arXiv fetch. preingest_check: 3/3 NEW. PDFs archived to egress-fi.

### Sources created (3)

- `wiki/sources/arxiv-2603-18636-svoo-input-stable-sparse-attention-video.md`
- `wiki/sources/arxiv-2605-07545-implicit-preference-alignment-human-animation.md`
- `wiki/sources/arxiv-2605-15523-self-prompting-scene-text-editing.md`

### Concepts created (3)

- `concepts/input-stable-sparse-attention-video.md`
- `concepts/implicit-preference-alignment-human-animation.md`
- `concepts/self-prompting-scene-text-editing.md`

### Enhanced (filled out / backlinks)

- `concepts/budget-aware-diffusion-caching.md` — SVOO sparse-attention axis
- `concepts/navicache-navigation-guided-video-caching.md` — stack note with SVOO
- `concepts/motion-shape-disentangled-human-animation.md` — IPA hand-quality axis
- `concepts/video-text-editing-glyph-control.md` — MSTEdit image counterpart
- `concepts/persona-consistency-methods.md` — axis 4 IPA + SVOO throughput
- `entities/models/wan-2-2.md`, `entities/models/flux-1-dev.md`, `entities/models/emosh.md`
- `sources/arxiv-2606-26795-navicache-test-time-self-calibration-caching.md`
- `sources/arxiv-2606-23254-steervte-video-text-editing.md`

### Meta

- `wiki/index.md`, `wiki/sweeps/2026-07-01-daily.md`, `hot.md`

---

## [2026-06-30] phase-0 | BioDeep survey repo

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-30_phase-0-deepfake-survey-biodeep.md`.

- **BioDeep** (`CroitoruAlin/biodeep`) — **REFERENCE** — detection benchmark; not build-track
- **Survey** (2411.19537) — ingested as source + concept

Persona ops brief: `briefs/2026-06-30_deepfake-detection-arms-race-persona-ops.md`

---

## [2026-06-30] ingest | daily digest inbox — deepfake survey (1 PDF)

Per `wiki/sweeps/2026-06-30-daily.md`. preingest_check: 1/1 NEW. PDF archived to egress-fi.

### Sources created (1)

- `wiki/sources/arxiv-2411-19537-deepfake-generation-detection-survey.md`

### Concepts created (1)

- `concepts/generative-ai-era-deepfake-landscape.md`

### Enhanced (filled out)

- `concepts/persona-failure-modes.md` — detection arms race subsection
- `sources/arxiv-2606-15117-eav-dfd-deepfake-detection-routed.md` — umbrella survey link

### Meta

- `wiki/index.md`, `wiki/sweeps/2026-06-30-daily.md`, `hot.md`

---

## [2026-06-29] phase-0 | EMOSH + Prob-BBDM

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-29_phase-0-emosh-prob-bbdm.md`.

- **EMOSH** (2606.28026) — **Skipped** — no public repo; Tencent/WeChat Vision
- **Prob-BBDM** (`gitlab.xlim.fr/mvalls/Prob-BBDM`) — **NO-GO** — medical MRI i2i; peripheral

---

## [2026-06-29] ingest | daily digest inbox — EMOSH, Prob-BBDM (2 PDFs)

Per `wiki/sweeps/2026-06-29-daily.md`. preingest_check: 2/2 NEW. PDFs archived to egress-fi.

### Sources created (2)

- `wiki/sources/arxiv-2606-28026-emosh-expressive-motion-shape-disentanglement.md`
- `wiki/sources/arxiv-2606-24313-prob-bbdm-mri-sequence-translation.md`

### Concepts created (2)

- `concepts/motion-shape-disentangled-human-animation.md`
- `concepts/brownian-bridge-medical-image-translation.md`

### Entities created (1)

- `entities/models/emosh.md`

### Enhanced (backlinks)

- `entities/models/wan-2-2.md`, `concepts/video-reference-avatar-generation.md`, `concepts/persona-consistency-methods.md`, `concepts/budget-aware-diffusion-caching.md`

### Meta

- `wiki/index.md`, `wiki/sweeps/2026-06-29-daily.md`, `hot.md`

---

## [2026-06-27] phase-0 | NaviCache + LightX2V + LoRA Optimizer + Confucius4-TTS

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-27_phase-0-navicache-lora-optimizer-confucius4.md`.

- **NaviCache** (`HelloZicky/NaviCache`) — **GO** — Apache-2.0; Wan/HunyuanVideo caching
- **LightX2V** (`ModelTC/LightX2V`) — **CONDITIONAL-GO** — SGMD code host
- **ComfyUI-LoRA-Optimizer** (`ethanfel/ComfyUI-LoRA-Optimizer`) — **CONDITIONAL-GO** — GPL-3.0 multi-LoRA node
- **Confucius4-TTS** (`netease-youdao/Confucius4-TTS`) — **CONDITIONAL-GO** — 14-lang TTS
- **Personality Sliders** (2603.03326) — skipped (no repo)

---

## [2026-06-27] ingest | sweep manual-fetch — NaviCache, SGMD, Personality Sliders + news Phase-0

Overnight inbox empty; fetched 3 arXiv PDFs from `wiki/sweeps/2026-06-27-daily.md` candidates. preingest_check: 3/3 NEW. PDFs archived to egress-fi.

### Sources created (3)

- `wiki/sources/arxiv-2606-26795-navicache-test-time-self-calibration-caching.md`
- `wiki/sources/arxiv-2605.30116-sgmd-score-gradient-matching-distillation.md`
- `wiki/sources/arxiv-2603-03326-personality-sliders-llm-inference-time.md`

### Concepts created (3)

- `concepts/navicache-navigation-guided-video-caching.md`
- `concepts/score-gradient-matching-video-distillation.md`
- `concepts/sequential-adaptive-personality-steering.md`

### Entities created (2)

- `entities/custom-nodes/lora-optimizer.md`
- `entities/voice-models/confucius4-tts.md`

### Enhanced (backlinks)

- `concepts/budget-aware-diffusion-caching.md`, `concepts/one-step-autoregressive-video-distillation.md`, `entities/persona-ops/sillytavern.md`, `entities/uis/comfyui.md`, voice-model hubs

### Meta

- `wiki/index.md`, `wiki/sweeps/2026-06-27-daily.md`, `hot.md`

---

## [2026-06-26] phase-0 | VideoAgent + Tatoxa + Vera skip

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-26_phase-0-videoagent-tatoxa.md`.

- **VideoAgent** (`HKUDS/VideoAgent`) — **GO** — MIT; agentic video editing orchestration
- **Tatoxa** (`s-nlp/tatoxa`) — **NO-GO** — no LICENSE; Tatar NLP detox; peripheral
- **Vera** (2606.23610) — skipped (Netflix; no public repo/weights)

---

## [2026-06-26] ingest | daily digest inbox — VideoAgent, Vera, Tatoxa (3 PDFs)

Per `wiki/sweeps/2026-06-26-daily.md`. preingest_check: 3/3 NEW. PDFs archived to egress-fi.

### Sources created (3)

- `wiki/sources/arxiv-2606-23327-videoagent-all-in-one-framework.md`
- `wiki/sources/arxiv-2606-23610-vera-layered-content-preserving-video-editing.md`
- `wiki/sources/arxiv-2606-26015-tatoxa-text-detoxification-tatar.md`

### Concepts created (3)

- `concepts/agentic-video-editing-orchestration.md`
- `concepts/layered-diffusion-content-preserving-video-editing.md`
- `concepts/low-resource-text-detoxification.md`

### Entities created (2)

- `entities/models/videoagent.md`
- `entities/models/vera-identity-s2v.md`

### Enhanced (backlinks)

- `concepts/persona-ops-stack.md`, `entities/persona-ops/n8n.md`, `sources/video-generation-survey-2026.md`, `entities/models/wan-2-2.md`, TIDE/AlbedoEdit/SteerVTE/AnchorEdit sources, safety concepts

### Meta

- `wiki/index.md`, `wiki/sweeps/2026-06-26-daily.md` (frontmatter + ingested), `hot.md`

Lint: 0 hard errors expected post-backlink pass.

---

## [2026-06-25] phase-0 | dot3d + arctic_shift + inbox skips

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-25_phase-0-dot3d-arctic-shift.md`.

- **dot3d** (Inria `repo-sam.inria.fr/nerphys/dot3d/`) — **CONDITIONAL-GO** — 3DGS compositing; peripheral VFX axis
- **arctic_shift** (`ArthurHeitmann/arctic_shift`) — **NO-GO** — Reddit data infra; HCI cite only
- **TinyHistory** (2512.23851) — skipped (no repo)
- **dVLA-RL** (2606.23623) — skipped (robotics peripheral)

---

## [2026-06-25] ingest | daily digest inbox — TinyHistory, LocalLLaMA wild, dot3d, dVLA-RL (4 PDFs)

Per `wiki/sweeps/2026-06-25-daily.md`. preingest_check: 4/4 NEW. PDFs archived to egress-fi.

### Sources created (4)

- `wiki/sources/arxiv-2512-23851-tinyhistory-lightweight-video-history.md`
- `wiki/sources/arxiv-2606-22211-open-ai-local-llama-wild.md`
- `wiki/sources/arxiv-2606-22481-lighting-consistent-object-transfer-3dgs.md`
- `wiki/sources/arxiv-2606-23623-dvla-rl-discrete-diffusion-vla.md`

### Concepts created (4)

- `concepts/lightweight-video-history-embeddings.md`
- `concepts/pragmatic-open-model-adoption.md`
- `concepts/lighting-consistent-3dgs-compositing.md`
- `concepts/discrete-diffusion-vla-reinforcement-learning.md`

### Entities created (1)

- `entities/models/tinyhistory.md`

### Enhanced (backlinks)

- `wan-2-2.md`, `long-video-rag-retrieval.md`, `persona-ops-stack.md`, `sillytavern.md`, `wiki/index.md`, sweep frontmatter

### Briefs

- `briefs/2026-06-25_phase-0-dot3d-arctic-shift.md` (phase-0)
- Existing `briefs/2026-06-25_k129-design-dna-adopt.md` — K129 design-dna skill adopt (osint eval URL 9); stays in `briefs/` per schema

---

## [2026-06-24] phase-0 | CaR + SignPoseVAE GitHub audit

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-24_phase-0-car-signposevae.md`.

- **CaR** (`Orange-3DV-Team/CaR`) — **CONDITIONAL-GO** — README only; no LICENSE; code TBD
- **SignPoseVAE** (`GFaure9/SignPoseVAE`) — **NO-GO** — sign-language domain; no LICENSE
- **Error-free long video** (2606.22370) — skipped (no repo)
- **SteerVTE** (2606.23254) — skipped (ByteDance; no repo)
- **TF-RefusalBench** (2606.23375) — skipped (benchmark repo not indexed)
- **GeoT2V-Bench** (2606.24829) — skipped (code pending)

---

## [2026-06-24] ingest | daily digest inbox — 6 PDFs (long video, VAE, CaR, SteerVTE, over-alignment, GeoT2V-Bench)

Per `wiki/sweeps/2026-06-24-daily.md`. preingest_check: 6/6 NEW. PDFs archived to `raw-sources/`.

### Sources created (6)

- `wiki/sources/arxiv-2606-22370-error-free-long-video-generation.md`
- `wiki/sources/arxiv-2606-22959-vae-latent-sign-pose-diffusion.md`
- `wiki/sources/arxiv-2606-23105-car-implicit-memory-video-world.md`
- `wiki/sources/arxiv-2606-23254-steervte-video-text-editing.md`
- `wiki/sources/arxiv-2606-23375-tf-refusalbench-over-alignment.md`
- `wiki/sources/arxiv-2606-24829-geot2v-bench-3d-consistency.md`

### Concepts created (6)

- `concepts/causal-clip-attention-long-video.md`
- `concepts/vae-latent-space-downstream-diffusion.md`
- `concepts/implicit-memory-retrieval-video-world-models.md`
- `concepts/video-text-editing-glyph-control.md`
- `concepts/domain-sensitive-llm-over-alignment.md`
- `concepts/reconstruction-based-t2v-benchmarking.md`

### Entities created (3)

- `entities/models/car.md`
- `entities/models/steervte.md`
- `entities/benchmarks/geot2v-bench.md`

### Enhanced (backlinks)

- `world-models-video-generation.md`, `long-video-rag-retrieval.md`, `llm-interaction-style-governance.md`, `de-censoring-techniques.md`, `multi-view-3d-consistent-world-models.md`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-24_phase-0-car-signposevae.md`

---

## [2026-06-23] phase-0 | UNITY GitHub audit

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-23_phase-0-unity.md`.

- **UNITY** (`arya-domain/UNITY`) — **CONDITIONAL-GO** — ECCV 2026 code; **no LICENSE file**
- **AoiZora** (2606.17566) — skipped (no repo; TPU serving)
- **BrainWorld** (2606.17742) — skipped (no indexed repo; peripheral fMRI)
- **PrivacyAlign** (2606.21710) — skipped (no repo)

---

## [2026-06-23] ingest | daily digest inbox — AoiZora, BrainWorld, UNITY, PrivacyAlign (4 PDFs)

Per `wiki/sweeps/2026-06-23-daily.md`. preingest_check: 4/4 NEW. PDFs archived to `raw-sources/`.

### Sources created (4)

- `wiki/sources/arxiv-2606-17566-aoizora-topology-aware-dit-parallel.md`
- `wiki/sources/arxiv-2606-17742-brainworld-fmri-structural-prior.md`
- `wiki/sources/arxiv-2606-20971-unity-attention-flow-conditioning.md`
- `wiki/sources/arxiv-2606-21710-privacyalign-llm-agents.md`

### Concepts created (4)

- `concepts/topology-aware-dit-parallel-inference.md`
- `concepts/structural-prior-conditioned-spatiotemporal-generation.md`
- `concepts/universal-composite-diffusion-conditioning.md`
- `concepts/contextual-privacy-alignment-llm-agents.md`

### Entities created (1)

- `entities/models/unity.md`

### Enhanced (backlinks)

- `streaming-video-generation-serving.md`, `budget-aware-diffusion-caching.md`, `world-models-video-generation.md`, `wan-2-2.md`, `turboserve.md`, `gpu-guide.md`, `ip-adapter.md`, `persona-consistency-methods.md`, `persona-ops-stack.md`, `llm-interaction-style-governance.md`, `sillytavern.md`, `n8n.md`, `comfyui.md`, `pony-v6.md`, `video-generation-survey-2026.md`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-23_phase-0-unity.md`

---

## [2026-06-22] phase-0 | FreeStyle GitHub audit

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-22_phase-0-freestyle.md`.

- **FreeStyle** (`Blue2Giant/FreeStyle`) — **GO** — Apache-2.0; datasets + ComfyUI triplet workflows
- **PAIWorld** (2606.18375) — skipped (no public repo)

---

## [2026-06-22] ingest | daily digest inbox — PAIWorld, FreeStyle (2 PDFs)

Per `wiki/sweeps/2026-06-22-daily.md`. preingest_check: 2/2 NEW. PDFs archived to `raw-sources/`.

### Sources created (2)

- `wiki/sources/arxiv-2606-18375-paiworld-3d-consistent-world-foundation.md`
- `wiki/sources/arxiv-2606-20506-freestyle-community-lora-mining.md`

### Concepts created (2)

- `concepts/multi-view-3d-consistent-world-models.md`
- `concepts/style-content-dual-reference-generation.md`

### Entities created (1)

- `entities/models/freestyle.md`

### Enhanced (backlinks)

- `world-models-video-generation.md`, `multi-agent-cross-view-video-world-models.md`, `physical-ai-native-world-model-stacks.md`, `video-generation-physical-executability.md`, `kairos.md`, `wan-2-2.md`, `cogvideox-1-5.md`, `reference-plus-lora-stacking.md`, `lora-taxonomy.md`, `persona-consistency-methods.md`, `civitai.md`, `flux-1-dev.md`, `pony-v6.md`, `illustrious-xl.md`, `qwen-image-2512.md`, `comfyui.md`, `video-generation-survey-2026.md`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-22_phase-0-freestyle.md`

---

## [2026-06-21] phase-0 | UniAR + VoidPadding GitHub audits

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-21_phase-0-uniar-voidpadding.md`.

- **UniAR** (`ShareLab-SII/UniAR`) — **CONDITIONAL-GO** — code + HF weights; no LICENSE in repo
- **VoidPadding** (`Haru-LCY/VoidPadding`) — **CONDITIONAL-GO** repo / peripheral MDLM fit
- **OmniDrive Choreo** (2606.17536) — skipped (no repo; not NVlabs OmniDrive)

---

## [2026-06-21] ingest | daily digest inbox — OmniDrive Choreo, VoidPadding, UniAR (3 PDFs)

Per `wiki/sweeps/2026-06-21-daily.md`. preingest_check: 3/3 NEW. PDFs archived to `raw-sources/`.

### Sources created (3)

- `wiki/sources/arxiv-2606-17536-omnidrive-llm-choreographed-driving-world.md`
- `wiki/sources/arxiv-2606-17999-voidpadding-mdlm-padding.md`
- `wiki/sources/arxiv-2606-18249-uniar-shared-context-visual-tokenizer.md`

### Concepts created (3)

- `concepts/llm-choreographed-multi-view-world-models.md`
- `concepts/mdlm-padding-termination-decoupling.md`
- `concepts/shared-context-single-tokenizer-umm.md`

### Entities created (1)

- `entities/models/uniar.md`

### Enhanced (backlinks)

- `world-models-video-generation.md`, `multi-agent-cross-view-video-world-models.md`, `camera-controlled-video-generation.md`, `entity-centric-cinematic-video-conditioning.md`, `holistic-visual-tokenizer-umm.md`, `understanding-generation-gap.md`, `bagel.md`, `janus-pro.md`, `hydra-x.md`, `qwen-image-2512.md`, `video-generation-survey-2026.md`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-21_phase-0-uniar-voidpadding.md`

---

## [2026-06-20] phase-0 | TurboServe GitHub audit

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-20_phase-0-turboserve.md`.

- **TurboServe** (`shengshu-ai/TurboServe`) — **NO-GO** — placeholder README only; code not released
- **REINS** (2606.17257) — skipped (no public repo)

---

## [2026-06-20] ingest | daily digest inbox — REINS, TurboServe (2 PDFs)

Per `wiki/sweeps/2026-06-20-daily.md`. preingest_check: 2/2 NEW. PDFs archived to `raw-sources/`.

### Sources created (2)

- `wiki/sources/arxiv-2606-17257-reins-video-safety-representation-steering.md`
- `wiki/sources/arxiv-2606-19271-turboserve-streaming-video-serving.md`

### Concepts created (2)

- `concepts/representation-space-video-safety-steering.md`
- `concepts/streaming-video-generation-serving.md`

### Entities created (1)

- `entities/models/turboserve.md`

### Enhanced (backlinks)

- `activation-steering-video-generation.md`, `cross-model-safety-steering.md`, `de-censoring-techniques.md`, `pluralistic-safety-alignment.md`, `wan-2-2.md`, `cogvideox-1-5.md`, `cascaded-streaming-high-resolution-video.md`, `long-video-rag-retrieval.md`, `seam-stitching-strategies.md`, `video-generation-survey-2026.md`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-20_phase-0-turboserve.md`

---

## [2026-06-19] phase-0 | Kairos 3.0 GitHub audit

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-19_phase-0-kairos.md`.

- **Kairos** (`kairos-agi/kairos-sensenova`) — **GO** — Apache-2.0, ~770★, HF weights
- **CineOrchestra** (Snap) — **NO-GO** — no public repo
- **UniTemp** (Adobe) — skipped (no repo)
- **ProductConsistency** — skipped (no repo)

---

## [2026-06-19] ingest | daily digest inbox — CineOrchestra, Kairos, UniTemp, ProductConsistency (4 PDFs)

Per `wiki/sweeps/2026-06-19-daily.md`. preingest_check: 4/4 NEW. PDFs archived to `raw-sources/`.

### Sources created (4)

- `wiki/sources/arxiv-2606-13768-cineorchestra-entity-centric-cinematic-video.md`
- `wiki/sources/arxiv-2606-16533-kairos-native-world-model-stack.md`
- `wiki/sources/arxiv-2606-18702-unitemp-bidirectional-video-generation.md`
- `wiki/sources/arxiv-2606-19103-productconsistency-product-identity-editing.md`

### Concepts created (4)

- `concepts/entity-centric-cinematic-video-conditioning.md`
- `concepts/physical-ai-native-world-model-stacks.md`
- `concepts/bidirectional-autoregressive-video-generation.md`
- `concepts/product-identity-instruction-editing.md`

### Entities created (3)

- `entities/models/cineorchestra.md`
- `entities/models/kairos.md`
- `entities/models/unitemp.md`

### Enhanced (backlinks)

- `world-models-video-generation.md`, `hybrid-linear-attention.md`, `camera-controlled-video-generation.md`, `persona-consistency-methods.md`, `video-identity-inheritance.md`, `seam-stitching-strategies.md`, `autoregressive-video-foresight-training.md`, `one-step-autoregressive-video-distillation.md`, `flux-kontext.md`, `qwen-image-2512.md`, `causal-multi-turn-image-editing.md`, `likeness-collision-verification.md`, `wan-2-2.md`, `video-generation-survey-2026.md`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-19_phase-0-kairos.md`

---

## [2026-06-17] phase-0 | CausalMotion + PermaVid GitHub audits

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-17_phase-0-causalmotion-permavid.md`.

- **CausalMotion** (`zhuangsh0713/CausalMotion`) — **CONDITIONAL-GO** — no LICENSE; LTX-Video + Grounded-SAM-2 deps
- **PermaVid** (`YS-IMTech/PermaVid`) — **CONDITIONAL-GO** — no LICENSE; DiffSynth stack
- **Memento** (Baidu) — skipped (no public repo)
- **CHILLGuard** — skipped (empty repo)

---

## [2026-06-17] ingest | daily digest inbox — CausalMotion, Memento, CHILLGuard, PermaVid (4 PDFs)

Per `wiki/sweeps/2026-06-17-daily.md`. preingest_check: 4/4 NEW. PDFs archived to `raw-sources/`.

### Sources created (4)

- `wiki/sources/arxiv-2606-14317-causalmotion-physical-reasoning-video.md`
- `wiki/sources/arxiv-2606-14667-memento-long-video-subject-reconstruction.md`
- `wiki/sources/arxiv-2606-15396-chillguard-chinese-llm-safety.md`
- `wiki/sources/arxiv-2606-16449-permavid-disentangled-context-memory.md`

### Concepts created (4)

- `concepts/vlm-guided-physical-video-generation.md`
- `concepts/subject-reconstruction-long-video-memory.md`
- `concepts/chinese-llm-safety-guardrails.md`
- `concepts/disentangled-context-memory-video-edits.md`

### Entities created (3)

- `entities/models/causalmotion.md`
- `entities/models/memento.md`
- `entities/models/permavid.md`

### Enhanced (backlinks)

- `video-generation-physical-executability.md`, `world-models-video-generation.md`, `long-video-rag-retrieval.md`, `persona-consistency-methods.md`, `video-identity-inheritance.md`, `camera-controlled-video-generation.md`, `latent-spatial-memory-video-world-models.md`, `pluralistic-safety-alignment.md`, `persona-ops-stack.md`, `llm-interaction-style-governance.md`, `sillytavern.md`, `ltx-2.md`, `mirage.md`, `video-generation-survey-2026.md`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-17_phase-0-causalmotion-permavid.md`

---

## [2026-06-16] phase-0 | MoVerse + FoleyGenEx GitHub audits

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-16_phase-0-moverse-foleygenex.md`.

- **MoVerse** (`Orange-3DV-Team/MoVerse`) — **CONDITIONAL-GO** — weights pending corporate review; 8 FPS RTX 4090 target
- **FoleyGenEx** (`FoleyGenEx/FoleyGenEx`) — **CONDITIONAL-GO** — no LICENSE/weights at audit
- **Avatar V** (HeyGen) — **NO-GO** — closed commercial
- **EAV-DFD** — skipped (no repo; routed to cybersec)

---

## [2026-06-16] ingest | daily digest inbox — MoVerse, Avatar V, FoleyGenEx, EAV-DFD routed (4 PDFs)

Per `wiki/sweeps/2026-06-16-daily.md`. preingest_check: 4/4 NEW. PDFs archived to `raw-sources/`.

### Sources created (4)

- `wiki/sources/arxiv-2606-13376-moverse-panoramic-gaussian-world.md`
- `wiki/sources/arxiv-2606-13872-avatar-v-video-reference-avatar.md`
- `wiki/sources/arxiv-2606-14049-foleygenex-unified-vta.md`
- `wiki/sources/arxiv-2606-15117-eav-dfd-deepfake-detection-routed.md` (routed stub)

### Concepts created (3)

- `concepts/panoramic-gaussian-video-world-models.md`
- `concepts/video-reference-avatar-generation.md`
- `concepts/unified-controllable-video-to-audio.md`

### Entities created (3)

- `entities/models/moverse.md`
- `entities/models/avatar-v.md`
- `entities/models/foleygenex.md`

### Enhanced (backlinks)

- `world-models-video-generation.md`, `persona-audio-stack.md`, `persona-consistency-methods.md`, `video-identity-inheritance.md`, `persona-failure-modes.md`, `foley-omni.md`, `video-generation-survey-2026.md`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-16_phase-0-moverse-foleygenex.md`

### Inbox state

`research to be indexed/` cleared — 4 PDFs → `raw-sources/`.

---

## [2026-06-15] phase-0 | BudCache + AnchorEdit GitHub audits

Per `prompts/github-repo-eval.md`. Full write-up in `briefs/2026-06-15_phase-0-budcache-anchoredit.md`.

- **BudCache** (`Westlake-AGI-Lab/BudCache`) — **CONDITIONAL-GO** — Apache-2.0; FLUX + Wan2.1; strict NFE caching; no ComfyUI node yet
- **AnchorEdit** (`xuhang07/AnchorEdit`) — **CONDITIONAL-GO** (research) — Apache-2.0 code; Wan-14B finetune; ≥40GB VRAM; weights release watch
- **GW-DPO** — no public repo URL verified — skipped

---

## [2026-06-15] ingest | daily digest inbox — GW-DPO, AnchorEdit, BudCache (3 PDFs)

Per `wiki/sweeps/2026-06-15-daily.md`. preingest_check: 3/3 NEW. PDFs archived to `raw-sources/`.

### Sources created (3)

- `wiki/sources/arxiv-2606-10860-gravity-weighted-instruction-hierarchy-dpo.md`
- `wiki/sources/arxiv-2606-11751-anchoredit-multi-turn-editing.md`
- `wiki/sources/arxiv-2606-13496-budcache-diffusion-caching.md`

### Concepts created (2)

- `concepts/llm-instruction-hierarchy-training.md`
- `concepts/causal-multi-turn-image-editing.md`

### Concepts updated (1)

- `concepts/budget-aware-diffusion-caching.md` — BudCache vs ReCache comparison

### Entities created (1)

- `entities/models/anchoredit.md`

### Enhanced (backlinks)

- `llm-interaction-style-governance.md`, `pluralistic-safety-alignment.md`, `persona-ops-stack.md`, `flux-kontext.md`, `flux-1-dev.md`, `wan-2-2.md`, `comfyui.md`, `recache source`, `wiki/index.md`, sweep frontmatter

### Brief

- `briefs/2026-06-15_phase-0-budcache-anchoredit.md`

### Inbox state

`research to be indexed/` cleared — 3 PDFs → `raw-sources/`.

---

## [2026-06-12] ingest | daily digest inbox — LLM governance, Mirage, HYDRA-X (3 PDFs)

Per `wiki/sweeps/2026-06-12-daily.md`. preingest_check: 3/3 NEW. PDFs archived to `raw-sources/`.

### Sources created (3)

- `wiki/sources/arxiv-2606-08172-human-llm-interaction-governance.md`
- `wiki/sources/arxiv-2606-09828-mirage-latent-spatial-memory.md`
- `wiki/sources/arxiv-2606-13289-hydra-x-unified-multimodal.md`

### Concepts created (3)

- `concepts/llm-interaction-style-governance.md`
- `concepts/latent-spatial-memory-video-world-models.md`
- `concepts/holistic-visual-tokenizer-umm.md`

### Entities created (2)

- `entities/models/mirage.md`
- `entities/models/hydra-x.md`

### Enhanced (backlinks)

- `pluralistic-safety-alignment.md`, `persona-ops-stack.md`, `sillytavern.md`, `world-models-video-generation.md`, `decmem.md`, `sana-wm.md`, `understanding-generation-gap.md`, `bagel.md`, `janus-pro.md`, `blip3-o.md`, `unireasoner.md`, `video-generation-survey-2026.md`, `wiki/index.md`

### Inbox state

`research to be indexed/` cleared — 3 PDFs → `raw-sources/`.

---

## [2026-06-11] ingest | daily digest inbox — BareWave, Ultra Flash, LiteVSR, Prisma-World, Soul Computing (5 PDFs)

Per `wiki/sweeps/2026-06-11-daily.md`. preingest_check: 5/5 NEW. PDFs archived to `raw-sources/`.

### Sources created (5)

- `wiki/sources/arxiv-2606-09048-barewave-waveform-native-tts.md`
- `wiki/sources/arxiv-2606-09150-ultra-flash-streaming-hr-video.md`
- `wiki/sources/arxiv-2606-09250-litevsr-frozen-dit-vsr.md`
- `wiki/sources/arxiv-2606-09507-prisma-world-multi-agent-video.md`
- `wiki/sources/arxiv-2606-10413-soul-computing-digital-consciousness.md`

### Concepts created (5)

- `concepts/waveform-native-flow-matching-tts.md`
- `concepts/cascaded-streaming-high-resolution-video.md`
- `concepts/frozen-dit-video-super-resolution.md`
- `concepts/multi-agent-cross-view-video-world-models.md`
- `concepts/soul-computing-digital-persona.md`

### Entities created (2)

- `entities/voice-models/barewave.md`
- `entities/models/prisma-world.md`

### Enhanced (backlinks)

- `f5-tts.md`, `cosyvoice2.md`, `persona-audio-stack.md`, `world-models-video-generation.md`, `camera-controlled-video-generation.md`, `metaworld.md`, `one-step-autoregressive-video-distillation.md`, `streaming-force-controlled-video-generation.md`, `wan-2-2.md`, `ltx-2.md`, `two-pass-generation-workflow.md`, `persona-ops-stack.md`, `persona-consistency-methods.md`, `wiki/index.md`

### Inbox state

`research to be indexed/` cleared — 5 PDFs → `raw-sources/`.

---

## [2026-06-10] ingest | daily digest inbox — StreamForce, TIDE, OmniTryOn, MilliVid + AdvGRPO routed (5 PDFs)

Per `wiki/sweeps/2026-06-10-daily.md`. preingest_check: 5/5 NEW. PDFs archived to `raw-sources/`. AdvGRPO (2606.09701) routed stub only — primary home cybersecurity wiki.

### Sources created (5)

- `wiki/sources/arxiv-2606-07508-streamforce-streaming-force-video.md`
- `wiki/sources/arxiv-2606-08260-tide-unified-video-editing.md`
- `wiki/sources/arxiv-2606-08514-omnitryon-video-try-on.md`
- `wiki/sources/arxiv-2606-09056-millivid-hierarchical-latents.md`
- `wiki/sources/arxiv-2606-09701-advgrpo-red-teaming-routed.md`

### Concepts created (4)

- `concepts/streaming-force-controlled-video-generation.md`
- `concepts/task-isolated-unified-video-editing.md`
- `concepts/video-try-on-anything.md`
- `concepts/hierarchical-latent-coarse-to-fine-video.md`

### Entities created (2)

- `entities/models/tide.md`
- `entities/models/omnitryon.md`

### Enhanced (backlinks)

- `ltx-2.md`, `wan-2-2.md`, `seam-stitching-strategies.md`, `long-video-rag-retrieval.md`, `world-models-video-generation.md`, `one-step-autoregressive-video-distillation.md`, `grpo-i2v-post-training.md`, `cross-modal-jailbreak-dsr.md`, `joint-audio-visual-instruction-editing.md`, `persona-consistency-methods.md`, `video-generation-survey-2026.md`, `wiki/index.md`

### Inbox state

`research to be indexed/` cleared — 5 PDFs → `raw-sources/`.

---

## [2026-06-08] ingest | daily digest inbox — MSAVBench (1 PDF)

Per `wiki/sweeps/2026-06-08-daily.md`. preingest_check: 1/1 NEW. PDF archived to `raw-sources/`.

### Sources created (1)

- `wiki/sources/arxiv-2605-20183-msavbench-multi-shot-audio-video.md`

### Concepts created (1)

- `concepts/multi-shot-audio-video-evaluation.md`

### Enhanced (backlinks)

- `ltx-2.md`, `wan-2-2.md`, `seedance-2.md`, `persona-audio-stack.md`, `sync-audio-video-customization.md`, `seam-stitching-strategies.md`, `latentsync.md`, `video-generation-survey-2026.md`, `wiki/index.md`

### Inbox state

`research to be indexed/` cleared — 1 PDF → `raw-sources/`.

---

## [2026-06-07] ingest | daily digest inbox — Dream.exe, ReCache (2 PDFs)

Per `wiki/sweeps/2026-06-07-daily.md`. preingest_check: 2/2 NEW. PDFs archived to `raw-sources/`.

### Sources created (2)

- `wiki/sources/arxiv-2606-04811-dream-exe-robot-executability.md`
- `wiki/sources/arxiv-2606-06060-recache-diffusion-caching.md`

### Concepts created (2)

- `concepts/video-generation-physical-executability.md`
- `concepts/budget-aware-diffusion-caching.md`

### Enhanced (backlinks)

- `world-models-video-generation.md`, `gpu-guide.md`, `flux-1-dev.md`, `wan-2-2.md`, `hunyuanvideo-1-5.md`, `synthetic-media-compute-economics.md`, `one-step-autoregressive-video-distillation.md`, `video-generation-survey-2026.md`, `arxiv-yocausal-world-model-benchmark-2605-30346.md`, `comfyui.md`, `ltx-2.md`, `wiki/index.md`

### Inbox state

`research to be indexed/` cleared — 2 PDFs → `raw-sources/`.

---

## [2026-06-06] ingest | daily digest inbox — AAD-1, AlbedoEdit, JAVEdit, OrthoPhys, cross-model safety (5 PDFs)

Per `wiki/sweeps/2026-06-06-daily.md`. preingest_check: 5/5 NEW. PDFs archived to `raw-sources/`.

### Sources created (5)

- `wiki/sources/arxiv-2606-03972-aad-1-one-step-ar-video.md`
- `wiki/sources/arxiv-2606-01362-albedoedit-video-editing.md`
- `wiki/sources/arxiv-2606-03168-javedit-joint-audio-visual-editing.md`
- `wiki/sources/arxiv-2603-18639-orthophys-physics-video.md`
- `wiki/sources/arxiv-2606-05290-cross-model-safety-steering.md`

### Concepts created (5)

- `concepts/one-step-autoregressive-video-distillation.md`
- `concepts/albedo-guided-instance-video-editing.md`
- `concepts/joint-audio-visual-instruction-editing.md`
- `concepts/physics-aware-orthogonal-view-video.md`
- `concepts/cross-model-safety-steering.md`

### Entities created (2)

- `entities/models/javedit.md`, `entities/models/albedoedit.md`

### Enhanced (backlinks)

- `activation-steering-video-generation.md`, `world-models-video-generation.md`, `persona-audio-stack.md`, `sync-audio-video-customization.md`, `seam-stitching-strategies.md`, `autoregressive-video-foresight-training.md`, `de-censoring-techniques.md`, `wan-2-2.md`, `ltx-2.md`, `wiki/index.md`

### Inbox state

`research to be indexed/` cleared — 5 PDFs → `raw-sources/`.

---

## [2026-06-05] phase-0 | GitHub audit batch — 14 pending candidates

Audited per `prompts/github-repo-eval.md`. Full table in `briefs/2026-06-05_phase-0-batch.md`.

**GO (2):** voicebox, awesome-design-md  
**CONDITIONAL-GO (6):** PersonaLive, LongLive-RAG (concept), OmniCustom, MoneyPrinter, czkawka_core, AI-Infra-Guard  
**STEAL-FROM (1):** Open-Generative-AI  
**DEFER/REFERENCE (2):** supertonic, how-to-train-your-gpt  
**NO-GO (3):** PDA repo (empty), OmniVoice (license), Foley-Omni (no code)

Pages updated: personalive, voicebox, open-generative-ai, moneyprinter, supertonic, czkawka, ai-infra-guard, omnicustom, foley-omni, awesome-design-md, how-to-train-your-gpt, long-video-rag-retrieval, preference-delta-lora-aggregation, persona-ops-stack

---

## [2026-06-05] deep-pass | K100 federation morning — video steering batch (3 arXiv)

Per `wiki/sweeps/2026-06-05-inbox-triage.md`. Stub ingest → deep-read.

### Sources deep-read (3)

- `wiki/sources/arxiv-activation-steering-video-gen-2606.04775-2026-06-05.md` — LA-LQR inference-time T2V steering
- `wiki/sources/arxiv-metaworld-video-world-model-2606.02753-2026-06-05.md` — multi-agent world model from monocular video
- `wiki/sources/arxiv-weak-signals-preference-distillation-2606.00357-2026-06-05.md` — **rerouted** PDA/GAM (LLM LoRA merge, not video)

### Concepts / entities (3 new)

- `concepts/activation-steering-video-generation.md`
- `concepts/preference-delta-lora-aggregation.md`
- `entities/models/metaworld.md`

### Retired / enhanced

- Deleted `concepts/video-generation-steering-world-models.md` (mis-clustered stub)
- Enhanced `world-models-video-generation.md`, `de-censoring-techniques.md`, `censorship-tier-taxonomy.md`, `lora-taxonomy.md`, `decmem.md`, `sana-wm.md`, OptiWorld source, `wiki/index.md`

## [2026-06-04] ingest | daily digest inbox — KGEdit, LongLive-RAG, Video-Mirai (3 PDFs)

Per `wiki/sweeps/2026-06-04-inbox-triage.md`. preingest_check: 3/3 NEW. PDFs archived to `raw-sources/`.

### Sources created (3)

- `wiki/sources/arxiv-2605-29509-kgedit-knowledge-graph-video-editing.md`
- `wiki/sources/arxiv-2606-02553-longlive-rag-long-video-generation.md`
- `wiki/sources/arxiv-2606-03971-video-mirai-autoregressive-foresight.md`

### Concepts (3)

- `concepts/knowledge-graph-structured-video-control.md`
- `concepts/long-video-rag-retrieval.md`
- `concepts/autoregressive-video-foresight-training.md`

### Enhanced

- `world-models-video-generation.md`, `seam-stitching-strategies.md`, `prompt-engineering-uncensored.md`, `persona-consistency-methods.md`, `video-identity-inheritance.md`, `grpo-i2v-post-training.md`, `visual-to-visual-generation.md`, `entities/models/wan-2-2.md`, `entities/models/decmem.md`, `entities/models/hunyuanvideo-1-5.md`, `sources/video-generation-survey-2026.md`, `wiki/index.md`

---

## [2026-06-03] ingest | K95 — 6 arXiv (daily digest)

K95 batch from `wiki/sweeps/2026-06-03-daily.md` inbox. preingest: 6 NEW, 0 dupes.

### Sources created (6)

- `wiki/sources/arxiv-2604-11283-mllm-video-translation-survey.md`
- `wiki/sources/arxiv-2605-29809-cert-las-t2i-mov.md`
- `wiki/sources/arxiv-2605-31336-decmem-world-generation.md`
- `wiki/sources/arxiv-2606-00369-geo-cultural-safety-alignment.md`
- `wiki/sources/arxiv-2606-01837-dsr-cross-modal-jailbreak.md`
- `wiki/sources/arxiv-2606-03672-foley-omni.md`

### Entities created (2)

- `wiki/entities/models/decmem.md`, `wiki/entities/models/foley-omni.md`

### Concepts created (4)

- `wiki/concepts/mllm-video-translation.md`, `wiki/concepts/t2i-model-ownership-verification.md`, `wiki/concepts/pluralistic-safety-alignment.md`, `wiki/concepts/cross-modal-jailbreak-dsr.md`

### Updated

- `world-models-video-generation.md`, `persona-audio-stack.md`, `prompt-engineering-uncensored.md`, `anti-personalization-privacy.md`, `censorship-tier-taxonomy.md`, `sana-wm.md`, `index.md`

### Raw sources

PDFs → `cemini-librarian:/opt/cemini-bulk/research/`; inbox cleared.

## [2026-06-02] ingest | daily digest inbox — OptiWorld + guardrail routing (2 PDFs)

Per `wiki/sweeps/2026-06-02-inbox-triage.md`. Scheduled 08:15 LaunchAgent failed (exit 2); digest re-run manually. preingest_check: 2/2 NEW. PDFs archived to `raw-sources/`.

### Sources created (1)

- `wiki/sources/arxiv-optiworld-optimal-control-video-world-2606-00499.md`

### Routed (dedup stub)

- `wiki/sources/arxiv-2605-29251-provably-secure-agent-guardrail-routed.md` — cybersec primary; stops daily re-fetch

### Enhanced

- `concepts/world-models-video-generation.md`, `entities/models/wan-2-2.md`, `sources/video-generation-survey-2026.md`, `sources/arxiv-proprio-physics-video-2605-28230.md`, `sources/arxiv-yocausal-world-model-benchmark-2605-30346.md`
- `wiki/sweeps/2026-06-02-inbox-triage.md`, `wiki/index.md`

---

## [2026-06-01] ingest | video/T2I/v2v cluster — 7 arXiv PDFs from daily digest inbox

Per `wiki/sweeps/2026-06-01-inbox-triage.md`. preingest_check: 7/7 NEW. PDFs archived to `raw-sources/`.

### Sources created (7)

- `wiki/sources/arxiv-privacy-cross-image-anti-personalization-2504-12747.md`
- `wiki/sources/arxiv-tagrpo-i2v-grpo-2601-05729.md`
- `wiki/sources/arxiv-omnicustom-sync-audio-video-2602-12304.md`
- `wiki/sources/arxiv-visual-to-visual-generation-2605-12271.md`
- `wiki/sources/arxiv-eventspeech-neuromorphic-tts-2605-26672.md` (REFERENCE-ONLY)
- `wiki/sources/arxiv-proprio-physics-video-2605-28230.md`
- `wiki/sources/arxiv-yocausal-world-model-benchmark-2605-30346.md`

### Concepts + entity (5 new + 1 stub)

- `concepts/anti-personalization-privacy.md`, `grpo-i2v-post-training.md`, `sync-audio-video-customization.md`, `visual-to-visual-generation.md`
- `entities/models/omnicustom.md` (stub)
- Enhanced: `world-models-video-generation.md`, `video-identity-inheritance.md`, `persona-audio-stack.md`, `wan-2-2.md`, `hunyuanvideo-1-5.md`, `qwen-image-2512.md`, `multi-angle-dataset-prep.md`, `likeness-collision-verification.md`

### Meta

- `wiki/sweeps/2026-06-01-inbox-triage.md` — cluster verdict table
- `wiki/index.md` — 7 source + 5 concept + 1 entity rows

---

## [2026-06-01] ingest | K93 — federated daily digest install + OmniVoice reject

Processed `briefs/2026-06-01_k93-imagegen-digest-from-osint.md`.

### Structural install

- Ran `install_federated_daily_digest.sh` → `scripts/daily_research_digest_run.py`, `scripts/daily_research_fetch.py`, `scripts/daily_research_config.yaml` (image-gen topics), `wiki/sweeps/`, LaunchAgent `com.cemini.daily-research-digest.image-gen` @ 08:15, wrapper `~/bin/cemini-daily-research-digest-image-gen`

### Wiki pages (4 new/updated + 3 enhanced)

- `wiki/concepts/federated-daily-research-digest.md` — NEW (K93 federation spec + operator loop)
- `wiki/meta/daily-research-digest-cadence.md` — expanded from install stub
- `wiki/sweeps/_daily-template.md` — NEW
- `wiki/entities/omnivoice.md` — K93 **Reject** (commercial license); K45 Adopt retracted
- `wiki/concepts/persona-audio-stack.md`, `wiki/entities/persona-ops/fish-speech.md`, `wiki/index.md` — OmniVoice dead-end + index/meta rows

### Lint

0 bidirectional gaps after backlink pass.

---

## [2026-05-22] ingest | brief triage — K57 + K55-2 (2 new briefs since 2026-05-21 batch)

Processed briefs not covered in the 2026-05-21 18-brief triage:

- `briefs/2026-05-22_k57-ai-influencer-pipeline-from-osint.md` — @0xKiyoro AI-influencer playbook (face merge → 70/20/10 dataset → LoRA → Wan 2.7/Kling/ComfyUI → CapCut scrub → Fanvue). GPL tools Fooocus/PhotoGIMP marked reference-only.
- `briefs/2026-05-21_k55-2-ridark-eth-image-gen-relevant-repos.md` — @ridark_eth repo list subset; duplicates skipped (flux, Qwen3-TTS); PersonaLive stub created.

### Stub entities created (2)

- `wiki/entities/persona-ops/personalive.md` — GVCLab real-time portrait animation for live streams; Phase-0 unaudited; ridark_eth credibility warning retained.
- `wiki/entities/uis/fooocus.md` — GPL-3.0 SD UI; steal-patterns-only dead-end.

### Concept / entity pages enhanced (4)

- `wiki/concepts/multi-angle-dataset-prep.md` — 70/20/10 dataset ratio + Wavespeed/nano-banana face-merge operator pattern [TENTATIVE].
- `wiki/concepts/persona-content-cadence.md` — post-export metadata hygiene table (ExifTool vs CapCut vs re-noise).
- `wiki/concepts/persona-ops-stack.md` — K57 operator playbook table + PersonaLive + GPL UI dead-ends.
- `wiki/entities/marketplaces/fanvue.md` — 15% fee / 85% split cross-check note vs 20% survey figure.

### Index

- `wiki/index.md` — PersonaLive + Fooocus rows.

Briefs marked `processed: 2026-05-22` (K57, K55-2). Hub brief `2026-05-09_creator-image-gen-hub.md` already carried `processed: 2026-05-21`.

---

## [2026-05-19] brief | Audio-pipeline runbook shipped + W5 audio re-check closed

Closed the two longest-deferred audio follow-ups in one session (both deferred from the W4 audio scope expansion, 2026-05-13).

### W5 audio re-check — closed clean (no pages changed)

Re-scanned the May 9–13 window for missed audio URLs. Finding: `wiki/sources/` has **zero source pages** created in that window — the index jumps from `2026-05-08` directly to `2026-05-16`. The May 9–13 audio content is the `concepts/persona-audio-stack.md` concept page (May 9) + 24 audio entity pages (May 13), not source pages. Scanned the upstream May 7–8 source pages (`persona-ops-stack-2026.md` + 6 others) for audio-tool mentions: Coqui/XTTS, Dia, ElevenLabs, F5-TTS, Fish-Speech, MaskGCT, Qwen3-TTS, Udio — **all already have entity pages**. No missed audio URLs; no source page warranted. Re-check verdict: clean.

### Brief shipped (1 deliverable)

- `briefs/2026-05-19_audio-pipeline-runbook.md` — end-to-end persona-audio playbook. Synthesizes `concepts/persona-audio-stack.md` (four-layer architecture) + the 24 audio entity pages into an executable runbook the concept page deliberately stops short of: (1) ordered install+run sequence for the canonical four-model stack (Fish-Speech S2 Pro → LatentSync 1.6 → ACE-Step 1.5 → Stable Audio Open 1.0), each in its own venv to avoid `transformers`/`torch` pin conflicts; (2) exact FFmpeg multi-track mux commands for all four delivery paths (DM voice note / talking-head Reel / music-only clip / full scene 3-track mix), with `amix` weight guidance; (3) n8n orchestration skeleton wiring the parallel→join chain; (4) per-stage VRAM budget table — full stack fits one RunPod 4090 if run sequentially; Apple Silicon path is voice+music+foley local with **lipsync cloud-burst required** (LatentSync is CUDA-only). `type: brief`, `## Target` ComfyUI/local-app+n8n, draft maturity. Parallels the 2026-05-07 persona-end-to-end-runbook brief for the image+video stack.

### Pages touched (1 brief + 2 meta)

- `briefs/2026-05-19_audio-pipeline-runbook.md` — created (gitignored; not in lint graph)
- `ROADMAP.md` — done-log row added; backlog audio-pipeline + W5 + Type-E items struck through; Type-D count corrected 33 → 35
- `wiki/log.md` — this entry

No `wiki/` content pages changed → lint graph unaffected (still 0 hard errors).

## [2026-05-17] deepen | Type-E close — gracia-ai-volumetric-video.md expanded 86 → ~700 words

Closed the final Type-E thin concept page. Original stub was a 1-line cross-route from the OSINT 14-repo eval (verdict REFERENCE-ONLY); web research on gracia.ai (homepage + TechFundingNews funding coverage) converted it into a landscape page with explicit build-track-fit analysis.

### Page touched (1)

- `wiki/concepts/2026-05-13_gracia-ai-volumetric-video.md` — expanded to 7 sections: (1) **What gracia.ai is** (closed-SaaS 4DGS infra; founders Andrey Volodin ex-Prisma + Georgii Vysotskii); (2) **Pipeline + delivery surfaces** table (50fps capture → cloud recon → studio editing → ~1GB/min container → Quest 3/3S, Pico 4 Ultra, WebGPU, Unity/Unreal); (3) **Funding + traction** ($1.2M 2024 + $1.7M Dec 2025; EWOR + NeRF pioneer; Karl Kani world-first 4DGS runway, Hollywood, PortAventura); (4) **Build-track relevance — REFERENCE-ONLY** with three structural reasons (closed SaaS not local weights, captured not generated, VR/AR not social-media surface); (5) **Why it still earns a page** (volumetric persona horizon, Karl Kani precedent, sibling 3DGS research stack); (6) **What's not covered** (no public technical metrics, no pricing, no license terms); (7) `## Snippets` with 3 citations + `## Dead Ends`. Resolved the prior `[NEEDS VERIFICATION 2026-05-15]` → `[CONFIRMED 2026-05-17]` license posture = closed SaaS.

### Lint / gap-detect state after deepen

- 0 hard errors maintained
- Type-E: 1 → **0** — all concept pages now ≥100 narrative words
- Type-D: still 33 (stale `[NEEDS VERIFICATION 2026-05-06/07]` tags from W2; next batch-resolution candidate)

### Decisions encoded

- **gracia.ai is REFERENCE-ONLY for this wiki**, structurally — closed SaaS + multi-view capture pipeline + VR/AR distribution surface all miss the locally-runnable / generated-from-prompt / social-media-clip charter
- **Volumetric persona is a 2027–2028 horizon**, not a build-track tool today — but worth tracking because Karl Kani is the first commercial 4DGS deployment at a fashion-adjacent surface
- **Wiki-graph hygiene**: even REFERENCE-ONLY cross-routes get full landscape pages when they earn a slot; one-line stubs are an architectural artifact of fresh routing, not a permanent state

---

## [2026-05-17] deepen | Type-E close — world-models-video-generation.md expanded 97 → ~700 words

Closed one of the two Type-E thin concept pages. The expansion synthesizes from @sources/sana-wm-minute-scale-world-model.md (deep-read) — the workspace's first ingested world-model paper — into a proper concept-page treatment.

### Page touched (1) + backlinks updated (3)

- `wiki/concepts/world-models-video-generation.md` — narrative grew from 1 paragraph to 5 sections: (1) **Working definition** with the three properties separating a world model from a clip generator (action conditioning, long-horizon-native training, scene-identity preservation under revisit); (2) **Distinction-from-clip-generators table** with 5 axes (control input, native horizon, output relation, re-entry consistency, deployment); (3) **Architectural commitments** — hybrid attention, dual-rate action conditioning, two-stage refinement, metric-scale pose annotation, high-compression video codec; (4) **2026 landscape** — SANA-WM open + LingBot-World / HY-WorldPlay industrial; (5) **Build-track relevance** for persona ops (interactive personas vs canned clips, single-GPU minute-scale feasibility at RTX 5090, persona consistency under revisit); (6) **Open horizon** (richer action signals, single-photo entry, recipe transferability). 3 new frontmatter `related:` entries (concepts/hybrid-linear-attention, sources/video-generation-survey-2026, entities/models/ltx-2) closing the bidirectional graph.

### Bidirectional backlinks added (3)

- `wiki/concepts/hybrid-linear-attention.md` — added world-models-video-generation.md as canonical use case
- `wiki/entities/models/ltx-2.md` — added world-models-video-generation.md noting LTX-2's role as the SANA-WM codec layer
- `wiki/sources/video-generation-survey-2026.md` — added world-models-video-generation.md as the adjacent page-family entry point

### Lint / gap-detect state after deepen

- 0 hard errors (bidirectional cleanly closed)
- Type-E: 2 → **1** (only `concepts/2026-05-13_gracia-ai-volumetric-video.md` at 86 words remains; needs web research on gracia.ai itself rather than synthesis from already-loaded sources)

### Decisions encoded

- **World model is an axis, not a model class** — a clip generator can adopt camera or audio conditioning without becoming a world model; the *native* long-horizon + explorability commitments are what matter
- **Hybrid attention is the canonical 2026 long-horizon recipe** — pure linear loses long-range recall; pure softmax is quadratic; periodic-softmax-interleaved-with-linear is the convergent solution
- **Action conditioning needs dual-rate** — temporal VAE compression destroys sub-stride action signal; latent-rate + raw-frame conditioning is the canonical fix
- **Build-track relevance is forward-looking** — interactive personas (DM-driven camera navigation of a persona-rendered scene) is the structurally-different use case vs. canned 5–10s clips; consumer-hardware feasibility starts arriving at RTX 5090

---

## [2026-05-17] backfill | ROADMAP.md synced with May 13–17 work

ROADMAP was stale since May 11 — no W3/W4/W5 entries despite the audio-scope expansion (May 13), cross-wiki routing sweep (May 13–15), and lint-regression fix (May 17). Backfilled to match `wiki/log.md` authoritative timeline. Three new closed workstreams (W3 schema, W4 entities, W5 cross-wiki routing) + 4 new done-log entries (May 13 W3+W4 close-out, May 13–15 cross-wiki routing sweep, May 15 README six-wiki sync, May 17 lint CI fix). Backlog now surfaces the 4 currently-open follow-ups (33 stale Type-D tags, 2→1 Type-E thin pages, audio-pipeline runbook brief, W5 audio re-check).

---

## [2026-05-17] harden | wiki_lint.py strips YAML quotes (no more quote-reintroduction CI breaks)

Closes the recurring CI bug at the source. Two changes in [`scripts/wiki_lint.py`](scripts/wiki_lint.py):

1. **`parse_frontmatter()`**: new `strip_yaml_quotes()` helper strips a matching pair of surrounding `"..."` or `'...'` from every parsed value (related: list items, inline list items, scalars). Defensive against ingest pipelines that YAML-quote refs starting with `@` (a YAML reserved indicator).
2. **`CROSS_WIKI_RE`** (section 8 body scan): character class tightened from `[^\s\`)]+` to `[^\s\`)"']+` so body-text quoted refs like `"@osint-wiki/foo.md"` no longer pull the trailing quote into the resolved path.

Tested by re-quoting an `@osint-wiki` ref in `voicebox.md` and confirming lint stayed at 0 hard errors (then reverted the test edit). This bug class can no longer break CI from quote re-introduction alone — though authors should still write unquoted refs per workspace convention.

---

## [2026-05-17] fix | Lint CI green — unquoted remaining YAML-quoted cross-wiki refs (round 2)

Picked up where commit `0059ca7` left off (May 13). That commit unquoted 8 cross-wiki refs but 15 more snuck back into the graph during the K44/K45/SANA-WM/gracia.ai cross-wiki routing sweep (May 13–15). Lint baseline this session: **24 hard errors** (9 dangling internal + 15 cross-wiki dangling, all from the same root cause — YAML-quoted `@<alias>/...` refs in frontmatter that the regex-based `wiki_lint.py` parser doesn't strip).

### Root cause (confirmed in [`scripts/wiki_lint.py`](scripts/wiki_lint.py))

`parse_frontmatter()` is regex-based (no PyYAML dep). For `related:` list items it appends `s[2:].strip()` literally — quotes are kept inside the string. Then `is_cross_wiki_path_exists()` checks for `startswith(@<alias>/)` — but the value starts with `"@`, so the prefix doesn't match. Result: `cross_wiki_path` returns `None` → "local path, not found" → dangling.

Fix is to remove quotes entirely. Single-quotes don't help; only bare YAML scalars work.

### Files touched (9)

- `wiki/concepts/2026-05-13_gracia-ai-volumetric-video.md` — `cross-wiki-source:` unquoted
- `wiki/concepts/marketing-your-persona.md` — 5 `@seo-wiki/...` refs unquoted in `related:` (SEO wiki dir absent on this laptop → alias known but unresolvable → lint correctly skips)
- `wiki/entities/custom-nodes/ai-infra-guard.md` — `cross-wiki-source:` unquoted
- `wiki/entities/omnivoice.md` — `cross-wiki-source:` unquoted
- `wiki/entities/open-generative-ai.md` — `cross-wiki-source:` unquoted
- `wiki/entities/persona-ops/awesome-design-md.md` — 2 `@osint-wiki/...` refs unquoted in `related:`
- `wiki/entities/training-tools/czkawka.md` — `cross-wiki-source:` unquoted
- `wiki/entities/training-tools/how-to-train-your-gpt.md` — 2 `@osint-wiki/...` refs unquoted in `related:`
- `wiki/entities/voicebox.md` — `cross-wiki-source:` unquoted

### Lint state

- Before: 24 hard errors (9 dangling related: + 15 cross-wiki dangling)
- After: **0 hard errors**, all 70 cross-wiki references resolve correctly
- All 10 `@osint-wiki/...` targets verified present on this laptop
- 5 `@seo-wiki/...` targets correctly skipped (alias known via CLAUDE.md `Related Wikis` table, but `../SEO:GEO B&M Business/wiki/` directory absent on this laptop)

### Notes / open

- `wiki_lint.py` should probably strip surrounding quotes from parsed frontmatter values to harden against future re-introductions. Not done here — left as a follow-up improvement to the linter rather than a content fix
- 33 stale `[NEEDS VERIFICATION 2026-05-06/07]` tags (type-D) and 2 thin concept pages (type-E: `gracia-ai-volumetric-video.md` 86 words, `world-models-video-generation.md` 97 words) remain open as gap-detect findings; not blocking commits

---

## [2026-05-13] expand | Voice/audio W4 Tier 3 — 4 deferred entity pages (LivePortrait, Suno, Udio, Audio-Omni)

Closed out the W4 Tier 3 backfill — the deferred slate of secondary/cloud/research-future audio entities. Tier 3 covers (a) the **premium single-image lipsync** sibling (LivePortrait) that complements SadTalker, (b) the **closed-cloud music-gen** tier (Suno + Udio) for decision-matrix completeness alongside local ACE-Step / MusicGen, and (c) the **research-future** unified-audio horizon entry (Audio-Omni) for trajectory tracking. The earlier four T3 voice-model pages (XTTS-v2, Dia, Bark, ElevenLabs) were completed in the W4-T2 closeout session and indexed here for the first time.

### New entity pages (4) — W4 Tier 3

- **`entities/lipsync/liveportrait.md`** — LivePortrait (Kuaishou KwaiVGI, ECCV 2024); implicit-keypoint portrait animation with stitching module + eye/mouth retargeting + cross-identity transfer; MIT (verify); 512×512 output; the **premium-quality sibling to SadTalker** for single-image animation when sharper visual fidelity matters
- **`entities/music-models/suno.md`** — Suno (Suno AI closed cloud); text + lyrics → full song with vocals (3-4+ min); SFW-segment leader May 2026; **three blockers prevent NSFW use** — ToS content moderation + audio-fingerprint detection + ongoing RIAA litigation; Bark MIT lineage anchor (April 2023 → v3+ closed)
- **`entities/music-models/udio.md`** — Udio (ex-Google DeepMind closed cloud, April 2024); Suno's closest rival; **edge on production polish + complex genre** (orchestral, layered jazz, dense electronic); same NSFW + RIAA blockers; RIAA co-defendant (filed June 2024); positioned as Suno alternate for SFW parallel brands only
- **`entities/sfx-models/audio-omni.md`** — Audio-Omni (SIGGRAPH 2026); **research-future unified audio model** spanning sound + music + speech across understanding / generation / editing; not currently build-track; logged for horizon tracking + citation hygiene

### Bidirectional backlinks added (18 files / 40+ edges)

- `wiki/concepts/persona-audio-stack.md` — added 8 frontmatter `related:` + Relations entries (4 new T3 + earlier 4 voice-model T3s)
- `wiki/concepts/persona-legal-landscape.md` — added elevenlabs + suno + udio (legal/litigation exposure axis)
- `wiki/concepts/video-identity-inheritance.md` — added liveportrait (single-portrait → animation path)
- `wiki/entities/persona-ops/fish-speech.md` — added xtts-v2 + dia + bark + elevenlabs (voice-tier alternates)
- `wiki/entities/voice-models/chatterbox.md` — added xtts-v2 + dia + elevenlabs (voice-tier alternates)
- `wiki/entities/voice-models/cosyvoice2.md` — added xtts-v2 + dia + elevenlabs
- `wiki/entities/voice-models/bark.md` — added audio-omni (text-to-audio lineage)
- `wiki/entities/music-models/ace-step.md` — added suno + udio (cloud music alternates)
- `wiki/entities/music-models/musicgen.md` — added suno + udio
- `wiki/entities/sfx-models/stable-audio-open.md` — added audio-omni (research-future)
- `wiki/entities/sfx-models/audioldm.md` — added audio-omni
- `wiki/entities/sfx-models/tango-2.md` — added audio-omni + bark
- `wiki/entities/lipsync/sadtalker.md` — added liveportrait (single-image premium sibling)
- `wiki/entities/lipsync/latentsync.md` — added liveportrait
- `wiki/entities/lipsync/musetalk.md` — added liveportrait
- `wiki/entities/lipsync/wav2lip.md` — added liveportrait
- `wiki/sources/persona-ops-stack-2026.md` — added xtts-v2 + dia + elevenlabs
- `wiki/index.md` — added 4 voice-models rows (xtts-v2, dia, bark, elevenlabs) + 1 lipsync row (liveportrait) + 2 music-models rows (suno, udio) + 1 sfx-models row (audio-omni)

### Decisions encoded in Tier 3 pages

- **LivePortrait > SadTalker on quality, SadTalker > LivePortrait on simplicity** — for single-image talking-head: use SadTalker for prototyping + speed, LivePortrait when output sharpness matters for hero-shot social content
- **Suno + Udio = dead-end for NSFW persona-ops** — three independent blockers (ToS moderation, audio fingerprint, RIAA litigation); same dead-end shape as ElevenLabs (closed SaaS pattern). Local stack ACE-Step / MusicGen is the **only** build-track for monetized adult-track persona music
- **Bark MIT → Suno cloud lineage** — explicit trajectory anchor; documents the open-research → closed-cloud pivot pattern that ElevenLabs / Stability / Suno all share. Forecast signal for current MIT-open releases (Fish-Speech, Chatterbox, ACE-Step)
- **Audio-Omni is research-only watch-item** — explicit "not build-track today" with watch criteria for promotion (training-data license clarity + weights release + commercial-clean license confirmation)
- **CI fix shipped pre-T3**: commit 0059ca7 unquoted 8 `@osint-wiki/...` cross-wiki refs (YAML-quoted refs broke `wiki_lint.py` path normalization) + added supertonic / voicemode reciprocal backlinks to fish-speech. T3 work resumed cleanly on top of green CI.

### Lint state after Tier 3

Expected: 0 hard errors. T3 added 40+ backlink edges with full bidirectional coverage. Verify via `python3 scripts/wiki_lint.py`.

### CI commit context

Tier 3 picked up after commit **0059ca7** (CI fix, pushed) restored a green main. T3 backlink wiring + page writes were performed on top of green main without re-introducing any of the prior lint failures.

### Closed / Next

- **W4 closed** (T1 + T2 + T3) — voice/audio entity backfill complete across 7 canonical + 9 secondary + 8 deferred = 24 audio entities. All decision-matrix axes covered (real-time vs batch, single-image vs source-video, NSFW-friendly vs SFW-only, local vs cloud, MIT vs CC-BY-NC vs ToS-restricted)
- **README scope expansion** — companion update to mirror CLAUDE.md schema expansion (voice/audio scope, subtree announcement, cross-wiki table)
- **W5 deferred**: audio re-check on 2026-05-09–13 ingests for missed audio URLs (Tier 1 pages already cite primary sources; W5 is gap-closure on tangential mentions)

---

## [2026-05-13] expand | Voice/audio W4 Tier 2 — 9 secondary entity pages

Followed W3+W4-Tier-1 with the Tier 2 backfill: nine additional secondary entity pages covering the next-best alternates named (or implied) in @concepts/persona-audio-stack.md but previously without dedicated pages. Tier 2 deepens the decision-matrix coverage so the wiki can answer "which TTS / lipsync / foley model fits *this specific* operator constraint" without falling back to a generic recommendation.

### New entity pages (9) — W4 Tier 2

- **`entities/voice-models/indextts-2.md`** — IndexTTS-2 (Bilibili Index); ~1.7B; explicit emotion + duration control alongside zero-shot voice clone; ICASSP-2025 lineage; positioned as control-surface complement to Fish-Speech (emotion) and CosyVoice2 (latency)
- **`entities/voice-models/qwen3-tts.md`** — Qwen3-TTS (Alibaba Qwen team); multilingual zero-shot voice clone; Apache-2.0-style weights expected (verify per release); Alibaba/CosyVoice2 sibling for production multilingual persona DMs
- **`entities/voice-models/f5-tts.md`** — F5-TTS (SWivid); ~336M conditional flow-matching non-autoregressive; English-strong; code MIT / weights likely CC-BY-NC 4.0 (research-restricted); research baseline + English-prototyping pick
- **`entities/voice-models/chatterbox.md`** — Chatterbox (Resemble AI); ~500M MIT-licensed (code+weights) zero-shot voice clone; PerTH watermarking built-in; **cleanest commercial license in the voice tier**; smaller emotion-tag surface than Fish-Speech
- **`entities/voice-models/maskgct.md`** — MaskGCT (Amphion / CMU); ~1.1B masked-decode non-autoregressive TTS; multi-speaker strong; CC-BY-NC weights likely (research-restricted); academic flagship in Amphion stack
- **`entities/lipsync/wav2lip.md`** — Wav2Lip (Rudrabha / IIIT-H, ACM MM 2020); SyncNet-supervised GAN baseline; **research-only weights** (license blocker for monetized use); 96×96 face region; sync-accuracy + lowest VRAM + widest tutorial coverage; Easy-Wav2Lip / Wav2Lip-HD / Wav2Lip-288 forks documented
- **`entities/lipsync/sadtalker.md`** — SadTalker (OpenTalker, CVPR 2023); ExpNet (audio → 3DMM expression) + PoseVAE (head pose) + 3DMM face renderer; **single portrait + audio → talking-head video with generated head motion** (no source video needed); pairs with LatentSync final-pass for hero-shot
- **`entities/sfx-models/audioldm.md`** — AudioLDM / AudioLDM 2 (CVSSP Surrey, ICML 2023); pioneer text-to-audio LDM; AudioLDM 2 adds GPT-2 prompt conditioner + AudioMAE for cross-modal coverage (speech+SFX+music); 16 kHz output; CC-BY-NC weights likely (research-restricted); academic precursor to Stable Audio Open / Tango 2
- **`entities/sfx-models/tango-2.md`** — Tango 2 (Declare-Lab SUTD); FLAN-T5 + LDM + DPO on Audio-Alpaca preference dataset; **best text-prompt alignment** in the SFX layer for instruction-style prompts; 16 kHz, ~10s; CC-BY-NC-SA weights likely (research-restricted); researchy specialist complement to Stable Audio Open production primary

### Bidirectional backlinks updated (8 files)

- `wiki/concepts/persona-audio-stack.md` — added 9 new related: entries + 9 Relations entries
- `wiki/entities/persona-ops/fish-speech.md` — added 5 voice-clone alternate backlinks (indextts-2, qwen3-tts, f5-tts, chatterbox, maskgct)
- `wiki/entities/voice-models/cosyvoice2.md` — added 3 voice-tier alternate backlinks (indextts-2, qwen3-tts, chatterbox)
- `wiki/concepts/model-selection-workflow.md` — added indextts-2 + chatterbox decision-matrix backlinks
- `wiki/sources/persona-ops-stack-2026.md` — added 3 backlinks (qwen3-tts, f5-tts, maskgct)
- `wiki/entities/lipsync/latentsync.md` — added wav2lip + sadtalker backlinks
- `wiki/entities/lipsync/musetalk.md` — added wav2lip + sadtalker backlinks
- `wiki/entities/uis/comfyui.md` — added wav2lip backlink
- `wiki/concepts/video-identity-inheritance.md` — added sadtalker backlink (single-portrait → talking-head path)
- `wiki/entities/sfx-models/stable-audio-open.md` — added audioldm + tango-2 alternate backlinks
- `wiki/entities/lipsync/wav2lip.md` — added sadtalker bidirectional fix
- `wiki/entities/sfx-models/audioldm.md` — added tango-2 bidirectional fix
- `wiki/index.md` — added 5 Voice models + 2 Lipsync + 2 SFX/foley rows under existing subsections

### Decisions encoded in Tier 2 pages

- **Chatterbox MIT (both code + weights)** is the **cleanest commercial-license voice clone** in May 2026 — flagged as the license-clean fallback when Fish-Speech weights-license posture is uncomfortable for high-revenue persona ops
- **Wav2Lip original-repo weights = research-only** — license blocker explicit; monetized persona content must use LatentSync (Apache 2.0 verify) or MuseTalk (MIT). Some community forks may relicense; verify per-fork
- **MaskGCT / F5-TTS / AudioLDM / Tango 2** all flagged as **CC-BY-NC-class research-restricted** weights — research / prototyping / baseline use only; build-track commercial primary is Fish-Speech (operator-controlled), CosyVoice2 (Apache 2.0), Chatterbox (MIT), Stable Audio Open (<$1M ARR free)
- **SadTalker is the photo-to-talking-head pick** — only model in the lipsync tier that doesn't need a source video; pairs well with LatentSync final-pass for hero-shot quality
- **IndexTTS-2's emotion + duration control** distinguishes it from CosyVoice2 (latency-focused) and Fish-Speech (50+ emotion tags but less explicit duration control) — the "control surface" specialist for narrative-driven persona voice work

### Lint state after Tier 2

Expected: pre-W4-T2 baseline (18 hard errors / 2 bidirectional gaps post-T1) maintained or improved. Tier 2 added 13 net backlink edges with full bidirectional coverage, so no new gaps should register. Will verify via `python3 scripts/wiki_lint.py`.

### Next (W4 Tier 3 + W5)

Deferred:
- **W4 Tier 3** (~8 pages, optional): XTTS-v2 (Coqui legacy reference), Dia, LivePortrait, ElevenLabs (research-layer for SFW comparison), Suno (closed cloud), Udio (closed cloud), Bark, Audio-Omni
- **W5 audio re-check** on recent ingests (2026-05-09–13) — confirm no audio URLs missed in prior source pages

---

## [2026-05-13] expand | Voice/audio scope (W3 schema + W4 Tier 1 entities)

User requested scope expansion: voice/audio generation alongside image+video generation, plus backfill of recently-missed audio research links. Executed W3 (CLAUDE.md schema patch) + W4 Tier 1 (seven canonical entity pages named in @concepts/persona-audio-stack.md but previously without their own pages).

### Schema patch — CLAUDE.md (W3)

- Title: "Image Generation Research Workspace" → "Image + Voice/Audio Generation Research Workspace"
- Purpose section: expanded from image-only to image / video / voice & audio / persona-ops
- Raw sources, wiki layer, and folder layout descriptions: voice/lipsync/music/SFX models referenced; legacy `notes/` reference removed (folder deleted 2026-05-11)
- New entity subtrees announced in Folder layout: `entities/voice-models/`, `entities/lipsync/`, `entities/music-models/`, `entities/sfx-models/`
- Page-type quick reference: extended entity catalog
- Related Wikis: `image-gen-wiki` description updated (backwards-compatibility noted)
- Distribution rules: local audio pipeline target added
- Phase-0 audit pattern: four new domain-specific failure-mode categories (voice/TTS, lipsync, music gen, SFX/foley)

### New entity pages (7) — W4 Tier 1

- **`entities/voice-models/cosyvoice2.md`** — CosyVoice 2 (FunAudioLLM/Alibaba); Apache 2.0, 0.5B streaming TTS, ~150 ms latency; chunk-aware causal flow matching; vLLM integration; positioning vs Fish-Speech (latency vs emotion-control)
- **`entities/voice-models/kokoro.md`** — Kokoro-82M (hexgrad); Apache 2.0, 82M StyleTTS2-LJSpeech-derived; preset voices only (no cloning); TTS engine inside voicemode MCP; Core ML accelerated on M-series
- **`entities/lipsync/latentsync.md`** — ByteDance audio-conditioned latent diffusion via SD VAE + Whisper + SyncNet supervision; v1.6 at 512×512 (fixes 1.5 blurriness); arXiv:2412.09262; primary quality-first lipsync pick
- **`entities/lipsync/musetalk.md`** — Tencent TMElyralab; MIT; latent-space inpainting (NOT diffusion); 30+ FPS real-time; 256×256 face region; pairs with MuseV for full virtual-human stack; canonical real-time / batch-throughput pick
- **`entities/music-models/ace-step.md`** — ACE Studio + StepFun; Apache 2.0, 3.5B; diffusion + Sana DCAE + linear transformer; full songs in <2s on A100; v1.5 supports Mac/AMD/Intel/CUDA; **promoted to primary local music gen** for monetized persona ops
- **`entities/music-models/musicgen.md`** — Meta FAIR AudioCraft; **code MIT / weights CC-BY-NC 4.0** (license split); autoregressive transformer over EnCodec tokens; sizes 300M/1.5B/3.3B + melody/style variants; **demoted to research-only** (commercial-use blocker via weight license); melody-conditioning is unique capability
- **`entities/sfx-models/stable-audio-open.md`** — Stability AI; 1.21B latent diffusion + T5; Stability Community License (commercial use free under $1M ARR); up to 47 s stereo @ 44.1 kHz; CC-licensed training corpus; dual-use Layer 3+4 (short music loops + foley)

### Subtrees

- **New `wiki/entities/voice-models/`** (2 pages: cosyvoice2, kokoro)
- **New `wiki/entities/lipsync/`** (2 pages: latentsync, musetalk)
- **New `wiki/entities/music-models/`** (2 pages: ace-step, musicgen)
- **New `wiki/entities/sfx-models/`** (1 page: stable-audio-open)

### Backlinks (12 page-touches)

- @concepts/persona-audio-stack.md (added all 7 new entities — the central hub)
- @entities/persona-ops/fish-speech.md (added cosyvoice2, kokoro, latentsync, musetalk)
- @entities/persona-ops/voicemode.md (added kokoro)
- @concepts/persona-ops-stack.md (added cosyvoice2)
- @concepts/model-selection-workflow.md (added cosyvoice2, kokoro)
- @sources/persona-ops-stack-2026.md (added cosyvoice2, latentsync, musetalk, ace-step, stable-audio-open)
- @entities/uis/comfyui.md (added latentsync, musetalk)
- @concepts/video-identity-inheritance.md (added latentsync, musetalk)
- @entities/models/wan-2-2.md (added latentsync)
- @entities/models/hunyuanvideo-1-5.md (added latentsync)
- @concepts/persona-content-cadence.md (added ace-step)
- @concepts/persona-monetization-models.md (added musicgen)

### Decision notes (build-track impact)

- **ACE-Step v1.5 supersedes MusicGen as the primary local music recommendation** for persona ops — MusicGen's CC-BY-NC 4.0 weights block monetized commercial use; ACE-Step's Apache 2.0 weights are clean.
- **Stable Audio Open dual-use** for both Layer 3 (short music loops 10-30s for Reels/TikTok background) and Layer 4 (foley/SFX) per @concepts/persona-audio-stack.md; full songs still route to ACE-Step.
- **LatentSync vs MuseTalk** is a quality-vs-speed split: LatentSync for hero-shot final-pass posts (512×512, batch), MuseTalk for real-time avatars + batch throughput (256×256, 30+ FPS).

### Index

- `wiki/index.md` Entities section: 4 new subsections added (Voice models / Lipsync / Music models / SFX/foley models) with 7 new rows total.

### Pending follow-ups

- **W4 Tier 2** (~8 pages): IndexTTS-2, Qwen3-TTS, F5-TTS, MaskGCT, Chatterbox, Wav2Lip, SadTalker, AudioLDM, Tango 2
- **W4 Tier 3** (~8 pages, defer): XTTS-v2, Dia, LivePortrait, ElevenLabs (research-layer), Suno, Udio, Bark, Audio-Omni
- **W5 audio re-check** on recent sources (verify no audio URLs missed in 2026-05-09–13 ingests)

## [2026-05-11] migrate | Path A step 5 — legacy notes/ → wiki (close-out)

Path A step 5 (the deferred notes-migration step from the HEAVY-mode upgrade) is now complete. All three legacy LIGHT-mode notes files removed from the workspace; wiki coverage verified end-to-end.

- **`notes/models-catalog.md`** (13.5 KB, 60 lines) — fully redundant. All 17 models referenced (Pony V6/V7, Illustrious XL, NoobAI-XL, Anima, FLUX.1 Dev/Schnell/Pro, FLUX.2 Klein/Dev, SD3.5, SDXL fine-tunes, Z-Image Turbo / Zeta Chroma, Qwen-Image-2512, ERNIE-Image, Playground v3, Kwai Kolors, PixArt-Σ, HunyuanVideo 1.5) have dedicated `wiki/entities/models/*.md` pages from Path A step 2. Specific model details (Chenkin Noob v.03, NoobAI-XL-XIN, FLUX-UNCENSORED-Merged, Chroma1-HD, SNOFS, Cosmos-Predict, expand-PE) all spot-confirmed in wiki. **Deleted** via `git rm`.
- **`notes/hardware-optimization.md`** (4.1 KB, 33 lines) — fully redundant. VRAM tiers, quantization landscape (FP16/FP8/GGUF/Nunchaku), Apple Silicon (MPS + Draw Things), and multi-GPU + cloud fallbacks all covered in `wiki/entities/hardware/gpu-guide.md` (186 lines) + `wiki/entities/hardware/mac-studio.md` (103 lines). **Deleted** via `git rm`.
- **`notes/frameworks-tools.md`** (1.8 KB, 21 lines) — partially redundant. IPAdapter Plus → @entities/adapters/ip-adapter.md ✓, Kohya sd-scripts → @entities/training-tools/kohya-sd-scripts.md + kohya-ss-gui.md ✓. **Two genuine gaps closed by new pages**: ComfyUI-Impact-Pack and ComfyUI-BMAB — previously embedded only as rows in @entities/uis/comfyui.md's custom-node table. **Deleted** via `git rm`.

### New pages (2)

- **`wiki/entities/custom-nodes/impact-pack.md`** — ADetailer equivalent for ComfyUI; face/hand detection (YOLO + SAM) + detailer KSamplers; install path; failure modes (detector model mismatch, over-detailing, VRAM amplification); Apple Silicon (MPS) viability note. Sibling repo (Inspire-Pack) called out. Bidirectional backlinks added on 7 referring pages.
- **`wiki/entities/custom-nodes/bmab.md`** — Grounding-DINO-based hand/limb repair; open-vocab targeting via text prompts vs Impact-Pack's fixed-vocab YOLO. Pair pattern: Impact-Pack faces + BMAB limbs. Repo owner alias flagged `[NEEDS VERIFICATION 2026-05-11]` due to `port090401` (current) vs `portu-sim` (legacy notes reference) discrepancy. Bidirectional backlinks added on 4 referring pages.

### Subtree

- **New `wiki/entities/custom-nodes/`** subtree established (consistent with `CLAUDE.md` example pattern `entities/custom-nodes/ipadapter-plus.md`). Currently 2 pages; expected future additions catalogued in `wiki/index.md` Custom Nodes section.

### Backlinks (11 page-touches)

- @entities/uis/comfyui.md (added both new pages)
- @entities/hardware/gpu-guide.md (added both)
- @concepts/two-pass-generation-workflow.md (added both)
- @concepts/persona-consistency-methods.md (added both)
- @runbooks/runpod-comfyui-setup.md (Impact-Pack only)
- @runbooks/day-1-checklist-for-friend.md (Impact-Pack only)
- @runbooks/beginner-guide-to-persona.md (Impact-Pack only)

### Index

- `wiki/index.md` Custom Nodes section: replaced placeholder "no pages yet" with two new rows. Wiki page count: 106 → 108.

### Result

- Wiki state: 108 pages, 0 hard errors, 0 gap-detect findings, lint clean.
- `notes/` folder is empty and can be removed entirely; deferred until next session for review.
- W1 Path A back-fill **now end-to-end complete on all 5 substantive steps** (1+2+3+4+5+6 + verification A-E). Closes the final lower-priority backlog item from the HEAVY-mode upgrade.

## [2026-05-11] deepen | persona-ops-workflow.md (phase timing + cross-link densification)

- `wiki/concepts/persona-ops-workflow.md` updated: fixed "4-phase lifecycle" inconsistency (now "4-phase launch + ongoing-ops lifecycle"); harmonized Phase IV label ("Platform Onboarding" everywhere); rewrote Relations @mentions section to align with frontmatter `related:` (now covers all 23 referenced pages); added cross-link to `briefs/2026-05-07_persona-end-to-end-runbook.md` as the integration brief.
- New **Phase Timing & Sequencing** subsection — approximate single-operator timeline (~60–90 days cold-start to launch) with per-phase duration, blocking dependencies, and overlap windows; common timeline traps (skipping Phase II GEO seeding, over-investing Phase III before Phase I verified, Phase IV KYC delays).
- 6 bidirectional backlinks added: `concepts/persona-failure-modes.md`, `concepts/persona-content-cadence.md`, `concepts/persona-monetization-models.md`, `concepts/persona-payment-rails.md`, `entities/personas/aitana-lopez.md`, `sources/persona-monetization-2026.md` — each now lists `persona-ops-workflow.md` in its `related:` + Relations.
- Cleanup: `persona-payment-rails.md` had two duplicate entries (`persona-legal-landscape.md`, `persona-ops-stack.md`) — collapsed.
- Lint: 0 hard errors, 0 gap-detect findings. Wiki state: 106 pages.

## [2026-05-09] create | Persona audio stack concept page

- Created `wiki/concepts/persona-audio-stack.md` — comprehensive four-layer audio pipeline: voice cloning (Fish-Speech S2 Pro, CosyVoice2, IndexTTS-2), lipsync (LatentSync, MuseTalk, Wav2Lip), music generation (ACE-Step 1.5, MusicGen, Stable Audio Open), sound effects (Stable Audio Open, AudioLDM, Tango 2)
- Integration architecture: n8n orchestration + FFmpeg muxing + ComfyUI API calls
- Hardware requirements table per audio layer; 4090 (24 GB) fits full audio stack
- Added bidirectional backlinks from 11 referenced pages
- Updated `wiki/index.md` concepts section

## [2026-05-09] create | RunPod ComfyUI setup runbook

- Created `wiki/runbooks/runpod-comfyui-setup.md` — RunPod-specific quickstart for custom node installation, model downloads, restart gotchas, and stack verification
- Added bidirectional backlinks from `wiki/entities/uis/comfyui.md`
- Updated `wiki/index.md` runbooks section

## [2026-05-06] init | HEAVY-mode wiki layer scaffolded

Workspace was upgraded from LIGHT mode (notes/ + briefs/ only) to HEAVY mode. Empty `wiki/` ready for first ingest pass. Existing `notes/` (3 files) and `briefs/` (5 files) preserved as-is; migration to wiki/ deferred.

### Created

- `wiki/index.md` — content-oriented catalog skeleton
- `wiki/log.md` — this file
- `wiki/sources/`, `wiki/entities/`, `wiki/concepts/` — empty subfolders with `.gitkeep`
- `scripts/preingest_check.py`, `scripts/wiki_lint.py`, `scripts/wiki_gap_detect.py` — verbatim ports from 3D-printing workspace (which had verbatim ports from OSINT)
- `prompts/` — consolidated existing prompts: `deep-research-prompt.md` (moved from root), `case-studies-research-prompt.md` / `ops-stack-research-prompt.md` / `persona-consistency-research-prompt.md` / `video-gen-research-prompt.md` (moved from `research to be indexed/prompts/`)
- `ROADMAP.md`, `LESSONS.md`, `hot.md` — meta files
- `.env.example` — env-var template
- `.gitignore` — full HEAVY-mode pattern (raw-sources/, briefs/, outputs/, .playwright-mcp/, hot.md, .env, OS/Python cruft)

### Updated

- `CLAUDE.md` — domain-rewritten from LIGHT (75 lines) to HEAVY schema (full operations / page format / lint / Phase-0 audit / session-start ritual sections)

### Pending

- First ingest pass on the 10 PDFs in `research to be indexed/` (after triage; many appear off-topic for uncensored image gen)
- Migration of legacy `notes/` content into `wiki/entities/` (deferred until next-touch or proactive migration sprint)
- Back-fill of `wiki/sources/` from the 5 docx originals in `research to be indexed/processed/` (which became the existing briefs)

---

## [2026-05-06] ingest | UniReasoner: LLMs are Universal Reasoners for Visual Generation

First wiki ingest. Source: Ren et al. (Apple + Johns Hopkins), arXiv:2605.04040v1, deep-read 14 pages.

Inbox triage decision: of the 10 PDFs dropped 2026-05-06, the only one directly on-topic for uncensored image gen is the UniReasoner paper. Newest-by-mtime (organoid segmentation) was off-topic and deferred. Other 8 PDFs remain in `research to be indexed/` pending further triage.

### Created

- `wiki/sources/unireasoner.md` — full source page; deep-read; maturity: validated
- `wiki/concepts/understanding-generation-gap.md` — concept page; the prompt-image-mismatch asymmetry in unified models; maturity: draft
- `wiki/concepts/draft-evaluate-diffuse-pipeline.md` — concept page; the three-stage pipeline; maturity: draft
- `wiki/concepts/llm-as-image-conditioning.md` — concept page; four roles for LMs in T2I (encoder → rewriter → reasoner); maturity: draft
- `wiki/entities/models/sana.md` — entity stub; UniReasoner's diffusion backbone; maturity: draft
- `wiki/entities/models/bagel.md` — entity stub; canonical understanding-generation-gap example; maturity: draft
- `wiki/entities/models/janus-pro.md` — entity stub; DeepSeek unified model; maturity: draft
- `wiki/entities/models/blip3-o.md` — entity stub; fully-open unified family; maturity: draft
- `wiki/entities/models/flux.md` — thin entity stub crosslinking notes/models-catalog.md §1.2; full migration deferred to W1

### Updated

- `wiki/index.md` — added 5 model entries, 3 concept entries, 1 source entry. ⚠ markers on stubs.
- `wiki/log.md` — this entry.

### Archived

- `research to be indexed/Large Language Models are Universal Reasoners for Visual Generation.pdf` → `raw-sources/` (created the directory; first archive there).

### Pages touched

10 (1 source + 3 concepts + 5 entities + 1 index update). Within the 3-15-pages-per-ingest range mandated by `CLAUDE.md`.

### Follow-ups opened

- Several entity stubs carry `[NEEDS VERIFICATION 2026-05-06]` flags on local-runtime / open-weights / NSFW-profile questions for SANA, BAGEL, Janus-Pro, BLIP-3o. Resolve via Hugging Face / model-card lookups in a future session.
- The source page asks `[NEEDS VERIFICATION 2026-05-06]` whether UniReasoner code/weights ship publicly — track Apple/JHU release cadence.
- `notes/models-catalog.md` §1.2 (FLUX) ready for full migration to per-version entity pages — `flux.md` stub is a placeholder until then.

---

## [2026-05-06] ingest | Synthetic Character Consistency Survey (back-fill)

Path A step 1 — back-fill of the persona-consistency deep-research docx (`research to be indexed/processed/Synthetic Character Consistency Survey.docx`, 33 KB) into structured wiki pages. The docx had previously been synthesised into `briefs/persona-consistency.md` (LIGHT-mode era); now back-filled into `wiki/sources/` + supporting concept and entity pages.

Preingest check passed: 5 docx in processed/ all NEW (only unireasoner indexed previously); zero collisions.

### Created

- `wiki/sources/synthetic-character-consistency-survey.md` — full source page; deep-read; maturity: validated; 6-section synthesis + identity-adapter taxonomy table + 2026 LoRA training recipes + NSFW-specific failure modes
- `wiki/concepts/persona-consistency-methods.md` — umbrella concept page; four-axis framework (synthesis / identity injection / multi-angle dataset / cross-base & video carry); decision tree for "which method when"; maturity: validated
- `wiki/concepts/lora-taxonomy.md` — LoRA / LoCon / LoHA / LoKr / DoRA / LyCORIS taxonomy; LoKr (factor=4) consensus for character isolation; per-base optimiser recipes; trainer support matrix; maturity: validated
- `wiki/entities/adapters/ip-adapter.md` — Tencent ARC + h94 family page (base, Plus, FaceID, FaceID-Plus-V2, FaceID-Portrait); NSFW failure mechanism (semantic conflict on clothed-reference + nude-prompt); maturity: draft
- `wiki/entities/adapters/pulid.md` — PuLID family page (PuLID, PuLID-FLUX-v0.9.1, PuLID-Flux II); modal 2026 FLUX face adapter; documented skin-tone drift, model-pollution, hairstyle copy-paste; maturity: draft
- `wiki/entities/adapters/instantid.md` — InstantX dual-signal (embedding + landmark ControlNet) SDXL adapter; more colour-stable than PuLID; SDXL only; maturity: draft
- `wiki/entities/adapters/consistentid.md` — TPAMI 2026 multi-image attribute-decoupled SDXL adapter; per-region (eyes/nose/mouth/contour/hair) embeddings; maturity: draft
- `wiki/entities/adapters/infinite-you.md` — ByteDance FLUX-native identity adapter, ICCV 2025 Highlight; multi-aspect (cross-pose / cross-age); maturity: draft
- `wiki/entities/adapters/photomaker-v2.md` — TencentARC stacked-ID embedding SDXL adapter; aging/styling preservation niche; SDXL only; maturity: draft
- `wiki/entities/training-tools/kohya-sd-scripts.md` — canonical CLI training suite (kohya-ss); covers SD1.5/SDXL/Pony/Illustrious/NoobAI/FLUX, Wan/Hunyuan via Musubi sibling project; AdamW8bit @ 5e-5 default for FLUX; maturity: draft
- `wiki/entities/training-tools/ai-toolkit.md` — Ostris FLUX-first trainer, YAML config, Modal/Replicate hosted-bridge; FLUX.2 Klein 9B ~30 min on 4060 Ti benchmark; maturity: draft
- `wiki/entities/training-tools/onetrainer.md` — Tk-GUI trainer with strongest 8 GB VRAM FLUX recipe (Adafactor + LoRA+ + Q4); native DoRA; maturity: draft

### Updated

- `wiki/index.md` — added 1 source row, new "Adapters (identity injection)" subsection with 6 entries, 3 training-tool rows, 2 concept rows. Updated "other expected" follow-up lists to reflect the next likely additions (CharaConsist, FLUX.1 Redux, FLUX.2 Klein 9B face-swap, Musubi Tuner, FluxGym).
- `wiki/log.md` — this entry.

### Archived

- Source docx remains in `research to be indexed/processed/Synthetic Character Consistency Survey.docx` per legacy convention. Decision to consolidate `processed/` → `raw-sources/` deferred (tracked in `ROADMAP.md` open decisions).

### Pages touched

12 (1 source + 2 concepts + 9 entities + 1 index update + 1 log update). Within the 3-15-pages-per-ingest range. The umbrella concept page (`persona-consistency-methods.md`) and the source page reference all 9 entity stubs, satisfying the "always link back to source" rule and producing fully bidirectional `related:` graphs.

### Follow-ups opened

- All 6 adapter stubs and 3 training-tool stubs carry `[NEEDS VERIFICATION 2026-05-06]` flags on Apple Silicon (MPS) viability / VRAM tier / 2026-current release status. Best resolved via Hugging Face / GitHub release-page lookups + Playwright sweep on RunComfy in a single batched session.
- Adapters not yet stubbed: CharaConsist (ICCV 2025), FLUX.1 Redux, FLUX.1 Kontext, FLUX.2 Klein 9B face-swap, Hyper LoRA. Likely fold into a second persona-consistency-back-fill ingest.
- Trainers not yet stubbed: kohya_ss GUI, Musubi Tuner, FluxGym, Diffusion-Pipe-UI, Replicate ostris trainer.
- Concept pages not yet created from this docx: character-dna-templates, likeness-collision-verification, reference-plus-lora-stacking, multi-angle-dataset-prep, video-identity-inheritance. Same back-fill path.
- Cross-link debt: `entities/models/flux.md` references PuLID and IP-Adapter as future stubs; now that those exist, the FLUX page should be updated with bidirectional `related:` to the new adapter pages on next-touch.

---

## [2026-05-06] ingest | Synthetic Character Consistency Survey — Path A step 4 (continuation)

Persona-consistency back-fill continuation. Same source docx as step 1 (`research to be indexed/processed/Synthetic Character Consistency Survey.docx`); fills the remaining adapter / training-tool / concept stubs the step-1 ingest deferred.

### Created

- `wiki/entities/adapters/characonsist.md` — Murray-Wang ICCV 2025 training-free character consistency; attention-manipulation at inference; maturity: draft
- `wiki/entities/adapters/flux-redux.md` — BFL FLUX.1 image-variation / composition adapter; dual-node stack with PuLID II; maturity: draft
- `wiki/entities/adapters/flux-kontext.md` — BFL FLUX.1 prompt-driven image-edit; canonical hair-override / outfit-iteration / Character Turnaround Sheet LoRA backbone; maturity: draft
- `wiki/entities/adapters/flux2-klein-9b-faceswap.md` — multi-pass NSFW pipeline using FLUX.2 Klein 9B as post-generation face-swap engine; mitigation #3 for NSFW anatomy degradation; maturity: draft
- `wiki/entities/training-tools/kohya-ss-gui.md` — bmaltais Gradio frontend for kohya sd-scripts; modal community trainer GUI; maturity: draft
- `wiki/entities/training-tools/musubi-tuner.md` — kohya-ss video-LoRA sibling for Hunyuan / Wan 2.2 dual-expert / LTX; uv packaging + RAM-offload; maturity: draft
- `wiki/entities/training-tools/fluxgym.md` — Cocktailpeanut Pinokio FLUX-only GUI trainer; lowest-friction beginner path; maturity: draft
- `wiki/concepts/character-dna-templates.md` — XML-tag structured prompt schema; Identity Anchor system; per-base captioning conventions; maturity: validated
- `wiki/concepts/likeness-collision-verification.md` — PimEyes / FaceCheck.ID / AI Face Search stack; 70 % threshold; quarterly re-verification protocol; NCII compliance gate; maturity: validated
- `wiki/concepts/reference-plus-lora-stacking.md` — modal 2026 production pattern; 0.85 LoRA + 0.45 adapter strength balance; two-pass alternative; per-base recipe table; failure modes; maturity: validated

### Updated (bidirectional `related:` backlinks)

11 existing pages updated with backlinks to the new step-4 pages (closing 48 asymmetric edges flagged by `wiki_lint.py`):

- `wiki/sources/synthetic-character-consistency-survey.md` — added all 10 step-4 pages
- `wiki/concepts/persona-consistency-methods.md` — added all 10 step-4 pages
- `wiki/concepts/lora-taxonomy.md` — added kohya-ss-gui, musubi-tuner, fluxgym, reference-plus-lora-stacking
- `wiki/entities/adapters/ip-adapter.md` — added characonsist, flux2-klein-9b-faceswap, reference-plus-lora-stacking
- `wiki/entities/adapters/pulid.md` — added characonsist, flux-redux, flux-kontext, flux2-klein-9b-faceswap, reference-plus-lora-stacking
- `wiki/entities/adapters/instantid.md` — added characonsist, reference-plus-lora-stacking
- `wiki/entities/adapters/infinite-you.md` — added flux-redux
- `wiki/entities/models/flux.md` — added flux-redux, flux-kontext, flux2-klein-9b-faceswap (closes the cross-link debt flagged in step 1)
- `wiki/entities/training-tools/kohya-sd-scripts.md` — added kohya-ss-gui, musubi-tuner, fluxgym
- `wiki/entities/training-tools/ai-toolkit.md` — added kohya-ss-gui, musubi-tuner, fluxgym, flux2-klein-9b-faceswap
- `wiki/entities/training-tools/onetrainer.md` — added kohya-ss-gui, musubi-tuner, fluxgym

Plus:

- `wiki/index.md` — 4 new adapter rows, 3 new training-tool rows, 3 new concept rows. "Other expected" parentheticals trimmed (CharaConsist, FLUX.1 Redux/Kontext, FLUX.2 Klein 9B face-swap, kohya_ss GUI, Musubi Tuner, FluxGym, character-DNA, likeness-collision verification, reference + LoRA stacking all now exist).
- `wiki/log.md` — this entry.

### Pages touched

10 created + 12 meta updates (11 bidirectional + index) + log = 23 logical operations across 23 distinct files. The 10-new-pages count is the wiki growth signal; meta updates are bookkeeping. Within the spirit of the 3-15-pages-per-ingest rule (the 10-page back-fill is the substantive change).

### Lint state at end

- 31 indexed pages (was 21 after step 1; +10)
- 222 outbound edges (was 108 after step 1; +114)
- 0 orphans, 0 bidirectional gaps, 0 dangling related, 0 dangling @-paths, 0 cited-unread stubs, 0 frontmatter issues, 0 stale `[NEEDS VERIFICATION]` tags

### Follow-ups opened

- All 4 new adapter stubs and 3 new training-tool stubs carry `[NEEDS VERIFICATION 2026-05-06]` flags. Consolidate the verification sweep with the 14 stubs from step 1 — single batched session via Hugging Face / GitHub release pages / RunComfy / Bellingcat Toolkit.
- Concepts deferred to a future ingest: `multi-angle-dataset-prep` (Wan 2.2 I2V frame extraction, FLUX Kontext Character Turnaround Sheet LoRA, Mickmumpitz 3.8 96-angle pipeline), `video-identity-inheritance` (image-to-video as the inheritance pattern, First-and-Last-Frame interpolation, Wan 2.7 R2V multi-reference). Both fit naturally into Path A step 3 (video-models back-fill) when that source ingest lands.
- 2026 PimEyes pricing tiers — `[NEEDS VERIFICATION 2026-05-06]` on `concepts/likeness-collision-verification.md`. Subscription costs may have shifted; confirm before budgeting for ongoing quarterly re-verification.
- ComfyUI custom node for automatic PimEyes verification on every generation — community status unknown; would significantly reduce verification friction. Open question.
- The persona-consistency tree is now functionally complete for the survey docx. Next likely Path A step is step 2 (`Uncensored AI Image Generation Survey.docx` → ~12-20 image-model entity pages) or step 3 (video survey).

---

## [2026-05-06] ingest | Uncensored AI Image Generation Survey — Path A step 2 session 1

Largest single back-fill of the workspace so far. Source: `research to be indexed/processed/Uncensored AI Image Generation Survey.docx` (3 MB; 53k chars / 215 paragraphs). Plus the LIGHT-mode `notes/models-catalog.md` (60 lines), which was a flat redundant summary of the same docx and is implicitly absorbed by this ingest.

Ingest split: session 1 covers the Danbooru lineage + FLUX subset (this entry, 9 pages); session 2 will cover the Eastern Vanguard + remaining SDXL fine-tune umbrella + de-censoring concept (deferred). The split keeps each session within the 3-15-pages-per-ingest rule.

### Created (9 new pages)

- `wiki/sources/uncensored-image-generation-survey.md` — full source page; deep-read; maturity: validated. Documents the survey's dual architectural+geopolitical thesis (DiT pivot eliminating SDXL hallucinations; Eastern Apache-2.0 vs Western alignment-restrictive lab dichotomy), the 5-tier censorship framework, the model catalog overview, and citation density caveats. Carries 2 `[NEEDS VERIFICATION 2026-05-06]` flags (Pony V7 weights status — survey internal contradiction; HunyuanVideo censorship state).
- `wiki/concepts/censorship-tier-taxonomy.md` — concept page formalizing the 5-tier framework (Unbound / Completely Uncensored / Minimal / Partial-Architectural / Strict); per-tier de-censoring path matrix (LoRA injection vs abliteration vs TIES-Merging/DARE vs platform-clone); per-model tier assignment table for May 2026; maturity: draft (single-source).
- `wiki/entities/models/pony-v6.md` — Pony Diffusion V6 XL (AstraliteHeart, SDXL base); Completely Uncensored tier; score_9 quality-tag system documented; modal stylized NSFW base; 8 GB VRAM; maturity: draft.
- `wiki/entities/models/pony-v7.md` — Pony V7 (AuraFlow base, T5 encoder, native 1536×1536); weights-release status `[NEEDS VERIFICATION 2026-05-06]` (citation 7 says released; citation 8 says alpha-only); full-prose captioning (no score tags); maturity: draft.
- `wiki/entities/models/illustrious-xl.md` — OnomaAI Research SDXL fine-tune; 16,000+ artist-style + character-trait first-class conditioning; Danbooru 2023 dataset; studio-anime aesthetic peer to Pony V6; maturity: draft.
- `wiki/entities/models/noobai-xl.md` — Laxhar Lab Illustrious fine-tune via V-Prediction (vs SDXL's standard EPS-Prediction); Chenkin Noob v.03 + NoobAI-XL-XIN; community-consensus pinnacle of the SDXL anime era; maturity: draft.
- `wiki/entities/models/flux-1-dev.md` — FLUX.1 family consolidation page (Dev/Schnell/Pro 12B); 12B MMDiT + flow-matching + T5/CLIP encoders; FLUX-UNCENSORED-Merged / Chroma1-HD / SNOFS de-censoring path; AdamW8bit @ 5e-5 LoRA training; full quantization tier table (FP16 / FP8 / GGUF Q8/Q4 / Nunchaku-SVDQ int4); maturity: validated.
- `wiki/entities/models/flux-2-klein.md` — FLUX.2 Klein 9B / 4B distills; sub-second inference at 1024×1024; Klein 4B as the 8-13 GB DiT bridge; Klein 9B as the modal NSFW face-swap engine; multi-reference conditioning; maturity: draft.

### Updated (overhauled)

- `wiki/entities/models/flux.md` — overhauled from thin stub to umbrella hub. Added per-version navigation table; FLUX.2 Dev/Pro 32B inline section (no dedicated page — out of reach for most consumer hardware at 24 GB minimum); censorship overview cross-version; adapter ecosystem matrix (PuLID / InfiniteYou / Redux / Kontext / Klein 9B face-swap with FLUX.1 + FLUX.2 status); UniReasoner integration narrative. Resolves the W1 cross-link debt (the long-standing notes-migration TODO from step 1).

### Updated (bidirectional `related:` backlinks)

18 existing pages updated with backlinks to the new step-2 session-1 pages (closing 53 asymmetric edges flagged by `wiki_lint.py`):

- `wiki/concepts/character-dna-templates.md` — added 6 model backlinks (pony-v6, pony-v7, illustrious-xl, noobai-xl, flux-1-dev, flux-2-klein)
- `wiki/concepts/persona-consistency-methods.md` — added 6 model backlinks
- `wiki/concepts/lora-taxonomy.md` — added 5 (censorship-tier-taxonomy, pony-v6, pony-v7, flux-1-dev, flux-2-klein)
- `wiki/concepts/reference-plus-lora-stacking.md` — added 5 (flux umbrella, flux-1-dev, flux-2-klein, pony-v6, pony-v7)
- `wiki/sources/synthetic-character-consistency-survey.md` — added 3 (flux umbrella, flux-1-dev, flux-2-klein)
- `wiki/entities/training-tools/kohya-sd-scripts.md` — added 5 (pony-v6, pony-v7, illustrious-xl, noobai-xl, flux-1-dev)
- `wiki/entities/training-tools/ai-toolkit.md` — added 4 (flux umbrella, flux-1-dev, flux-2-klein, pony-v7)
- `wiki/entities/training-tools/onetrainer.md` — added 2 (pony-v6, flux-1-dev)
- `wiki/entities/training-tools/fluxgym.md` — added 2 (flux umbrella, flux-1-dev)
- `wiki/entities/training-tools/kohya-ss-gui.md` — added 1 (pony-v6)
- `wiki/entities/adapters/pulid.md` — added 3 (flux umbrella, flux-1-dev, flux-2-klein)
- `wiki/entities/adapters/ip-adapter.md` — added 2 (pony-v6, illustrious-xl)
- `wiki/entities/adapters/instantid.md` — added 1 (pony-v6)
- `wiki/entities/adapters/photomaker-v2.md` — added 1 (pony-v6)
- `wiki/entities/adapters/infinite-you.md` — added 2 (flux umbrella, flux-1-dev)
- `wiki/entities/adapters/flux-redux.md` — added 2 (flux-1-dev, flux-2-klein)
- `wiki/entities/adapters/flux-kontext.md` — added 2 (flux-1-dev, flux-2-klein)
- `wiki/entities/adapters/flux2-klein-9b-faceswap.md` — added 1 (flux-2-klein)

Plus 2 body-mention fixes:
- `wiki/concepts/censorship-tier-taxonomy.md` — converted forward-reference `@entities/models/anima.md` (deferred to session 2) to plain text
- `wiki/entities/models/noobai-xl.md` — converted `@notes/frameworks-tools.md` (legacy notes path) to plain text

Plus:

- `wiki/index.md` — added 1 source row (uncensored survey), 6 model rows (pony-v6, pony-v7, illustrious-xl, noobai-xl, flux-1-dev, flux-2-klein), 1 concept row (censorship-tier-taxonomy). Updated FLUX umbrella entry from "thin stub" to umbrella hub. Trimmed "other expected models" parenthetical to reflect session-2 scope.
- `wiki/log.md` — this entry.

### Pages touched

9 created + 1 overhauled + 18 backlink updates + 2 body-mention fixes + index + log = 32 file operations across 31 distinct files. The 9-new-pages count is the wiki growth signal; the umbrella overhaul plus 20 bookkeeping updates are the cluster-ingest tax (see `hot.md` precedent: "expect 30-50 asymmetric edges flagged on the first pass").

### Lint state at end

- 39 indexed pages (was 31; +8 net — 9 created, but the FLUX umbrella overhaul didn't add a new file)
- 374 outbound edges (was 222 after step 4; +152)
- 0 orphans, 0 bidirectional gaps, 0 dangling related, 0 dangling @-paths, 0 cited-unread stubs, 0 frontmatter issues, 0 stale `[NEEDS VERIFICATION]` tags

### Follow-ups opened

- **Path A step 2 session 2 (deferred)**: Anima, Z-Image Turbo, Zeta Chroma, Qwen-Image-2512, ERNIE-Image, Playground v3, Kwai Kolors, PixArt-Σ, SD3.5 deprecated note, SDXL fine-tune umbrella (Lustify / Juggernaut / BigAsp-v2.5 / Cyberrealistic). Plus a dedicated `de-censoring-techniques.md` concept page (FLUX-UNCENSORED-Merged / Chroma1-HD / SNOFS / abliteration / TIES-DARE merging). Plus optional `flux-2-dev.md` if 24 GB-tier workflows mature.
- All 6 new model entity stubs carry `[NEEDS VERIFICATION 2026-05-06]` flags. Notable: Pony V7 weights-release status (citation contradiction in survey itself); SVDQ / Nunchaku release status on FLUX.1 Dev; canonical Chroma1-HD / SNOFS hashes on CivitAI; FLUX.2 port status of PuLID II + InfiniteYou; ai-toolkit FLUX.2 LoRA training maturity; Klein 4B 8 GB VRAM claim quantization details. Best resolved as a single batched session via Hugging Face / GitHub release pages / Civitai (Playwright) / RunComfy node-status.
- Cited-unread stubs that the new model pages now reference but don't yet have pages for (legitimate forward-references — not flagged because they don't exist as files yet): Anima, Z-Image Turbo, Zeta Chroma, Qwen-Image, ERNIE-Image, PixArt-Σ, Kwai Kolors, SDXL-base. All scheduled for session 2.
- The persona-consistency adapter ecosystem (PuLID, InfiniteYou, Redux, Kontext, Klein 9B face-swap, IP-Adapter family, InstantID, ConsistentID, PhotoMaker V2, CharaConsist) is now fully cross-linked to the model layer for the FLUX.1, FLUX.2 Klein, Pony V6, Illustrious XL, NoobAI-XL hosts. This is the structural completeness milestone for the modern persona-consistency stack on FLUX-class hosts.
- 21 → 27 stubs flagged with `[NEEDS VERIFICATION 2026-05-06]` overall (14 from step 1 + 7 from step 4 + 6 new from step 2 session 1). Single batched verification sweep recommended after session 2 lands.

---

## [2026-05-06] ingest | Uncensored AI Image Generation Survey — Path A step 2 session 2

Path A step 2 second session — same source as session 1 (`research to be indexed/processed/Uncensored AI Image Generation Survey.docx`). Covers the **Eastern Vanguard** model layer + remaining **SDXL fine-tune umbrella** + dedicated **de-censoring-techniques** concept page. Completes the model-layer coverage of the survey docx — session 1's Danbooru lineage + FLUX subset plus this session's Eastern Vanguard + SDXL umbrella + concept now form the canonical May 2026 image-model landscape inside the wiki.

### Created (10 new pages)

- `wiki/concepts/de-censoring-techniques.md` — concept page formalizing the four mainstream techniques: LoRA injection (0.8-1.2 strength), abliteration (refusal-direction ablation, language-model lineage), weight merging (SLERP / TIES-Merging / DARE), prompt-engineering bypass (declining utility on alignment-restrictive bases). Per-tier applicability matrix. Hard wall: architectural censorship (FLUX-class distillation chains) blocks all four. Maturity: draft.
- `wiki/entities/models/anima.md` — Unbound-tier example; pre-alignment model preserved in archives; documented as the lower bound of the censorship spectrum and the "what unfiltered training actually looks like" reference. Maturity: draft.
- `wiki/entities/models/z-image-turbo.md` — Tencent Z-Image Turbo (S3-DiT 6B; Single-Stream Diffusion Transformer); native 1024×1024 fast inference; pairs with **Zeta Chroma** community fine-tune for de-censored output. Z-Image Turbo + Zeta Chroma collapsed into a single page (the survey treats the pair as one workflow node). Maturity: draft.
- `wiki/entities/models/qwen-image-2512.md` — Alibaba Qwen-Image-2512; 20B-class DiT; Eastern Vanguard photorealism with permissive licensing; ComfyUI integration via Musubi Tuner sibling tooling. Maturity: draft.
- `wiki/entities/models/ernie-image.md` — Baidu ERNIE-Image; Chinese-bilingual text encoder; documented but limited Western adoption. Maturity: draft.
- `wiki/entities/models/playground-v3.md` — Playground.com v3; Partial-Architectural censorship tier (artifacts-on-NSFW); included for landscape completeness of the censorship-tier table. Maturity: draft.
- `wiki/entities/models/kwai-kolors.md` — Kuaishou Kolors; Eastern Vanguard photorealism; Apache 2.0; competes with FLUX.1 Dev on photorealistic prompts. Maturity: draft.
- `wiki/entities/models/pixart-sigma.md` — PixArt-Σ; academic DiT precursor; historical importance for the DiT-pivot narrative; not the modal production base. Maturity: draft.
- `wiki/entities/models/sdxl-fine-tunes.md` — umbrella page for the realistic-photo SDXL fine-tune family: Lustify / Juggernaut / BigAsp-v2.5 / Cyberrealistic. Stack-with-Pony pattern documented (these inherit the SDXL base, so Pony LoRAs apply). Maturity: draft.
- `wiki/entities/models/sd3.md` — SD 3.5 deprecated note. Strict-tier alignment (CivitAI takedown loop); deliberately bypassed by Pony V7 via AuraFlow; documented for landscape completeness and as a cautionary tale. [RETRACTED] for production workflows.

### Updated (bidirectional `related:` backlinks)

14 existing pages updated with backlinks to the new step-2 session-2 pages (closing 69 asymmetric edges flagged by `wiki_lint.py`):

- `wiki/concepts/censorship-tier-taxonomy.md` — added 10 backlinks (de-censoring + 9 model entities; the censorship-tier framework now cross-links to every model in the May 2026 landscape)
- `wiki/sources/uncensored-image-generation-survey.md` — added 10 (de-censoring + 9 models; closing the source → entity coverage loop)
- `wiki/entities/models/flux.md` — added 8 (anima, z-image-turbo, qwen-image-2512, ernie-image, playground-v3, kwai-kolors, pixart-sigma, sdxl-fine-tunes, sd3 — FLUX umbrella now references every Western and Eastern peer for landscape navigation)
- `wiki/concepts/lora-taxonomy.md` — added 5 (de-censoring + sdxl-fine-tunes umbrella + Eastern models with documented LoRA-training maturity)
- `wiki/entities/models/flux-1-dev.md` — added 5 (de-censoring + 4 Eastern peers cross-referenced as workflow alternatives)
- `wiki/entities/models/illustrious-xl.md` — added 3 (de-censoring + sdxl-fine-tunes umbrella + 1 Eastern peer)
- `wiki/entities/models/noobai-xl.md` — added 3
- `wiki/entities/models/pony-v6.md` — added 3
- `wiki/concepts/reference-plus-lora-stacking.md` — added 2 (de-censoring + sdxl-fine-tunes — adapter+LoRA stack on the SDXL realistic-photo family)
- `wiki/entities/models/flux-2-klein.md` — added 2
- `wiki/entities/models/pony-v7.md` — added 1 (de-censoring; AuraFlow bypass narrative cross-ref)
- `wiki/entities/models/sana.md` — added 1 (sdxl-fine-tunes umbrella for landscape positioning)
- `wiki/entities/training-tools/musubi-tuner.md` — added 1 (qwen-image-2512; Musubi covers Qwen-Image LoRA training)
- `wiki/entities/training-tools/kohya-sd-scripts.md` — added 1 (sdxl-fine-tunes umbrella; Kohya is the canonical SDXL trainer)

The 3 new pages with the densest inbound — `de-censoring-techniques.md`, `z-image-turbo.md`, `qwen-image-2512.md` — also had their `related:` blocks topped up post-lint as part of normal cluster-ingest correction (the new-page side of asymmetric edges is closed at the same time as the existing-page side).

Plus:

- `wiki/index.md` — added 9 model rows (anima, z-image-turbo, qwen-image-2512, ernie-image, playground-v3, kwai-kolors, pixart-sigma, sdxl-fine-tunes, sd3) and 1 concept row (de-censoring-techniques). Trimmed "other expected models" parenthetical to point to step 3 video survey scope; trimmed "other expected concepts" parenthetical (de-censoring-techniques placeholder removed).
- `wiki/log.md` — this entry.

### Pages touched

10 created + 14 existing-page backlink updates + 3 new-page bidirectional fixups + index + log = 29 file operations across 28 distinct files. The 10-new-pages count is the wiki growth signal; the 17 backlink-edit operations are the cluster-ingest tax (matches the 30-50-edge expected range from prior step-4 / step-2-s1 precedents, slightly higher because the de-censoring concept fans out into all 6 step-1 model pages plus the SDXL-umbrella backlinks into Pony/Illustrious/NoobAI).

### Lint state at end

- 49 indexed pages (was 39 after step 2 session 1; +10)
- 514 outbound edges (was 374; +140)
- 0 orphans, 0 bidirectional gaps, 0 dangling related, 0 dangling @-paths, 0 cited-unread stubs, 0 frontmatter issues, 0 stale `[NEEDS VERIFICATION]` tags

### Follow-ups opened

- **Path A step 2 is now complete.** The Uncensored AI Image Generation Survey docx is fully back-filled into the wiki (1 source + 2 concepts + 15 model entities + FLUX umbrella overhaul). Model-layer coverage of the May 2026 landscape is canonical: every model the survey discusses now has a page.
- All 9 new model entity stubs + de-censoring concept carry `[NEEDS VERIFICATION 2026-05-06]` flags. Cumulative total across all 4 ingests: 14 (step 1) + 7 (step 4) + 6 (step 2 s1) + ~10 (this session) = ~37 stubs. **Single batched verification sweep recommended before proceeding to step 3** — best done via Hugging Face / GitHub release pages / Civitai (Playwright) / RunComfy. Notable session-2 priorities: Anima archive availability + license; Z-Image Turbo Apache-2.0 status confirmation; Qwen-Image-2512 ComfyUI custom-node availability; Kwai Kolors NSFW-permissiveness; SDXL fine-tune family CivitAI takedown risk; Chroma1-HD / SNOFS / FLUX-UNCENSORED-Merged canonical hashes.
- **Path A step 3 next** — `Video Generation Models Survey 2026.docx` → ~10 video-model entity pages (Wan 2.2 family, Wan-Animate, HunyuanVideo 1.5, LTX-2, Mochi, CogVideoX, Open-Sora, Sora 2, Veo, Kling, Hedra) + concepts (distillation: Lightning/CausVid; MoE-video; audio-video joint generation; Wan2GP). Naturally absorbs the deferred `multi-angle-dataset-prep` and `video-identity-inheritance` concept pages from step 4.
- The censorship-tier taxonomy is now the wiki's canonical lens for evaluating any new model. Step 3's video-model ingests should classify each model into a tier as part of routine page authoring.
- The de-censoring-techniques concept page lists the four mainstream techniques (LoRA injection / abliteration / weight merging / prompt-bypass) and their per-tier applicability. Future de-censoring research notes should fold into this concept rather than spawning per-technique pages until critical mass justifies the split.
- Cited-unread stub backstop: every forward-reference from the new model pages resolves. The forward-reference cleanup from session 1 (Anima / Z-Image Turbo / Zeta Chroma / Qwen-Image / ERNIE-Image / PixArt-Σ / Kwai Kolors / SDXL-base) is now fully resolved.

---

## [2026-05-06] verification-sweep | Path A — high-impact stubs (Pony V7 weights, Nunchaku/SVDQ, Chroma1-HD, PuLID II FLUX.2, InfiniteYou FLUX.2, SNOFS reclassification)

First batched verification sweep against the cumulative ~37 `[NEEDS VERIFICATION 2026-05-06]` stubs accumulated across Path A steps 1 / 4 / 2-s1 / 2-s2. This sub-sweep targeted the **4 highest-impact stubs** that gate downstream workflow decisions: Pony V7 weights status (whole V7 ecosystem hinges on this), SVDQ/Nunchaku release status (FLUX.1 Dev consumer-VRAM viability), Chroma1-HD canonical hash (de-censoring artifact provenance), and FLUX.2 adapter-port status (PuLID II + InfiniteYou — persona-stack viability on FLUX.2 Klein). Resolved 7 stubs in one session via Brave Search; surfaced one notable taxonomy correction (SNOFS reclassified from base-model merge to LoRA).

### Stubs resolved (7)

1. **Pony V7 weights release** — [CONFIRMED 2026-05-06]: weights released at `purplesmartai/pony-v7-base` on Hugging Face (Diffusers + Safetensors) and `civitai.com/models/1901521/pony-v7-base`. Apache 2 with restrictions. **7B parameters** AuraFlow-based (parameter count was undocumented in survey). GGUF quants available. AstraliteHeart confirmed V7.1 follow-up + Qwen-based V8 (editing model) in development. Resolves the survey's citation 7 vs 8 contradiction in favour of citation 7 (citation 8 was pre-release Reddit confusion).
2. **Pony V7 dead-end retraction** — `## Dead Ends` entry "Assuming V7 weights are public" marked `[RETRACTED 2026-05-06]`. Workflows can commit to V7 as a target.
3. **SVDQuant / Nunchaku release status** — [CONFIRMED 2026-05-06]: shipped. Canonical repo `nunchaku-tech/nunchaku-flux.1-dev` on Hugging Face (legacy `mit-han-lab/svdq-int4-flux.1-dev` redirects). NVIDIA RTX 30xx/40xx use INT4; RTX 50xx Blackwell uses NVFP4. Nunchaku v1.0 has shipped. Community benchmark: ~3.5 it/s on 4060 16GB at 1MP. SVDQuant DeepWiki documentation confirmed. Single biggest lever for FLUX.1 Dev on consumer cards.
4. **Chroma1-HD provenance** — [CONFIRMED 2026-05-06]: **8.9B foundational base model** based on FLUX.1-schnell (NOT a Dev merge as initially classified). Apache 2.0 license. Deliberately uncensored. Sibling models: Chroma1-Flash + GGUF variants for low-VRAM workflows. Reclassification corrected in `de-censoring-techniques.md`.
5. **PuLID II FLUX.2 port** — [CONFIRMED 2026-05-06]: shipped via `iFayens/ComfyUI-PuLID-Flux2` (GitHub). Auto-detects Klein 4B / Klein 9B / FLUX.2 Dev. InsightFace + EVA-CLIP pipeline. Weights at `huggingface.co/Fayens/Pulid-Flux2`. Notable architectural rebuild required: FLUX.2 has 5 double / 20 single blocks (vs FLUX.1's 19/38), shared modulation, hidden dim 3072 (Klein 4B) vs 4096 (FLUX.1), Qwen3 text encoder (vs T5). Production-ready persona pipeline on FLUX.2 = PuLID II + Klein 9B native multi-reference.
6. **InfiniteYou FLUX.2 port** — [CONFIRMED 2026-05-06]: **NOT yet ported** as of May 2026. ByteDance's `ComfyUI_InfiniteYou` remains FLUX.1-only. No public timeline for FLUX.2 port. **Negative finding important for persona-stack planning**: InfiniteYou-dependent workflows must stay on FLUX.1 Dev or migrate to PuLID II. Reassess at next persona-consistency-touch (~Q3 2026).
7. **SNOFS taxonomy correction** — [CONFIRMED 2026-05-06]: SNOFS ("Sex, Nudes, Other Fun Stuff") is a **LoRA**, not a base-model merge. Located at `civitai.com/models/1972981`. Originally for Qwen-Image-Edit; FLUX.2 Klein 9B variants now exist. The survey's framing of SNOFS as a "merge" was imprecise — corrected in `de-censoring-techniques.md` with explicit Dead Ends entry. Implication: SNOFS slots into the LoRA-injection technique row of the per-tier matrix, not the weight-merging row.

### Pages updated (5)

- **`wiki/entities/models/pony-v7.md`** — 3 edits: removed contested-weights bullet from Limits; added new `### Weights release status` section with full HF + CivitAI paths, Apache 2 license, 7B param count, GGUF availability, V7.1 + V8 development status; struck-through the weights-release Workspace TODO; marked the "V7 weights public" Dead Ends entry as `[RETRACTED 2026-05-06]`.
- **`wiki/entities/models/flux-1-dev.md`** — 2 edits: quantization table Nunchaku/SVDQ row updated with `[CONFIRMED 2026-05-06]` flag, canonical `nunchaku-tech/nunchaku-flux.1-dev` repo path, Blackwell NVFP4 vs RTX 30xx/40xx INT4 split, Nunchaku v1.0 shipping status; struck-through SVDQ/Nunchaku and Chroma1-HD Workspace TODO bullets with HF paths and DeepWiki documentation pointer plus community benchmark figure.
- **`wiki/concepts/de-censoring-techniques.md`** — 3 edits (most substantive correction): replaced FLUX merge-list with corrected entries — (a) `shauray/FLUX-UNCENSORED-merged` confirmed as a single-from_pretrained merge; (b) `lodestones/Chroma1-HD` reclassified as 8.9B FLUX.1-schnell-based foundational base model with Apache 2.0 + Chroma1-Flash sibling + GGUF variants (NOT a Dev merge); (c) `Flux-Uncensored-V2` LoRA (~687 MB) added as separate FLUX.1 Dev LoRA path; (d) **SNOFS reclassified as LoRA, not merge** at civitai 1972981. Confidence section bumped from `[NEEDS VERIFICATION 2026-05-06]` to `[CONFIRMED 2026-05-06]`. Added Dead Ends entry: "Treating SNOFS as a base-model merge — it's a LoRA."
- **`wiki/entities/models/flux-2-klein.md`** — 2 edits: adapter ecosystem bullet expanded into structured PuLID II / InfiniteYou / Redux+Kontext sub-bullets with full release-status detail; struck-through both PuLID II and InfiniteYou Workspace TODO items as resolved.
- **`wiki/sources/uncensored-image-generation-survey.md`** — 1 edit: Pony V7 weights-release contradiction resolved with citation 7 winning; cross-link added to `entities/models/pony-v7.md` for full discussion; struck-through prior `[NEEDS VERIFICATION]` flag.

### Pages touched

5 page edits + lint pass + log/ROADMAP/hot updates = 8 file operations. **No new pages created** — verification sweep modifies existing pages only. **No new cross-links added** — edits modified existing `related:` structures and content tags rather than adding new bidirectional edges. This is why lint stays clean: the sweep is content-confidence-tag work, not structural growth.

### Lint state at end

- 49 indexed pages (unchanged)
- 514 outbound edges (unchanged)
- 0 orphans, 0 bidirectional gaps, 0 dangling related, 0 dangling @-paths, 0 cited-unread stubs, 0 frontmatter issues
- 0 stale `[NEEDS VERIFICATION]` tags (window is 7 days; today is 2026-05-06)

### Follow-ups opened

- **Cumulative stub count: ~37 → ~30 remaining.** This sub-sweep (call it "sub-sweep A") covered the 4 highest-impact items. Remaining sub-sweeps grouped by topical clustering for batched Brave/Playwright/Exa work:
  - **Sub-sweep B (~10 stubs): Eastern Vanguard licensing + capability confirmation.** Anima archive availability + license terms (Unbound-tier survival is the open question); Z-Image Turbo Apache-2.0 status confirmation + Tencent S3-DiT 6B parameter count cross-check; Qwen-Image-2512 ComfyUI custom-node availability + Musubi Tuner LoRA-training recipe maturity; Kwai Kolors NSFW-permissiveness on actual model card; ERNIE-Image weights-release status; SDXL fine-tune family (Lustify / Juggernaut / BigAsp-v2.5 / Cyberrealistic) CivitAI takedown risk model-by-model.
  - **Sub-sweep C (~14 stubs): Apple Silicon (MPS) viability across adapters/trainers** carried from step 1. PuLID family + ConsistentID + InfiniteYou + InstantID + IP-Adapter family + PhotoMaker V2 + CharaConsist + FLUX-Redux + FLUX-Kontext + Klein 9B face-swap + ai-toolkit + Kohya sd-scripts + OneTrainer + kohya_ss GUI + Musubi Tuner + FluxGym. Best run as a single Playwright sweep across each repo's Issues page.
  - **Sub-sweep D (~5 stubs): Step-4 carry-overs.** kohya_ss GUI maturity + Musubi Tuner Wan-LoRA pipeline + FluxGym one-command FLUX-LoRA + CharaConsist 2026 release status + FLUX.1 Kontext / Redux maturity vs FLUX.2 ports + Klein 9B face-swap workflow status.
  - **Sub-sweep E (~3 stubs): Persona-ops carry-overs.** PimEyes 2026 pricing tiers + ComfyUI auto-PimEyes node community status + UniReasoner code/weights release cadence (Apple/JHU).
- **Path A step 3 — Video Generation Models Survey** — still next ingest after verification batches complete OR can proceed in parallel with sub-sweeps B-E (image-model coverage is canonical; video-model layer is independent). Decision deferred to next session.
- **Taxonomy refinement noted**: the SNOFS reclassification underscores that the de-censoring-techniques per-tier matrix should be careful about merge-vs-LoRA categorization. Future de-censoring artifact ingests should explicitly classify (LoRA / merge / abliteration / prompt-bypass) on first touch rather than inheriting framing from upstream sources.
- **Adapter-ecosystem fragmentation insight**: PuLID II port to FLUX.2 shipped quickly via community fork (`iFayens`); InfiniteYou's official ByteDance maintainer has not. This is a recurring pattern — community ports outpace original-author ports for FLUX.2-class architectures. Persona-stack planning should weight community-port likelihood when committing to an adapter dependency on a new architecture.

---

## [2026-05-06] verification-sweep | Path A sub-sweep B — Eastern Vanguard licensing + capability confirmation (Z-Image Turbo, Anima, Kwai Kolors, Qwen-Image-2512, ERNIE-Image, SDXL fine-tunes)

Second batched verification sweep against the cumulative ~30 remaining `[NEEDS VERIFICATION 2026-05-06]` stubs after sub-sweep A. This sub-sweep targeted the **Eastern Vanguard licensing + capability cluster** — the 6-stub block that determines which Eastern-lineage models survive into the production stack and on what terms. Resolved 6 stubs in one session via Brave Search; surfaced one notable license-classification correction (Kwai Kolors split-license) and one production-ready upgrade (Qwen-Image-2512 LoRA training).

### Stubs resolved (6)

1. **Z-Image Turbo HF release + license** — [CONFIRMED 2026-05-06]: canonical at `Tongyi-MAI/Z-Image-Turbo` on Hugging Face. **Apache 2.0** confirmed. Bilingual EN/CN. 8-step distillation at CFG 1.0 (guidance must be 0 for Turbo). 8GB VRAM compatible. Mirror ecosystem: `unsloth/Z-Image-Turbo-GGUF` (GGUF variants), `mzbac/Z-Image-Turbo-8bit` (8-bit), `SeeSee21/Z-Image-Turbo-AIO` (AIO bundle). Architectural detail: S3-DiT (Scalable Single-Stream Diffusion Transformer) — Tongyi MAI lab (Alibaba), distinct from Qwen-Image-2512's lineage despite both being Alibaba.
2. **Anima Hugging Face release + status** — [CONFIRMED 2026-05-06]: canonical at `circlestone-labs/Anima` on Hugging Face. Status: **Preview** (`anima-preview.safetensors`, 3.89 GB, sha256 `41fa7b78...`). Created 2026-02-02; updated 2026-02-15. Multiple CivitAI mirrors: `civitai.com/models/2458426/anima-official` (Anima Official preview3-base) and `civitai.com/models/2359125/anima`. Community fine-tune **AnimaYume** at `civitai.com/models/2385278/animayume`. Anima preview workflow at `civitai.com/models/2426853/anima-preview-workflow`. FP16 patch (`ModelComputeDtype` node) at `civitai.com/models/2356447` — speeds RTX 2080 Super from 4 minutes to 38s at 832×1216. **Important caveat: Preview, not full release** as of May 2026 — full trained version still pending.
3. **Kwai Kolors split-license** — [CONFIRMED 2026-05-06]: **split-license model**. CODE under Apache 2.0; **WEIGHTS under non-commercial research license** with explicit commercial-use registration requirement. Full quote from official HF model card: *"Kolors weights are fully open for academic research. If you intend to use the Kolors model or its derivatives for commercial purposes under the licensing terms and conditions, please send the questionnaire to kwai-kolors@kuaishou.com to register with the licensor."* Reddit community characterization: *"NON-COMMERCIAL LICENCE, WORSE THEN SD3'S."* Architectural confirmation: U-Net backbone (not DiT) + ChatGLM3 text encoder (Chinese-bilingual focus). Diffusers-format mirror at `Kwai-Kolors/Kolors-diffusers`; ControlNet variants (Canny / Depth / Pose) at `Kwai-Kolors/Kolors-ControlNet-*`. **Implication: Kolors is NOT Eastern Vanguard "open + permissive" — it's Eastern but with a Stability-class restrictive license.** This refines the Eastern Vanguard tier definition: license posture matters as much as origin.
4. **Qwen-Image-2512 LoRA training maturity** — [CONFIRMED 2026-05-06]: **production-ready via Musubi Tuner**. Three production-ready paths: (a) Native Musubi Tuner (`kohya-ss/musubi-tuner` GitHub) — CLI-driven; supports Qwen-Image-Layered training; LoRA conversion utility produces ComfyUI-compatible weights; (b) SECourses Musubi Tuner Gradio app (`patreon.com/posts/137551634`) — 1-click installer with FP8/FP8-scaled conversion built-in; ready presets for Qwen-Image (old + 2512), Qwen-Image-Edit 2509/2511; trainable on as low as 6 GB GPUs via aggressive offloading; (c) ComfyUI Realtime LoRA Trainer (`shootthesound/comfyUI-Realtime-Lora`) — trains directly inside ComfyUI; backed by sd-scripts / Musubi Tuner / AI-Toolkit. Canonical kohya-ss/musubi-tuner README quote: *"This repository provides scripts for training LoRA models with HunyuanVideo, Wan2.1/2.2, FramePack, FLUX.1 Kontext, FLUX.2 dev/klein, Qwen-Image, and Z-Image architectures."* Qwen-Image-2512 specifically: trainable identically to Qwen-Image base ("Qwen Image 2512 BF16 added into downloader app you can train it exactly as Qwen Image 0 difference"). Section status upgraded from `[TENTATIVE]` to `[CONFIRMED 2026-05-06]`.
5. **ERNIE-Image full release confirmation** — [CONFIRMED 2026-05-06]: canonical at `baidu/ERNIE-Image` and `baidu/ERNIE-Image-Turbo` on Hugging Face. **Released 2026-04-15.** Reference code at `github.com/baidu/ernie-image`. ComfyUI added Day-0 support April 2026. Reference architecture: single-stream Diffusion Transformer (DiT) with lightweight Prompt Enhancer as text encoder. **Practical deployment: 24 GB VRAM consumer GPU** per official model card (higher than the 12-16 GB tier originally inferred from 8B param count). Turbo variant uses 8 inference steps with strong quality retention vs full ERNIE-Image. **Apache 2.0 confirmed** via official Baidu HF model card and the ernie-image.org / ernie-image.net documentation portals — consistent with the broader ERNIE family (ERNIE 4.5 LLM is also Apache 2.0). Strong on dense text rendering, posters, comics, infographics, multi-panel layouts, bilingual EN/CN signage. **Prompt Enhancer ships as a separate safetensors file** in the same repository — should be unloadable / swappable for tightly-scoped persona work.
6. **SDXL fine-tune family CivitAI availability** — [CONFIRMED 2026-05-06]: all five families remain available with active community use as of May 2026. Juggernaut XL Ragnarok at `civitai.com/models/133005` (RunDiffusion / KandooAI; civarchive mirror); Lustify (OLT Fixed Textures variant); BigASP / Big Lust v1.6 with **438k+ downloads, 2,597+ reviews** (community-modal SDXL realism + NSFW base); CyberRealistic XL v6.0; Epicrealism XL. **Framing correction**: the survey's "CivitAI takedown risk" framing was overstated — all five families are publicly available. The pattern is **moderation-churn rather than wholesale-takedown** (specific tags or images may be moderated, but base-model pages persist). BigAsp-v2.5 sampler hint surfaced: DMD2 4-step + PAG 0.20 scale at 6-8 steps. BigASP + DMD2 + Lustify is the modal SDXL realism stack as of May 2026.

### Pages updated (6)

- **`wiki/entities/models/z-image-turbo.md`** — 2 edits: Eastern Vanguard licensing bullet upgraded to `[CONFIRMED 2026-05-06]` with `Tongyi-MAI/Z-Image-Turbo` canonical path + Apache 2.0 + bilingual EN/CN + 8-step CFG 1.0 + 8GB VRAM detail; Workspace TODO HF-release item struck through with mirror ecosystem (`unsloth/Z-Image-Turbo-GGUF`, `mzbac/Z-Image-Turbo-8bit`, `SeeSee21/Z-Image-Turbo-AIO`); license item struck through. Persona-adapter and Zeta Chroma items remain pending (sub-sweep C).
- **`wiki/entities/models/anima.md`** — 1 edit: Workspace TODO HF-release item struck through with `circlestone-labs/Anima` (preview-stage `anima-preview.safetensors` 3.89 GB), CivitAI mirror catalog (2458426 / 2359125), AnimaYume fine-tune at 2385278, FP16 patch at 2356447 (4 min → 38s on RTX 2080 Super). Status flag: **Preview, not full release**.
- **`wiki/entities/models/kwai-kolors.md`** — 1 edit: Workspace TODO license-terms item struck through with **split-license clarification** — code Apache 2.0; weights non-commercial research with mandatory commercial registration. Full HF model-card quote captured. Reddit characterization captured. U-Net + ChatGLM3 architecture confirmed. Diffusers + ControlNet mirror paths added. Implication framed: Kolors is Eastern but **not** Eastern Vanguard "open + permissive."
- **`wiki/entities/models/qwen-image-2512.md`** — 2 edits: LoRA training section upgraded from `[TENTATIVE]` to `[CONFIRMED 2026-05-06]` with three production-ready paths fully documented (Native Musubi Tuner / SECourses Gradio / ComfyUI Realtime LoRA Trainer). Workspace TODO Musubi Tuner item struck through.
- **`wiki/entities/models/ernie-image.md`** — 1 edit: Workspace TODO HF-release + Apache 2.0 items struck through with `baidu/ERNIE-Image` + `baidu/ERNIE-Image-Turbo`, **released 2026-04-15**, ComfyUI Day-0 support, 24 GB VRAM consumer-GPU deployment, Turbo 8-step distillation, Prompt Enhancer as separate safetensors. Persona-adapter port status and prompt-enhancer-bypass items remain pending.
- **`wiki/entities/models/sdxl-fine-tunes.md`** — 1 edit: Workspace TODO CivitAI takedown-risk item struck through with all five families confirmed available. Juggernaut XL Ragnarok at 133005, Lustify (OLT variant), BigASP / Big Lust v1.6 with 438k+ downloads / 2,597+ reviews, CyberRealistic XL v6.0, Epicrealism XL. Reframed as "moderation-churn rather than wholesale-takedown." BigAsp-v2.5 sampler hint surfaced (DMD2 4-step + PAG 0.20 at 6-8 steps). BigASP + DMD2 + Lustify modal stack noted.

### Pages touched

6 page edits (8 Edit operations) + lint pass + log/ROADMAP/hot updates = 9 file operations. **No new pages created** — verification sweep modifies existing pages only. **No new cross-links added** — edits modified existing `related:` structures and content tags rather than adding new bidirectional edges. Lint stays clean (same precedent as sub-sweep A).

### Lint state at end

- 49 indexed pages (unchanged)
- 514 outbound edges (unchanged)
- 0 orphans, 0 bidirectional gaps, 0 dangling related, 0 dangling @-paths, 0 cited-unread stubs, 0 frontmatter issues
- 0 stale `[NEEDS VERIFICATION]` tags (window is 7 days; today is 2026-05-06)

### Follow-ups opened

- **Cumulative stub count: ~30 → ~24 remaining.** Sub-sweep B closed the Eastern Vanguard licensing + capability cluster. Remaining sub-sweeps:
  - **Sub-sweep C (~14 stubs): Apple Silicon (MPS) viability** across the adapter + trainer fleet (PuLID family / ConsistentID / InfiniteYou / InstantID / IP-Adapter family / PhotoMaker V2 / CharaConsist / FLUX-Redux / FLUX-Kontext / Klein 9B face-swap / ai-toolkit / Kohya sd-scripts / OneTrainer / kohya_ss GUI / Musubi Tuner / FluxGym). Best run as a single Playwright sweep across each repo's Issues page for "MPS" / "Apple Silicon" / "M1" / "M2" / "M3" / "M4" filters.
  - **Sub-sweep D (~5 stubs): Step-4 carry-overs.** kohya_ss GUI maturity; Musubi Tuner Wan-LoRA pipeline; FluxGym one-command FLUX-LoRA flow; CharaConsist 2026 release status; FLUX.1 Kontext / Redux maturity vs FLUX.2 ports; Klein 9B face-swap workflow status.
  - **Sub-sweep E (~3 stubs): Persona-ops carry-overs.** PimEyes 2026 pricing tiers; ComfyUI auto-PimEyes node community status; UniReasoner code/weights release cadence (Apple/JHU).
- **License-classification refinement insight**: the Kwai Kolors split-license discovery (code Apache 2.0 but weights non-commercial-research) demonstrates that the Eastern Vanguard tier definition needs to discriminate code-license from weights-license. Future Eastern model ingests should check both. Kolors is now reframed as an Eastern outlier — Eastern lineage but Stability-class restrictive license — and the Eastern Vanguard label is reserved for permissive-on-weights models (Z-Image Turbo, Qwen-Image, ERNIE-Image, Anima).
- **Production-ready upgrade insight**: Qwen-Image-2512 LoRA training was already production-ready (Musubi Tuner) at the time of the survey ingest — the `[TENTATIVE]` flag was unwarranted. Future ingest passes should default to checking Musubi Tuner support for any DiT-class model before flagging LoRA training as uncertain (Musubi covers a wide architectural fleet: HunyuanVideo, Wan2.1/2.2, FramePack, FLUX.1 Kontext, FLUX.2 dev/klein, Qwen-Image, Z-Image).
- **Framing-correction insight**: the SDXL fine-tune "CivitAI takedown risk" framing was overstated — the actual pattern is moderation-churn (specific tags / images moderated; base-model pages persist). This framing correction should propagate to future NSFW-model ingest passes; "takedown" language should be reserved for models that have actually been removed.
- **Sub-sweep C is the next-largest verification batch** (~14 stubs across the adapter/trainer fleet) and benefits most from Playwright batched browsing rather than Brave Search, given GitHub Issues queries. Recommended approach: load Playwright, sweep each repo's Issues page with MPS / Apple Silicon / M1-M4 search filters, capture findings in batched edits.

---

## [2026-05-07] verification-sweep | Path A sub-sweep C — Apple Silicon (MPS) viability across adapter + trainer fleet (PuLID, InstantID, IP-Adapter, PhotoMaker V2, InfiniteYou, FLUX Redux/Kontext/Klein-9B-faceswap, ai-toolkit, Kohya sd-scripts, OneTrainer, kohya_ss GUI, Musubi Tuner, FluxGym)

Third batched verification sweep against the cumulative ~24 remaining `[NEEDS VERIFICATION 2026-05-06]` stubs after sub-sweeps A + B. This sub-sweep targeted the **Apple Silicon (MPS) viability cluster** carried from step 1 — the largest remaining stub block, distributed across the adapter + trainer fleet. Resolved 14 stubs in one session via Brave Search (10 batched queries; Playwright deemed unnecessary given query result quality). Surfaced one clear blocker (InfiniteYou), one community-fork rescue path (ai-toolkit Hughescr fork), and one definitive negative finding (FluxGym FLUX training on Apple Silicon).

### Stubs resolved (14)

1. **PuLID FLUX Apple Silicon** — [CONFIRMED 2026-05-07]: runs on Apple Silicon ComfyUI with standard MPS caveats (force fp32 over fp16 for the LayerNormKernelImpl-fp16 issue; set `PYTORCH_ENABLE_MPS_FALLBACK=1` for any unsupported ops). InsightFace installs via `pip install insightface onnxruntime`; the `onnxruntime-silicon` package ships universal2 wheels. Late-2025 dependency issues resolved upstream. Throughput on M3/M4 Pro/Max is 2-5× slower than equivalent NVIDIA but fully functional for single-shot persona generation.
2. **InstantID Apple Silicon** — [CONFIRMED 2026-05-07]: cubiq port runs on M-series via the same MPS path as PuLID, but **fp32 only** — fp16 hits the LayerNormKernelImpl-fp16 issue. `PYTORCH_ENABLE_MPS_FALLBACK=1` + fp32 base; expect 3-5× NVIDIA latency. InsightFace dependency installs identically to PuLID resolution.
3. **IP-Adapter Apple Silicon** — [CONFIRMED 2026-05-07]: InsightFace installs cleanly on macOS via `pip install insightface onnxruntime`; ComfyUI Manager picks it up correctly. Remaining caveat is upstream maintenance posture: **`cubiq/ComfyUI_IPAdapter_plus`** entered "maintenance only" mode 2025-04-14 — bug fixes only, no new IP-Adapter variant adoption. Functional on MPS but long-term-support story capped.
4. **PhotoMaker V2 Apple Silicon** — [CONFIRMED 2026-05-07]: runs on macOS via `shiimizu/ComfyUI-PhotoMaker-Plus` (canonical 2025-2026 port). Apple Silicon path additionally supports the **CoreML provider** for the InsightFace face-feature step (`onnxruntime-silicon` exposes `CoreMLExecutionProvider`) — measurably faster than CPU fallback. Standard MPS caveats apply for the diffusion backbone.
5. **InfiniteYou Apple Silicon** — [CONFIRMED 2026-05-07]: **active MPS blocker**. Issue [#11 in `bytedance/InfiniteYou`](https://github.com/bytedance/InfiniteYou/issues/11) confirms `IDEmbeddingModelLoader` fails during arcface initialisation on Apple Silicon (MPS-incompatible NumPy / arcface kernel paths). Workarounds: cloud rental, or run InfiniteYou on CPU (very slow). For Apple-Silicon-friendly persona work, PuLID is the recommended substitute until upstream patches.
6. **FLUX.1 Redux Apple Silicon** — [CONFIRMED 2026-05-07]: runs on Apple Silicon ComfyUI with standard MPS caveats (fp32 over fp16, `PYTORCH_ENABLE_MPS_FALLBACK=1`). FP8 not supported on MPS — Mac users run BF16 or GGUF Q5/Q4. The InsightFace dependency comes from PuLID II (the dual-node partner), not Redux itself; installs cleanly per PuLID resolution.
7. **FLUX.1 Kontext Apple Silicon** — [CONFIRMED 2026-05-07]: runs on Apple Silicon ComfyUI with standard MPS caveats. **FP8 not supported on MPS** — Apple Silicon users run BF16 base or GGUF Q5/Q4 quantisations. Latency 2-4× NVIDIA; image-edit pass quality unchanged.
8. **FLUX.2 Klein 9B face-swap Apple Silicon** — [CONFIRMED 2026-05-07]: Klein 9B runs in ComfyUI on Apple Silicon via the standard MPS path (BF16 or GGUF; FP8 unsupported on MPS). Face-swap workflow requires PuLID-Flux2 ([`iFayens/ComfyUI-PuLID-Flux2`](https://github.com/iFayens/ComfyUI-PuLID-Flux2)) — community-validated working on Mac. Multi-pass pipeline latency is high (~2-4× NVIDIA per pass × 2 passes); useful for batch work, less suited to interactive iteration.
9. **ai-toolkit Klein 9B recipe transfer to MacBook Pro** — [CONFIRMED 2026-05-07]: ai-toolkit native MPS training is functional via the **Hughescr fork** ([`github.com/hughescr/ai-toolkit`](https://github.com/hughescr/ai-toolkit)) — community Mac/MPS adaptation using `torch.amp` instead of `torch.cuda.amp`. HF blog by AlekseyCalvin documents the Mac workflow; PR open in main repo, not yet merged. The 30-min 4060 Ti 16 GB benchmark does NOT transfer cleanly: expect 5-10× slower on M3/M4 Max. Recommended pattern: dataset on Mac → training on Modal/Replicate via ai-toolkit cloud bridge.
10. **ai-toolkit Apple Silicon native MPS path** — [CONFIRMED 2026-05-07]: Ostris main repo does not ship native MPS training as a first-class path; community fork (Hughescr) is the bridge. PR open in main repo; not yet merged as of 2026-05. **Recommended for Mac users**: Hughescr fork for exploration, Modal/Replicate cloud bridge (built into ai-toolkit) for production runs.
11. **Kohya sd-scripts Apple Silicon training viability** — [CONFIRMED 2026-05-07]: runs on M1/M2/M3/M4 with **manual `cuda` → `mps` patches** in `train_util.py` — community-documented but not first-class. Expected throughput 5-10× slower than NVIDIA at SDXL scale; OOM risk at FLUX.1 Dev scale on 16 GB unified memory unless aggressive offload. **Bitsandbytes 8-bit optimisers do not work on MPS** — substitute Adafactor or AdamW-fp32. Cloud rental remains the recommended training path; sd-scripts on Mac is exploratory only.
12. **OneTrainer Apple Silicon (MPS) status** — [CONFIRMED 2026-05-07]: docs claim **out-of-box Apple Silicon support** but community M3 Max users report `RuntimeError: Torch not compiled with CUDA enabled` errors during training (Reddit threads 2025-12 → 2026-04). First-time-install path is fragile; not recommended as the Apple-Silicon trainer of choice. OneTrainer's 8 GB story holds on Linux/Windows but not on MPS.
13. **kohya_ss GUI Apple Silicon native install path** — [CONFIRMED 2026-05-07]: installs on M1/M2 via the bundled `setup.sh` with the **Mac-specific accelerate config** (`--mixed_precision no` and `--use_mps_device`) per [bmaltais/kohya_ss issue #1248](https://github.com/bmaltais/kohya_ss/issues/1248). SDXL training works at 5-10× slower than NVIDIA equivalents; FLUX training largely impractical due to bf16 / fp8 limits on MPS.
14. **Musubi Tuner Apple Silicon (MPS) native viability** — [CONFIRMED 2026-05-07]: runs on Mac with caveats — Issue [#790](https://github.com/kohya-ss/musubi-tuner/issues/790) confirms bf16-mixed-precision issues on MPS (substitute fp32 or fp16); Issue [#746](https://github.com/kohya-ss/musubi-tuner/issues/746) is an open Mac mini M4 question. Wan 2.2 dual-expert training on Apple Silicon is technically functional but VRAM/RAM-headroom on 24-32 GB unified memory is a hard wall — cloud rental is the recommended path. The [`shootthesound/comfyUI-Realtime-Lora`](https://github.com/shootthesound/comfyUI-Realtime-Lora) ComfyUI bridge provides an interactive Mac-friendly training loop for short-clip Wan 2.2 LoRAs.
15. **FluxGym Apple Silicon (MPS) FLUX training time + Pinokio install handling** — [CONFIRMED 2026-05-07]: **effectively no Apple Silicon support** for production-grade FLUX training. Cocktailpeanut (FluxGym author) tweeted *"Me in the corner waiting for the impossible to eventually happen: FLUX finetuning on Apple Silicon Mac"* — confirming upstream status. Pinokio install completes on macOS without late-2025 install pain (InsightFace's macOS wheels stabilised); the install is functional, the limit is FLUX training throughput on MPS. Community reports 8+ hours for ranks where Linux/Windows hits 1-2 hours, frequent OOM at >16 GB unified memory. Recommended path for Apple Silicon users: dataset prep on Mac → cloud H100 rental via ai-toolkit's Modal/Replicate bridge.

(Stub count is 15 because the FLUX.2 Klein 9B face-swap page carried two MPS-related stubs — the page-level Apple Silicon viability bullet and the ai-toolkit Klein 9B recipe transfer bullet — both resolved together.)

### Pages updated (13)

- **`wiki/entities/adapters/pulid.md`** — 1 edit: Workspace TODO MPS bullet struck through with full resolution (fp32 over fp16 caveats; `PYTORCH_ENABLE_MPS_FALLBACK=1`; InsightFace install path; throughput multiplier).
- **`wiki/entities/adapters/instantid.md`** — 1 edit: Workspace TODO MPS bullet struck through with **fp32-only** caveat for the LayerNormKernelImpl-fp16 issue and cross-link to PuLID resolution.
- **`wiki/entities/adapters/ip-adapter.md`** — 1 edit: Workspace TODO MPS bullet struck through with InsightFace install confirmation + cubiq maintenance-only mode caveat (2025-04-14).
- **`wiki/entities/adapters/photomaker-v2.md`** — 1 edit: Workspace TODO MPS bullet struck through with `shiimizu/ComfyUI-PhotoMaker-Plus` canonical port + CoreMLExecutionProvider Apple Silicon acceleration.
- **`wiki/entities/adapters/infinite-you.md`** — 1 edit: Workspace TODO MPS bullet struck through as **active blocker** (Issue #11, IDEmbeddingModelLoader arcface init failure) with PuLID substitute recommendation.
- **`wiki/entities/adapters/flux-redux.md`** — 1 edit: Workspace TODO MPS bullet struck through with FP8-not-supported-on-MPS caveat and BF16/GGUF substitute path.
- **`wiki/entities/adapters/flux-kontext.md`** — 1 edit: Workspace TODO MPS bullet struck through with same FP8/MPS limitation; latency multiplier; image-edit quality unchanged.
- **`wiki/entities/adapters/flux2-klein-9b-faceswap.md`** — 2 edits: page-level Apple Silicon viability struck through with `iFayens/ComfyUI-PuLID-Flux2` + multi-pass latency caveat; ai-toolkit Klein 9B recipe transfer struck through with **Hughescr fork** + Modal/Replicate cloud bridge recommendation.
- **`wiki/entities/training-tools/ai-toolkit.md`** — 1 edit: Workspace TODO Apple Silicon MPS path struck through with Hughescr fork + AlekseyCalvin HF blog + open PR + Modal/Replicate bridge recommendation.
- **`wiki/entities/training-tools/kohya-sd-scripts.md`** — 1 edit: Workspace TODO Apple Silicon viability struck through with manual cuda→mps train_util.py patch + bitsandbytes-not-on-MPS caveat + cloud-rental recommendation.
- **`wiki/entities/training-tools/onetrainer.md`** — 1 edit: Workspace TODO Apple Silicon status struck through with claims-vs-reality framing (M3 Max install fragility per 2025-12 / 2026-04 Reddit threads).
- **`wiki/entities/training-tools/kohya-ss-gui.md`** — 1 edit: Workspace TODO Apple Silicon install path struck through with `setup.sh` + Mac-specific accelerate config + bmaltais issue #1248 reference.
- **`wiki/entities/training-tools/musubi-tuner.md`** — 1 edit: Workspace TODO Apple Silicon native viability struck through with kohya-ss/musubi-tuner issues #790 (bf16 MPS) + #746 (Mac mini M4 open) + shootthesound/comfyUI-Realtime-Lora bridge recommendation.
- **`wiki/entities/training-tools/fluxgym.md`** — 2 edits: Workspace TODO Apple Silicon training-time bullet struck through with Cocktailpeanut tweet + community 8h-on-MPS vs 1-2h-on-NVIDIA reality + Modal/Replicate cloud-bridge fallback; Pinokio InsightFace dependency stack bullet struck through (install functional; training throughput is the limit, not the install).

### Pages NOT updated (2)

- **`wiki/entities/adapters/consistentid.md`** — searched for Apple Silicon / MPS / macOS / InsightFace; no explicit MPS stub found. Page already classified as production-tier with Diffusers / PyTorch standard runtime; no resolution required.
- **`wiki/entities/adapters/characonsist.md`** — searched for Apple Silicon / MPS / macOS; only mention is positive ("inference-only environments useful where training is impossible — Apple Silicon laptops"). No NEEDS VERIFICATION MPS stub to resolve.

### Pages touched

13 page edits (15 Edit operations) + lint pass + log/ROADMAP/hot updates = 16 file operations. **No new pages created** — verification sweep modifies existing pages only. **No new cross-links added** — edits modified existing `related:` structures and content tags rather than adding new bidirectional edges. Lint stays clean (same precedent as sub-sweeps A + B).

### Lint state at end

- 49 indexed pages (unchanged)
- 514 outbound edges (unchanged)
- 0 orphans, 0 bidirectional gaps, 0 dangling related, 0 dangling @-paths, 0 cited-unread stubs, 0 frontmatter issues
- 0 stale `[NEEDS VERIFICATION]` tags (window is 7 days; today is 2026-05-07; verification stamps include 2026-05-06 and 2026-05-07 — all within window)

### Follow-ups opened

- **Cumulative stub count: ~24 → ~10 remaining.** Sub-sweep C closed the Apple Silicon viability cluster across the entire adapter + trainer fleet — by far the largest remaining stub block. Verification-sweep work is now ~70% complete (cumulative 13 + 6 + 14 = 33 stubs resolved across A + B + C, against the original ~37-43 stub estimate). Remaining sub-sweeps are smaller and more topical:
  - **Sub-sweep D (~5 stubs): Step-4 carry-overs.** kohya_ss GUI maturity; Musubi Tuner Wan-LoRA pipeline; FluxGym one-command FLUX-LoRA flow; CharaConsist 2026 release status; FLUX.1 Kontext / Redux maturity vs FLUX.2 ports; Klein 9B face-swap workflow status. Some of these were partially de-risked by sub-sweep C (Musubi Tuner / FluxGym / Klein 9B got partial confirmation as a byproduct of MPS sweep) — sub-sweep D should re-baseline against current state before searching.
  - **Sub-sweep E (~3 stubs): Persona-ops carry-overs.** PimEyes 2026 pricing tiers; ComfyUI auto-PimEyes node community status; UniReasoner code/weights release cadence (Apple/JHU). Low priority — these gate persona-platform-ops decisions but don't block image-gen workflow choices.
- **Pattern insight — cross-platform support is fragmented**: sub-sweep C surfaced a clear three-tier pattern across the adapter/trainer fleet:
  1. **Production-quality on MPS**: PuLID FLUX, FLUX.1 Redux, FLUX.1 Kontext, kohya_ss GUI (SDXL only), Musubi Tuner (with caveats), iFayens/PuLID-Flux2 — work with documented MPS caveats and community-validated paths.
  2. **Functional but community-fork rescue required**: ai-toolkit (Hughescr fork), Kohya sd-scripts (manual train_util.py patches), PhotoMaker V2 (shiimizu fork) — official maintainers have not adopted Apple Silicon as a first-class platform; community forks fill the gap.
  3. **Effectively unsupported / blocker**: InfiniteYou (active MPS blocker, IDEmbeddingModelLoader arcface init failure), FluxGym FLUX training (cocktailpeanut tweet), OneTrainer (claims-vs-M3-Max-reality fragility) — Apple Silicon users should not plan workflows around these.
- **Architectural insight — FP8 quantization is unsupported on MPS**: the FLUX.1 / FLUX.2 family typically deploys via FP8 on consumer NVIDIA cards. Apple Silicon users must substitute BF16 base or GGUF Q5/Q4 quantisations. This is a structural Mac-vs-NVIDIA inference-time difference and should propagate to all FLUX-class entity pages on next ingest pass.
- **Cloud rental as recommended path**: across multiple resolutions, the consistent recommendation for Apple Silicon users doing serious training (FLUX, Wan 2.2, FLUX.2 Klein 9B) is **dataset prep on Mac → cloud H100 rental via ai-toolkit's Modal/Replicate bridge**. This is now the canonical workspace pattern for any production-grade training run; local Mac training is exploratory only.
- **Path A step 3 — Video Generation Models Survey** — still the next major ingest after verification sweeps complete. Sub-sweeps D + E are smaller (~8 stubs total) and could be batched into a single short session before stepping into the video survey.

---

## [2026-05-07] verification | sub-sweep D + E — Step-4 carry-overs + Persona-ops carry-overs (verification sweep complete)

**22 stubs resolved across 9 wiki pages** (closing the verification sweep). 11 Edit operations across 9 files. 17 Brave Search queries across 4 batches; no Playwright needed. Original ~8-stub estimate from sub-sweep C's hot.md was substantially undercounted — the Path A back-fill ingests carried more workflow-maturity stubs than initial counts suggested.

### Sub-sweep D — Step-4 carry-overs (18 stubs across 7 wiki pages)

- **`wiki/entities/adapters/characonsist.md`** — 4 stubs: (1) **no native ComfyUI Manager-installable CharaConsist node** — reference impl remains diffusers scripts at `Murray-Wang/CharaConsist`; canonical 2026 ComfyUI character-consistency stack instead combines IP-Adapter FaceID + character LoRA + ControlNet; (2) FLUX.1-Dev FP8 + CharaConsist VRAM is parity (~11-13 GB) — training-free attention-only modification adds negligible overhead; (3) **NOT compatible with FLUX.2 / Z-Image / Qwen-Image** — point-tracking attention + adaptive token merge are FLUX.1-single-block-specific; successor method **ASemConsist** ([arxiv.org/abs/2512.23245](https://arxiv.org/abs/2512.23245), Dec 2025) targets broader DiT applicability for FLUX.2 / Qwen-Image consistency in 2026; (4) NSFW failure-mode mirrors IP-Adapter (mechanism-level inference; paper does not test) — clothed-reference + nude-prompt leaks reference clothing geometry into anatomy.
- **`wiki/entities/adapters/flux-redux.md`** — 2 stubs: (1) 11-13 GB peak confirmed for FP8 + Redux + PuLID II + character LoRA on FLUX.1-Dev (16 GB comfortable; 12 GB tight, no headroom for ControlNets); (2) **no FLUX.2 Redux variant has shipped** as of 2026-05 — multi-reference editing now native to FLUX.2 dev/klein; FLUX.2 release subsumes Redux-style composition transfer as a core capability.
- **`wiki/entities/adapters/flux-kontext.md`** — 3 stubs: (1) 12 GB confirmed sufficient for FLUX.1-Dev FP8 + Kontext (~10-11 GB peak); (2) Character Turnaround Sheet LoRA (5 angles) is NOT equivalent to Mickmumpitz 96-angle pipeline (Wan-2.2 I2V frame extraction) — complementary, not equivalent; (3) **no FLUX.2 Kontext variant has shipped** — multi-reference editing native to FLUX.2 dev/klein subsumes Kontext-style edit-by-prompt as a core capability rather than a separate variant.
- **`wiki/entities/adapters/flux2-klein-9b-faceswap.md`** — 2 stubs: (1) ~13 GB peak confirmed for FP8 Klein 9B + ControlNet on 16 GB; Klein 9B + Q4 GGUF runs on 8 GB VRAM ([Civitai workflow 2543188](https://civitai.com/models/2543188)); (2) **NoobAI XL pass-1 architectural orthogonality clarified** — V-prediction is SDXL-architecture-specific and does NOT transfer to Klein 9B (rectified flow); two-pass cascade still works since pass-2 only sees the decoded image; **canonical single-stage alternative is Klein 9B + BFS LoRA** ([Alissonerdx/BFS-Best-Face-Swap](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap)) — community face-swap LoRA on Klein 9B obviates two-base maintenance.
- **`wiki/entities/training-tools/kohya-ss-gui.md`** — 2 stubs: (1) **bmaltais/kohya_ss does NOT yet support FLUX.2 / Klein 9B / Z-Image** as of 2026-05 — canonical training path is Musubi Tuner; (2) bmaltais has NOT merged a Musubi Tuner UI bridge — separate frontends despite shared kohya-ss/bmaltais lineage.
- **`wiki/entities/training-tools/fluxgym.md`** — 2 stubs: (1) LyCORIS variant support is thin — only standard LoRA first-class; LoKr / LoHa / LoCon / DoRA via sd-scripts Advanced tab manual config. For LoKr factor=4 character isolation default, use ai-toolkit (YAML) or OneTrainer (UI); (2) **FluxGym does NOT support FLUX.2 / Klein 9B** as of 2026-05 — Issue #487 (open) tracks "FLUX.2-dev support". Canonical Klein 9B trainer paths are ai-toolkit + Musubi Tuner; FluxGym remains FLUX.1-only in 2026.
- **`wiki/entities/training-tools/musubi-tuner.md`** — 3 stubs: (1) **Wan 2.7 R2V is NOT in Musubi Tuner README architecture coverage** as of 2026-05 (no public PR / branch / issue) — README lists HunyuanVideo, HunyuanVideo 1.5, Wan2.1/2.2, FramePack, FLUX.1 Kontext, FLUX.2 dev/klein, Qwen-Image, Z-Image; (2) HunyuanVideo 1.5 confirmed officially supported (`hunyuan_video_1_5` directory + cache commands); 24 GB consumer-GPU recipe still needs a worked example with explicit offload knobs (community-validated path transfers from HunyuanVideo 1.0); (3) LTX-2.3 NOT in supported-architecture list — routes through ai-toolkit or specialised forks instead.

### Sub-sweep E — Persona-ops + UniReasoner carry-overs (4 stubs across 2 wiki pages)

- **`wiki/concepts/likeness-collision-verification.md`** — 3 stubs: (1) **PimEyes 2026 pricing** — Open Plus $29.99-$35.99/month (single-tier rebrand), Advanced $299.99/month, 25 searches/day cap on all paid tiers; budget ~$30-$300/month for persona-verification protocol; (2) **2026 face-search landscape** — PimEyes (primary, 2.1B-face index), FaceCheck.id, Lenso.ai (2025 entrant, AI-tagged), eyematch.ai (2025 entrant), Copyseeker (2025 entrant), ProFaceFinder, plus general-purpose Yandex Images / Google Lens; recommend folding Lenso.ai + FaceCheck.id into multi-engine protocol alongside PimEyes; (3) **No public ComfyUI auto-PimEyes node exists** as of 2026-05 — PimEyes does not ship public API; cubiq/ComfyUI_FaceAnalysis remains in "maintenance only" mode since 2025-04-14. Closest workaround is manual PimEyes web-UI batch upload (~5-10 outputs/min) or Bellingcat OSINT toolkit; open community gap.
- **`wiki/sources/unireasoner.md`** — 1 stub: **No public UniReasoner repo / weights surfaced** as of 2026-05 (no GitHub project matching JHU + Apple author combination from the paper). Closest published Apple work is **AToken** ([machinelearning.apple.com/research/atoken](https://machinelearning.apple.com/research/atoken)) — unified vision tokenizer, code/weights also unreleased. Closest *released* discrete-vision-token + reasoning stack is **Selftok / DDT-LLaMA** (CVPR 2025 Best Paper Honorable Mention) — tokenizer weights released May 2025; full training code pending. Treat UniReasoner as a *target architecture* for compositional faithfulness rather than an installable tool until code drops.

### Pages touched

9 page edits (11 Edit operations) + lint pass + log/ROADMAP/hot updates = 12 file operations. **No new pages created** — verification sweep modifies existing pages only. **No new cross-links added** — edits modified existing content tags rather than adding new bidirectional edges.

### Lint state at end

- 49 indexed pages (unchanged)
- 514 outbound edges (unchanged)
- 0 orphans, 0 bidirectional gaps, 0 dangling related, 0 dangling @-paths, 0 cited-unread stubs, 0 frontmatter issues
- 0 stale `[NEEDS VERIFICATION]` tags

### Verification-sweep complete — cumulative findings

- **Cumulative stub count: 49 stubs resolved** across the verification sweep (A: 7 + B: 6 + C: 14 + D: 18 + E: 4). Higher than the original 37-43 stub estimate; the Path A back-fill ingests carried more workflow-maturity stubs than initial counts suggested. No NEEDS VERIFICATION tags remain dated 2026-05-06.
- **No FLUX.2 Kontext / FLUX.2 Redux variants have shipped** — Black Forest Labs' design choice in FLUX.2 was to absorb Kontext-style edit-by-prompt and Redux-style multi-reference editing into the dev/klein base, rather than ship them as separate node variants. Re-architects the 2026 edit pipeline: FLUX.1 Kontext + FLUX.1 Redux for FLUX.1-Dev workflows; native FLUX.2 dev/klein edits for FLUX.2 workflows. Should propagate as a framing update on `entities/adapters/flux-kontext.md` + `flux-redux.md` ("FLUX.1-only adapters").
- **CharaConsist is FLUX.1-only**; ASemConsist (Dec 2025) is the broader-DiT successor. Future character-consistency work on FLUX.2 / Qwen-Image / Z-Image should track ASemConsist rather than porting CharaConsist.
- **NoobAI XL V-prediction does not transfer to Klein 9B's rectified-flow architecture** — clarification for two-pass face-swap cascade design. The canonical alternative for Klein 9B face-swap is single-stage Klein 9B + **BFS LoRA** ([Alissonerdx/BFS-Best-Face-Swap](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap)) rather than the NoobAI-XL-pass-1 → Klein-9B-pass-2 cascade.
- **bmaltais/kohya_ss has NOT added FLUX.2 / Klein 9B / Z-Image** as of 2026-05; **FluxGym remains FLUX.1-only** (Issue #487 tracks FLUX.2-dev support). The canonical FLUX.2 / Klein 9B / Z-Image trainer in 2026 is **Musubi Tuner + ai-toolkit**. The kohya_ss GUI / FluxGym trainer pair is now firmly the **legacy-FLUX.1 path**.
- **Musubi Tuner architecture coverage as of 2026-05**: HunyuanVideo, HunyuanVideo 1.5, Wan2.1/2.2, FramePack, FLUX.1 Kontext, FLUX.2 dev/klein, Qwen-Image, Z-Image. Wan 2.7 R2V and LTX-2/2.3 are NOT in coverage — track for future updates.
- **PimEyes 2026 budget**: $30-$300/month with 25-searches/day cap on paid tiers. New SaaS entrants (Lenso.ai, eyematch.ai, Copyseeker) widen the multi-engine verification stack — recommend cross-validation across PimEyes + Lenso.ai + FaceCheck.id for production verification protocols.
- **No UniReasoner code drop** as of 2026-05 — Selftok / DDT-LLaMA (CVPR 2025) is the closest released discrete-vision-token reasoning stack. Apple AToken is the closest published Apple work but also unreleased. Treat UniReasoner as a target architecture rather than an installable tool.

### Follow-ups opened

- **Path A back-fill is end-to-end complete on docx sources** through Path A steps 1, 2 (full), 4, plus all verification sub-sweeps A-E. Remaining Path A items: step 3 (Video Generation Models Survey docx → ~10 video-model entity pages); step 5 (notes/frameworks-tools + hardware migration); step 6 (AI Persona Operations + Monetization docx → persona-ops + monetization concept + entity pages).
- **Re-classification candidate**: `entities/adapters/flux-kontext.md` and `entities/adapters/flux-redux.md` should add a "FLUX.1-only" framing in the entity-level summary; FLUX.2 multi-reference workflows are a different surface (native to dev/klein, not a Kontext-class variant). Defer until next-touch ingest.
- **Re-classification candidate**: `entities/training-tools/kohya-ss-gui.md` and `entities/training-tools/fluxgym.md` should add a "legacy FLUX.1-era trainer" framing; Musubi Tuner + ai-toolkit are now the FLUX.2 / Klein 9B / Z-Image canonical paths. Defer until next-touch ingest.
- **Stub for ASemConsist concept page** — when next character-consistency ingest happens, ASemConsist (arxiv 2512.23245, Dec 2025) is the broader-DiT successor to CharaConsist and warrants its own entity page.
- **Stub for BFS LoRA entity page** — Alissonerdx/BFS-Best-Face-Swap is the canonical single-stage Klein 9B face-swap path; warrants a thin entity page when next adapter ingest happens.
- Path A continues with **step 3 (Video Generation Models Survey)** as the next major ingest. Source: `research to be indexed/processed/Video Generation Models Survey 2026.docx` (3 MB). Run preingest_check first.

---

## [2026-05-07] ingest | Video Generation Models Survey 2026 (Path A step 3)

Path A step 3 — back-fill of the May 2026 video-generation deep-research docx (`research to be indexed/processed/Video Generation Models Survey 2026.docx`, 3 MB) into structured wiki pages. First video-domain ingest in HEAVY mode. Companion to the existing pre-HEAVY brief `briefs/video-gen-models.md` (208 lines) which covered the same landscape from a more decision-oriented angle.

Preingest check: `Video Generation Models Survey 2026.docx` confirmed NEW (no prior video-domain source page in wiki/sources/). Other 4 docx in processed/ already ingested or pending step 4/6.

### Created

- `wiki/sources/video-generation-survey-2026.md` — full source page; deep-read; maturity: validated; six-section synthesis (open-weight catalog / closed-API / uncensored fine-tunes / hardware reality / T2V vs I2V workflows / length-quality-consistency reality)
- `wiki/entities/models/wan-2-2.md` — Alibaba MoE 27B/14B-active dual-expert SNR-routed video DiT; 480p/720p @ 24fps; Apache 2.0; foundational pillar of local NSFW video persona work after community LoRA injection (mq-lab / blink / TheYuriLover); 5B TI2V dense bridge for consumer GPUs; maturity: draft
- `wiki/entities/models/hunyuanvideo-1-5.md` — Tencent 8.3B DiT + 3D causal VAE; SSTA (Selective + Sliding Tile Attention) ~2× over FlashAttention-3 for 10s 720p; native 1080p; FP8 GEMM; step-distilled 480p in 8-12 steps; Tencent-shipped LoRA tuning + community NSFW LoRAs (`nsfwsks` trigger); maturity: draft
- `wiki/entities/models/ltx-2.md` — Lightricks 19B asymmetric joint A/V foundation (14B visual + 5B audio with bidirectional cross-attention); native 4K @ 50fps with synchronized lipsync + foley single-pass; modality-specific VAEs at 1:192; LTX-2 Community License (free commercial under $10M revenue); maturity: draft
- `wiki/entities/models/mochi-1.md` — Genmo 10B AsymmDiT (75% visual / 25% text resource allocation, single T5-XXL encoder); 30fps fluid motion; Apache 2.0; aggressive automatic NSFW filter (community bypasses by stripping the safety classifier); 4×80GB native → 24GB FP8 ComfyUI wrappers; maturity: draft
- `wiki/entities/models/cogvideox-1-5.md` — THUDM/Zhipu 5B DiT + 3D VAE integrating text/time/space (no traditional cross-attention); 768p / 10s outputs; torchao INT8 compresses 24GB→7GB (cheapest local entry); Apache 2.0; CogVideoX 2.0 adds native 1080p + CogSound; maturity: draft
- `wiki/entities/models/seedance-2.md` — ByteDance closed-API native A/V model; competes with Veo 3.1 / LTX-2 in joint-foundation class; cloud-only access; included in survey for landscape completeness; maturity: draft
- `wiki/concepts/multi-angle-dataset-prep.md` — 30-50 image identity LoRA dataset construction for video carry; angle/expression/lighting matrix; turnaround-sheet tooling (FLUX.1 Kontext + Character Turnaround LoRA); per-base captioning conventions; counts and over/under-fitting risks; maturity: draft (carried over from Path A step 4 deferral)
- `wiki/concepts/video-identity-inheritance.md` — image-trained character LoRA transfer onto Wan 2.2 / HunyuanVideo 1.5 / CogVideoX; per-base compatibility matrix; first-frame I2V conditioning + video-LoRA fine-tune as the canonical path; failure modes (latent-space mismatch, motion drift, identity wobble); maturity: draft (carried over from Path A step 4 deferral)
- `wiki/concepts/seam-stitching-strategies.md` — overcoming per-call clip length cap (5-10s); GVS / latent-chaining / FramePack / sliding-window; Wan I2V chained-clip workflow; identity drift and motion-vector continuity; modal 2026 production pattern for 30-60s persona clips; maturity: draft

### Updated

- `wiki/sources/synthetic-character-consistency-survey.md` — +video-generation-survey-2026, +multi-angle-dataset-prep, +video-identity-inheritance backlinks; updated: 2026-05-07
- `wiki/entities/models/qwen-image-2512.md` — +video-generation-survey-2026, +video-identity-inheritance, +multi-angle-dataset-prep backlinks
- `wiki/entities/models/flux-2-klein.md` — +video-generation-survey-2026, +video-identity-inheritance, +multi-angle-dataset-prep backlinks
- `wiki/entities/models/z-image-turbo.md` — +video-generation-survey-2026, +video-identity-inheritance backlinks
- `wiki/concepts/de-censoring-techniques.md` — +video-generation-survey-2026, +wan-2-2, +hunyuanvideo-1-5, +mochi-1, +cogvideox-1-5 backlinks
- `wiki/concepts/censorship-tier-taxonomy.md` — +video-generation-survey-2026, +wan-2-2, +hunyuanvideo-1-5, +ltx-2, +mochi-1, +cogvideox-1-5 backlinks
- `wiki/entities/adapters/pulid.md` — +video-generation-survey-2026, +video-identity-inheritance backlinks
- `wiki/index.md` — added 1 source row, 6 video model rows, 3 concept rows. Removed Video Generation Models Survey from "not yet back-filled" sources list. Removed "(other expected models: HunyuanVideo + remaining video models → Path A step 3 video survey)" follow-up from Models section.
- `wiki/log.md` — this entry.

### Archived

- `research to be indexed/processed/Video Generation Models Survey 2026.docx` → `raw-sources/Video Generation Models Survey 2026.docx`

### Pages touched

10 new + 7 updated + 2 meta = **19 pages**. Wiki now 59 indexed pages; cumulative edges to be reported by lint.

### Cross-cutting findings

- **Per-model uncensorability tier varies sharply**: Wan 2.2 = scrubbed-but-recoverable (LoRA injection viable); HunyuanVideo 1.5 = Tencent-shipped LoRA infrastructure + community NSFW LoRAs; Mochi 1 = Apache 2.0 with bypassable inference-time safety classifier; CogVideoX = lowest-friction Apache 2.0 base for community uncensored fine-tuning. LTX-2 + Seedance 2.0 are joint A/V class with weaker community LoRA ecosystems as of May 2026.
- **Video-domain de-censoring inherits the image-domain 5-tier taxonomy** but with one new pattern: **abliterated text-encoder swap** (replace the safety-aligned text encoder with a permissive one) is more practical for video models because the encoder is often a separately-loaded module in ComfyUI workflows.
- **Length-quality-consistency reality check**: 5-10s native clip length is a *hard* per-call cap for current open-weight video models; the 2026 production pattern for 30-60s persona clips is **GVS / latent-chaining / FramePack** seam-stitching with first-frame I2V conditioning carry. Identity drift across seam boundaries is the dominant failure mode.
- **Hardware reality**: 24 GB VRAM is the practical floor for production video work in 2026 (HunyuanVideo 1.5 FP8 / Wan 2.2 FP8 / Mochi 1 FP8). CogVideoX 1.5 + INT8 (torchao) is the cheapest local entry at ~7 GB. Native 80 GB+ requirements are masked by FP8 / INT8 / GGUF community wrappers.
- **Multi-angle dataset prep + video identity inheritance** form the canonical bridge from image-domain persona work into video-domain carry. The image-trained character LoRA does not transfer cleanly across base architectures; the production-ready path is image LoRA → first-frame I2V conditioning + video-LoRA fine-tune on the target video base.

### Follow-ups opened

- **Path A step 3 complete**. Path A back-fill is now end-to-end complete on docx sources through steps 1 + 2 + 3 + 4 + verification A-E. Remaining Path A items: step 5 (notes/frameworks-tools + hardware migration) and step 6 (AI Persona Operations + Monetization docx → persona-ops + monetization concept + entity pages).
- **Stub for ASemConsist concept page** carried from verification sub-sweep D (Dec 2025 paper, broader-DiT successor to CharaConsist). Defer until next character-consistency ingest.
- **Stub for BFS LoRA entity page** carried from verification sub-sweep D (Alissonerdx/BFS-Best-Face-Swap; canonical single-stage Klein 9B face-swap). Defer until next adapter ingest.
- **Wan 2.7 R2V** (reference-to-video) and **LTX-2 / 2.3** trainer paths beyond Musubi Tuner — track when video-LoRA training tooling lands those bases.
- **CogVideoX 2.0 + CogSound** native-audio capability — separate page when CogSound integration matures beyond research preview.
- Several entity stubs carry `[NEEDS VERIFICATION 2026-05-07]` flags (Wan 2.2 community LoRA author lineage; HunyuanVideo 1.5 step-distill GitHub source; Mochi 1 safety-classifier strip mechanics; LTX-2 audio drift on >10s dialogue; CogVideoX 2.0 release status; Seedance 2.0 API pricing). Resolve in a future verification sub-sweep.

---

## [2026-05-07] ingest | Path A step 6 — Persona Operations + Monetization (paired docx)

Path A step 6 — back-fill of two paired May 2026 deep-research docx (`research to be indexed/processed/AI Persona Operations Software Stack.docx`, 3.0 MB; `research to be indexed/processed/AI Personas_ Monetization, Ethics, Law.docx`, 3.1 MB) into structured wiki pages. Final Path A docx-source ingest. Companion to the existing pre-HEAVY brief `briefs/persona-consistency.md`. Per workspace scope (MEMORY.md "skip platforms/policy"), platforms-and-policy material is curated faithfully into the research/curation layer but **deprioritized** in the active build track — concept pages explicitly flag this scope split.

Preingest check: both docx confirmed NEW (sha256 c517fa7e... and 92800ad2...). No prior persona-ops or persona-monetization source pages in wiki/sources/.

### Created

**Sources (2)**

- `wiki/sources/persona-ops-stack-2026.md` — operations stack docx (7-axis architecture: scheduling / multi-account / DM / voice / orchestration / pipelines / calendar)
- `wiki/sources/persona-monetization-2026.md` — monetization + ethics + law docx (case studies, revenue mechanics, failure modes, payment rails, legal regimes)

**Concepts (6)**

- `wiki/concepts/persona-ops-stack.md` — umbrella architecture overview; reference architecture diagram; tier ladders (solo → enterprise $100K-300K build); 2026 strategic shifts (Reddit/X → Telegram, hosted-LLM dead-end, voice-clone open-sourcing, Model Routers)
- `wiki/concepts/persona-monetization-models.md` — revenue mechanics (DM/PPV/tips ≫ flat subs); Fanvue $100M ARR / 20% commission; ROI math + cost-arbitrage
- `wiki/concepts/persona-failure-modes.md` — 5-class catalog (account-bans / doxxing / payment-freezes / DMCA / tax); operational hygiene checklist
- `wiki/concepts/persona-payment-rails.md` — high-risk processor catalog; Payment Orchestration pattern; de-banking risk; 15-20% effective gateway take; build-track scope-flagged as research-layer reference
- `wiki/concepts/persona-legal-landscape.md` — 4 active regimes (US 2257 + state age-verification + UK OSA/DUAA s.138 + EU AI Act Article 50 Aug 2026); active litigation
- `wiki/concepts/persona-content-cadence.md` — AI-slop pivot from volume → 3-5 quality posts/wk; calendar automation patterns; build-track LoRA-stability implications

**Entities (5)**

- `wiki/entities/persona-ops/postiz.md` — modal 2026 SFW persona scheduler ($29/mo or self-host free)
- `wiki/entities/persona-ops/sillytavern.md` — de-facto NSFW DM frontend with character cards + lorebooks + RAG + 128K context
- `wiki/entities/persona-ops/fish-speech.md` — TTS-Arena2 leader May 2026; zero-shot from 10-30s reference audio
- `wiki/entities/persona-ops/n8n.md` — modal 2026 self-hosted orchestration; visual workflow + 400+ integrations + AI agent nodes
- `wiki/entities/personas/aitana-lopez.md` — most-documented Tier 1 AI persona case study (The Clueless Agency, Barcelona; >$20K/mo by May 2026)

### Updated (backlinks added during ingest)

- `wiki/concepts/persona-consistency-methods.md` — backlink from new persona-ops-stack umbrella concept
- `wiki/concepts/likeness-collision-verification.md` — backlinks from persona-failure-modes and persona-legal-landscape (verification gate)
- `wiki/concepts/character-dna-templates.md` — backlink from sillytavern entity (character card / lorebook parallel)
- `wiki/concepts/multi-angle-dataset-prep.md` — backlink from persona-content-cadence (LoRA-stability implication)

### Archived

- `research to be indexed/processed/AI Persona Operations Software Stack.docx` → `raw-sources/`
- `research to be indexed/processed/AI Personas_ Monetization, Ethics, Law.docx` → `raw-sources/`

### Pages touched

13 new + ~4 updated + 2 meta = **~19 pages**. Wiki now ~72 indexed pages; cumulative edges to be reported by lint.

### Cross-cutting findings

- **The 2026 NSFW persona-ops stack is fully open-source-self-hosted** along the critical-path tools: Postiz (scheduling), SillyTavern + local Qwen 3 / Mistral 3 / Llama 4 (DM), Fish-Speech S2 Pro (voice), n8n (orchestration), ComfyUI (image/video). Hosted-LLM stacks (GPT-5.4 / Gemini 3.1 Pro / Claude 4.6) are categorically NSFW-hostile in 2026.
- **ElevenLabs lost the NSFW voice market** despite top-tier Flash v2.5 SFW quality (75-150ms latency) due to platform-level NSFW ban. Fish-Speech S2 Pro now leads TTS-Arena2 — the open-source replacement is quality-competitive.
- **Distribution surface migration**: Reddit (~200K accounts purged daily April 2026) and X (mass-suspension wave with FaceID biometric verification) drove operators toward Telegram as the durable persona-distribution channel. Fanvue / OnlyFans remain the gated monetization endpoints (with OF zero-tolerance deepfake/face-swap policy from early 2026).
- **Cost-arbitrage via Model Routers** at agency tier: simple NLP tasks → cheap models (GPT-4o-mini class); complex reasoning → premium (Claude 3.5 Sonnet / GPT-5.4). Reported infrastructure savings 60-90%. Mirrors the FLUX-2 / Z-Image-Turbo tier arbitrage in the image generation track.
- **Revenue mechanics are NOT subscription-driven**: bulk of mid-tier and Tier-1 revenue is DM (parasocial messaging) + PPV + tips. NLP-augmented chat where the LLM parses and retains personal fan data is the core engine.
- **Content cadence pivot to 3-5 posts/wk**: algorithmic AI-slop suppression made volume-flooding counterproductive. Quality cadence with narrative progression / varied angles / realistic lighting outperforms. This validates the build-track focus on LoRA stability and multi-angle dataset prep over throughput.
- **Legal regimes converging on transparency**: EU AI Act Article 50 (Aug 2026) mandates machine-readable AI labeling; UK OSA + DUAA s.138 (Feb 2026) explicitly removes "just AI" defense for NCII; US 18 USC 2257 creates a synthetic-persona paradox with up-to-5-year federal exposure. Operators must default to absolute transparency + age-gating + likeness-collision verification regardless of physical location.
- **Workspace scope flag**: per MEMORY.md ("skip platforms/policy"), the persona-monetization + payment-rails + legal-landscape pages are explicitly marked as research-layer reference rather than build-track. The build track focuses on the technical components (local LLMs, voice clones, ComfyUI pipelines, n8n flows, anti-detect browser hygiene). Concept pages call out the scope split inline.

### Follow-ups opened

- **Path A back-fill is now end-to-end complete on all docx sources** (steps 1 + 2 + 3 + 4 + 6 + verification A-E). Remaining Path A item: step 5 (notes/frameworks-tools + hardware migration into wiki/entities/) — low-velocity, no docx source.
- **Tier 2 entity-page candidates** (deferred): Multilogin Pro 10 / GoLogin / Octobrowser anti-detect browsers; Bright Data / IPRoyal residential proxies; CCBill / SegPay payment processors; Supercreator / Infloww NSFW CRM. These are mentioned across the persona-ops-stack and persona-failure-modes / persona-payment-rails pages but don't yet have dedicated entity pages. Build out as needed.
- **Tier 2 persona case studies** (deferred): Emily Pellegrini (GlambaseApp, $5-10K/mo); Lexi Love (Foxy AI outlier, $30K/mo); Kenza Layli (Phoenix AI, Miss AI 2024 winner). Aitana Lopez covers the archetype; others are documented in the source page snippets.
- **NSFW LLM fine-tunes catalog** (deferred): Qwen 3 / Mistral 3 / Llama 4 abliterated and NSFW community fine-tunes warrant their own entity pages when the SillyTavern + DM stack track gets deeper attention.
- **Voice-clone tier-2 entities** (deferred): Qwen3-TTS / F5-TTS / MaskGCT / Coqui XTTS (legacy) covered in fish-speech.md narrative; standalone entity pages deferred until voice-cloning track intensifies.
- **Persona-track build runbook** opportunity: now that persona-consistency (image), video-generation, and persona-ops are all wiki-indexed, a `briefs/persona-end-to-end-runbook.md` synthesizing the full pipeline (LoRA training → image gen → video carry → DM stack → voice notes → orchestration) would be the natural next deliverable when the user wants an action-ready output.

---

## [2026-05-07] triage | W2 inbox triage + HeadsUp source page

W2 PDF inbox (9 papers carried over from prior sessions) triaged against the build-track scope. Verdict: **8 discarded, 1 ingested (thin/skimmed)**.

### Triage outcome

- **7 off-topic** (organoid segmentation / Retinex low-light enhancement / Markov-operator math / aerial imagery school detection / Groningen reservoir geology / Pix2Geomodel reservoir facies / Sentinel2Cap remote-sensing captioning) — moved to `research to be indexed/discarded/` with rationale per PDF in `discarded/TRIAGE-NOTES.md`.
- **1 nominally-adjacent but discarded after read**: `3D Human Face Reconstruction with 3DMM` (NYU student project, arXiv:2605.03996, 6 pages, tutorial-quality recreation of well-established BFM-regression). Single-image-to-3DMM territory already adequately covered by IPAdapter / arcface / PuLID concept pages — no novel build-track contribution. Moved to `discarded/`.
- **1 ingested**: `HeadsUp — Large-Scale 3D Gaussian Head Reconstruction from Multi-View Captures` (Apple, arXiv:2605.04035, 34 pages). Skimmed sections 1-4.6 + conclusion; supplementary not read.

### Created

- `wiki/sources/headsup-3d-gaussian-head.md` — Apple feed-forward 3DGS head reconstruction trained on 10K-subject internal multi-view dataset (16 calibrated cameras, 1000×750). UV-parameterized Gaussians anchored to neutral head template. Two downstream applications motivate the ingest: (a) text-driven novel-identity generation via DiT trained on precomputed latents Z + frozen decoder; (b) blendshape-driven latent animation via transformer F_θ predicting Ẑ_b = F_θ(Z_n, b). State-of-the-art vs Avat3r baseline with >1 OOM fewer Gaussians and N=16-view scaling (Avat3r capped at N=6 by memory). Build-track applicability flagged as bounded by multi-camera rig requirement + closed Apple Internal10K dataset + 16× H100 × 10-day training cost; filed as research-future bridge to 3D-anchored persona consistency rather than deployable today. `read_status: skimmed`, maturity `draft`.

### Updated (backlinks added during ingest)

- `wiki/concepts/multi-angle-dataset-prep.md` — backlink (text-driven novel-identity generation as research-future bridge to dataset-prep workflow at the latent-3D level)
- `wiki/concepts/video-identity-inheritance.md` — backlink (blendshape-driven latent animation as cleanest research demonstration of identity-preserving expression control entirely in latent space)
- `wiki/concepts/persona-consistency-methods.md` — backlink (large-scale feed-forward identity reconstruction as future fifth axis "3D-latent-anchored consistency" complementing the current four 2D-adapter axes)

### Archived

- `research to be indexed/Large-Scale High-Quality 3D Gaussian Head Reconstruction from Multi-View Captures.pdf` → `raw-sources/`
- 8 discarded PDFs → `research to be indexed/discarded/` with `TRIAGE-NOTES.md` audit trail

### Pages touched

1 new + 3 updated + 1 meta (index.md) = **5 pages**. W2 inbox is now empty (all 9 PDFs disposed). Wiki count up to ~73 indexed pages.

### Cross-cutting findings

- **Build-track 2026 still routes through 2D-adapter stacks** (PuLID + LoRA) for persona consistency; 3D-Gaussian-head feed-forward reconstruction (HeadsUp class) is ~1-2 years premature for consumer persona ops. Filed for the 2027-2028 horizon.
- **Apple is the institutional driver** of feed-forward multi-view head reconstruction at scale (Internal10K is 1 OOM larger than any public multi-view face dataset). Closed dataset means consumer reproduction will lag; track for an open-weight or open-dataset successor.
- **Single-view inference does not yet work** for HeadsUp-class methods (N=1 yields blurry results + identity drift). The frontier "single-photo → 3D persona" use case still belongs to GAN-inversion methods (PanoHead / SphereHead / TriPlaneNet) noted as a parallel track in HeadsUp's related work.

### Follow-ups opened

- **Open-source feed-forward 3DGS-head baselines** for build-track-relevant downstream experimentation: stub-track Pippo / Avat3r reimplementation availability when the persona track moves toward 3D-anchored consistency.
- **No active build-track action** triggered by HeadsUp ingest; this is a research-layer reference page, not a workflow change.

### Inbox state

`research to be indexed/` is now empty (excluding `processed/` legacy archive and the new `discarded/` audit folder). W2 closed.

---

## [2026-05-08] Gap-fill sprint — UI, hardware, marketplace, model stubs

**Goal**: Make the wiki usable for a newcomer arriving in the uncensored image-gen universe. Targeted the biggest structural holes left after the HEAVY-mode upgrade.

### New pages created (7)

| Page | Type | Source material |
|------|------|----------------|
| `entities/uis/comfyui.md` | entity (validated) | notes/frameworks-tools.md, survey data, hands-on workspace knowledge |
| `entities/uis/automatic1111.md` | entity (stub) | general SD ecosystem knowledge |
| `entities/uis/forge.md` | entity (stub) | general SD ecosystem knowledge |
| `entities/uis/invokeai.md` | entity (stub) | general SD ecosystem knowledge |
| `entities/uis/swarmui.md` | entity (stub) | general SD ecosystem knowledge |
| `entities/hardware/gpu-guide.md` | entity (validated) | notes/hardware-optimization.md + survey hardware sections |
| `entities/marketplaces/civitai.md` | entity (validated) | survey data, community knowledge |

### Deepened stubs (3)

- **Pony V6** — added `entities/uis/comfyui.md` + `entities/marketplaces/civitai.md` backlinks; validated cross-links to adapter ecosystem
- **FLUX.1 Dev** — added `entities/uis/comfyui.md` + `entities/marketplaces/civitai.md` + `entities/hardware/gpu-guide.md` backlinks; confirmed already-validated content is solid
- **FLUX.2 Klein** — confirmed adapter-port status (PuLID II shipped, InfiniteYou not yet); quality notes validated from survey
- **NoobAI-XL** — upgraded from draft to confirmed community-status claims; added workspace TODOs

### Structural fixes

- Fixed 2 dangling links (typo `latx-2` → `ltx-2` in ComfyUI page; removed `comfyui-omniconsistency.md` reference to non-existent page)
- Cross-linked all 4 new UI stubs bidirectionally
- Added `comfyui.md` back-links to hub pages (flux.md, flux-1-dev.md, pony-v6.md)

### Linter results

- **80 pages indexed**, 855 outbound edges, **0 orphans**, **0 stub quality flags**
- **89 asymmetric edges** remaining — natural for new pages; hub-page reverse-links are additive, not breaking
- **Gap detection**: 0 Type A (cited-unread stubs), 0 Type D (stale NEEDS VERIFICATION), 0 Type E (thin concepts) — **all clear**

### Still needed (backlog)

- `entities/uis/swarmui.md` has 0 inbound refs — needs backlinks from relevant pages
- ~89 asymmetric edges remain — mostly "new page → existing page" without reverse. Acceptable for now; resolve on next touch
- `entities/uis/comfyui.md` needs workflow JSON screenshots
- `entities/hardware/gpu-guide.md` needs per-model × per-GPU benchmark data
- `wiki_lint.py` should be run after any new page additions to catch structural issues early

---

## [2026-05-08] deliverable | Model Selection & Workflow Builder + Beginner Guide

Created two action-ready deliverables for a friend getting started with local AI image generation:

### Created

- `wiki/concepts/model-selection-workflow.md` — decision-support concept page mapping hardware tier + creative goals (style, video, persona?) to one of five canonical starter stacks; includes universal generation workflow diagram, prompting tips per base, upgrade decision table, and cross-cutting decision matrix. Maturity: validated.
- `briefs/beginner-guide-to-persona.md` — complete beginner's guide from zero to posting: hardware verification, ComfyUI setup, model selection, Character DNA writing, first generations, identity adapters, LoRA training overview, likeness collision verification, Postiz posting setup, content cadence, and common beginner mistakes. No prior experience assumed.

### Updated

- `wiki/index.md` — added 1 concept row (model-selection-workflow). Brief not indexed in wiki (lives in briefs/).
- `wiki/log.md` — this entry.

### Cross-cutting

- The model-selection workflow page synthesises content from the existing wiki (hardware guide, model entities, persona-consistency methods, reference-plus-LoRA stacking) into a goal-oriented decision tree rather than a reference-only catalog. It bridges the gap between "I have this GPU and want to start" and "here's exactly what to install and which model to pick."
- The beginner guide is the most accessible entry point in the entire workspace — written for someone who has never generated an AI image, never trained a LoRA, and has never operated a persona. It deliberately omits platform policy / monetization depth (per MEMORY.md scope) and links to the runbook for that.

### Lint state

- No new cross-link issues expected — model-selection-workflow references existing wiki pages via `@path` syntax and all targets exist.
- Briefs index not tracked by wiki lint (different directory).

---

## [2026-05-08] ingest | AI Creator Operations & Compliance Blueprint + AI Persona Launch Strategy Analysis

Two new deep-research docx files dropped into `research to be indexed/`. Both passed preingest check as NEW (no duplicates). Full content read and synthesized into wiki source pages.

### Created

**Sources (2)**

- `wiki/sources/ai-creator-operations-blueprint.md` — operational blueprint for 100% AI-generated synthetic persona agency: KYC/2257 compliance, Florida Protected Series LLC, platform viability matrix (Fanvue/OnlyFans/Patreon/Passes), 4-phase launch sequence, daily ops via OpenRouter/n8n/CRM. Maturity: draft.
- `wiki/sources/ai-persona-launch-strategy-analysis.md` — critical evaluation of synthetic persona deployment methodologies; technical compatibility scored 3/10 for cloud-dependent advice; recommends local Mac Studio/MLX/Draw Things, OpenRouter API with context truncation, IP-Adapter/ControlNet, ComfyUI+AnimateDiff, GEO over SEO; explicit KYC spoofing warning. Maturity: draft.

**Entities (3)**

- `wiki/entities/marketplaces/fanvue.md` — stub (from blueprint §2.1)
- `wiki/entities/hardware/mac-studio.md` — stub (from both documents)
- `wiki/concepts/persona-ops-workflow.md` — stub (synthesis placeholder)

**Concepts (3)**

- `wiki/concepts/geo-vs-seo.md` — stub (from both documents)
- `wiki/concepts/openrouter-chat-workflow.md` — stub (from Launch Strategy §1.2 + §4.2)
- `wiki/concepts/video-identity-inheritance.md` — updated with new source backlinks

### Updated

- `wiki/entities/uis/comfyui.md` — +ai-creator-operations-blueprint.md, +ai-persona-launch-strategy-analysis.md backlinks in both frontmatter and Relations section
- `wiki/concepts/video-identity-inheritance.md` — +both new source backlinks in frontmatter and Relations
- `wiki/index.md` — added 2 source rows (⚠ stub-source), 1 entity row (fanvue), 1 hardware row (mac-studio), 4 concept rows (persona-ops-workflow, geo-vs-seo, openrouter-chat-workflow, video-identity-inheritance updated)

### Archived

- `research to be indexed/AI Creator Operations & Compliance Blueprint.docx` → `raw-sources/`
- `research to be indexed/AI Persona Launch Strategy Analysis.docx` → `raw-sources/`

### Pages touched

2 new sources + 3 new stubs + 3 existing updated + 1 index = **9 pages**.

### Cross-cutting

- Both documents converge on the same architecture: local Apple Silicon generation, OpenRouter LLM routing, GEO-based traffic, Fanvue as primary platform. The Launch Strategy Analysis explicitly rejects KYC spoofing (Octobrowser video spoofing) as wire-fraud-tier risk — aligns with the Operations Blueprint's compliance-first posture.
- Many entity/concept pages referenced by these documents are still stubs — the source pages provide the detailed content; back-fill of dedicated entity pages is deferred to future touches.

---

### Lint state

- New pages are stubs; expected to trigger orphan/gap flags until related pages are back-filled. Run `wiki_lint.py` after commit to verify.

---

## [2026-05-08] Integrate ops blueprint + launch strategy into end-to-end runbook

### Sources engaged

- `sources/ai-creator-operations-blueprint.md` — compliance, platform matrix, 4-phase launch, daily ops
- `sources/ai-persona-launch-strategy-analysis.md` — Mac Studio stack, OpenRouter context mgmt, GEO, IP-Adapter/ControlNet

### Created

- `wiki/runbooks/zimage-setup-runbook.md` (expanded from 1-page setup to full end-to-end runbook with compliance, hardware, identity consistency, video, platform matrix, 4-phase launch, GEO, monetization, troubleshooting)

### Updated

- `wiki/concepts/persona-ops-workflow.md` — expanded stub to full operational lifecycle from both source docs (4-phase framework, daily ops, compliance checklist)
- `wiki/concepts/geo-vs-seo.md` — enriched stub with S-E-T framework, schema markup, geographic anchoring, social funnel automation
- `wiki/concepts/openrouter-chat-workflow.md` — expanded stub with context window management script, positive-framing prompt design, n8n integration architecture
- `wiki/entities/hardware/mac-studio.md` — expanded stub with performance benchmarks, Draw Things vs ComfyUI comparison, power/acoustics notes
- `wiki/entities/marketplaces/fanvue.md` — expanded stub with Manager Accounts detail, revenue data, TOS compliance, platform alternatives
- `wiki/entities/uis/comfyui.md` — added Apple Silicon performance notes, custom node install commands, model compatibility matrix, dual-pass pipeline patterns, Draw Things hybrid workflow
- `wiki/runbooks/day-1-checklist-for-friend.md` — restructured into 5 phases (Infrastructure/Legal → Hardware → Persona Creation → Video → Platform/Marketing) with full compliance checklist
- `wiki/index.md` — updated Z-Image Turbo runbook entry with expanded tag set

## [2026-05-08] ingest | 3 new source documents (content factory + persona narrative)

### Created (3 source pages)

- `wiki/sources/ai-content-factory-workflow-design.md` — Windows multi-GPU inference factory: VRAM isolation, CUDA fallback disabling, TensorRT quantization, tri-layered character consistency (IP-Adapter + PuLID + ControlNet), dual-layer RAG, ExifTool metadata scrubbing + watermarking. 86 references.
- `wiki/sources/mac-studio-ai-content-factory-design.md` — Apple Silicon content factory: UMA `iogpu.wired_limit_mb` bypass, MLX vs llama.cpp benchmarks (+37% sustained), vllm-mlx 4.3× concurrent batching, KV cache q4_0 quantization, IP-Adapter-FaceID/InsightFace pipeline, ReAct agentic workflows via OpenRouter. 87 references.
- `wiki/sources/virtual-persona-narrative-development-strategy.md` — Persona narrative engineering: parasocial PSR framework, Hyper-Competent Imposter Syndrome flaw design, OpenRouter Agent SDK CYOA storylines, 4-pillar GEO strategy, Schema.org Person markup, independent lore wiki architecture, 12-month narrative arc mapped to Davie FL. 98 references.

### New pages (3)

- `wiki/sources/ai-content-factory-workflow-design.md`
- `wiki/sources/mac-studio-ai-content-factory-design.md`
- `wiki/sources/virtual-persona-narrative-development-strategy.md`

### Updated (5 pages)

- `wiki/entities/hardware/mac-studio.md` — added UMA bypass (`iogpu.wired_limit_mb`), MLX vs llama.cpp benchmarks, KV cache quantization
- `wiki/entities/uis/comfyui.md` — added Windows multi-GPU isolation, TensorRT integration, tri-layered consistency pipeline
- `wiki/entities/adapters/ip-adapter.md` — added FaceID/InsightFace biometric pipeline detail, FaceID-Plus dual-signal architecture
- `wiki/concepts/persona-consistency-methods.md` — added Axis 2 tri-layered injection architecture with control step tuning and scheduler selection
- `wiki/concepts/geo-vs-seo.md` — enriched with 4-pillar GEO framework from persona narrative strategy doc
- `wiki/concepts/persona-ops-workflow.md` — added dual-layer RAG architecture, ReAct agentic orchestration, temporal memory governance

### Cross-cutting

- All three source docs converge on: deterministic character consistency via adapter injection (not LoRA-only), agentic memory as dual-layer RAG, post-processing metadata hygiene as operational requirement
- Windows and Mac Studio factory designs provide platform-parallel architectures for the same persona-ops pipeline
- Persona narrative strategy connects content engineering to GEO/discoverability — bridges the gap between generation and audience-building

- Both source documents converge on: local Apple Silicon generation, OpenRouter LLM routing, GEO over SEO, Fanvue as primary platform, strict KYC compliance (no spoofing)
- Day-1 checklist now bridges from raw hardware setup through to platform monetization, previously started mid-pipeline
- Runbook now serves as single entry point for the full persona operation lifecycle; individual concept/entity pages provide depth on each subsystem

---

## [2026-05-08] ingest | Synthetic Media IP Financial Roadmap (full)

Full ingest of a comprehensive 24-month financial and strategic roadmap for synthetic media IP commercialization. Document covers corporate architecture (Florida Series LLC), compute unit economics, Web3 monetization (fan tokens, token gating, crypto gateways), SEC regulatory framework, and IP valuation/exit engineering.

### Created (6)

**Sources (1)**
- `wiki/sources/synthetic-media-ip-financial-roadmap.md` — full roadmap: Series LLC structure, compute economics ($0.005/img, $0.48/min video), Web3 stack, SEC 2026 digital collectible guidance, VC valuation benchmarks (15–50x multiples), 24-month execution plan. Maturity: validated.

**Concepts (4)**
- `wiki/concepts/synthetic-media-corporate-structure.md` — Florida Protected Series LLC taxonomy (Master LLC + IP Holding Cell + per-persona ops series), horizontal liability shield, S-Corp/C-Corp tax elections, FL R&D Tax Credit, regional incentives. Maturity: draft.
- `wiki/concepts/synthetic-media-compute-economics.md` — unit economics for image ($0.005 on RTX 4090) and video ($0.48/min on A100 with open-weight models), 90% margin architecture, commercial API vs self-hosted comparison, hidden idle-burn costs. Maturity: draft.
- `wiki/concepts/synthetic-media-web3-monetization.md` — 4-layer decentralized revenue stack: crypto payment gateways (BVNK/Triple-A), fan token economy (Solana/pump.fun), token-gating infrastructure (Collab.Land/Guild.xyz), AI agent revenue ($2K–$10K/mo). SEC 2026 digital collectible classification guidance. Maturity: draft.
- `wiki/concepts/synthetic-media-ip-valuation.md` — IP valuation framework (data + model weights), VC benchmarks (Burn Multiple <1.5x, CAC Payback <12mo, Rule of 40), SAFE vs convertible notes, exit strategies (family offices, Web3 acquirers, Dapper/Brud precedent). Maturity: draft.

**Entities (1)**
- `wiki/entities/models/open-sora.md` — open-weight DiT video model (HPC-AI Tech), Apache 2.0, ~$0.48/min on A100 cloud, recommended for cost-effective DTC video production. Maturity: draft.

### Updated (8)

- `wiki/sources/ai-creator-operations-blueprint.md` — +synthetic-media-corporate-structure.md, +synthetic-media-ip-financial-roadmap.md to related
- `wiki/concepts/persona-ops-workflow.md` — +synthetic-media-corporate-structure.md, +synthetic-media-ip-financial-roadmap.md to related
- `wiki/concepts/persona-monetization-models.md` — +synthetic-media-web3-monetization.md, +synthetic-media-ip-valuation.md to related
- `wiki/concepts/persona-payment-rails.md` — +synthetic-media-web3-monetization.md to related
- `wiki/entities/hardware/gpu-guide.md` — +synthetic-media-compute-economics.md, +synthetic-media-ip-financial-roadmap.md to related
- `wiki/entities/models/wan-2-2.md` — +open-sora.md, +synthetic-media-compute-economics.md to related
- `wiki/entities/models/hunyuanvideo-1-5.md` — +open-sora.md, +synthetic-media-compute-economics.md to related
- `wiki/entities/models/cogvideox-1-5.md` — +open-sora.md, +synthetic-media-compute-economics.md to related

### Archived

- `research to be indexed/Synthetic Media IP Financial Roadmap.docx` → `raw-sources/`

### Pages touched

6 new pages + 8 existing updated + 1 index = **15 pages**.

### Lint state

- 5 new pages are stubs (⚠); expected to resolve as back-fill content accumulates.
- ~89 asymmetric edges remain (mostly new→existing without reverse link); acceptable.
- Run `wiki_lint.py` after commit to verify structural integrity.

### Cross-cutting

- First document to provide **quantitative financial modeling** ($/image, $/min, margin calculations) for the synthetic media domain.
- Fills 5 major wiki gaps: corporate structure economics, compute economics, Web3 monetization, fan tokens/token gating, IP valuation.
- Connects previously siloed domains (legal structure + GPU costs + revenue architecture + exit strategy) into a single coherent playbook.
- Open-Sora 2.0 emerges as a cost-competitive open-weight video alternative alongside Wan 2.2 and HunyuanVideo 1.5.

---

## [2026-05-09] lint-fix | Close bidirectional gap on synthetic-media-compute-economics

CogVideoX 1.5 entity page was missing reciprocal backlink to `concepts/synthetic-media-compute-economics.md`. The concept page's `## Relations` section already listed the entity pages, but the entity pages' frontmatter `related` fields didn't include the concept — a classic one-way ingest omission.

### Fixed

- `entities/models/cogvideox-1-5.md` — added `concepts/synthetic-media-compute-economics.md` to `related:` frontmatter and `## Relations` inline list
- `concepts/synthetic-media-compute-economics.md` — added `entities/models/wan-2-2.md`, `entities/models/hunyuanvideo-1-5.md`, `entities/models/cogvideox-1-5.md` to `related:` frontmatter (Relations section already had them)

### Linter result

Bidirectional gap for `synthetic-media-compute-economics.md` resolved. Remaining gaps (58) are all pre-existing.

---

## [2026-05-09] research | Prompt engineering & two-pass workflow for uncensored generation

Deep research into practical uncensored image generation techniques — prompt structure, negative prompts, CFG guidance, and multi-pass refinement workflows across all major model families (SDXL/Pony/Illustrious, FLUX, Z-Image, Qwen-Image).

### Created (2 concept pages)

- `wiki/concepts/prompt-engineering-uncensored.md` — model-specific prompt formats (Danbooru tags for SDXL, dual CLIP-L+T5 for FLUX, DiT-native natural language), negative prompt strategies per model family, CFG scale tables, common failure modes and prompt-level fixes. Sourced from 20+ community references (Reddit, CivitAI, GitHub, model docs). Maturity: validated.
- `wiki/concepts/two-pass-generation-workflow.md` — standard 2026 production pipeline: T2I composition pass → I2I detail/refinement pass → targeted inpainting → upscaling. Per-model denoise tables, pipeline diagrams, model-pairing recommendations (Pony→Juggernaut, FLUX+NSFW LoRA, Z-Image single/two-pass). Maturity: validated.

### Updated (4 pages — cross-links + content)

- `wiki/concepts/reference-plus-lora-stacking.md` — added `prompt-engineering-uncensored.md` and `two-pass-generation-workflow.md` to Relations; added CLIP-L vs T5 mismatch failure mode (dual-encoder degradation of ~50-75% when both receive identical text)
- `wiki/concepts/de-censoring-techniques.md` — added `prompt-engineering-uncensored.md` and `two-pass-generation-workflow.md` to Relations
- `wiki/concepts/model-selection-workflow.md` — added `prompt-engineering-uncensored.md` and `two-pass-generation-workflow.md` to Relations
- `wiki/index.md` — added 2 new concept rows (prompt-engineering-uncensored, two-pass-generation-workflow)

### Cross-cutting

- Research closes a critical wiki gap: the existing model-catalog and de-censoring pages described *what* models to use but lacked the *how* — practical prompt-level and workflow-level guidance for actually generating uncensored images. These two new pages fill that gap.
- Key community consensus: (1) Danbooru tags remain king for SDXL NSFW models; (2) FLUX dual-encoder separation (CLIP-L keywords + T5 prose) is widely misunderstood and under-documented; (3) two-pass T2I→I2I is the modal production pattern across all bases; (4) Z-Image Turbo's CFG=0 paradigm is fundamentally different from SDXL/FLUX guidance.

### Follow-ups

- `prompts/github-repo-eval.md` — image-gen-specialized Phase-0 audit prompt still needs to be shipped (backlog item from 2026-05-08)
- `concepts/persona-ops-workflow.md` — still a stub; could be deepened with the new workflow content

## [2026-05-14] cross-wiki route | voicebox — Local-First AI Voice Studio

Cross-wiki stub routed from `@osint-wiki/entities/tools/voicebox.md`.
- Created wiki/entities/voicebox.md (stub)

## [2026-05-15] cross-wiki route | OmniVoice — Zero-Shot Voice Cloning for 600+ Languages

Cross-wiki stub routed from `@osint-wiki/entities/tools/omnivoice.md`.
- Created wiki/entities/omnivoice.md (stub)

## [2026-05-15] cross-wiki route | Open-Generative-AI — Local-First Generative Media Platform

Cross-wiki stub routed from `@osint-wiki/entities/tools/open-generative-ai.md`.
- Created wiki/entities/open-generative-ai.md (stub)

## [2026-05-15] cross-wiki route | gracia.ai — Gaussian Splatting volumetric video

Cross-wiki stub routed from `@osint-wiki/sources/eval-github-repos-2026-05-13.md`.
- Created wiki/concepts/2026-05-13_gracia-ai-volumetric-video.md (stub)

## [2026-05-16] ingest (cross-wiki route from OSINT) | SANA-WM — Efficient Minute-Scale World Modeling with Hybrid Linear Diffusion Transformer

Cross-wiki ingest: the NVIDIA paper "SANA-WM" (arXiv:2605.15178v1, 2026-05-14) was dropped into the OSINT workspace inbox but is entirely off-topic for OSINT/finance — it is a video / world-model generation paper, primary fit image-gen. Routed here and ingested as a full source page (deep-read of abstract + intro). Raw file canonical at `cemini-librarian:/opt/cemini-bulk/research/2605.15178v1.pdf`. No OSINT backlink (no OSINT page exists for it).

- Created wiki/sources/sana-wm-minute-scale-world-model.md (source, deep-read, validated) — NVIDIA's 2.6B open-source video world model: one-minute 720p, 6-DoF camera control, hybrid GDN/softmax linear attention, dual-branch camera control, two-stage long-video refiner, metric-scale pose annotation; ~213K clips / 15d on 64 H100 / 60s clip on a single GPU / distilled RTX 5090 NVFP4 variant 34s; up to 36× throughput vs baselines; LTX2 tokenizer
- Created wiki/entities/models/sana-wm.md (entity, validated) — the model itself; extends the SANA linear-DiT lineage into camera-controlled world modeling
- Created wiki/concepts/world-models-video-generation.md (concept, stub) — action-conditioned explorable video generators vs prompt-to-clip T2V/I2V
- Created wiki/concepts/camera-controlled-video-generation.md (concept, stub) — conditioning video on an explicit 6-DoF camera trajectory; dual-branch design vs temporal VAE compression
- Created wiki/concepts/hybrid-linear-attention.md (concept, stub) — interleaving Gated DeltaNet linear blocks with periodic softmax attention for minute-scale long-context modeling
- Updated wiki/entities/models/sana.md — added SANA-WM / source / hybrid-linear-attention backlinks; bumped updated
- Updated wiki/entities/models/ltx-2.md — added SANA-WM / source backlinks (SANA-WM uses the LTX2 tokenizer as its video latent codec); bumped updated
- Updated wiki/sources/video-generation-survey-2026.md — added SANA-WM source backlink (adjacent video-gen ingest); bumped updated
- Updated wiki/index.md — added 1 source, 1 model, 3 concept rows

## [2026-05-21] ingest | cross-wiki brief triage — 18 briefs processed, 2 stub entities created, 2 concept pages enhanced

Full triage of all 18 briefs in `briefs/` (the gitignored deliverables directory):
- 6 briefs were already ingested (content existed in wiki pages) — marked `processed: 2026-05-21` only
- 2 briefs are dead-end/reference-only with no wiki-promotion value — marked `processed: 2026-05-21` only
- 4 cross-wiki tool-eval briefs promoted — 2 became stubs, 2 were content already present
- 6 large persona-ops briefs — content folded into existing wiki pages

### Stub entities created (2)

- `wiki/entities/persona-ops/delive.md` — Apache-2.0 system-audio capture + 12 ASR backends + 60+ languages. Persona-ops application: voice/TTS synchronization for character consistency workflows; MCP server + Bearer-auth for Claude Code integration. Sourced from K55 and K54 cross-wiki tool eval briefs.
- `wiki/entities/persona-ops/moneyprinter.md` — MIT-licensed short-form video automation (MoviePy-based, 13.3k★). **License-corrected** from the K54 eval's phantom AGPL-3.0 claim — `gh api` confirms MIT. Candidate for persona-ops short-form content workflows.

### Concept pages enhanced (2)

- `wiki/concepts/persona-ops-stack.md` — added distribution-channel tooling (Reddit: Social-Rise/Postpone/Conbersa; Telegram: Manychat/Botpress; X/Twitter: Hypefury/Typefully; OF/Fanvue); added voice-sync (DeLive) and video-automation (MoneyPrinter, yt-dlp) tools. Enhanced from ~111 to ~140 lines.
- `wiki/concepts/persona-monetization-models.md` — added detailed Tier 1 case studies: Aitana Lopez (€3K/mo avg, 392K IG, specific brand partners), Emily Pellegrini ($9,688 first 6 weeks Fanvue-confirmed, $100K lifetime), Lil Miquela (~$125M valuation, Dapper Labs acquisition).

### Backlink fixes (3)

- `wiki/entities/persona-ops/n8n.md` — added reciprocal backlinks to delive + moneyprinter
- `wiki/entities/persona-ops/fish-speech.md` — added reciprocal backlink to delive
- `wiki/concepts/persona-content-cadence.md` — added reciprocal backlink to moneyprinter

### Index updated

- `wiki/index.md` — added DeLive and MoneyPrinter entries under Persona-ops tools

### Lint state

0 hard errors maintained. All 72 cross-wiki references resolve.

## [2026-06-13] ingest | K114 — MentisOculi visual reasoning limits

**Source**: `research to be indexed/` — daily digest fetch (2026-06-13 sweep); federation K114 cross-wiki ingest.

- **NEW** `@sources/arxiv-2602-02465-mentisoculi-visual-reasoning-limits-2026-06-13.md` (read) — five procedural tasks; UMM visual CoT ineffective vs text MLLMs; generation + interpretation errors
- **NEW** `@concepts/machine-mental-imagery.md` — visual reasoning spectrum synthesis
- **NEW** `@entities/benchmarks/mentisoculi.md` — benchmark entity (Form Board, Hinge Folding, Paper Fold, Rush Hour, Sliding Puzzle)
- **Updated** `holistic-visual-tokenizer-umm.md`, `index.md`
- **PDF** remains in inbox pending `raw-sources/` move — operator-gated per ingest ritual

## [2026-08-14] cross-wiki route | MLLM-Routed Heterogeneous Ensembles (arXiv:2608.13463)

- **NEW** `@sources/arxiv-2608-13463-mllm-routed-ensembles-routed.md` — ARMDIL MLLM-routed cross-dataset classification (ResNet/DINO/CLIP, 38-class unified head). Held as image-gen primary; cyber holds OOD stub (`wont_wire`).
- **Updated** `index.md`

## [2026-10-24] runbook | Local Mac image + uncensored director (M4 Air 16 GB)

- **NEW** `@runbooks/mac-local-image-director.md` — local-only path for a 16 GB M4 Air: Draw Things + one SDXL checkpoint (Pony V6 / NoobAI / Illustrious) + Ollama `huihui_ai/qwen3-abliterated:8b`. Covers the storage budget (22 GB free cannot hold the stack), external-SSD model relocation for both apps, 16 GB inference settings, a fixed director output contract, and the hardware-excluded workloads (FLUX.2 Klein, Wan 2.2, LoRA training).
- **Why** — RunPod terms ban graphic adult content and the ban covers stored content, so local generation is the only zero-host-policy path. Video has no MPS path at all.
- **Variant added** — director moves to a small RunPod GPU pod (text only, no network volume needed), dropping the local footprint to ~8 GB so the stack fits without an external drive. SSH tunnel keeps the unauthenticated Ollama port closed. Sizing table added: `:30b-a3b` (MoE, 3B active) recommended over dense `:32b` for answer speed. Director shares no state with Draw Things, so a remote pod needs no return path.
- **Identity section added** — Step 4b: IP-Adapter-FaceID import (minutes) vs LoRA trained in Draw Things (overnight). Corrects the earlier "Air cannot train" claim: Draw Things can, slowly.
- **Step 4c added** — train on an ephemeral RunPod pod: strip EXIF with `sips`, upload processed crops only, no volume, wipe and terminate. States plainly that a remote GPU must read the pixels, so "photos stay local" and "train remotely" cannot both hold.
- **Base-family fork documented** — anime (Pony/NoobAI/Illustrious) vs photoreal (Lustify/Juggernaut/Epicrealism) SDXL fine-tunes. The trained LoRA must match the generator family, so the choice is made in Step 3, before training. Score tags are Pony-only.
- **Realism pass finalized** — Deep research 2026-10-24. Decisive constraint: Draw Things trains LoRA only for SDXL 1.0 / Flux.1 dev / Kwai Kolors / SD3 Medium, so Z-Image Turbo (supported, 6B, ~4 GiB at 6-bit, better photoreal skin) cannot carry a likeness. Plan set to Lustify V8 + kohya on RunPod at 1024/rank 32/LR 1e-4/1500-2000 steps, generation local at LoRA 0.7-0.9. Local-training fallback documented (8-bit SDXL, rank 8-16, 512, overnight). Dataset selection rules added: no beauty filters, varied distance/angle/expression.
- **Updated** backlinks: `gpu-guide.md`, `pony-v6.md`, `noobai-xl.md`, `illustrious-xl.md`, `flux-2-klein.md`, `model-selection-workflow.md`, `de-censoring-techniques.md`, `censorship-tier-taxonomy.md`, `reference-plus-lora-stacking.md`, `prompt-engineering-uncensored.md`, `persona-legal-landscape.md`, `heretic.md`, `runpod-unified-gen-stack.md`, `index.md`

## [2026-10-24] run | First LoRA trained end to end on RunPod

- **Executed** `scripts/lora/prep_dataset.sh` on 7 HEIC photos → 6 kept (img_02 dropped: two other people in frame, not croppable without producing a transparent strip). 1024-long-edge JPEG, EXIF stripped, captions written from inspection.
- **Checkpoint:** Lustify **V9 ZENITH** (CivitAI model 573152, version 3045803, SDXL 1.0, 6.5 GB). **V10 is Krea 2** — 11.9 GB, different architecture, cannot be trained by kohya or Draw Things. Recorded in the runbook.
- **Pod:** RTX 4090 24 GB, SECURE, EUR-IS-2, $0.89/hr, container disk 80 GB, no volume. Created and terminated via `rest.runpod.io/v1` with a `rpa_` key.
- **Training:** 1000 steps, rank 16 / alpha 8, LR 5e-5, UNet-only, gradient checkpointing + cache_latents + sdpa. 1.17 it/s, ~14 min, 9.2 GB VRAM, loss 0.167 → 0.127. Five checkpoints at 250/500/750/1000 + final.
- **Pulled:** `likeness.safetensors` and `likeness-step00000750.safetensors`, 170,543,888 bytes each, size-matched to the pod. Pod wiped and terminated; pod list confirms empty.
- **Runbook updated** with the verified kohya recipe and seven failure modes (diffusers missing, accelerate/python mismatch, transformers 5.x CLIPTextModel, torchvision nms, `N_name` folder prefix, `--enable_bucket`, 1024 OOM).

## [2026-10-24] run | Headless Draw Things CLI unblocks generation

- **Installed** `draw-things-cli` v26.1023.0 (276 MB universal binary) to `~/.local/bin`. The GUI app was moved to Trash; the CLI needs no App Store account either.
- **Root cause of `Error: tensorNotFound`**: `models import` accepts checkpoints only — it expects an autoencoder and text encoders. A LoRA is never imported; it is copied into the models directory and referenced through `--config-json`.
- **Working recipe**: import Lustify V9 with `--dry-run` first to read the inferred spec, then import for real (pulls CLIP bigG, SDXL VAE, CLIP ViT-L as companions). Copy the LoRA in. Generate with `loras[].version` = **`sdxlBase`**.
- **Verified**: 1024×1024, 20 steps, seed 42 → 110 s total, ~4.98 s per step on an M4 Air 16 GB. LoRA at 0.8 applies and the output is photoreal.
- **Freed**: uv cache 6.0 GiB (211,013 files) after stopping the tradingview-mcp process that held its lock; npm 268 MB; pip/bun/whisper/pre-commit ~340 MB; the 6.9 GB source safetensors after a successful test render. Disk 17 GB free.
- **Runbook updated** with Step 6b — the headless generation recipe.

## [2026-10-24] close | Local likeness pipeline — lessons filed, machine cleared

- **NEW** `@concepts/local-likeness-lora-lessons.md` — the durable record of one complete attempt: cost (~$1.35), the ToS/hardware/training split that decides where each step runs, dataset face-coverage as the failure point, the two-checkpoint identity diagnostic, seven environment traps, `models import` misuse, the Krea-2 checkpoint trap, and the storage arithmetic on a 16 GB laptop.
- **Verdict**: pipeline works — photoreal output, 90-110 s per 1024 px image locally. **Likeness failed**: six photos with only two face-dominant frames produced a body-accurate, face-poor LoRA. Retrain requires 8-10 portraits and a rare single-token trigger; it is not an editing problem.
- **Backlinks** added to 12 related pages; index row added.
- **Personal artefacts removed** from the machine at operator request: source photos, dataset, trained LoRA, imported models, renders, CLI binary. The reusable code (`scripts/lora/`) and this knowledge stay.

## [2026-10-25] tooling | Pony V7 weights status confirmed

- `index.md` carried `[NEEDS VERIFICATION 2026-05-06]` against Pony V7's weights-release status. Resolved: weights are released at `purplesmartai/pony-v7-base` on Hugging Face and on CivitAI 1901521, Apache-2.0 with restrictions, 7B parameters, GGUF quants available. Marked `[CONFIRMED 2026-10-25]`.
- The source page `entities/models/pony-v7.md` had already resolved this on 2026-05-06; the index row was never updated. Check the index when a page resolves a tag.

## [2026-10-27] ingest | scene generation wave (1 page)

- **SceneBloom (arXiv:2610.32978).** Agentic framework that separates layout from validity: a hierarchical sampler places furniture inside functional zones from diffusion priors, then a compiler uses the extracted relations to fit geometry and correct poses.
- **Validity headline.** Across five room types it is the only compared method with no detected mesh collisions and no out-of-bounds objects; one figure reports 100% against SceneWeaver at 18%.
- **Downstream claim worth keeping.** Object-navigation policies trained in these scenes beat policies trained on an equal number of real scans on held-out real scans.
- File created: `sources/arxiv-2610.32978-scenebloom-agentic-indoor-environment-generation-2026-10-27.md`. Index row added.


## [2026-11-01] ingest | inbox drain (3 pages)

- `sources/arxiv-2610.37623-diffusive-dispersive-traveling-waves-and-kinetic-2026-11-01.md` — Diffusive-dispersive traveling waves for a flux with many inflection points
- `sources/arxiv-2610.37626-know-then-draw-a-new-learning-paradigm-for-visua-2026-11-01.md` — Know, Then Draw: Autoregressive Knowledge, Diffusion Rendering
- `sources/arxiv-2610.37642-metacognitive-decoding-efficient-inference-for-d-2026-11-01.md` — Metacognitive Decoding for Diffusion Language Agents

## [2026-11-01] ingest | inbox drain (3 pages, late arrival)

- `sources/arxiv-2610.40618-an-ode-based-sampler-for-discrete-diffusion-mode-2026-11-01.md` — An ODE-Based Sampler for Discrete Diffusion Models (exponential residual flows; preserves marginals)
- `sources/arxiv-2610.40640-sonoworld4d-from-one-video-to-a-4d-audio-visual-2026-11-01.md` — SonoWorld4D: one video to a 4D audio-visual scene
- `sources/arxiv-2610.40647-read-allocate-route-role-coupled-tokenization-fo-2026-11-01.md` — SpecSlot: role-coupled tokenization for pixel-space generative transformers

## [2026-11-02] archive | 3 raws to egress-fi

`arxiv-2610.40618`, `arxiv-2610.40640`, `arxiv-2610.40647` → `cemini-egress-fi:/opt/cemini-bulk/research/image-gen/`. All size-verified; local copies removed. Location fields added.

## [2026-11-03] ingest | v10.11 wave (6 papers)

- `sources/arxiv-2610.42135-better-critic-distribution-matching-distillation-2026-11-03.md` — **new**. A larger teacher with a fixed critic degrades or collapses the student; joint scaling plus a step-aware critic (STAC).
- `sources/arxiv-2610.42146-hierarchical-world-models-implicit-dynamics-2026-11-03.md` — **new**. High level samples reachable transitions, low level solves inverse dynamics.
- `sources/arxiv-2610.42149-larc-latent-reasoning-continuous-2026-11-03.md` — **new**. Reasoning in a different substrate than generation is the failure; curriculum SFT then information-gain RL.
- `sources/arxiv-2611.03574-bisect-bilevel-spectral-lora-2026-11-03.md` — **new**. Orthogonality-based LoRA isolation starves the update; capacity is refused rather than competed for.
- `sources/arxiv-2611.03597-structured-visual-landscape-2026-11-03.md` — **new**. Preferred images in one pass via an activation prior.
- `sources/arxiv-2611.03602-reviso-video-captioning-attention-2026-11-03.md` — **new**. Global preview then selective attention; uniform sampling is why captions name objects and miss events.

Skipped to `@osint-wiki/sources/arxiv-v10-11-skipped-no-lane-2026-11-03.md`: `2611.03530` (non-Abelian lattice gauge theory).

## [2026-11-05] ingest | Link Evaluation v10.11 (2 papers)

- `sources/arxiv-2611.05377-dreamx-latent-action-2026-11-05.md` — **new**. Latent actions from a video diffusion model separate motion from appearance, which makes motion transfer across embodiments possible.
- `sources/arxiv-2611.05279-mobius-motion-language-2026-11-05.md` — **new**. Unified motion model; the concrete capability is a frame-windowed conditional insert.

Skipped: `2611.05258`.

## [2026-11-10] ingest | VA-TDM: Velocity Adversarial Distillation (arXiv:2611.06796)

- **Problem.** Intermediate-step distillation needs the student's own score, and the usual estimator scores a different distribution because the student's clean prediction and residual are correlated.
- **Mechanism.** Supervise velocity fields instead. A-form matches the rectified velocity of the expected clean prediction; B-form matches a score-equivalent Gaussian velocity. A vector critic turns the gap to the teacher into feedback.
- **Coverage.** One derivation covers score distillation, Fisher matching and moment matching, and explains the heuristic MMD update.
- **Numbers.** Four-step GenEval 0.61→0.67 on SD3.5-Medium; 0.78→0.80 and OCR 0.64→0.69 on FLUX.2 Klein 4B; 61.33% human preference against Fast-H3 on MiniMax-H3 33B, 45.53% against the 100-NFE teacher.
- Files created: `sources/arxiv-va-tdm-velocity-adversarial-distillation-2611.06796.md`, `concepts/velocity-adversarial-distillation.md`.
- Routing: not locally trainable (needs a teacher plus a critic). Wiki-only reference for the wiki's distillation lane; no distribution.

## [2026-11-10] ingest | Same Layout, Different Count — number words past ten (arXiv:2611.06840)

- **Method.** Same-noise test: hold object and seed, change one thing, count with people who never see the prompt. 3,088 human-counted images.
- **Reach per model.** Qwen-Image and FLUX.2 Klein follow loosely to 25; SD3.5-Medium stops near ten; FLUX.1-dev stops at about ten. All five follow 2–8 at 80–99%.
- **The split that matters.** Past the reach the layout survives and the count does not. A fine-scale noise redraw moves a crowd two-thirds as far as a new number.
- **Workaround.** A noised grid in the starting latent gives correct counts in 59% of images against 4% from the prompt.
- **Measurement trap.** Exact match cannot separate a loose follower from a model that ignores the number; a relative-error score can prefer a constant guess of sixteen.
- Files created: `sources/arxiv-number-words-past-ten-t2i-2611.06840.md`, `concepts/t2i-counting-reach.md`. Updated `entities/models/flux-1-dev.md`, `entities/models/flux-2-klein.md`, `entities/models/qwen-image-2512.md`, `concepts/prompt-engineering-uncensored.md`.
- Routing: persona and product prompt work — the rule "write counts only up to about eight" is directly usable. Brief-worthy.

## [2026-11-10] ingest | AR-Edit: Training-Free Autoregressive Video Editing (arXiv:2611.09795)

- **Observation.** In DMD-distilled AR video models Q and K stay near their clean-source values across timesteps (0.68, 0.73) while V diverges (0.30). The asymmetry is inherited from the bidirectional teacher and is strongest at high noise, where a 3–4-step student lives.
- **Method.** Cache V from one clean forward pass of the source frame, then denoise an edit from Gaussian noise under the target prompt and inject the cached V. Later steps restrict injection to the unedited region with a cross-attention mask.
- **Claim.** Inversion is redundant in this regime; with 3–4 steps the inverted latent falls outside the expected noise distribution anyway.
- **Defaults.** S = SCtA = 2, b_min = 22, b_cta = 19 — the knee of the source/text trade-off. Below b_min = 22 the source gain saturates while text keeps degrading.
- Files created: `sources/arxiv-ar-edit-streaming-video-editing-2611.09795.md`, `concepts/value-cache-streaming-video-editing.md`. Updated `concepts/layered-diffusion-content-preserving-video-editing.md`, `concepts/agentic-video-editing-orchestration.md`, `concepts/disentangled-context-memory-video-edits.md`.
- Routing: live persona video — edit a stream inside the AR model's latency budget with no training. Brief-worthy; depends on a released distilled AR backbone.

## [2026-11-10] ingest | DISCO: Diffusion-free Score Matching (arXiv:2611.09758)

- **Claim.** A diffusion model learns a family of score fields, but conditioning is defined only for clean data, so any conditioned sampler is a heuristic.
- **Alternative.** Learn one score field of the slightly perturbed data distribution. Fixing observed variables in the joint score gives the exact conditional score, which MCMC can sample.
- **Evidence.** On a 2D Gaussian mixture, gradient guidance, the replacement heuristic and the twisted diffusion sampler all deviate from the true conditional; DISCO matches it.
- **Honest limit.** Exactness holds for the low-dimensional energy parameterisation with Metropolis correction. On images, with an unconstrained score, it is exact only at the population optimum.
- Files created: `sources/arxiv-disco-diffusion-free-score-matching-2611.09758.md`, `concepts/single-score-field-conditional-sampling.md`. Updated `concepts/tuned-diffusion-sampling-oys.md`, `concepts/constrained-braided-diffusion-sampling.md`, `concepts/fokker-planck-stationary-distributions.md`.
- Routing: wiki-only; no distribution. REFERENCE for why guidance-based conditionals drift.

## [2026-11-10] ingest | MAEM: residual-stream direction inversion (arXiv:2611.08465)

- **Method.** A fine-tuned LM takes a residual-stream direction as input and generates text whose activations align with it. The reward is max cosine similarity on a frozen subject model, so each exemplar is checkable with one forward pass.
- **Results (Qwen3.6-27B).** Beats corpus search and an NLA on held-out activation inversion; fires 89% of held-out SAE features with a batch of eight; recovers rank-1 LoRA backdoor payloads more often than corpus search.
- **Limits.** 6.5% of SAE features never fired; sample diversity is lower than corpus; an auto-interp explainer fed MAEM exemplars was worse than one fed corpus windows.
- Files created: `sources/arxiv-maem-residual-stream-inversion-2611.08465.md`, `concepts/activation-inversion-metamodels.md`. Updated `concepts/activation-steering-video-generation.md`, `concepts/lora-weight-fingerprint-moderation.md`.
- Routing: persona-ops moderation — reading what a marketplace LoRA does, in text. Wiki-only today; no distribution.

## [2026-11-10] ingest | GLP: generative latent priors for protein LMs (arXiv:2611.09818)

- **Peripheral.** Subject is ESM-2 protein language models. Logged for one transferable design rule.
- **Rule.** Re-noise and de-noise an edited activation to pull it back onto a learned manifold, keeping the intended shift.
- **Honest negative.** The correction works in isolation but fails after re-decoding: structural plausibility breaks, and only one motif survives. The authors blame the rewriting coverage and the decoder, not the prior.
- Files created: `sources/arxiv-glp-protein-activation-prior-2611.09818.md`, `concepts/generative-latent-prior-activation-steering.md`. Updated `concepts/activation-steering-video-generation.md`, `concepts/contextual-token-interpretability.md`.
- Routing: wiki-only; no distribution. No image-model experiment.

## [2026-11-10] ingest | DiffSequence-Q: quantum-assisted protein diffusion (arXiv:2611.08434)

- **Relevant part.** Multinomial diffusion with two condition granularities: a per-residue secondary-structure label and one continuous solubility target for the whole sequence.
- **Quantum part.** A QNN or QKAN acts as an auxiliary property head during training. Generation is fully classical, so there is no inference speedup.
- **Numbers.** Best of four on CATH secondary-structure recovery (+8.96 DSSP9, +4.77 Q3); predicted solubility +14.0% (QNN) and +22.7% (QKAN) over an MLP baseline; three protein families showed experimental activity.
- File created: `sources/arxiv-diffsequence-q-protein-diffusion-2611.08434.md`, `concepts/multinomial-diffusion-bimodal-conditioning.md`. Updated `concepts/mdlm-padding-termination-decoupling.md`.
- Routing: wiki-only; no distribution. Peripheral — one conditioning pattern, no image artefact.

## [2026-11-10] ingest | Disorder-blind Mpemba acceleration of quantum state preparation (arXiv:2611.08424)

- **Peripheral.** Quantum statistical mechanics. No model, no sampler, no image experiment.
- **Result.** A "blind" preparation built from the clean chain, without knowledge of the disorder, can still beat a reference in typical samples. At strong dephasing the density dynamics map to a resistor chain, and the residual slow-mode overlap tracks the resistance profile.
- **Thresholds.** Finite mean resistance suffices for diffusion; the L^(−1/2) overlap decay needs finite resistance variance.
- File created: `sources/arxiv-mpemba-quantum-state-preparation-2611.08424.md`. Updated `concepts/fokker-planck-stationary-distributions.md`.
- Routing: wiki-only; no distribution.

## [2026-11-10] ingest | Pearson type IV drift-diffusion stationary distributions (arXiv:2611.06749)

- **Peripheral.** "Drift-diffusion" here means Fokker-Planck, not image diffusion. Nine pages of stochastic-process mathematics.
- **Result.** Pearson type IV is derived as the stationary solution of a standardised Fokker-Planck equation with linear drift and quadratic diffusion, with necessary and sufficient conditions, closed-form CDF, a moment recurrence, skewness, kurtosis and mode.
- **Reading.** Tail weight comes from the curvature of the diffusion coefficient; asymmetry comes from its gradient. Asymmetric fluctuations can appear with a symmetric restoring drift.
- File created: `sources/arxiv-pearson-type-iv-drift-diffusion-2611.06749.md`. Updated `concepts/fokker-planck-stationary-distributions.md`.
- Routing: wiki-only; no distribution. Logged to stop a keyword search from producing a false positive.


## [2026-11-11] ingest | Repository Revenue Evaluation (3 papers, 1 entity)

- `entities/tools/claude-video.md` — **new**. Video ingest for agents. **The Gemini engine is the default when a key is present** — local files are uploaded to Google. Local engine with no key.
- `sources/arxiv-2611.14397-malora-margin-lora-2026-11-11.md` — **new**. A margin explanation for LoRA's forgetting resistance and adapter merging.
- `sources/arxiv-2611.14387-b3-overlapping-block-diffusion-2026-11-11.md` — **new**. Overlapping blocks with a self-calibrating open condition.
- `sources/arxiv-2611.14383-energy-based-model-tutorial-2026-11-11.md` — **new**. 78-page EBM tutorial used as a unifying lens.

## [2026-11-14] ingest | K2V: generative keyframing for physically plausible video (arXiv:2611.17324)

- **On-topic.** Video diffusion physics. A VLM planning agent predicts keyframes; an image edit model renders them; Wan2.2 interpolates with no training.
- **Mechanism.** Write keyframes into Wan2.2's existing first-frame conditioning channel at latent-block ends (`L_T = 4`). Update the mask. No fine-tuning.
- **Numbers.** Physics-IQ Verified I2V: Wan2.2-14B 32.2 → 55.0; Wan2.2-5B + K2V 50.0; best prior 42.7. PhyGenBench state of the art 0.56 → 0.63. Cost $0.47–0.59 per clip, mostly planning.
- **Ablation.** Ground-truth keyframes also raise the score monotonically, so the conditioning structure is the cause, independent of keyframe quality.
- Files created: `sources/arxiv-2611.17324-k2v-generative-keyframing.md`, `concepts/training-free-keyframe-latent-conditioning.md`. Updated `concepts/vlm-guided-physical-video-generation.md`, `concepts/video-generation-physical-executability.md`, `concepts/physics-aware-orthogonal-view-video.md`, `entities/models/wan-2-2.md`.
- Routing: wiki-only; no distribution. Brief candidate (single strongest training-free physics lever).

## [2026-11-14] ingest | PixVid: lifting latent video diffusion into pixel space (arXiv:2611.17336)

- **On-topic.** Video diffusion architecture. Keep the DiT, remove the VAE encoder and decoder.
- **Mechanism.** Fitted linear pixel-to-latent map initializes the patch embedding. A causal convolutional detailer head renders tokens to pixels. x-prediction, larger noise shift, Euler sampler.
- **Numbers.** VBench 84.78 at 480p and 85.09 at 960×1664, against 84.05 for Wan2.1-14B. Per-frame depth editing keeps 98% of fast motion vs 83%. Control latency 495 ms → 34 ms. 4,000 B200 GPU-hours to lift.
- **Limits.** No code release stated. Colour is the one quality dimension below baseline. 3.9× token rate at 480×832.
- Files created: `sources/arxiv-2611.17336-pixvid-pixel-space-video.md`, `concepts/framewise-pixel-space-video-generation.md`. Updated `concepts/vae-latent-space-downstream-diffusion.md`, `concepts/cascaded-streaming-high-resolution-video.md`, `concepts/streaming-video-generation-serving.md`, `concepts/bidirectional-autoregressive-video-generation.md`, `entities/models/wan-2-2.md`.
- Routing: wiki-only; no distribution. Brief candidate (resolution and latency trade-off decision).

## [2026-11-14] ingest | Learning when diffusion language models should regenerate (arXiv:2611.17320)

- **Adjacent, not image generation.** Masked diffusion language model decoding for text reasoning (LLaDA-8B, Dream). Logged for the transferable design rule.
- **Diagnosis.** Hidden states separate wrong from correct cells better than confidence (AUROC 0.838 vs 0.685). Re-masking one wrong cell usually reproduces it (mean probability 0.869). A gold oracle repairs only 6 of 77 failures.
- **Rule.** Regenerate a whole block, score the partial canvas by predicted final outcome, and spend the budget on early blocks. Repairs concentrate in block 0 (114 of 154 on GSM8K).
- **Numbers.** Five-benchmark average 35.3 → 43.4 at 1.9–3.5× greedy cost. Two search baselines reach 39.1% and 37.3% at 3.8–7.4×.
- Files created: `sources/arxiv-2611.17320-divr-diffusion-verifier-regeneration.md`, `concepts/outcome-supervised-block-regeneration.md`. Updated `concepts/mdlm-padding-termination-decoupling.md`, `concepts/decomposed-graded-verifier.md`.
- Routing: wiki-only; no distribution. Peripheral — one decoding rule, no image artefact.

## [2026-11-22] ingest | FastFrames: video generation at interactive latency (arXiv:2611.23226)

- **On-topic.** Autoregressive video diffusion, inference latency, open-weight Wan 2.1 backbone. Apple.
- **Diagnosis.** Diffusion sampling is only about 30% of a 271.8 ms frame. VAE decode costs 147 ms; the KV-cache write costs about 83 ms.
- **Fix.** A ConvNeXt pixel decoder replaces the VAE (1 ms vs 147 ms, refit per checkpoint). A small KV-refinement network replaces one full DiT pass. CUDA graphs and context parallelism cut the rest.
- **Numbers.** 1.3B at 36 ms per frame (27.8 RPS) on one B200, VBench 84.23; 14B at 45 ms on 8× B200, VBench 84.44. Transfer to LingBot 1.3B reaches 52 ms; RealWonder reaches 51 ms.
- Files created: `sources/arxiv-2611-23226-fastframes-interactive-latency-video.md`, `concepts/interactive-latency-autoregressive-video.md`. Updated `concepts/streaming-video-generation-serving.md`, `concepts/one-step-autoregressive-video-distillation.md`, `concepts/budget-aware-diffusion-caching.md`, `concepts/cascaded-streaming-high-resolution-video.md`, `entities/models/wan-2-2.md`.
- Routing: wiki-only; no distribution. Brief candidate (real-time persona video).

## [2026-11-22] ingest | Distortion-free semantic watermarks for black-box models (arXiv:2611.23208)

- **On-topic.** Image watermarking and provenance for closed and open models. Tel Aviv University.
- **Mechanism.** Sample N candidates, hash each semantic embedding to an M-bit code, score codes with a secret key, return a uniform member of the best code. Distortion-free for any generator and encoder (Theorem 3).
- **Numbers.** AUROC 0.920 (1 image, N=32), 1.000 (10 images), 0.978 (5 images on OpenAI GPT Image, N=8). FID 4.75–5.22 against a 4.64 clean reference; diversity within 1.3%. Single-image TPR capped at N × FPR.
- **Use.** Persona provenance: prove your own batch, or test a competitor account through sampling access only. Cost is N× generation.
- Files created: `sources/arxiv-2611-23208-black-box-semantic-watermark.md`, `concepts/black-box-semantic-watermarking.md`. Updated `concepts/t2i-model-ownership-verification.md`, `concepts/anti-personalization-privacy.md`, `concepts/generative-ai-era-deepfake-landscape.md`, `sources/arxiv-2605-29809-cert-las-t2i-mov.md`, `entities/models/flux.md`.
- Routing: wiki-only; no distribution. Brief candidate (persona provenance and attribution).

## [2026-11-22] ingest | RL post-training in diffusion transformers is activation steering (arXiv:2611.26627)

- **On-topic.** LoRA, full fine-tuning, reward optimization on SD3.5-M, FLUX.1-dev, Wan2.1, Wan2.2. Virginia Tech, fal, Georgia Tech, IBM.
- **Claim.** Fixed steering vectors, fitted to an RL-tuned model's velocity with no reward, recover 90.0–96.3% of the gain on six image models and 89.8–111.9% on two video models. On SD3.5-M they hold 0.29M parameters against 18.8M for the rank-32 LoRA (65× smaller).
- **RL on the vectors alone.** Flow-GRPO on frozen SD3.5-M with only the vectors trainable reaches 104.6% (OCR) and 103.6% (PickScore) of the RL-tuned gain.
- **Limits.** The gain favours the conditional pass, early steps, and the text stream. Supervised identity learning (DreamBooth) is not a constant shift; the vectors recover only 68–95%.
- Files created: `sources/arxiv-2611-26627-rl-post-training-activation-steering.md`, `concepts/rl-post-training-as-activation-steering.md`. Updated `concepts/grpo-i2v-post-training.md`, `concepts/lora-taxonomy.md`, `concepts/activation-steering-video-generation.md`, `concepts/cross-model-safety-steering.md`, `entities/models/sd3-deprecated.md`, `entities/models/flux-1-dev.md`, `entities/models/flux-2-klein.md`, `entities/models/wan-2-2.md`.
- Routing: wiki-only; no distribution. Brief candidate (cheap substitute for RL-tuned checkpoints).

## [2026-11-22] ingest | Posterior Matching Distillation (arXiv:2611.26629)

- **On-topic.** Few-step distillation for image and video, diversity preservation. Virginia Tech and NVIDIA.
- **Mechanism.** Match exponentially tilted posterior means. Under Gaussian corruption, tilting equals shifting the noisy input (Tilt=Shift), so each target is one frozen-teacher call. Matching over a neighbourhood identifies the full posterior.
- **Numbers.** Four-step FID 19.14 on SDXL (DMD2 19.20) and 24.12 on FLUX.2 klein 4B (base 24.58). PartiPrompts Vendi 4.4621 on SDXL against DMD2's 2.5178. One student serves 2, 4, or more steps.
- **Limit.** A training recipe, not a conversion of a shipped checkpoint. No code release stated.
- Files created: `sources/arxiv-2611-26629-posterior-matching-distillation.md`, `concepts/posterior-matching-distillation.md`. Updated `concepts/diversity-collapse-in-distilled-generators.md`, `concepts/adversarial-distribution-matching-distillation.md`, `concepts/score-gradient-matching-video-distillation.md`, `concepts/one-step-autoregressive-video-distillation.md`, `entities/models/flux-2-klein.md`, `entities/models/sdxl-fine-tunes.md`.
- Routing: wiki-only; no distribution. Brief candidate (diversity loss in four-step persona checkpoints).

## [2026-11-22] ingest | One Prior, Two Dynamics: latent action learning from a video DiT (arXiv:2611.26617)

- **Adjacent.** Video diffusion repurposed for robot and camera control. NUS Show Lab, Tencent, Stanford. Wan2.2-TI2V-5B backbone.
- **Idea.** Initialise both the inverse dynamics model and the forward dynamics model from one pretrained video DiT. High-noise training forces the forward model to use the latent action.
- **Numbers.** GR-1 EEF R² 0.277 against DreamDojo's 0.149. Zero-shot camera transfer beats AdaWorld and Olaf-World on camera error. Cross-embodiment cycle reconstruction beats DreamDojo.
- **Lesson.** One video checkpoint can infer and render motion. Probing quality does not always predict downstream control quality.
- Files created: `sources/arxiv-2611-26617-one-prior-two-dynamics-latent-action.md`, `concepts/latent-action-learning-video-dit.md`. Updated `concepts/world-models-video-generation.md`, `concepts/camera-controlled-video-generation.md`, `entities/models/wan-2-2.md`.
- Routing: wiki-only; no distribution. No brief; adjacent source.

## [2026-11-22] ingest | TEMPO: regime-aware PDE operator learning (arXiv:2611.21344)

- **Peripheral. SKIP.** Reduced-order modelling for parametric PDEs. No image, video, diffusion, or LoRA content.
- **Method.** EM discovers latent regimes; a dedicated POD or NeuralPOD basis is fitted to each; a gating network routes at inference.
- **Numbers.** With 64 total POD modes, 18.61% test error on Burgers' against 19.61% for global POD.
- Files created: `sources/arxiv-2611-21344-tempo-pde-operator-learning-skip.md`. No concept page; no entity update.
- Routing: wiki-only. No distribution; no brief.

## [2026-11-22] ingest | Train After You Measure: pre-registered LoRA learning curve (arXiv:2611.21393)

- **Peripheral. SKIP for content.** Text classification of one user's email with LoRA. Nothing relates to image generation.
- **Design.** Pre-registered hypotheses and thresholds; fixed 135-email test set; nested label budgets 50–587; Tev1-0.8B and Tev1-4B adapters on a free T4.
- **Numbers.** Four of five hypotheses refuted. Type accuracy 0.733 baseline against +0.7 and +3.3 points at all labels. The baseline leads on all three action switches at every budget (0.931 against 0.904 and 0.899) and is far faster.
- **Transferable.** Pre-register the metric, hold out a prompt set, and report per-class results. Rare classes carry the gain.
- Files created: `sources/arxiv-2611-21393-train-after-you-measure-skip.md`. Updated `concepts/local-likeness-lora-lessons.md`, `concepts/lora-taxonomy.md`.
- Routing: wiki-only. No distribution; no brief.

## [2026-11-25] ingest | Latent Merger: latent-space composition of hypernetwork LoRAs (arXiv:2611.33048)

- **Peripheral. Reference only.** Document-to-LoRA injection for a frozen LLM. No image, video, or diffusion content. NYU, KAIST, DeepAuto.ai; NeurIPS 2026.
- **Finding.** Hypernetwork-generated adapters share directions: within-method cosine rises to +0.89 and the top spectral component holds 89%, against 0.001–0.025 and 0.2–2.6% for fine-tuned adapters.
- **Method.** Merge the hypernetwork latents with a small Transformer, then decode one fixed-rank adapter through the frozen head. Base model and generator stay frozen.
- **Numbers.** D2L on Gemma-2-2B, SQuAD F1: 50.7 at N=2 and 21.0 at N=10, against 48.5 and 15.5 for SVD compress and 43.7 and 16.4 for TIES. Unscaled concatenation collapses to 0.6 at N=10.
- **Transfer.** Adapter geometry decides the merge rule. More rank from concatenation did not beat a merged fixed-rank adapter.
- Files created: `sources/arxiv-2611-33048-latent-merger-latent-space-lora-composition.md`, `concepts/latent-space-lora-composition.md`. Updated `concepts/lora-taxonomy.md`, `concepts/preference-delta-lora-aggregation.md`, `concepts/reference-plus-lora-stacking.md`.
- Routing: wiki-only. No distribution. Low brief priority: no open T2I hypernetwork path.

## [2026-11-25] ingest | EventDiffusion: native event-stream distribution from videos (arXiv:2611.33096)

- **Peripheral. Reference only.** Event-camera stream generation, not pixel generation. No T2I, T2V, LoRA, or persona content. University of Surrey.
- **Method.** Three-stage diffusion: event counts (EAD), pixel allocation with cardinality preserved (ESA), and continuous timestamps (ETD). Native timing survives generation.
- **Metric.** CEFS scores count, polarity, space-time allocation, and timing. EQS rates an empty stream at 0.94 or higher; CEFS separates empty from real.
- **Numbers.** CEFS 0.684 on DSEC against 0.576 for DVS-Voltmeter, 0.592 on BS-ERGB against 0.472 for ESIM. Under every-fifth-frame input the mean is 0.425 against 0.289 for ESIM.
- **Forecast.** Generates future events from one RGB frame, with no future frames.
- Files created: `sources/arxiv-2611-33096-eventdiffusion-native-event-stream.md`, `concepts/event-stream-diffusion-simulation.md`. Updated `sources/arxiv-eventspeech-neuromorphic-tts-2605-26672.md`.
- Routing: wiki-only. No distribution. No brief: needs event-camera hardware that the stack does not have.

## [2026-11-25] ingest | One Take, Many Cameras: audio-grounded dialogue re-cinematography (arXiv:2611.33147)

- **On-topic.** Audio-visual video diffusion, LoRA post-training on LTX-2.3, multi-shot cinematics, lipsync accuracy. Stanford, LTX, Tel Aviv University.
- **Idea.** Speech is view-invariant, so the audio fixes lip motion in any new view. Condition the model on source-video tokens, a target first frame, and clean audio tokens at timestep 0; generate video only.
- **Speaker gating.** A training-free gate detects the speaker in the source, maps the label through cross-attention, and suppresses audio-to-video updates on silent faces. Leakage falls from 17.5% to 0.6%.
- **Numbers.** Paired-view benchmark: LPIPS 0.097 against 0.235 for Wan 3.0, landmark distance 0.062 against 0.142, zero source-copy clips against 6.8%. In-the-wild speaker mAP 90.3 against 78.1; user study 74.7% overall preference. Removing audio drops Sync-C from 5.01 to 3.70.
- **Limit.** Target frames come from GPT-Image 2 in the reported setup, and no code release is stated.
- Files created: `sources/arxiv-2611-33147-one-take-many-cameras-recinematography.md`, `concepts/audio-grounded-dialogue-recinematography.md`. Updated `concepts/multi-shot-audio-video-evaluation.md`, `concepts/camera-controlled-video-generation.md`, `concepts/sync-audio-video-customization.md`, `concepts/seam-stitching-strategies.md`, `entities/models/ltx-2.md`.
- Routing: wiki-only; no distribution. Brief candidate: one-take dialogue coverage for persona video and film post-production.

## [2026-11-29] ingest | LiveVAE: causal window attention makes an efficient streaming video VAE (arXiv:2611.34912)

- **On-topic.** Efficient video VAE inference for Wan2.2 and MiniMax-H3. Drop-in replacement; no DiT change. Meituan, Great Bay University, HKUST, University of Macau.
- **Finding.** The VAE decoder, not the sampler, is often the latency floor: 64.6% of inference time at 720p on Wan2.2. An effective receptive-field analysis shows a 7×7 spatial window and two temporal frames carry 95–100% and 71–99% of the influence.
- **Method.** Causal window attention over a local window across T latent frames, with a bounded rolling KV cache. Three-stage distillation (encoder, decoder, joint) keeps the teacher latent space, so it is a drop-in VAE.
- **Numbers.** MiniMax-H3: encoder 5.2–6.2×, decoder 3.0–3.3×, end-to-end 13.4× with infra, at equal or higher PSNR. Wan2.2: decoder 4.7–6.5×, encoder 1.4–1.6×, peak memory at 2160p 55.9 to 15.7 GB. VBench-2.0 total 0.581 against 0.582.
- **Limit.** A small perceptual gap on dense texture, small text, small faces, and fast motion. Code promised, not released at retrieval.
- Files created: `sources/arxiv-2611-34912-livevae-streaming-video-vae.md`, `concepts/streaming-vae-causal-window-attention.md`. Updated `concepts/vae-latent-space-downstream-diffusion.md`, `concepts/interactive-latency-autoregressive-video.md`, `concepts/streaming-video-generation-serving.md`, `concepts/framewise-pixel-space-video-generation.md`, `concepts/pixel-space-video-diffusion.md`, `entities/models/wan-2-2.md`.
- Routing: wiki-only; no distribution. Brief candidate: cheapest latency win for a Wan2.2 persona video stack.

## [2026-11-29] ingest | PixelMatte: high-fidelity image matting with pixel-space diffusion transformers (arXiv:2611.34929)

- **Partial fit.** Image matting, not generation. No video, no persona training. The only production use is the compositing cutout stage. UC San Diego, Princeton, UC Irvine, NTU.
- **Why pixel space.** Matting needs high-frequency alpha; a latent codec compresses it away. Pixel-space DiT predicts alpha with no VAE in the path.
- **Method.** Reuse the backbone's native patch embedding to pair image, trimap, and noisy alpha as aligned tokens. One-step inference. Two small calibration modules, LayerShift and High-Pass Refiner, on a frozen backbone.
- **Numbers.** SAD and Grad down 30–44% against RenderMatte on P3M-500-NP and AM-2K; Grad down 24–31% on AIM-500. PRX-7B 0.46 s at 1024², HiDream-8B 0.64 s at 2048², against RenderMatte 0.91 s at 1024² on one H200.
- **Limit.** Matting only; no code stated at retrieval. Backbones are 7B and 8B, so local adoption costs real GPU hours for a compositing-only gain.
- Files created: `sources/arxiv-2611-34929-pixelmatte-pixel-space-image-matting.md`, `concepts/pixel-space-image-matting.md`. Updated `concepts/pixel-space-video-diffusion.md`, `concepts/vae-latent-space-downstream-diffusion.md`, `concepts/video-try-on-anything.md`.
- Routing: wiki-only; no distribution. Low brief priority: compositing-only, no generation contribution.

## [2026-11-29] ingest | AnyCam: an anchor object represents the camera for video generation (arXiv:2611.34944)

- **On-topic.** Camera-controlled video generation with object-centric trajectories. UC Merced, Adobe Research, UPenn.
- **Idea.** Represent the camera with a reconstructed anchor object, not camera parameters (scale-ambiguous) or a depth warp (view-incomplete). Track with SAM 2, reconstruct with SAM 3D, render along the target trajectory.
- **Streaming.** The H-Concat layout keeps source and target as separate tokens at the same time index, offset in height. This is streamable, so it distils to AnyCam-AR at 3.63 FPS.
- **Numbers.** CO3D anchor IoU 0.814 against under 0.40; DAVIS translation error 0.028 against 0.046; RealEstate10K 165-frame rotation error 4.84 against 13.92; single-image Mip-NeRF 360 FID 80.1 against 94.3.
- **Limit.** The anchor must be rigid, stationary, visible in all frames, and clearly oriented. A person cannot be the anchor, so this is not a head-motion tool.
- Files created: `sources/arxiv-2611-34944-anycam-anchor-camera-video-generation.md`. Updated `concepts/camera-controlled-video-generation.md`, `concepts/world-models-video-generation.md`.
- Routing: wiki-only; no distribution. Brief candidate: object-centric camera moves for product and set-reveal persona clips.

## [2026-12-03] ingest | SimShoot: aesthetic portrait reshooting with video action simulators (arXiv:2611.37825)

- **On-topic.** Portrait reshooting on a video-diffusion action simulator. Tsinghua University, Vivo, Nanjing University.
- **Correction to the inbox label.** The inbox name says "aesthetic portrait retouching". The paper excludes beauty retouching, colour grading, cropping, aspect-ratio change, and object insertion. It simulates photoshoot actions only: camera, pose, expression, lighting.
- **Idea.** Split "which adjustment" from "how far". A VLM planner proposes one action. A video model simulates it as a 39-frame transition. A VLM selector keeps the best frame or rejects the action and feeds back. Coarse-to-fine interval refinement finds the balanced extent at zero extra video cost.
- **Data.** 65 primitives and 98 variants from three routes: BlenderSynth 3D camera renders, RealSynth endpoint-conditioned portrait pairs, and linear-light relighting. Endpoint conditioning is offline only.
- **Numbers.** Targeted instruction completion 83.71% against 75.40% for FLUX 3 Klein. Targeted PortraitAes-Structure +10.16% against +5.85% for Nano Banana 2.1. Open-ended PortraitAes-Structure +15.47% and Q-Align +10.15%. Crowd preference 54.9–60.8% over four baselines, 49.7% against Nano Banana 2.1.
- **Ablation.** Without the H3 action LoRAs, edit acceptance falls from 82.3% to 59.4% and background PSNR from 27.08 to 24.02 dB. An image editor as simulator drops monotonic actions from 92.9% to 16.7%. A frozen plan lifts exhausted open-ended runs from 0% to 30%.
- **Limit.** Seven rank-16 LoRAs on a frozen MiniMax H3, so the MiniMax H3 territorial licence restriction applies. 3.29 video-generation calls per portrait. Code promised, no repository link in the text.
- Files created: `sources/arxiv-2611-37825-simshoot-aesthetic-portrait-reshooting.md`, `concepts/aesthetic-portrait-reshooting.md`, `entities/models/simshoot.md`. Updated `concepts/agentic-video-editing-orchestration.md`, `entities/models/minimax-h3-pose-transfer-lora.md`, `concepts/persona-consistency-methods.md`, `concepts/two-pass-generation-workflow.md`.
- Routing: wiki-only; no distribution. Brief candidate: the frame-selection method for edit extent, and the closed-loop supervisor pattern for persona portrait QC.

## [2026-12-03] ingest | IntrinsicLayers: amodal layering plus intrinsic decomposition (arXiv:2611.37846)

- **On-topic.** Image layer extraction for object editing and cross-scene reinsertion. Beihang University and MT Lab, Meitu Inc.
- **Idea.** One pass returns four things: a complete amodal foreground, an object-free background, intrinsic maps (albedo, normal, metalness, roughness, transmission, emission), and the inputs for reinsertion. Layering alone keeps the source light; inverse rendering alone cannot fill occlusions.
- **Data.** IntrinsicPairs renders each Blender scene with and without the target from one viewpoint. The absent render is the clean-plate ground truth, and the pair difference is the object's full scene effect.
- **Method.** Six denoised streams at a shared noise level. Learned material queries read scene features. Stage II matches a frozen IntrinsicInsert model's single-step scene velocity under predicted and ground-truth attributes.
- **Numbers.** IntrinsicPairs-Test albedo PSNR 21.56 against 15.05 for DiffusionRenderer; SSIM 0.774 against 0.671; LPIPS 0.145 against 0.335. Normal mean angle 15.07° against 15.88° for Marigold V2. Metalness MSE 0.053 against 0.097 for SuperMat. Emission PSNR rises 55.00 to 59.50 from the insertion term.
- **Limit.** Qwen-Image-2.1 base with a rank-64 LoRA at 1024², 40-step Euler. Still images only. Quality depends on the separate inserter.
- Files created: `sources/arxiv-2611-37846-intrinsiclayers-amodal-intrinsic-layers.md`, `concepts/amodal-intrinsic-layer-decomposition.md`, `entities/models/intrinsiclayers.md`. Updated `concepts/albedo-guided-instance-video-editing.md`, `concepts/pixel-space-image-matting.md`, `concepts/video-try-on-anything.md`, `concepts/two-pass-generation-workflow.md`.
- Routing: wiki-only; no distribution. Brief candidate: nothing yet; the 20B-class cost is above the current persona stack.

## [2026-12-03] ingest | EchoMERIT: clinical echocardiography agent (arXiv:2611.37877) — skip

- **Off-topic.** A closed-loop echocardiography agent: deterministic verification harness, attribution-conditioned error calibration, and a read-only clinical experience memory. University of Hong Kong and TU Munich.
- **Relevance.** None for image generation. It generates no images, trains no image model, and edits no images. The `cs.CV` match is a false positive from the daily arXiv lane.
- **One transferable idea.** Prefer a deterministic program check to a second LLM critic when the domain has standard procedures. That belongs to agent engineering, not this wiki.
- **Numbers, recorded for the audit trail.** 8B planner rises from 56.6% to 70.3% concept-grounded Study accuracy; invalid tool calls fall from 0.56 to 0.01 per query.
- Files created: `sources/arxiv-2611-37877-echomerit-clinical-echo-agent.md` only. No concept page, no entity page, no cross-wiki route.
- Routing: none. Skip.

## [2026-12-03] ingest | eval v10.14 URL 13 — caveman-so/caveling-2-mini

- `sources/eval-v1014-url-13-caveling-2-mini.md` — **new**. 26.4B Image-Text-to-Text MoE, post-trained from `thinkingmachines/Inkling-2-Mini` with on-policy self-distillation plus 534 verified preference pairs. Apache-2.0. NVFP4/MXFP8 safetensors at 19.5 GB VRAM plus official Q4_K_M GGUF; llama.cpp, Ollama, LM Studio, vLLM, SGLang, Docker Model Runner; 1M context.
- **Vendor numbers.** 100.5% accuracy at xhigh with 43.1% fewer reasoning tokens (1.71× TTFA); 95.6% at low effort (1.40× TTFA); 99.3% on untrained vision benchmarks with 54.0% fewer output tokens; 0.0% unparseable across 8,120 generations.
- **Blocker.** Vendor-only benchmarks. The vision encoder received zero gradient updates ("Vision (untrained)"). No independent trading-card or slab OCR benchmark against the shipped Qwen2.5-VL RunPod pipeline.
- `@osint-wiki/concepts/card-comps-and-grading-option-value.md` — forward link only, OSINT page outside this run's edit scope. `@cybersecurity-wiki/concepts/local-abliterated-llm-pentest-stack.md` — **updated** backlink.
- Routing: Image-gen wiki primary (Collectibles VLM and OCR watchlist); secondary notes to Cybersec (local-abliterated-lab) and CCC (self-distillation recipe). v10.14 Watch; v10.15 Track B stays Watch. Blocked pending a Collectibles real card-scan OCR bake-off. Wiki-only, no brief.

## [2026-12-06] ingest | Rover: interaction-preserving video reshooting (arXiv:2612.04354)

- **On-topic.** Re-render an existing video from a new camera path while keeping contact, motion, and object state. NVIDIA, NTU, and A*STAR.
- **Idea.** Interaction priors already live in a pretrained video generator. Generate interaction clips, filter them, and train the reshooting model to rebuild those clips from incomplete geometry. The source video anchors appearance; the target-view warp gives geometry; Plücker rays give the viewpoint; coordinate maps tie warped pixels to source pixels.
- **Data.** ObjAlive, 13.5K filtered clips from about 15K I2V generations. Plus MultiCamVideo 13.6K, PhysInOne 5.3K, DexYCB 1K, HOI4D 2.9K, Syn4D 565, HO-Cap 64.
- **Model.** Wan2.1-I2V-14B fine-tune; VAE, cross-attention, and FFN frozen. 49 frames at 832 × 480, 50 steps, empty text prompt. Long video uses history conditioning plus a static 3D background memory.
- **Numbers.** Blinded four-way study, 21 participants: 71.6% interaction-fidelity votes on human–object video, 63.6% on robotics, with no robot-specific fine-tuning. Best MEt3R in both domains. Hand PA-MPJPE 6.16 mm against 6.70 mm. DyCheck full-frame PSNR +0.69 dB over Vista4D.
- **Limit.** No code or weight release stated. Object-centric target trajectories; only DyCheck has synchronized ground truth. Depth and cameras come from a predictor for most inputs.
- Files created: `sources/arxiv-2612-04354-rover-interaction-preserving-video-reshooting.md`, `concepts/interaction-preserving-video-reshooting.md`, `entities/models/rover.md`. Updated `concepts/camera-controlled-video-generation.md`, `concepts/hand-object-interaction-generation.md`, `entities/models/wan-2-2.md`.
- Routing: wiki-only; no distribution. Brief candidate: re-angle a generated persona clip after the fact, so the source frames carry identity and only the camera changes.

## [2026-12-06] ingest | LiteCa: memory-efficient feature caching for diffusion (arXiv:2612.06318)

- **On-topic.** A memory lever for diffusion inference. National Yang Ming Chiao Tung University.
- **Idea.** AdaLN gate, scale, and shift trajectories are low-rank over timesteps. Factor each gate into a time-varying basis and a static module weight, then sum module features into K aggregated caches plus one residual cache. Rank K sets the memory budget. Test-Time Correction estimates a correction coefficient online at anchor steps.
- **Hosts.** TaylorSeer, HiCache, CG-Taylor, FreqCa. Training-free and plug-and-play.
- **Numbers.** Cache memory down 90.6–99.17% on image models and 91.1–99.2% on video models; 3.14–4.88× speedup over full-step. FLUX.1-dev: 6.012 → 0.141 GiB at rank 1, latency 4.263 → 3.345 s, PSNR 16.03 → 16.92. HunyuanVideo: 28.367 → 0.934 GiB, 43.0 → 39.0 s. MiniMax-H3: 19.56 → 0.78 GiB.
- **Memory ceiling.** TaylorSeer on HunyuanVideo at 720p/129 frames and MiniMax-H3 at 1344×768/124 frames exceeds a 96 GiB single-GPU budget; LiteCa rank 0–2 fits.
- **Limit.** Assumes a linear host extrapolator and low-rank AdaLN. Best rank is model- and host-specific. Quality is PSNR/SSIM/LPIPS against a full-step reference, not human study. No code repository stated. Timings on Blackwell Pro 6000.
- Files created: `sources/arxiv-2612-06318-liteca-memory-efficient-feature-caching.md`, `concepts/low-rank-adaln-feature-cache.md`, `entities/models/liteca.md`. Updated `concepts/budget-aware-diffusion-caching.md`, `entities/models/flux-1-dev.md`, `entities/models/qwen-image-2512.md`, `entities/models/hunyuanvideo-1-5.md`.
- Routing: wiki-only. Brief candidate: run a heavy video DiT at native resolution on one card by compressing the cache, not the sampler.

## [2026-12-06] ingest | NAR: native autoregressive few-step video diffusion (arXiv:2612.04334)

- **On-topic.** A training-side lever for causal video models. HKU MMLab and JD Joy Future Academy.
- **Idea.** Do not adapt a bidirectional model. Pretrain AR from scratch with an independent KV-cache writer and Decoupled Muon, then distill with Causal Score Distillation, which needs no bidirectional score model.
- **Numbers.** UCF-101 I2V: 21.5% FVD gain over the bidirectional model and 24.2% over bidirectional-teacher-forcing. VBench: NAR-2B-Multistep 84.70 total (Wan2.1-1.3B 83.37, MAGI-1-4.5B 78.88); NAR-0.6B-4step 44.07 FPS at 0.04 s, total 83.14.
- **Ablations.** A 75M KV writer beats 300M. Half KV size barely changes quality. Decoupled Muon FVD 177 against 190 for AdamW.
- **Limit.** 100-prompt VBench sample. Scale stops at 2B. Project page only, no weights.
- Files created: `sources/arxiv-2612-04334-native-autoregressive-few-step-video-diffusion.md`, `concepts/native-autoregressive-video-pretraining.md`, `entities/models/nar-video.md`. Updated `concepts/interactive-latency-autoregressive-video.md`, `concepts/one-step-autoregressive-video-distillation.md`, `concepts/context-matched-video-distillation.md`.
- Routing: wiki-only. Brief candidate: the distillation-stage removal, not a deployable checkpoint. Note that 44 FPS is sampler throughput, not end-to-end latency.

## [2026-12-06] ingest | ScaleTok: how latent token budgets should scale (arXiv:2612.06314)

- **Partly on-topic.** A tokenizer study for multi-resolution diffusion. Google and Virginia Tech.
- **Idea.** Decouple latent length from the patch grid. One tokenizer per configuration trains across four ImageNet geometries. CAPE keeps coordinates consistent across aspect ratios. Compare fixed, square-root, and linear allocation.
- **Numbers.** At 512² with 256 text-token positions, square-root allocation approaches linear reconstruction fidelity with half the visual tokens. gFID 1.73 against 1.84 under DiT-XL; −53% estimated DiT FLOPs per step.
- **Register effect.** Extra padded text positions help under fixed and square-root allocation at large sizes and hurt under linear allocation.
- **Limit.** Class-conditional ImageNet only; no text-to-image, no video. ViT-B/16. No code stated.
- Files created: `sources/arxiv-2612-06314-scaletok-latent-token-budgets.md`, `concepts/latent-token-budget-allocation.md`, `entities/models/scaletok.md`. Updated `concepts/vae-latent-space-downstream-diffusion.md`, `concepts/streaming-vae-causal-window-attention.md`, `concepts/holistic-visual-tokenizer-umm.md`.
- Routing: wiki-only. No brief. Bears on the VAE/token-budget open question at concept level only; not a drop-in for Wan or HunyuanVideo.

## [2026-12-06] ingest | LoopDrive: compact end-to-end autonomous driving (arXiv:2612.06316) — skip

- **Off-topic.** End-to-end driving with selectively looped Transformer blocks. PolyU, SJTU, Tongji, Tsinghua, and Afari Intelligent Drive.
- **Relevance.** None for image or video generation. It generates no images, trains no generative model, and edits nothing. The `cs.CV` match is a false positive from the daily arXiv lane.
- **One transferable idea.** Looping helps modules that iteratively refine one representation and hurts modules that make several independent judgments. That is a compact-model design rule, not a generation method.
- **Numbers, recorded for the audit trail.** 21M parameters. NAVSIM-v1 PDMS 93.7; NAVSIM-v2 EPDMS 48.3; HUGSIM HD-Score 35.7. 48% fewer parameters and 16.5% fewer GFLOPs than DrivoR.
- Files created: `sources/arxiv-2612-06316-loopdrive-autonomous-driving.md` only. No concept page, no entity page, no cross-wiki route.
- Routing: none. Skip.

## [2026-12-06] ingest | AfterMath: predicting 3D world motion (arXiv:2612.04328) — skip

- **Off-topic.** Action-conditioned 3D point trajectory prediction. Johns Hopkins University.
- **Relevance.** None for image or video generation. It predicts 3D point motion from hand or robot actions, not pixels. Robotics and physical-intelligence work.
- **One point of interest.** A pretrained video diffusion backbone acts as a one-step dynamics prior with no pixel decoding. That is a world-model result; it does not enter the generation stack.
- **Numbers, recorded for the audit trail.** 21 future frames per second on one RTX PRO 6000 Blackwell at 8.7 GB peak. DQS +53.3%; 4.6× fewer training epochs.
- Files created: `sources/arxiv-2612-04328-aftermath-3d-world-motion.md` only. No concept page, no entity page, no cross-wiki route.
- Routing: none. Skip.

## [2026-12-06] ingest | eval v10.15 — scrolltide/ai-studio-skill

- **Context.** Claude Code plugin and Claude.ai skill for scroll-driven websites. Skill instructions, a house style from 317 builds, vanilla JS scroll patterns, and a Node + Playwright + Chromium checkpoint QA script. Default stack Vite + React, Tailwind, Lenis, Framer Motion.
- **Licence is mixed.** MIT for instructions, house style, patterns, and `scripts/scrollshot.mjs`. Proprietary Copyright Scrolltide for the 9 bundled library builds and downloaded assets. The pack cannot be vendored. Only a clean-room reading of the MIT script patterns is possible.
- **Only reuse value.** `scrollshot.mjs` captures 0/25/50/75/100 percent scroll positions on desktop and mobile and flags stuck pinned stages, sideways scroll, missing fonts, and broken assets. That multi-checkpoint visual regression pattern is a reference.
- **Verdict carried from the evaluation.** Tier Context, harness NONE. Heavy scroll films conflict with Core Web Vitals. Gate #3 excludes UI style packs. The repository is 13 days old with one contributor and funnels to paid MCP plans.
- Files created: `sources/eval-v1015-url-01-scrolltide-ai-studio-skill.md`. Updated `@seo-wiki/concepts/on-page-seo-local.md` with a backlink.
- Routing: wiki-only. No brief. The licence content check is open `[NEEDS VERIFICATION 2026-12-06]`.

## [2026-12-06] ingest | eval v10.15 — upscayl/upscayl

- **Context.** Cross-platform desktop AI image upscaler. TypeScript + Electron + static-exported Next.js wrapping prebuilt NCNN / Real-ESRGAN binaries over Vulkan. Local image processing, no uploads.
- **Two disqualifiers.** The licence is AGPL-3.0. A Sep 2026 audit (commit `a00d55f`) reported that `posthog.init` and the `app_launched` and `model_selected` events run outside the "Help Improve Upscayl" toggle, so the opt-out did not stop them. Both block vendor-in.
- **Other audit findings.** 15 committed binary blobs. 182 npm lockfile advisories (6 critical, 99 high; the Next.js server CVEs are not exploitable in a static export). The latest tagged release is v2.15.0 from Dec 2024.
- **Verdict carried from the evaluation.** Tier Context, harness NONE. If local upscaling is ever needed, use a BSD-3-Clause Real-ESRGAN CLI.
- Files created: `sources/eval-v1015-url-11-upscayl.md`. Updated `concepts/frozen-dit-video-super-resolution.md` with a backlink.
- Routing: wiki-only. No brief. Whether main has fixed the telemetry opt-out is open `[NEEDS VERIFICATION 2026-12-06]`.

## [2026-12-06] ingest | eval v10.15 GitHub batch — christian-byrne/python-interpreter-node

- **Pass, and ComfyUI-adjacent.** A ComfyUI custom node (Python 3.10+, Pillow, Ace editor front end) that runs arbitrary Python `exec()` inside a workflow graph, with 14 wildcard I/O sockets that need `.to()` reassignment.
- **Why it failed, specifically.** Three independent blocks. ComfyUI Manager flags it `[UNSAFE]` because the `exec()` call has full user permissions and no sandbox. There is no LICENSE file, which blocks Integrate and Pilot. It breaks display and saving on ComfyUI 0.3.43, and the repository is stale (75 stars).
- **Why the ComfyUI adjacency does not save it.** The ComfyUI lane is real here, but no shipped stack needs inline Python inside a graph. Collectibles uses Python 3.12 stdlib plus RunPod Qwen2.5-VL, Atlas101 uses Astro/MapLibre/PMTiles, and Game-Time uses permissive sprite pipelines.
- Files created: `sources/eval-gh-v1015-url-15-python-interpreter-node.md`. Updated `runbooks/runpod-comfyui-setup.md` with a backlink.
- Routing: wiki-only. No brief. Dead End.

## [2026-12-08] ingest | CodeV — video generation via agentic coding (arXiv 2612.07890)

- `sources/arxiv-2612-07890-codev-agentic-coding-video.md` — **new**. On-topic. An agent writes an executable Three.js program, runs it to a clay proxy, and a diffusion renderer (MiniMax-H3 base) adds realism. Hierarchical agents (Parser, Director, Choreographer, Coder) plus constraint-aware refinement.
- New concept `concepts/code-proxy-video-control.md` — **new**. Code carries structure, the generator carries appearance. Compares to knowledge-graph and code-plans approaches.
- New entity `entities/models/codev.md` — **new**. WATCH; no weights or code stated at ingest `[NEEDS VERIFICATION 2026-12-08]`.
- CodeVid-Bench: 60 requests, 5 to 18 s, five constraint families. Code 0.870 action and 0.891 camera accuracy vs Seedance 2.5 0.819/0.847.
- **Updated** `concepts/camera-controlled-video-generation.md`, `concepts/knowledge-graph-structured-video-control.md`, `entities/models/code-plans-diffusion-renders.md` — reciprocal links.
- **Index** — 2026-12-08 section row.
- Routing: wiki-only. No brief.

## [2026-12-08] ingest | VLIR — identity reranking for text-to-image person retrieval (arXiv 2612.07762)

- `sources/arxiv-2612-07762-vlir-identity-reranking-tipr.md` — **new**. **Peripheral.** Retrieval, not generation. NVIDIA. TIPR: given a text description, rank gallery images of the person.
- One VLM gives a match score and a query-independent identity embedding; identity-conditioned pooling copies the best view's score to same-person views. Efficient variant scores top 10 of 100 at about 9.5× less GPU time.
- Transferable idea for persona work: propagate best-view score through an identity embedding across views. Not a generation or consistency method.
- **Updated** `concepts/persona-consistency-methods.md` — reciprocal link.
- **Index** — 2026-12-08 section row.
- Routing: none. Peripheral record.

## [2026-12-08] ingest | LLM introspection via verbalization (arXiv 2612.07921) — skip

- `sources/arxiv-2612-07921-llm-introspection-verbalization-workshop.md` — **new**. **Off-topic.** The title says "formatting instructions"; the body is a real LLM interpretability paper.
- Claims that models verbalize an edited concept direction are tested by a prompt/direction decorrelation test. Direction-following falls to 0% under conflict; the verbalization channel is non-causal.
- No relevance to image or video generation. Recorded for the audit trail.
- No concept page and no entity page created. `related: []`, so no reciprocal edits.
- **Index** — 2026-12-08 section row.
- Routing: none. Skip.

## [2026-12-10] ingest | Revelio — fast, faithful editing with sparse edit maps (arXiv 2612.11698)

- `sources/arxiv-2612-11698-revelio-sparse-edit-maps.md` — **new**. **On-topic.** A map predictor marks the tokens that an edit changes in one forward step. A sparse editor denoises only those tokens and copies every other token from the input.
- 2.8 to 3.9× less DiT compute. Exact preservation of unedited regions. Map-guided editing and drift-free multi-turn editing. Applies to image and video editors.
- New concept `concepts/sparse-edit-map-local-generation.md` — **new**. Compute follows the edit region; preservation is exact by construction.
- **Updated** `concepts/causal-multi-turn-image-editing.md`, `concepts/layered-diffusion-content-preserving-video-editing.md`, `concepts/budget-aware-diffusion-caching.md` — reciprocal links.
- Phase-0: WATCH. Code release is unverified `[NEEDS VERIFICATION 2026-12-10]`.
- **Index** — 2026-12-10 section rows.
- Routing: wiki-only. No brief.

## [2026-12-10] ingest | WorldRender — multi-fidelity proxy dataset for world models (arXiv 2612.11702)

- `sources/arxiv-2612-11702-worldrender-proxy-world-model-dataset.md` — **new**. **On-topic.** Tencent ARC Lab IEG. 461 game maps, 3,699 revisit trajectories. RGB paired with fine, medium and coarse white-box proxies, plus depth, normals, flow and material buffers.
- The paper also ships a geometry-guided memory step (visibility-tested retrieval of historical views) and an appearance-memory benchmark. It serves training and evaluation.
- **Updated** `concepts/world-models-video-generation.md`, `concepts/latent-spatial-memory-video-world-models.md`, `concepts/implicit-memory-retrieval-video-world-models.md` — reciprocal links.
- Honest limit: game-rendered scenes only. Licence and release terms are unverified.
- **Index** — 2026-12-10 section row.
- Routing: wiki-only. No brief.

## [2026-12-10] ingest | How should we scale visual generation at test time (arXiv 2612.11710)

- `sources/arxiv-2612-11710-test-time-scaling-visual-generation.md` — **new**. **On-topic.** CMU + Lambda. Compares sampler depth, parallel breadth, step-by-step construction, iterative refinement and hybrid policies under fixed budgets.
- Findings: breadth is competitive for simple prompts and throughput; refinement wins as bindings grow; step-by-step does not inherit chain-of-thought gains; hybrid gives the best accuracy-cost tradeoff; refinement is bottlenecked by verifier and editor quality.
- New concept `concepts/test-time-scaling-visual-generation.md` — **new**. A decision table for inference budget allocation.
- **Updated** `concepts/decomposed-graded-verifier.md`, `concepts/video-generation-energy-scaling-laws.md`, `concepts/budget-aware-diffusion-caching.md` — reciprocal links.
- **Index** — 2026-12-10 section rows.
- Routing: wiki-only. No brief.

## [2026-12-10] ingest | Program2Video — visual programs as a control vocabulary (arXiv 2612.13678)

- `sources/arxiv-2612-13678-program2video-visual-programs-dsl.md` — **new**. **On-topic.** Adobe Research + UCL. A DSL program declares entities, camera, time and physics. A compiler resolves one world-time schedule and rasterizes a control video. A LoRA-tuned video DiT follows it.
- Trained only on augmented motion-graphics templates with exact geometry and timing. Also extracts a program from real video, so the user can edit and regenerate.
- +12 points over Wan 2.2 on Physics-IQ Verified `[TENTATIVE]`. Code and benchmarks are stated to release upon acceptance.
- **Updated** `concepts/code-proxy-video-control.md`, `concepts/knowledge-graph-structured-video-control.md` — reciprocal links and a Program2Video paragraph.
- **Index** — 2026-12-10 section row.
- Routing: wiki-only. No brief. This is the strongest form of code-proxy control in the wiki so far.

## [2026-12-12] ingest | π²-Flow — progressive flow-map distillation (arXiv 2612.15428)

- `sources/arxiv-pi2-flow-progressive-distillation-2612.15428.md` — **new**. **On-topic.** Park, He, Gu and Huang (UPenn; Roblox). arXiv 2612.15428v1. This is flow-map distillation, not optical flow.
- **Diagnosis.** π-Flow queries the teacher at student-generated states. A diffusion teacher is reliable only near its own trajectory, so long jumps land out of distribution and the supervision breaks. That is why 2 NFE collapsed while 4 NFE held.
- **Fix.** Stage 1 trains a 4-NFE student with a jump-length curriculum plus Δσ weighting. Stage 2 distils the frozen 4-NFE model along a fixed set of 64 trajectories into 1–2 NFE.
- **Numbers.** Qwen-Image: OneIG .527 at 4 NFE against .520 for SMD; .504 at 2 NFE. At 1 NFE the overall score drops to .407, below TwinFlow's .465, while GenEval, DPG and diversity lead. Wan2.1: VBench Total 85.22 (1.3B, 4 NFE) and 84.84 (14B, 4 NFE), both above the 50-step teacher.
- **Diversity.** Trajectory distillation keeps more spread than DMD. Wan2.1-1.3B, 2 NFE, V-JEPA 2 cosine 0.0639 against 0.0522 for AnyFlow. Stage 2 trades a little diversity for quality.
- **Judgement:** real few-step result, with a partial 1-NFE claim. Author-reported numbers; no wall-clock data.
- New `concepts/flow-map-progressive-distillation.md`. Updated `concepts/diversity-collapse-in-distilled-generators.md`, `concepts/posterior-matching-distillation.md` — reciprocal links.
- **Index** — 2026-12-12 section rows.
- Routing: wiki-only. Candidate for a few-step-inference brief if the operator wants one.

## [2026-12-12] ingest | Quantum reservoir computing as a diffusion denoiser (arXiv 2612.15362)

- `sources/arxiv-quantum-reservoir-diffusion-denoiser-2612.15362.md` — **new**. Franco et al. (UNESP; UFSCar; Einstein). arXiv 2612.15362v1, quant-ph. A fixed quantum reservoir plus a trained ridge readout replaces the neural denoiser.
- **Quantum states: works.** Best readout reaches 0.9673 fidelity on TFIM ground states against 0.9566 for ridge, and 0.8292 against 0.7860 on correlated two-qubit errors.
- **Images: does not.** In a 10-dim autoencoder latent, digital full-Pauli gains 2.2 FID on Fashion-MNIST (56.31 against 58.52). The ZZ readout is worse than ridge. On D-Wave the FID is 91.81 against 58.52. Both annealing paths lose to ridge on BloodMNIST too.
- **Controls.** Baselines are ridge and an MLP, never a real diffusion denoiser. Three seeds; nothing passes an exact paired sign-flip test.
- **Judgement:** theoretical curiosity for image generation, fair small-system study for quantum-state reconstruction. No speed or energy claim, so the usual hardware motive is absent.
- New `concepts/quantum-reservoir-diffusion-denoiser.md`.
- **Index** — 2026-12-12 section rows.
- Routing: wiki-only; no distribution.

## [2026-12-12] ingest | FloorOpt — whole-floor optimization against a diffusion baseline (arXiv 2612.15330)

- `sources/arxiv-flooropt-whole-floor-optimization-2612.15330.md` — **new**. **Peripheral.** Obzherin et al. (FusionBrain; MIRAI; HSE). arXiv 2612.15330v1, math.OC. A MILP/DP optimizer for whole floors, not an image generator.
- **Comparison.** Against a fine-tuned FLUX.1-Kontext-dev, FloorOpt holds the exact apartment count on 21/21 authored requests and 10/10 real contours; the image baseline holds 3/31. Residual area 0.00% against 1.25–1.83%. Against a tool-using GPT-5.6 SOL agent, lifts appear in 12/12 floors against 0/12.
- **Caveats.** One diffusion baseline, which the authors say is not diffusion as a class. Human study unblinded, Krippendorff's α 0.35, five raters.
- **Judgement:** the clearest measured statement in this batch of where a generative image model loses to a small constrained optimizer on hard constraints. Keep as a boundary case, not a method to port.
- New `concepts/whole-floor-layout-optimization.md`.
- **Index** — 2026-12-12 section rows.
- Routing: wiki-only; no distribution.

## [2026-12-12] eval | URL 1 maplibre/maplibre-gl-js — Integrate premise failed, version-pin Fix

- New `sources/eval-2026-12-12-url-01-maplibre-gl-js.md`. BSD-3-Clause, about 12,300 stars. URL 1 of the Multi-Wiki Batch Evaluation, batch 2026-12-12.
- **The premise fails.** The document asked for an upgrade to v6.21.0+ to close CVE-2026-85061. The advisory is real: OSV GHSA-jrc7-96c5-q579, an XSS sanitizer bypass in `DOM.sanitize()`. It was introduced in 6.0.0 and fixed in 6.4.1. Atlas101 pins `maplibre-gl@6.20.0`. It is not vulnerable. There is nothing to close.
- **The real defect:** `apps/web/package.json` declares `"maplibre-gl": "latest"`. An unpinned spec defeats the lockfile. Pin an exact version.
- Capability notes: v6.15 `addProjection()` planar CRS, v6.20 W3C blend modes, ESM-only bundles. Open issue #9265 reports a clamp regression on v6.16.0 to v6.21.0.
- New `entities/tools/maplibre-gl-js.md`. Backlink added on `@osint-wiki/concepts/atlas-engine.md`.
- **Index** — 2026-12-12 section rows.
- Routing: wiki-only; no distribution. Do not write a work item to chase the CVE.

## [2026-12-12] eval | URL 16 desktop-kit and File 2 ai-ugc-guide-skill

- Two items from the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12). Both grade Context; both Harness NONE.
- **URL 16 `kelano86/desktop-kit`** — corrected from `UNVERIFIED_RETRIEVAL`. GitHub API returns MIT, 10 stars, created 2026-12-10, "A Mac desktop rebuilt in Remotion". Real project; the earlier failure was a fetch error. Narrow demo-video job, plus a Remotion and Node footprint. Duplicate of the 2026-12-10 CCC page; cross-linked both ways.
- **File 2 `ai-ugc-guide-skill .md`** — prompt playbook for phone-filmed AI UGC ads. Nano Banana 3 at about $0.03 per image; Seedance 2.5 via VidLab with 480p draft $0.09/s, 720p $0.21/s, 1080p $0.52/s. No SPDX licence and embedded affiliate links. Keep five techniques: anti-gloss realism, six-panel and four-view reference sheets, short four-part bounded prompt, real screen-recording injection, and 480p-first with transcript QA.
- Files created: `sources/eval-2026-12-12-url-16-desktop-kit.md`, `sources/eval-2026-12-12-file-02-ai-ugc-guide-skill.md`. Backlinks added on `@ccc-wiki/sources/eval-2026-12-10-url-17-desktop-kit.md` and `concepts/character-dna-templates.md`.
- **Index** — 2026-12-12 section rows.
- Routing: wiki-only. Affiliate links stripped; no skill installed. No brief, no inbox file moved.

## [2026-12-13] eval | URL 10 pengx17/live2d-forge — Context

- New `sources/eval-2026-12-13-url-10-live2d-forge.md`. URL 10 of the Cemini Multi-Wiki Repo Evaluation.
- A JavaScript CLI and a pure-WebGPU browser stage. One character illustration becomes five perception maps and 44 single-hop layered PSD components, gated by 27 automated QA checks, with a dual-backend Colab and NB3 workflow.
- **Why Context.** Anime and VTuber skeletal rigging has no product fit. Game-Time needs hex and tilemap sprites, not 44-layer Live2D rigs.
- Keep two architectural ideas: single-image layered decomposition, and a multi-gate visual QA pipeline. Do not adopt the tool.
- `[NEEDS VERIFICATION 2026-12-13]` The "NB3" backend may need a proprietary cloud image API, not local weights. The MIT licence is reported on the project site, not read from a repository LICENSE file.
- Updated `concepts/amodal-intrinsic-layer-decomposition.md` with a backlink.

## [2026-12-13] ingest | SoPhy — physical plausibility by self-distillation (arXiv 2612.17344)

- New `sources/arxiv-2612-17344-sophy-physical-plausibility-self-distillation.md`. Zama, Romero, Khan, Laptev, Pizzati (MBZUAI). arXiv 2612.17344v1, cs.CV.
- **Method.** A video model interpolates keyframes more plausibly than it generates freely. SoPhy adapts the model to keyframe interpolation and uses it as a teacher. A student with normal inference conditioning aligns pairwise feature relations with the teacher. The teacher updates by EMA of the student. No external encoder, no extra data, no annotation.
- **Coverage.** Works for T2V and I2V by changing the student conditioning.
- **Result.** The paper claims a gain over representation-alignment baselines such as VideoREPA. `[TENTATIVE]` No numeric result appears in the abstract or introduction.
- New `concepts/keyframe-interpolation-self-distillation.md`. Backlinks added on `concepts/video-generation-physical-executability.md`, `concepts/physics-aware-orthogonal-view-video.md`, `concepts/world-models-video-generation.md` and `concepts/understanding-generation-gap.md`.
- **Judgement:** the cheapest physics-fidelity route in the wiki's physics cluster. It needs no multi-view rig and no scorer, but it cannot enforce a named physical parameter. Not an uncensored persona tool.
- **Index** — 2026-12-13 section rows.
- Routing: wiki-only. No brief, no inbox file moved.

## [2026-12-13] ingest | VITRO — objects sealed in refractive containers (arXiv 2612.17345)

- New `sources/arxiv-2612-17345-vitro-refractive-container-extraction.md`. Szu-Tu et al. (NYCU; Boston University). arXiv 2612.17345v1, cs.CV.
- **What it does.** VITRO takes photographs through glass, resin or fluid and reconstructs the object alone. It traces each ray through the closed container with Snell's law, Fresnel terms and total internal reflection. Container, medium and object stay separate. Two priors, RVH and Ref-IDU, suppress haze.
- **Numbers.** 394 FPS for the object, over 4,000× faster than ReNeuS. Chamfer 1.96 mm against 3.86 mm for the best baseline. Haze reduced about two-thirds on real specimens. `[TENTATIVE]`
- **Judgement:** this is inverse rendering and 3D reconstruction, not generation. The diffusion model is a training-time repair prior. **Dead End for image generation.**
- No concept page and no entity page created. `related: []`.
- **Index** — 2026-12-13 section row.
- Routing: wiki-only. Inventory record only. No brief, no inbox file moved.

## [2026-12-13] ingest | Code as Pixels — LM programs for image diffusion (arXiv 2612.17346)

- New `sources/arxiv-2612-17346-code-as-pixels-image-diffusion-programs.md`. Du, Xie, Wan et al. (USC; Brown; Rice; Cornell; TRI). arXiv 2612.17346v1, cs.CV.
- **Method.** At an intermediate denoising step, decode the one-step clean latent estimate. A coding agent inspects and edits those pixels in Python. Re-encode, then denoise only the masked region. The diffusion backbone stays frozen. Training-free.
- **Claims.** Open-source state of the art on six of seven T2I benchmarks. Above Qwen-Image and Nano-Banana-Pro overall. Drift-free multi-turn editing in three refinement rounds, above Nano-Banana-2 and GPT-Image-2. First on GEditBench v2. `[TENTATIVE]` Author-reported.
- New `concepts/pixel-space-programmatic-image-editing.md`. Backlinks added on `concepts/code-proxy-video-control.md`, `concepts/sparse-edit-map-local-generation.md`, `concepts/test-time-scaling-visual-generation.md` and `concepts/causal-multi-turn-image-editing.md`.
- **Judgement:** genuine generation and editing. The image form of code-proxy control, but it needs no trained renderer. Cost per image is not stated.
- **Index** — 2026-12-13 section rows.
- Routing: wiki-only. No brief, no inbox file moved.
- **Index** — 2026-12-13 section row.
- Routing: wiki-only; no distribution. No brief, no inbox file moved.

## [2026-12-13] eval | URL 11 hiyouga/LlamaFactory (VLM fine-tuning reference)

- One item from the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13). Context; Harness NONE.
- **URL 11 `hiyouga/LlamaFactory`** — Context. Apache-2.0 unified fine-tuning framework for 100+ LLMs and VLMs (SFT, LoRA/QLoRA, incremental pretraining, WebUI), including Qwen2-VL. Flagship star count NOT FOUND; the document saw about 1k open issues and 262–279 open PRs. No gap: the Collectibles stack already ships zero-shot Qwen2.5-VL OCR on RunPod with a three-outcome `match_gate`. Cost gate is `BUDGET_DECISION_REQUIRED`. Keep it as the standard reference for the day labeled OCR error logs justify training spend.
- Files created: `sources/eval-2026-12-13-url-11-llamafactory.md`. Backlink added on `concepts/lora-taxonomy.md`.
- **Index** — 2026-12-13 section row.
- Routing: wiki-only. Image-gen primary; the same reference applies to the local-abliterated-lab and CCC lanes. No brief, no inbox file moved.

## [2026-12-22] ingest | arXiv batch — 18 image-gen papers

- **Qwen-Image-2.1** (2612.18943) — open 7B foundation model unifying T2I, single/multi-image editing, and RGBA transparent generation. Hybrid-granularity causal attention with static prefix KV cache: 6.70x end-to-end speedup (250.3 s -> 37.4 s for 1024x1024 plus 8 references). Qwen-Image-Bench 60.28 vs MOSS-Image-SFT 58.07; GEdit overall 8.366 EN / 8.524 ZH. Updated `entities/models/qwen-image-2512.md` and `concepts/pixel-space-image-matting.md`.
- **Stein-Bregman Transport** (2612.18959) — unified theory of diffusion, inductive moment matching, and drifting. One-step CIFAR-10 FID 18.34 at alpha = 1 vs 28.9 legacy drifting (separate campaign); restart gives 3.1x FID and 21x KID over naive chaining on digits. New `concepts/stein-bregman-transport.md`.
- **EigenMark** (2612.19030) — robust latent watermark in a learned low-variance Fourier subspace. Mean detection over the PRC baseline 66.6% -> 95.0% (MS-COCO) and 67.3% -> 96.3% (SD prompts) across 16 edits; 99.0% / 99.7% on five spatial transforms. Backlinks on `concepts/black-box-semantic-watermarking.md` and `concepts/t2i-model-ownership-verification.md`.
- **SURROUND** (2612.22924) — camera-controllable 360° video from sparse unordered views with point-cloud panorama conditioning. Replica PSNR 21.87 vs AnyRecon 20.77; distilled AR streams 1920x960 at 6.8 fps. Backlink on `concepts/camera-controlled-video-generation.md`.
- **GENMAP** (2612.22925) — feed-forward 3D reconstruction from video diffusion backbones (1.3B-14B). 30% (four-view) / 33% (two-view) lower pointmap error than MapAnything (Apache) with about 16x fewer training images. New `concepts/video-diffusion-3d-reconstruction.md`.
- **Track Action Model** (2612.22942) — video-diffusion 3D point tracker repurposed as a manipulation policy. Zero-shot SimplerEnv 32.3% average success, 72.9% grasp rate; 10-shot new tasks beat baselines. Backlink on `concepts/latent-action-learning-video-dit.md`.
- **Multi-part sewing pattern generation** (2612.24894) — garment image plus part-name caption to binary pattern mask, full scale from one waist measurement. IoU 0.663 vs 0.609 with augmented data; part-count error 0.10 vs 2.80. New `concepts/sewing-pattern-generation.md`.
- **ENGRAM** (2612.24945) — associative memory for recurring test-time adaptation; 26/30 wins, 27.2% CIFAR-100-C, +2.7 mIoU ACDC. Weak domain fit (classifier TTA, not generation). New `concepts/associative-memory-test-time-adaptation.md`.
- **BanDiT** (2612.25139) — one endpoint-saliency ranking makes a frozen DiT elastic for any budget; 0.9% adapter. 40% compute removed: FID 2.32 vs dense 2.28 (Diff-ES 2.93, MosaicDiff 3.24); 20-step FID 3.90 vs 7.37. Backlink on `concepts/budget-aware-diffusion-caching.md`.
- **CEVR / Image to Code to Image** (2612.27210) — photographic harness (world, camera, critical eye) for code-rendered images. KD-DINOv2 down 41-61% and CMMD down 4-17% vs Canvas 2D across four coding agents; cost 3.3-8.9x. Backlinks on `concepts/pixel-space-programmatic-image-editing.md` and `concepts/code-proxy-video-control.md`.
- **Causal PDD** (2612.27215) — single-stage few-step causal video distillation with KV compressor. VBench 85.22 (14B) vs 84.77 CausVid-14B; 16 fps single GB300 for 60 s I2V rollouts. Backlink on `concepts/parallel-decoding-distillation.md`.
- **NoLA-VAE** (2612.27231) — noisy latent semantic alignment for VAEs. ImageNet PSNR 32.83 dB, Qwen-Image-Bench 26.37; TTS WER 4.78% vs 6.17% Semantic-VAE. Backlink on `concepts/vae-latent-space-downstream-diffusion.md`.
- **Joint Discrete Diffusion** (2612.29437) — CRF head on frozen masked-diffusion LMs; 1.9x throughput at half the steps. Weak domain fit (text-only dLLM). New `concepts/joint-discrete-diffusion.md`.
- **RankGPO** (2612.29448) — listwise ranking reward alignment on the deterministic video-flow ODE. About 20x lower training compute (5.11 vs 102.22 GPU-hours HPS+CLIP); VQ 2.916 -> 3.424, MQ 0.838 -> 1.433. Backlink on `concepts/grpo-i2v-post-training.md`.
- **AMoMo** (2612.29449) — future-attention readout from a video DiT for contact and 3D motion prediction. 13.8 cm mean displacement error vs 24.7 cm; 0.352 s per prediction vs 3.91 s. Backlink on `concepts/latent-action-learning-video-dit.md`.
- **LoRA defender adapters** (2612.30999) — DPO-LoRA LLM defenders against diverse GRPO attackers. Llama fixed/fresh DSR@8 1.000; Phi fresh 0.833; Qwen3.5-4B fresh 0.896. Weak domain fit (text LLM red teaming). New `concepts/lora-defender-adapters.md`.
- **SAE-Locked LoRA** (2612.31107) — frozen SAE as gradient-routing coordinate system for LLM knowledge edits. CounterFact success 99.6 vs 99.8; locality 89.5 vs 63.7; 91.8% after 100 edits vs 18.2% MEMIT. Weak domain fit (text LLMs). New `concepts/sae-locked-lora.md`.
- **ALP-FINEv1.0** (2612.31163) — climate downscaling chain (bias correction + U-Net/residual-diffusion/CFM SR) over Switzerland. Paired SR beats interpolation; unpaired performance depends on BC method; trends within 0.1 °C of RCM warming. Weak domain fit (climate). New `concepts/climate-super-resolution-bias-correction.md`.
- **Index** — appended "Ingest 2026-12-22 — arXiv batch (18 papers)" table with 18 sources and 8 concepts.
- Routing: wiki-only. No brief, no inbox file moved.

## [2026-12-22] ingest | late arXiv batch — 3 image-gen papers

- **GenDynA** (2612.35497) — static textured avatar template to animatable 4D avatar via video diffusion priors (MiniMax H3 animation + 4DAnyone view interpolation), template tracking, neural deferred rendering. Novel-pose Table 1: PSNR 26.55, LPIPS 0.0502, FVD 18.1 vs ExAvatar 26.50 / 0.0705 / 71.5; 100k-style ablation 28.35 / 0.084 / 14.0. Moderate peripheral domain fit (avatar / 4D generation). New `sources/arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.md` and `concepts/static-template-4d-avatar-generation.md`. Backlinks on `concepts/video-diffusion-3d-reconstruction.md`.
- **WorldFlow** (2612.35523) — states-before-pixels T2V: stage one flow matching in native V-JEPA 2.1 representation space (hyperspherical Riemannian flow matching with v-prediction), stage two LTX VAE rendering. 100k FVD 83.57 vs LTX-2.3 99.37 and CT baseline 103.25; VBench total 84.58 / semantic 83.00; state ablation no-state DINO similarity 0.36 vs no-prompt 0.98; full pipeline about 3x sampling cost. Strong domain fit. New `sources/arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.md` and `concepts/representation-space-video-generation.md`. Backlinks on `concepts/vae-latent-space-downstream-diffusion.md`.
- **TRACER** (2612.35525) — post-quantization K/V calibration for causal world models guided by causal attention sensitivity; rank-32 low-rank K/V correction on self-generated quantized trajectories. W3A8 imaging quality +2.43 avg (up to +5.39 on LingBot-World 2.0 1.3B GPTQ W3A8; tail +3.22); W4A8 +0.81 avg; HY-World 1.5 GPTQ W3A8 Image 49.66 -> 51.73; W4A8 latency down up to 30.7%, peak memory down 59.0% vs BF16. Strong domain fit (video world-model efficiency). New `sources/arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.md` and `concepts/quantized-causal-world-models.md`. Backlinks on `concepts/world-models-video-generation.md` and `concepts/causal-clip-attention-long-video.md`.
- **Index** — appended "Ingest 2026-12-22 — late arXiv batch (3 papers)" table with 3 sources and 3 concepts.
- Routing: wiki-only. No brief, no inbox file moved.

## [2026-12-22] eval | Dual-Track Multi-Wiki Asset Evaluation — 1 image-gen item

- **URL 14 — doorlessai/explainer-video** — Watch, HARNESS NONE, WIKI_ONLY_NO_BRIEF. Agent Skill plus Node.js/Three.js/Canvas renderer with 132 deterministic animation templates, 16:9 and 9:16 1080p MP4, -14 LUFS audio. MIT via third-party sources only. Stars burst from 1.5k (Dec 15) to 3,064 (Dec 17), +4,476 in 16 days. QAI Medium finding: unreferenced `scripts/quick-render.sh`; repo moved from kaomei/explainer-video on Dec 15. Cross-wiki: image-gen primary, `@game-dev-wiki`, `@ccc-wiki`.
- New `sources/eval-2026-12-22-url-14-doorlessai-explainer-video.md`; backlink on `concepts/code-proxy-video-control.md`.
- Index appended "Multi-Wiki Dual-Track Evaluation 2026-12-22 — 1 image-gen item" section with 1 source row. No commit, no archive, no inbox move.

## [2026-12-30] ingest | arXiv batch — 15 image-gen papers

- **Camsistency** (2612.37715) — training-free multi-trajectory video re-rendering via attention routing on frozen camera-controlled models. Co-revealed matched-pixel ratio: ReCamMaster 0.234 -> 0.646 (2.8x), Vista4D 0.316 -> 0.532, Vista4D-Expand 0.494 -> 0.572, AnyView 0.474 -> 0.689 (two views); 4D reconstruction PSNR +4.2 dB (18.71 -> 22.94). Backlink on `concepts/camera-controlled-video-generation.md`.
- **Demographic bias in T2I** (2612.37735) — cross-model audit of 84,000 images from 420 occupational prompts across four models. 69,144 faces detected; 89.3% male / 10.7% female; female share 6.9% (Kandinsky 2.2) to 15.7% (SD 1.5); prompt debiasing raises 5.3-17.5% to 41.5-50.8% and cuts MAD 81-98% (PixArt residual 0.8 pp); religion prompts 8.4% vs neutral 11.1%. New `concepts/t2i-demographic-bias-auditing.md`.
- **VOVR** (2612.37737) — native vision-only one-step video restoration with bidirectional AE and DINOv2 + optical-flow conditioning. Matched-Wan2.1 vision-only RealVSR PSNR 19.06 -> 20.29, DOVER 37.37 -> 39.90; user study 68/120 (56.7%) vs 13/120 (10.8%); causal-AE ablation DOVER 38.25 -> 32.72. New `concepts/vision-only-video-restoration.md`.
- **WorldVerse** (2612.39578) — video-diffusion world model with frame-wise latents, RankRoPE, and unified 3D rendering guidance. Orbia 77.41 (second overall, first open-source); WorldExam revisit PSNR 26.69 (+4.97 over NeoVerse 21.72), SSIM 0.819, LPIPS 0.086; DL3DV 3-view +2.69 dB; 80 frames 35.3 s on 8x H20. Backlink on `concepts/multi-view-3d-consistent-world-models.md`.
- **Image quality cue transmission** (2612.39597) — counterfactual CLIP/RALI weight transplants show transfer reversal; frozen CLIP block-18 ridge readout 0.754 external SRCC (RALI 0.755; final CLS 0.702); bypassing late blocks collapses CIFAR-100 zero-shot 77.24% -> 2.18%; block-14 residual protection 0.744 external SRCC at 75.85% zero-shot; Qwen2.5-VL spatial relay 0.735 external SRCC vs LoRA 0.724. New `concepts/vision-encoder-quality-cue-transmission.md`; backlink on `concepts/metric-validity-vs-human-judgement.md`.
- **SolarWM-Lite** (2612.39765) — 33B camera-controlled world model on MiniMax-H3; 67k curated clips (<5% of 1.43M) and 4k bidirectional steps (80% fewer) cut FVD 214.87 -> 164.55 (-23%); WBench overall 74.8 -> 82.7; 4-step Orbia 81.41, persistence 70.28 -> 79.89; DiT 7.1 -> 31.5 FPS, streaming 24.4 FPS at 768p, action-to-first-frame 6.90 -> 0.58 s. Backlink on `concepts/world-models-video-generation.md`.
- **CDLM-Solver** (2612.41338) — training-free continuous diffusion LM sampler. 1024-token passages in 16 NFEs, 45x speedup over 1024-step native sampling; Gen-PPL -33-57% at 16 NFEs; LangFlow 16 NFE Gen-PPL 18.8 (OWT) / 31.6 (LM1B) vs 230 / 156 for 16 native steps; blind LLM 155:2 and 128:15. Weak domain fit (text-only). New `concepts/continuous-diffusion-language-model-sampling.md`; backlink on `concepts/joint-discrete-diffusion.md`.
- **DaCapo** (2612.41409) — mask-free pose-free minute-scale character replacement via sparse anchoring + streaming synthesis. 768p at 27.3 FPS end-to-end on 8x H100 (34.2 FPS DiT); PSNR 21.89 / 21.57 / 21.72 across 60 s vs MoCha 21.24 / 20.50 / 20.83; 6.3-14.9x higher throughput than 4-step alternatives. New `concepts/video-character-replacement.md`; backlink on `concepts/video-identity-inheritance.md`.
- **VideoGEAR** (2612.41416) — six algebraic laws, six task families, 1,080 items. Human pass rate 10.8%, no law beyond Identity exceeds 6.4%; visual quality 0.713 vs operation accuracy 0.252; judge kappa 0.65 vs direct-question baseline 0.29; Gemini Omni 1.2 Flash passes 32/72 (0.444). Backlink on `concepts/metric-validity-vs-human-judgement.md`.
- **DGA** (2612.45238) — energy-based Gibbs alignment for diffusion LLM RL. LLaDA-8B Pass@1: Sudoku 91.6 (wd1 57.4, +34.2), Countdown 76.6 (wd1 59.0, +17.6), GSM8K 82.9 / 83.4 at 256 / 512; GSM8K training 7.4 h vs Diffu-GRPO 9.0 h and d-TreeRPO 14.5 h; 13% less peak memory (73.5 vs 84.5 GB). Weak domain fit (text-only). New `concepts/diffusion-llm-gibbs-alignment.md`; backlink on `concepts/discrete-diffusion-vla-reinforcement-learning.md`.
- **FastRSI** (2612.45300) — closed-loop inference-engine RSI without forks. 2.26x trial rate; certified online throughput +11.7-42.9%; LLM speedups 1.59-3.89x (up to 5.30x Batch-128); Wan2.2 1.46x (10.75 -> 7.36 s/vid, exact RGB); R2 rebuilds 4.4-8.8 s; 96.0% (95/99) unscreened GPU proposals fault or gain nothing. Partial domain fit (serving systems). New `concepts/inference-engine-recursive-self-improvement.md`.
- **LexA** (2612.45385) — CPU-backed lexical adapters. Biography QA 26.65% -> 88.76% as bank grows 4K -> 128K with 10.10M GPU params (BoRA 71.81% at 43.59M; LoRA r=128 72.28% at 80.74M); WikiDYK 33.63% vs 25.64% LoRA; 256K bank keeps ~25.6K tokens/s and cuts peak GPU memory 72.0 -> 63.8 GiB. Weak domain fit (text LLMs). New `concepts/cpu-backed-lexical-adapters.md`.
- **PixelWorld** (2612.47147) — LLM pixel programming outputs RGB frames as Python code, no diffusion. GPT-6.3-Astra: Physics-IQ 60.46, Last Exam 73.54, PhyGenBench 0.833, PCVE 0.788; RBench 0.439, RoboJudge 4.110, WorldArena2 69.92; OmniPhys 0.526, PhyEditBench 8.25; lower cost than commercial video APIs; still beats diffusion baselines without visual tokens. New `concepts/pixel-programming-video-generation.md`; backlinks on `concepts/pixel-space-programmatic-image-editing.md` and `concepts/code-proxy-video-control.md`.
- **Which noise levels matter** (2612.47148) — log-Sobolev theory for discrete diffusion. Gaussian band [alpha, sqrt(2) R] suffices; any single uniform-noise level suffices at price C(nu) + 1/2; Gaussian single-level price e^{R^2/sigma^2} sharp up to polynomial factors; errors above 4 s_mu decay as 1/sigma; -epsilon^2 log(2 + C(mu)) accumulation with c = 1/2 (Gaussian) / 1/4 (uniform). Theory-only; weak domain fit. New `concepts/discrete-diffusion-noise-schedule-theory.md`; backlink on `concepts/joint-discrete-diffusion.md`.
- **GenFusion360** (2612.47188) — evolving panoramic memory for 3D scene generation and revision. ScanNet++/Replica PSNR gains 2.4 / 2.4 / 1.6 dB and 3.5 / 2.1 / 1.0 dB at 3/6/9 inputs; six panoramas match 32 perspective images (21.52 vs 21.48 dB) at 37.5% tokens; update improves WS-PSNR 14.29 -> 18.53 dB; 2 -> 8 panoramas cuts depth error 0.167 -> 0.138. Backlink on `concepts/panoramic-gaussian-video-world-models.md`.
- **Index** — appended "Ingest 2026-12-30 — arXiv batch (15 papers)" table with 15 sources and 10 concepts.
- Routing: wiki-only. No commit, no archive, no inbox file moved.
