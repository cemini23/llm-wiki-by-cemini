# Wiki Index

Content-oriented catalog of every page in the wiki. Updated on every ingest. Read this first when answering a query — drill into pages only after scanning here.

Format: each row is `[title](path) — one-line summary — tags`. A ⚠ marker means the stub has quality flags (see the stub's frontmatter).

---

## Sources

### Ingest 2026-12-12 (distillation, denoiser, layout baseline)

- [π²-Flow progressive distillation (arXiv:2612.15428)](sources/arxiv-pi2-flow-progressive-distillation-2612.15428.md) — flow-map, not optical flow; jump-length curriculum then fixed-trajectory Stage 2; 1 NFE splits (GenEval best, OneIG worst) — `paper, distillation, few-step, flow-matching, t2i, t2v`
- [Quantum reservoir denoiser (arXiv:2612.15362)](sources/arxiv-quantum-reservoir-diffusion-denoiser-2612.15362.md) — frozen quantum reservoir plus ridge readout; digital full-Pauli gains 2 FID on Fashion-MNIST, D-Wave loses to ridge; curiosity, not practice — `paper, diffusion, denoiser, quantum, negative-result`
- [FloorOpt whole-floor optimization (arXiv:2612.15330)](sources/arxiv-flooropt-whole-floor-optimization-2612.15330.md) — MILP/DP layout holds exact counts 31/31; FLUX-associated baseline 3/31; constraint boundary case — `paper, optimization, floorplan, baseline, non-generative`
- [Progressive flow-map distillation](concepts/flow-map-progressive-distillation.md) — teacher reliability sets the jump limit; diagnose distillation by where the student queries land — `concept, distillation, flow-map, few-step`
- [Quantum reservoir as a diffusion denoiser](concepts/quantum-reservoir-diffusion-denoiser.md) — four questions to ask before believing a quantum-ML gain — `concept, quantum, reservoir-computing, diffusion`
- [Whole-floor layout optimization vs diffusion](concepts/whole-floor-layout-optimization.md) — where a generative image model loses to a small constrained optimizer, and where it wins — `concept, layout, optimization, diffusion-baseline`

### Ingest 2026-12-03 — v10.14 eval wave (1 model)

- [Caveling-2-Mini (caveman-so)](sources/eval-v1014-url-13-caveling-2-mini.md) — 26.4B Image-Text-to-Text MoE, Apache-2.0, 19.5 GB VRAM plus Q4_K_M GGUF. Vendor reports 54.0% fewer vision output tokens and 1.71× TTFA at xhigh. Watch: untrained vision encoder, no independent trading-card OCR benchmark against Qwen2.5-VL. — `model, vlm, ocr, moe, collectibles, watch`

### K293 ingest (2026-10-20)

- [k293-image-gen-wave](concepts/k293-image-gen-wave.md) — OpenVLHarness hub — `k293, harness`
- [OpenVLHarness (arXiv:2610.26860)](sources/arxiv-openvlharness-2610.26860-2026-10-20.md) — tools plus multimodal memory, +9.7–12.6 over no-tool baselines; REFERENCE — `paper, tools, memory, k293`

### Ingest 2026-10-27 (scene generation)

- [SceneBloom (arXiv:2610.32978)](sources/arxiv-2610.32978-scenebloom-agentic-indoor-environment-generation-2026-10-27.md) — diffusion layout priors plus a compile step yield collision-free 3D rooms; nav policies beat real-scan training — `paper, 3d-generation, scene-generation, agents`

Sources are ingested research material (PDFs, docx, GitHub READMEs, model cards, deep-research outputs). One page per canonical source.

- [UniReasoner: LLMs are Universal Reasoners for Visual Generation](sources/unireasoner.md) — Apple+JHU paper formalizing the understanding-generation gap and proposing Draft-Evaluate-Diffuse; 0.79→0.88 GenEval on identical SANA backbone — `paper, llm, diffusion, t2i, compositional-alignment`
- [Synthetic Character Consistency Survey (May 2026)](sources/synthetic-character-consistency-survey.md) — deep-research synthesis of the 2026 persona-consistency pipeline (synthesis → LoRA training → identity adapters → multi-angle datasets → video carry → failure modes); companion to [briefs/persona-consistency.md](../briefs/persona-consistency.md) — `survey, persona-consistency, lora-training, identity-adapters, video-consistency, deep-research`
- [Uncensored AI Image Generation Survey (May 2026)](sources/uncensored-image-generation-survey.md) — deep-research synthesis of the 2026 uncensored T2I landscape: 5-tier censorship framework, DiT pivot, Eastern Vanguard vs Western alignment dichotomy, model catalog (Pony / Illustrious / NoobAI / FLUX / Z-Image / Qwen / SDXL fine-tunes), de-censoring techniques, hardware/quantization tiers — `survey, uncensored, t2i, censorship-taxonomy, de-censoring, hardware, deep-research`
- [Video Generation Models Survey (May 2026)](sources/video-generation-survey-2026.md) — deep-research synthesis of the 2026 open-weight + closed-API video model landscape: Wan / HunyuanVideo / LTX-2 / Mochi / CogVideoX / Seedance; latent-chaining for length; lipsync stack (LatentSync / MuseTalk / UniSync); abliterated text-encoder de-censoring; per-model licensing + uncensorability rating — `survey, video-generation, t2v, i2v, deep-research, uncensored, latent-chaining, lipsync`
- [Software Stack for Adult AI Persona Operations (May 2026)](sources/persona-ops-stack-2026.md) — deep-research synthesis of the 7-axis persona-ops stack (scheduling / multi-account / DM-automation / voice-cloning / orchestration / image+video pipelines / content-calendar); 2026 modal: Postiz + SillyTavern + Fish-Speech + n8n + ComfyUI; Reddit/X crackdown → Telegram migration; hosted-LLM NSFW dead-end — `survey, persona-ops, automation, scheduling, dm-automation, voice-cloning, orchestration, deep-research`
- [Adult AI Personas: Monetization, Ethics, Law (May 2026)](sources/persona-monetization-2026.md) — deep-research synthesis of the synthetic-creator economy: Aitana Lopez / Emily Pellegrini / Lexi Love case studies, Fanvue $100M ARR / 20% commission, AI-slop pivot to 3-5 posts/wk, failure modes (TikTok 51K bans, OF zero-tolerance deepfakes), payment orchestration (CCBill / SegPay / Verotel + crypto fallback), 2257/OSA/EU AI Act — `survey, persona-monetization, case-studies, fanvue, payment-rails, legal-compliance, deep-research`
- [AI Creator Operations & Compliance Blueprint (2026)](sources/ai-creator-operations-blueprint.md) — operational blueprint for 100% AI-generated synthetic persona agency: KYC/2257 compliance, Florida Protected Series LLC tax structure, platform viability matrix (Fanvue/OnlyFans/Patreon/Passes), 4-phase launch sequence, daily ops via OpenRouter/n8n/CRM — `operations, compliance, KYC, platform-viability, launch-sequence, legal` ⚠ stub-source
- [AI Content Factory Workflow Design — Windows Multi-GPU](sources/ai-content-factory-workflow-design.md) — VRAM isolation, CUDA fallback control, TensorRT quantization, tri-layered consistency (IP-Adapter + PuLID + ControlNet), dual-layer RAG, metadata scrubbing — `source, windows, multi-gpu, tensorrt, persona-consistency, rag` ⚠ stub-source
- [Mac Studio AI Content Factory Design](sources/mac-studio-ai-content-factory-design.md) — UMA memory optimization (`iogpu.wired_limit_mb`), MLX vs llama.cpp benchmarks, KV cache quantization, ReAct agentic workflows, IP-Adapter-FaceID pipeline — `source, mac-studio, apple-silicon, mlx, reAct, agentic` ⚠ stub-source
- [Virtual Persona Narrative Development Strategy](sources/virtual-persona-narrative-development-strategy.md) — parasocial PSR engineering, OpenRouter CYOA storylines, 4-pillar GEO strategy, Schema.org Person markup, 12-month narrative arc — `source, persona, openrouter, geo, narrative, seo` ⚠ stub-source
- [AI Persona Launch Strategy Analysis — Critical Evaluation (2026)](sources/ai-persona-launch-strategy-analysis.md) — technical compatibility evaluation (scored 3/10 for cloud-dependent advice); recommends Mac Studio/MLX/Draw Things, OpenRouter API with context truncation, IP-Adapter/ControlNet for spatial consistency, ComfyUI+AnimateDiff for video, GEO over SEO; explicit warning against KYC spoofing — `strategy, evaluation, technical-compatibility, GEO, OpenRouter, local-generation, compliance` ⚠ stub-source
- [HeadsUp: Large-Scale 3D Gaussian Head Reconstruction (Apple, May 2026)](sources/headsup-3d-gaussian-head.md) — Apple paper (arXiv:2605.04035) on feed-forward 3DGS head reconstruction trained on 10K-subject internal multi-view dataset; UV-parameterized Gaussians anchored to neutral head template; downstream apps (text-driven novel-identity generation via DiT on latents + blendshape-driven latent animation) are research-future bridge to 3D-anchored persona consistency — research-layer reference, not build-track-deployable today (multi-camera rig + closed dataset) — `paper, 3d-gaussian-splatting, head-reconstruction, multi-view, feed-forward, identity-generation, blendshape-animation, apple, research-future`
- [Synthetic Media IP Financial Roadmap](sources/synthetic-media-ip-financial-roadmap.md) — 24-month financial/commercialization roadmap for synthetic media IP assets: Series LLC corporate structure, compute unit economics ($/image, $/min video), Web3 monetization (fan tokens, token gating, crypto gateways), SEC regulatory framework, IP valuation & exit strategies — `source, synthetic-media, ip-commercialization, financial-roadmap, corporate-structure, compute-economics, web3, fan-tokens, ip-valuation`
- [SANA-WM: Efficient Minute-Scale World Modeling with Hybrid Linear Diffusion Transformer (NVIDIA, May 2026)](sources/sana-wm-minute-scale-world-model.md) — NVIDIA paper (arXiv:2605.15178) on a 2.6B-param open-source video **world model** natively trained for one-minute 720p generation with precise 6-DoF camera control; four core designs (hybrid GDN/softmax linear attention, dual-branch camera control, two-stage long-video refiner, metric-scale pose annotation pipeline); ~213K clips, 15 days on 64 H100, 60s clip on a single GPU, distilled variant on a single RTX 5090 (NVFP4) in 34s; cross-wiki routed from OSINT — `paper, world-model, video-generation, camera-control, linear-attention, nvidia, efficient-inference, cross-wiki`
- [Privacy / Cross-image Anti-Personalization (CAP, arXiv:2504.12747)](sources/arxiv-privacy-cross-image-anti-personalization-2504-12747.md) — group-level adversarial defense against multi-image DreamBooth/LoRA personalization — `paper, privacy, anti-personalization, t2i`
- [TAGRPO — GRPO post-training for I2V (arXiv:2601.05729)](sources/arxiv-tagrpo-i2v-grpo-2601-05729.md) — trajectory-aligned GRPO for Wan 2.2 / HunyuanVideo-1.5 — `paper, i2v, grpo, post-training`
- [OmniCustom — sync audio-video customization (arXiv:2602.12304)](sources/arxiv-omnicustom-sync-audio-video-2602-12304.md) — joint identity + timbre customization on OVI DiT — `paper, audio-video, customization`
- [Visual-to-Visual Generation / V2V-Zero (arXiv:2605.12271)](sources/arxiv-visual-to-visual-generation-2605-12271.md) — visual specification pages via frozen VLM hidden states — `paper, v2v, conditioning`
- [EventSpeech — neuromorphic event camera TTS (arXiv:2605.26672)](sources/arxiv-eventspeech-neuromorphic-tts-2605-26672.md) — REFERENCE-ONLY expressive speech from event streams — `paper, tts, reference-only`
- [Proprio — physics self-scoring for video (arXiv:2605.28230)](sources/arxiv-proprio-physics-video-2605-28230.md) — training-free flow-residual best-of-N / refinement — `paper, physics, inference-time`
- [YoCausal — VDM causality benchmark (arXiv:2605.30346)](sources/arxiv-yocausal-world-model-benchmark-2605-30346.md) — RSI/CCI metrics via reversed real-world videos — `paper, world-model, causality, benchmark`
- [OptiWorld — optimal control for video world models (arXiv:2606.00499)](sources/arxiv-optiworld-optimal-control-video-world-2606-00499.md) — inference-time planning under physical constraints before render — `paper, world-model, optimal-control, physics`
- [Agent guardrail (routed to cybersec, arXiv:2605.29251)](sources/arxiv-2605-29251-provably-secure-agent-guardrail-routed.md) — dedup stub; full page in cybersecurity wiki — `paper, routed, cross-wiki`
- [MLLM Video Translation — Role-Oriented Survey (arXiv:2604.11283)](sources/arxiv-2604-11283-mllm-video-translation-survey.md) — MLLM roles (semantic reasoner / expressive performer / visual synthesizer) replacing cascaded dubbing pipelines — `paper, survey, video-translation, mllm, lipsync, dubbing`
- [Cert-LAS — Certified T2I Model Ownership Verification (arXiv:2605.29809)](sources/arxiv-2605-29809-cert-las-t2i-mov.md) — layer-adaptive smoothing for robust diffusion watermark MOV under removal attacks — `paper, security, watermarking, t2i, ip`
- [DecMem — Minute-Long Consistent World Generation (arXiv:2605.31336)](sources/arxiv-2605-31336-decmem-world-generation.md) — decoupled sparse-global + anchored-local memory for Kling world models — `paper, world-model, memory, long-horizon, kling`
- [Geo-Cultural Values for Pluralistic Safety Alignment (arXiv:2606.00369)](sources/arxiv-2606-00369-geo-cultural-safety-alignment.md) — Inglehart-Welzel cultural zones explain safety-rating variance beyond demographics — `paper, safety, alignment, culture, rlhf`
- [DSR — Cross-Modal Jailbreaking (arXiv:2606.01837)](sources/arxiv-2606-01837-dsr-cross-modal-jailbreak.md) — benign primitives recomposed into harmful MLLM outputs at inference — `paper, security, jailbreak, mllm, red-team`
- [Foley-Omni — Unified Video Soundtrack Generation (arXiv:2606.03672)](sources/arxiv-2606-03672-foley-omni.md) — joint speech + SFX + music V2ST in one latent process; V2ST-Bench — `paper, audio, foley, v2st, unified-generation`
- [KGEdit — knowledge-graph T2V control (arXiv:2605.29509)](sources/arxiv-2605-29509-kgedit-knowledge-graph-video-editing.md) — training-free AAKG/SSIM/TASC structured semantic control — `paper, t2v, knowledge-graph, training-free`
- [LongLive-RAG — RAG for AR long video (arXiv:2606.02553)](sources/arxiv-2606-02553-longlive-rag-long-video-generation.md) — retrieve non-local latents against sliding-window drift — `paper, long-horizon, rag, nvidia`
- [Video-Mirai — foresight training for AR video (arXiv:2606.03971)](sources/arxiv-2606-03971-video-mirai-autoregressive-foresight.md) — future-informed representation alignment; inference unchanged — `paper, autoregressive, training, consistency`
- [LA-LQR — activation steering for T2V (arXiv:2606.04775)](sources/arxiv-activation-steering-video-gen-2606.04775-2026-06-05.md) — reduced-order LQR on DiT activations for inference-time concept/safety steering — `paper, video-generation, steering, safety, optimal-control`
- [AAD-1 — one-step autoregressive I2V distillation (arXiv:2606.03972)](sources/arxiv-2606-03972-aad-1-one-step-ar-video.md) — asymmetric adversarial distillation; bidirectional discriminator + DMD warmup for 1-step Wan AR I2V — `paper, autoregressive, distillation, one-step, wan`
- [AlbedoEdit — unified instance-level video editing (arXiv:2606.01362)](sources/arxiv-2606-01362-albedoedit-video-editing.md) — albedo-conditioned VOI/VOR/VTE on Wan 2.1; illumination harmonization — `paper, video-editing, albedo, intrinsic, wan`
- [JAVEdit — joint audio-visual instruction editing (arXiv:2606.03168)](sources/arxiv-2606-03168-javedit-joint-audio-visual-editing.md) — JAVEdit-100k + LTX-2.3 LoRA baseline; five human-centric AV edit categories — `paper, audio-visual, instruction-editing, ltx, dataset`
- [OrthoPhys — orthogonal-view physics-guided video (arXiv:2603.18639)](sources/arxiv-2603-18639-orthophys-physics-video.md) — two-stage Phys4View + VideoSyn; four-view foreground motion under physical attributes — `paper, physics, multi-view, world-model`
- [Cross-model safety steering (arXiv:2606.05290)](sources/arxiv-2606-05290-cross-model-safety-steering.md) — LLM safety direction transported to FLUX/Qwen-Image/Wan via benign-only alignment — `paper, safety, steering, cross-model, t2i, t2v`
- [Dream.exe — video-to-robot executability benchmark (arXiv:2606.04811)](sources/arxiv-2606-04811-dream-exe-robot-executability.md) — sim execution success as world-model probe; visual quality ≠ executability — `paper, benchmark, world-model, robotics, evaluation`
- [ReCache — budget-aware diffusion caching (arXiv:2606.06060)](sources/arxiv-2606-06060-recache-diffusion-caching.md) — REINFORCE-learned caching schedules for FLUX/HunyuanVideo/Wan — `paper, inference, caching, optimization, flux, wan`
- [MSAVBench — multi-shot audio-video evaluation (arXiv:2605.20183)](sources/arxiv-2605-20183-msavbench-multi-shot-audio-video.md) — 286-prompt MSAV benchmark; hybrid agentic eval; LTX-2.3 TI2AV best open path — `paper, benchmark, audio-video, multi-shot, evaluation, ltx, wan`
- [StreamForce — streaming force-controlled video (arXiv:2606.07508)](sources/arxiv-2606-07508-streamforce-streaming-force-video.md) — causal unified global/local time-varying force control; 16.6 FPS — `paper, world-model, interactive, force-control, streaming`
- [TIDE — unified LTX-2.3 video editing (arXiv:2606.08260)](sources/arxiv-2606-08260-tide-unified-video-editing.md) — per-token task embeddings; instruction + ref edit + multi-ref gen — `paper, video-editing, ltx, unified-model`
- [OmniTryOn — video try-on anything (arXiv:2606.08514)](sources/arxiv-2606-08514-omnitryon-video-try-on.md) — mask-free multi-object VVT; TryAny-Bench — `paper, virtual-try-on, persona, video-editing`
- [MilliVid — hierarchical latents for long video (arXiv:2606.09056)](sources/arxiv-2606-09056-millivid-hierarchical-latents.md) — coarse-to-fine token hierarchy beats FramePack on long rollouts — `paper, long-horizon, hierarchical-latent, consistency`
- [AdvGRPO adaptive red teaming — routed (arXiv:2606.09701)](sources/arxiv-2606-09701-advgrpo-red-teaming-routed.md) — LLM attacker-defender GRPO co-training; dedup stub → cybersec wiki — `paper, routed, llm-safety, red-team`
- [BareWave — waveform-native flow-matching TTS (arXiv:2606.09048)](sources/arxiv-2606-09048-barewave-waveform-native-tts.md) — direct text-to-wave zero-shot cloning; no vocoder at inference; Tongyi/Alibaba — `paper, tts, flow-matching, waveform-native, zero-shot`
- [Ultra Flash — real-time streaming HR video (arXiv:2606.09150)](sources/arxiv-2606-09150-ultra-flash-streaming-hr-video.md) — cascaded LR AR → latent SR; ~30 FPS @ 1K, ~18 FPS @ 2K single GPU — `paper, streaming, super-resolution, autoregressive, high-resolution`
- [LiteVSR — frozen DiT video super-resolution (arXiv:2606.09250)](sources/arxiv-2606-09250-litevsr-frozen-dit-vsr.md) — 11.25% trainable State-Aware Adapter on frozen DiT; 1× A100 ~12h — `paper, vsr, super-resolution, adapter, icml`
- [Prisma-World — multi-agent camera world model (arXiv:2606.09507)](sources/arxiv-2606-09507-prisma-world-multi-agent-video.md) — joint denoising + MA-RoPE + overlap curriculum; PrismaDataset/MultiAgentBench — `paper, world-model, multi-agent, camera-control`
- [Soul Computing — digital consciousness framework (arXiv:2606.10413)](sources/arxiv-2606-10413-soul-computing-digital-consciousness.md) — narrow/broad soul computing architecture for persistent digital agents; persona-ops theory — `paper, persona-ops, digital-human, theoretical`
- [Human-LLM interaction governance (arXiv:2606.08172)](sources/arxiv-2606-08172-human-llm-interaction-governance.md) — safety gating, civility steering, affective default lock-in; style drift measurement — `paper, persona-ops, llm-governance, alignment`
- [Mirage — latent spatial memory world model (arXiv:2606.09828)](sources/arxiv-2606-09828-mirage-latent-spatial-memory.md) — 3D latent cache vs RGB point cloud; 10.57× speedup; WorldScore SOTA — `paper, world-model, spatial-memory, 3d-consistency`
- [HYDRA-X — holistic visual tokenizer UMM (arXiv:2606.13289)](sources/arxiv-2606-13289-hydra-x-unified-multimodal.md) — single ViT tokenizer for image+video understand/gen/edit; Tencent Hunyuan 7B — `paper, unified-multimodal, tokenizer, tencent`
- [GW-DPO — gravity-weighted instruction hierarchy (arXiv:2606.10860)](sources/arxiv-2606-10860-gravity-weighted-instruction-hierarchy-dpo.md) — k=5 hierarchy training with bilateral GW-DPO on Llama-3.1-8B — `paper, llm, alignment, instruction-hierarchy, persona-ops`
- [AnchorEdit — causal multi-turn image editing (arXiv:2606.11751)](sources/arxiv-2606-11751-anchoredit-multi-turn-editing.md) — AR diffusion editor with self-rollout + memory; 10+ turn 1024p — `paper, image-editing, multi-turn, wan`
- [BudCache — budget-constrained step-level caching (arXiv:2606.13496)](sources/arxiv-2606-13496-budcache-diffusion-caching.md) — fixed NFE offline SA+HC cache search; FLUX + Wan2.1; ICML 2026 — `paper, inference, caching, optimization, flux, wan`
- [MoVerse — real-time panoramic Gaussian world model (arXiv:2606.13376)](sources/arxiv-2606-13376-moverse-panoramic-gaussian-world.md) — NFOV→360°→3DGS scaffold→causal AR video; 8 FPS RTX 4090 — `paper, world-model, 3d-gaussian, real-time`
- [Avatar V — video-reference talking avatar (arXiv:2606.13872)](sources/arxiv-2606-13872-avatar-v-video-reference-avatar.md) — HeyGen VideoRef DiT; sparse ref attention; 1080p commercial avatar — `paper, avatar, talking-head, heygen, persona-ops`
- [FoleyGenEx — unified controllable VTA (arXiv:2606.14049)](sources/arxiv-2606-14049-foleygenex-unified-vta.md) — five VTA modes; MMDiT flow matching; Kling Team — `paper, audio, foley, video-to-audio`
- [EAV-DFD deepfake detection — routed (arXiv:2606.15117)](sources/arxiv-2606-15117-eav-dfd-deepfake-detection-routed.md) — ensemble AV detector + teacher-student domain adapt; dedup stub → cybersec — `paper, routed, deepfake-detection`
- [CausalMotion — VLM physics guidance for training-free video (arXiv:2606.14317)](sources/arxiv-2606-14317-causalmotion-physical-reasoning-video.md) — keyframe + trajectory latent guidance for LTX-Video — `paper, video-generation, physics, vlm, training-free`
- [Memento — reconstruct-to-remember long video (arXiv:2606.14667)](sources/arxiv-2606-14667-memento-long-video-subject-reconstruction.md) — dual-query memory + subject reconstruction loss; Baidu ERNIE — `paper, long-horizon, memory, subject-consistency`
- [CHILLGuard — Chinese LLM safety guardrail (arXiv:2606.15396)](sources/arxiv-2606-15396-chillguard-chinese-llm-safety.md) — 31-micro Chinese harm taxonomy; MDPO; persona-ops moderation — `paper, llm, safety, guardrail, chinese`
- [PermaVid — edit-consistent video memory (arXiv:2606.16449)](sources/arxiv-2606-16449-permavid-disentangled-context-memory.md) — RGB/depth disentangled memory; edit-aware invalidation — `paper, video-generation, memory, video-editing`
- [CineOrchestra — entity-centric cinematic video (arXiv:2606.13768)](sources/arxiv-2606-13768-cineorchestra-entity-centric-cinematic-video.md) — unified subjects/events/camera/transitions — `paper, video-generation, cinematic, multi-subject`
- [Kairos — native world model stack for Physical AI (arXiv:2606.16533)](sources/arxiv-2606-16533-kairos-native-world-model-stack.md) — 4B hybrid linear attention; Apache-2.0 — `paper, world-model, physical-ai, open-weights`
- [UniTemp — bidirectional AR video (arXiv:2606.18702)](sources/arxiv-2606-18702-unitemp-bidirectional-video-generation.md) — any-direction generation via anchor latents — `paper, video-generation, autoregressive, bidirectional`
- [ProductConsistency — product identity editing (arXiv:2606.19103)](sources/arxiv-2606-19103-productconsistency-product-identity-editing.md) — cyclic consistency RL for brand-preserving edits — `paper, image-editing, identity, product`
- [REINS — training-free video safety steering (arXiv:2606.17257)](sources/arxiv-2606-17257-reins-video-safety-representation-steering.md) — SPCA hidden-state alignment for Wan/CogVideoX — `paper, video-generation, safety, steering`
- [TurboServe — streaming video serving (arXiv:2606.19271)](sources/arxiv-2606-19271-turboserve-streaming-video-serving.md) — stateful session placement + autoscaling — `paper, video-generation, serving, streaming`
- [OmniDrive Choreo — LLM multi-view driving world model (arXiv:2606.17536)](sources/arxiv-2606-17536-omnidrive-llm-choreographed-driving-world.md) — WorldScript + latent co-compression — `paper, world-model, multi-view, driving`
- [VoidPadding — MDLM [VOID] padding (arXiv:2606.17999)](sources/arxiv-2606-17999-voidpadding-mdlm-padding.md) — decouple EOS from padding in Dream/LLaDA — `paper, mdlm, language-model`
- [UniAR — shared-context unified multimodal AR (arXiv:2606.18249)](sources/arxiv-2606-18249-uniar-shared-context-visual-tokenizer.md) — single BSQ tokenizer for understand/gen/edit — `paper, unified-multimodal, t2i, autoregressive`
- [PAIWorld — 3D-consistent multi-view world foundation model (arXiv:2606.18375)](sources/arxiv-2606-18375-paiworld-3d-consistent-world-foundation.md) — Geo-RoPE + Latent 3D-REPA for robotic manipulation multi-cam — `paper, world-model, multi-view, 3d-consistency, robotics`
- [FreeStyle — style-content dual-reference via community LoRA mining (arXiv:2606.20506)](sources/arxiv-2606-20506-freestyle-community-lora-mining.md) — Civitai LoRA triplets + leakage-aware training on Flux/Illustrious/Qwen — `paper, lora, style-transfer, dual-reference, civitai`
- [AoiZora — topology-aware auto-parallel DiT inference (arXiv:2606.17566)](sources/arxiv-2606-17566-aoizora-topology-aware-dit-parallel.md) — TPU placement planner for Wan-class video DiT serving — `paper, inference, video-generation, serving, tpu`
- [BrainWorld — structural-prior 4D fMRI generation (arXiv:2606.17742)](sources/arxiv-2606-17742-brainworld-fmri-structural-prior.md) — sMRI-conditioned latent DiT for brain dynamics — `paper, world-model, structural-prior, peripheral`
- [UNITY — attention flow composite conditioning (arXiv:2606.20971)](sources/arxiv-2606-20971-unity-attention-flow-conditioning.md) — universal SDXL multi-control adapter (MAF) — `paper, adapter, composite-conditioning, sdxl`
- [PrivacyAlign — contextual privacy for LLM agents (arXiv:2606.21710)](sources/arxiv-2606-21710-privacyalign-llm-agents.md) — human-grounded agent privacy norms + RL reward — `paper, persona-ops, privacy, llm-agents`
- [Error-free long video — causal clip attention + T-RFlow (arXiv:2606.22370)](sources/arxiv-2606-22370-error-free-long-video-generation.md) — hybrid bidirectional/causal clip attention + KV cache; Alibaba minute-scale — `paper, long-horizon, autoregressive, alibaba`
- [VAE latent design for sign-pose diffusion (arXiv:2606.22959)](sources/arxiv-2606-22959-vae-latent-sign-pose-diffusion.md) — reconstruction ≠ downstream diffusion quality; peripheral — `paper, vae, latent-diffusion, peripheral`
- [CaR — implicit memory for video world models (arXiv:2606.23105)](sources/arxiv-2606-23105-car-implicit-memory-video-world.md) — Retrieval Attention + SceneFly; hard-cut trajectories — `paper, world-model, memory, camera-control`
- [SteerVTE — video text editing (arXiv:2606.23254)](sources/arxiv-2606-23254-steervte-video-text-editing.md) — glyph/style adapter on frozen DiT; SteerVTE-1M — `paper, video-editing, text-rendering, bytedance`
- [TF-RefusalBench — domain LLM over-alignment (arXiv:2606.23375)](sources/arxiv-2606-23375-tf-refusalbench-over-alignment.md) — refusal + disclaimer vs faithfulness; abliteration eval — `paper, llm-governance, alignment, persona-ops`
- [GeoT2V-Bench — 3D consistency via reconstruction (arXiv:2606.24829)](sources/arxiv-2606-24829-geot2v-bench-3d-consistency.md) — MedianGS profile for camera-prompted T2V — `paper, benchmark, 3d-consistency, evaluation`
- [TinyHistory — lightweight video history embeddings (arXiv:2512.23851)](sources/arxiv-2512-23851-tinyhistory-lightweight-video-history.md) — two-stage history encoder for AR Wan/Hunyuan — `paper, long-horizon, memory, autoregressive`
- [Open AI in the Wild — r/LocalLLaMA adoption (arXiv:2606.22211)](sources/arxiv-2606-22211-open-ai-local-llama-wild.md) — pragmatic openness HCI study — `paper, persona-ops, local-llm, community`
- [Lighting-consistent 3DGS object transfer (arXiv:2606.22481)](sources/arxiv-2606-22481-lighting-consistent-object-transfer-3dgs.md) — dot3d harmonization pipeline — `paper, 3dgs, compositing, peripheral`
- [dVLA-RL — discrete diffusion VLA RL (arXiv:2606.23623)](sources/arxiv-2606-23623-dvla-rl-discrete-diffusion-vla.md) — robotics peripheral — `paper, robotics, vla, peripheral`
- [VideoAgent — agentic video understanding and editing (arXiv:2606.23327)](sources/arxiv-2606-23327-videoagent-all-in-one-framework.md) — 30+ editing agents + shot planning; VideoEdit benchmark — `paper, video-editing, agent, orchestration, snap`
- [Vera — layered content-preserving video editing (arXiv:2606.23610)](sources/arxiv-2606-23610-vera-layered-content-preserving-video-editing.md) — edit layer + alpha matte MoT compositing — `paper, video-editing, layered-diffusion, netflix`
- [Tatoxa — Tatar text detoxification (arXiv:2606.26015)](sources/arxiv-2606-26015-tatoxa-text-detoxification-tatar.md) — low-resource detox pipeline; peripheral moderation — `paper, nlp, detoxification, moderation, peripheral`
- [NaviCache — test-time self-calibration video caching (arXiv:2606.26795)](sources/arxiv-2606-26795-navicache-test-time-self-calibration-caching.md) — INS-guided feature caching; Wan/HunyuanVideo — `paper, video-generation, caching, inference, icml-2026`
- [SVOO — input-stable sparse attention for video (arXiv:2603.18636)](sources/arxiv-2603-18636-svoo-input-stable-sparse-attention-video.md) — training-free 3D attention sparsity; Wan2.1 up to 1.93× — `paper, video-generation, sparse-attention, inference, icml-2026`
- [HunyuanImage 3.0 — technical report (arXiv:2509.23951)](sources/arxiv-2509-23951-hunyuanimage-3-0-technical-report.md) — 80B MoE AR native multimodal T2I; 13B active — `paper, t2i, multimodal, moe, tencent`
- [RayPE — ray-space PE for 3D video (arXiv:2606.27345)](sources/arxiv-2606-27345-raype-ray-space-positional-encoding-3d-video.md) — Plücker Q/K injection on Wan2.2 — `paper, video-generation, camera-control, 3d-aware`
- [UCM — camera + memory PE warping (arXiv:2602.22960)](sources/arxiv-2602-22960-ucm-camera-control-memory-world-models.md) — world-model revisit via time-aware PE warp — `paper, world-model, camera-control, memory`
- [Obliviate — AR concept erasure (arXiv:2606.28643)](sources/arxiv-2606-28643-obliviate-autoregressive-concept-erasure.md) — KL trajectory erasure for Liquid/Janus/Emu3 — `paper, concept-erasure, safety, autoregressive`
- [Ask-Solve-Generate — self-evolving UMM (arXiv:2606.27376)](sources/arxiv-2606-27376-ask-solve-generate-self-evolving-multimodal.md) — unlabeled self-consistency post-training — `paper, unified-multimodal, self-training`
- [IPA — implicit preference alignment for human animation (arXiv:2605.07545)](sources/arxiv-2605-07545-implicit-preference-alignment-human-animation.md) — good-only hand post-training on VACE — `paper, human-animation, post-training, icml-2026`
- [MSTEdit — self-prompting scene text editing (arXiv:2605.15523)](sources/arxiv-2605-15523-self-prompting-scene-text-editing.md) — FLUX-Fill in-context glyph/style swap — `paper, image-editing, text-rendering, icml-2026`
- [SGMD — score gradient matching video distillation (arXiv:2605.30116)](sources/arxiv-2605-30116-sgmd-score-gradient-matching-distillation.md) — DMD2 alternative; ~3× train speedup — `paper, video-generation, distillation, few-step, wan`
- [Personality sliders — SAS inference-time LLM steering (arXiv:2603.03326)](sources/arxiv-2603-03326-personality-sliders-llm-inference-time.md) — Big Five composable activation steering — `paper, persona-ops, llm, activation-steering`
- [CPE — mechanistically eliciting latent behaviors in LLMs (arXiv:2606.29604)](sources/arxiv-2606-29604-causal-perturbative-elicitation-llm.md) — unsupervised low-rank weight-space adapters for hidden LLM behavior modes; persona-ops reference, Phase-0 WATCH — `paper, persona-ops, llm, activation-steering, alignment`
- [QWERTY — query-warped video motion control (arXiv:2607.01869)](sources/arxiv-2607-01869-qwerty-query-warped-video-motion-control.md) — training-free mask/flow motion control for Wan2.2 and CogVideoX via semantic query warping — `paper, video-generation, motion-control, training-free, wan`
- [Lights, Camera, Carbon — video energy scaling (arXiv:2607.04553)](sources/arxiv-2607-04553-lights-camera-carbon-video-energy-scaling.md) — architectural T2V/T2VA energy scaling laws; <3% MAPE on six open models — `paper, video-generation, sustainability, compute-economics`
- [MobileWan — mobile Wan2.2 distillation (arXiv:2607.06173)](sources/arxiv-2607-06173-mobilewan-mobile-video-diffusion.md) — Qualcomm chunk-wise Wan2.2-5B → phone NPU; WATCH for weights — `paper, video-generation, wan, mobile, distillation`
- [SPaRa–DCAL — stage-aware persona LoRA (arXiv:2607.07173)](sources/arxiv-2607-07173-spara-dcal-subject-driven-personalization.md) — timestep LoRA scaling + distribution-calibrated candidate selection — `paper, persona-consistency, lora, personalization`
- [FourTune — W4A4G4 diffusion LoRA post-training (arXiv:2607.05711)](sources/arxiv-2607-05711-fourtune-4bit-diffusion-post-training.md) — native 4-bit LoRA train on FLUX.1-dev; 2.25× memory / 2.27× throughput vs BF16 — `paper, lora-training, quantization, flux`
- [HunyuanVideo-HOMA — weak HOI animation (arXiv:2506.08797)](sources/arxiv-2506-08797-hunyuanvideo-homa.md) — human+object weak-control video on HunyuanVideo; WATCH for weights — `paper, video-generation, hunyuanvideo, hoi`
- [Safety Degradation in AI Agents (arXiv:2505.14215)](sources/arxiv-2505-14215-safety-degradation-ai-agents.md) — retrieval broadens agent harm/refusal collapse; persona-ops REFERENCE — `paper, llm-safety, retrieval, persona-ops`
- [Nemotron Audex unified audio intelligence (arXiv:2607.05196)](sources/arxiv-2607-05196-nemotron-audex-unified-audio-intelligence.md) — unified audio-text MoE without text regression; NVIDIA NC license — `paper, voice, tts, nvidia, audex`
- [MoWorld Flash World Model (arXiv:2607.06216)](sources/arxiv-2607-06216-moworld-flash-world-model.md) — 50 FPS NPU world model; weights pending — `paper, world-model, video, flash, moxin`
- [M4V — Multimodal Mamba efficient T2V (arXiv:2506.10915)](sources/arxiv-2506-10915-m4v-multimodal-mamba-t2v.md) — MM-DiM blocks; PyramidFlow + Wan2.1 grafts; weights pending — `paper, video-generation, mamba, efficient-inference, meituan`
- [Multimodal unlearning survey (arXiv:2607.07907)](sources/arxiv-2607-07907-multimodal-unlearning-survey.md) — V+L+V+A machine unlearning map — `paper, survey, unlearning, safety`
- [PLURAL value alignment dataset (arXiv:2607.08034)](sources/arxiv-2607-08034-plural-value-alignment-dataset.md) — global values preference data — `paper, alignment, values, dataset`
- [HARVEY backdoor removal (arXiv:2607.05748)](sources/arxiv-2607-05748-harvey-backdoor-removal.md) — learn backdoor oracle to remove backdoor; peripheral ML security — `paper, ml-security, peripheral`
- [Contravariance Theory — NeuroAI strong alignment (arXiv:2607.08561)](sources/arxiv-2607-08561-contravariance-theory-strong-alignment.md) — weak→strong privileged-axis theorems; peripheral false positive on "alignment" query — `paper, neuroai, theory, peripheral`
- [ZipL-Dialog — latent flow-matching dialog TTS (arXiv:2607.12496)](sources/arxiv-2607-12496-zipl-dialog-latent-flow-matching.md) — multi-minute dialog; WATCH weights — `paper, voice, tts, dialog, efficient-inference`
- [AutoSIFT — style-infilling TTS (arXiv:2607.12706)](sources/arxiv-2607-12706-autosift-style-infilling-tts.md) — category style surgery; WATCH — `paper, voice, tts, style-control`
- [VGIF-Score — video instruction-following eval (arXiv:2607.13527)](sources/arxiv-2607-13527-vgif-score-video-instruction-eval.md) — ST-DAG + AutoRubric; placeholder repo — `paper, video-generation, benchmark`
- [VideoRAE — VFM representation autoencoder (arXiv:2607.14088)](sources/arxiv-2607-14088-videorae-vfm-representation-autoencoder.md) — LTX-VAE alternative claim; WATCH — `paper, video-generation, vae`
- [Interactive world models as game engines (arXiv:2607.14076)](sources/arxiv-2607-14076-interactive-world-models-game-engines.md) — action-state-obs taxonomy — `paper, world-model, survey`
- [Nexus native mesh diffusion (arXiv:2607.13563)](sources/arxiv-2607-13563-nexus-native-mesh-diffusion.md) — 3D mesh peripheral — `paper, 3d, mesh, peripheral`
- [Nonequilibrium Markov particles (arXiv:2607.13391)](sources/arxiv-2607-13391-nonequilibrium-markov-particles.md) — math peripheral — `paper, theory, peripheral`
- [Attention head reweighting LLM adapt (arXiv:2607.13425)](sources/arxiv-2607-13425-attention-head-reweighting-llm.md)
- [Dialogs Russian speech corpus (arXiv:2607.14310)](sources/arxiv-2607-14310-dialogs-russian-speech-corpus.md) — studio RU conversational; REFERENCE — `paper, speech-corpus, russian, reference`
- [LALMs spoofing-aware ASV (arXiv:2607.14753)](sources/arxiv-2607-14753-lalms-spoofing-aware-asv.md) — deepfake detection adjacent; peripheral — `paper, deepfake, audio, peripheral`
- [TAMF-VTON mask-free virtual try-on (arXiv:2607.14807)](sources/arxiv-2607-14807-tamf-vton-mask-free-virtual-try-on.md) — texture-aware VTON; no code — `paper, virtual-try-on, watch`
- [RW-Voice-EQ Bench (arXiv:2607.14846)](sources/arxiv-2607-14846-rw-voice-eq-bench.md) — Hume real-world voice AI EQ; HF Space — `paper, benchmark, voice`
- [D2DF one-step video object removal (arXiv:2607.14976)](sources/arxiv-2607-14976-d2df-one-step-video-object-removal.md) — CogVideoX distill; Apache code; CONDITIONAL-GO — `paper, video-editing, object-removal`
- [TANGO AR video (CERTH/UvA)](entities/models/tango-ar-video.md) — test-time noise-guided terminal-point avoidance; WATCH — `video-generation, autoregressive, test-time`
- [HOMIE (HKUST Wan2.1 HOCVP)](entities/models/homie.md) — human-object video personalization; Apache; CONDITIONAL-GO — `video-generation, personalization, wan`
- [FilmWorld (Wan Team novel-to-film)](entities/models/filmworld.md) — agentic cinematic world modeling; WATCH — `video-generation, agentic, long-form`
- [Appearance Pointers (Brown/Adobe)](entities/models/appearance-pointers.md) — multimodal DiT region control; WATCH — `dit, region-control, editing`
- [Progressive Seed Pruning (Caltech)](entities/models/progressive-seed-pruning.md) — inference-time seed prune; MIT; CONDITIONAL-GO — `diffusion, inference-scaling`
- [SANA-Video 2.0 (NVIDIA hybrid)](entities/models/sana-video-2.md) — linear+softmax AttnRes; WATCH — `video-generation, linear-attention, nvidia`
- [WorldWeaver (UCLA/Adobe)](entities/models/worldweaver.md) — multi-agent world-state registers; WATCH — `world-model, multi-agent, streaming`
- [Self Gradient Forcing (JD long AR video)](entities/models/self-gradient-forcing.md) — native long extrapolation; Apache; CONDITIONAL-GO — `video-generation, autoregressive, long-form`
- [Vera (Kuaishou identity S2V)](entities/models/vera-identity-s2v.md) — IFMS+RALA human S2V; WATCH — `video-generation, identity, persona`
- [CFT relighting (Meitu/BIT)](entities/models/cft-relighting.md) — portrait relighting; WATCH — `relighting, image-editing`
- [Audio-Visual Flamingo (NVIDIA)](entities/models/av-flamingo.md) — long-form AV understanding; NVIDIA noncommercial; WATCH — `audio-visual, multimodal, nvidia`
- [Synthetic medical images bias (arXiv:2607.14984)](sources/arxiv-2607-14984-synthetic-medical-images-bias.md) — medical peripheral SKIP — `paper, medical, peripheral`
- [MeanFlowNFT forward-process RL (arXiv:2607.15273)](sources/arxiv-2607-15273-meanflownft-forward-process-rl.md) — MeanFlow RL; Wan WIP; WATCH — `paper, meanflow, rl, wan`
- [Hierarchical denoising visual reasoning (arXiv:2607.15278)](sources/arxiv-2607-15278-hierarchical-denoising-visual-reasoning.md) — world-model adjacent REFERENCE — `paper, visual-reasoning, reference`
- [teLLMe Why urban driving causal analysis (arXiv:2607.15254)](sources/arxiv-2607-15254-tellme-why-urban-driving-causal.md) — dashcam Causal Card; peripheral REFERENCE — `paper, driving, causal, peripheral`
- [Partition Prompt Aggregate LLM self-consistency (arXiv:2607.15277)](sources/arxiv-2607-15277-partition-prompt-aggregate-llm-self-consistency.md) — LLM statistical self-consistency; peripheral SKIP — `paper, llm, peripheral` — LLM PEFT peripheral — `paper, llm, peripheral`
- [Penalty-scaling NIPG shallow-water (arXiv:2607.15643)](sources/arxiv-2607-15643-penalty-scaling-nipg-shallow-water.md) — math.NA peripheral SKIP — `paper, math, peripheral`
- [DiTango / ChituDiffusion parallel DiT (arXiv:2607.15650)](sources/arxiv-2607-15650-ditango-chitudiffusion.md) — selective attention state reuse; MIT code; CONDITIONAL-GO — `paper, dit, parallel, inference`
- [Voice-clone attribution geometry floor (arXiv:2607.15694)](sources/arxiv-2607-15694-voice-clone-attribution-geometry-floor.md) — ASV floor on pro VA voices; REFERENCE — `paper, voice, deepfake, attribution`
- [DDR difficulty-aware Real-ISR (arXiv:2607.15711)](sources/arxiv-2607-15711-ddr-difficulty-aware-real-isr.md) — SD Real-ISR dynamic routing; WATCH no code — `paper, super-resolution, watch`
- [DSTAR DiT accelerator (arXiv:2607.15846)](sources/arxiv-2607-15846-dstar-dit-accelerator.md) — HW co-design peripheral SKIP — `paper, hardware, peripheral`
- [TANGO test-time noise-guided AR video (arXiv:2607.15849)](sources/arxiv-2607-15849-tango-test-time-noise-guided-ar-video.md) — terminal-point avoidance; code soon; WATCH — `paper, video-generation, autoregressive`
- [Audio-Visual Flamingo (arXiv:2607.16107)](sources/arxiv-2607-16107-audio-visual-flamingo.md) — NVIDIA long AV understanding; noncommercial; WATCH — `paper, audio-visual, nvidia`
- [FVAttn sparse attn + load balance (arXiv:2607.16190)](sources/arxiv-2607-16190-fvattn-sparse-attention-video.md) — Wan2.2 Ulysses Top-p; WATCH no code — `paper, sparse-attention, wan`
- [Re-Sonance dysarthric AAC (arXiv:2607.17615)](sources/arxiv-2607-17615-re-sonance-dysarthric-aac.md) — Whisper+Qwen+CosyVoice assistive; REFERENCE — `paper, speech, assistive`
- [CFT image relighting (arXiv:2607.17833)](sources/arxiv-2607-17833-cft-image-relighting.md) — consistent feature transport; WATCH placeholder repo — `paper, relighting, eccv`
- [Harness TTS expressive control (arXiv:2607.17900)](sources/arxiv-2607-17900-harness-tts.md) — style prompt-tool routing; WATCH — `paper, tts, expressive`
- [AV failure importance sampling (arXiv:2607.18106)](sources/arxiv-2607-18106-av-failure-importance-sampling.md) — commercial AV peripheral SKIP — `paper, autonomous-vehicles, peripheral`
- [mHC PEFT LLM residuals (arXiv:2607.18130)](sources/arxiv-2607-18130-mhc-peft-llm.md) — LLM PEFT peripheral SKIP — `paper, llm, peft, peripheral`
- [FlashRT multimodal agent harness (arXiv:2607.18171)](sources/arxiv-2607-18171-flashrt-agent-harness.md) — multi-GPU deploy agent; GitHub 404; WATCH — `paper, serving, multimodal`
- [HOMIE HOCVP on Wan2.1 (arXiv:2607.18217)](sources/arxiv-2607-18217-homie-video-personalization.md) — Apache code; CONDITIONAL-GO — `paper, video-personalization, wan`
- [FlowMimic mask-free edit data (arXiv:2607.18227)](sources/arxiv-2607-18227-flowmimic-mask-free-editing.md) — ByteDance; WATCH no code — `paper, video-editing, data-generation`
- [X-Translator speaker-aware S2ST (arXiv:2607.17544)](sources/arxiv-2607-17544-x-translator-s2st.md) — modular ASR-MT-TTS; CONDITIONAL-GO demo — `paper, speech, translation`
- [Moving Alphabet T2V data study (arXiv:2607.18789)](sources/arxiv-2607-18789-moving-alphabet-t2v-data.md) — Meta caption/data science; REFERENCE — `paper, video-generation, training-data`
- [PhyParam physical I2V control (arXiv:2607.18924)](sources/arxiv-2607-18924-phyparam-physical-video.md) — force/mass/friction; WATCH — `paper, physics, video-generation`
- [FilmWorld novel-to-film agents (arXiv:2607.19038)](sources/arxiv-2607-19038-filmworld-novel-to-film.md) — Wan Team; code under review; WATCH — `paper, agentic, long-form`
- [DiT template-token registers (arXiv:2607.19139)](sources/arxiv-2607-19139-dit-template-token-registers.md) — training-free prune tip; WATCH — `paper, dit, interpretability`
- [MaLoRA/MaRA LLM PEFT (arXiv:2607.19326)](sources/arxiv-2607-19326-malora-mara-llm-peft.md) — LLM peripheral SKIP — `paper, llm, peft, peripheral`
- [Appearance Pointers DiT region control (arXiv:2607.19344)](sources/arxiv-2607-19344-appearance-pointers.md) — Adobe/Brown; WATCH — `paper, region-control, dit`
- [StellarTTS mobile NAR TTS (arXiv:2607.19859)](sources/arxiv-2607-19859-stellartts.md) — sparse temporal embedding; WATCH — `paper, tts, mobile`
- [Importance-aware OBS pruning (arXiv:2607.20048)](sources/arxiv-2607-20048-importance-aware-obs-pruning.md) — PixArt-Σ training-free; WATCH — `paper, pruning, diffusion`
- [StreamHOI streaming HOI video (arXiv:2607.20174)](sources/arxiv-2607-20174-streamhoi.md) — temporal memory; WATCH — `paper, video-generation, hoi`
- [Vera identity-faithful S2V (arXiv:2607.20247)](sources/arxiv-2607-20247-vera-identity-faithful-s2v.md) — Kuaishou IFMS/RALA; WATCH — `paper, identity, persona`
- [Nonlocal spectral math (arXiv:2607.20288)](sources/arxiv-2607-20288-nonlocal-spectral-math.md) — math peripheral SKIP — `paper, math, peripheral`
- [PyroDash SLM-LLM inference (arXiv:2607.20327)](sources/arxiv-2607-20327-pyrodash-slm-llm.md) — LLM peripheral SKIP — `paper, llm, peripheral`
- [Self Gradient Forcing (arXiv:2607.20368)](sources/arxiv-2607-20368-self-gradient-forcing.md) — Apache code; CONDITIONAL-GO — `paper, video-generation, long-form`
- [Faster IndexTTS-2 streaming (arXiv:2607.21042)](sources/arxiv-2607-21042-faster-indextts-2.md) — NVIDIA Triton/TRT deploy; CONDITIONAL-GO — `paper, tts, streaming`
- [Metasurfaces silicon photonics PhD (arXiv:2607.21091)](sources/arxiv-2607-21091-metasurfaces-silicon-photonics.md) — photonics peripheral SKIP — `paper, photonics, peripheral`
- [VIPINN double screening (arXiv:2607.21352)](sources/arxiv-2607-21352-double-screening-pinn.md) — math peripheral SKIP — `paper, math, peripheral`
- [Adaptive Identity Anchoring (arXiv:2607.21434)](sources/arxiv-2607-21434-adaptive-identity-anchoring.md) — closed-loop face-swap keyframes; WATCH — `paper, identity, face-swap`
- [SANA-Video 2.0 (arXiv:2607.21553)](sources/arxiv-2607-21553-sana-video-2-0.md) — hybrid linear AttnRes; WATCH — `paper, video-generation, nvidia`
- [GraphVid graph-controllable video (arXiv:2607.21580)](sources/arxiv-2607-21580-graphvid.md) — interactive graph control; WATCH — `paper, controllable, video`
- [Progressive Seed Pruning (arXiv:2607.21591)](sources/arxiv-2607-21591-progressive-seed-pruning.md) — MIT code; CONDITIONAL-GO — `paper, diffusion, inference-scaling`
- [WorldWeaver multi-agent AR (arXiv:2607.21594)](sources/arxiv-2607-21594-worldweaver.md) — world-state registers; WATCH — `paper, world-model, multi-agent`
- [TFA online support HCI (arXiv:2607.21549)](sources/arxiv-2607-21549-tfa-online-support.md) — help-seeking study; peripheral SKIP — `paper, hci, safety, peripheral`
- [Beyond Sycophancy LLM moral (arXiv:2607.21558)](sources/arxiv-2607-21558-beyond-sycophancy-llm-moral.md) — LLM alignment peripheral SKIP — `paper, llm, peripheral`
- [LKValues Sri Lankan LLM values (arXiv:2607.20410)](sources/arxiv-2607-20410-lkvalues.md) — LLM peripheral SKIP — `paper, llm, peripheral`
- [Singlish TTS accent fine-tune (arXiv:2607.23027)](sources/arxiv-2607-23027-singlish-tts.md) — Chatterbox/CosyVoice3 Singlish; SKIP install — `paper, tts, accent, peripheral`
- [Qwen-Audio-3.0-TTS hosted (arXiv:2607.23938)](sources/arxiv-2607-23938-qwen-audio-3-0-tts.md) — Flash/Plus DashScope API; no weights — `paper, tts, hosted-api`
- [FilmBench cinematic video bench (arXiv:2607.24241)](sources/arxiv-2607-24241-filmbench.md) — FilmOps Apache eval; CONDITIONAL-GO code — `paper, benchmark, cinematic`
- [TaoMate long-form AV digital human (arXiv:2607.24359)](sources/arxiv-2607-24359-taomate.md) — LTX-2.3 anchor memory; CONDITIONAL-GO CUDA — `paper, digital-human, lipsync`
- [MXAttention MXFP4 Wan/Hunyuan (arXiv:2607.24377)](sources/arxiv-2607-24377-mxattention.md) — Ascend MindIE-SD; SKIP CUDA today — `paper, quantization, mxfp4`
- [Bayesian spatio-temporal EEG (arXiv:2607.24378)](sources/arxiv-2607-24378-bayesian-feature.md) — stats peripheral SKIP — `paper, statistics, peripheral`
- [IJCB-AFMFR synthetic FR (arXiv:2607.24422)](sources/arxiv-2607-24422-ijcb-afmfr.md) — biometrics peripheral SKIP — `paper, biometrics, peripheral`
- [Tumor Gompertz optimal control (arXiv:2607.24468)](sources/arxiv-2607-24468-tumor-gompertz.md) — medical math SKIP — `paper, math, peripheral`
- [Voice style inverse opt (arXiv:2607.25351)](sources/arxiv-2607-25351-voice-style-inverse-opt.md) — SupertonicTTS style recovery; CONDITIONAL CUDA — `paper, tts, style-vector`
- [Colloidal reciprocal theorem (arXiv:2607.25385)](sources/arxiv-2607-25385-colloidal-reciprocal.md) — physics peripheral SKIP — `paper, physics, peripheral`
- [CSAM LoRA weight detect (arXiv:2607.25750)](sources/arxiv-2607-25750-csam-lora-weight-detect.md) — UK AISI u1 fingerprint; REFERENCE — `paper, safety, moderation`
- [Clinical time-series LLM QA (arXiv:2607.25947)](sources/arxiv-2607-25947-clinical-timeseries-llm.md) — medical peripheral SKIP — `paper, medical, peripheral`
- [Perovskite mobile ions (arXiv:2607.25951)](sources/arxiv-2607-25951-perovskite-ions.md) — materials peripheral SKIP — `paper, materials, peripheral`
- [Schrödinger's Cat / GARFIELD (arXiv:2607.25984)](sources/arxiv-2607-25984-schroedingers-cat.md) — CompVis kinematics; non-commercial — `paper, world-model, motion`
- [Parallel Decoding Distillation (arXiv:2607.26004)](sources/arxiv-2607-26004-pdd.md) — Wan/LTX/Qwen-Image 4–8 NFE; WATCH FastGen — `paper, distillation, nvidia`
- [Wonder video world model (arXiv:2607.26037)](sources/arxiv-2607-26037-wonder.md) — Adobe interactive 16 FPS; WATCH — `paper, world-model, adobe`

- [Quantum Brownian transport (arXiv:2607.26678)](sources/arxiv-2607-26678-quantum-brownian.md) — physics peripheral SKIP — `paper, physics, peripheral`
- [Face-to-Speech StyleTTS2 adapter (arXiv:2607.26742)](sources/arxiv-2607-26742-face-to-speech.md) — F2S via face→style latent; WATCH — `paper, tts, face-to-speech`
- [Visual floorplan FLoc (arXiv:2607.26817)](sources/arxiv-2607-26817-floorplan-floc.md) — indoor loc peripheral SKIP — `paper, robotics, peripheral`
- [Pegasus embodied experience (arXiv:2607.26903)](sources/arxiv-2607-26903-pegasus-embodied.md) — robot data from video SKIP — `paper, robotics, peripheral`
- [Qwen-Audio-3.0-Gen-Preview (arXiv:2607.27011)](sources/arxiv-2607-27011-qwen-audio-3-gen.md) — unified speech/music/SFX DiT; hosted preview — `paper, audio-gen, qwen`
- [Video repr regularization (arXiv:2607.27036)](sources/arxiv-2607-27036-video-repr-regularization.md) — erank vs compounding error; WATCH — `paper, video-generation, regularization`
- [FreqForcing SSA long AR video (arXiv:2607.27110)](sources/arxiv-2607-27110-freqforcing.md) — spectral self-anchoring; inference TODO — `paper, video-generation, autoregressive`
- [Spatial reasoning MLLM (arXiv:2607.27145)](sources/arxiv-2607-27145-spatial-reasoning-mllm.md) — MLLM peripheral SKIP — `paper, mllm, peripheral`
- [EgoGenesis egocentric WAM (arXiv:2607.28243)](sources/arxiv-2607-28243-egogenesis.md) — OAPM + A3D-RoPE; WATCH — `paper, world-model, egocentric`
- [Rotational diffusion macromolecules (arXiv:2607.28325)](sources/arxiv-2607-28325-rotational-diffusion-macro.md) — chemistry peripheral SKIP — `paper, chemistry, peripheral`
- [HOI foundation survey (arXiv:2607.28394)](sources/arxiv-2607-28394-hoi-foundation-survey.md) — recon/gen/embodiment HOI; REFERENCE — `paper, survey, hoi`
- [Large action spaces RL (arXiv:2607.28408)](sources/arxiv-2607-28408-large-action-spaces.md) — RL thesis peripheral SKIP — `paper, rl, peripheral`
- [RefCaptioner MRVBench (arXiv:2607.28509)](sources/arxiv-2607-28509-refcaptioner.md) — multi-ref grounded captions; CONDITIONAL-GO code — `paper, video-captioning, evaluation`
- [MIND medical fusion (arXiv:2607.28565)](sources/arxiv-2607-28565-mind-medical-fusion.md) — medical peripheral SKIP — `paper, medical, peripheral`
- [Markov micro→macro geometry (arXiv:2607.28578)](sources/arxiv-2607-28578-markov-micro-macro.md) — math peripheral SKIP — `paper, math, peripheral`
- [ROAD 3D shape gen (arXiv:2607.28581)](sources/arxiv-2607-28581-road-3d.md) — discriminative-prior DiT 3D; CONDITIONAL TipDrop — `paper, 3d-generation`
- [CS-RNR safe opponent exploit — routed poker (arXiv:2607.28520)](sources/arxiv-2607-28520-cs-rnr-opponent-exploit-routed.md) — Leduc/Liar's Dice certificate exploit; poker steal — `paper, routed, poker, game-theory`

- [WaiT frequency-aware flow matching (arXiv:2607.28760)](sources/arxiv-2607-28760-wait-frequency-aware-flow.md) — Meta FAIR wavelet wait; WATCH — `paper, t2i, flow-matching`
- [DiffAttack FR evasion — routed (arXiv:2607.28936)](sources/arxiv-2607-28936-diffattack-fr-evasion.md) — LDM adversarial faces → cybersec — `paper, routed, adversarial`
- [scDiffusion SB-CFG (arXiv:2607.29043)](sources/arxiv-2607-29043-scdiffusion-sbcfg.md) — scRNA peripheral SKIP — `paper, biology, peripheral`
- [BWM Boundless World Model (arXiv:2607.29302)](sources/arxiv-2607-29302-bwm-world-model.md) — Wan2.2 robot WM; WATCH TipDrop — `paper, world-model, robotics, wan`
- [ModelEquivBench (arXiv:2607.29431)](sources/arxiv-2607-29431-modelequivbench.md) — LLM opt models SKIP — `paper, llm, peripheral`
- [OSAGEN industrial anomaly (arXiv:2607.29533)](sources/arxiv-2607-29533-osagen-anomaly.md) — industrial SKIP — `paper, industrial, peripheral`
- [MoRoute multimodal video routing (arXiv:2607.29545)](sources/arxiv-2607-29545-moroute.md) — VLM→DiT dynamic routing; WATCH — `paper, video-generation, multimodal`
- [Agentic engineer education (arXiv:2607.29610)](sources/arxiv-2607-29610-agentic-engineer-education.md) — education peripheral SKIP — `paper, education, peripheral`
- [Dysarthric ASR probing (arXiv:2608.01865)](sources/arxiv-2608-01865-dysarthric-asr-probing.md) — medical ASR SKIP — `paper, asr, peripheral`
- [Domain-specific TTS evaluation (arXiv:2608.02235)](sources/arxiv-2608-02235-tts-domain-eval.md) — multi-metric Urdu case; REFERENCE — `paper, tts, evaluation`
- [Creator traffic allocation (arXiv:2608.02293)](sources/arxiv-2608-02293-creator-traffic-allocation.md) — platform nurture vs harvest; TipDrop ops — `paper, persona-ops, monetization`
- [KL entropy-production diffusion (arXiv:2608.02406)](sources/arxiv-2608-02406-kl-entropy-diffusion.md) — theory REFERENCE — `paper, theory, diffusion`
- [EchoCache A2V caching (arXiv:2608.02474)](sources/arxiv-2608-02474-echocache.md) — energy-guided cache; repo 404 WATCH — `paper, caching, audio-driven`
- [Token Radius Attention (arXiv:2608.02504)](sources/arxiv-2608-02504-token-radius-attention.md) — Wan/Hunyuan sparse attn; repo 404 WATCH — `paper, attention, efficiency, wan`
- [AURORA-LM continuous latent LM (arXiv:2608.02602)](sources/arxiv-2608-02602-aurora-lm.md) — language peripheral SKIP — `paper, llm, peripheral`
- [WorldExam world-model bench (arXiv:2608.02603)](sources/arxiv-2608-02603-worldexam.md) — appearance vs reactivity; WATCH — `paper, benchmark, world-model`

- [DAIEN-TTS environment-aware F5 (arXiv:2608.03011)](sources/arxiv-2608-03011-daien-tts.md) — speaker vs env prompts; demo-only WATCH — `paper, tts, f5-tts`
- [GROW flow-matching TTS RL (arXiv:2608.03215)](sources/arxiv-2608-03215-grow-tts-rl.md) — group-relative on-policy; empty repo WATCH — `paper, tts, rl`
- [SPADE sparse attn engine (arXiv:2608.03335)](sources/arxiv-2608-03335-spade.md) — Wan/Hunyuan CUDA engine; CONDITIONAL TipDrop — `paper, attention, wan, cuda`
- [RoboReact humanoid skills (arXiv:2608.03387)](sources/arxiv-2608-03387-roboreact.md) — robotics peripheral SKIP — `paper, robotics, peripheral`
- [GVCCTurbo generative compression (arXiv:2608.03517)](sources/arxiv-2608-03517-gvccturbo.md) — codec peripheral SKIP — `paper, compression, peripheral`
- [MultiCompose multi-concept T2I (arXiv:2608.03708)](sources/arxiv-2608-03708-multicompose.md) — per-subject attribute bind; stub repo WATCH — `paper, t2i, personalization`
- [Omega-S LLM forgetting penalty (arXiv:2608.03887)](sources/arxiv-2608-03887-omega-s.md) — AGPL+patent NO-GO commercial — `paper, llm, agpl`
- [Bimanual Jetson 8GB ACT (arXiv:2608.03938)](sources/arxiv-2608-03938-bimanual-jetson.md) — robotics peripheral SKIP — `paper, robotics, peripheral`

- [Predictive State Retrieval PSR (arXiv:2608.04426)](sources/arxiv-2608-04426-psr-future-state.md) — future-state retrieval; peripheral SKIP — `paper, video-retrieval, peripheral`
- [Galaxy merger tides (arXiv:2608.04528)](sources/arxiv-2608-04528-galaxy-tides.md) — astrophysics SKIP — `paper, astrophysics, peripheral`
- [MobileWAM mobile manipulation (arXiv:2608.04657)](sources/arxiv-2608-04657-mobilewam.md) — robotics WAM SKIP — `paper, robotics, peripheral`
- [EmpaAva 3D-avatar live chatbot (arXiv:2608.04709)](sources/arxiv-2608-04709-empaava.md) — Apache Tri-Agent GS avatar; CONDITIONAL-GO code — `paper, avatar, persona-ops`
- [ReSem-Face identity inpainting (arXiv:2608.04820)](sources/arxiv-2608-04820-resem-face.md) — multi-ref face inpaint under occlusion; WATCH — `paper, t2i, identity`
- [Slang-Q queer slang LLM eval (arXiv:2608.04847)](sources/arxiv-2608-04847-slang-q.md) — NLP peripheral SKIP — `paper, nlp, peripheral`
- [HelloWorld interactive WM characters (arXiv:2608.05070)](sources/arxiv-2608-05070-helloworld.md) — social F-press responses; code soon WATCH — `paper, world-model, interactive`
- [Skill Entropy LLM reasoning (arXiv:2608.05139)](sources/arxiv-2608-05139-skill-entropy.md) — LLM RL peripheral SKIP — `paper, llm, peripheral`

- [AffectDF speech deepfake (arXiv:2608.05507)](sources/arxiv-2608-05507-affectdf-routed.md) — emotional SDD bench; ROUTE cybersec — `paper, deepfake, routed`
- [Adaptive-WAM Wan early-exit planner (arXiv:2608.06008)](sources/arxiv-2608-06008-adaptive-wam.md) — AV world-action SKIP — `paper, robotics, peripheral`
- [Monte Carlo bosonic QD (arXiv:2608.06056)](sources/arxiv-2608-06056-monte-carlo-bosonic.md) — quantum SKIP — `paper, physics, peripheral`
- [VIDP impedance diffusion policy (arXiv:2608.06210)](sources/arxiv-2608-06210-vidp.md) — robotics SKIP — `paper, robotics, peripheral`
- [EmoWorld emotional video (arXiv:2608.06231)](sources/arxiv-2608-06231-emoworld.md) — Wan2.2 affective steering; WATCH — `paper, video, emotion`
- [SG-TULA Langevin (arXiv:2608.06283)](sources/arxiv-2608-06283-sg-tula.md) — sampling theory SKIP — `paper, ml-theory, peripheral`
- [Ultraneuron ultrasound (arXiv:2608.06321)](sources/arxiv-2608-06321-ultraneuron.md) — medical sim SKIP — `paper, medical, peripheral`
- [GeniWorld robot WM (arXiv:2608.06332)](sources/arxiv-2608-06332-geniworld.md) — robotics interactive WM SKIP — `paper, robotics, peripheral`

- [Never Stop Speaking — E2E speech-LLM DoS — routed (arXiv:2608.10405)](sources/arxiv-2608-10405-speech-dos-routed.md) — perturbation DoS suppressing EOS; ROUTE cybersec — `paper, routed, security, speech, dos`
- [ASR-roundtrip eval masks CDRD reading errors (arXiv:2608.10606)](sources/arxiv-2608-10606-asr-roundtrip-tts-eval.md) — Chinese news TTS eval false negatives; WATCH — `paper, tts, eval, voice`
- [NullEdit stealthy image protection — routed (arXiv:2608.10870)](sources/arxiv-2608-10870-nulledit-routed.md) — inference-time VLM-condition redirect; ROUTE cybersec + anti-personalization — `paper, routed, security, image-editing`
- [SafeCA T2V jailbreak defense — routed (arXiv:2608.10933)](sources/arxiv-2608-10933-safeca-routed.md) — cross-attention localization/regulation; ROUTE cybersec + T2V safety — `paper, routed, security, t2v, jailbreak-defense`
- [WSV synthetic-video captioning (arXiv:2608.11013)](sources/arxiv-2608-11013-wsv-video-captioning.md) — zero-shot captioning via T2V latents; WATCH — `paper, video, captioning, eval`
- [Irreversibility in amorphous solids (arXiv:2608.11073)](sources/arxiv-2608-11073-irreversibility-skip.md) — condensed-matter physics SKIP — `paper, physics, peripheral`
- [MLLM-Routed Heterogeneous Ensembles — routed (arXiv:2608.13463)](sources/arxiv-2608-13463-mllm-routed-ensembles-routed.md) — ARMDIL MLLM cross-dataset routing (ResNet/DINO/CLIP); image-gen primary — `paper, routed, image-classification, mllm`
- [TORF mean-preserving forecasting (arXiv:2608.11114)](sources/arxiv-2608-11114-torf-forecasting-skip.md) — probabilistic TS forecasting SKIP — `paper, forecasting, peripheral`
- [VidForensics-M1 video forensics — routed (arXiv:2608.11201)](sources/arxiv-2608-11201-vidforensics-m1-routed.md) — meta-detection RL + temporal grounding; ROUTE cybersec — `paper, routed, security, deepfake, video-forensics`

- [Phoenix TTS (arXiv:2608.11737)](sources/arxiv-2608-11737-phoenix-tts.md) — flow-matching-driven speech tokenization, zero-shot TTS+VC; WATCH (no code) — `paper, tts, voice, flow-matching`
- [MiDashengLM-Gen (arXiv:2608.11804)](sources/arxiv-2608-11804-midashenglm-gen.md) — unified audio-scene gen, LLM + AR flow matching; GO code (Apache-2.0) / WATCH stack (11 GB weights) — `paper, audio, tta, unified`
- [Avatar-Forever (arXiv:2608.12107)](sources/arxiv-2608-12107-avatar-forever.md) — decoupled parallel training for real-time infinite avatars; WATCH (no code) — `paper, avatar, lipsync, video`
- [GeoFlow driving video (arXiv:2608.12203)](sources/arxiv-2608-12203-geoflow-skip.md) — efficient AV video gen via geometry priors; SKIP — `paper, video, peripheral`
- [Globular-cluster stellar stream (arXiv:2608.12254)](sources/arxiv-2608-12254-globular-cluster-skip.md) — extragalactic stellar stream; SKIP — `paper, astronomy, peripheral`
- [CHANG-ES XL NGC 891 (arXiv:2608.12275)](sources/arxiv-2608-12275-chang-es-xl-skip.md) — radio magnetic fields; SKIP — `paper, astrophysics, peripheral`
- [XYZFlow shortcut flows (arXiv:2608.12276)](sources/arxiv-2608-12276-xyzflow.md) — multidimensional shortcut flows for efficient T2I; WATCH (no SPDX) — `paper, t2i, flow-matching, efficiency`
- [Agentic I2V adherence (arXiv:2608.12290)](sources/arxiv-2608-12290-agentic-i2v.md) — agentic prompt+param optimization for black-box I2V; WATCH (no code) — `paper, i2v, agentic`

- [FastThaiG2P (arXiv:2608.12814)](sources/arxiv-2608-12814-fastthaig2p.md) — Thai G2P for TTS pipelines; Apache-2.0 13 MB; CONDITIONAL (Thai persona) — `paper, tts, g2p, thai, voice`
- [VoxAudio vocalized audio (arXiv:2608.12951)](sources/arxiv-2608-12951-voxaudio.md) — speech-in-soundscape T2A via multi-reward AR flow matching; WATCH — `paper, audio, tta, speech, flow-matching`
- [Behavioral reprogramming — routed (arXiv:2608.13069)](sources/arxiv-2608-13069-behavioral-reprogramming-routed.md) — PEFT/DPO persona bounds; ROUTE cybersec — `paper, routed, security, alignment`
- [FlowLOB LOB generation — routed (arXiv:2608.13096)](sources/arxiv-2608-13096-flowlob-routed.md) — flow-matching LOB sim, 10-step; ROUTE guruwatcher research-only — `paper, routed, finance, microstructure`
- [HPSD TI2V self-distillation (arXiv:2608.13205)](sources/arxiv-2608-13205-hpsd.md) — hybrid-policy self-distill; capability internalization; WATCH — `paper, video, ti2v, distillation`
- [Follow the Norm (arXiv:2608.13250)](sources/arxiv-2608-13250-follow-the-norm-skip.md) — normative datasets + LoRA rationale shift; SKIP — `paper, nlp, alignment, peripheral`
- [CMD context-matched distillation (arXiv:2608.13391)](sources/arxiv-2608-13391-context-matched-distillation.md) — causal teacher for few-step AR video; NVIDIA; WATCH — `paper, video, distillation, nvidia`
- [V-RAE video latent spaces (arXiv:2608.13556)](sources/arxiv-2608-13556-v-rae.md) — frozen-VFM video latents + tFVD; WATCH (folded into VideoRAE) — `paper, video, vae, tokenizer`
- [Ente E2EE photos/locker — routed (operator override)](sources/ente-photos-routed.md) — AGPL-3.0 ~721 MB; ROUTE atto — `routed, atto, e2ee, privacy, vault`
- [Indic speech encoders / OOD TTS — routed (arXiv:2608.12536)](sources/arxiv-2608-12536-indic-speech-encoders-routed.md) — frozen encoders × Indic langs; ROUTE cybersec SDD — `paper, routed, speech, deepfake`
- [LLM AV threat analysis — routed (arXiv:2608.13450)](sources/arxiv-2608-13450-av-threat-analysis-routed.md) — attacker-reachable CWE in AVs; ROUTE cybersec — `paper, routed, llm, automotive`
- [Retinal image gen (arXiv:2608.13455)](sources/arxiv-2608-13455-retinal-image-gen-skip.md) — medical foundation-model latents SKIP — `paper, medical, peripheral`
- [Gricean retreat LLMs (arXiv:2608.13484)](sources/arxiv-2608-13484-gricean-retreat-skip.md) — knowledge-boundary hallucination SKIP — `paper, nlp, peripheral`
- [VoiceChat-TTS (arXiv:2608.13831)](sources/arxiv-2608-13831-voicechat-tts.md) — NVIDIA streamable TTS + barge-in; WATCH (NeMo 518 MB, no clone) — `paper, tts, voice, streaming, nvidia`
- [Gameplay VLM narration (arXiv:2608.14016)](sources/arxiv-2608-14016-gameplay-vlm-narration-skip.md) — mosaic VLM + duration TTS; SKIP gen / ROUTE game-dev — `paper, skip, routed, gameplay`
- [ForgeWM (arXiv:2608.14022)](sources/arxiv-2608-14022-forgewm.md) — few-step causal action WM; GO code Apache-2.0 / WATCH stack — `paper, video, world-model, distillation`
- [BiVidGen MLLM-DiT video (arXiv:2608.14043)](sources/arxiv-2608-14043-mllm-dit-video-fusion.md) — EMA tokens + causal AR + explicit cond; WATCH paper-only — `paper, video, mllm, dit`
- [Polar-low SAR / CREST (arXiv:2608.14366)](sources/arxiv-2608-14366-polar-low-sar-skip.md) — remote-sensing WSSS; SKIP — `paper, remote-sensing, peripheral`
- [RA-Bench crisis video (arXiv:2608.14391)](sources/arxiv-2608-14391-ra-bench-crisis-video-routed.md) — 17886 clips / LastMile; ROUTE cybersec — `paper, routed, deepfake, video`
- [CRAFT attention personalization (arXiv:2608.14403)](sources/arxiv-2608-14403-craft-attention-personalization.md) — ReFL LoRA on Klein 9B, no composed targets; WATCH — `paper, persona, lora, flux`
- [Math.NA Lagrangian–Eulerian comment (arXiv:2608.14520)](sources/arxiv-2608-14520-math-na-comment-skip.md) — hyperbolic PDE comment; SKIP — `paper, math, peripheral`
- [ISL expressive TTS (arXiv:2608.15910)](sources/arxiv-2608-15910-isl-expressive-tts.md) — Invert-Classify + iterative pseudo-labels for prominence/emotion; WATCH — `paper, tts, expressive, semi-supervised`
- [AnyTalk 3D speech animation (arXiv:2608.16143)](sources/arxiv-2608-16143-anytalk.md) — video-diffusion CsF + blendshape uplift; WATCH HIGH lipsync — `paper, lipsync, 3d, blendshape`
- [TransAnyText e-commerce image text (arXiv:2608.16284)](sources/arxiv-2608-16284-transanytext-routed.md) — HTML-patch VLM+inpaint; SKIP gen / ROUTE SEO — `paper, skip, routed, e-commerce`
- [Energy-oracle recovery (arXiv:2608.16473)](sources/arxiv-2608-16473-energy-oracle-skip.md) — neural PDE checkpoint selection; SKIP — `paper, skip, scientific-ml`
- [MLLM mid-generation T2V correction (arXiv:2608.16513)](sources/arxiv-2608-16513-mllm-semantic-correction-t2v.md) — training-free supervisor + latent intervention; WATCH — `paper, video, mllm, training-free`
- [SQuad attention distillation (arXiv:2608.16585)](sources/arxiv-2608-16585-squad-attention-distillation.md) — Wan 2.2 5B O(n√n) + 6 NFE; WATCH HIGH efficiency — `paper, video, wan, attention, distillation`
- [Chemotaxis dead cores (arXiv:2608.16703)](sources/arxiv-2608-16703-chemotaxis-dead-cores-skip.md) — math.AP degenerate diffusion; SKIP — `paper, skip, math`
- [PersonaShot multi-shot bench (arXiv:2608.16717)](sources/arxiv-2608-16717-personashot.md) — ~1000 segments / 16 metrics; WATCH HIGH persona-video — `paper, benchmark, video, persona`
- [FireRedTTS3 (arXiv:2608.17492)](sources/arxiv-2608-17492-fireredtts3.md) — Xiaohongshu continuous AR TTS + Instruct edit; Apache-2.0 code cloned, weights not fetched — `paper, tts, voice, speech-editing`
- [MDD magnitude-direction decoupling (arXiv:2608.17695)](sources/arxiv-2608-17695-magnitude-direction-decoupling.md) — FM video: cheap magnitude + cached direction; WATCH — `paper, video, flow-matching, acceleration`
- [DynaForcing (arXiv:2608.17707)](sources/arxiv-2608-17707-dynaforcing.md) — Self-Forcing viseme freeze fix; 45.2 FPS streaming avatar; WATCH HIGH — `paper, lipsync, avatar, streaming`
- [LinCa feature cache (arXiv:2608.17973)](sources/arxiv-2608-17973-linca.md) — invertible decompose-predict-reconstruct; GH README-only; WATCH — `paper, caching, flux, qwen-image`
- [OYS tuned sampling (arXiv:2608.18040)](sources/arxiv-2608-18040-oys-tuned-sampling.md) — Bayesian timestep schedules vs Align Your Steps; WATCH — `paper, sampling, diffusion`
- [EditBridge UHR editing (arXiv:2608.18063)](sources/arxiv-2608-18063-editbridge.md) — LR-edit→HR diffusion bridge; project page only — `paper, image-editing, qwen`
- [Capability-centric T2I data (arXiv:2608.18076)](sources/arxiv-2608-18076-capability-centric-image-data.md) — three engines + curriculum; WATCH data-ops — `paper, dataset, curriculum, t2i`
- [Hydra-0 robot world model (arXiv:2608.18077)](sources/arxiv-2608-18077-hydra-0-routed.md) — action flow as pixel motion; SKIP gen / ROUTE game-dev — `paper, skip, routed, robotics`
- [PerFact 3D brain MRI reports (arXiv:2608.17926)](sources/arxiv-2608-17926-perfact-mri-skip.md) — perception-derived fact prompting; SKIP medical — `paper, skip, medical`
- [SparsePR (arXiv:2608.18484)](sources/arxiv-2608-18484-sparsepr.md) — training-free sparse attn (partition + residual); Apache-2.0 code cloned — `paper, video, sparse-attention, watch`
- [VA-Judger (arXiv:2608.18607)](sources/arxiv-2608-18607-va-judger.md) — first joint AV reward model; LTX-2 RL; no SPDX clone — `paper, audio-video, reward-model, watch`
- [X2Streaming-TTS (arXiv:2608.18661)](sources/arxiv-2608-18661-x2streaming-tts.md) — true token-level causal TTS; repo 404 — `paper, tts, streaming, watch`
- [Aslema NADI 2026 Derja SLU (arXiv:2608.18689)](sources/arxiv-2608-18689-aslema-nadi-skip.md) — Tunisian dialect SLU shared-task; SKIP NLP — `paper, skip, nlp`
- [CamWorldQA (arXiv:2608.18710)](sources/arxiv-2608-18710-camworldqa.md) — camera-controlled world video MOS bench; WATCH — `paper, benchmark, world-model, camera-control`
- [EfficientSync (arXiv:2608.18832)](sources/arxiv-2608-18832-efficientsync.md) — deformation reference-texture lipsync; 166 FPS; project page only — `paper, lipsync, real-time, watch`
- [LT-Mem scene memory (arXiv:2608.19059)](sources/arxiv-2608-19059-lt-mem-skip.md) — volatility-aware Tri-Memory for robot scene understanding; SKIP robotics — `paper, skip, robotics, memory`
- [JANUS materials sampler (arXiv:2608.19116)](sources/arxiv-2608-19116-janus-materials-skip.md) — disordered-materials neural sampler; SKIP sci-ML; not Janus-Pro — `paper, skip, scientific-ml, materials`
- [MDTIM time-series imputation (arXiv:2608.19119)](sources/arxiv-2608-19119-mdtim-time-series-skip.md) — masked-diffusion tabular imputation; SKIP sci-ML — `paper, skip, time-series, diffusion`
- [Localized Fourier inverse source (arXiv:2608.19193)](sources/arxiv-2608-19193-fourier-inverse-source-skip.md) — piecewise-smooth Poisson source reconstruction; SKIP math — `paper, skip, math, inverse-problems`
- [Stream4D (arXiv:2608.19556)](sources/arxiv-2608-19556-stream4d.md) — 4D-consistency reward for streaming AR video; project page only — `paper, video, streaming, watch`
- [VGI-BENCH (arXiv:2608.19583)](sources/arxiv-2608-19583-vgi-bench.md) — visual intelligence in video generators; Seedance 2.0 51%; not Seldon VGIBench — `paper, benchmark, video, watch`
- [Safety overrides vision (arXiv:2608.18628)](sources/arxiv-2608-18628-safety-overrides-vision.md) — k244 VLM abstention ≠ non-perception; REFERENCE — `paper, vlm, safety, k244`
- [AV orchestration CARLA (arXiv:2608.20129)](sources/arxiv-2608-20129-av-orchestration-skip.md) — LLM+PPO+PID driving; SKIP — `paper, skip, driving`
- [ContractScrub (arXiv:2608.20204)](sources/arxiv-2608-20204-contractscrub-skip.md) — legal contract-review bench; SKIP; CC-BY-NC-SA — `paper, skip, legal`
- [Unwarping the Lens (arXiv:2608.20212)](sources/arxiv-2608-20212-unwarping-lens.md) — physics-grounded video glasses removal (JFSnet); no public code — `paper, video, glasses-removal, watch`
- [Phantom Gains (arXiv:2608.20290)](sources/arxiv-2608-20290-phantom-gains-routed.md) — self-improvement audit vs measured null; ROUTE CCC; Apache-2.0 not cloned here — `paper, skip, routed, eval`
- [Hydrodynamic frames (arXiv:2608.20324)](sources/arxiv-2608-20324-hydrodynamic-frames-skip.md) — relativistic fluid transport; SKIP physics — `paper, skip, physics`
- [ConceptGuard (arXiv:2608.20338)](sources/arxiv-2608-20338-conceptguard-skip.md) — dual-use LLM unlearning; SKIP — `paper, skip, llm, unlearning`
- [AESR identity-preserving T2V (arXiv:2608.20749)](sources/arxiv-2608-20749-aesr.md) — agentic prompt + VLM semantic repair; Seedance2 APIs; no SPDX — `paper, video, identity, watch`
- [MotionPhys (arXiv:2608.20770)](sources/arxiv-2608-20770-motionphys-routed.md) — optical-flow physics detector; ROUTE cybersec — `paper, skip, routed, deepfake-detection`
- [Lotka–Volterra bistable fronts (arXiv:2608.20795)](sources/arxiv-2608-20795-lotka-volterra-skip.md) — PDE wave-speed criterion; SKIP math — `paper, skip, math`
- [FreqDiff TKG spectral diffusion (arXiv:2608.20804)](sources/arxiv-2608-20804-tkg-spectral-diffusion-skip.md) — temporal KG extrapolation; SKIP — `paper, skip, knowledge-graph`
- [TTS dialogue lessons (arXiv:2608.20822)](sources/arxiv-2608-20822-tts-dialogue-lessons-skip.md) — learner × TTS format; SKIP pedagogy — `paper, skip, education, tts`
- [InfinityEdit (arXiv:2608.20910)](sources/arxiv-2608-20910-infinityedit.md) — streaming unbounded video-edit adapter; Apache-2.0 code cloned — `paper, video, editing, streaming, watch`
- [BERTopic topic competition (arXiv:2608.20996)](sources/arxiv-2608-20996-bertopic-topic-competition-skip.md) — Weibo + NetLogo; SKIP social science — `paper, skip, social-science`
- [LLM psychotherapy moves (arXiv:2608.21325)](sources/arxiv-2608-21325-llm-psychotherapy-skip.md) — Sword Health move ontology; SKIP clinical — `paper, skip, clinical`
- [Triplet2Track (arXiv:2608.22800)](sources/arxiv-2608-22800-triplet2track-skip.md) — robot manipulation VLA; SKIP robotics — `paper, skip, robotics`
- [Multi-hop RAG ASR (arXiv:2608.22872)](sources/arxiv-2608-22872-asr-rag-skip.md) — richer RAG amplifies ASR errors; SKIP NLP — `paper, skip, nlp, asr`
- [JoyAI-Echo-1.5 (arXiv:2608.23383)](sources/arxiv-2608-23383-joyai-echo-15.md) — long-horizon AV + 6-DoF world variant; LTX-2 Community License not cloned — `paper, video, audio-visual, watch`
- [Next-scale face NVS (arXiv:2608.23410)](sources/arxiv-2608-23410-next-scale-face-nvs.md) — Meta/EPFL multi-view face transformers; no code — `paper, face, novel-view, watch`
- [ChebBooster (arXiv:2608.23429)](sources/arxiv-2608-23429-chebbooster.md) — training-free Chebyshev DiT skip; MIT cloned — `paper, dit, acceleration, mit, watch`
- [OAR radiotherapy QA (arXiv:2608.23432)](sources/arxiv-2608-23432-oar-radiotherapy-skip.md) — organ-at-risk segmentation QA; SKIP medical — `paper, skip, medical`
- [GeoWAM (arXiv:2608.23486)](sources/arxiv-2608-23486-geowam-skip.md) — Uber AV geometry world-action; SKIP driving — `paper, skip, driving`
- [FixAnything (arXiv:2608.23549)](sources/arxiv-2608-23549-fixanything.md) — 3D-consistent render refine via video priors; project page only — `paper, video, 3dgs, watch`
- [EmoSay (arXiv:2608.26566)](sources/arxiv-2608-26566-emosay.md) — emotional TTS for XR affective communication; WATCH — `paper, tts, expressive, watch`
- [RASA (arXiv:2608.28219)](sources/arxiv-2608-28219-rasa.md) — cross-identity character animation; Apache-2.0 cloned — `paper, video, animation, watch`
- [VATIX scaling (arXiv:2608.28404)](sources/arxiv-2608-28404-vatix.md) — video diffusion scaling laws; WATCH — `paper, video, scaling-law, watch`
- [LayerRecall (arXiv:2608.28460)](sources/arxiv-2608-28460-layerrecall.md) — long-horizon video memory router; WATCH HIGH — `paper, video, memory, watch`
- [GeoNeXt (arXiv:2608.28549)](sources/arxiv-2608-28549-geonext.md) — video gen as geometry learner; WATCH — `paper, video, geometry, watch`
- [NoisEasier (arXiv:2608.30194)](sources/arxiv-2608-30194-noiseasier.md) — T2V test-time noise optimization; WATCH HIGH — `paper, video, t2v, watch`
- [LCAR acoustic reranking (arXiv:2608.30776)](sources/arxiv-2608-30776-lcar-acoustic-reranking.md) — ASR hallucination mitigation; WATCH — `paper, asr, watch`
- [CAER (arXiv:2608.30897)](sources/arxiv-2608-30897-caer.md) — causal world-model reweighting; WATCH HIGH — `paper, world-model, watch`
- [Identity LCD face (arXiv:2608.31053)](sources/arxiv-2608-31053-identity-lcd-face.md) — identity LCD face synthesis; MIT cloned — `paper, face, identity, watch`
- [DreamX-Creator (arXiv:2608.31106)](sources/arxiv-2608-31106-dreamx-creator.md) — native 2K audio-video; Apache-2.0 stub cloned — `paper, video, audio, watch`
- [RIFT AI video detection (arXiv:2609.00742)](sources/arxiv-2609-00742-rift.md) — cross-scale coupling mismatch; Apache clone — `paper, video, detection, watch`
- [Ready to Speak (arXiv:2609.01246)](sources/arxiv-2609-01246-ready-to-speak.md) — TTS-friendly LLM alignment — `paper, tts, watch`
- [MeRoPE (arXiv:2609.01252)](sources/arxiv-2609-01252-merope.md) — metric RoPE camera video — `paper, video, camera, watch`
- [Gaussian Core LoRA (arXiv:2609.01433)](sources/arxiv-2609-01433-gaussian-core-lora.md) — concept erasure LoRA — `paper, lora, unlearning, watch`
- [CameraEditor (arXiv:2609.01479)](sources/arxiv-2609-01479-cameraeditor.md) — camera image editing via video prior — `paper, editing, watch`
- [Offline DDO SKIP (arXiv:2609.01493)](sources/arxiv-2609-01493-offline-ddo-skip.md) — optimization theory — `paper, skip`
- [SDARE-Bench SKIP (arXiv:2609.01548)](sources/arxiv-2609-01548-sdare-bench-skip.md) — mental-health NLP bench — `paper, skip`
- [H3-World (arXiv:2609.01560)](sources/arxiv-2609-01560-h3-world.md) — language to world control — `paper, world-model, watch`
- [Direction-Following TTS (arXiv:2609.02623)](sources/arxiv-2609-02623-direction-following-tts.md) — voice-impression-guided pseudo-triplet TTS; INTERSPEECH 2026 — `paper, tts, voice, watch`
- [VoxReason (arXiv:2609.03203)](sources/arxiv-2609-03203-voxreason.md) — listener-free evaluation of source-grounded speech reasoning; NOASSERTION no clone — `paper, tts, benchmark, watch`
- [Perovskite thermal history SKIP (arXiv:2609.03211)](sources/arxiv-2609-03211-perovskite-skip.md) — optoelectronics — `paper, skip, physics`
- [Thai TTS from synthetic speech (arXiv:2609.03502)](sources/arxiv-2609-03502-thai-tts-synthetic.md) — fixed-voice Thai TTS data recipe — `paper, tts, thai, watch`
- [Electron spin coherence SKIP (arXiv:2609.03989)](sources/arxiv-2609-03989-electron-spin-skip.md) — condensed-matter physics — `paper, skip, physics`
- [DSAQuant (arXiv:2609.04031)](sources/arxiv-2609-04031-dsaquant.md) — denoising-stage-aligned QAT; Apache-2.0 code cloned — `paper, quantization, video, watch`
- [BooM-VVT (arXiv:2609.04120)](sources/arxiv-2609-04120-boom-vvt.md) — mask-free video virtual try-on; ACM MM 2026 — `paper, video, virtual-try-on, watch`
- [Epistemic warrant (arXiv:2609.04127)](sources/arxiv-2609-04127-epistemic-warrant-routed.md) — ROUTE CCC — `paper, routed`
- [Persistent identity preservation (arXiv:2609.04151)](sources/arxiv-2609-04151-persistent-identity-preservation.md) — identity-preservation benchmark; WATCH HIGH — `paper, identity, benchmark, watch`
- [VLM dense captioning SKIP (arXiv:2609.04183)](sources/arxiv-2609-04183-vlm-dense-captioning-skip.md) — understanding, not generation — `paper, skip`
- [Principia (arXiv:2609.04200)](sources/arxiv-2609-04200-principia.md) — relational physics tests for video models; pages only — `paper, benchmark, world-model, watch`
- [Brain2Speech-Net SKIP (arXiv:2609.04455)](sources/arxiv-2609-04455-brain2speech-skip.md) — medical BCI speech — `paper, skip, medical`
- [ReaDiT guidance (arXiv:2609.04649)](sources/arxiv-2609-04649-readit-guidance.md) — guidance control for image and video gen — `paper, guidance, diffusion, watch`
- [PRISM-Bench (arXiv:2609.04867)](sources/arxiv-2609-04867-prism-bench.md) — audio-centric T2AV diagnostic bench — `paper, benchmark, audio, watch`
- [TourPhysics (arXiv:2609.04911)](sources/arxiv-2609-04911-tourphysics.md) — physics for world models — `paper, video, world-model, watch`
- [Fisher information SKIP (arXiv:2609.05021)](sources/arxiv-2609-05021-fisher-information-skip.md) — kinematic framework — `paper, skip`
- [WeAgent-MMGenEdit (arXiv:2609.05171)](sources/arxiv-2609-05171-weagent-mmgenedit.md) — multimodal harness + WeBench; FILE/WATCH, no clone — `paper, benchmark, editing, watch`
- [Bulk/surface stopping diffusion SKIP (arXiv:2609.05247)](sources/arxiv-2609-05247-bulk-surface-diffusion-skip.md) — statistical mechanics — `paper, skip, physics`
- [LLMs for HVAC SKIP (arXiv:2609.05314)](sources/arxiv-2609-05314-hvac-skip.md) — building operations — `paper, skip`
- [Quantum circuits SKIP (arXiv:2609.05327)](sources/arxiv-2609-05327-quantum-circuits-skip.md) — algorithm design — `paper, skip`
- [Porous media SKIP (arXiv:2609.05354)](sources/arxiv-2609-05354-porous-media-skip.md) — thermodynamics — `paper, skip, physics`
- [Distill globally, adapt locally (arXiv:2609.05363)](sources/arxiv-2609-05363-distill-globally-routed.md) — ROUTE CCC — `paper, routed`
- [TBDub (arXiv:2609.06144)](sources/arxiv-2609-06144-tbdub.md) — production visual dubbing; Apache-2.0 clone DONE — `paper, lipsync, dubbing, watch`
- [KABURI-TTS (arXiv:2609.07200)](sources/arxiv-2609-07200-kaburi-tts.md) — phoneme-keyed activity-conditioned bilingual TTS; Apache-2.0 clone DONE — `paper, tts, voice, watch`
- [Instruction supervision (arXiv:2609.08204)](sources/arxiv-2609-08204-instruction-supervision-routed.md) — ROUTE CCC — `paper, routed`
- [Temporal state transport (arXiv:2609.08505)](sources/arxiv-2609-08505-temporal-state-transport.md) — video diffusion temporal transport — `paper, video, diffusion, watch`
- [KAIROS video-language dataset (arXiv:2609.08755)](sources/arxiv-2609-08755-kairos-video-language-dataset.md) — fine-grained dataset; name collides with Kairos world model — `paper, dataset, video, watch`
- [ActReview (arXiv:2609.09076)](sources/arxiv-2609-09076-actreview-routed.md) — ROUTE CCC — `paper, routed`
- [Everything in moderation (arXiv:2609.09081)](sources/arxiv-2609-09081-everything-in-moderation-routed.md) — ROUTE CCC — `paper, routed`
- [Mask Forcing (arXiv:2609.09123)](sources/arxiv-2609-09123-mask-forcing.md) — autoregressive video diffusion — `paper, video, diffusion, watch`
- [VidHalLoc (arXiv:2609.09895)](sources/arxiv-2609-09895-vidhalloc.md) — video hallucination localisation; detector peak 34.63% — `paper, video, benchmark, watch`
- [Deterministic prompting TTS (arXiv:2609.10022)](sources/arxiv-2609-10022-deterministic-prompting-tts.md) — speaker-stable low-resource Greek TTS — `paper, tts, voice, watch`
- [Audio deepfake localisation (arXiv:2609.10051)](sources/arxiv-2609-10051-audio-deepfake-localisation-routed.md) — ROUTE cybersec, detection-eval only — `paper, routed, cybersec`
- [Seeing the Voice (arXiv:2609.10199)](sources/arxiv-2609-10199-seeing-the-voice.md) — Deaf-centric participatory TTS design; ASSETS 2026 — `paper, tts, accessibility, watch`
- [Layer-selective unlearning (arXiv:2609.10439)](sources/arxiv-2609-10439-fomul-unlearning-routed.md) — ROUTE CCC — `paper, routed`
- [Brain nanoimaging SKIP (arXiv:2609.10456)](sources/arxiv-2609-10456-brain-nanoimaging-skip.md) — medical imaging — `paper, skip, medical`
- [Tadpole galaxies SKIP (arXiv:2609.10532)](sources/arxiv-2609-10532-tadpole-galaxies-skip.md) — astrophysics — `paper, skip, physics`
- [Subject-aware attention video (arXiv:2609.11507)](sources/arxiv-2609-11507-subject-aware-attention-video.md) — multi-subject video; WATCH HIGH — `paper, video, identity, watch`
- [Vidu S2 (arXiv:2609.11638)](sources/arxiv-2609-11638-vidu-s2.md) — real-time interactive video; closed product — `paper, video, product, watch`
- [LoaDiff SKIP (arXiv:2609.11639)](sources/arxiv-2609-11639-loadiff-electricity-skip.md) — electricity load generation, not image gen — `paper, skip`
- [Levy SDEs SKIP (arXiv:2609.11657)](sources/arxiv-2609-11657-levy-sdes-skip.md) — probability asymptotics — `paper, skip, math`
- [Eloquence MLC-SLM (arXiv:2609.11724)](sources/arxiv-2609-11724-eloquence-mlc-slm.md) — speech MCQA submission — `paper, speech, benchmark, watch`
- [NCDE acoustic modelling (arXiv:2609.11725)](sources/arxiv-2609-11725-ncde-acoustic-tts.md) — neural controlled differential equations; SLT 2026 — `paper, tts, acoustic, watch`
- [Speech deepfake attacks (arXiv:2609.11763)](sources/arxiv-2609-11763-speech-deepfake-attacks-routed.md) — ROUTE cybersec, detection-eval only — `paper, routed, cybersec`
- [MindTopo (arXiv:2609.11900)](sources/arxiv-2609-11900-mindtopo-routed.md) — ROUTE CCC — `paper, routed`
- [Physical parameters SKIP (arXiv:2609.16579)](sources/arxiv-2609-16579-physical-parameters-skip.md) — sci-ML spline merging — `paper, skip, physics`
- [ToMAS ToM benchmark (arXiv:2609.16986)](sources/arxiv-2609-16986-tomas-routed.md) — ROUTE CCC — `paper, routed`
- [GeoLAM (arXiv:2609.17099)](sources/arxiv-2609-17099-geolam.md) — geometry-grounded latent actions — `paper, video, world-model, watch`
- [MyoFlow SKIP (arXiv:2609.17194)](sources/arxiv-2609-17194-myoflow-skip.md) — HD-sEMG prosthetics — `paper, skip, medical`
- [Self-distilled pronunciation TTS (arXiv:2609.17234)](sources/arxiv-2609-17234-self-distilled-pronunciation-tts.md) — accent/pronunciation control — `paper, tts, watch`
- [SlotDiT (arXiv:2609.17414)](sources/arxiv-2609-17414-slotdit.md) — object-centric DiT video; BMVC 2026 — `paper, video, dit, watch`
- [LACE codec (arXiv:2609.17509)](sources/arxiv-2609-17509-lace-codec.md) — dynamic frame-rate speech codec — `paper, audio, codec, watch`
- [PhysStream (arXiv:2609.17521)](sources/arxiv-2609-17521-physstream.md)
- [Taming long-form TTS / LACI (arXiv:2609.16989)](sources/arxiv-2609-16989-taming-long-form-tts.md) — LACI instability repair for multi-minute TTS — `paper, tts, watch`
- [Galaxy nebular density SKIP (arXiv:2609.18000)](sources/arxiv-2609-18000-galaxy-nebular-skip.md) — astrophysics — `paper, skip`
- [Gender stereotyping T2I (arXiv:2609.18007)](sources/arxiv-2609-18007-gender-stereotyping-t2i.md) — SD 1.5–SD3 fairness eval — `paper, fairness, watch`
- [MiniMax-H3 Reason eval (arXiv:2609.18323)](sources/arxiv-2609-18323-minimax-h3-reason.md) — omni-modal physical reasoning bench — `paper, benchmark, watch`
- [MSR multi-subject video (arXiv:2609.18393)](sources/arxiv-2609-18393-msr-video.md) — slot-aware LTX conditioning; WATCH HIGH — `paper, video, identity, watch`
- [Spatially adaptive noise injection (arXiv:2609.18466)](sources/arxiv-2609-18466-spatially-adaptive-noise-injection.md) — diffusion sampling technique — `paper, diffusion, watch`
- [Sound of Contact (arXiv:2609.19137)](sources/arxiv-2609-19137-sound-of-contact.md) — force-aware A/V manipulation — `paper, video, audio, watch`
- [Zeroth-order preference alignment (arXiv:2609.19144)](sources/arxiv-2609-19144-zeroth-order-preference-routed.md) — ROUTE CCC — `paper, routed`
- [SAFARI automotive HARA (arXiv:2609.20584)](sources/arxiv-2609-20584-safari-routed.md)
- [Live-ProsodyJudge (arXiv:2609.20124)](sources/arxiv-2609-20124-live-prosody-judge.md) — live streaming TTS prosody eval — `paper, tts, watch`
- [MTVA-Bench (arXiv:2609.20152)](sources/arxiv-2609-20152-mtva-bench.md) — cascaded voice-agent LLM eval — `paper, benchmark, watch`
- [V2-STRep (arXiv:2609.20582)](sources/arxiv-2609-20582-v2-strep-routed.md) — ROUTE game-dev — `paper, routed`
- [SmellDiffusion SKIP (arXiv:2609.20624)](sources/arxiv-2609-20624-smelldiffusion-skip.md) — robotics olfactory — `paper, skip`
- [Generative Refinement Network (arXiv:2609.20633)](sources/arxiv-2609-20633-generative-refinement-network.md) — training-free prompt-to-prompt editing; WATCH HIGH — `paper, editing, watch`
- [Martingale heat SKIP (arXiv:2609.20681)](sources/arxiv-2609-20681-martingale-heat-skip.md) — statistical physics — `paper, skip`
- [MoWAM (arXiv:2609.20709)](sources/arxiv-2609-20709-mowam.md) — efficient world action models; WATCH HIGH — `paper, world-model, watch`
- [Video DeltaNet (arXiv:2609.20744)](sources/arxiv-2609-20744-video-deltanet.md)
- [Dictionary G2P (arXiv:2609.19805)](sources/arxiv-2609-19805-dictionary-g2p-tts.md) — unsegmented-language G2P — `paper, tts, watch`
- [HerHealthEval SKIP (arXiv:2609.20684)](sources/arxiv-2609-20684-herhealtheval-skip.md) — medical NLP — `paper, skip`
- [Listen Before You Speak (arXiv:2609.21683)](sources/arxiv-2609-21683-listen-before-you-speak.md) — conversational TTS — `paper, voice, watch`
- [GenTraceBench (arXiv:2609.21738)](sources/arxiv-2609-21738-gentracebench-routed.md) — ROUTE cybersec — `paper, routed`
- [ExpBoN (arXiv:2609.21899)](sources/arxiv-2609-21899-expbon-routed.md) — ROUTE CCC — `paper, routed`
- [Nemotron VoiceChat (arXiv:2609.21967)](sources/arxiv-2609-21967-nemotron-voicechat.md) — full-duplex S2S; WATCH HIGH — `paper, voice, watch`
- [Available Guardrails (arXiv:2609.22048)](sources/arxiv-2609-22048-available-guardrails-routed.md) — ROUTE CCC — `paper, routed`
- [NGC 55 stream SKIP (arXiv:2609.22071)](sources/arxiv-2609-22071-ngc55-stream-skip.md) — astrophysics — `paper, skip`
- [Structure Before Sampling TTS (arXiv:2609.24275)](sources/arxiv-2609-24275-structure-before-sampling-tts.md) — data-efficient TTS — `paper, tts, watch`
- [Morpho-VITS (arXiv:2609.24310)](sources/arxiv-2609-24310-morpho-vits.md) — tonal Bantu TTS — `paper, tts, watch`
- [Planar diffusion SKIP (arXiv:2609.24427)](sources/arxiv-2609-24427-planar-diffusion-skip.md) — math — `paper, skip`
- [Corrective Forcing (arXiv:2609.24651)](sources/arxiv-2609-24651-corrective-forcing.md) — speech enhancement diffusion — `paper, voice, watch`
- [GraphSVR SKIP (arXiv:2609.24732)](sources/arxiv-2609-24732-graphsvr-skip.md) — medical MRI — `paper, skip`
- [Generative Tutorial (arXiv:2609.24955)](sources/arxiv-2609-24955-generative-tutorial.md) — contextualized visual instructions — `paper, video, watch`
- [WorldCrafter (arXiv:2609.24984)](sources/arxiv-2609-24984-worldcrafter.md) — video world model; WATCH HIGH — `paper, video, watch`
- [VideoGen-Agent (arXiv:2609.24997)](sources/arxiv-2609-24997-videogen-agent.md) — video gen agents; WATCH HIGH — `paper, video, watch`
- [Trust-aware TTS (arXiv:2609.25951)](sources/arxiv-2609-25951-trust-aware-tts.md) — low-resource TTS — `paper, tts, watch`
- [VideoX-Qwen (arXiv:2609.26015)](sources/arxiv-2609-26015-videox-qwen.md) — instruction video editing; WATCH HIGH — `paper, video, watch`
- [QuantWM (arXiv:2609.26425)](sources/arxiv-2609-26425-quantwm.md) — 2-bit KV cache for video/world models — `paper, quantization, watch`
- [Code Plans Diffusion Renders (arXiv:2609.26458)](sources/arxiv-2609-26458-code-plans-diffusion-renders.md) — open-ended world modeling; WATCH HIGH — `paper, world-model, watch`
- [Not Quite My Tempo (arXiv:2609.26486)](sources/arxiv-2609-26486-not-quite-my-tempo.md) — lip-sync dubbing TTS; WATCH HIGH — `paper, lipsync, watch`
- [Crystal structure SKIP (arXiv:2609.26502)](sources/arxiv-2609-26502-crystal-structure-skip.md) — materials — `paper, skip`
- [Battery charging SKIP (arXiv:2609.26524)](sources/arxiv-2609-26524-battery-charging-skip.md) — chemistry — `paper, skip`
- [Medical privacy audit (arXiv:2609.26623)](sources/arxiv-2609-26623-medical-privacy-audit-routed.md) — ROUTE cybersec — `paper, routed`
- [Speaker unlearning ZS-TTS (arXiv:2609.27399)](sources/arxiv-2609-27399-forget-who-you-forgot-speaker-unlearning.md) — opt-out unlearning — `paper, voice, watch`
- [EmphTTS (arXiv:2609.27599)](sources/arxiv-2609-27599-emphtts.md) — emphasis-control RL TTS — `paper, tts, watch`
- [Neuromodulation SKIP (arXiv:2609.27729)](sources/arxiv-2609-27729-neuromodulation-skip.md) — medical fMRI — `paper, skip`
- [Whisper encoder prune (arXiv:2609.27980)](sources/arxiv-2609-27980-whisper-encoder-prune.md) — ASR speed; WATCH-thin — `paper, asr, watch`
- [MotionSpec (arXiv:2609.28095)](sources/arxiv-2609-28095-motionspec.md) — motion-consistent T2V — `paper, video, watch`
- [Robot denoising SKIP (arXiv:2609.28339)](sources/arxiv-2609-28339-robot-denoising-skip.md) — robotics DiT — `paper, skip`
- [PointCast (arXiv:2609.28393)](sources/arxiv-2609-28393-pointcast.md) — manipulation world model; WATCH-thin — `paper, world-model, watch`
- [AR video memory (arXiv:2609.28466)](sources/arxiv-2609-28466-past-frames-ar-video-memory.md) — AR memory; WATCH HIGH — `paper, video, watch`
- [ViRDM (arXiv:2609.28923)](sources/arxiv-2609-28923-virdm.md) — few-step causal video — `paper, video, watch`
- [LLM graders (arXiv:2609.29333)](sources/arxiv-2609-29333-llm-graders-routed.md) — ROUTE CCC — `paper, routed`
- [Polymer BSW SKIP (arXiv:2609.29720)](sources/arxiv-2609-29720-polymer-bsw-skip.md) — materials — `paper, skip`
- [Looped flow-matching TTS (arXiv:2609.29768)](sources/arxiv-2609-29768-looped-flow-matching-tts.md) — recurrence in TTS — `paper, tts, watch`
- [AV-GRPO (arXiv:2609.29816)](sources/arxiv-2609-29816-av-grpo.md) — joint AV RL — `paper, audio, video, watch`
- [EditVoice (arXiv:2609.29889)](sources/arxiv-2609-29889-editvoice.md) — variable-length NAR ZS-TTS — `paper, voice, watch`
- [Augur SKIP (arXiv:2609.29952)](sources/arxiv-2609-29952-augur-skip.md) — product sim — `paper, skip`
- [WanPE (arXiv:2609.30221)](sources/arxiv-2609-30221-wanpe.md) — cinematic prompt enhancement — `paper, video, watch`
- [ComplexSync (arXiv:2609.29225)](sources/arxiv-2609-29225-complexsync.md) — real-time diffusion lipsync — `paper, lipsync, watch`
- [CacheReforge (arXiv:2609.30884)](sources/arxiv-2609-30884-cachereforge.md) — KV stale-cache recovery — `paper, watch`
- [DyMD (arXiv:2609.31349)](sources/arxiv-2609-31349-dymd.md) — interaction-preserving video WM distill — `paper, watch`
- [TemplateCraft (arXiv:2609.31451)](sources/arxiv-2609-31451-templatecraft.md) — agentic visual templates — `paper, watch`
- [Heterogeneous attention video (arXiv:2609.31050)](sources/arxiv-2609-31050-heterogeneous-attention-video.md) — efficient video diffusion — `paper, watch`
- [TTS detection evidence ROUTE (arXiv:2609.30983)](sources/arxiv-2609-30983-tts-detection-evidence-routed.md) — `paper, routed`
- [Image origin limits ROUTE (arXiv:2609.30997)](sources/arxiv-2609-30997-minimax-image-origin-routed.md) — `paper, routed`
- [EHR IR benchmark SKIP (arXiv:2609.30205)](sources/arxiv-2609-30205-ehr-ir-benchmark-skip.md) — medical — `paper, skip`
- [Instrumental monitor evasion (arXiv:2609.30217)](sources/arxiv-2609-30217-instrumental-monitor-evasion-routed.md) — ROUTE cybersec — `paper, routed`
- [SemMSA SKIP (arXiv:2609.30238)](sources/arxiv-2609-30238-semmsa-skip.md) — sentiment MSA — `paper, skip`
- [Activation steering TTS rate (arXiv:2609.33810)](sources/arxiv-2609-33810-activation-steering-tts-rate.md) — speaking-rate control — `paper, tts, watch`
- [Harmonizing spectral flow TTS (arXiv:2609.34431)](sources/arxiv-2609-34431-harmonizing-spectral-flow-tts.md) — flow-matching TTS — `paper, tts, watch`
- [SEmoEdit (arXiv:2609.34648)](sources/arxiv-2609-34648-semoedit.md) — speech flow editability — `paper, voice, watch`
- [PRM discrete diffusion ROUTE (arXiv:2609.35472)](sources/arxiv-2609-35472-prm-discrete-diffusion-routed.md) — CCC harness — `paper, routed`
- [DynaTokens (arXiv:2609.35704)](sources/arxiv-2609-35704-dynatokens.md) — camera video test-time — `paper, video, watch`
- [RefGAP visual editing (arXiv:2609.35708)](sources/arxiv-2609-35708-refgap-visual-editing.md) — reference attention — `paper, watch`
- [FlowAct-R2 (arXiv:2609.35728)](sources/arxiv-2609-35728-flowact-r2.md) — streaming talking avatar — `paper, lipsync, watch`
- [GeoVerse (arXiv:2609.35734)](sources/arxiv-2609-35734-geoverse.md) — geometric latent NVS — `paper, video, watch`

- [Transport penalties (arXiv:2608.28022)](sources/arxiv-2608-28022-transport-matched-penalties-skip.md) — SKIP sci-ML — `paper, skip`
- [ARC-CT (arXiv:2608.28455)](sources/arxiv-2608-28455-arc-ct-skip.md) — SKIP medical — `paper, skip, medical`
- [LLM agents security (arXiv:2608.28490)](sources/arxiv-2608-28490-llm-agents-security-routed.md) — ROUTE cybersec — `paper, routed`
- [xTRUCE (arXiv:2608.28532)](sources/arxiv-2608-28532-xtruce-skip.md) — SKIP telecom — `paper, skip`
- [Navier-Stokes (arXiv:2608.30715)](sources/arxiv-2608-30715-navier-stokes-skip.md) — SKIP physics — `paper, skip`
- [DeFi FX pools (arXiv:2608.30957)](sources/arxiv-2608-30957-defi-fx-routed.md) — ROUTE OSINT — `paper, routed`
- [Codec RL (arXiv:2608.31035)](sources/arxiv-2608-31035-codec-rl-skip.md) — SKIP — `paper, skip`
- [BrailleBench (arXiv:2608.27268)](sources/arxiv-2608-27268-braillebench-skip.md) — LLM Braille comprehension bench; SKIP NLP — `paper, skip, nlp, accessibility`
- [INTENT-AS-A-TOOL (arXiv:2608.27348)](sources/arxiv-2608-27348-intent-as-a-tool-routed.md) — agentic misalignment via intent tools; ROUTE CCC — `paper, skip, routed, harness`
- [FireRedAudio (arXiv:2608.24168)](sources/arxiv-2608-24168-fireredaudio.md) — unified 9B audio LM; Apache-2.0 code cloned — `paper, audio, voice, watch`
- [Lost in Speech (arXiv:2608.24707)](sources/arxiv-2608-24707-lost-in-speech-routed.md) — spoken hallucination detection; ROUTE cybersec — `paper, skip, routed, safety`
- [VGA-BenchV2 (arXiv:2608.25452)](sources/arxiv-2608-25452-vga-benchv2.md) — video aesthetics + generation quality; WATCH — `paper, benchmark, video, watch`
- [4DStreamCtrl (arXiv:2608.25479)](sources/arxiv-2608-25479-4dstreamctrl.md) — online 4D control for streaming video; WATCH HIGH — `paper, video, streaming, watch`
- [Voigt regularization (arXiv:2608.25578)](sources/arxiv-2608-25578-voigt-regularization-skip.md) — PDE math; SKIP — `paper, skip, math`
- [Precipitation downscaling (arXiv:2608.25858)](sources/arxiv-2608-25858-precipitation-downscaling-skip.md) — climate diffusion; SKIP — `paper, skip, climate`
- [Fair face SBP (arXiv:2608.25862)](sources/arxiv-2608-25862-fair-face-sbp-skip.md) — fairness face gen; SKIP — `paper, skip, fairness`
- [VBVR-Pro (arXiv:2608.26105)](sources/arxiv-2608-26105-vbvr-pro-skip.md) — VLM reasoning suite; SKIP — `paper, skip, vlm-benchmark`
- [Phoneme TTS ASR aug (arXiv:2608.26697)](sources/arxiv-2608-26697-phoneme-tts-asr-skip.md) — ASR augmentation; SKIP — `paper, skip, asr`
- [TempJail (arXiv:2608.26971)](sources/arxiv-2608-26971-tempjail-routed.md) — temporal i2v jailbreak; ROUTE cybersec — `paper, skip, routed, safety`
- [SD normativity XAI (arXiv:2608.26980)](sources/arxiv-2608-26980-sd-normativity-skip.md) — humanities workshop; SKIP — `paper, skip, humanities`
- [Sidecar (arXiv:2608.27280)](sources/arxiv-2608-27280-sidecar.md) — training-free semantic story reuse; WATCH HIGH — `paper, video, persona, watch`
- [PAWBench (arXiv:2608.27345)](sources/arxiv-2608-27345-pawbench.md) — probabilistic world-model eval; WATCH — `paper, benchmark, world-model, watch`
- [Voice clone anonymizer (arXiv:2608.27360)](sources/arxiv-2608-27360-voice-clone-anonymizer.md) — XTTSv2 privacy paradox; WATCH — `paper, voice-cloning, privacy, watch`
- [CLAP robotics WM (arXiv:2608.27406)](sources/arxiv-2608-27406-clap-robotics-skip.md) — cross-embodiment video WM; SKIP robotics — `paper, skip, robotics`
- [Lotka–Volterra monotonicity (arXiv:2608.27431)](sources/arxiv-2608-27431-lotka-volterra-skip.md) — math ecology; SKIP — `paper, skip, math`

- [NL→LTL requirements LLM — routed (arXiv:2608.06287)](sources/arxiv-2608-06287-nl-to-ltl-routed.md) — formal methods; ROUTE cybersec — `paper, routed, formal-methods`
- [GB/T-Bench national-standard review (arXiv:2608.06312)](sources/arxiv-2608-06312-gbt-bench-skip.md) — document-review peripheral SKIP — `paper, llm, peripheral`
- [PS-FNVD T2V pure-synthesis fake news — routed (arXiv:2608.06732)](sources/arxiv-2608-06732-ps-fnvd-routed.md) — ternary FNVD; ROUTE cybersec — `paper, deepfake, routed`
- [Surg-UniWorld Wan2.2 control experts (arXiv:2608.06770)](sources/arxiv-2608-06770-surg-uniworld.md) — surgical WM on Wan; WATCH pattern — `paper, video, wan, watch`
- [MMAG mixed-audio bench (arXiv:2608.06900)](sources/arxiv-2608-06900-mmag.md) — speech+music+SFX control eval; WATCH — `paper, audio, benchmark`
- [Stoicheia Ancient Greek diffusion (arXiv:2608.07249)](sources/arxiv-2608-07249-stoicheia-skip.md) — philology SKIP — `paper, nlp, peripheral`
- [HEA vacancy ML surrogate (arXiv:2608.07445)](sources/arxiv-2608-07445-hea-vacancy-skip.md) — materials SKIP — `paper, materials, peripheral`
- [SemBridge continuous-latent TTS (arXiv:2608.07462)](sources/arxiv-2608-07462-sembridge.md) — semantic-token anchoring; skeleton repo WATCH — `paper, tts, continuous-latent`
- [MirrorWorld video reflections (arXiv:2608.07463)](sources/arxiv-2608-07463-mirrorworld.md) — mirror inpainting; WATCH — `paper, video, inpainting`
- [SimWAM driving WAM (arXiv:2608.07468)](sources/arxiv-2608-07468-simwam-skip.md) — autonomous driving SKIP — `paper, robotics, peripheral`

- [Straight-path flow matching IMVC (arXiv:2607.06281)](sources/arxiv-2607-06281-straight-path-flow-matching-imvc.md) — clustering peripheral false positive — `paper, peripheral, clustering`
- [Flux.2 Klein 9B MatchingPose — Hugging Face model card](sources/hf-flux2-klein-9b-matchingpose.md) — mannequin-to-character FLUX.2 Klein pose-transfer LoRA; Phase-0 GO smoke-test — `model-card, lora, flux2, klein, pose-transfer`
- [EMOSH — motion-shape disentangled human animation (arXiv:2606.28026)](sources/arxiv-2606-28026-emosh-expressive-motion-shape-disentanglement.md) — EHM mesh retarget on Wan2.1-I2V; ECCV 2026 — `paper, human-animation, avatar, motion-disentanglement, tencent`
- [Prob-BBDM — MRI Brownian bridge translation (arXiv:2606.24313)](sources/arxiv-2606-24313-prob-bbdm-mri-sequence-translation.md) — 4-step BBDM MRI i2i; peripheral — `paper, medical-imaging, img2img, peripheral`
- [Deepfake gen+det survey — generative AI era (arXiv:2411.19537)](sources/arxiv-2411-19537-deepfake-generation-detection-survey.md) — BioDeepAV OOD benchmark; POI detection — `survey, deepfake, detection, security, persona-ops`
- [MentisOculi — limits of visual mental imagery (arXiv:2602.02465)](sources/arxiv-2602-02465-mentisoculi-visual-reasoning-limits-2026-06-13.md) — procedural 5-task benchmark; UMM visual CoT fails vs text-only MLLMs — `paper, visual-reasoning, benchmark, umm, k114`
- [MetaWorld — multi-agent video world model (arXiv:2606.02753)](sources/arxiv-metaworld-video-world-model-2606.02753-2026-06-05.md) — monocular training → multi-egocentric world model via MWSU + World-State Alignment — `paper, world-model, multi-agent, consistency`
- [PDA / GAM — preference delta LoRA aggregation (arXiv:2606.00357)](sources/arxiv-weak-signals-preference-distillation-2606.00357-2026-06-05.md) — **rerouted** LLM weak-signal LoRA merge (not video) — `paper, lora, merging, preference-learning, rerouted`
- [LongLive-Plug — once-for-all distillation LoRAs for video (arXiv:2609.38154)](sources/arxiv-2609-38154-longlive-plug.md) — NVIDIA; three decoupled functional LoRAs (CFG / few-step / long-context) trained once and merged into 54 downstream video models; 20–50 steps → 4 — `paper, video-generation, distillation, wan, watch`
- [DMAD — distribution matching as adversarial distillation (arXiv:2610.02188)](sources/arxiv-2610-02188-dmad.md) — recasts DMD as classification; two discriminator heads replace the score critic; **Wan2.1 4-step VBench 84.70/85.15 beats DMD2, rCM and the 50-step teacher**; no weights yet — `paper, distillation, video-generation, wan, watch`
- [HiPhy — hierarchical alignment for multi-principle physical video (arXiv:2610.02197)](sources/arxiv-2610-02197-hiphy.md) — first multi-principle physical RL; per-principle sub-stage reward streams + GRPO on a frozen backbone; VideoPhy2 PC 88.6 vs Wan2.1 49.1; not released — `paper, video-generation, physics, grpo, watch`
- [Generative Cinematographer — camera + object motion in 3D (arXiv:2610.02180)](sources/arxiv-2610-02180-generative-cinematographer.md) — lifts an image to a point cloud, authors camera path + 3D motion handles; Wan2.1-Fun-14B side branch; marginal gains, no release — `paper, video-generation, camera-control, 3d, wan, watch`
- [Moore, Escher, Penrose — a conformal golden braid (arXiv:2610.02210)](sources/arxiv-2610-02210-moore-escher-penrose.md) — **not pure maths**: constrained diffusion sampling via Penrose-consistent generalized inverse + braided denoising on a frozen T2I; qualitative only — `paper, image-generation, diffusion-sampling, geometry, watch`
- [Align Then Reason — multimodal lip-sync judge for dubbing (arXiv:2610.00825)](sources/arxiv-2610-00825-align-then-reason.md) — reference-free text-vs-silent-video judge; mean AUC 0.920 vs 0.610; frontier models fail temporal axes; Netflix-proprietary data, no weights — `paper, lipsync, dubbing, evaluation, watch`
- [Articulatory source-filter TTS (arXiv:2610.00735)](sources/arxiv-2610-00735-articulatory-source-filter-tts.md) — vocal-tract kinematics as filter control; ties XTTS on WER at 33M params but loses spectral fidelity; demo page only — `paper, tts, voice, articulatory, watch`
- [Speech generation provenance auditing (arXiv:2610.01378)](sources/arxiv-2610-01378-speech-provenance-skip.md) — provenance schema + audit of a private care-handoff TTS pipeline; **not detection**, no code, no licence → SKIP — `paper, provenance, audit, skip`
- [MIRTO — brain-MRI anomaly segmentation eval protocol (arXiv:2610.02136)](sources/arxiv-2610-02136-mirto-skip.md) — evaluation choices can outrank model choices; clinical neuroimaging, no generative application → SKIP — `paper, medical-imaging, evaluation, skip`
- [S2PD — serial-to-parallel diffusion for consistent video (arXiv:2610.06847)](sources/arxiv-2610-06847-s2pd.md) — denoise serially at high noise then in parallel at low noise; Conway invalid transitions 9.4→0.0; **code+datasets+weights released**; ~2x faster than causal baselines — `paper, video-generation, sampling-schedule, consistency, wan, watch`
- [Objective evaluation of modern TTS — 18-metric panel (arXiv:2610.06057)](sources/arxiv-2610-06057-turkish-tts-eval.md) — four zero-shot systems vs gold recordings; **several systems beat the real recording on signal-clean metrics**; speaker similarity is the only trustworthy rank — `paper, tts, evaluation, benchmark, methodology, watch`
- [ChronoWorld — camera-controlled consistent 4D world generation (arXiv:2610.06687)](sources/arxiv-2610-06687-chronoworld.md) — spatiotemporal epipolar **causal attention** + 4D-Gaussian consistency graph with prune/retrieve; Wan2.1 base; 8×A100, **no weights released** — `paper, video-generation, world-model, 4d, camera-control, wan, watch`
- [RealtimeWAM — one-step asynchronous world action models (arXiv:2610.06617)](sources/arxiv-2610-06617-realtimewam.md) — teacher-anchored consistency distillation + cross-expert pipelining; **12.2 ms H100, 27.2 ms RTX 4090D**; robot policy, not a video generator — `paper, world-model, robotics, distillation, acceleration, watch`
- [UniSlider — perceptually uniform sliders for image editing (arXiv:2610.06831)](sources/arxiv-2610-06831-unislider.md) — rank-32 LoRA on Flux.2-Klein-4B makes perceptual distance linear in slider value; monotonicity 5x better; **no code released** — `paper, image-editing, control, lora, watch`
- [AuraSE — low-hallucination generative speech enhancement (arXiv:2610.06632)](sources/arxiv-2610-06632-aurase-speech-enhancement.md) — names four speech-hallucination modes; transcript-anchored MMDiT + inference policy optimization; **no code, no weights**; trained on noisy-real, so synthetic input is OOD — `paper, speech-enhancement, flow-matching, hallucination, watch`
- [BabelFake — multilingual audio-visual deepfake benchmark (arXiv:2610.06339)](sources/arxiv-2610-06339-babelfake-routed.md) — 399k clips / 1,323 h / 5 languages, consent-sourced; detection-only → **ROUTE cybersec** — `paper, deepfake, detection, benchmark, routed`
- [ARBOR — taxonomy-routed LoRA rank allocation for medical LLMs (arXiv:2610.06765)](sources/arxiv-2610-06765-arbor-medical-lora-skip.md) — routes rank-one atoms by clinical specialty/operation tags; text-taxonomy criterion has no vision-DiT analogue → SKIP — `paper, lora, medical, llm, skip`
- [Form and Void Agent — entangled positive/negative-space composition (arXiv:2610.02045)](sources/arxiv-2610-02045-form-and-void-agent.md) — three-stage mask-free agent pipeline; each stage consumes the prior stage's **artifact**; closed-API Gemini, no automatic metric — `paper, text-to-image, agent, composition, cross-wiki-in, watch`
- [Contextual Reader — interpretability in MM-DiT (arXiv:2610.06844)](sources/arxiv-2610-06844-contextual-reader-dit.md) — contextual tokens encode the emerging scene, readable even with an empty prompt; readability correlates with human preference; Contextual Alignment improves output — `paper, diffusion-transformer, interpretability, training-technique, cross-wiki-in, watch`
- [Loud and Clear — prompt-relative activation steering for intelligibility (arXiv:2610.07647)](sources/arxiv-2610-07647-loud-and-clear-intelligibility-steering.md) — training-free Lombard-style steering on **Qwen3-TTS**; WER drops 7–22% at 1 dB SNR, speaker similarity 89–95%; **no code, no weights** — `paper, tts, activation-steering, intelligibility, training-free, watch`
- [World Models' Last Exam in Physics (arXiv:2610.08791)](sources/arxiv-2610-08791-world-models-physics-exam.md) — **reference-free, measurement-based** physics benchmark: 40 tasks / 9 domains, observables extracted with SAM2 + CoTracker3, no VLM judging; best model Seedance-2.5 **57.76/100**, all models score zero on melting ice — `paper, benchmark, physics, world-model, video-generation, watch`
- [BASA — backend-agnostic sparse attention via SDPA only (arXiv:2610.08772)](sources/arxiv-2610-08772-basa-sparse-attention.md) — shifted local-window attention needing **no custom kernel**; FLUX 2.443x measured speedup at 90.1% of theoretical ceiling; Wan2.1 4.52x at 90% sparsity; needs rank-128 LoRA adaptation on an 80GB card — `paper, diffusion-transformer, sparse-attention, acceleration, video-generation, watch`
- [Local content-style control for diffusion stylization (arXiv:2610.08704)](sources/arxiv-2610-08704-local-content-style-control.md) — lifts ControlNet strength and IP-Adapter scale from scalars to **per-location spatial maps**; training-free 2x2 retouching vocabulary; SDXL-Lightning; no code, and ComfyUI needs a custom node — `paper, image-editing, stylization, control, training-free, watch`
- [Pronunciation-oriented RL for Japanese TTS (arXiv:2610.07575)](sources/arxiv-2610-07575-pronunciation-rl-japanese-tts.md) — computes the GRPO reward in the **kana domain** because orthographic CER is a poor proxy for kanji polyphony; kana CER 9.65%→7.17%, converging in 4k steps vs 18k — `paper, tts, reinforcement-learning, pronunciation, japanese, watch`
- [DepthWorld — 3D world model for robot manipulation (arXiv:2610.08780)](sources/arxiv-2610-08780-depthworld.md) — calibration pipeline yields DROID-3D (71,100 episodes); **depth-as-latent-tile** in a frozen SVD VAE raises RGB by +1.48 dB PSNR; code+weights ship, robot-only use — `paper, world-model, robotics, depth, diffusion, watch`
- [STCA — adversarial attack on autonomous-driving VLMs (arXiv:2610.08331)](sources/arxiv-2610-08331-stca-av-vlm-attack-routed.md) — spatial + temporal PGD perturbation composited; Qwen2.5-VL attack success 45%→84.2%; attack methodology, not generation → **ROUTE cybersec** — `paper, adversarial-attack, vlm, video, routed`
- [LipDA — lipsync forgery detection and attribution (arXiv:2610.08417)](sources/arxiv-2610-08417-lipda-lipsync-forensics-routed.md) — lip-motion vs head-pose inconsistency; AUC 99.42, attribution 97.5% across 15 generators (**LatentSync attributed 97.5%**; ComplexSync/FlowAct-R2 untested) → **ROUTE cybersec** — `paper, lipsync, forensics, deepfake-detection, routed`
- [SGF+ — decoupling gradient flows in autoregressive video (arXiv:2610.10429)](sources/arxiv-2610-10429-sgf-plus.md) — context-writing and denoising gradients oppose (all 512 pairs negative cosine); separate the parameters; 5 s training → 24 h generation; **Apache-2.0 code + weights on Wan 1.3B** — `paper, video-generation, autoregressive, training-method, wan, watch`
- [Memory Forcing — attendable mid-horizon history (arXiv:2610.11756)](sources/arxiv-2610-11756-memory-forcing.md) — names **mid-horizon forgetting**; adds an archive bank inside the KV cache with bank-aware RoPE; VBench delta −2.31 at 5B vs −6.19; weights pending — `paper, video-generation, memory, streaming, kv-cache, watch`
- [MORCA — learned cache scheduling for video diffusion (arXiv:2610.10457)](sources/arxiv-2610-10457-morca-cache-scheduling.md) — budget-constrained MDP where the **speedup target is the budget**; Wan2.2 +2.22 dB over SeaCache at 1.8x; public code, measured on an **RTX 4090** — `paper, video-generation, caching, acceleration, wan, watch`
- [GRACE — generation-aware latent compression (arXiv:2610.10524)](sources/arxiv-2610-10524-grace-latent-compression.md) — compresses the video VAE but aligns it **inside the frozen DiT**; 8x fewer tokens, 11.1–15.5x faster on Wan2.1; reconstruction worse yet generation better — `paper, video-generation, latent-compression, efficiency, wan, watch`
- [LEGO — lifting-free exocentric-to-egocentric video (arXiv:2610.12442)](sources/arxiv-2610-12442-lego-exo-to-ego.md) — no depth, no point cloud, no reprojection; **a soft but aligned condition beats a sharp misplaced one**; placeholder repo, no weights — `paper, video-generation, camera-control, viewpoint, wan, watch`
- [WorldCast — distributed multiplayer world models (arXiv:2610.12412)](sources/arxiv-2610-12412-worldcast.md) — clients exchange **only state**, render locally; first fully decoupled multi-view world model; >16 FPS/client at 2–16 players; no code, H200-per-player — `paper, world-model, multiplayer, distributed, wan, watch`
- [WorldGuide — goal-directed video world model (arXiv:2610.12459)](sources/arxiv-2610-12459-worldguide.md) — closed loop with a learned **termination token**; visual feedback alone lifts task success 14.72% → 33.33%; no weights, dataset planned — `paper, world-model, planning, closed-loop, watch`
- [EDICT — timbre editing + local instruction control for TTS (arXiv:2610.11437)](sources/arxiv-2610-11437-edict-timbre-editing.md) — despite the title, **single-speaker TTS**, not dubbing; rebuilds the KV cache per segment to stop control leakage; nothing ships — `paper, tts, voice-editing, instruction-control, watch`
- [SteerSpeech — learned emotion steering transform (arXiv:2610.10415)](sources/arxiv-2610-10415-steerspeech.md) — third TTS steering paper in ten days; learned rank-16 transform over a difference-of-means contrast, with a **monotonic-alpha loss** and preservation experts; no code — `paper, tts, activation-steering, emotion, watch`
- [SRSP — speech-rewarded style planning (arXiv:2610.11461)](sources/arxiv-2610-11461-srsp-style-planning.md) — rewards a style planner by the **frozen synthesiser's token likelihood**; CLAPScore weakly predicts downstream acoustics; no human listening test — `paper, tts, style-control, reinforcement-learning, watch`
- [CrossEdit — omni-modal audio-visual editing (arXiv:2610.10264)](sources/arxiv-2610-10264-crossedit.md) — edits image/audio/video jointly, zero-shot on movie scenes; **authors decline to release checkpoints citing deepfake risk**; AV-FES 0.30 vs 0.23 — `paper, audio-visual, editing, dubbing, watch`
- [Grounding character identity in video captioning (arXiv:2610.10163)](sources/arxiv-2610-10163-identity-captions.md) — face-gallery + track-embedding matching for identity-aware video QA; reusable for likeness checks, but the artifact is **copyright- and consent-restricted movie clips** — `paper, video-understanding, identity, captions, watch`
- [Face de-identification benchmark (arXiv:2610.10334)](sources/arxiv-2610-10334-face-deid-routed.md) — generative de-ID **silently destroys rPPG**; only 3 of 12 methods suppress >80% of identities; bears on likeness risk → **ROUTE cybersec** — `paper, privacy, face-deidentification, benchmark, routed`
- [RAFC — reliability-aware future conditioning (arXiv:2610.11956)](sources/arxiv-2610-11956-rafc-skip.md) — a misaligned future video is **worse than no future** (54.8% vs 54.0%); robotics manipulation, generator incidental → SKIP — `paper, robotics, manipulation, out-of-domain, skip`
- [Well-posedness of a diffuse-interface flow model (arXiv:2610.10009)](sources/arxiv-2610-10009-pde-wellposedness-skip.md) — pure PDE analysis; "diffusion" means Cahn-Hilliard mass diffusion, not diffusion models → SKIP — `paper, mathematics, pde, out-of-domain, skip`
- [Emergent SSH physics in a cavity-atom system (arXiv:2610.11897)](sources/arxiv-2610-11897-ssh-cavity-skip.md) — **SSH = Su-Schrieffer-Heeger, not Secure Shell**; cavity QED theory, no ML component → SKIP — `paper, physics, condensed-matter, out-of-domain, skip`
- [SFG — suppressing image-to-text feedback in MMDiTs (arXiv:2610.13941)](sources/arxiv-2610-13941-sfg-semantic-feedback-guidance.md) — the image stream writes back into the text stream and **preserves its own errors**; suppress it for GenEval 0.6661→0.7479; **iSFG costs zero extra NFE**; no LICENSE, no ComfyUI node. *Not* SGF+ — reversed letters, different paper — `paper, image-generation, mmdit, inference-time, training-free, watch`
- [KVeil — unlearnable videos against I2V personalization (arXiv:2610.13733)](sources/arxiv-2610-13733-kveil-unlearnable-videos.md) — **defensive**: imperceptible perturbations stop reference-based I2V and video-LoRA from reproducing an identity; Wan2.2 face score 16.79→82.66; **Apache-2.0**; video analogue of the tracked CAP anti-personalization entry — `paper, privacy, anti-personalization, adversarial, video, wan, watch`
- [Emo-BPO — bidirectional preference optimization for emotional TTS (arXiv:2610.12958)](sources/arxiv-2610-12958-emo-bpo.md) — despite the name it is **not RL**: two contrastive score branches in a Grad-TTS diffusion model, combined as guidance; emotion SIM 99.23; nothing released — `paper, tts, emotion, diffusion, preference-optimization, watch`
- [E3-System — Style-RAG and timbre/style disentanglement (arXiv:2610.12993)](sources/arxiv-2610-12993-e3-system.md) — **EmoData (1,012 h, 6 languages) is described but NOT released and has no stated terms**; keep Style-RAG and disentanglement as ideas only — `paper, tts, emotion, dataset, retrieval, watch`
- [Co-speech gesture benchmark (arXiv:2610.11669)](sources/arxiv-2610-11669-gesture-benchmark.md) — **a standard gesture metric correlates with nothing humans notice** across 101 participants; semantic scoring and composites work instead; incoming cross-wiki brief from OSINT (K288) — `paper, gesture, benchmark, evaluation, cross-wiki-in, watch`
- [Predicting alignment generalization (arXiv:2610.12410)](sources/arxiv-2610-12410-alignment-generalization-skip.md) — **"alignment" here is LLM behavioural alignment**, not image-text; no vision content → SKIP — `paper, llm-alignment, rlhf, out-of-domain, skip`
- [Control-ready uncertainty for trajectory diffusion (arXiv:2610.12431)](sources/arxiv-2610-12431-trajectory-diffusion-skip.md) — uncertainty head on an existing robot trajectory model; diffusion model is not the contribution → SKIP — `paper, robotics, uncertainty-quantification, out-of-domain, skip`
- [Predicting nanofabrication variance with a conditional diffusion model (arXiv:2610.13420)](sources/arxiv-2610-13420-nanofab-variance-skip.md) — genuinely a conditional DDPM, but domain-locked to semiconductor process variability; no materials wiki → SKIP — `paper, materials, process-modelling, out-of-domain, skip`
- [Robot failure dynamics from human interaction video (arXiv:2610.13522)](sources/arxiv-2610-13522-robot-failure-dynamics-skip.md) — Cosmos 3 world model, but robotics end to end; gated weights, 8×A100, no repo → SKIP — `paper, robotics, world-model, out-of-domain, skip`
- [ASR improvement via TTS and voice-conversion augmentation (arXiv:2610.13662)](sources/arxiv-2610-13662-asr-tts-augmentation-skip.md) — **"uses TTS" is not "is about TTS"**; the deliverable is an ASR WER delta and nothing ships → SKIP — `paper, asr, data-augmentation, out-of-domain, skip`
- [Statistical inference for rough Burgers-type SPDEs (arXiv:2610.13673)](sources/arxiv-2610-13673-rough-burgers-skip.md) — pure probability theory; zero hits for simulation, data, code or ML → SKIP — `paper, mathematics, spde, out-of-domain, skip`
- [SPHERE — VR indoor scene generation (arXiv:2610.02023)](sources/arxiv-2610-02023-sphere-routed.md) — LLM spatial-preference learning + human-in-the-loop RL in Unity/VR; **routed game-dev**, no generative-media model — `paper, vr, scene-generation, routed`
- [TESS — meta-network data selection for LLMs (arXiv:2610.02092)](sources/arxiv-2610-02092-tess-meta-network-skip.md) — pointwise value matching beats ScaleBiO; **selects LLM text data, not image/video** → SKIP — `paper, llm-training, data-selection, skip`
- [Refinement buys intelligibility, search buys identity (arXiv:2610.03320)](sources/arxiv-2610-03320-masked-diffusion-tts-test-time-compute.md) — masked-diffusion TTS scaling study; refinement closes 86.2% of the intelligibility range vs 46.4% of identity; 62% of the residual identity gap is the codec — `paper, tts, voice-cloning, test-time-compute, watch`
- [Traj-MC — low-rank compression for diffusion LMs (arXiv:2610.03326)](sources/arxiv-2610-03326-traj-mc-skip.md) — the "diffusion" is a masked **text** LM; no token-masking trajectory exists in visual DiTs → SKIP — `paper, diffusion-language-model, compression, skip`
- [DriftTTS — few-step TTS without distillation (arXiv:2610.03390)](sources/arxiv-2610-03390-drifttts.md) — distribution-matching drift, no teacher and no discriminator; blind MOS 4.18 vs Matcha-TTS 3.96 at 4 NFE; **LJSpeech single-speaker only**, no cloning — `paper, tts, few-step, distribution-matching, watch`
- [CORNAV — robot navigation on construction sites (arXiv:2610.03622)](sources/arxiv-2610-03622-cornav-skip.md) — CAD blueprints + scene graph + A*; no generative model anywhere → SKIP — `paper, robotics, navigation, skip`
- [World Embedding Benchmark (arXiv:2610.03632)](sources/arxiv-2610-03632-world-embedding-benchmark.md) — physical information in **video embeddings**; alignment-vs-recoverability trade-off; physics sims only, no Minecraft/Habitat — `paper, benchmark, world-model, video, watch`
- [LoGo — local-global rewards for long-horizon video consistency (arXiv:2610.03636)](sources/arxiv-2610-03636-logo-video-consistency.md) — voxelized per-voxel reprojection reward beats a single global scalar; TrajectoryBench 400 frames; 64xH100, bases outside the Wan lineage — `paper, video-generation, reward-modeling, 3d-consistency, watch`
- [ProAR — prospective reasoning with autoregressive video (arXiv:2610.03664)](sources/arxiv-2610-03664-proar.md) — goal-frame Outcome + Transition alignment on **Wan2.2-TI2V-5B**; VBVR mean 0.663→0.801; no weights released — `paper, video-generation, autoregressive, wan, watch`
- [Pivot-SD — self-distillation for masked diffusion LMs (arXiv:2610.03665)](sources/arxiv-2610-03665-pivot-sd-skip.md) — supervises only high-impact masked-token pivots; token-level, **not** score distillation; text dLLMs only → SKIP — `paper, diffusion-language-model, self-distillation, skip`
- [ERank — latent image richness for data selection (arXiv:2607.19315)](sources/arxiv-2607-19315-erank-image-richness.md) — effective rank of channel covariance as a label-free per-sample richness score; prune direction is task-dependent — `paper, dataset-curation, lora-training, cross-wiki, watch`
- [Instruction factor bias (arXiv:2607.21582)](sources/arxiv-2607-21582-instruction-factor-bias.md) — Factor Dominance Rate exposes which instruction factors a model shortcuts; bias-aware reallocation beat naive scale-up — `paper, dataset-curation, caption-quality, cross-wiki, watch`
- [TabSOM — tabular-to-image via self-organizing maps (arXiv:2608.13513)](sources/arxiv-2608-13513-tabsom-tabular-to-image.md) — encodes tabular data as image canvas for CNN classification; **no generative media** → SKIP, page kept as routing record — `paper, tabular-to-image, out-of-domain, cross-wiki`
- [EmoRES-TTS — residual-enhanced vector steering for emotional TTS (arXiv:2609.38157)](sources/arxiv-2609-38157-emores-tts.md) — Meta FAIR; training-free shared/residual emotion steering on IndexTTS-2 + CosyVoice2; CC BY-NC repo → technique WATCH, adoption NO-GO — `paper, tts, emotion, activation-steering, watch`
- [RGOR — reference-grounded oral refinement for portrait animation (arXiv:2609.38019)](sources/arxiv-2609-38019-rgor-beyond-lip-sync.md) — lipsync on LatentSync-1.6 with reference mouth patches; **exposes target-frame leakage in released Wav2Lip/LatentSync/MuseTalk eval code**; no code — `paper, lipsync, evaluation, watch`
- [CLeaR — leakage-resistant style transfer (arXiv:2609.38136)](sources/arxiv-2609-38136-clear-style-transfer.md) — NeurIPS 2026; training-free 3-stage content-leakage suppression; repo has **no licence** → adoption NO-GO — `paper, style-transfer, image-generation, watch`
- [FracGen — physics-informed stretch-and-tear video (arXiv:2609.38152)](sources/arxiv-2609-38152-fracgen.md) — JHU; Wan 2.1-1.3B LoRA with height-concatenated physics-map latents; no code or weights — `paper, video-generation, physics, wan, watch`

---

## Entities

### Inference / serving

- [ChituDiffusion (thu-pacman)](entities/inference/chitu-diffusion.md) — MIT DiT parallel + FlexCache + DiTango; CUDA multi-GPU; CONDITIONAL-GO code — `inference, dit, parallel, mit, flux, wan`

### Tools

- [watermarks-remover (k242 Extract)](entities/tools/watermarks-remover.md) — MIT provenance/metadata hygiene awareness; OSINT shelf only; Image-gen `wont_wire` — `tool, provenance, extract, wont-wire`

### Models

- [SANA](entities/models/sana.md) — efficient linear-DiT diffusion backbone (NVIDIA+MIT, ICLR 2025); UniReasoner's primary backbone — `model, diffusion, t2i, linear-transformer` ⚠ stub
- [SANA-WM (NVIDIA)](entities/models/sana-wm.md) — 2.6B open-source video **world model**, natively one-minute-trained, 720p with precise 6-DoF camera control; hybrid GDN/softmax linear attention + dual-branch camera control + two-stage refiner; 60s clip on a single GPU, distilled RTX 5090 variant in 34s, up to 36× throughput vs baselines; extends the SANA linear-DiT lineage into camera-controlled world modeling — `model, video, world-model, camera-control, linear-attention, nvidia, efficient-inference`
- [BAGEL](entities/models/bagel.md) — unified multimodal LLM (Qwen-based, ByteDance); the canonical understanding-generation-gap demo — `model, unified-multimodal, llm, diffusion` ⚠ stub
- [Janus-Pro](entities/models/janus-pro.md) — DeepSeek unified multimodal model; strongest pre-UniReasoner Position score (0.75 GenEval) — `model, unified-multimodal, deepseek` ⚠ stub
- [BLIP-3o](entities/models/blip3-o.md) — fully-open unified multimodal family (Salesforce et al.); GenEval 0.83 — `model, unified-multimodal, fully-open` ⚠ stub
- [FLUX (FLUX.1, FLUX.2) — umbrella hub](entities/models/flux.md) — Black Forest Labs MM-DiT family umbrella; per-version navigation + FLUX.2 Dev/Pro 32B inline; cross-generation adapter ecosystem matrix — `model, diffusion, mm-dit, t2i, black-forest-labs, umbrella`
- [FLUX.1 Dev (Black Forest Labs)](entities/models/flux-1-dev.md) — 12B MMDiT + flow-matching foundation; the modern FLUX persona-consistency stack (PuLID II / Redux / Kontext) targets Dev; FLUX.1 Schnell (Apache 2.0) + Pro (closed) covered inline; Minimal-tier censorship — `model, flux, flux-1, mm-dit, dit, minimal-censorship, t5-encoder, 12b`
- [FLUX.2 Klein (9B / 4B distills)](entities/models/flux-2-klein.md) — sub-second FLUX.2 distills for 8-16 GB consumer GPUs; Klein 9B as the modal NSFW face-swap engine; Klein 4B is the 8 GB DiT bridge — `model, flux, flux-2, klein, distilled, 8gb-vram, 9b, 4b`
- [Pony Diffusion V6 XL (AstraliteHeart)](entities/models/pony-v6.md) — SDXL fine-tune; score_9 quality-tag system; modal stylized base for completely-uncensored anime/cartoon NSFW work; 8 GB VRAM compatible — `model, sdxl, pony, completely-uncensored, score-tags, 8gb-vram`
- [Pony V7](entities/models/pony-v7.md) — AuraFlow-base T5-encoder rebuild; native 1536×1536; full-prose captioning (no score_9 tags); weights released `[CONFIRMED 2026-10-25]` — `purplesmartai/pony-v7-base` on Hugging Face plus CivitAI 1901521; Apache-2.0 with restrictions; 7B params; GGUF quants available — `model, auraflow, pony, t5-encoder, dit-base, completely-uncensored` ⚠ stub
- [Illustrious XL (OnomaAI Research)](entities/models/illustrious-xl.md) — SDXL fine-tune trained on Danbooru 2023; 16k+ artist-style + character-trait first-class conditioning; studio-anime aesthetic peer to Pony V6 — `model, sdxl, illustrious, danbooru, anime, lora-base, completely-uncensored, artist-style`
- [NoobAI-XL (Laxhar Lab)](entities/models/noobai-xl.md) — V-Prediction Illustrious fine-tune; Chenkin Noob v.03 + NoobAI-XL-XIN; community-consensus pinnacle of the SDXL anime era — `model, sdxl, illustrious-derivative, v-prediction, danbooru, anime, completely-uncensored`
- [Anima (Circlestone Labs / Comfy Org)](entities/models/anima.md) — 2B DiT modified from Cosmos-Predict; Qwen3-0.6B encoder; 8 GB VRAM; "Unbound / WTF" tier (only canonical example) — `model, dit, anima, cosmos-predict, qwen3-encoder, unbound, completely-uncensored, 2b, 8gb-vram` ⚠ stub
- [Z-Image Turbo & Zeta Chroma (Alibaba Tongyi MAI / Lodestone Rock)](entities/models/z-image-turbo.md) — S3-DiT 6B; 8-step distillation; sub-second 12–16 GB inference; survey's "premier local model for photorealism"; Zeta Chroma is Lodestone Rock's pixel-space derivative — `model, dit, s3-dit, z-image, zeta-chroma, alibaba, tongyi-mai, completely-uncensored, photorealism, 6b, 8-step-distill, eastern-vanguard`
- [Qwen-Image-2512 (Alibaba-Qwen)](entities/models/qwen-image-2512.md) — 20B+ DiT with language+layout reasoning native; best-in-class text rendering; 40 GB BF16 → 14-16 GB GGUF Q4/Q5; Minimal-tier — `model, dit, qwen-image, alibaba-qwen, eastern-vanguard, 20b, layout-reasoning, text-rendering, minimal-censorship, gguf-quantization` ⚠ stub
- [ERNIE-Image (Baidu)](entities/models/ernie-image.md) — 8B DiT with Ministral3-class prompt enhancer; Apache 2.0; comics/posters/multi-panel layout specialist; Minimal-tier — `model, dit, ernie-image, baidu, eastern-vanguard, 8b, apache-2-0, minimal-censorship, ministral3-encoder, comics-posters` ⚠ stub
- [Playground v3 (Playground AI)](entities/models/playground-v3.md) — 16-channel VAE; expand-PE positional embedding; deep-fusion LLM encoder; Partial-Architectural tier; Western alignment posture — `model, playground, playground-v3, 16-channel-vae, expand-pe, partial-architectural-censorship, deep-fusion-llm` ⚠ stub
- [Kwai Kolors (Kuaishou Technology)](entities/models/kwai-kolors.md) — large-scale latent-diffusion T2I; aesthetics-strong / adherence-weak; commercial registration required; not natively uncensored (Eastern-but-not-Vanguard exception) — `model, kolors, kwai-kolors, kuaishou, latent-diffusion, eastern, aesthetic, commercial-registration-required, partial-censorship` ⚠ stub
- [PixArt-Σ (PixArt Sigma)](entities/models/pixart-sigma.md) — academic-lineage lightweight DiT; T5 encoder; direct 4K resolution generation; small footprint, easy to fine-tune; needs LoRA bypass for NSFW — `model, dit, pixart, pixart-sigma, t5-encoder, 4k-resolution, academic-precursor, lightweight-dit, partial-censorship` ⚠ stub
- [SDXL fine-tunes (Lustify, Juggernaut, Cyberrealistic, Epicrealism, BigAsp-v2.5) — umbrella](entities/models/sdxl-fine-tunes.md) — photorealistic SDXL fine-tune family anchoring the 8 GB VRAM tier in 2026; complement to Pony/Illustrious/NoobAI Danbooru-anime branch; BigAsp-v2.5 integrates flow-matching — `model, sdxl, sdxl-fine-tune, umbrella, lustify, juggernaut, cyberrealistic, epicrealism, bigasp, completely-uncensored, 8gb-vram, photorealism, 2-6b` ⚠ stub
- [SD3 / SD3.5 (Stability AI) — deprecated note](entities/models/sd3-deprecated.md) — Strict-tier deprecation case study; SD3.5 Large 8.1B / Medium 2B; CivitAI takedown enforcement loop; canonical architectural-censorship example — `model, sd3, sd3-5, sdxl-successor, stability-ai, strict-censorship, architectural-censorship, deprecated, civitai-takedown, openrail-m`
- [Wan 2.2 (Alibaba)](entities/models/wan-2-2.md) — MoE 27B/14B-active dual-expert SNR-routed video DiT + 3D VAE; 480p/720p @ 24fps; Apache 2.0; foundational pillar of local NSFW video persona work after community LoRA injection (mq-lab / blink / TheYuriLover); 5B TI2V dense bridge for consumer GPUs — `model, video, dit, moe, wan, alibaba, eastern-vanguard, completely-uncensored-after-lora`
- [OmniCustom (sync audio-video customization)](entities/models/omnicustom.md) — DiT tuning-free identity + timbre joint customization on OVI; OmniCustom-1M training set — `model, audio-video, customization` ⚠ stub
- [HunyuanVideo 1.5 (Tencent)](entities/models/hunyuanvideo-1-5.md) — 8.3B DiT + 3D causal VAE; Selective and Sliding Tile Attention (SSTA) ~2× over FlashAttention-3 for 10s 720p; native 1080p; FP8 GEMM; step-distilled 480p in 8-12 steps; Tencent-shipped LoRA tuning + community NSFW LoRAs (`nsfwsks` trigger) — `model, video, dit, hunyuanvideo, tencent, eastern-vanguard, completely-uncensored-after-lora`
- [HunyuanImage 3.0 (Tencent)](entities/models/hunyuanimage-3-0.md) — 80B MoE AR native multimodal T2I; 13B active; ≥3×80 GB — `model, t2i, multimodal, moe, tencent, eastern-vanguard` ⚠ stub
- [LTX-2 (Lightricks)](entities/models/ltx-2.md) — 19B asymmetric joint A/V foundation (14B visual + 5B audio with bidirectional cross-attention); native 4K @ 50fps with synchronized lipsync + foley single-pass; modality-specific VAEs at 1:192; LTX-2 Community License (free commercial under $10M revenue) — `model, video, asymmetric-av, audio-visual, ltx, lightricks, joint-foundation`
- [TaoMate (Alibaba Taobao long-form AV digital human)](entities/models/taomate.md) — anchor-guided memory on LTX-2.3 22B; Apache code; 72 GB GPU CONDITIONAL-GO — `model, digital-human, audio-video, lipsync, apache-2-0`
- [Wonder (Adobe interactive world model)](entities/models/wonder.md) — 6-DoF camera · 16 FPS; code coming soon WATCH — `model, world-model, adobe`
- [BWM](entities/models/bwm.md) — Wan2.2 robot world model; WATCH TipDrop — `model, world-model, robotics, watch`
- [MoRoute](entities/models/moroute.md) — VLM→DiT multimodal video routing; WATCH — `model, video-generation, multimodal, watch`
- [EchoCache](entities/models/echocache.md) — A2V energy-guided caching; WATCH — `model, caching, a2v, watch`
- [EmoWorld](entities/models/emoworld.md) — Wan affective-field emotion steering; WATCH (no code) — `model, video, emotion, watch`
- [MirrorWorld](entities/models/mirrorworld.md) — reflection-aware video inpainting; WATCH — `model, video, mirror, watch`
- [Surg-UniWorld](entities/models/surg-uniworld.md) — Wan2.2 multimodal control experts (surgical OOD); WATCH pattern — `model, video, wan, watch`
- [HelloWorld](entities/models/helloworld.md) — socially interactive video WM characters; WATCH — `model, world-model, interactive, watch`
- [SPADE / sparseDiTEngine](entities/models/spade.md) — Wan/Hunyuan sparse attn CUDA; CONDITIONAL TipDrop — `model, attention, cuda, conditional`
- [MultiCompose](entities/models/multicompose.md) — multi-subject attribute binding; WATCH — `model, t2i, personalization, watch`
- [Token Radius Attention](entities/models/token-radius-attention.md) — sparse Wan/Hunyuan attn; WATCH — `model, attention, efficiency, watch`
- [FreqForcing](entities/models/freqforcing.md) — SSA long AR video; WATCH inference — `model, video-generation, autoregressive, watch`
- [EgoGenesis](entities/models/egogenesis.md) — egocentric world-action; WATCH — `model, world-model, egocentric, watch`
- [ROAD 3D](entities/models/road-3d.md) — discriminative-prior 3D DiT; CONDITIONAL TipDrop — `model, 3d-generation, apache-2-0`
- [GARFIELD / Schrödingers Cat](entities/models/garfield.md) — CompVis kinematics; non-commercial — `model, world-model, motion, non-commercial`
- [Mochi 1 (Genmo)](entities/models/mochi-1.md) — 10B AsymmDiT (75% visual / 25% text resource allocation, single T5-XXL encoder); 30fps fluid motion; Apache 2.0; aggressive automatic NSFW filter (community bypasses by stripping the safety classifier); 4×80GB native → 24GB FP8 ComfyUI wrappers — `model, video, asymmdit, mochi, genmo, apache-2-0`
- [CogVideoX 1.5 / 2.0 (THUDM)](entities/models/cogvideox-1-5.md) — 5B DiT + 3D VAE integrating text/time/space (no traditional cross-attention); 768p / 10s outputs; torchao INT8 compresses 24GB→7GB (cheapest local entry); Apache 2.0; CogVideoX 2.0 adds native 1080p + CogSound — `model, video, dit, cogvideox, thudm, zhipu, apache-2-0, lowest-vram`
- [Open-Sora (Open-Source Video Generation)](entities/models/open-sora.md) — open-weight DiT video model; Apache 2.0; ~$0.48/min production cost on A100 cloud GPUs; recommended for 90% margin DTC video monetization — `model, video, open-source, dit, synthetic-media, cost-efficient`
- [Seedance 2.0 (ByteDance)](entities/models/seedance-2.md) — closed-API native A/V model; competes with Veo 3.1 / LTX-2 in joint-foundation class; cloud-only access; included in survey for landscape completeness — `model, video, closed-api, bytedance, seedance, joint-foundation`
- [DecMem (Kling / Kuaishou)](entities/models/decmem.md) — decoupled memory world model for minute-scale revisit-consistent generation; Sparse Global + Anchored Local memory — `model, world-model, memory, kling, long-horizon` ⚠ stub
- [MetaWorld (SJTU / ZJU / NTU)](entities/models/metaworld.md) — multi-agent multi-egocentric video world model trained from single-view monocular video; MWSU + World-State Alignment — `model, world-model, multi-agent, egocentric` ⚠ stub
- [Prisma-World (NTU — multi-agent video world model)](entities/models/prisma-world.md) — camera-controllable N-agent joint denoising; MA-RoPE + PrismaDataset — `model, world-model, multi-agent, camera-control` ⚠ stub
- [Mirage (ZJU — latent spatial memory world model)](entities/models/mirage.md) — 3D latent cache for geometrically consistent camera rollouts — `model, world-model, spatial-memory` ⚠ stub
- [HYDRA-X (Tencent Hunyuan — holistic UMM)](entities/models/hydra-x.md) — 7B unified multimodal with HYDRA-XTOK holistic visual tokenizer — `model, unified-multimodal, tencent, hunyuan` ⚠ stub
- [AnchorEdit (JD / USTC — multi-turn image editor)](entities/models/anchoredit.md) — causal AR diffusion multi-turn editor on Wan2.1-T2V-14B — `model, image-editing, multi-turn, wan` ⚠ stub
- [MoVerse (Youku Orange — panoramic Gaussian WM)](entities/models/moverse.md) — single-image interactive world; 8 FPS on RTX 4090 — `model, world-model, 3d-gaussian, real-time` ⚠ stub
- [Avatar V (HeyGen — video-reference avatar)](entities/models/avatar-v.md) — closed commercial talking avatar; VideoRef DiT — `model, avatar, closed-api, heygen` ⚠ stub
- [FoleyGenEx (Kuaishou Kling — unified VTA)](entities/models/foleygenex.md) — controllable video-to-audio MMDiT framework — `model, audio, foley, vta` ⚠ stub
- [CausalMotion (Shanghai AI Lab — physics video)](entities/models/causalmotion.md) — training-free VLM keyframe guidance for LTX-Video — `model, video, physics, training-free` ⚠ stub
- [Memento (Baidu ERNIE — long-video memory)](entities/models/memento.md) — subject reconstruction + dual-query memory — `model, video, long-horizon, memory` ⚠ stub
- [PermaVid (SJTU — edit-consistent memory)](entities/models/permavid.md) — RGB/depth disentangled context memory — `model, video, memory, video-editing` ⚠ stub
- [CineOrchestra (Snap — cinematic video)](entities/models/cineorchestra.md) — entity-centric multi-shot conditioning — `model, video, cinematic, snap` ⚠ stub
- [Kairos 3.0 (Physical AI world model)](entities/models/kairos.md) — 4B Apache-2.0 unified world stack — `model, world-model, physical-ai, open-weights` ⚠ stub
- [UniTemp (Adobe — bidirectional AR video)](entities/models/unitemp.md) — any-direction video distillation — `model, video, autoregressive, research` ⚠ stub
- [TurboServe (Shengshu — streaming serving)](entities/models/turboserve.md) — cluster serving for stateful video sessions — `model, serving, streaming, shengshu` ⚠ stub
- [UniAR (Qwen Team — shared-context UMM)](entities/models/uniar.md) — single BSQ tokenizer AR understand/gen/edit — `model, unified-multimodal, t2i, qwen` ⚠ stub
- [FreeStyle (community LoRA dual-reference)](entities/models/freestyle.md) — Apache-2.0 dual-ref pipeline + Civitai-mined datasets — `model, lora, style-transfer, research` ⚠ stub
- [UNITY (universal composite conditioning)](entities/models/unity.md) — SDXL multi-control MAF adapter; Phase-0 CONDITIONAL-GO — `model, adapter, sdxl, composite-conditioning` ⚠ stub
- [CaR (Compression and Retrieval world model)](entities/models/car.md) — implicit memory retrieval for camera world models; Phase-0 CONDITIONAL-GO — `model, world-model, memory, orange-3dv` ⚠ stub
- [SteerVTE (video text editing)](entities/models/steervte.md) — glyph/style adapter on frozen DiT; no open weights — `model, video-editing, text-rendering` ⚠ stub
- [TinyHistory (AR video history encoder)](entities/models/tinyhistory.md) — lightweight history embeddings for Wan/Hunyuan AR — `model, long-horizon, memory` ⚠ stub
- [Foley-Omni (Video Rebirth)](entities/models/foley-omni.md) — unified V2ST model jointly generating speech, SFX, and music for video; V2ST-Bench — `model, audio, foley, v2st, unified-generation` ⚠ stub
- [JAVEdit (Tencent Youtu / ZJU)](entities/models/javedit.md) — LTX-2.3 LoRA for instruction-guided joint audio-visual editing; JAVEdit-100k training set — `model, video-editing, audio-visual, instruction, ltx` ⚠ stub
- [AlbedoEdit (MPI-INF / NVIDIA Research)](entities/models/albedoedit.md) — Wan 2.1 T2V-14B finetune for albedo-guided instance insertion/removal/texture editing — `model, video-editing, albedo, wan, intrinsic` ⚠ stub
- [TIDE (Bilibili / ZJU)](entities/models/tide.md) — LTX-2.3 unified instruction + reference + multi-ref video edit/gen — `model, video-editing, ltx, unified-model` ⚠ stub
- [OmniTryOn (XJTU)](entities/models/omnitryon.md) — mask-free multi-object video try-on; TryAny-Bench — `model, virtual-try-on, video-editing` ⚠ stub
- [VideoAgent (HKU/Snap)](entities/models/videoagent.md) — MIT agentic video editing orchestration; Phase-0 GO — `model, video-editing, agent, orchestration` ⚠ stub
- [Vera (Netflix)](entities/models/vera.md) — layered alpha-compositing video editor; no open weights — `model, video-editing, layered-diffusion, netflix` ⚠ stub
- [ComfyUI LoRA Optimizer (ethanfel)](entities/custom-nodes/lora-optimizer.md) — multi-LoRA conflict resolution node; Phase-0 CONDITIONAL-GO — `custom-nodes, lora, comfyui, gpl-3-0` ⚠ stub
- [EMOSH (Tencent/WeChat Vision)](entities/models/emosh.md) — EHM mesh human animation on Wan2.1-I2V; no open weights — `model, human-animation, avatar, tencent` ⚠ stub

- [DSAQuant](entities/models/dsaquant.md) — denoising-stage-aligned QAT for video diffusion; Apache-2.0 code cloned 1 MB, no weights — `model, quantization, video, watch`
- [BooM-VVT](entities/models/boom-vvt.md) — mask-free video virtual try-on; ACM MM 2026, no repo — `model, video, virtual-try-on, watch`
- [ReaDiT Guidance](entities/models/readit-guidance.md) — guidance control for image and video generation; not the Obsidian ReadItLater app — `model, guidance, diffusion, watch`
- [TourPhysics](entities/models/tourphysics.md) — physics grounding for world models — `model, video, world-model, watch`
- [GeoLAM](entities/models/geolam.md) — geometry-grounded latent actions from human video — `model, world-model, latent-action, watch`
- [SlotDiT](entities/models/slotdit.md) — object-centric slot latents for DiT video — `model, video, dit, watch`
- [PhysStream](entities/models/physstream.md) — streaming physics-grounded video with scene memory — `model, video, world-model, watch`
- [Self-Distilled Pronunciation TTS](entities/voice-models/self-distilled-pronunciation-tts.md)
- [LACI Long-Form TTS](entities/voice-models/laci-long-form-tts.md) — long-form TTS instability detection/repair — `tts, voice, watch`
- [Live-ProsodyJudge](entities/voice-models/live-prosody-judge.md) — live streaming TTS prosody judge — `tts, voice, watch`
- [MTVA-Bench](entities/benchmarks/mtva-bench.md) — cascaded voice-agent LLM benchmark — `benchmark, voice, watch`
- [Generative Refinement Network](entities/models/generative-refinement-network.md) — training-free prompt-to-prompt editing — `model, editing, watch`
- [MoWAM](entities/models/mowam.md) — efficient world action model — `model, world-model, watch`
- [Video DeltaNet](entities/models/video-deltanet.md)
- [Listen Before You Speak](entities/voice-models/listen-before-you-speak.md) — listener-aware conversational TTS — `voice, watch`
- [Nemotron VoiceChat](entities/voice-models/nemotron-voicechat.md) — full-duplex S2S with tools — `voice, watch`
- [Structure Before Sampling TTS](entities/voice-models/structure-before-sampling-tts.md) — core-set data-efficient TTS — `tts, watch`
- [Morpho-VITS](entities/voice-models/morpho-vits.md) — morphology-aware VITS — `tts, watch`
- [Corrective Forcing](entities/voice-models/corrective-forcing.md) — generative speech enhancement — `voice, watch`
- [WorldCrafter](entities/models/worldcrafter.md) — 3D-aware video world model — `video, world-model, watch`
- [VideoGen-Agent](entities/models/videogen-agent.md) — reinforced video generation agents — `video, watch`
- [VideoX-Qwen](entities/models/videox-qwen.md) — instruction video editing — `video, editing, watch`
- [QuantWM](entities/models/quantwm.md) — 2-bit KV cache quantization — `quantization, video, watch`
- [Speaker unlearning (ZS-TTS)](entities/voice-models/speaker-unlearning-zs-tts.md) — opt-out voice suppression — `voice, privacy, watch`
- [EmphTTS](entities/voice-models/emphtts.md) — emphasis RL TTS — `voice, tts, watch`
- [MotionSpec](entities/models/motionspec.md) — spectral motion supervision — `video, watch`
- [AR video memory](entities/models/ar-video-memory.md) — bounded-context AR memory — `video, world-model, watch`
- [PointCast](entities/models/pointcast.md) — point-set manipulation WM — `world-model, watch`
- [Code Plans Diffusion Renders](entities/models/code-plans-diffusion-renders.md) — open-ended world modeling — `world-model, watch`
- [ComplexSync](entities/lipsync/complexsync.md)
- [FlowAct-R2](entities/lipsync/flowact-r2.md) — streaming talking avatar + agent planning — `lipsync, persona, watch`
- [SEmoEdit](entities/voice-models/semoedit.md) — speech flow editability — `voice, tts, watch`
- [DynaTokens](entities/models/dynatokens.md) — test-time camera video dynamics — `video, watch`
- [GeoVerse](entities/models/geoverse.md) — geometric latent NVS — `video, nvs, watch`
- [RefGAP reference attention editing](concepts/refgap-reference-attention-editing.md) — diffusion visual editing — `editing, concept`
- [DyMD](entities/models/dymd.md) — video WM distillation — `video, watch`
- [TemplateCraft](entities/persona-ops/templatecraft.md) — agentic templates — `persona-ops, watch`
- [Heterogeneous attention video](entities/models/heterogeneous-attention-video.md) — efficient video — `video, watch`
 — complex-scenario lip sync — `lipsync, watch`
- [Not Quite My Tempo](entities/lipsync/not-quite-my-tempo.md) — VA-aware lip-sync dubbing — `lipsync, watch`
- [ViRDM](entities/models/virdm.md) — few-step causal video — `video, watch`
- [Looped flow-matching TTS](entities/voice-models/looped-flow-matching-tts.md) — recurrent flow TTS — `tts, watch`
- [AV-GRPO](entities/models/av-grpo.md) — joint AV diffusion RL — `video, audio, watch`
- [EditVoice](entities/voice-models/editvoice.md) — NAR ZS-TTS + editing — `voice, watch`
- [WanPE](entities/models/wanpe.md) — cinematic T2V prompt enhancement — `video, wan, watch`
- [MiniMax-H3 Reason Benchmark](entities/benchmarks/minimax-h3-reason.md) — omni-modal physical reasoning eval — `benchmark, watch`
- [MSR Video](entities/models/msr-video.md) — multi-subject reference for LTX video — `video, identity, watch`
- [Sound of Contact](entities/models/sound-of-contact.md) — force-aware video+audio manipulation — `video, audio, watch`

- [Temporal State Transport](entities/models/temporal-state-transport.md) — temporal state transport in video diffusion — `model, video, diffusion, watch`
- [Mask Forcing](entities/models/mask-forcing.md) — mask forcing for autoregressive video diffusion — `model, video, diffusion, watch`
- [Subject-aware attention video (DIAL)](entities/models/subject-aware-attention-video.md) — intrinsic subject-aware attention for multi-subject video; WATCH HIGH — `model, video, identity, watch`
- [Vidu S2](entities/models/vidu-s2.md) — real-time interactive and editable video; closed product, no clone — `model, video, product, watch`
- [HyperFrames (heygen-com/hyperframes)](entities/models/hyperframes.md) — Apache-2.0 CONFIRMED ~47k stars but ~402 MB SIZE-SKIP — `model, hyperframes, size-skip, watch`
- [MAI-Image-2.6 / GPT Image 2.5](entities/models/mai-image-2-6.md) — RSS-only teaser; 2x faster claim [TENTATIVE]; SIZE-SKIP weights — `model, t2i, closed-cloud, watch`
- [LongLive-Plug (NVIDIA once-for-all distillation LoRAs)](entities/models/longlive-plug.md) — Apache-2.0, ~2.7k stars; CFG + few-step + long-context LoRAs for Wan2.1-14B / Wan2.2-TI2V-5B / MiniMax-H3; weights in HF `Efficient-Large-Model/longlive-plug`; strongest 2026-09-30 adoption candidate — `video-generation, distillation, lora, wan, nvidia, apache-2-0, acceleration`

### Adapters (identity injection)

- [IP-Adapter (family — base, Plus, FaceID, FaceID-Plus-V2, FaceID-Portrait)](entities/adapters/ip-adapter.md) — Tencent ARC + h94; foundational SDXL/SD1.5 image-prompt + face adapter family — `adapter, identity-injection, image-prompt, sdxl, sd15` ⚠ stub
- [PuLID (PuLID, PuLID-FLUX-v0.9.1, PuLID-Flux II)](entities/adapters/pulid.md) — ByteDance "Pure and Lightning ID Customization"; modal 2026 FLUX face adapter — `adapter, identity-injection, pulid, flux` ⚠ stub
- [InstantID](entities/adapters/instantid.md) — InstantX dual-signal (face embedding + landmark ControlNet) SDXL identity adapter; more colour-stable than PuLID — `adapter, identity-injection, sdxl` ⚠ stub
- [ConsistentID](entities/adapters/consistentid.md) — TPAMI 2026 multi-image, attribute-decoupled SDXL adapter; fine-grained identity via per-region embeddings — `adapter, identity-injection, sdxl, tpami-2026` ⚠ stub
- [InfiniteYou](entities/adapters/infinite-you.md) — ByteDance FLUX-native identity adapter, ICCV 2025 Highlight; multi-aspect (cross-pose / cross-age) identity — `adapter, identity-injection, flux, iccv-2025` ⚠ stub
- [PhotoMaker V2](entities/adapters/photomaker-v2.md) — TencentARC SDXL stacked-ID adapter; aging / styling preservation niche — `adapter, identity-injection, sdxl, tencentarc` ⚠ stub
- [CharaConsist](entities/adapters/characonsist.md) — Murray-Wang ICCV 2025 training-free character consistency; attention-manipulation at inference, no LoRA / no adapter weights — `adapter, identity-injection, training-free, iccv-2025` ⚠ stub
- [CRAFT (ReFL LoRA, no composed targets)](entities/adapters/craft.md) — 10K ref+masks on FLUX.2-klein-9B; WATCH (no code) — `adapter, identity-injection, lora, flux, refl, watch`
- [FLUX.1 Redux](entities/adapters/flux-redux.md) — BFL image-variation / composition adapter; pairs with PuLID II as the dual-node identity-and-composition stack — `adapter, image-variation, flux, black-forest-labs` ⚠ stub
- [FLUX.1 Kontext](entities/adapters/flux-kontext.md) — BFL prompt-driven image-edit; canonical hair-override pass after PuLID; Character Turnaround Sheet LoRA backbone — `adapter, image-edit, flux, black-forest-labs` ⚠ stub
- [FLUX.2 Klein 9B face-swap workflow](entities/adapters/flux2-klein-9b-faceswap.md) — multi-pass NSFW pipeline using Klein 9B as post-generation face-swap engine; modal mitigation #3 for NSFW anatomy degradation — `adapter, face-swap, flux2, klein, nsfw-isolation` ⚠ stub
- [FLUX.2 Klein 9B MatchingPose LoRA](entities/adapters/flux2-klein-matchingpose.md) — Apache-2.0 mannequin-pose transfer LoRA for FLUX.2 Klein 9B; trigger `matchingpose9b`; smoke-test for repeatable persona master-frame poses — `adapter, lora, flux2, klein, pose-transfer`

(other expected adapters: Hyper LoRA, ACE-Plus, Mickmumpitz Consistent Character Creator)

### UIs (inference frontends)

- [ComfyUI (Inference UI)](entities/uis/comfyui.md) — open-source node-graph inference frontend; dominant local UI for SDXL, FLUX, Hunyuan, Wan, CogVideoX; extensible via custom nodes — `ui, inference-frontend, comfyui, node-graph, open-source, extensible`
- [Automatic1111 / A1111 SDXL WebUI](entities/uis/automatic1111.md) — original Stable Diffusion WebUI fork; SDXL, FLUX support via community patches — `ui, inference-frontend, sd, sdxl, webui` ⚠ stub
- [Forge](entities/uis/forge.md) — performance-optimized A1111 fork; SDXL + FLUX with VRAM efficiency patches — `ui, inference-frontend, forge, performance, sdxl, flux` ⚠ stub
- [InvokeAI](entities/uis/invokeai.md) — creative-focused UI with unified canvas workflow — `ui, inference-frontend, invokeai, creative` ⚠ stub
- [SwarmUI](entities/uis/swarmui.md) — multi-user collaborative generation UI; model management focus — `ui, inference-frontend, swarmui, multi-user` ⚠ stub
- [Fooocus (GPL-3.0 SD UI)](entities/uis/fooocus.md) — lllyasviel Gradio SD UI; GPL steal-patterns-only, not deploy — `ui, gpl, reference-only` ⚠ stub

### Custom nodes

- [ComfyUI-Impact-Pack](entities/custom-nodes/impact-pack.md) — face/hand detection + detailer suite; ADetailer equivalent for ComfyUI; YOLO+SAM detectors → secondary KSampler re-pass; canonical for two-pass post-processing and persona face-seam repair — `comfyui, custom-node, detailer, face-detection, inpainting, post-processing` ⚠ stub
- [ComfyUI-Angelo](entities/custom-nodes/comfyui-angelo.md) — FLUX.2 Klein click-to-refine + smart inpaint in one node; Phase-0 GO smoke-test — `comfyui, custom-node, flux2, klein, interactive-editing`
- [ComfyUI-MCP](entities/custom-nodes/comfyui-mcp.md) — agent-native MCP control plane for ComfyUI; Phase-0 WATCH — `comfyui, mcp, agent, claude-code`
- [ComfyUI-BMAB](entities/custom-nodes/bmab.md) — Grounding-DINO-based hand/limb repair; open-vocab targeting via text prompts; FLUX-compatible; pairs with Impact-Pack (faces) for full-body persona workflows — `comfyui, custom-node, post-processing, hand-repair, limb-repair, grounding-dino` ⚠ stub
- (additional expected: ComfyUI_OmniConsistency, Wan SVI 2 Pro FLF, HunyuanVideo Lora Block Edit, ColorMatch / ColorPeel, ComfyUI Manager)

### Training tools

- [Kohya sd-scripts](entities/training-tools/kohya-sd-scripts.md) — canonical CLI training suite (kohya-ss); SD1.5/SDXL/Pony/Illustrious/NoobAI/FLUX/Hunyuan/Wan via Musubi sibling project — `training-tool, lora-training, sdxl, flux, hunyuan` ⚠ stub
- [ai-toolkit (Ostris)](entities/training-tools/ai-toolkit.md) — FLUX-first Python trainer, YAML config, Modal/Replicate hosted-trainer bridge; canonical FLUX.1/FLUX.2/Wan 2.2 LoRA path — `training-tool, lora-training, flux, wan, modal` ⚠ stub
- [Heretic (abliteration CLI)](entities/training-tools/heretic.md) — automatic LLM refusal-vector removal; AGPL-3.0; REFERENCE for TE surgery — `training-tool, abliteration, de-censoring, llm`
- [OneTrainer](entities/training-tools/onetrainer.md) — GUI-first Tk trainer with the strongest 8 GB VRAM FLUX recipe; native DoRA support — `training-tool, lora-training, gui, 8gb-vram` ⚠ stub
- [kohya_ss GUI (bmaltais)](entities/training-tools/kohya-ss-gui.md) — Gradio frontend wrapping kohya sd-scripts; the most-installed LoRA-trainer GUI in the 2024-2026 community; SDXL-popular, FLUX support tracking sd-scripts — `training-tool, lora-training, gui, kohya-ss, bmaltais` ⚠ stub
- [Musubi Tuner](entities/training-tools/musubi-tuner.md) — kohya-ss video-LoRA sibling for Hunyuan / Wan 2.2 dual-expert / LTX; uv packaging, RAM-offload knobs — `training-tool, lora-training, video-lora, kohya, hunyuan, wan` ⚠ stub
- [FluxGym](entities/training-tools/fluxgym.md) — Cocktailpeanut Pinokio FLUX-only GUI; lowest-friction beginner FLUX trainer; bundles low-VRAM FP8/Q recipes — `training-tool, lora-training, gui, fluxgym, flux, 8gb-vram` ⚠ stub

(other expected training tools: Diffusion-Pipe-UI, Diffusers fine-tune, Replicate ostris trainer)

### Marketplaces

- [Fanvue (Platform)](entities/marketplaces/fanvue.md) — premier platform for 100% AI-generated creators in 2026; $500M+ payouts, 85% revenue split, Manager Accounts for agencies ⚠ stub
- [CivitAI (Model Marketplace)](entities/marketplaces/civitai.md) — dominant community model marketplace for SD/FLUX/Pony; LoRAs, checkpoints, de-censoring models; takedown enforcement risks — `marketplace, model-hosting, community, civitai, nsfw, lora`

### Hardware

- [Mac Studio (Hardware)](entities/hardware/mac-studio.md) — M-series Apple Silicon with Unified Memory Architecture; up to 192GB–512GB unified memory; critical enabler for local large-model inference ⚠ stub
- [GPU & Hardware Guide](entities/hardware/gpu-guide.md) — VRAM tiers (8/12-16/24 GB), quantization formats (FP8/GGUF/Nunchaku), Apple Silicon viability, cloud fallback strategy — `hardware, gpu, vram, quantization, apple-silicon, nvidia`

### Persona-ops tools

- [Postiz (open-source AI-integrated scheduler)](entities/persona-ops/postiz.md) — modal 2026 SFW persona scheduler; $29/mo or self-host free; AI content gen, 400+ integrations, webhook-driven for n8n orchestration; displaced Buffer/Later/Hypefury for technical operators — `persona-ops, scheduling, posting, automation, open-source, ai-integrated`
- [SillyTavern (NSFW DM frontend + RAG + TTS bridge)](entities/persona-ops/sillytavern.md) — de-facto NSFW DM frontend; character cards + lorebooks + RAG + 128K context + MiniMax TTS; runs Qwen 3 / Mistral 3 / Llama 4 locally because hosted LLMs (GPT-5.4 / Gemini 3.1 Pro / Claude 4.6) are NSFW-hostile in 2026 — `persona-ops, dm-automation, llm-frontend, rag, tts, local-llm`
- [Fish-Speech S2 Pro (open-source zero-shot voice cloning)](entities/persona-ops/fish-speech.md) — TTS-Arena2 leader May 2026; zero-shot from 10-30s reference audio; 50+ emotion tags; the open-source replacement for ElevenLabs in NSFW persona-ops — `persona-ops, voice-cloning, tts, fish-speech, open-source, zero-shot`
- [n8n (self-hosted orchestration)](entities/persona-ops/n8n.md) — modal 2026 orchestration layer for persona-ops; visual workflow + 400+ integrations + AI agent nodes; self-host for data sovereignty vs Make/Zapier; ties together LLM + voice + image-gen + scheduling — `persona-ops, orchestration, n8n, automation, self-hosted, workflow-engine`
- [DeLive — system-audio capture + ASR for persona voice sync](entities/persona-ops/delive.md) — Apache-2.0 desktop app capturing local system audio + 12 ASR backends + 60+ languages; real-time TTS-output-to-text audit trail for persona voice synchronization — `persona-ops, asr, voice-sync, apache-2-0, mcp-server` ⚠ stub
- [MoneyPrinter — MIT short-form video automation](entities/persona-ops/moneyprinter.md) — MoviePy-based YouTube Shorts/TikTok automation; MIT-licensed (license-corrected from phantom AGPL-3.0); candidate for n8n content-calendar video rendering — `persona-ops, video-automation, short-form, mit-license` ⚠ stub
- [MoneyPrinterTurbo — MIT text-to-short-video generator](entities/persona-ops/moneyprinterturbo.md) — topic→captioned short-form clip; assembles stock footage + TTS + subtitles (editing lane, not a diffusion model); MIT but **SIZE-SKIP ~536 MB** → `wont_wire` — `persona-ops, video-automation, short-form, mit-license, size-skip`
- [EmpaAva — agentic 3D-avatar empathetic live chatbot](entities/persona-ops/empaava.md) — Apache Tri-Agent GS avatar; code cloned; NC third-party render — `persona-ops, avatar, 3d-gaussian, apache-2-0`
- [PersonaLive — real-time portrait animation for live avatars](entities/persona-ops/personalive.md) — GVCLab portrait animator; **Phase-0 CONDITIONAL-GO** (Apache-2.0, 12GB streaming, ComfyUI node) — `persona-ops, live-streaming, portrait-animation, real-time`

### Personas / accounts

- [Aitana Lopez (The Clueless Agency)](entities/personas/aitana-lopez.md) — most-documented Tier 1 AI persona; Clueless Agency Barcelona (Rubén Cruz + Diana Núñez Morales); fitness/gaming niches; IG → Fanvue funnel; €3K/mo (late 2023) → $20K+/mo (May 2026); hybrid generation + Photoshop compositing + Arcads video; second persona Maia demonstrates roster scaling — `persona, case-study, ai-influencer, clueless-agency, fanvue, brand-partnerships`

### Voice models

- [CosyVoice 2 (FunAudioLLM / Alibaba Tongyi)](entities/voice-models/cosyvoice2.md) — Apache 2.0 streaming zero-shot voice clone (0.5B); bidirectional flow matching, ~150 ms first-packet latency; sibling to Fish-Speech as the low-latency Eastern Vanguard TTS — `voice-cloning, tts, streaming-tts, alibaba, cosyvoice, apache-2-0, eastern-vanguard, zero-shot`
- [Confucius4-TTS (NetEase Youdao)](entities/voice-models/confucius4-tts.md) — 14-lang cross-lingual zero-shot TTS; 3s ref no transcript; Phase-0 CONDITIONAL-GO — `voice-cloning, tts, multilingual, netease, apache-2-0, eastern-vanguard` ⚠ stub
- [Kokoro-82M (Hexgrad / StyleTTS2-derived TTS)](entities/voice-models/kokoro.md) — Apache 2.0 lightweight TTS (82M, StyleTTS2-LJSpeech base); no voice cloning (preset voices only); TTS engine inside voicemode MCP for Claude Code bidirectional voice; Core ML accelerated on M-series — `tts, voice-models, kokoro, hexgrad, apache-2-0, styletts2, lightweight-tts, no-voice-cloning, m-series-mac`
- [IndexTTS-2 (Bilibili Index zero-shot TTS with emotion + duration control)](entities/voice-models/indextts-2.md) — ~1.7B, zero-shot voice clone + explicit emotion + duration control; ICASSP-2025 lineage; positioned as the "control surface" complement to Fish-Speech (highest emotion) and CosyVoice2 (lowest latency) — `voice-cloning, tts, indextts, bilibili, zero-shot, emotion-control, duration-control, eastern-vanguard`
- [X-Translator (SJTU S2ST)](entities/voice-models/x-translator.md) — real-time speaker-aware speech-to-speech; CONDITIONAL-GO demo — `voice, translation, streaming`
- [Qwen3-TTS (Alibaba Qwen team multilingual TTS)](entities/voice-models/qwen3-tts.md) — Alibaba Qwen-team multilingual zero-shot voice clone; Apache-2.0-style weights expected (verify per release); positioned as Alibaba/CosyVoice2's sibling line for production multilingual persona DMs — `voice-cloning, tts, qwen, alibaba, multilingual, zero-shot, eastern-vanguard`
- [Qwen-Audio-3.0-TTS (hosted Flash/Plus)](entities/voice-models/qwen-audio-3-tts.md) — DashScope API-only; #1 AA claims; SKIP local NSFW path — `voice-cloning, tts, hosted-api, alibaba`
- [supertonic.embed (style-vector inversion)](entities/voice-models/supertonic-embed.md) — recover SupertonicTTS styles; CONDITIONAL CUDA research — `voice-cloning, tts, style-vector`
- [Qwen-Audio-3.0-Gen-Preview (unified audio DiT)](entities/voice-models/qwen-audio-3-gen.md) — speech+music+SFX hosted preview; SKIP local — `audio-gen, qwen, hosted-preview`
- [DAIEN-TTS](entities/voice-models/daien-tts.md) — environment-aware F5 extension; WATCH — `voice-cloning, tts, f5-tts, watch`
- [GROW TTS RL](entities/voice-models/grow-tts.md) — group-relative flow-matching RL; WATCH — `voice-cloning, tts, rl, watch`
- [SemBridge](entities/voice-models/sembridge.md) — semantic-token anchoring for continuous-latent AR TTS/SVS; WATCH (skeleton) — `voice-cloning, tts, continuous-latent, watch`
- [Phoenix TTS (Didi flow-matching speech tokenization)](entities/voice-models/phoenix-tts.md) — tokenizer+FM joint training; zero-shot TTS+VC; WATCH (no code) — `voice-cloning, tts, flow-matching, watch`
- [VoiceChat-TTS (NVIDIA streamable TTS)](entities/voice-models/voicechat-tts.md) — LLM token stream + barge-in, no KV reset; WATCH (518 MB NeMo + OpenMDW 11B) — `voice-cloning, tts, streaming, nvidia, watch`
- [EmoSay (text-to-emotional-speech for XR)](entities/voice-models/emosay.md) — affective TTS for extended reality; WATCH (no code) — `voice-cloning, tts, expressive, watch`
- [FireRedTTS3 (Xiaohongshu continuous AR + Instruct edit)](entities/voice-models/fireredtts3.md) — 24 langs / 21 ZH dialects; Apache-2.0 code cloned 1.5 MB; research-disclaimer cloning; weights not fetched — `voice-cloning, tts, speech-editing, watch`
- [FireRedAudio (unified 9B audio LM)](entities/voice-models/fireredaudio.md) — understand + generate; Apache-2.0 cloned ~8.7 MB; weights not fetched — `voice-cloning, tts, audio-lm, watch`
- [X2Streaming-TTS (causal token-level streaming)](entities/voice-models/x2streaming-tts.md) — commitment + speech-state inheritance; Qwen3-TTS backbone; repo 404 — `voice-cloning, tts, streaming, watch`
- [FastThaiG2P (AWS Thai G2P phonemizer)](entities/voice-models/fastthaig2p.md) — sub-ms IPA/Kokoro phonemization; Apache-2.0 13 MB; CONDITIONAL (Thai persona) — `tts, g2p, thai, voice, apache-2-0`
- [Nemotron-Labs-Audex (NVIDIA unified audio-text LLM)](entities/voice-models/nemotron-audex.md) — unified TTS/ASR/TTA/speech-to-speech MoE; Phase-0 REFERENCE (NVIDIA noncommercial license) — `voice-cloning, tts, nvidia, audex, unified-llm, moe`
- [speech-swift (Soniqo Apple Silicon speech toolkit)](entities/voice-models/speech-swift.md) — MLX/CoreML ASR+TTS; CosyVoice/Qwen3-TTS/Fish S2; Phase-0 WATCH — `voice-cloning, tts, apple-silicon, mlx, apache-2.0`
- [MoWorld (Moxin Flash World Model)](entities/models/moworld.md) — real-time 50 FPS world model; open weights pending — `world-model, video, flash, moxin`
- [M4V (Meituan Multimodal Mamba T2V)](entities/models/m4v.md) — MM-DiM efficiency fork of PyramidFlow/Wan2.1; Phase-0 WATCH — `model, video, mamba, meituan, efficient-inference`
- [VideoRAE (VFM representation autoencoder)](entities/models/videorae.md) — frozen VFM → generation latents; V-RAE (2608.13556) follow-up folded in; WATCH — `model, video, vae, tokenizer`
- [Avatar-Forever (PolyU + ByteDance real-time infinite avatars)](entities/models/avatar-forever.md) — decoupled parallel training + ForeverCache; WATCH (no code/SPDX) — `model, avatar, lipsync, video, streaming`
- [XYZFlow (multidimensional shortcut flows for efficient T2I)](entities/models/xyzflow.md) — temporal+spatial scaling; 7.2-8.5× speedups; WATCH (no SPDX) — `model, t2i, flow-matching, efficiency`
- [Agentic I2V adherence (Google — agentic self-improvement for I2V)](entities/models/agentic-i2v.md) — mLLM prompt opt + Bayesian seed/CFG search; WATCH (no code) — `model, i2v, agentic, prompt-optimization`
- [ForgeWM (few-step causal action-conditioned WM)](entities/models/forgewm.md) — Wan2.1-1.3B / Matrix-Game 2; 1/2/4-step students; Apache-2.0 code cloned — `model, world-model, video, distillation, watch`
- [SQuad (Wan 2.2 5B sub-quadratic attention distill)](entities/models/squad.md) — O(n√n) + DMD2; VBench 83.08→83.20; 100→6 NFE; WATCH (no code) — `model, video, wan, attention, distillation, watch`
- [SparsePR (training-free sparse attention)](entities/models/sparsepr.md) — partition support + residual reconstruct; Apache-2.0 cloned 7.0 MB; H100/Linux deferred — `model, video, sparse-attention, apache-2-0, watch`
- [Stream4D (4D-consistency streaming AR video)](entities/models/stream4d.md) — 4D reconstruction reward + motion prior; project page only — `model, video, streaming, watch`
- [4DStreamCtrl (online 4D streaming control)](entities/models/4dstreamctrl.md) — Tencent Hunyuan interactive streaming; project page only — `model, video, streaming, 4d-control, watch`
- [AESR (agentic enhancement + semantic repair ID T2V)](entities/models/aesr.md) — closed-API playbook loop; no SPDX — `model, video, identity, watch`
- [InfinityEdit (edit-ignition adapter for unbounded streams)](entities/models/infinityedit.md) — Apache-2.0 cloned; Helios weights not fetched — `model, video, editing, streaming, watch`
- [DreamX-Creator (native 2K audio-video)](entities/models/dreamx-creator.md) — Apache-2.0 stub cloned; weights TBD — `model, video, audio, av, watch`
- [RIFT (AI video detection)](entities/models/rift.md) — Apache-2.0 cloned ~222 MB — `model, detection, video, watch`
- [Ready to Speak (TTS-friendly LLM)](entities/voice-models/ready-to-speak.md) — pre-TTS alignment — `voice-model, tts, watch`
- [MeRoPE (camera RoPE video)](entities/models/merope.md) — metric camera embedding — `model, video, camera, watch`
- [Gaussian Core LoRA (concept erasure)](entities/adapters/gaussian-core-lora.md) — distribution-aware erasure — `adapter, lora, watch`
- [CameraEditor (camera image edit)](entities/models/cameraeditor.md) — video-prior sequential edit — `model, editing, watch`
- [H3-World (language world control)](entities/models/h3-world.md) — null SPDX repo; paper-only — `model, world-model, watch`
- [RASA (cross-identity character animation)](entities/models/rasa.md) — spatial-motional priors; Apache-2.0 cloned ~191 MB — `model, video, animation, watch`
- [LayerRecall (long-horizon video memory)](entities/models/layerrecall.md) — state-conditioned memory router; paper-only — `model, video, memory, watch`
- [NoisEasier (T2V noise optimization)](entities/models/noiseasier.md) — test-time initial-noise search; project page — `model, video, t2v, watch`
- [Identity LCD face synthesis](entities/models/identity-lcd-face.md) — MIT cloned ~252 MB REFERENCE — `model, face, identity, watch`
- [CAER (world-model reweighting)](entities/models/caer.md) — causal action-effect reweighting; project page — `model, world-model, watch`
- [GeoNeXt (geometry from video gen)](entities/models/geonext.md) — depth/normal via video gen; project page — `model, video, geometry, watch`
- [VATIX (video diffusion scaling)](entities/models/vatix.md) — driving scaling laws; null SPDX — `model, video, scaling-law, watch`
- [JoyAI-Echo-1.5 (long-horizon AV)](entities/models/joyai-echo.md) — cross-shot memory + 6-DoF world; LTX-2 Community License not cloned — `model, video, audio-visual, watch`
- [ChebBooster (Chebyshev DiT extrapolation)](entities/models/chebbooster.md) — MIT cloned ~5 MB; training-free timestep skip — `model, dit, acceleration, mit, watch`
- [Next-scale face NVS](entities/models/next-scale-face-nvs.md) — Meta/EPFL multi-view face AR; no code — `model, face, novel-view, watch`
- [FixAnything (3D render refine via video priors)](entities/models/fixanything.md) — 3DGS/NeRF/mesh cleanup; project page only — `model, video, 3dgs, watch`
- [JFSnet / Unwarping the Lens (video glasses removal)](entities/models/jfsnet-unwarping-lens.md) — physics-grounded glasses-off; identity-preserving; no public code — `model, video, glasses-removal, watch`
- [LinCa (learnable decomposed feature caching)](entities/models/linca.md) — invertible cache; 5–7× claimed on FLUX/Qwen-Image/Hunyuan; GH stub no SPDX — `model, caching, diffusion, watch`
- [EditBridge (UHR diffusion-bridge image editor)](entities/models/editbridge.md) — LR-edit→HR conditioned on original HR; project page only — `model, image-editing, qwen, watch`
- [ZipL-Dialog (latent flow-matching dialog TTS)](entities/voice-models/zipl-dialog.md) — multi-minute multi-speaker; WATCH — `voice-cloning, tts, dialog`
- [AutoSIFT (category style-infilling TTS)](entities/voice-models/autosift.md) — ASI style surgery; WATCH — `voice-cloning, tts, style-control`
- [VGIF-Score / VGIF-Bench](entities/benchmarks/vgif-score.md) — diagnostic video instruction eval; placeholder repo — `benchmark, video-generation, evaluation`
- [PersonaShot (person-centric multi-shot narrative continuity)](entities/benchmarks/personashot.md) — ~1000 segments / 16 physical+affective+cinematic metrics; WATCH — `benchmark, video, persona, multi-shot, watch`
- [D2DF (one-step video object removal)](entities/models/d2df.md) — CogVideoX-5B-I2V; Apache code clone; weights deferred — `model, video-editing, apache-2-0`
- [MeanFlowNFT (forward-process RL)](entities/models/meanflownft.md) — MeanFlow NFT RL; Wan branch WIP — `model, meanflow, rl, apache-2-0`
- [TAMF-VTON (mask-free VTON)](entities/models/tamf-vton.md) — paper-only WATCH — `model, virtual-try-on, watch`
- [Dialogs RU speech corpus](entities/datasets/dialogs-russian-speech.md) — Russian studio dialog; REFERENCE — `dataset, speech, russian`
- [RW-Voice-EQ Bench (Hume)](entities/benchmarks/rw-voice-eq-bench.md) — real-world voice EQ Space — `benchmark, voice, hume`
- [F5-TTS (SWivid CFM non-autoregressive TTS)](entities/voice-models/f5-tts.md) — ~336M conditional flow-matching non-AR TTS; English-strong; code MIT / weights likely CC-BY-NC (research-restricted) — research baseline / English-prototyping pick — `voice-cloning, tts, f5-tts, swivid, cfm, non-autoregressive, english, cc-by-nc-likely`
- [Chatterbox (Resemble AI MIT-licensed TTS with PerTH watermark)](entities/voice-models/chatterbox.md) — ~500M MIT-licensed zero-shot voice clone (code + weights both MIT); PerTH watermarking built-in; cleanest commercial license in the voice-clone tier; smaller emotion tag surface than Fish-Speech — `voice-cloning, tts, chatterbox, resemble-ai, mit-license, perth-watermark, zero-shot`
- [MaskGCT (Amphion CMU masked-decode TTS)](entities/voice-models/maskgct.md) — ~1.1B masked-decode non-autoregressive TTS; multi-speaker strong; CC-BY-NC weights likely (research-restricted); Amphion (CMU) academic flagship — research/multi-speaker specialist — `voice-cloning, tts, maskgct, amphion, cmu, masked-decoding, non-autoregressive, cc-by-nc-likely`
- [XTTS-v2 (Coqui — legacy 6-second-clone TTS)](entities/voice-models/xtts-v2.md) — Mozilla TTS lineage; 6-second zero-shot voice clone; Coqui Public Model License (non-commercial); company shut down 2024 — legacy reference, displaced by Fish-Speech / Chatterbox for active build-track — `voice-cloning, tts, xtts, coqui, legacy, non-commercial-license, mozilla-tts-lineage`
- [Dia (Nari Labs — dialogue-focused open-weights TTS)](entities/voice-models/dia.md) — 1.6B dialogue-tuned TTS; two-speaker tag + nonverbal sound markers + ⓘ-emotion tags; Apache-2.0-likely weights (verify); Korean-startup release; specialist for podcast / multi-character DM scenes — `voice-cloning, tts, dia, nari-labs, dialogue-tts, apache-2-0-likely, multi-speaker`
- [Bark (Suno — text-to-audio generative transformer, legacy)](entities/voice-models/bark.md) — MIT-licensed generative audio (multilingual TTS + nonverbal sounds + simple music); April 2023 Suno research drop that became the lineage anchor for Suno cloud — legacy reference, displaced by Fish-Speech / CosyVoice2 / Chatterbox on quality — `text-to-audio, tts, bark, suno, mit-license, generative-audio, nonverbal, legacy`
- [ElevenLabs (closed SaaS — Flash v2.5 SFW leader, NSFW-banned)](entities/voice-models/elevenlabs.md) — closed SaaS, SFW voice-cloning leader; Flash v2.5 + Multilingual v2 + Turbo tiers; **NSFW banned** + audio-classifier detection + account termination on detection + Vacker v ElevenLabs right-of-publicity precedent — dead-end for NSFW persona-ops, useful only for SFW parallel brands — `tts, voice-cloning, elevenlabs, closed-source, saas, nsfw-banned, vacker-precedent, sfw-leader, right-of-publicity`
- [BareWave (Tongyi — waveform-native TTS)](entities/voice-models/barewave.md) — Alibaba Tongyi direct text-to-wave flow-matching TTS; zero-shot cloning without vocoder at inference; weights pending release — `voice-cloning, tts, waveform-native, flow-matching, alibaba, tongyi` ⚠ stub

- [Direction-Following TTS](entities/voice-models/direction-following-tts.md) — voice-impression-guided pseudo triplets; paper only — `tts, voice, watch`
- [KABURI-TTS (llm-jp)](entities/voice-models/kaburi-tts.md) — activity-conditioned Japanese two-party TTS; Apache-2.0 cloned 65 MB — `tts, voice, japanese, watch`
- [Deterministic Prompting TTS](entities/voice-models/deterministic-prompting-tts.md) — speaker-stable low-resource Greek TTS; paper only — `tts, voice, low-resource, watch`
- [Seeing the Voice](entities/voice-models/seeing-the-voice.md) — Deaf-centric participatory TTS design; ASSETS 2026 — `tts, voice, accessibility, watch`
- [EmoRES-TTS (Meta FAIR training-free emotion steering)](entities/voice-models/emores-tts.md) — shared/residual steering-vector decomposition; lambda_r=3 / alpha=5; IEMOCAP rank corr 22.00→48.13 (IndexTTS-2) and 39.13→52.10 (CosyVoice2) — but **CC BY-NC 4.0** → `wont_wire` for commercial persona work — `voice-cloning, tts, emotion, activation-steering, cc-by-nc, reference-only`

### Lipsync

- [LatentSync (ByteDance audio-conditioned latent diffusion lipsync)](entities/lipsync/latentsync.md) — end-to-end SD-VAE + Whisper + SyncNet supervision; v1.6 at 512×512; quality-first batch-processing pick for hero-shot Reels/Fanvue talking-head — `lipsync, latent-diffusion, bytedance, audio-conditioned, syncnet, eastern-vanguard`
- [MuseTalk (Tencent Lyra Lab latent-inpainting lipsync)](entities/lipsync/musetalk.md) — single-step latent-space inpainting (NOT diffusion) for 30+ FPS real-time talking-head; MIT; pairs with MuseV; 256×256 face region; canonical real-time-DM / batch-throughput pick — `lipsync, latent-inpainting, tencent, lyra-lab, real-time, mit-license, eastern-vanguard`
- [Wav2Lip (Rudrabha — GAN-based sync-accuracy lipsync baseline)](entities/lipsync/wav2lip.md) — 2020 IIIT-H SyncNet-supervised GAN baseline; **research-only weights** on original repo (license blocker for monetized use); 96×96 face region; sync-accuracy + lowest VRAM + widest tutorials — Easy-Wav2Lip / Wav2Lip-HD forks for friendlier setup — `lipsync, gan, wav2lip, syncnet, rudrabha, lipsync-baseline, dubbing, research-restricted`
- [SadTalker (OpenTalker single-image talking-head with 3DMM)](entities/lipsync/sadtalker.md) — CVPR 2023 single-portrait + audio → talking-head with audio-driven head motion (ExpNet + PoseVAE + 3DMM); no source video needed; the canonical photo-to-talking-video pick when only a still exists — `lipsync, talking-head, single-image-animation, sadtalker, opentalker, 3dmm, expnet, cvpr-2023, photo-to-video`
- [LivePortrait (Kuaishou KwaiVGI — premium single-image portrait animation)](entities/lipsync/liveportrait.md) — ECCV 2024 implicit-keypoint portrait animation; stitching module + eye/mouth retargeting + cross-identity transfer; MIT (verify) ; 512×512 output; premium-quality sibling to SadTalker for single-image animation when sharper visual fidelity matters — `lipsync, portrait-animation, single-image, liveportrait, kuaishou, kwaivgi, stitching-retargeting, premium-quality, implicit-keypoint`
- [AnyTalk (KAIST 3D blendshape speech animation)](entities/lipsync/anytalk.md) — video-diffusion CsF + blendshape uplift; no character anim data; AnyTalkRT 110 FPS reported; WATCH (project page only) — `lipsync, 3d, blendshape, video-diffusion, watch`
- [DynaForcing (streaming avatar Self-Forcing fix)](entities/lipsync/dynaforcing.md) — restores visemes after distillation collapse; 45.2 FPS claimed; WATCH HIGH paper-only — `lipsync, avatar, streaming, self-forcing, watch`
- [EfficientSync (deformation reference-texture lipsync)](entities/lipsync/efficientsync.md) — Dynamic Texture Mixer; 166 FPS claimed; WATCH HIGH project-page only — `lipsync, real-time, deformation, watch`

- [TBDub (TaoLive AIGC production dubbing)](entities/lipsync/tbdub.md) — X-Dub baseline + production post-training + task-aware distillation; Apache-2.0 clone DONE, pointers only in checkpoints/ — `lipsync, dubbing, production, watch`

### Music models

- [ACE-Step (ACE Studio + StepFun open-source music foundation)](entities/music-models/ace-step.md) — Apache 2.0, 3.5B; diffusion + Sana DCAE + linear transformer; full songs in <2s on A100 / <10s on RTX 3090; v1.5 adds Mac/AMD/Intel; **modal 2026 local music gen for persona ops** (Apache 2.0 clean for monetized content) — `music-generation, text-to-music, diffusion, ace-step, stepfun, apache-2-0, dcae, eastern-vanguard`
- [MusicGen (Meta FAIR / AudioCraft text + melody-conditioned LM)](entities/music-models/musicgen.md) — autoregressive transformer over EnCodec tokens; sizes 300M/1.5B/3.3B + melody/style variants; **code MIT but weights CC-BY-NC 4.0** → research-only for monetized persona content; melody-conditioning is unique vs ACE-Step — `music-generation, melody-conditioned, meta, audiocraft, encodec, cc-by-nc-4-0, non-commercial-weights`
- [Suno (closed cloud — best-in-class song generation, ToS-risk for NSFW)](entities/music-models/suno.md) — Suno AI closed-cloud full-song-with-vocals (text + lyrics → 3-4+ min track); SFW-segment leader May 2026; **NSFW ToS-restricted** + audio-fingerprint detection + ongoing RIAA litigation — three blockers prevent NSFW persona-ops use; Bark MIT lineage anchor — `music-gen, song-generation, suno, suno-v4, closed-cloud, saas, lyrics-conditioned, tos-restricted`
- [Udio (closed cloud — top-tier music generation, web-only)](entities/music-models/udio.md) — ex-Google DeepMind closed-cloud full-song-with-vocals; Suno's closest rival; perceived edge on production polish + complex genre; same blockers as Suno (ToS NSFW + RIAA co-defendant + watermarking expected) — dead-end for NSFW persona-ops — `music-gen, song-generation, udio, closed-cloud, web-only, lyrics-conditioned, tos-restricted, suno-rival`

### SFX/foley models

- [Stable Audio Open 1.0 (Stability AI text-to-audio for SFX, foley, short loops)](entities/sfx-models/stable-audio-open.md) — 1.21B latent-diffusion + T5; up to 47s stereo @ 44.1 kHz; Stability Community License (commercial free <$1M ARR); CC-licensed training corpus; dual-use Layer 3+4 (short music + foley) — `sfx-generation, foley, text-to-audio, stable-audio, stability-ai, latent-diffusion, t5-encoder, cc-licensed-training, stability-community-license`
- [AudioLDM (CVSSP Surrey — first text-to-audio latent diffusion)](entities/sfx-models/audioldm.md) — ICML 2023 pioneer LDM-for-audio; AudioLDM 2 adds GPT-2 prompt conditioner + AudioMAE for broader cross-modal coverage (speech + SFX + music); 16 kHz output; CC-BY-NC weights likely (research-restricted); the academic precursor to Stable Audio Open / Tango 2 — `sfx-generation, text-to-audio, audioldm, latent-diffusion, cvssp, surrey, icml-2023, non-commercial-weights`
- [Tango 2 (Declare-Lab — instruction-tuned text-to-audio with DPO)](entities/sfx-models/tango-2.md) — Declare-Lab SUTD FLAN-T5 + LDM with DPO on Audio-Alpaca; best text-prompt alignment of the SFX layer for instruction-style prompts; outperforms AudioLDM on smaller training data; 16 kHz, ~10s clips; CC-BY-NC-SA weights likely (research-restricted) — `sfx-generation, text-to-audio, tango-2, declare-lab, sutd, flan-t5, dpo, instruction-tuned`
- [Audio-Omni (SIGGRAPH 2026 — unified audio understanding + generation + editing)](entities/sfx-models/audio-omni.md) — research-future unified audio model spanning sound + music + speech across understanding / generation / editing; horizon-tracking entry for if/when training-data + license clarify into a build-track option; not currently usable — `sfx, text-to-audio, audio-omni, unified-audio, siggraph-2026, research-future, sound-music-speech-unified`
- [MiDashengLM-Gen (Xiaomi unified audio-scene generation)](entities/sfx-models/midashenglm-gen.md) — LLM + AR flow matching over 768-dim latents; GO code (Apache-2.0) / 11 GB weights WATCH — `sfx, text-to-audio, unified, speech, music, watch`
- [VoxAudio (speech-in-soundscape vocalized audio)](entities/sfx-models/voxaudio.md) — causal AR flow matching, multi-reward NFT, VoxCorpus/VoxBench; WATCH (no repo) — `sfx, text-to-audio, speech, soundscape, flow-matching, watch`

---
- [voicebox — Local-First AI Voice Studio](entities/voicebox.md) — MIT local voice studio (MLX, MCP); **Phase-0 GO** — Fish-Speech alternative — `voice-cloning, tts, persona-ops`
- [OmniVoice — Zero-Shot Voice Cloning (REJECTED — license)](entities/omnivoice.md) — K93 reject: commercial license poison on `debpalash/OmniVoice-Studio`; K45 Apache-2.0 Adopt retracted — `voice-cloning, dead-end, license-blocker, k93`
- [Open-Generative-AI — Local-First Generative Media Platform](entities/open-generative-ai.md) — cross-wiki stub routed from ingest — `cross-wiki`

## Runbooks

Practical, printable guides for getting started — tracked in git (unlike `briefs/` which is gitignored).

- [Beginner's Guide — Zero to Posting](runbooks/beginner-guide-to-persona.md) — 7-phase walkthrough from bare metal to posting; companion to Model Selection & Workflow Builder — `beginner, guide, persona, setup, comfyui`
- [Day 1 Checklist — Friend's Start Pack](runbooks/day-1-checklist-for-friend.md) — morning image gen → afternoon OpenRouter video → evening marketing via SEO:GEO wiki cross-links — `day-1, checklist, friend, openrouter, video, marketing`
- [Z-Image Turbo GGUF — End-to-End Persona Operation Runbook](runbooks/zimage-setup-runbook.md) — local image gen, compliance (KYC/2257/LLC), platform matrix, 4-phase launch, GEO, OpenRouter chat automation, monetization — `z-image, gguf, comfyui, macos, setup-runbook, compliance, persona-ops, geo, openrouter`
- [RunPod ComfyUI Setup — Custom Nodes + Models Quickstart](runbooks/runpod-comfyui-setup.md) — RunPod-specific ComfyUI custom node install checklist, model download, restart gotchas, and verification — `runpod, comfyui, setup, custom-nodes, 4090, cloud-gpu, quickstart`
- [RunPod unified gen stack — deploy anytime](runbooks/runpod-unified-gen-stack.md) — Quick start checklist, volume layout, GPU tiers, profiles A/B/C, ComfyUI + audio sidecars — `runpod, deployment, persona, video, audio, quickstart`
- [Local Mac image + uncensored director — M4 Air 16 GB profile](runbooks/mac-local-image-director.md) — zero-host-ToS local path: Draw Things + one SDXL checkpoint + Ollama abliterated Qwen3-8B; storage budget, 16 GB settings, director contract, what video cannot do — `mac, apple-silicon, draw-things, ollama, abliterated, sdxl, pony, local, storage`

---

## Concepts

| Page | Summary | Maturity |
|------|---------|----------|
| [Diversity collapse in distilled image and video generators](concepts/diversity-collapse-in-distilled-generators.md) | (added by wiki_finalize_batch) | draft |
| [Pixel-space video diffusion without a latent bottleneck](concepts/pixel-space-video-diffusion.md) | (added by wiki_finalize_batch) | draft |
| [JVT: Just Video Transformer Makes Pixel-Space Video Diffusion Simple (2611.18549)](sources/arxiv-jvt-pixel-space-video-diffusion-2611.18549.md) | (added by wiki_finalize_batch) | draft |
| [Restoring Diversity in Distilled Image and Video Generators by Probing Activations (2611.18550)](sources/arxiv-rediverse-diversity-collapse-2611.18550.md) | (added by wiki_finalize_batch) | draft |
| [Inkling 2 Mini — local multimodal VLM at ~20 GB (Apache-2.0)](entities/models/inkling-2-mini.md) | (added by wiki_finalize_batch) | draft |
| [Local inference runtimes — OpenVINO and minimind as reference, not dependency](concepts/local-inference-runtimes.md) | (added by wiki_finalize_batch) | draft |
| [MiniMax-H3 pose-transfer LoRA — permissive adapter, territorially restricted base (Context)](entities/models/minimax-h3-pose-transfer-lora.md) | (added by wiki_finalize_batch) | draft |
| [video-explainer — code-rendered explainer videos with local caption alignment (MIT)](entities/tools/video-explainer.md) | (added by wiki_finalize_batch) | draft |

- [ASR-roundtrip TTS evaluation limits (CDRD false negatives)](concepts/asr-roundtrip-tts-eval-limits.md) — ASR-roundtrip masks context-dependent reading errors; human-audited span-isolation protocol for persona-TTS QA — `tts, eval, asr-roundtrip, voice, methodology`
- [Iterative Self-Learning for expressive TTS labels](concepts/iterative-self-learning-expressive-tts.md) — Invert-Classify + ISL loop bootstraps prominence/emotion tags; Fish-Speech stays Layer-1 — `tts, expressive, semi-supervised, voice`
- [MLLM mid-generation semantic correction for T2V](concepts/mllm-mid-generation-video-correction.md) — training-free Supervisor + latent Assistant inside the sampler; not BiVidGen token-bridge — `video, mllm, training-free, inference`
- [Magnitude-Direction Decoupling (FM video)](concepts/magnitude-direction-decoupling.md) — cheap magnitude student + cached direction; not SQuad — `video, flow-matching, caching, acceleration`
- [Tuned diffusion sampling (OYS)](concepts/tuned-diffusion-sampling-oys.md) — Bayesian-optimize timesteps vs Align Your Steps — `sampling, diffusion, bayesian-optimization`
- [Capability-centric T2I data design](concepts/capability-centric-image-data.md) — three supervision engines + curriculum; Alibaba paper-only — `dataset, curriculum, t2i`
- [Understanding-generation gap](concepts/understanding-generation-gap.md) — unified models verify prompt-image mismatches that they themselves cause when generating; coined in UniReasoner — `llm, diffusion, evaluation, prompt-faithfulness`
- [Draft-Evaluate-Diffuse pipeline](concepts/draft-evaluate-diffuse-pipeline.md) — UniReasoner's three-stage approach: LLM samples discrete vision tokens, self-critiques, diffusion conditions on (p,d,e) — `llm, diffusion, vision-tokens, self-critique`
- [LLM as image-generation conditioning (encoder vs reasoner)](concepts/llm-as-image-conditioning.md) — four roles for LMs in T2I: frozen encoder → stronger encoder → front-end rewriter → universal reasoner — `llm, diffusion, conditioning, t2i-architecture`
- [Persona consistency methods (umbrella)](concepts/persona-consistency-methods.md) — four-axis taxonomy (synthesis / identity injection / multi-angle dataset / cross-base & video carry) and the modal 2026 production loop — `persona-consistency, methods, taxonomy, identity-injection`
- [Sidecar semantic story reuse (training-free consistency)](concepts/sidecar-semantic-story-reuse.md) — inference-time semantic reuse for character-consistent storytelling — `persona-consistency, video, training-free, watch`
- [LoRA / LyCORIS taxonomy](concepts/lora-taxonomy.md) — LoRA / LoCon / LoHA / LoKr / DoRA variant family; LoKr (factor=4) as 2026 character-isolation default; per-base optimiser recipes — `lora, lycoris, parameter-efficient-finetuning, training`
- [Character DNA templates (XML-tag prompting)](concepts/character-dna-templates.md) — structured `<character>`/`<scene>` XML-tag schema; Identity Anchor system; per-base captioning conventions for SDXL/Pony/FLUX/NoobAI — `prompting, character-dna, xml-tags, structured-prompt, persona-prompting`
- [Prompt engineering for uncensored generation](concepts/prompt-engineering-uncensored.md) — model-specific prompt formats (Danbooru tags / dual T5+CLIP / DiT-native), negative strategies, CFG guidance, common failure modes — `prompting, uncensored, sd-xl, flux, z-image, danbooru, t5-encoder`
- [Two-pass & multi-pass refinement workflow](concepts/two-pass-generation-workflow.md) — T2I composition pass → I2I detail pass → targeted inpainting → upscaling; per-model denoise tables, pipeline diagrams — `two-pass, img2img, refinement, workflow, nsfw, anatomy-fix`
- [Likeness-collision verification (PimEyes / FaceCheck.ID / AI Face Search)](concepts/likeness-collision-verification.md) — three-tool verification stack; 70 % similarity threshold; quarterly re-verification protocol; NCII compliance gate — `verification, ncii-compliance, face-search, persona-safety, pimeyes`
- [Reference + LoRA stacking (modal 2026 production pattern)](concepts/reference-plus-lora-stacking.md) — 0.85 NSFW LoRA + 0.45 identity adapter strength balance; two-pass alternative; per-base recipe table; failure modes — `persona-consistency, production-pattern, lora-stacking, nsfw-mitigation, two-pass-pipeline`
- [Censorship-tier taxonomy (5-tier framework)](concepts/censorship-tier-taxonomy.md) — Unbound / Completely Uncensored / Minimal / Partial-Architectural / Strict; per-tier de-censoring path (LoRA injection vs abliteration vs TIES/DARE merging); per-model tier assignment May 2026 — `censorship, taxonomy, alignment, nsfw, model-classification, de-censoring`
- [De-censoring techniques (abliteration, LoRA injection, weight merging, prompt bypasses)](concepts/de-censoring-techniques.md) — companion to the censorship taxonomy; 4-technique catalog (abliteration / LoRA injection / weight merging SLERP/TIES/DARE / prompt-engineering bypasses) + architectural hard wall; named FLUX merges (FLUX-UNCENSORED-Merged, Chroma1-HD, SNOFS); per-tier decision tree — `de-censoring, alignment-removal, abliteration, lora-injection, weight-merging, ties-merging, dare, slerp, prompt-engineering`
- [Local likeness LoRA — end-to-end lessons (2026-10)](concepts/local-likeness-lora-lessons.md) — what a full train-to-render attempt taught: dataset face-coverage as the failure point, the two-checkpoint diagnostic for a dead LoRA, seven environment traps, `models import` vs LoRA copy, and the Krea-2 checkpoint trap — `lora, likeness, sdxl, draw-things, runpod, kohya, dataset, failure-modes, tos`
- [Multi-angle dataset prep (turnaround sheets, captioning, target counts)](concepts/multi-angle-dataset-prep.md) — 30-50 image identity LoRA dataset construction for video carry; angle/expression/lighting matrix; turnaround-sheet tooling (FLUX.1 Kontext + Character Turnaround LoRA); captioning conventions per base; counts and over/under-fitting risks — `dataset-prep, lora-training, turnaround-sheet, multi-angle, captioning, persona-consistency`
- [Video identity inheritance (LoRA carry from image base to video base)](concepts/video-identity-inheritance.md) — how an image-trained character LoRA transfers (or fails to transfer) onto Wan 2.2 / HunyuanVideo 1.5 / CogVideoX; per-base compatibility matrix; first-frame I2V conditioning + video-LoRA fine-tune as the canonical path; failure modes (latent-space mismatch, motion drift, identity wobble across frames) — `persona-consistency, video-generation, lora-transfer, identity-inheritance, i2v, video-lora`
- [Seam stitching strategies (latent chaining for >10s clips)](concepts/seam-stitching-strategies.md) — overcoming per-call clip length cap (5-10s); GVS / latent-chaining / FramePack / sliding-window; Wan I2V chained-clip workflow; identity drift and motion-vector continuity; failure modes; modal 2026 production pattern for 30-60s persona clips — `video-generation, latent-chaining, gvs, framepack, long-form-video, seam-stitching`
- [Persona Audio Stack — Voice, Lipsync, Music, Foley](concepts/persona-audio-stack.md) — four-layer audio pipeline for persona ops: voice cloning (Fish-Speech S2 Pro, CosyVoice2), lipsync (LatentSync, MuseTalk, Wav2Lip), music generation (ACE-Step 1.5, MusicGen, Stable Audio Open), sound effects/foley (Stable Audio Open, AudioLDM, Tango 2); integration architecture with ComfyUI + n8n + FFmpeg — `audio, voice-cloning, tts, lipsync, music-generation, sound-effects, persona-ops`
- [MLLM-Enabled Video Translation](concepts/mllm-video-translation.md) — role-oriented survey taxonomy mapping semantic reasoner / expressive performer / visual synthesizer to local dubbing stack — `video-translation, mllm, dubbing, lipsync`
- [T2I Model Ownership Verification](concepts/t2i-model-ownership-verification.md) — MOV methods (fingerprinting vs watermarking vs Cert-LAS) for diffusion checkpoint IP — `security, watermarking, t2i, ip`
- [Cross-Modal Jailbreak (DSR)](concepts/cross-modal-jailbreak-dsr.md) — distributed semantic recomposition attack on MLLM input filters; utility-safety paradox — `security, jailbreak, mllm, red-team`
- [Pluralistic Safety Alignment](concepts/pluralistic-safety-alignment.md) — geo-cultural value salience in RLHF datasets; explains Western vs Eastern refusal divergence — `safety, alignment, culture, moderation`

- [Persona operations stack (architecture overview)](concepts/persona-ops-stack.md) — 7-axis architecture umbrella for persona-ops (scheduling / multi-account / DM / voice / orchestration / pipelines / calendar); reference architecture diagram; tier ladders (solo → enterprise $100K-300K build); 2026 strategic shifts (Reddit/X → Telegram, hosted-LLM dead-end, voice-clone open-sourcing, Model Routers) — `persona-ops, automation, stack-architecture, multi-account, dm-automation, voice-cloning, orchestration, content-pipelines`
- [David adoption brief routing — TipDrop shared kit mirror](concepts/david-adoption-brief-routing.md) — persona adoption briefs mirror to `tipdrop-workspace-kit/briefs/*-david.md` via `scripts/route_david_adoption_brief.py` — `workflow, briefs, persona-ops, tipdrop, david`
- [Multimodal machine unlearning — survey lens](concepts/multimodal-machine-unlearning.md) — inverse lens on de-censoring; arXiv:2607.07907 — `concept, unlearning, safety, survey`
- [Persona Operations Workflow](concepts/persona-ops-workflow.md) — detailed operational workflow synthesis from operations blueprint and strategy analysis ⚠ stub
- [GEO vs SEO (Generative Engine Optimization)](concepts/geo-vs-seo.md) — position persona as "Authoritative Building Block" for AI model citations vs traditional keyword/backlink SEO ⚠ stub
- [OpenRouter Chat Workflow (LLM Orchestration)](concepts/openrouter-chat-workflow.md) — unified API gateway patterns, `openrouter/auto` routing, context window management via Python ⚠ stub
- [Persona monetization models](concepts/persona-monetization-models.md) — three tiers (agency-flagship / mid-tier-pageant / aspirational-course-buyer); revenue mechanics (DM/PPV/tips ≫ flat subs); Fanvue $100M ARR / 20% commission; ROI math + cost-arbitrage via Model Routers; 3-5 posts/wk content cadence — `persona-monetization, fanvue, onlyfans, revenue-mechanics, roi, ppv, dm-economics, parasocial, ai-influencer`
- [Persona failure modes](concepts/persona-failure-modes.md) — 5-class catalog (account-bans / doxxing / payment-freezes / DMCA / tax); TikTok 51K bans + Instagram May-Aug 2025 wave + OnlyFans zero-tolerance + Reddit Apr-2026 + X FaceID; operational hygiene checklist — `failure-modes, persona-ops, account-bans, doxxing, payment-freezes, dmca, ai-slop, deepfakes, platform-enforcement`
- [Synthetic Media Corporate Structure](concepts/synthetic-media-corporate-structure.md) — Florida Series LLC multi-entity architecture for multi-persona AI agencies: horizontal liability shield, S-Corp tax elections, R&D tax credits, regional incentives — `corporate-structure, series-llc, florida, liability-protection, holding-company, ai-company` ⚠ stub
- [Synthetic Media Compute Economics](concepts/synthetic-media-compute-economics.md) — unit economics of AI image ($0.005/image) and video ($0.48/min) production on cloud GPUs; 90% margin targets; open-weight vs commercial API cost comparison — `compute-economics, gpu-pricing, cost-per-image, profit-margin, cloud-gpu` ⚠ stub
- [Synthetic Media Web3 Monetization](concepts/synthetic-media-web3-monetization.md) — decentralized revenue stacks: fan tokens on Solana (pump.fun), token-gated access (Collab.Land), enterprise crypto gateways (BVNK, Triple-A), SEC digital collectible classification — `web3, fan-tokens, token-gating, cryptocurrency, monetization, solana` ⚠ stub
- [Synthetic Media IP Valuation](concepts/synthetic-media-ip-valuation.md) — VC valuation frameworks (15–50x revenue multiples), Burn Multiple / CAC Payback / Rule of 40 benchmarks, SAFE notes, exit strategies (family offices, Web3 acquirers, Dapper Labs precedent) — `ip-valuation, venture-capital, exit-strategy, company-valuation, burn-multiple` ⚠ stub
- [Persona payment rails](concepts/persona-payment-rails.md) — high-risk processor catalog (CCBill / SegPay / Verotel / Epoch / Paxum); $1,450/yr Visa-MC fee; Payment Orchestration pattern (primary → backup → crypto); de-banking risk; 15-20% effective gateway take; build-track scope-flagged as research-layer reference — `persona-monetization, payment-processors, payment-orchestration, crypto-rails, de-banking, high-risk`
- [Persona legal landscape](concepts/persona-legal-landscape.md) — 4 active regimes (US 2257 + state age-verification + UK OSA/DUAA s.138 + EU AI Act Article 50 Aug 2026); active litigation (NYT v OpenAI, Getty v Stability, Vacker v ElevenLabs, Lehrman v LOVO, Grok mass tort); compliance posture for build-track operators — `legal, compliance, persona-monetization, 2257, age-verification, deepfake-law, ai-regulation`
- [Model selection & workflow builder (by hardware & goals)](concepts/model-selection-workflow.md) — decision-support page mapping hardware tier + creative goals to a concrete model stack, image-gen workflow, and optional video/DM pipeline; five canonical starter stacks; universal generation loop; upgrade decision tree — `model-selection, workflow, hardware-matching, decision-tree, quickstart`
- [Persona content cadence (post-AI-slop rhythm)](concepts/persona-content-cadence.md) — AI-slop pivot from volume → 3-5 quality posts/wk with narrative progression / varied angles / realistic lighting; calendar automation patterns (Batch Prompting / Gap Analysis / Trend Expansion); repurposing automation (Opus Clip / Vidyo.ai / Orshot / Repurpose.io); build-track implications for LoRA stability — `content-cadence, persona-monetization, ai-slop, c2pa, narrative-progression, posting-strategy, algorithm`
- [gracia.ai — Gaussian Splatting volumetric video](concepts/2026-05-13_gracia-ai-volumetric-video.md) — cross-wiki stub routed from ingest — `cross-wiki`
- [World Models for Video Generation](concepts/world-models-video-generation.md) — action-conditioned, explorable video generators (first frame + action signal → long controllable video) vs prompt-to-clip T2V/I2V; anchored by NVIDIA's SANA-WM — `concept, world-model, video-generation, interactive, action-controllable` ⚠ stub
- [Activation steering for video generation (LA-LQR)](concepts/activation-steering-video-generation.md) — inference-time reduced-order LQR on DiT activations for concept/safety steering without finetuning — `concept, video-generation, steering, safety, optimal-control`
- [Preference delta LoRA aggregation (PDA / GAM)](concepts/preference-delta-lora-aggregation.md) — LLM-origin weak-signal preference deltas merged via geometry-aware LoRA aggregation; tangential to TIES/DARE stack — `concept, lora, merging, preference-learning, reference`
- [Camera-Controlled Video Generation](concepts/camera-controlled-video-generation.md) — conditioning video synthesis on an explicit 6-DoF camera trajectory; dual-branch (latent-rate UCPE + raw-frame Plücker mixing) to survive temporal VAE compression; metric-scale pose annotation — `concept, video-generation, camera-control, 6-dof, conditioning` ⚠ stub
- [Hybrid Linear Attention (Gated DeltaNet + Softmax)](concepts/hybrid-linear-attention.md) — interleaving linear-attention (GDN) blocks with periodic softmax layers for memory-efficient long-context modeling with exact long-range recall; enables minute-scale video context on a single GPU — `concept, linear-attention, long-context, efficient-inference, architecture` ⚠ stub
- [Multimodal Diffusion Mamba for Efficient T2V (MM-DiM / M4V)](concepts/multimodal-diffusion-mamba-efficient-t2v.md) — selective SSM mixers + token re-composition + light temporal branch; sibling to hybrid linear attention — `concept, video-generation, mamba, efficient-inference, architecture`
- [Federated daily research digest](concepts/federated-daily-research-digest.md) — K93 per-wiki Exa/inbox discovery loop; scripts + LaunchAgent installed 2026-06-01; OmniVoice reject documented — `meta, automation, federation, discovery, k93`
- [Anti-personalization privacy (CAP)](concepts/anti-personalization-privacy.md) — defensive adversarial perturbations against multi-image LoRA training — `privacy, anti-personalization`
- [GRPO post-training for I2V (TAGRPO)](concepts/grpo-i2v-post-training.md) — trajectory-aligned GRPO for Wan 2.2 / HunyuanVideo — `i2v, grpo, post-training`
- [Sync audio-video customization](concepts/sync-audio-video-customization.md) — OmniCustom task tier; unified identity + timbre + BGS — `audio-video, customization`
- [Visual-to-visual generation (V2V)](concepts/visual-to-visual-generation.md) — visual specification pages via VLM hidden states; V2V-Zero training-free — `v2v, conditioning`
- [Knowledge-graph structured video control (KGEdit)](concepts/knowledge-graph-structured-video-control.md) — AAKG + SSIM + TASC training-free T2V semantic control — `t2v, knowledge-graph, training-free`
- [Long-video RAG retrieval (LongLive-RAG)](concepts/long-video-rag-retrieval.md) — RAG over self-generated latents for AR long video — `long-horizon, rag, memory`
- [Causal clip attention for long video](concepts/causal-clip-attention-long-video.md) — hybrid bidirectional/causal clip attention + T-RFlow — `long-horizon, autoregressive, kv-cache`
- [Implicit memory retrieval for video world models (CaR)](concepts/implicit-memory-retrieval-video-world-models.md) — Retrieval Attention + context compression — `world-model, memory, camera-control`
- [VAE latent space for downstream diffusion](concepts/vae-latent-space-downstream-diffusion.md) — reconstruction metrics mis-rank codecs for DiT — `vae, latent-diffusion, training`
- [Video text editing with glyph control (SteerVTE)](concepts/video-text-editing-glyph-control.md) — style + glyph adapter on frozen DiT — `video-editing, text-rendering`
- [Domain-sensitive LLM over-alignment](concepts/domain-sensitive-llm-over-alignment.md) — refusal + disclaimer vs task faithfulness — `llm-governance, persona-ops, abliteration`
- [Reconstruction-based T2V benchmarking (GeoT2V-Bench)](concepts/reconstruction-based-t2v-benchmarking.md) — MedianGS profile for camera-orbit clips — `benchmark, 3d-consistency, evaluation`
- [Lightweight video history embeddings (TinyHistory)](concepts/lightweight-video-history-embeddings.md) — compressed AR history encoder — `long-horizon, memory, autoregressive`
- [Pragmatic open-model adoption](concepts/pragmatic-open-model-adoption.md) — r/LocalLLaMA community practice — `persona-ops, local-llm, community`
- [Lighting-consistent 3DGS compositing (dot3d)](concepts/lighting-consistent-3dgs-compositing.md) — harmonized object transfer — `3dgs, compositing, peripheral`
- [Discrete-diffusion VLA RL](concepts/discrete-diffusion-vla-reinforcement-learning.md) — robotics peripheral — `robotics, vla, peripheral`
- [Agentic video editing orchestration (VideoAgent)](concepts/agentic-video-editing-orchestration.md) — multi-agent tool graphs for long-form edits — `video-editing, agent, orchestration, workflow`
- [Layered diffusion content-preserving video editing (Vera)](concepts/layered-diffusion-content-preserving-video-editing.md) — edit layer + alpha matte compositing — `video-editing, layered-diffusion, compositing, alpha-matte`
- [Low-resource text detoxification](concepts/low-resource-text-detoxification.md) — native-language parallel data for moderation — `moderation, nlp, alignment, peripheral`
- [NaviCache navigation-guided video caching](concepts/navicache-navigation-guided-video-caching.md) — INS test-time self-calibration for Wan/HunyuanVideo — `video-generation, caching, inference, optimization`
- [Input-stable sparse attention for video (SVOO)](concepts/input-stable-sparse-attention-video.md) — offline layer profiles + QK co-clustering on Wan — `video-generation, sparse-attention, inference, optimization`
- [DiTango parallel diffusion attention](concepts/ditango-parallel-diffusion-attention.md) — selective CP attention-state reuse for multi-node DiT (ChituDiffusion) — `inference, parallel, dit, caching`
- [DiT template-token semantic registers](concepts/dit-template-token-semantic-registers.md) — chat-template tokens as identity sinks; training-free head prune — `dit, interpretability, pruning`
- [Ray-space positional encoding for video (RayPE)](concepts/ray-space-positional-encoding-video.md) — Plücker additive Q/K on Wan2.2 — `video-generation, camera-control, 3d-aware`
- [UCM time-aware PE warping for world models](concepts/ucm-time-aware-pe-warping-world-models.md) — explicit memory+camera PE remap — `world-model, camera-control, memory`
- [Autoregressive concept erasure (Obliviate)](concepts/autoregressive-concept-erasure-obliviate.md) — AR visual-token erasure inverse to de-censoring — `concept-erasure, safety, autoregressive`
- [Self-evolving unified multimodal training (ASG)](concepts/self-evolving-unified-multimodal-training.md) — unlabeled self-consistency UMM post-training — `unified-multimodal, self-training`
- [Implicit preference alignment for human animation (IPA)](concepts/implicit-preference-alignment-human-animation.md) — good-only hand post-training on VACE — `human-animation, post-training, preference-alignment, hands`
- [Self-prompting scene text editing (MSTEdit)](concepts/self-prompting-scene-text-editing.md) — FLUX-Fill style-preserving glyph swap — `image-editing, text-rendering, glyph-control, flux`
- [Score gradient matching video distillation (SGMD)](concepts/score-gradient-matching-video-distillation.md) — DMD2 alternative for few-step Wan distill — `video-generation, distillation, few-step, training`
- [Sequential adaptive personality steering (SAS)](concepts/sequential-adaptive-personality-steering.md) — Big Five inference-time LLM sliders — `persona-ops, llm, activation-steering, alignment`
- [Causal Perturbative Elicitation for LLM Behavior Modes](concepts/causal-perturbative-elicitation-llm.md) — weight-space low-rank adapter discovery for hidden LLM personas / sandbagging / alignment-faking modes; research-watch for local DM stack — `persona-ops, llm, activation-steering, lora`
- [Query-Warped Video Motion Control](concepts/query-warped-video-motion-control.md) — inference-time semantic query warping for object/camera motion control in Wan/CogVideoX I2V DiTs — `video-generation, motion-control, training-free, i2v`
- [FourTune W4A4G4 diffusion LoRA training](concepts/fourtune-w4a4g4-diffusion-lora-training.md) — native 4-bit LoRA post-training watch for FLUX/Qwen persona trains — `lora-training, quantization, flux`
- [HunyuanVideo-HOMA weak HOI video](concepts/hunyuanvideo-homa-weak-hoi-video.md) — persona prop/merch demo clips via weak object trajectory control — `video-generation, hoi, persona-ops`
- [Retrieval-agent safety degradation](concepts/retrieval-agent-safety-degradation.md) — RAG/web-search collapse of refusal in DM agents — `persona-ops, llm-safety, retrieval`
- [Agent safety — abstention is not non-perception](concepts/agent-safety-executable-evaluation.md) — k244 VLM refuse-while-seeing; evaluation hygiene — `vlm, safety, k244`
- [Unified audio-text LLM without text regression](concepts/unified-audio-text-llm-no-text-regression.md) — Audex vs modular Fish+LatentSync stack positioning — `voice, tts, multimodal-llm, persona-ops`
- [Video generation energy scaling laws](concepts/video-generation-energy-scaling-laws.md) — T2V/T2VA Wh from resolution, duration, steps; planning reference — `compute-economics, video-generation, sustainability`
- [MobileWan chunk-wise video distillation](concepts/mobile-wan-chunkwise-video-distillation.md) — Wan2.2 recurrence + head-prune mobile stack; WATCH — `video-generation, wan, distillation, mobile`
- [Stage-aware LoRA + DCAL selection](concepts/stage-aware-lora-distribution-calibrated-selection.md) — SPaRa timestep LoRA + multi-candidate persona pick — `persona-consistency, lora, inference`
- [Motion-shape disentangled human animation (EMOSH)](concepts/motion-shape-disentangled-human-animation.md) — EHM retarget for cross-driven full-body clips — `human-animation, avatar, motion-disentanglement, persona-ops`
- [Brownian bridge medical image translation](concepts/brownian-bridge-medical-image-translation.md) — Prob-BBDM MRI i2i; peripheral — `img2img, brownian-bridge, medical-imaging, peripheral`
- [Generative-AI-era deepfake landscape](concepts/generative-ai-era-deepfake-landscape.md) — diffusion-era fake taxonomy + detector OOD gap — `deepfake, detection, security, persona-ops`
- [Autoregressive video foresight training (Video-Mirai)](concepts/autoregressive-video-foresight-training.md) — future-informed representation alignment for causal video diffusion — `autoregressive, training, consistency`
- [One-step autoregressive video distillation (AAD-1)](concepts/one-step-autoregressive-video-distillation.md) — asymmetric GAN distillation for 1-step streaming Wan I2V — `autoregressive, distillation, one-step, inference-speed`
- [Albedo-guided instance video editing (AlbedoEdit)](concepts/albedo-guided-instance-video-editing.md) — unified VOI/VOR/VTE via first-frame albedo edits — `video-editing, albedo, intrinsic, harmonization`
- [Joint audio-visual instruction editing (JAVEdit)](concepts/joint-audio-visual-instruction-editing.md) — natural-language joint AV edits for human-centric persona clips — `video-editing, audio-visual, instruction, persona-ops`
- [Physics-aware orthogonal-view video (OrthoPhys)](concepts/physics-aware-orthogonal-view-video.md) — four-view foreground motion under explicit physical attributes — `physics, multi-view, world-model`
- [Cross-model safety steering](concepts/cross-model-safety-steering.md) — portable LLM safety directions aligned to T2I/T2V generators — `safety, steering, cross-model, alignment`
- [Video generation physical executability (Dream.exe)](concepts/video-generation-physical-executability.md) — simulator execution success as world-model benchmark beyond VBench — `world-model, benchmark, physics, robotics`
- [Budget-aware diffusion feature caching (ReCache + BudCache)](concepts/budget-aware-diffusion-caching.md) — fixed compute budget → learned (ReCache) or searched (BudCache) denoising-step recompute schedule — `inference, caching, optimization, hardware`
- [LLM instruction hierarchy training (GW-DPO)](concepts/llm-instruction-hierarchy-training.md) — k-level prompt priority lattice + gravity-weighted DPO — `llm, alignment, prompt-injection, persona-ops`
- [Causal multi-turn image editing](concepts/causal-multi-turn-image-editing.md) — AR diffusion + memory for long edit chains vs single-turn Kontext — `image-editing, multi-turn, consistency`
- [Panoramic Gaussian scaffold video world models](concepts/panoramic-gaussian-video-world-models.md) — NFOV→ERP→3DGS→causal video for real-time roaming — `world-model, 3d-gaussian, panorama`
- [Video-reference avatar generation](concepts/video-reference-avatar-generation.md) — full reference-video conditioning vs single-image talking heads — `avatar, talking-head, persona-ops`
- [Unified controllable video-to-audio](concepts/unified-controllable-video-to-audio.md) — VTA/TC-VTA/AC-VTA/FE in one MMDiT stack — `audio, foley, video-to-audio`
- [VLM-guided physical video generation](concepts/vlm-guided-physical-video-generation.md) — training-free keyframe/trajectory guidance for frozen video diffusion — `video-generation, physics, vlm, training-free`
- [Subject-reconstruction long-video memory](concepts/subject-reconstruction-long-video-memory.md) — dual-query memory + reconstruct-from-memory loss — `long-horizon, memory, subject-consistency`
- [Chinese LLM safety guardrails](concepts/chinese-llm-safety-guardrails.md) — CHILLGuard fine-grained Chinese moderation taxonomy — `llm, safety, guardrail, persona-ops`
- [Disentangled context memory for edited video](concepts/disentangled-context-memory-video-edits.md) — RGB vs depth banks with edit-aware invalidation — `video-generation, memory, video-editing`
- [Entity-centric cinematic video conditioning](concepts/entity-centric-cinematic-video-conditioning.md) — CineOrchestra unified multi-shot/camera/transition control — `video-generation, cinematic, multi-subject`
- [Physical AI native world model stacks](concepts/physical-ai-native-world-model-stacks.md) — Kairos learn/maintain/run world-model infrastructure — `world-model, physical-ai, hybrid-attention`
- [Bidirectional autoregressive video generation](concepts/bidirectional-autoregressive-video-generation.md) — UniTemp any-direction AR via anchor latents — `video-generation, autoregressive, bidirectional`
- [Product identity in instruction editing](concepts/product-identity-instruction-editing.md) — ProductConsistency SFT+RL for brand-preserving edits — `image-editing, identity, product`
- [Representation-space video safety steering](concepts/representation-space-video-safety-steering.md) — REINS SPCA direction on DiT hidden states — `video-generation, safety, steering`
- [Streaming video generation serving](concepts/streaming-video-generation-serving.md) — TurboServe stateful chunk serving + autoscaling — `video-generation, serving, streaming`
- [LLM-choreographed multi-view world models](concepts/llm-choreographed-multi-view-world-models.md) — OmniDrive Choreo WorldScript + latent co-compression — `world-model, multi-view, llm-agent`
- [Multi-view 3D-consistent world models (PAIWorld)](concepts/multi-view-3d-consistent-world-models.md) — Geo-RoPE + Latent 3D-REPA for manipulation multi-cam — `world-model, multi-view, 3d-consistency`
- [Style-content dual-reference generation (FreeStyle)](concepts/style-content-dual-reference-generation.md) — community LoRA mining for style+content refs — `lora, style-transfer, dual-reference, civitai`
- [Topology-aware DiT parallel inference (AoiZora)](concepts/topology-aware-dit-parallel-inference.md) — physical TPU placement for video DiT serving — `inference, video-generation, serving`
- [Structural-prior-conditioned spatiotemporal generation](concepts/structural-prior-conditioned-spatiotemporal-generation.md) — static prior guides long-horizon rollout (BrainWorld analog) — `world-model, structural-prior`
- [Universal composite diffusion conditioning (UNITY)](concepts/universal-composite-diffusion-conditioning.md) — one adapter for multi spatial controls on SDXL — `adapter, composite-conditioning, controlnet`
- [Contextual privacy alignment for LLM agents](concepts/contextual-privacy-alignment-llm-agents.md) — agent share-with-whom norms for persona DM stacks — `persona-ops, privacy, llm-agents`
- [MDLM padding vs termination decoupling](concepts/mdlm-padding-termination-decoupling.md) — VoidPadding [VOID] vs EOS — `mdlm, language-model`
- [Shared-context single-tokenizer UMM](concepts/shared-context-single-tokenizer-umm.md) — UniAR one BSQ tokenizer for understand/gen/edit — `unified-multimodal, tokenizer, shared-context`
- [Multi-shot audio-video evaluation (MSAVBench)](concepts/multi-shot-audio-video-evaluation.md) — benchmark layer for cinematic multi-cut A/V beyond VBench; validates unified A/V over post-hoc dubbing — `benchmark, audio-video, multi-shot, evaluation, lipsync, narrative`
- [Streaming force-controlled video (StreamForce)](concepts/streaming-force-controlled-video-generation.md) — force-as-cause interactive streaming world-model control — `world-model, interactive, force-control, streaming`
- [Task-isolated unified video editing (TIDE)](concepts/task-isolated-unified-video-editing.md) — LTX-2.3 unified edit/gen via per-token task IDs — `video-editing, ltx, unified-model, multi-reference`
- [Video try-on anything (OmniTryOn)](concepts/video-try-on-anything.md) — multi-wearable mask-free video wardrobe swap on preserved motion — `virtual-try-on, persona, video-editing`
- [One-step video object removal (D2DF)](concepts/one-step-video-object-removal.md) — draft-free erase via PPCD/SGFP; persona B-roll cleanup — `concept, video-editing, object-removal`
- [Hierarchical latent coarse-to-fine video (MilliVid)](concepts/hierarchical-latent-coarse-to-fine-video.md) — multi-scale token rollout for long-range visual consistency — `long-horizon, hierarchical-latent, coarse-to-fine`
- [Waveform-native flow-matching TTS (BareWave)](concepts/waveform-native-flow-matching-tts.md) — direct text-to-wave inference without vocoder; training-only REPA/VAPA — `tts, flow-matching, waveform-native`
- [Cascaded streaming high-resolution video (Ultra Flash)](concepts/cascaded-streaming-high-resolution-video.md) — LR AR stream + causal latent SR for real-time 1K/2K — `streaming, super-resolution, autoregressive, high-resolution`
- [Frozen DiT video super-resolution (LiteVSR)](concepts/frozen-dit-video-super-resolution.md) — lightweight State-Aware Adapter on frozen video DiT — `vsr, super-resolution, adapter, flow-matching`
- [Multi-agent cross-view video world models](concepts/multi-agent-cross-view-video-world-models.md) — joint denoising for consistent overlapping agent views — `world-model, multi-agent, cross-view-consistency`
- [Soul Computing for digital persona agents](concepts/soul-computing-digital-persona.md) — narrow/broad soul computing mapped to persona ops layers — `persona-ops, digital-human, memory, theoretical`
- [LLM interaction style governance](concepts/llm-interaction-style-governance.md) — safety gating, civility steering, affective default lock-in in persona DMs — `persona-ops, llm-governance, style-drift`
- [Latent spatial memory for video world models](concepts/latent-spatial-memory-video-world-models.md) — 3D latent cache replacing RGB point-cloud memory — `world-model, spatial-memory, 3d-consistency`
- [Holistic visual tokenizer unified multimodal models](concepts/holistic-visual-tokenizer-umm.md) — single ViT tokenizer for image+video UMMs; MentisOculi coupling caveat (K114) — `unified-multimodal, tokenizer, understanding-generation`
- [Machine mental imagery — visual reasoning spectrum](concepts/machine-mental-imagery.md) — MentisOculi synthesis; generation vs interpretation failure modes — `visual-reasoning, umm, mental-imagery, k114`
- [MXFP4 attention quantization for video DiTs](concepts/mxfp4-attention-video.md) — MXAttention UOS+PNQ; Ascend today, CUDA watch — `quantization, mxfp4, wan, hunyuan`
- [Parallel Decoding Distillation (PDD)](concepts/parallel-decoding-distillation.md) — multi-step-per-NFE; Wan/LTX/Qwen-Image — `distillation, acceleration, nvidia`
- [LoRA weight-space fingerprint moderation](concepts/lora-weight-fingerprint-moderation.md) — u1 singular-vector screening; defensive — `safety, moderation, lora`
- [Frequency-aware flow matching (WaiT)](concepts/frequency-aware-flow-matching.md) — wavelet high-freq wait; Meta FAIR — `t2i, flow-matching, wavelet`
- [Face-to-Speech synthesis](concepts/face-to-speech-synthesis.md) — image→voice without audio refs; research WATCH — `tts, face-to-speech, persona-ops`
- [Video representation regularization](concepts/video-representation-regularization.md) — erank vs AR compounding error — `video-generation, autoregressive, regularization`
- [Hand-object interaction generation](concepts/hand-object-interaction-generation.md) — HOI under foundation models (survey hub) — `hoi, video-generation, survey`
- [Plug-and-play distillation LoRAs (once-for-all video acceleration)](concepts/plug-and-play-distillation-lora.md) — decouple CFG / few-step / long-context into separate LoRAs trained once and merged at deploy; beats coupled CausVid/Self-Forcing adapters — `video-generation, distillation, lora, acceleration, technique`
- [Emotional activation steering for TTS](concepts/emotional-activation-steering-tts.md) — mean-difference steering vectors split into shared + residual components, weighted independently; mixed emotion via proportion vector; layer indices are backbone-specific — `tts, voice-cloning, emotion, activation-steering, technique`
- [Adversarial distribution-matching distillation](concepts/adversarial-distribution-matching-distillation.md) — DMD recast as classification: two discriminator heads replace the auxiliary score critic and online teacher, with a proof the logit gradient equals DMD's; 4.2x cheaper training — `distillation, video-generation, diffusion, acceleration, technique`
- [Best-of-K speaker-verified TTS reranking](concepts/best-of-k-speaker-verified-tts.md) — refinement steps buy intelligibility (86.2% of range), best-of-K search buys identity; prompt length optimum is 3 s; 62% of the residual identity gap is the codec — `tts, voice-cloning, test-time-compute, quality-control, technique`
- [Serial-to-parallel diffusion schedule](concepts/serial-to-parallel-diffusion-schedule.md) — serial at high noise for causal structure, parallel at low noise for detail; a schedule change, not a model change; invalid-transition counting generalizes to any checkable generator — `video-generation, diffusion-sampling, consistency, technique`
- [TTS objective evaluation metric panel](concepts/tts-objective-eval-metric-panel.md) — metrics that rank synthetic audio above the real recording measure cleanliness, not likeness; trust speaker similarity; stratify by utterance length; track identity and naturalness drift separately — `tts, evaluation, methodology, quality-control, technique`
- [Staged composition agent](concepts/staged-composition-agent.md) — plan → parse/anchor the rendered base image → synthesise; each stage consumes the prior artifact, which is what holds an entangled boundary a single prompt cannot — `text-to-image, composition, agent, technique`
- [Prompt-relative activation steering](concepts/prompt-relative-activation-steering.md) — fixes token-over-token steering accumulation by targeting an **absolute** projection relative to the prompt, so strength means the same thing at token 1 and token 400, and can change mid-utterance — `tts, activation-steering, technique, training-free, control`
- [Sparse attention without custom kernels](concepts/sparse-attention-without-custom-kernels.md) — get sparsity from computation structure (shifted windows) rather than a kernel, so stock SDPA suffices; genuinely kernel-free, but **not** hardware-portable, and adaptation is not training-free — `diffusion-transformer, sparse-attention, acceleration, technique`
- [Decoupled gradient flows in autoregressive video](concepts/decoupled-gradient-flows-autoregressive-video.md) — context-writing and denoising gradients oppose each other (all 512 sampled pairs negative cosine); split the parameters by role, keep them forward-coupled, retrain — `video-generation, autoregressive, training-method, technique`
- [Mid-horizon KV memory for streaming video](concepts/mid-horizon-kv-memory-video.md) — an archive bank carved out of the existing cache, plus bank-aware RoPE so old events can be re-attended; keeps memory inside the KV cache, not in a side module — `video-generation, memory, streaming, kv-cache, technique`
- [Image-to-text feedback guidance](concepts/image-to-text-feedback-guidance.md) — the control surface for the channel the Contextual Reader measures: the image stream reinforces its own errors through joint attention, and suppressing that feedback is cheap (zero extra NFE) — `image-generation, mmdit, inference-time, technique`
- [Metric validity against human judgement](concepts/metric-validity-vs-human-judgement.md) — consolidates **three** independent cases where a standard metric correlated with nothing humans notice (TTS signal-cleanliness, ASR-roundtrip, gesture SC); anchor on a known-best control, prefer the metric that survives, combine rather than choose — `evaluation, methodology, concept`
- [Contextual token interpretability in MM-DiT](concepts/contextual-token-interpretability.md) — what the text↔image channel carries; underspecified attributes are committed early; a probe that reads commitment, not a control surface — `diffusion-transformer, interpretability, training-technique, concept`
- [Constrained braided diffusion sampling](concepts/constrained-braided-diffusion-sampling.md) — enforce an exact geometric constraint during sampling via a Penrose-consistent generalized inverse, alternating source-space and transformed-space denoising — `image-generation, diffusion-sampling, geometry, inference-time, technique`

### Benchmarks

- [MentisOculi](entities/benchmarks/mentisoculi.md) — procedural 5-task visual mental-imagery benchmark (Form Board, Rush Hour, …) — `benchmark, visual-reasoning, evaluation, umm`
- [GeoT2V-Bench](entities/benchmarks/geot2v-bench.md) — reconstruction-profile 3D consistency diagnostic for camera-prompted T2V — `benchmark, 3d-consistency, evaluation, wan, ltx`
- [FilmBench](entities/benchmarks/filmbench.md) — film-academy cinematic T2V/R2V prompts + taxonomy — `benchmark, cinematic, evaluation`
- [FilmOps](entities/benchmarks/filmops.md) — Apache cinematography operator suite; code cloned locally — `benchmark, evaluation, apache-2-0`
- [RefCaptioner / MRVBench](entities/benchmarks/refcaptioner.md) — multi-ref grounded video captions; code cloned ~6 MB — `benchmark, video-captioning, apache-2-0`
- [WorldExam](entities/benchmarks/worldexam.md) — appearance vs inherent reactivity; WATCH — `benchmark, world-model, watch`
- [MMAG](entities/benchmarks/mmag.md) — multi-control mixed speech/music/SFX generation bench; WATCH — `benchmark, audio, mixed-audio, watch`
- [VA-Judger](entities/benchmarks/va-judger.md) — joint AV human-preference RM + VAPref-10K; LTX-2 RL; no SPDX — `benchmark, audio-video, reward-model, watch`
- [CamWorldQA](entities/benchmarks/camworldqa.md) — camera-controlled world video MOS (720 clips / 6 trajectories); WATCH — `benchmark, world-model, camera-control, watch`
- [VGI-BENCH](entities/benchmarks/vgi-bench.md) — visual intelligence in video generators (27 tasks / 810); Seedance 2.0 51%; not Seldon VGIBench — `benchmark, video, visual-reasoning, watch`
- [VGA-BenchV2 (video aesthetics + generation quality)](entities/benchmarks/vga-benchv2.md) — human-centered aesthetic scoring; paper-only — `benchmark, video, aesthetics, watch`
- [PAWBench (probabilistic world-model eval)](entities/benchmarks/pawbench.md) — uncertainty-aware WM benchmark; webpage only — `benchmark, world-model, watch`
- [VoxReason](entities/benchmarks/voxreason.md) — listener-free evaluation of source-grounded speech reasoning; NOASSERTION, no clone — `benchmark, tts, evaluation, watch`
- [Persistent identity preservation](entities/benchmarks/persistent-identity-preservation.md) — identity drift under repeated regeneration; WATCH HIGH — `benchmark, identity, persona, watch`
- [Principia](entities/benchmarks/principia.md) — relational physics tests for video models; pages-only site — `benchmark, world-model, physics, watch`
- [PRISM-Bench](entities/benchmarks/prism-bench.md) — audio-centric T2AV diagnostic benchmark — `benchmark, audio, video, watch`
- [KAIROS video-language dataset](entities/benchmarks/kairos-video-language.md) — fine-grained video-language dataset; NOT the Kairos world model — `benchmark, dataset, video, watch`
- [VidHalLoc](entities/benchmarks/vidhalloc.md) — video hallucination detectors peak at 34.63%; never trust one detector — `benchmark, video, hallucination, watch`

- [Hand-object interaction generation](concepts/hand-object-interaction-generation.md) — HOI under foundation models (survey hub) — `hoi, video-generation, survey`
- [Hybrid-policy self-distillation for TI2V (HPSD)](concepts/hybrid-policy-self-distillation-video.md) — internalize I2V-mode quality into base T2V; off-policy SFT failure — `distillation, ti2v, self-distillation, capability-internalization`
- [Context-Matched Distillation (CMD)](concepts/context-matched-video-distillation.md) — causal teacher matches student information set; few-step + online control — `distillation, causal, streaming, video-generation, nvidia`
- [MLLM–DiT fusion for video (BiVidGen)](concepts/mllm-dit-video-fusion.md) — EMA visual tokens + causal AR + explicit token cond; video analog of LLM-as-image-conditioning — `video-generation, mllm, dit, conditioning`

### Meta (wiki operations)

- [Daily research digest cadence (image-gen)](meta/daily-research-digest-cadence.md) — 08:15 LaunchAgent, `wiki/sweeps/YYYY-MM-DD-daily.md`, pairs with gap-detect weekly — `meta, automation, discovery, k93`

## K291 ingest (2026-10-14)

Five generative-media papers. Three robotics/world-model papers filed here were skipped as out of scope.

- [k291-image-gen-wave](concepts/k291-image-gen-wave.md) — wave hub
- [instantfusion](sources/arxiv-instantfusion-shared-latent-interface-2610.13944-2026-10-14.md) — one latent interface across frozen generators
- [gad](sources/arxiv-gad-geometry-attention-distillation-2610.18779-2026-10-14.md) — cross-frame correspondence; +30% matching accuracy
- [deepfake-physics](sources/arxiv-physics-aware-deepfake-detection-2610.18485-2026-10-14.md) — distance–speech consistency as a physical cue
- [diffusion-bounds](sources/arxiv-finite-sample-conditional-diffusion-2610.13851-2026-10-14.md) — learning and discretisation error bounded together
- [tts-on-policy](sources/arxiv-on-policy-one-shot-tts-personalization-2610.17838-2026-10-14.md) — on-policy supervision, not target diversity

## K292 ingest (2026-10-16)

- [omniverifier-c1](sources/arxiv-omniverifier-c1-2610.22355-2026-10-16.md) — decompose a prompt into K sub-questions; score = fraction satisfied — `paper, verification, reward-models, k292`
- [decomposed-graded-verifier](concepts/decomposed-graded-verifier.md) — graded beats binary; pairwise beats pointwise when a reference exists — `concept, verification, reward-models, k292`

## Ingest 2026-11-01 — inbox drain

- [diffusive-dispersive-traveling-waves-and-kinetic.](sources/arxiv-2610.37623-diffusive-dispersive-traveling-waves-and-kinetic-2026-11-01.md) — Within the speed range of the generalized Maxwell construction, the main result classifies the left outgoing profiles by their limiting equilibria. — `paper, ingest-2026-11-01`
- [know-then-draw-a-new-learning-paradigm-for-visua.](sources/arxiv-2610.37626-know-then-draw-a-new-learning-paradigm-for-visua-2026-11-01.md) — The same laws guide a 3B-parameter text-to-image model. — `paper, ingest-2026-11-01`
- [metacognitive-decoding-efficient-inference-for-d.](sources/arxiv-2610.37642-metacognitive-decoding-efficient-inference-for-d-2026-11-01.md) — Experiments across five benchmarks report that the method reduces inference FLOPs by 20.6% on average compared with the most efficient baseline,… — `paper, ingest-2026-11-01`
- [an-ode-based-sampler-for-discrete-diffusion-mode.](sources/arxiv-2610.40618-an-ode-based-sampler-for-discrete-diffusion-mode-2026-11-01.md) — Exponential residual flows: a deterministic sampler for discrete diffusion that preserves the marginals, specialised to masked and uniform diffusion. — `paper, sampler, discrete-diffusion, ingest-2026-11-01`
- [sonoworld4d-from-one-video-to-a-4d-audio-visual.](sources/arxiv-2610.40640-sonoworld4d-from-one-video-to-a-4d-audio-visual-2026-11-01.md) — One monocular video becomes a 4D audio-visual scene: 360 background, foreground motion trajectories, and a synchronized sound field. — `paper, video, spatial-audio, 4d, ingest-2026-11-01`
- [read-allocate-route-role-coupled-tokenization-fo.](sources/arxiv-2610.40647-read-allocate-route-role-coupled-tokenization-fo-2026-11-01.md) — SpecSlot splits DCT bands across slots so only the lowest-frequency slot joins global attention, decoupling detail from attention cost. — `paper, tokenization, efficiency, ingest-2026-11-01`

## v10.11 wave (2026-11-03)

- [a-better-critic-matters-for-distribution-matchin.](sources/arxiv-2610.42135-better-critic-distribution-matching-distillation-2026-11-03.md) — A bigger teacher can collapse distillation when the critic stays small; joint scaling and a step-aware critic fix it. — `paper, distillation, diffusion, ingest-2026-11-03`
- [hierarchical-world-models-with-implicit-dynamics.](sources/arxiv-2610.42146-hierarchical-world-models-implicit-dynamics-2026-11-03.md) — ID-WM separates reachability from control: 38.5% over policy and diffusion planners. — `paper, world-models, planning, ingest-2026-11-03`
- [latent-reasoning-in-continuous-space-for-unified.](sources/arxiv-2610.42149-larc-latent-reasoning-continuous-2026-11-03.md) — LARC: reasoning in continuous space because chain-of-thought is in the wrong substrate for image generation. — `paper, multimodal, reasoning, ingest-2026-11-03`
- [bisect-bilevel-spectral-decomposition-for-low-ra.](sources/arxiv-2611.03574-bisect-bilevel-spectral-lora-2026-11-03.md) — Spectral starvation: locking a LoRA basis before seeing the task refuses available capacity. — `paper, lora, continual-learning, ingest-2026-11-03`
- [structured-visual-landscape-generating-preferred.](sources/arxiv-2611.03597-structured-visual-landscape-2026-11-03.md) — Vis-Lens generates a neuron's preferred image in one pass instead of per-image optimisation. — `paper, interpretability, diffusion, ingest-2026-11-03`
- [reviso-not-all-visual-evidence-deserves-equal-at.](sources/arxiv-2611.03602-reviso-video-captioning-attention-2026-11-03.md) — Reviso: a global preview then selective attention, because uniform sampling misses the event. — `paper, video, captioning, ingest-2026-11-03`

## Link Evaluation v10.11 (2026-11-05)

- [dreamx-latent-action](sources/arxiv-2611.05377-dreamx-latent-action-2026-11-05.md) — A video diffusion model yields compact embodiment-agnostic latent actions: appearance from the prior, motion from the latent. Enables motion transfer. — `paper, video, transfer, ingest-2026-11-05`
- [mobius-motion-language](sources/arxiv-2611.05279-mobius-motion-language-2026-11-05.md) — One motion representation for generation, completion, editing and description; frame-windowed conditional insertion. — `paper, motion, editing, ingest-2026-11-05`

Skipped to `@osint-wiki/sources/arxiv-v10-11-late-skip-no-lane-2026-11-05.md`: `2611.05258` (statistical physics, anomalous diffusion).

## Ingest 2026-11-10 — image-gen wave (9 papers)

Sources:

- [VA-TDM few-step distillation](sources/arxiv-va-tdm-velocity-adversarial-distillation-2611.06796.md) — Velocity adversarial distillation: supervise student velocity fields instead of an unlearnable score. 4-NFE GenEval 0.61→0.67 on SD3.5-M, 0.78→0.80 on FLUX.2 Klein, 61.33% preference over Fast-H3 on MiniMax-H3 33B. — `paper, distillation, few-step, t2i, t2v, ingest-2026-11-10`
- [Number words past ten](sources/arxiv-number-words-past-ten-t2i-2611.06840.md) — Five open T2I models measured with a same-noise test; each has a "reach" past which the number word keeps the layout but not the count. A noised grid raises correct counts from 4% to 59%. — `paper, t2i, counting, prompt-engineering, evaluation, ingest-2026-11-10`
- [AR-Edit streaming video editing](sources/arxiv-ar-edit-streaming-video-editing-2611.09795.md) — In DMD-distilled AR video models Q and K are noise-stable and V diverges, so one cached source-V pass replaces inversion. Training-free real-time stream editing. — `paper, video-editing, streaming, training-free, neurips, ingest-2026-11-10`
- [DISCO diffusion-free score matching](sources/arxiv-disco-diffusion-free-score-matching-2611.09758.md) — One joint score field instead of a time-indexed family makes conditionals exact in principle; diffusion guidance heuristics are shown biased on a 2D GMM. — `paper, score-matching, conditional-sampling, theory, ingest-2026-11-10`
- [MAEM residual-stream inversion](sources/arxiv-maem-residual-stream-inversion-2611.08465.md) — A fine-tuned LM writes text that maximally fires a given residual-stream direction; verifiable by one forward pass. Reads rank-1 LoRA backdoor payloads better than corpus search. — `paper, interpretability, activation-steering, lora, safety, ingest-2026-11-10`
- [GLP protein activation prior](sources/arxiv-glp-protein-activation-prior-2611.09818.md) — A flow-matching model of a frozen host's activations serves as lens and as an on-manifold corrector for steering. Correction fails after re-decoding. Peripheral: protein LMs. — `paper, interpretability, activation-steering, peripheral, ingest-2026-11-10`
- [DiffSequence-Q protein diffusion](sources/arxiv-diffsequence-q-protein-diffusion-2611.08434.md) — Multinomial diffusion with a per-residue structure condition plus one global property target. Quantum auxiliary head; sampling is classical. Peripheral. — `paper, discrete-diffusion, conditioning, peripheral, ingest-2026-11-10`
- [Disorder-blind Mpemba acceleration](sources/arxiv-mpemba-quantum-state-preparation-2611.08424.md) — Quantum relaxation by initial-state design; residual overlap links to a resistor-chain resistance profile. Peripheral physics, no image link. — `paper, quantum, physics, peripheral, ingest-2026-11-10`
- [Pearson type IV drift-diffusion](sources/arxiv-pearson-type-iv-drift-diffusion-2611.06749.md) — Pearson type IV derived as the stationary solution of a Fokker-Planck equation with linear drift and quadratic diffusion. Peripheral mathematics. — `paper, stochastic-processes, physics, peripheral, ingest-2026-11-10`

Concepts:

- [Velocity adversarial distillation](concepts/velocity-adversarial-distillation.md) — Few-step students supervised on velocity fields rather than an estimated score; one derivation covers score distillation, Fisher matching and moment matching. — `concept, distillation, few-step, technique`
- [T2I counting reach](concepts/t2i-counting-reach.md) — Per-model count range where a number word still works, plus the measurement trap (exact match cannot separate following from ignoring) and the count-in-noise workaround. — `concept, t2i, prompt-engineering, evaluation`
- [Value-cache streaming video editing](concepts/value-cache-streaming-video-editing.md) — Identity lives in V, routing in Q/K; cache V once and inject it to edit a stream with no inversion and no training. — `concept, video-editing, streaming, identity-preservation`
- [Single score field for conditional sampling](concepts/single-score-field-conditional-sampling.md) — Why conditioning a family of score fields is a heuristic, and what a single joint field changes; states both exactness regimes. — `concept, score-matching, theory`
- [Activation inversion metamodels](concepts/activation-inversion-metamodels.md) — Read a steering direction or LoRA adapter by generating text that fires it, and verify with a forward pass. — `concept, interpretability, lora, safety`
- [Generative latent prior steering corrector](concepts/generative-latent-prior-activation-steering.md) — Re-noise and de-noise an edited activation back onto the learned manifold; one rule and one honest negative result. — `concept, interpretability, activation-steering, peripheral`
- [Multinomial diffusion with two condition granularities](concepts/multinomial-diffusion-bimodal-conditioning.md) — Per-token structural condition plus one continuous global target in one discrete diffusion objective. — `concept, discrete-diffusion, conditioning, peripheral`
- [Fokker-Planck stationary distributions](concepts/fokker-planck-stationary-distributions.md) — Groups the Pearson-IV and Mpemba papers; the classical stationary-solution and relaxation-rate mathematics adjacent to diffusion sampling. — `concept, stochastic-processes, peripheral`


## Repository Revenue Evaluation (2026-11-11)

- [claude-video](entities/tools/claude-video.md) — Video ingest for agents. **Gemini engine is the default when a key is present** and uploads local files to Google; the local engine runs with no key. — `entity, video, tools, ingest-2026-11-11`
- [malora-margin-lora](sources/arxiv-2611.14397-malora-margin-lora-2026-11-11.md) — A margin explanation for LoRA's forgetting resistance and why adapter merging works. — `paper, lora, theory, ingest-2026-11-11`
- [b3-overlapping-block-diffusion](sources/arxiv-2611.14387-b3-overlapping-block-diffusion-2026-11-11.md) — Two blocks refined in one forward pass, with a self-calibrating open condition. Training-free. — `paper, diffusion, latency, ingest-2026-11-11`
- [energy-based-model-tutorial](sources/arxiv-2611.14383-energy-based-model-tutorial-2026-11-11.md) — 78-page EBM tutorial used as one lens over all of ML: energy, inference, learning. — `paper, tutorial, foundations, ingest-2026-11-11`

## Ingest 2026-11-14 — three arXiv papers (physics, pixel space, MDLM decoding)

Sources:

- [K2V generative keyframing](sources/arxiv-2611.17324-k2v-generative-keyframing.md) — A VLM plans keyframes, an image model renders them, and unmodified Wan2.2 interpolates. Physics-IQ Verified I2V rises 32.2 → 55.0 on 14B and 50.0 on 5B. About $0.47–0.59 per clip. — `paper, video-generation, physics, keyframes, training-free, ingest-2026-11-14`
- [PixVid pixel-space lift](sources/arxiv-2611.17336-pixvid-pixel-space-video.md) — Keep the DiT, drop the VAE. A causal convolutional detailer head plus x-prediction and a larger noise shift. 960×1664 at 480×832 token count; control latency 495 ms → 34 ms. — `paper, video-generation, pixel-space, high-resolution, latency, ingest-2026-11-14`
- [DiVR diffusion verifier for regeneration](sources/arxiv-2611.17320-divr-diffusion-verifier-regeneration.md) — A verifier that shares the generator backbone decides when to re-sample a block, labelled by final-answer correctness. 35.3 → 43.4 on five benchmarks. Adjacent: MDLM text, not image. — `paper, mdlm, decoding, verifier, peripheral, ingest-2026-11-14`

Concepts:

- [Training-free keyframe conditioning](concepts/training-free-keyframe-latent-conditioning.md) — Write keyframes into the first-frame channel at latent-block ends. Mask, slot index, repeat-keyframe and colour-drift rules. — `concept, video-generation, keyframes, conditioning, wan`
- [Frame-wise pixel-space video generation](concepts/framewise-pixel-space-video-generation.md) — The lift recipe: fitted pixel-to-latent init, convolutional detailer head, x-prediction, larger noise shift, Euler sampler. What per-frame tokens buy. — `concept, video-generation, pixel-space, high-resolution, latency`
- [Outcome-supervised block regeneration](concepts/outcome-supervised-block-regeneration.md) — Regenerate a region, not an element; score the partial state by predicted outcome; spend the budget on early blocks. Mapping to image and video diffusion. — `concept, diffusion, decoding, verifier, inference-time`

## Ingest 2026-11-22 — seven arXiv papers (latency, watermarking, RL steering, distillation, latent action)

Sources:

- [FastFrames interactive-latency video](sources/arxiv-2611-23226-fastframes-interactive-latency-video.md) — Profile first, then replace the VAE decoder and the KV-cache write. 1.3B at 36 ms per frame (28 RPS) on one B200; 14B at 45 ms on 8 GPUs. Reaches 52 ms on a camera-control model. — `paper, video-generation, latency, interactive, autoregressive, wan, ingest-2026-11-22`
- [Black-box semantic watermark](sources/arxiv-2611-23208-black-box-semantic-watermark.md) — Distortion-free selection among N candidates, keyed by a semantic code. Works on closed APIs. AUROC 0.978 for 5-image batches on GPT Image; single-image TPR capped at N × FPR. — `paper, watermarking, provenance, black-box, persona-ops, persona-provenance, ingest-2026-11-22`
- [RL post-training as activation steering](sources/arxiv-2611-26627-rl-post-training-activation-steering.md) — Fixed steering vectors, 65× smaller than a rank-32 LoRA, recover 90.0–96.3% of RL reward gain on six image models and 89.8–111.9% on two video models. — `paper, rl, post-training, activation-steering, lora, sd3, flux, wan, ingest-2026-11-22`
- [Posterior Matching Distillation](sources/arxiv-2611-26629-posterior-matching-distillation.md) — Tilt=Shift identity turns a tilted posterior mean into one teacher call. Best four-step FID on SDXL (19.14) and FLUX.2 klein 4B (24.12), with a large diversity lead. — `paper, distillation, few-step, diversity, sdxl, flux, ingest-2026-11-22`
- [One Prior, Two Dynamics latent action](sources/arxiv-2611-26617-one-prior-two-dynamics-latent-action.md) — One video DiT serves as both inverse and forward dynamics. GR-1 EEF R² 0.277 against 0.149. Robotics; one video-reuse lesson. — `paper, video-generation, latent-action, robotics, wan, adjacent, ingest-2026-11-22`
- [TEMPO PDE operator learning](sources/arxiv-2611-21344-tempo-pde-operator-learning-skip.md) — Mixture of POD bases for parametric PDEs; 18.61% against 19.61% on Burgers'. Peripheral SKIP. — `paper, scientific-ml, peripheral, skip, ingest-2026-11-22`
- [Train After You Measure pre-registered curve](sources/arxiv-2611-21393-train-after-you-measure-skip.md) — Pre-registered LoRA learning curve on one user's email labels; 4 of 5 hypotheses refuted. Peripheral SKIP, evaluation method only. — `paper, evaluation, lora, text-classification, peripheral, skip, ingest-2026-11-22`

Concepts:

- [Interactive latency for autoregressive video](concepts/interactive-latency-autoregressive-video.md) — Latency is not FPS. The VAE decode and the KV write dominate a few-step AR pipeline. Profile share first, then replace. — `concept, video-generation, latency, interactive, systems`
- [Black-box semantic watermarking](concepts/black-box-semantic-watermarking.md) — Distortion-free selection among candidates, keyed by a semantic code. Batch detection beats the single-image ceiling. Attribution for persona accounts. — `concept, watermarking, provenance, black-box, persona-provenance`
- [RL post-training as activation steering](concepts/rl-post-training-as-activation-steering.md) — Most of RL's reward gain is a constant per-block shift. Split reward tuning (vector) from subject learning (LoRA). — `concept, rl, post-training, activation-steering, lora`
- [Posterior matching distillation](concepts/posterior-matching-distillation.md) — Match exponentially tilted conditional means to keep diversity in a few-step student. Tilt=Shift gives one teacher call per target. Any-step sampling. — `concept, distillation, few-step, diversity`
- [Latent action learning with one video DiT prior](concepts/latent-action-learning-video-dit.md) — One pretrained video model as both inverse and forward dynamics; high-noise training forces use of the action. — `concept, video-generation, latent-action, world-model`

## Ingest 2026-11-25 — three arXiv papers (LoRA composition, event simulation, re-cinematography)

Sources:

- [Latent Merger latent-space LoRA composition](sources/arxiv-2611-33048-latent-merger-latent-space-lora-composition.md) — Hypernetwork LoRAs share directions; merging their hypernetwork latents beats TIES, DARE, and SVD compress at a fixed rank. LLM paper, peripheral here. — `paper, lora, merging, hypernetwork, llm, peripheral, ingest-2026-11-25`
- [EventDiffusion native event streams](sources/arxiv-2611-33096-eventdiffusion-native-event-stream.md) — Three-stage diffusion over event counts, pixel allocation, and timestamps. CEFS 0.684 on DSEC against 0.576 for the best simulator. Event-sensor simulation, peripheral. — `paper, event-camera, neuromorphic, simulation, peripheral, reference-only, ingest-2026-11-25`
- [One Take, Many Cameras re-cinematography](sources/arxiv-2611-33147-one-take-many-cameras-recinematography.md) — Audio anchors lip motion across views; an LTX-2.3 LoRA plus a training-free speaker gate turns one wide take into cuttable shots. −59% perceptual error and −97% speech leakage against Wan 3.0. — `paper, video-generation, audio-visual, multi-shot, cinematic, lora, ltx, lipsync, ingest-2026-11-25`

Concepts:

- [Latent-space composition of hypernetwork LoRAs](concepts/latent-space-lora-composition.md) — Generated adapters cluster in a few directions, so rank concatenation loses. Merge at the generator latent, not in weight space. — `concept, lora, merging, adapter-geometry, reference`
- [Generative event-stream simulation](concepts/event-stream-diffusion-simulation.md) — Sample counts, allocate them to pixels, then sample timestamps. CEFS over EQS. Research horizon for high-frame-rate capture. — `concept, event-camera, neuromorphic, simulation, dataset, reference`
- [Audio-grounded dialogue re-cinematography](concepts/audio-grounded-dialogue-recinematography.md) — Speech is view-invariant. Condition a video diffusion model on source tokens, a target frame, and clean audio; gate per speaker. — `concept, video-generation, audio-visual, multi-shot, cinematic, lipsync, lora`

## Ingest 2026-11-29 — three arXiv papers (streaming VAE, pixel-space matting, anchor camera)

Sources:

- [LiveVAE streaming video VAE](sources/arxiv-2611-34912-livevae-streaming-video-vae.md) — A 7×7 spatial and 2-frame temporal window holds 95–100% and 71–99% of a pretrained VAE's influence. Causal window attention plus a bounded KV cache gives a drop-in VAE: 5.2–6.2× encoder and 3.0–3.3× decoder speedup on MiniMax-H3, 4.7–6.5× decoder on Wan2.2 at equal PSNR. — `paper, video-vae, streaming, efficient-inference, causal-attention, wan, minimax, ingest-2026-11-29`
- [PixelMatte pixel-space image matting](sources/arxiv-2611-34929-pixelmatte-pixel-space-image-matting.md) — Pixel-space DiT matting with no VAE and no adapter; the backbone's patch embedding pairs image, trimap, and noisy alpha. SAD and Grad down 30–44% against RenderMatte. Matting only; compositing relevance. — `paper, image-matting, pixel-space, compositing, trimap, partial-fit, ingest-2026-11-29`
- [AnyCam anchor-object camera](sources/arxiv-2611-34944-anycam-anchor-camera-video-generation.md) — Represent the camera with a reconstructed anchor object instead of camera parameters or a depth warp. Scale-aware, view-complete, object-relative; H-Concat layout stays streamable. AnyCam-AR streams at 3.63 FPS. — `paper, video-generation, camera-control, single-image-to-video, streaming, adobe, ingest-2026-11-29`

Concepts:

- [Streaming video VAE with causal window attention](concepts/streaming-vae-causal-window-attention.md) — The VAE, not the sampler, is often the latency floor. Local windows suffice; distill a streaming VAE that keeps the teacher latent. The lowest-risk latency swap. — `concept, video-vae, streaming, efficient-inference, causal-attention, latent-diffusion`
- [Pixel-space image matting for compositing](concepts/pixel-space-image-matting.md) — Matting is a high-frequency task a latent codec blurs. Pixel-space diffusion predicts alpha directly with no decoder in the path. Image-only; compositing use. — `concept, image-matting, pixel-space, compositing, alpha`

## Ingest 2026-12-03 — three arXiv papers (portrait reshooting, amodal intrinsic layers, one off-topic skip)

Sources:

- [SimShoot aesthetic portrait reshooting](sources/arxiv-2611-37825-simshoot-aesthetic-portrait-reshooting.md) — Edit the shoot, not the shot. A VLM planner, a video-diffusion action simulator, and a VLM selector run a closed loop. Coarse-to-fine frame selection turns "how far" into a visual choice. 83.71% targeted instruction completion against 75.40% for FLUX 3 Klein; +15.47% open-ended PortraitAes-Structure. Seven rank-16 LoRAs on a frozen MiniMax H3. — `paper, portrait, image-editing, pose, expression, camera-control, relighting, agent, video-simulator, lora, minimax, ingest-2026-12-03`
- [IntrinsicLayers amodal intrinsic layers](sources/arxiv-2611-37846-intrinsiclayers-amodal-intrinsic-layers.md) — One forward pass returns a complete amodal foreground, an object-free background, and albedo, normal, metalness, roughness, transmission, and emission maps. A frozen inserter supervises through the scene's response to the attributes. Albedo PSNR 21.56 against 15.05 for DiffusionRenderer. Qwen-Image-2.1 with rank-64 LoRA. — `paper, image-editing, amodal-completion, intrinsic-decomposition, layer-decomposition, object-removal, compositing, reinsertion, qwen, ingest-2026-12-03`
- [EchoMERIT clinical echo agent](sources/arxiv-2611-37877-echomerit-clinical-echo-agent.md) — Clinical echocardiography verification agent. No image generation and no image editing. Recorded and skipped. — `paper, medical-imaging, agent, peripheral, skip, ingest-2026-12-03`

Concepts:

- [Aesthetic portrait reshooting with a video action simulator](concepts/aesthetic-portrait-reshooting.md) — Split "which adjustment" from "how far". Simulate one action as a transition clip, then pick the frame. Isolation inside each clip is what lets the closed loop keep prior edits. Excludes retouching and grading by design. — `concept, portrait, image-editing, pose, expression, camera-control, agent, frame-selection, video-simulator`
- [Amodal intrinsic layer decomposition for object reinsertion](concepts/amodal-intrinsic-layer-decomposition.md) — A reusable asset needs completeness, decoupling, and a clean plate. Render each scene with and without the object to manufacture the removal ground truth. When an attribute's effect is diffuse, supervise the rendered effect, not the map. — `concept, image-editing, amodal-completion, intrinsic-decomposition, layer-decomposition, object-removal, compositing, reinsertion`

Entities:

- [SimShoot](entities/models/simshoot.md) — Closed-loop portrait reshooting system. Seven rank-16 LoRAs on frozen MiniMax H3, 39-frame clips at 24 fps, 3.29 video-generation calls per portrait. Inherits the MiniMax H3 territorial licence restriction. — `entity, model, portrait, image-editing, agent, video-simulator, lora, minimax`
- [IntrinsicLayers](entities/models/intrinsiclayers.md) — Six-stream joint denoiser plus a frozen IntrinsicInsert companion and the IntrinsicPairs dataset. Qwen-Image-2.1 base, 40-step Euler at 1024². Workstation class. — `entity, model, image-editing, amodal-completion, intrinsic-decomposition, object-removal, compositing, qwen`

## Ingest 2026-12-06 — six arXiv papers (video reshooting, cache memory, native AR, token budget, two skips)

Sources:

- [Rover — interaction-preserving video reshooting](sources/arxiv-2612-04354-rover-interaction-preserving-video-reshooting.md) — Re-render an existing video from a new camera path and keep hand–object and robot–object contact. Fine-tunes Wan2.1-I2V-14B on 13.5K generated interaction clips. 71.6% and 63.6% of interaction-fidelity votes in a blinded study; hand pose error 6.16 mm against 6.70 mm. No code released. — `paper, video-generation, reshooting, novel-view, camera-control, interaction, nvidia, ingest-2026-12-06`
- [LiteCa — memory-efficient feature caching](sources/arxiv-2612-06318-liteca-memory-efficient-feature-caching.md) — Compress the feature cache itself, not the step schedule. AdaLN gates are low-rank, so L module caches collapse to K+1 aggregated caches. Cache memory falls 90–99% and speed reaches 4.88× on FLUX.1-dev; TaylorSeer on HunyuanVideo drops from 28.4 GiB to 0.93 GiB. Training-free and plug-and-play. — `paper, inference, caching, memory, adaln, flux, qwen-image, hunyuanvideo, ingest-2026-12-06`
- [NAR — native autoregressive few-step video diffusion](sources/arxiv-2612-04334-native-autoregressive-few-step-video-diffusion.md) — Trains AR video from scratch instead of adapting a bidirectional model. Independent KV writer, Decoupled Muon, and Causal Score Distillation. NAR-0.6B-4step reaches 44.07 FPS at 0.04 s; the 2B model tops Wan2.1-1.3B on VBench. No weights. — `paper, video-generation, autoregressive, distillation, few-step, ingest-2026-12-06`
- [ScaleTok — how latent token budgets should scale](sources/arxiv-2612-06314-scaletok-latent-token-budgets.md) — A tokenizer study, not a model. Square-root allocation reaches linear reconstruction fidelity with half the visual tokens at 512², and −53% DiT FLOPs with gFID 1.73 against 1.84. Class-conditional ImageNet and ViT-B only. — `paper, tokenizer, vae, latent-diffusion, dit, efficiency, ingest-2026-12-06`
- [LoopDrive — compact autonomous driving](sources/arxiv-2612-06316-loopdrive-autonomous-driving.md) — Off-topic. End-to-end driving with looped encoder and decoder blocks. No image or video generation. Recorded and skipped. — `paper, autonomous-driving, peripheral, skip, ingest-2026-12-06`
- [AfterMath — 3D world motion prediction](sources/arxiv-2612-04328-aftermath-3d-world-motion.md) — Off-topic. Predicts 3D point trajectories from hand or robot actions with a video diffusion backbone, no pixel output. Robotics and world-model work. Recorded and skipped. — `paper, world-model, robotics, 3d-trajectory, peripheral, skip, ingest-2026-12-06`

Concepts:

- [Interaction-preserving video reshooting](concepts/interaction-preserving-video-reshooting.md) — Geometry gives the camera, the generator gives the interaction. Keep the unwarped source as an appearance anchor and let rays and coordinate maps carry the viewpoint. Generated clips supply the training coverage that multi-view capture cannot. — `concept, video-generation, reshooting, novel-view, camera-control, interaction`
- [Low-rank AdaLN feature cache](concepts/low-rank-adaln-feature-cache.md) — Feature caching trades compute for memory; this compresses the memory too. Split the AdaLN gate into a time-varying basis and static module weights, then keep rank K as the memory dial. Test-Time Correction recovers quality. — `concept, inference, caching, memory, adaln, diffusion`
- [Native autoregressive video pretraining](concepts/native-autoregressive-video-pretraining.md) — The adaptation tax of starting from a bidirectional model is avoidable. Train causal from the start, decouple the KV writer, and distill with a causal teacher. The sampler gets cheap; the VAE and KV write do not. — `concept, video-generation, autoregressive, pretraining, distillation`
- [Latent token budget allocation](concepts/latent-token-budget-allocation.md) — Linear token growth with area makes attention cost quadratic. A square-root budget holds quality with half the tokens. The evidence is class-conditional ImageNet, so treat it as a design rule, not a checkpoint. — `concept, tokenizer, vae, latent-diffusion, efficiency`

Entities:

- [Rover](entities/models/rover.md) — NVIDIA reshooting system. Wan2.1-I2V-14B base, four conditions, 49 frames at 832×480, 50 steps. No code or weights stated. — `entity, model, video-generation, reshooting, camera-control, nvidia`
- [LiteCa](entities/models/liteca.md) — Training-free cache compressor for TaylorSeer, HiCache, CG-Taylor, and FreqCa. Tested on FLUX.1-dev, Qwen-Image-2512, Z-Image, HunyuanVideo, Wan2.1, and MiniMax-H3. — `entity, model, inference, caching, memory, adaln`
- [NAR](entities/models/nar-video.md) — Native AR video family at 0.6B and 2B. CSD distillation, 44.07 FPS at 4 steps on one H200. No weights. — `entity, model, video-generation, autoregressive, few-step`
- [ScaleTok](entities/models/scaletok.md) — Continuous tokenizer with an adjustable latent budget; CAPE for aspect ratios. ViT-B/16, ImageNet-1K, no code. — `entity, model, tokenizer, vae, efficiency`

## Link Evaluation v10.15 (2026-12-06)

- [Scrolltide AI Studio skill — scroll-driven website skill pack](sources/eval-v1015-url-01-scrolltide-ai-studio-skill.md) — Context. MIT instructions and a Playwright multi-checkpoint QA script (`scrollshot.mjs`), but the 9 bundled library builds are proprietary and the pack cannot be vendored. Harness NONE. — `eval-v10.15, context, skill-pack, playwright, qa, licence-mixed`
- [Upscayl — desktop AI image upscaler](sources/eval-v1015-url-11-upscayl.md) — Context. AGPL-3.0 plus a reported non-functional PostHog opt-out. Both disqualify vendor-in. Harness NONE. Prefer a BSD-3-Clause Real-ESRGAN CLI. — `eval-v10.15, context, upscaling, esrgan, electron, agpl`

## GitHub Repo Evaluation batch (2026-12-06)

- [python-interpreter-node — unsandboxed exec() ComfyUI node](sources/eval-gh-v1015-url-15-python-interpreter-node.md) — Pass. ComfyUI-adjacent, but no lane needs inline Python in a graph. [UNSAFE] in ComfyUI Manager, no LICENSE file, broken on ComfyUI 0.3.43, stale. Harness NONE. — `eval-gh-v10.15, pass, comfyui, custom-node, exec, no-licence`

## Ingest 2026-12-08 — CodeV, VLIR, and one off-topic paper

- [CodeV — video generation via agentic coding](sources/arxiv-2612-07890-codev-agentic-coding-video.md) — Executable Three.js proxy written by an agent, then a diffusion renderer (MiniMax-H3 base) adds realism. CodeVid-Bench: code 0.870 action and 0.891 camera accuracy vs Seedance 2.5 0.819/0.847. No weights or code stated. — `paper, video-generation, agentic-coding, code-proxy, camera-control, tencent, ingest-2026-12-08`
- [VLIR — identity reranking for text-to-image person retrieval](sources/arxiv-2612-07762-vlir-identity-reranking-tipr.md) — Retrieval, not generation. One VLM gives a match score and an identity embedding; identity-conditioned pooling copies the best view's score to same-person views. 9.5× GPU saving on top-10 recall. Peripheral. — `paper, retrieval, person-reid, vlm, identity, peripheral, ingest-2026-12-08`
- [LLM introspection via verbalization — off-topic](sources/arxiv-2612-07921-llm-introspection-verbalization-workshop.md) — Off-topic for image-gen. Despite the "formatting instructions" title, it is an LLM interpretability paper: verbalized introspection collapses under a prompt/direction decorrelation test. Recorded and skipped. — `paper, interpretability, llm, off-topic, skip, ingest-2026-12-08`

Concepts:

- [Code-proxy video control](concepts/code-proxy-video-control.md) — Code carries structure, the diffusion model carries appearance. The proxy is verifiable before render compute. More exact on motion and camera than prompt-level structure injection. — `concept, video-generation, code, agentic-coding, control, camera-control`

Entities:

- [CodeV](entities/models/codev.md) — Tencent agentic-coding video system. Three.js proxies, hierarchical agents, MiniMax-H3 renderer. WATCH; no weights or code stated. — `entity, model, video-generation, agentic-coding, code-proxy, tencent`

## Ingest 2026-12-10 — four arXiv papers (sparse editing, world dataset, test-time scaling, program control)

Sources:

- [Revelio — sparse edit maps](sources/arxiv-2612-11698-revelio-sparse-edit-maps.md) — A map predictor marks the tokens an edit will change; a sparse editor denoises only those and copies the rest. 2.8 to 3.9× less DiT compute, exact preservation, drift-free multi-turn. No code stated. — `paper, image-editing, video-editing, sparse-tokens, multi-turn, uiuc, pixocial, ingest-2026-12-10`
- [WorldRender — proxy world-model dataset](sources/arxiv-2612-11702-worldrender-proxy-world-model-dataset.md) — 461 game maps, 3,699 revisit trajectories, RGB plus fine/medium/coarse proxies, depth, normals, flow, material buffers. Adds a geometry-guided memory step and an appearance-memory benchmark. Serves both training and evaluation. — `paper, dataset, world-model, video-generation, memory, revisit-consistency, tencent, ingest-2026-12-10`
- [Test-time scaling for visual generation](sources/arxiv-2612-11710-test-time-scaling-visual-generation.md) — Compares sampler depth, parallel breadth, step-by-step construction, iterative refinement and hybrid policies under fixed budgets. Breadth for simple prompts, refinement for many bindings, hybrid for correctness. Verifier quality is the bottleneck. — `paper, inference, test-time-scaling, verifier, compute-cost, cmu, ingest-2026-12-10`
- [Program2Video — visual-program DSL control](sources/arxiv-2612-13678-program2video-visual-programs-dsl.md) — A DSL program compiles to one world-time schedule and a control video; a LoRA-tuned DiT follows it. Trained only on motion-graphics templates. +12 points over Wan 2.2 on Physics-IQ Verified. Code at acceptance. — `paper, video-generation, control, dsl, program, camera-control, adobe, ingest-2026-12-10`

Concepts:

- [Sparse edit maps](concepts/sparse-edit-map-local-generation.md) — Compute follows the edit region. Unedited tokens are copied, not regenerated, so preservation is exact and multi-turn chains do not drift. Complementary to caching and layered compositing. — `concept, image-editing, sparsity, content-preservation, inference-cost`
- [Test-time scaling for visual generation](concepts/test-time-scaling-visual-generation.md) — Breadth, depth, construction, refinement, hybrid. Match the policy to prompt complexity and deployment bottleneck. Every strategy except depth needs a reliable verifier. — `concept, inference, test-time-scaling, verifier, compute-economics`

## Link evaluation 2026-12-12 — MapLibre GL JS (2 pages)

URL 1 of the Multi-Wiki Batch Evaluation. Graded Integrate. The premise failed at Phase-0, and the action became a version pin.

Sources:

- [maplibre-gl-js eval](sources/eval-2026-12-12-url-01-maplibre-gl-js.md) — Integrate premise failed: CVE-2026-85061 was fixed in 6.4.1 and Atlas101 pins 6.20.0, so it is not vulnerable. Real defect: `"maplibre-gl": "latest"` in package.json. Pin the version. — `eval, maplibre, map-rendering, cartography, supply-chain, ingest-2026-12-12`

Entities:

- [MapLibre GL JS](entities/tools/maplibre-gl-js.md) — BSD-3-Clause WebGL2 vector tile renderer. v6.15 planar projections, v6.20 blend modes. Safe at 6.20.0; pin the spec. — `entity, tool, renderer, maplibre, cartography, license-bsd`

## Multi-Wiki Batch Evaluation 2026-12-12 — URL 16 and File 2

URL 16 of the Multi-Wiki Batch Evaluation and uploaded file 2, batch 2026-12-12. Both are Context with Harness NONE.

Sources:

- [desktop-kit eval](sources/eval-2026-12-12-url-16-desktop-kit.md) — Context. Was `UNVERIFIED_RETRIEVAL`; resolves as MIT, 10 stars, created 2026-12-10. Remotion Mac desktop for demo video without screen recording. Narrow scope, net-additive footprint. Harness NONE. Duplicate of the 2026-12-10 CCC page. — `eval, remotion, video-demo, mac-desktop, skill-pack, ingest-2026-12-12`
- [AI UGC guide eval](sources/eval-2026-12-12-file-02-ai-ugc-guide-skill.md) — Context. Prompt playbook for phone-filmed AI UGC ads on Nano Banana 3 plus Seedance 2.5 via VidLab. No licence, affiliate links, paid cloud API. Keep distilled prompting patterns only. Harness NONE. — `eval, ugc, prompt-engineering, seedance, nano-banana, reference-sheet, ingest-2026-12-12`

## Multi-Wiki Repo Evaluation 2026-12-13 — URL 10

URL 10 of the Cemini Multi-Wiki Repo Evaluation, batch 2026-12-13. Context with Harness NONE.

Sources:

- [live2d-forge eval](sources/eval-2026-12-13-url-10-live2d-forge.md) — Context. MIT, 285 stars. Single image to a Live2D rig: five perception maps, 44 layered PSD components and 27 automated QA gates. Keep the layered decomposition and multi-gate visual QA pattern only. Harness NONE. — `eval, live2d, psd-layers, visual-qa, webgpu, vtuber, ingest-2026-12-13`

## Multi-Wiki Batch Evaluation 2026-12-13 — URL 11 (1 page)

URL 11 of the Cemini Multi-Wiki Repo Evaluation, batch 2026-12-13. Context with Harness NONE.

Sources:

- [LlamaFactory eval](sources/eval-2026-12-13-url-11-llamafactory.md) — Context. Apache-2.0 unified LLM/VLM fine-tuning framework (SFT, LoRA/QLoRA, 100+ models incl Qwen2-VL). Flagship star count NOT FOUND. No gap: Collectibles already ships zero-shot Qwen2.5-VL OCR. Reference only. Harness NONE. — `eval, fine-tuning, vlm, qwen-vl, lora, llamafactory, ingest-2026-12-13`

## Ingest 2026-12-13 — three arXiv papers

Sources:

- [SoPhy](sources/arxiv-2612-17344-sophy-physical-plausibility-self-distillation.md) — Self-distillation for physical plausibility. A keyframe-interpolation teacher transfers pairwise feature relations to a student that never sees keyframes. No external encoder, no extra data. Reported gain over representation-alignment baselines. — `paper, video-generation, physics, self-distillation, keyframe, mbzuai, ingest-2026-12-13`
- [VITRO](sources/arxiv-2612-17345-vitro-refractive-container-extraction.md) — **Dead End for generation.** Gaussian ray tracing reconstructs an object sealed in glass, resin or fluid, then renders it alone at 394 FPS. Diffusion is a repair prior. Reconstruction, not generation. — `paper, 3d-reconstruction, gaussian-splatting, refraction, novel-view, inventory-only, ingest-2026-12-13`
- [Code as Pixels](sources/arxiv-2612-17346-code-as-pixels-image-diffusion-programs.md) — Training-free control at pixel level. A coding agent edits the decoded latent estimate in Python; the frozen model denoises only the masked region. SOTA on 6/7 T2I benchmarks, drift-free multi-turn in 3 rounds. — `paper, image-generation, image-editing, code-agent, pixel-space, multi-turn, usc, ingest-2026-12-13`

Concepts:

- [Keyframe-interpolation self-distillation](concepts/keyframe-interpolation-self-distillation.md) — Extra guidance at training time exposes physical knowledge that free generation hides. Distil it into normal inference. Cheapest physics route, and the least controllable. — `concept, video-generation, physics, self-distillation`
- [Pixel-space programmatic image editing](concepts/pixel-space-programmatic-image-editing.md) — Exact glyphs, counts and masks belong in code, not prompt text or entangled latents. Code edits the pixels; the generator restores realism. — `concept, image-editing, code-agent, pixel-space, drift-free`

## Ingest 2026-12-22 — arXiv batch (18 papers)

| Page | Summary | Maturity |
|------|---------|----------|
| [Qwen-Image-2.1](sources/arxiv-2612.18943-qwen-image-2-1-a-general-fast-and-strong-open-im.md) | Open 7B foundation model unifying T2I, editing and RGBA; 6.70x speedup with prefix KV cache; Qwen-Image-Bench 60.28 | draft |
| [Stein-Bregman Transport](sources/arxiv-2612.18959-stein-bregman-transport-a-unified-theory-of-diff.md) | Unified theory of diffusion, IMM and drifting; WBS one-step CIFAR-10 FID 18.34 at alpha = 1 | draft |
| [EigenMark](sources/arxiv-2612.19030-eigenmark-robust-and-undetectable-image-watermar.md) | Latent-subspace image watermark; mean detection 66.6% -> 95.0% (MS-COCO) across 16 edits | draft |
| [SURROUND](sources/arxiv-2612.22924-surround-camera-controllable-360-video-generatio.md) | Camera-controllable 360° video from sparse views; 6.8 fps streaming AR; Replica PSNR 21.87 | draft |
| [GENMAP](sources/arxiv-2612.22925-genmap-scaling-feed-forward-3d-reconstruction-wi.md) | Feed-forward 3D reconstruction from video diffusion backbones; 30-33% lower pointmap error vs MapAnything | draft |
| [Track Action Model (TAM)](sources/arxiv-2612.22942-track-action-model-repurposing-a-3d-point-tracke.md) | 3D point tracker repurposed as manipulation policy; 32.3% zero-shot WidowX success | draft |
| [Sewing pattern generation](sources/arxiv-2612.24894-multi-part-sewing-pattern-generation-from-garmen.md) | Garment image to part-wise sewing pattern; IoU 0.663, part-count error 0.10 | draft |
| [ENGRAM](sources/arxiv-2612.24945-engram-associative-recall-for-prolonged-test-tim.md) | Associative memory for recurring test-time adaptation; 26/30 wins, 27.2% CIFAR-100-C | draft |
| [BanDiT](sources/arxiv-2612.25139-bandit-pruning-frozen-diffusion-transformers-onc.md) | Frozen DiT pruned once for any budget; 40% compute removed, FID 2.32 vs dense 2.28 | draft |
| [CEVR](sources/arxiv-2612.27210-image-to-code-to-image-bridging-the-photorealism.md) | Photo harness for code-drawn images; KD-DINOv2 down 41-61% vs Canvas 2D | draft |
| [Causal PDD](sources/arxiv-2612.27215-causal-parallel-decoding-distillation-for-few-st.md) | Single-stage few-step causal video distillation; VBench 85.22 at 14B; 16-53 fps streaming | draft |
| [NoLA-VAE](sources/arxiv-2612.27231-noisy-latent-semantics-matter-pushing-the-recons.md) | Noisy semantic alignment for VAEs; image PSNR 32.83 dB, Qwen-Image-Bench 26.37 | draft |
| [Joint Discrete Diffusion](sources/arxiv-2612.29437-joint-discrete-diffusion.md) | CRF head on frozen dLLM; 1.9x throughput at half the steps (weak domain fit) | draft |
| [RankGPO](sources/arxiv-2612.29448-rankgpo-efficient-reward-alignment-for-video-flo.md) | Listwise ranking reward alignment for video flow models; up to 20x less compute | draft |
| [AMoMo](sources/arxiv-2612.29449-amomo-the-future-as-a-query-for-world-motion-mod.md) | Future-attention world motion model; 13.8 cm error vs 24.7 cm; 0.352 s per prediction | draft |
| [LoRA defender adapters](sources/arxiv-2612.30999-defending-against-a-diverse-attack-vector-with-l.md) | DPO-LoRA LLM defenders against diverse attacks; Llama DSR@8 1.000 (weak domain fit) | draft |
| [SAE-Locked LoRA](sources/arxiv-2612.31107-sae-locked-lora-edit-specific-sparse-feature-gra.md) | Sparse-feature gradient routing for LLM knowledge edits; 91.8% after 100 edits (weak domain fit) | draft |
| [ALP-FINEv1.0](sources/arxiv-2612.31163-alp-finev1-0-investigating-kilometre-scale-super.md) | Climate downscaling with diffusion/CFM SR; trends within 0.1 °C (weak domain fit) | draft |
| [Stein-Bregman transport](concepts/stein-bregman-transport.md) | Concept page for the unified transport family behind diffusion, IMM and drifting | draft |
| [Video diffusion 3D reconstruction](concepts/video-diffusion-3d-reconstruction.md) | Concept page for GENMAP-style video diffusion backbones in feed-forward 3D reconstruction | draft |
| [Sewing pattern generation](concepts/sewing-pattern-generation.md) | Concept page for garment-image-to-sewing-pattern generation and full-scale sizing | draft |
| [Associative memory TTA](concepts/associative-memory-test-time-adaptation.md) | Concept page for ENGRAM-style recall of earlier test-time adaptations (peripheral) | draft |
| [Joint discrete diffusion](concepts/joint-discrete-diffusion.md) | Concept page for CRF-head joint sampling in discrete diffusion (peripheral) | draft |
| [LoRA defender adapters](concepts/lora-defender-adapters.md) | Concept page for DPO-LoRA defenders and paired fixed/fresh attack banks (peripheral) | draft |
| [SAE-locked LoRA](concepts/sae-locked-lora.md) | Concept page for frozen-SAE gradient routing in LoRA knowledge editing (peripheral) | draft |
| [Climate super-resolution bias correction](concepts/climate-super-resolution-bias-correction.md) | Concept page for paired vs unpaired climate SR evaluation (peripheral) | draft |

## Ingest 2026-12-22 — late arXiv batch (3 papers)

| Page | Summary | Maturity |
|------|---------|----------|
| [GenDynA](sources/arxiv-2612.35497-gendyna-generating-4d-surface-dynamics-for-stati.md) | Static textured avatar template to dynamic 4D avatar via video diffusion priors; PSNR 26.55, FVD 18.1 vs 71.5 for ExAvatar | draft |
| [WorldFlow](sources/arxiv-2612.35523-states-before-pixels-large-scale-text-to-video-g.md) | Two-stage T2V: native V-JEPA 2.1 state generation then VAE rendering; FVD 83.57 vs 99.37 LTX-2.3; VBench semantic 83.00 | draft |
| [TRACER](sources/arxiv-2612.35525-tracer-temporal-response-aware-calibration-for-e.md) | Post-quantization K/V calibration for causal world models; W3A8 imaging +2.43 avg (up to +5.39); W4A8 latency -30.7% | draft |
| [Static-template 4D avatar generation](concepts/static-template-4d-avatar-generation.md) | Concept page for avatar creation from a static template with video diffusion priors (peripheral) | draft |
| [Representation-space video generation](concepts/representation-space-video-generation.md) | Concept page for world-state-first video generation in native V-JEPA representation space | draft |
| [Quantized causal world models](concepts/quantized-causal-world-models.md) | Concept page for K/V calibration in quantized causal video world models | draft |

## Multi-Wiki Dual-Track Evaluation 2026-12-22 — 1 image-gen item

| Page | Summary | Maturity |
|------|---------|----------|
| [eval 2026-12-22 URL 14 — doorlessai/explainer-video](sources/eval-2026-12-22-url-14-doorlessai-explainer-video.md) | Watch, HARNESS NONE. Agent Skill plus Node.js/Three.js renderer, 132 animation templates, 1080p MP4; MIT via third party; unresolved QAI finding on scripts/quick-render.sh. | draft |

## Ingest 2026-12-30 — arXiv batch (15 papers)

| Page | Summary | Maturity |
|------|---------|----------|
| [Camsistency](sources/arxiv-2612.37715-camsistency-consistent-multi-trajectory-video-re.md) | Training-free cross-view attention routing for consistent multi-trajectory re-rendering; matched pixels up to 2.8x; 4D PSNR +4.2 dB | draft |
| [Demographic bias in T2I](sources/arxiv-2612.37735-demographic-bias-in-text-to-image-generation-a-c.md) | Four-model audit of 84,000 images; female share 6.9-15.7%; prompt debiasing raises it to 41.5-50.8%, MAD -81-98% | draft |
| [VOVR](sources/arxiv-2612.37737-vovr-effective-vision-only-video-restoration.md) | Vision-only one-step video restoration; RealVSR PSNR 19.06->20.29; user study 56.7% | draft |
| [WorldVerse](sources/arxiv-2612.39578-worldverse-any-views-to-compose-one-world-to-tra.md) | Video-diffusion world model with RankRoPE for any view layouts; Orbia 77.41 (first open-source), WorldExam PSNR 26.69 | draft |
| [Quality cue transmission](sources/arxiv-2612.39597-on-the-transmission-of-image-quality-cues-in-vis.md) | Quality cues in vision encoders; block-18 CLIP readout 0.754 SRCC; residual protection 0.744 SRCC at 75.85% zero-shot | draft |
| [SolarWM-Lite](sources/arxiv-2612.39765-solarwm-lite-less-is-more-for-interactive-world.md) | 67k clips and 4k steps cut FVD 23%; WBench 82.7; Orbia 81.41; 24.4 FPS at 768p | draft |
| [CDLM-Solver](sources/arxiv-2612.41338-cdlm-solver-continuous-diffusion-language-models.md) | Training-free CDLM sampler; 1024 tokens in 16 NFEs, 45x faster, Gen-PPL -33-57% (weak domain fit) | draft |
| [DaCapo](sources/arxiv-2612.41409-dacapo-unified-real-time-character-replacement-f.md) | Mask-free minute-scale character replacement; 27.3 FPS at 768p; PSNR 21.89-21.72 over 60 s | draft |
| [VideoGEAR](sources/arxiv-2612.41416-videogear-do-video-generation-and-editing-models.md) | Six-law instruction benchmark; 10.8% human pass rate; judge kappa 0.65 vs 0.29 | draft |
| [DGA](sources/arxiv-2612.45238-reinforcement-learning-for-diffusion-llms-via-en.md) | Energy-based Gibbs RL for diffusion LLMs; Sudoku 91.6%, Countdown 76.6%; 7.4 h training (weak domain fit) | draft |
| [FastRSI](sources/arxiv-2612.45300-fastrsi-technical-report-fast-non-intrusive-recu.md) | Inference-engine RSI; 2.26x trial rate; LLM speedups 1.59-3.89x; Wan2.2 1.46x (partial fit) | draft |
| [LexA](sources/arxiv-2612.45385-lexa-scaling-language-model-adaptation-beyond-gp.md) | CPU-backed lexical adapters; bank 4K->128K raises QA 26.65->88.76%; WikiDYK 33.63% (weak domain fit) | draft |
| [PixelWorld](sources/arxiv-2612.47147-pixelworld-physically-consistent-video-generatio.md) | LLM pixel programming; Physics-IQ 60.46, Last Exam 73.54, PhyGenBench 0.833, PCVE 0.788 | draft |
| [Discrete noise levels](sources/arxiv-2612.47148-which-noise-levels-matter-in-diffusion-on-discre.md) | Log-Sobolev bounds on which noise levels matter in discrete diffusion (theory; weak domain fit) | draft |
| [GenFusion360](sources/arxiv-2612.47188-imagine-a-world-with-an-evolving-panoramic-memor.md) | Evolving panoramic memory for 3D scene generation; PSNR +2.4 dB; update WS-PSNR 14.29->18.53 | draft |
| [T2I demographic bias auditing](concepts/t2i-demographic-bias-auditing.md) | Concept page for cross-model occupational demographic bias auditing and debiasing | draft |
| [Vision-only video restoration](concepts/vision-only-video-restoration.md) | Concept page for VOVR vision-only video restoration | draft |
| [Vision-encoder quality cue transmission](concepts/vision-encoder-quality-cue-transmission.md) | Concept page for how quality cues reach vision-encoder outputs | draft |
| [Continuous diffusion LM sampling](concepts/continuous-diffusion-language-model-sampling.md) | Concept page for CDLM-Solver few-step sampling (peripheral) | draft |
| [Video character replacement](concepts/video-character-replacement.md) | Concept page for minute-scale mask-free character replacement (DaCapo) | draft |
| [Diffusion-LLM Gibbs alignment](concepts/diffusion-llm-gibbs-alignment.md) | Concept page for energy-based RL for diffusion LLMs (peripheral) | draft |
| [Inference-engine RSI](concepts/inference-engine-recursive-self-improvement.md) | Concept page for FastRSI closed-loop serving-engine optimization | draft |
| [CPU-backed lexical adapters](concepts/cpu-backed-lexical-adapters.md) | Concept page for LexA CPU-resident lexical adaptation (peripheral) | draft |
| [Pixel programming](concepts/pixel-programming-video-generation.md) | Concept page for PixelWorld LLM pixel programming | draft |
| [Discrete diffusion noise schedule theory](concepts/discrete-diffusion-noise-schedule-theory.md) | Concept page for log-Sobolev noise-level bounds in discrete diffusion (peripheral) | draft |


