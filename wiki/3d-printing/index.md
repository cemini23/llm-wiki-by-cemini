# Wiki Index

Content-oriented catalog of every page in the wiki. Updated on every ingest. Read this first when answering a query — drill into pages only after scanning here.

Format: each row is `[title](path) — one-line summary — tags`. A ⚠ marker means the stub has quality flags (see the stub's frontmatter).

---

## Sources

### Ingest 2026-12-12 (FDM strength, resin lattice, animatronic mouth)

- [IntentNet — strength optimization of FDM parts (arXiv:2612.14877)](sources/arxiv-intent-driven-fdm-strength-optimization-2612.14877.md) — 256 prints → 128 means; DR R² 0.9952, MAPE 1.69%; test rows share train configurations; Creality K1, PLA/PETG/ABS — `paper, FDM, strength, machine-learning, inverse-design`
- [t-VPP tilted-vat lattice printing (arXiv:2612.17221)](sources/arxiv-tilted-vat-photopolymerization-lattice-2612.17221.md) — resin, not FDM; 40 µm pores and 20 µm gaps against a 196 µm penetration-depth prediction; no FDM transfer — `paper, resin, vat-photopolymerization, lattice, non-FDM`
- [Rigid-panel animatronic mouth (arXiv:2612.13795)](sources/arxiv-rigid-panel-animatronic-mouth-2612.13795.md) — hard-surface viseme mechanism from sliding panels on a rubber band; no printer, material or settings — `paper, animatronics, fabrication, design`
- [FDM part strength prediction](concepts/fdm-part-strength-prediction.md) — normalise, rank, keep a margin; the estimate is geometry-specific — `concept, FDM, strength, surrogate`
- [Vat photopolymerization overcuring](concepts/vat-photopolymerization-overcuring.md) — dose accumulation and the 2.3 h_a gap limit; transport, not resolution, sets the floor — `concept, resin, overcuring, non-FDM`

### K293 ingest (2026-10-20)

- [k293-3d-printing-wave](concepts/k293-3d-printing-wave.md) — functional CAD hub — `k293, cad`
- [FunCAD (arXiv:2610.26861)](sources/arxiv-funcad-2610.26861-2026-10-20.md) — 46 mechanism families; test in simulation before the picture counts — `paper, cad, simulation, k293`

### Ingest 2026-10-27 (fabrication methods)

- [Inverse origami (arXiv:2610.34903)](sources/arxiv-2610.34903-inverse-origami-inspired-by-insect-morphogenesis-2026-10-27.md) — a flat sheet encodes a curved surface as a stretching field; printed prototypes unfold into the target — `paper, shape-programming, deployable-structures`
- [AM microwave cavity clock (arXiv:2610.35588)](sources/arxiv-2610.35588-a-low-volume-cold-atom-microwave-clock-with-an-a-2026-10-27.md) — additively manufactured RF cavity inside a working cold-atom clock; SNR 370 at 1 Hz — `paper, additive-manufacturing, end-use-part`

Sources are ingested research material (PDFs, articles, GitHub READMEs, YouTube transcripts). One page per canonical source.

- [Adaptive Input Shaper Design for Unknown Second-Order Systems](sources/2025-aung-adaptive-input-shaper.md) — feedforward TDF input shaper with real-time RLS parameter estimation; simulation only — `paper, control, input-shaping, vibration`
- [Self-improving CAD generation agents (arXiv:2605.17448)](sources/arxiv-2605-17448-self-improving-cad-agents.md) — K95 REFERENCE — agent loops for parametric CAD — `paper, cad, agents, k95`
- [AgentsCAD: Multi-agent FDM DFM on STEP (arXiv:2607.02448)](sources/2026-george-agentscad-fdm-dfm.md) — Claude+GPT-4o+MCP overhang DFM; Phase-0 REFERENCE — `paper, cad, agents, FDM, MCP, DFAM`
- [Slicer project compilation / OpenVCAD (arXiv:2607.25326)](sources/2026-wade-slicer-project-compilation.md) — graded FFF → slicer-native `.3mf`; Phase-0 CONDITIONAL-GO research — `paper, slicing, 3MF, OpenVCAD, foaming`
- [Optimistic Verifiable Claims / OVC (arXiv:2607.25517)](sources/2026-corn-optimistic-verifiable-claims.md) — confidential G-code bidding on L2s; Phase-0 REFERENCE — `paper, security, blockchain, MaaS, IP`
- [PrintAnything G-plan point→G-code (arXiv:2607.27729)](sources/2026-hong-printanything-gplan.md) — mesh-free G-code from point clouds; Phase-0 REFERENCE / empty repo — `paper, AI, G-code, point-cloud, Bambu`
- [Multimaterial e2e topology optimization (arXiv:2607.13174)](sources/2026-luo-multimaterial-e2e-optimization.md) — soft-gripper digital materials; soft-robotics background — `paper, multimaterial, soft-robotics, background`
- [Hybrid rigid-soft gripper with self-locking (arXiv:2607.14730)](sources/2026-chen-hybrid-rigid-soft-gripper.md) — AM ratchets + membrane pneumatics; PLA FDM test spheres — `paper, soft-robotics, gripper, FDM`
- [Manufacturing Complex Airtight Soft Pneumatic Actuators (arXiv:2608.13233)](sources/2026-abboodi-airtight-spa-fdm.md) — 5-route process eval; FDM TPU retained; 3×0.32 mm walls seal > 2×0.8 mm; Phase-0 REFERENCE — `paper, soft-robotics, pneumatic, TPU, FDM`
- [Unified geometric design framework for kirigami (arXiv:2608.30032)](sources/2026-jiang-unified-kirigami-design.md) — multi-state inverse kirigami IPM; inertia transposition + angle-defect limits; TPU demo; Phase-0 REFERENCE — `paper, kirigami, metamaterials, shape-morphing`
- [MONORIGAMI SLA origami folding actuators (arXiv:2609.00751)](sources/2026-jang-monorigami-sla-origami-pneumatic.md) — Form 3 Flexible 80A monolithic vacuum modules; composable multi-DoF; Phase-0 REFERENCE (SLA not FDM) — `paper, origami, pneumatic, SLA, haptics`
- [Physical reservoir computing — pneumatic soft arm (arXiv:2609.02157)](sources/2026-hebbalmanjunath-prc-pneumatic-soft-arm.md) — sealed vs coupled pouch topology; 2–3 sensors enough; Phase-0 REFERENCE — `paper, soft-robotics, PRC, sensing`
- [Multi-vine robot + working channel (arXiv:2609.03758)](sources/2026-kashef-multi-vine-working-channel.md) — dual eversion vines; colon phantom 90°; Phase-0 REFERENCE — `paper, vine-robot, medical, soft-robotics`
- [Monolithic Force-Proprioception Soft Actuator (arXiv:2609.24499)](sources/2026-huang-mfps-monolithic-force-proprioception.md) — conductive-TPU actuator + sensor from one material in one FDM step; 40° bend / 12.5 N / 26.9% resistance change; TPU hysteresis unsolved; Phase-0 REFERENCE — `paper, soft-robotics, TPU, FDM, conductive, origami`
- [Cosserat Modeling of Trimmed Helicoid Soft Arms (arXiv:2609.25264)](sources/2026-qin-cosserat-trimmed-helicoid.md) — separated-section constitutive law; summed-section baseline errs 25–92% vs ~7–8%; **TPU 95A on a Bambu H2D**; Phase-0 REFERENCE — `paper, soft-robotics, TPU, Bambu, H2D, continuum, modeling`
- [ChunkVLA-AM — VLA deployment for AM part retrieval (arXiv:2610.01856)](sources/2026-liu-chunkvla-am-vla-deployment.md) — OpenVLA-OFT + LoRA + 8-step chunks on a FAIRINO FR3; zero-shot MAE 179.60–650.12 mm → 1.74 mm; **39/42 (92.9%)** physical; first VLA **deployment/failure-mode** paper; Phase-0 REFERENCE — `paper, VLA, AM, robotics, deployment, failure-modes, OpenVLA, LoRA`
- [PneuTac — MPM + Gaussian splatting simulator for tactile soft robots (arXiv:2609.38418)](sources/2026-zhong-pneutac-mpm-gaussian-tactile.md) — unified MPM-3DGS sim of soft pneumatic body + tactile gel; one-image calibration; 3000× surrogate speedup; sim-augmented demos beat real-only on egg/card but not switch; **PolyJet, not FDM**; Phase-0 REFERENCE — `paper, soft-robotics, tactile, simulation, MPM, Gaussian-splatting, pneumatic, PolyJet`
- [arXiv lane noise triage — overnight fetch 2026-07-16](sources/2026-arxiv-lane-noise-triage-jul16.md) — 2/4 accept (AgentsCAD + multimaterial) — `meta, triage, arxiv, digest, noise`
- [arXiv lane noise triage — overnight fetch 2026-07-17](sources/2026-arxiv-lane-noise-triage-jul17.md) — hybrid gripper accept; exoglove re-fetch → reject stubs — `meta, triage, arxiv, digest, noise`
- [arXiv lane noise triage — overnight fetch 2026-07-18](sources/2026-arxiv-lane-noise-triage-jul18.md) — empty inbox; reject-stub skipped-dup confirmed for 07958 — `meta, triage, arxiv, digest, noise`
- [REJECT stub — soft exogloves (arXiv:2607.07958)](sources/2026-reject-arxiv-2607-07958-soft-exogloves.md) — fetch-dedupe only — `meta, reject-stub`
- [REJECT stub — soft-robot continual learning (arXiv:2607.06740)](sources/2026-reject-arxiv-2607-06740-soft-robot-continual-learning.md) — fetch-dedupe only — `meta, reject-stub`
- [One-Shot Camera-Based Extrusion Optimization for High Speed FFF](sources/2025-lin-camera-extrusion-optimization.md) — two calibration prints + phone camera → optimized G-code; 2× quality-equivalent speed on Ender-3 V2 (1600→3600 mm/min) — `paper, vision, extrusion, high-speed-fdm`
- [Real time fault detection using CNN + acoustic signals](sources/2023-waheed-acoustic-cnn-fault-detection.md) — microphone + spectrogram + CNN classifier for clog / breakage / pulley skip — `paper, fault-detection, CNN, acoustic, ML`
- [Closed Loop Reference Optimization for Extrusion AM](sources/2025-hoteit-closed-loop-extrusion-lqr.md) — LQR over Force-Controlled Printing; 39.57% RMS error reduction — `paper, control, extrusion, LQR, closed-loop`
- [Multimodal Sensor Fusion for AI-Based Fault Detection](sources/2025-waheed-multimodal-sensor-fusion.md) — acoustic + vibration + thermal fusion; outperforms single-modality baselines — `paper, fault-detection, sensor-fusion, AI, multimodal`
- [QuietPrint: Protecting 3D Printers Against Acoustic Side-Channel Attacks](sources/2026-asgar-quietprint-acoustic-defense.md) — Stealth Head Movement: convex-hull G-code rewrite, ~55% time overhead — `paper, security, defense, acoustic, g-code-rewrite`
- [Firewall3D: Hardware Firewall vs Firmware Attacks](sources/2026-asgar-firewall3d-firmware-hardware.md) — bump-in-the-wire PCB; Phase-0 REFERENCE/NO-GO hobby — `paper, security, defense, firmware, hardware`
- [Side-Channel Attacks Bypass Protection in 3D Printers (AMNC eval)](sources/2026-yocam-amnc-bambu-side-channel.md) — first deployed AMNC eval on Bambu P1P/A1 Mini; acoustic at chance; vibration partial — `paper, security, side-channel, bambu, AMNC`
- [arXiv lane noise triage — overnight fetch 2026-06-20](sources/2026-arxiv-lane-noise-triage-jun20.md) — reject-all triage for 5 off-topic Exa arXiv hits; query tighten follow-up — `meta, triage, arxiv, digest, noise`
- [arXiv lane noise triage — overnight fetch 2026-06-21](sources/2026-arxiv-lane-noise-triage-jun21.md) — second reject-all; publisher URLs carry signal; arxiv auto-fetch disabled — `meta, triage, arxiv, digest, noise`
- [arXiv lane noise triage — overnight fetch 2026-06-22](sources/2026-arxiv-lane-noise-triage-jun22.md) — third reject-all; global auto-fetch disabled — `meta, triage, arxiv, digest, noise`
- [arXiv lane noise triage — overnight fetch 2026-07-15](sources/2026-arxiv-lane-noise-triage-jul15.md) — 1/5 accept (Firewall3D) after fetch re-enable — `meta, triage, arxiv, digest, noise`
- [OrcaSlicer V2.4.2 maintenance release](sources/2026-orcaslicer-2-4-2-release.md) — profiles/cloud/Bambu plugin reliability patch — `news, OrcaSlicer, release`
- [Bambu × Pop Mart MakerWorld IP settlement](sources/2026-bambu-popmart-makerworld-ip-settlement.md) — Labubu fan-models delisted; platform copyright risk — `news, MakerWorld, IP, Bambu`
- [One Video to Steal Them All: 3D-Printing IP Theft through Optical Side-Channels](sources/2025-chattopadhyay-one-video-optical.md) — ResNet-50+LSTM recovers G-code from IP-camera video; functional counterfeit key — `paper, security, attack, optical, ResNet, LSTM`
- [Decoding IP — Acoustic and Magnetic Side-Channel Attack on a 3D Printer](sources/2025-jamarani-acoustic-magnetic-decoding.md) — smartphone (mic + magnetometer) + GBDT; 4.47% MTE — `paper, security, attack, acoustic, magnetic, GBDT`
- [Turning Hearsay into Discovery — Industrial PBF Side-Channel Attack](sources/2025-dolgavin-hearsay-pbf-power.md) — first attack on industrial PBF; differential voxelization on power traces; 90.29% TP voxel volume — `paper, security, attack, power, industrial, PBF`
- [A Collaborative Process Parameter Recommender System for Fleets of FDM 3D Printers](sources/2025-wang-collaborative-parameter-recommender.md) — sparse utility matrix + ALS + spectral clustering on 10-printer farm; per-machine tuning at fleet scale — `paper, print-farm, parameter-tuning, ALS, matrix-completion`
- [A Cost-Benefit Analysis of Additive Manufacturing as a Service](sources/2025-ivkic-cost-benefit-maas.md) — Cloud Crafting Platform on Azure; €2.12-€2.24/ring; 400-600% margin; 40/30/20/10% profit share — `paper, MaaS, business, cloud, Azure, distributed-manufacturing`
- [Object Packing and Scheduling for Sequential 3D Printing — CEGAR-inspired Solver](sources/2025-surynek-sequential-printing-cegar.md) — SEQ-PACK+S formalized; Z3 + CEGAR refinement; ships in PrusaSlicer 2.9.1 — `paper, scheduling, sequential-printing, SMT, Z3, CEGAR`
- [Parallelobox: AABB-based Decomposition for Optimized Parallel Printing](sources/2026-hatton-parallelobox-aabb-decomposition.md) — AABB height-field + k-means++ + metaheuristic; dominates Symmetry Slicer + matches/beats Cube Skeleton on complex geometry — `paper, parallel-printing, decomposition, AABB, mesh-clipping`
- [Bambu Lab Official Filament Comparison Guide + Wiki Material Table](sources/2026-bambu-filament-guide.md) — vendor-doc reference: mechanical / thermal / process / hardware-compat / drying tables for PLA/PETG/ABS/ASA/PC/PA/TPU+CF/GF — `vendor-doc, materials, baseline, bambu, reference`
- [VLM-IRIS — Vision-Language Models for Infrared Industrial Sensing in AM](sources/2026-mahjourian-vlm-iris.md) — CLIP ViT-B/32 + magma colormap + centroid prompt ensembling; 100% zero-shot IR build-plate object presence on Prusa MK3S — `paper, VLM, CLIP, infrared, thermal, zero-shot, perception, prusa-mk3s`
- [Towards Logic-Aware Manipulation — τ Knowledge Primitive for VLM Assistants](sources/2025-chen-tau-schema-vlm.md) — 8-field τ schema injects manipulation logic into GPT-4o prompts; 35→89% contact/tolerance specificity on spool-removal plans — `paper, VLM, robot-manipulation, schema, knowledge-base, planning, GPT-4o, smart-manufacturing`
- [CIPHER — Hybrid Reasoning for Perception, Explanation, and Autonomous Action](sources/2025-margadji-cipher.md) — Llama-3.2 + ResNet-152 process expert + LoRA + RAG; 5× MAE reduction (82.92→17.62) on flow rate regression from endoscope images — `paper, VLA, vision-language-action, hybrid-reasoning, RAG, chain-of-thought, regression, process-expert, cambridge`
- [Bambu Toolchain Audit — 25-Repo Phase-0 Evaluation](sources/2026-bambu-toolchain-audit.md) — Gemini-DR-style audit; 2 GO + 1 CONDITIONAL-GO + 22 NO-GO across 4 rejection patterns; closed-firmware-as-feature thesis — `audit, github, phase-0, bambu, toolchain, slicers, firmware, ecosystem-alignment`
- [DuoMorph — FDM + Pneumatic Shape-Changing Interfaces](sources/2026-li-duomorph-fdm-pneumatic.md) — CHI '26; heat-seal + FDM + 4D pre-shape on TPU film; validated on Bambu A1 — `CHI, pneumatic, FDM, 4D, shape-changing`
- [FluxLab — SLA Shape-Changing + SMA Inductive Sensing](sources/2026-lee-fluxlab-sma-sla.md) — TEI '26; FluxIO gyroid SLA + Nitinol spring; not consumer FFF — `TEI, SLA, SMA, sensing, shape-changing`
- [Single-Material 4D via PvP Strain Trapping](sources/2025-iqbal-single-material-4d-pvp.md) — desktop FFF + commercial SMP; ~50% trapped strain; lattice expansion unit cells — `4D, SMP, PvP, FFF, metamaterial`
- [NAT-LCE DIW with Hybrid Cooling](sources/2026-li-lce-nat-diw-hybrid-cooling.md) — DIW liquid-crystal elastomer; background-only for FFF wiki — `LCE, DIW, soft-robotics, background`
- [TinkerXR — AR CAD for Novices](sources/2025-arslan-tinkerxr-ar-cad-novices.md) — SCF '25; Quest 3 in-situ CSG; not day-1 — compare Tinkercad baseline in @concepts/novice-cad-workflows.md — `AR, CAD, novice, open-source`
- [Physics-Informed Extrusion Dynamical Model](sources/2025-looey-physics-informed-extrusion-dynamical.md) — arXiv:2512.11048; reduced-order flow model for control — `extrusion, control, CFD, DIW`
- [Daily digest — OrcaSlicer 2.4 news](sources/2026-06-02-digest-orcaslicer-2-4-news.md) — sweep news stub — `digest, OrcaSlicer, news`
- [Daily digest — Polymaker ABS Pro](sources/2026-06-02-digest-polymaker-abs-pro.md) — sweep vendor stub — `digest, ABS, Polymaker`
- [Berkeley Humanoid Lite — Open-Source 3D-Printed Humanoid](sources/2025-chi-berkeley-humanoid-lite.md) — cycloidal printed gearboxes; <$5k; RL sim-to-real — `robotics, humanoid, open-source, FDM`
- [MEVITA — Open-Source Bipedal Robot (Sheet Metal)](sources/2025-kawaharazuka-mevita-bipedal.md) — JSK Tokyo; critiques fragile print-only bipeds — `robotics, bipedal, open-source`
- [MEVIUS — E-Commerce Quadruped](sources/2024-kawaharazuka-mevius-quadruped.md) — metal quadruped for outdoor durability — `robotics, quadruped, open-source`
- [eFlesh — 3D-Printed Magnetic Tactile Sensors](sources/2025-pattabiraman-eflesh-magnetic-tactile.md) — hobby FDM + magnets + Hall PCB — `robotics, tactile, FDM`
- [M3D-skin — Multi-Material FDM Tactile Sensor](sources/2025-yoshimura-m3d-skin-tactile-fdm.md) — conductive TPU infill sensing — `robotics, tactile, TPU, multi-material`
- [Bed Rotation Mechanism for In-Situ Photogrammetric FDM QA](sources/2011-roberts-bed-rotation-photogrammetry.md) — ingest pass 10–16 — `paper, FDM, research-platform, photogrammetry, legacy`
- [SplatOverflow — Gaussian Splat Hardware Troubleshooting](sources/2024-kwatra-splatoverflow-troubleshooting.md) — ingest pass 10–16 — `paper, tooling, 3D-scan, CAD, HCI`
- [3D-Printed Canine Head Phantom for Veterinary Radiotherapy QA](sources/2024-rotoo-canine-head-phantom-vet.md) — ingest pass 10–16 — `paper, medical, polyjet, phantom, background`
- [THz EM Vortices from Commercial FDM Prints](sources/2025-adams-fdm-thz-em-vortices.md) — ingest pass 10–16 — `paper, photonics, FDM, THz, background`
- [Neuromorphic Anomaly Detection in Laser Powder Bed Fusion](sources/2025-banerjee-neuromorphic-lpbf.md) — ingest pass 10–16 — `paper, LPBF, neuromorphic, anomaly-detection, industrial, background`
- [Spatiotemporal Graph Transformer for LPBF Quality Prediction](sources/2026-pelaez-stgt-lpbf-quality-prediction.md) — STGT dual-attention; R² 0.719 with cross-layer 3D neighborhood on NIST AMMT — `paper, LPBF, graph-transformer, quality-monitoring, industrial, background`
- [Stretchable Strain Sensors via Direct Ink Writing on Silicone](sources/2025-cha-diw-stretchable-strain-sensors.md) — ingest pass 10–16 — `paper, DIW, sensors, soft-robotics`
- [Automated Fabrication of Magnetic Soft Microrobots](sources/2025-clancy-magnetic-soft-microrobots.md) — ingest pass 10–16 — `paper, soft-robotics, magnetic, DIW, background`
- [X-ray CT + AI for AM Process Protocol Prediction (MEX)](sources/2025-khod-xray-ct-am-protocol-ai.md) — ingest pass 10–16 — `paper, AI, X-ray-CT, MEX, process-parameter, background`
- [3D Cal — Open-Source Tactile Sensor Calibration via 3D Printer](sources/2025-kota-3d-cal-tactile-calibration.md) — ingest pass 10–16 — `paper, tactile, open-source, FDM, tooling`
- [TS-ACES — Scalable Smart Factory Embedding for 3D Print Farms](sources/2025-leet-ts-aces-smart-factory.md) — ingest pass 10–16 — `paper, smart-factory, scheduling, print-farm, formal-methods`
- [Microscale UV Nanosecond Laser Sintering of Cu Nanoparticles](sources/2025-liang-microscale-sls-cu-uv.md) — ingest pass 10–16 — `paper, SLS, metal, microscale, background`
- [Five-Finger Soft Hand — Skin and Skeleton 3D Printed as One Unit](sources/2025-miyama-soft-hand-skin-skeleton.md) — ingest pass 10–16 — `paper, soft-robotics, FDM, hand, JSK`
- [Mobile Food Printing in Professional Kitchens — Novice Chef Study](sources/2025-mobile-food-printing-kitchens.md) — ingest pass 10–16 — `paper, food-printing, 3DFP, HCI, background`
- [Slug-Mapper — 3D Printer Repurposed for ULF MRI Field Mapping](sources/2025-morris-slug-mapper-ulfl-mri.md) — ingest pass 10–16 — `paper, tooling, open-source, repurpose, MRI`
- [SE-WDNN Multi-Target Prediction for Continuous-Fiber AM Composites](sources/2025-parvaresh-cfrc-am-se-wdnn.md) — ingest pass 10–16 — `paper, ML, composites, Markforged, background`
- [Noise-Aware Optimization for Parallel Manufacturing Systems](sources/2025-schenka-noise-aware-parallel-optimization.md) — ingest pass 10–16 — `paper, print-farm, Bayesian-optimization, variability`
- [SLS Laser Power Control Sensitivity to Temperature Measurement Noise](sources/2025-toshani-sls-laser-power-noise.md) — ingest pass 10–16 — `paper, SLS, control, uncertainty, background`
- [Production and Manufacturing of 3D Printed Acoustic Guitars](sources/2025-tran-3d-printed-acoustic-guitars.md) — ingest pass 10–16 — `paper, FDM, PLA, musical-instrument, maker`
- [3D-Printed Biocompatible Ionic Polymer Membranes for Soft Actuators](sources/2025-truempler-ionic-polymer-diw.md) — ingest pass 10–16 — `paper, soft-robotics, DIW, actuator, background`
- [STL-to-Stokeslet — Hydrodynamics from Printable Mesh](sources/2026-cheng-stl-to-stokeslet.md) — ingest pass 10–16 — `paper, simulation, STL, background`
- [Thermal Drawing of Fibers from 3D-Printed Preforms](sources/2026-demircali-thermal-drawing-preforms.md) — ingest pass 10–16 — `paper, hybrid-process, fiber, FDM, background`
- [3D-Printed Lithographs for Microscopy Accessibility](sources/2026-faulkner-lithographs-microscopy.md) — ingest pass 10–16 — `paper, accessibility, lithograph, FDM, tactile-art`
- [Technomolecular Materials — 3D-Printed 2D Nanosheets](sources/2026-hamoudi-technomolecular-nanosheets.md) — ingest pass 10–16 — `paper, nanotechnology, DIW, background`
- [Tendon-Actuated Continuum Robots with Tapered TPU Backbone](sources/2026-hansen-tendon-actuated-tpu-backbone.md) — ingest pass 10–16 — `paper, soft-robotics, TPU, continuum, FDM`
- [TastePrint — Layer-Wise Taste via Airbrushed Seasoning](sources/2026-miyatake-tasteprint-food-printing.md) — ingest pass 10–16 — `paper, food-printing, 3DFP, HCI`
- [Robust LQR Control of Cementitious Material Extrusion (RCE/DIW)](sources/2026-mohammadi-rce-lqr-extrusion.md) — ingest pass 10–16 — `paper, extrusion, control, DIW, background`
- [High-Resolution 3D-Printed Plastic Scintillators](sources/2026-moore-plastic-scintillators-sla.md) — ingest pass 10–16 — `paper, SLA, materials, background`
- [Automatic Exposure Control for Tomographic VAM](sources/2026-orth-auto-exposure-vam.md) — ingest pass 10–16 — `paper, VAM, tomographic, process-control, background`
- [LOCABINACONN — 3D-Printable All-Dielectric Inverse Design](sources/2026-passia-locabinaconn-dielectric-sla.md) — ingest pass 10–16 — `paper, SLA, inverse-design, photonics, background`
- [3D-Printed Helical Waveguides for Smith-Purcell Radiation](sources/2026-taleb-helical-waveguide-2pp.md) — ingest pass 10–16 — `paper, photonics, 2PP, background`
- [Unified Multiscale Printer — TVAM + Two-Photon Polymerization](sources/2026-unlu-unified-tvam-2pp.md) — ingest pass 10–16 — `paper, VAM, TVAM, 2PP, volumetric, background`
- [Optical Phased Arrays on Lithium Tantalate (Background Stub)](sources/2026-yue-lithium-tantalate-opa.md) — ingest pass 10–16 — `paper, photonics, OPA, background, stub`
---

## Entities

### Printers

- [Bambu Lab H2D](entities/printers/bambu-h2d.md) — dual-nozzle large-format enclosed; 350×320×325 mm; 350 °C nozzle; **65 °C heated chamber**; optional laser; ~$1,549; specs third-party-sourced, prices conflict — `printer, bambu, h2d, dual-nozzle, enclosed, heated-chamber, large-format`
- [Bambu Lab X1 Carbon (X1C)](entities/printers/x1c.md) — flagship CoreXY enclosed; lidar + AI camera + accelerometer; hardened nozzle; ABS/ASA/composites capable; ~$1,200 — `printer, bambu, x1c, corexy, enclosed, flagship`
- [Bambu Lab P1S](entities/printers/p1s.md) — mid-tier CoreXY enclosed; AI camera + accelerometer (no lidar); same build volume as X1C at ~$700 bare; ABS/ASA non-composite — `printer, bambu, p1s, corexy, enclosed, mid-tier`
- [Bambu Lab A1 (and A1 mini)](entities/printers/a1.md) — entry-level bed-slinger open-frame; AMS Lite; lidar + AI camera; ~$400 (A1) / ~$300 (mini); PLA/PETG/TPU only — `printer, bambu, a1, a1-mini, bed-slinger, open-frame, entry-level`
- [Flashforge Adventurer 5M (and 5M Pro)](entities/printers/flashforge-adventurer-5m.md) — non-Bambu CoreXY; **ships Klipper firmware** (inverts the Bambu closed-firmware thesis); Orca-Flashforge slicer; 220³ mm, 600mm/s; 5M open-frame / 5M Pro enclosed+camera; added for a friend, not the primary reader — `printer, flashforge, adventurer-5m, corexy, klipper, non-bambu, entry-level`

### Materials

- [PLA (Polylactic Acid)](entities/materials/pla.md) — default filament; easiest print, cheapest, widest variant catalog; brittle, low-HDT — `material, filament, FDM, baseline, biodegradable`
- [PETG (Polyethylene Terephthalate Glycol-modified)](entities/materials/petg.md) — functional default; PLA-printability with ABS-like properties; HDT 69°C / HF 87°C — `material, filament, FDM, baseline, functional`
- [ABS (Acrylonitrile Butadiene Styrene)](entities/materials/abs.md) — engineering filament; HDT 100°C, requires enclosed printer (X1C/P1S only) — `material, filament, FDM, baseline, engineering, enclosed-only`
- [ASA (Acrylonitrile Styrene Acrylate)](entities/materials/asa.md) — outdoor/UV-stable variant of ABS; HDT 117°C, same enclosure requirement — `material, filament, FDM, baseline, engineering, enclosed-only, UV-stable`
- [TPU (Thermoplastic Polyurethane)](entities/materials/tpu.md) — flexible elastomer; 95A HF only AMS-compatible (dedicated port); drying required — `material, filament, FDM, baseline, flexible, elastomer`

### Slicers

- [Bambu Studio](entities/slicers/bambu-studio.md) — mandatory native slicer; AGPL-3.0 PrusaSlicer fork; AMS / 3MF / MakerWorld / lidar-calibration integration; LAN-only mode for cloud resilience — `slicer, bambu, AGPL-3.0, GO-tier, ams-integration, 3mf, makerworld`
- [OrcaSlicer](entities/slicers/orcaslicer.md) — community AGPL-3.0 Bambu Studio fork; CONDITIONAL-GO for advanced material calibration only (profile-schema divergence as daily driver) — `slicer, AGPL-3.0, conditional-go-tier, calibration, advanced-tuning, bambu-studio-fork`

### Tools

- [OpenVCAD](entities/tools/openvcad.md) — volumetric multi-material CAD → slicer `.3mf` compiler; CONDITIONAL-GO research (non-commercial license) — `tool, CAD, volumetric, OpenVCAD, phase-0`
- [PrintAnything](entities/tools/printanything.md) — point cloud → G-plan → G-code; Phase-0 REFERENCE (empty GitHub; G-code red-line NO-GO) — `tool, AI, G-code, point-cloud, phase-0`
- [PyKirigami](entities/tools/pykirigami.md) — kirigami deployment simulator (Apache-2.0); Phase-0 REFERENCE — `tool, kirigami, simulation, Python, phase-0`
- [Kickstarter / Autodesk FDM Test V4 Protocol](entities/tools/kickstarter-autodesk-fdm-protocol.md) — Apache-2.0 standardized calibration print (`ksr_fdmtest_v4.stl`); witness features fail in known patterns to surface specific extruder/motion failures — `calibration, benchmark, witness-features, FDM, Apache-2.0, GO-tier, materials-research`
- [Obsidian](entities/tools/obsidian.md) — local-first markdown knowledge-base app; free for personal use; recommended reader for this wiki — `tool, obsidian, knowledge-base, markdown, local-first, free-personal, navigation`
- [Cursor](entities/tools/cursor.md) — IDE + Chat with `@` file refs; **friend handoff AI** (Cursor Pro, not Claude Code) — `tool, cursor, IDE, AI, friend-handoff`
- [reBot-DevArm](entities/tools/rebot-devarm.md) — open-source 6-DOF robotic arm; bisected CNC-aluminum + 3D-print (ABS/TPU 95+) BOM; STEAL-FROM tier for hybrid-manufacturing methodology + infill profiles; CERN-OHL-W-2.0 hardware / Apache-2.0 software — `tool, robotics, robotic-arm, open-hardware, hybrid-manufacturing, ROS2, steal-from`
- [markdown-preview-pluk](entities/tools/markdown-preview-pluk.md) — native macOS markdown previewer with LaTeX + Mermaid; cross-wiki stub (canonical in OSINT wiki); tangential workflow tip for wiki authors — `tool, markdown, previewer, macOS, LaTeX, Mermaid, cross-wiki-stub`
- [Mechanical Engineering Skills](entities/tools/mechanical-engineering-skills.md) — CMU BaratiLab library of 33 agent skills; every number comes from a tested script, not model arithmetic; install copies folders only — `tool, agents, skills, CAD, DFM, verification, phase-0`

### AI design tools

(no individual entity pages yet — see [@concepts/ai-design-tools.md](concepts/ai-design-tools.md) for the Meshy / RodinAI / 3DAIStudio pipeline. Per-platform Phase-0 audits deferred until reader selects platform)

### Marketplaces

(no pages yet — Etsy / MakerWorld / Printables / Cults3D)

### Software

(no pages yet — modeling tools: OpenSCAD / FreeCAD / Blender / Fusion 360)

---

## Concepts

- [FDM / FFF Printing](concepts/fdm-printing.md) — hub page; defines the process and the four open problems on consumer FDM today — `process, FDM, FFF, fundamentals`
- [Input Shaping (Vibration Suppression)](concepts/input-shaping.md) — feedforward filter cancels gantry ringing on direction changes; behind Bambu "Active Tuning" — `control, vibration, feedforward`
- [Extrusion Control](concepts/extrusion-control.md) — pressure advance → camera-based G-code optimization → closed-loop force feedback — `control, extrusion, feedforward, closed-loop`
- [Self-improving CAD generation agents](concepts/self-improving-cad-generation-agents.md) — K95 REFERENCE (2605.17448) — `cad, agents, k95`
- [Fault Detection](concepts/fault-detection.md) — acoustic / vibration / thermal / visual sensors + ML classifier; behind Bambu "AI failure detection" — `ML, monitoring, sensors, fault-detection`
- [High-Speed FDM](concepts/high-speed-fdm.md) — above ~300 mm/s the dominant errors shift from positioning to dynamic mismatch; what makes Bambu fast — `process, high-speed, regime-shift`
- [Side-Channel Attacks on 3D Printers](concepts/side-channel-attacks.md) — six modalities (acoustic / optical / magnetic / power / vibration / thermal) and the attack-tier continuum — `security, side-channel, attack-surface`
- [IP Theft in 3D Printing](concepts/ip-theft-3d-printing.md) — three threat tiers from hobbyist Etsy seller to industrial outsourced AM (MATE) — `security, IP, threat-model, business`
- [G-Code Protection](concepts/g-code-protection.md) — file-level (encryption / streaming / TPM) vs physical-level (SHM / acoustic masking) defenses; coverage matrix — `security, defense, encryption, obfuscation`
- [Slicer Project Compilation (Functionally Graded FFF)](concepts/slicer-project-compilation.md) — continuous design fields → slicer-native `.3mf` (settings meshes / virtual extrusion / ColorMix|FullSpectrum) — `process, slicing, FFF, functionally-graded, 3MF`
- [Print Farm Operations](concepts/print-farm-operations.md) — hub page for the multi-printer regime; per-machine tuning + scheduling + MaaS productization+security — `operations, print-farm, fleet, distributed-manufacturing`
- [Print Job Scheduling](concepts/print-job-scheduling.md) — sequential printing (one printer, many objects) vs parallel decomposition (one model, many printers) — `scheduling, packing, sequential-printing, parallel-printing, optimization`
- [Additive Manufacturing as a Service (MaaS)](concepts/am-as-a-service.md) — economics + security gap of cloud-distributed AM (Cloud Crafting, Shapeways, Hubs, Xometry) vs direct-STL marketplaces (Etsy, MakerWorld) — `business, MaaS, cloud, distributed-manufacturing, economics`
- [Filaments Baseline (PLA / PETG / ABS / ASA / TPU)](concepts/filaments-baseline.md) — decision matrix + mechanical/process comparison + four hardware-compatibility rules (enclosure / drying / AMS-lite / hardened-nozzle) — `materials, filament, FDM, baseline, reference`
- [VLMs in Manufacturing — Sensing / Manipulation / Control / Deployment](concepts/vlm-in-manufacturing.md) — hub for VLM/VLA research applied to FDM AM; four angles: zero-shot perception (VLM-IRIS), schema-anchored planning (τ), hybrid VLA control (CIPHER), **deployment/failure modes (ChunkVLA-AM)** — `VLM, VLA, AI, manufacturing, foundation-models, zero-shot, deployment, failure-modes`
- [Bambu Ecosystem — Closed-Firmware-as-Feature](concepts/bambu-ecosystem-closed-loop.md) — why Bambu's closed appliance architecture is load-bearing for its edge-AI features; the four NO-GO patterns from the 25-repo audit — `bambu, ecosystem, closed-firmware, vendor-lock-in, edge-AI, no-go-patterns`
- [AI Design Tools — Generative 3D for Etsy / MakerWorld Production](concepts/ai-design-tools.md) — Meshy / RodinAI / 3DAIStudio → 3MF → Bambu Studio → AMS pipeline; decorative-only restriction; hallucinated-G-code prohibition — `AI, generative-3D, text-to-3D, 3MF, AMS, MakerWorld, content-pipeline`
- [Wiki Navigation — Reading This Knowledge Base](concepts/wiki-navigation.md) — meta-guide; schema conventions (frontmatter / @path / confidence tags) + Obsidian navigation tricks; **read this on day 1** — `meta, navigation, obsidian, wiki, conventions, schema, reader-handoff`
- [gracia.ai — Gaussian Splatting volumetric video (3D-export angle)](concepts/2026-05-13_gracia-ai-volumetric-3d-export.md) — cross-wiki stub routed from ingest — `cross-wiki`
- [Shape-Changing Interfaces — FDM and Adjacent Modalities](concepts/shape-changing-fdm-interfaces.md) — hub: PvP SMP 4D, DuoMorph pneumatics, kirigami design REFERENCE, FluxLab SLA contrast, LCE background — `shape-changing, 4D, pneumatic, SMP, maker`
- [Novice CAD Workflows — What to Use When You're Just Starting](concepts/novice-cad-workflows.md) — week-1 download STLs → week-2 Tinkercad; explicitly skips print-farm / shape-changing — `beginner, CAD, Tinkercad, day-1, workflow`
- [Open-Source Legged Robotics — FDM Platforms and Printed Tactile Sensing](concepts/open-source-legged-robotics.md) — humanoid/quadruped OS platforms + eFlesh/M3D-skin; advanced, not day-1 — `robotics, open-source, tactile, legged`
- [Volumetric Additive Manufacturing — Background Hub](concepts/volumetric-additive-manufacturing.md) — `VAM, TVAM, volumetric, LPBF, background, non-FFF`
- [Soft Robotics — FDM, DIW, and Tactile Tooling](concepts/soft-robotics-fdm-diw.md) — soft hands, continuum TPU robots, DIW sensors, tactile tooling, and sim-to-real (PneuTac MPM+3DGS) — `soft-robotics, DIW, tactile, TPU, simulation, advanced`
- [Niche FDM Applications — Accessibility, Food, Music, Medical](concepts/niche-fdm-applications.md) — `applications, accessibility, food-printing, PLA, maker`
- [Industrial AM — Monitoring, Smart Factories, and Metal Processes](concepts/industrial-am-monitoring.md) — `industrial, LPBF, SLS, smart-factory, ML, background`
- [Printed Photonics and Metamaterials — Background](concepts/printed-photonics-background.md) — `photonics, SLA, 2PP, THz, background, stub-hub`
- [Printed Morphology Robots — Geometry as the Controller](concepts/printed-morphology-robots.md) — printed body shape does the control; test geometry before adding sensors — `robotics, morphology, embodied, printed, stub-hub`
- [FDM Research Tools — Repurposed Printers and Hybrid Processes](concepts/fdm-research-tools.md) — `research, tooling, photogrammetry, repurposed, hybrid`
- [Agent Skill Libraries for Engineering](concepts/agent-skill-libraries-mechanical-engineering.md) — tools compute and the model orchestrates; every result travels with its check; a failed check is reported, not hidden — `agents, skills, verification, DFM, methodology`
- [Precision Optomechanics — AM and the Tolerance Budget](concepts/precision-optomechanics-am.md) — measure mount motion, convert it to the units the optics care about, then judge; printing replaces assembly, not dynamics — `optics, tolerance, metrology, LPBF, precision`
- [Printed Robot Arm Platforms](concepts/printed-robot-arm-platforms.md) — all-printed Inmoov versus bisected CNC-plus-print; 1.9 kg PLA per arm; budget two or three print cycles per bought-component interface — `robotics, open-hardware, PLA, arm, mass`
- [Inverse Design and Topology Optimization for AM](concepts/inverse-design-am-parts.md) — physics-solver optimization loop, not generative AI; gradient-based versus gradient-free; a discrete DFM rule must be tested directly; not an FDM topic — `inverse-design, topology-optimization, background, non-FFF`

## Meta

- [Daily research digest cadence (3d-printing)](meta/daily-research-digest-cadence.md) — federated Exa/inbox discovery loop (K93); sweep reports in `wiki/sweeps/` — `meta, automation, federation, k93`
- [Daily research sweep template](sweeps/_daily-template.md) — copy scaffold for `wiki/sweeps/YYYY-MM-DD-daily.md` — `meta, template, sweep`

## K292 ingest (2026-10-16)

- [3dcodeverse](sources/arxiv-3dcodeverse-2610.22341-2026-10-16.md) — 269,597 executable 3D programs; 90% human-preference win over Claude Design on the same backbone — `paper, 3d, code-generation, harness, k292`
- [executable-3d-verification](concepts/executable-3d-verification-harness.md) — execute, then measure geometry numerically, then let a VLM judge — `concept, verification, harness, k292`

## Ingest 2026-11-01 — inbox drain

- [openjaws-an-open-hardware-umi-framework-with-ste.](sources/arxiv-2610.36598-openjaws-an-open-hardware-umi-framework-with-ste-2026-11-01.md) — A modular 3D-printed gripper carries a standardized ISO adapter and a low-cost stereo camera. — `paper, ingest-2026-11-01`
- [a-3d-measurement-workflow-for-assessing-replicat.](sources/arxiv-2610.39046-a-3d-measurement-workflow-for-assessing-replicat-2026-11-01.md) — Whole-channel replication quality and printed-insert wear from two 3D scans, scored by slope-map correlation RQ_d. — `paper, metrology, tooling, ingest-2026-11-01`
- [open-source-framework-for-the-visualization-quan.](sources/arxiv-2610.38948-open-source-framework-for-the-visualization-quan-2026-11-01.md) — 3D Slicer extension for 4D flow and high-dimensional MRI. Weak fit for this wiki; filed as routed from the inbox batch. — `paper, medical-imaging, weak-fit, ingest-2026-11-01`

## v10.11 wave (2026-11-03)

- [isotropic-metamaterials-hashin-shtrikman-pinn](sources/arxiv-2611.02622-isotropic-metamaterials-hashin-shtrikman-pinn-2026-11-03.md) — Plate-lattice metamaterials pushed to the Hashin-Shtrikman stiffness bound, isotropically, using a physics-informed network as the generator. — `paper, metamaterials, lattice, ingest-2026-11-03`
- [self-aligning-printed-structures-optical-fibers](sources/arxiv-2611.02850-self-aligning-printed-structures-optical-fibers-2026-11-03.md) — Two-photon printing on planar substrates with a compliant socket that self-aligns, so devices batch-print and the substrate becomes a magazine. — `paper, microfabrication, ingest-2026-11-03`
- [one-shot-printable-soft-robots-co-design](sources/arxiv-2611.03216-one-shot-printable-soft-robots-co-design-2026-11-03.md) — Co-designs material, actuator placement and control against a differentiable MPM simulator, then prints monolithically on FDM. — `paper, soft-robotics, fdm, ingest-2026-11-03`

## Link Evaluation v10.11 (2026-11-05)

- [differentiable-topology-acoustic-holography](sources/arxiv-2611.04251-differentiable-topology-acoustic-holography-2026-11-05.md) — 3D lens topologies optimised directly with a differentiable angular-spectrum solver, quantifying where the thin-element approximation fails. — `paper, topology-optimization, acoustics, ingest-2026-11-05`

## Ingest 2026-11-10 — eight-paper inbox drain

- [mechanical-engineering-skills](sources/arxiv-mechanical-engineering-skills-2611.05758.md) — 33 agent skills for design, analysis and manufacturing; nineteen package CMU papers; every number comes from a tested script; no with-versus-without benchmark. — `paper, agents, skills, CAD, DFM, ingest-2026-11-10`
- [sharp-field-selector-system](sources/arxiv-sharp-field-selector-system-2611.06332.md) — Twelve moving probes share one focal plane for the SHARP spectrograph; machined aluminium, no AM; combined tilt ±0.115° from ±0.30 mm mechanical shift. Weak fit, filed for the tolerance method. — `paper, optomechanics, tolerance, metrology, weak-fit, ingest-2026-11-10`
- [monolithic-optomechanical-chassis](sources/arxiv-monolithic-optomechanical-chassis-2611.06898.md) — L-PBF Invar36 chassis with printed flexures; 13% smaller footprint; visibility 0.861 to 0.878 against more than 0.98 with conventional mounts; the 20 h print failed. — `paper, LPBF, optomechanics, Invar36, flexure, ingest-2026-11-10`
- [ct-image-noise-phantom](sources/arxiv-ct-image-noise-phantom-2611.07357.md) — CT noise against prescribed Noise Index across organs; DLIR cuts liver dose about 22%; the phantom is bought, not printed. Weak fit, filed as phantom QA precedent. — `paper, medical, phantom, CT, weak-fit, ingest-2026-11-10`
- [track-height-control-am](sources/arxiv-track-height-control-am-2611.07704.md) — Feedforward, feedback and lookup-table control for DED-LB track height on porous substrates; conceptual only, no experiment; the three classes map onto FDM pressure advance. — `paper, control, DED, metal, conceptual, ingest-2026-11-10`
- [anthropomorphic-arm-charmie](sources/arxiv-anthropomorphic-arm-charmie-2611.08013.md) — Inmoov arm in PLA; 1864 g printed mass, 2700 g total, 5 DOF; four documented reprints after the first build; MediaPipe teleoperation at 16 to 25 fps. — `paper, robotics, PLA, open-hardware, arm, ingest-2026-11-10`
- [fishsense-lite-laser-mount](sources/arxiv-fishsense-lite-laser-mount-2611.08732.md) — A PLA mount clamps a dive laser to a camera; 1% of a US$1,300 unit; rigid targets within 1.3% and 99% of 1,055 frames inside 15%. — `paper, mount, PLA, field-validated, metrology, ingest-2026-11-10`
- [geometric-texture-mesh-segmentation](sources/arxiv-geometric-texture-mesh-segmentation-2611.08897.md) — Middle-level geometric texture segmentation on 3D meshes; SAM3 plus DINO features lifted from views to surface; names 3D printing once, prints nothing. Weak fit. — `paper, graphics, mesh, segmentation, weak-fit, ingest-2026-11-10`


## Repository Revenue Evaluation (2026-11-11)

- [additive-ceramic-optical-platforms](sources/arxiv-2611.13800-additive-ceramic-optical-platforms-2026-11-11.md) — Lithography-based ceramic manufacturing for alignment-free atomic sensor heads. — `paper, ceramics, photonics, ingest-2026-11-11`
- [spion-branching-geometry](sources/arxiv-2611.13876-spion-branching-geometry-2026-11-11.md) — Branching geometry governs nanoparticle transport; experiment and simulation coupled. — `paper, microfluidics, ingest-2026-11-11`
- [robotic-am-path-planning](sources/arxiv-2611.13983-robotic-am-path-planning-2026-11-11.md) — Optimisation-based path planning validated on a UR10e in winding and printing. — `paper, robotic-am, ingest-2026-11-11`

## Ingest 2026-11-14 — two-paper inbox drain

- [gradient-free-inverse-design-3d-nanophotonics](sources/arxiv-gradient-free-inverse-design-3d-nanophotonics-2611.15656.md) — Level-set inverse design of a micron-scale Y-splitter; 384 variables, 42.5% coupling efficiency, 75 hours on 8 CPU processes; connectivity enforced as a hard rule. Weak fit: 2PP photonics, no FDM. — `paper, inverse-design, photonics, 2PP, weak-fit, ingest-2026-11-14`
- [bulk-cmsx-4-single-crystal-lded](sources/arxiv-bulk-cmsx-4-single-crystal-lded-2611.16535.md) — CMSX-4 nickel superalloy single crystal by L-DED; IR camera drives laser power; external cooling doubles build height; 47% shorter solutionizing. Weak fit: metal AM, no FDM. — `paper, DED, metal, superalloy, single-crystal, weak-fit, ingest-2026-11-14`

## Ingest 2026-11-22

- [mobile-manipulator-robot](sources/arxiv-mobile-manipulator-robot-2611.22852.md) — Auriga @Work industrial mobile manipulator; aluminium chassis, 5-DOF arm, 3D-printed gripper; no filament, printer, or process setting stated. Weak fit: printing is a minor part of the build. Grasp success runs 40% to 95% over 20 trials per object. — `paper, robotics, mobile-manipulator, gripper, weak-fit, ingest-2026-11-22`

## Ingest 2026-11-25 — two-paper inbox drain

- [compact-slow-wave-hybrid-magnonics](sources/arxiv-compact-slow-wave-hybrid-magnonics-2611.31612.md) — Inkjet AME prints 18 µm silver SSPP waveguides on a ceramic substrate; the pause-and-insert dielectric pocket keeps the print registered to the external part. Weak fit: industrial inkjet electronics, no FDM. — `paper, AME, inkjet, printed-electronics, magnonics, weak-fit, ingest-2026-11-25`
- [ded-agent-agentic-thermal-simulation](sources/arxiv-ded-agent-agentic-thermal-simulation-2611.32822.md) — Supervisor plus intent, simulation and calibration agents write and calibrate an L-DED FEniCSx thermal model; 0.89–2.48% error in three rounds; under-specified input raised error from 9.13% to 13.12%. Weak fit: metal AM, agent-harness pattern transfers. — `paper, agents, DED, metal, simulation, calibration, weak-fit, ingest-2026-11-25`

## Ingest 2026-12-06 — five-paper inbox drain

- [air-clad-polypropylene-thz-waveguides](sources/arxiv-air-clad-polypropylene-thz-waveguides-2612.01401.md) — Printed polypropylene terahertz guides; a 32 K local rise shifts mode phase by up to 2.2 rad and power by −8 to +3.9 dB. No FDM content. Weak fit: device physics. — `paper, photonics, THz, polymer, weak-fit, ingest-2026-12-06`
- [predictive-reactive-digital-twin-waam](sources/arxiv-predictive-reactive-digital-twin-waam-2612.04040.md) — Thermal-aware scheduling for multi-part wire arc AM: interleave parts to fill cooling waits; 881 min predicted vs 897 min measured, 55% shorter. Strong AM process fit; metal, not FDM, but the two-layer scheduling pattern transfers. — `paper, WAAM, digital-twin, scheduling, thermal, ingest-2026-12-06`
- [hybrid-holographic-acoustic-tweezers](sources/arxiv-hybrid-holographic-acoustic-tweezers-2612.05345.md) — Passive 3D-printed resin hologram on a phased ultrasonic array; quarter drive voltage, 3x stiffer trap, trapping time 23 s to 3 s. No FDM content. Weak fit: lab acoustics. — `paper, acoustics, SLA, hologram, weak-fit, ingest-2026-12-06`
- [3d-printing-crystalline-silicon-nanostructures](sources/arxiv-3d-printing-crystalline-silicon-nanostructures-2612.05706.md) — 20 nm crystalline-silicon optics by layer transfer and lithography; six-layer photonic crystal converts nearly half of light to the orthogonal polarisation. No FDM content. Weak fit: nanophotonics. — `paper, photonics, silicon, nanofabrication, weak-fit, ingest-2026-12-06`
- [casterbot-robophysical-aneuronal](sources/arxiv-casterbot-robophysical-aneuronal-2612.06164.md) — 3D-printed caster-node robot copies placozoan coordination open-loop; two geometry parameters tune flocking, rotation, shear waves. Weak fit: printed nodes are a fabrication convenience. — `paper, robotics, morphology, embodied, weak-fit, ingest-2026-12-06`

| Tactile Math Atlas | [source](sources/tactile-math-atlas.md) | MIT + model licence; 28 plates for blind and low-vision maths students; untested by the author's own statement |
| Printable educational and accessible models | [concept](concepts/printable-educational-models.md) | A render is not evidence; the acceptance test is a person |

## Ingest 2026-12-08 — two-paper inbox drain

- [density-bridged-level-set-topology-optimization](sources/arxiv-density-bridged-level-set-topology-optimization-2612.07382.md) — DB-LSM couples a density field to a level-set field through a differentiable bridge; smooth AM-friendly boundaries inside a range of iteration budgets; numerical examples only, no part printed. Indirect fit: design for AM. — `paper, topology-optimization, level-set, DFAM, ingest-2026-12-08`
- [macrosegregation-dissimilar-metal-welding](sources/arxiv-macrosegregation-dissimilar-metal-welding-2612.06976.md) — Cu–steel GTAW melt-pool model with CALPHAD liquid fractions; mixing number 8 to 125 as Marangoni stress rises 1% to 100%; peninsula forms at 10% stress. No FDM content. Weak fit: metal AM interface. — `paper, welding, metal-AM, CALPHAD, segregation, weak-fit, ingest-2026-12-08`

## Link Evaluation 2026-12-08 — Multi-Wiki 20-URL Dual-Track (3D-printing item)

| Page | Type | Note |
|------|------|------|
| [sources/eval-2026-12-08-url-09-layerling.md](sources/eval-2026-12-08-url-09-layerling.md) | source | Context. AGPL-3.0 self-hosted browser 3D CAD for 3D printing, Docker on port 3000, v1.184.0. Copyleft; local jigs only. **Re-evaluated 2026-12-10**: licence reconfirmed, build-number discrepancy recorded. |

## Multi-Wiki Batch Resource Evaluation 2026-12-10 (1 page)

| Page | Type | Note |
|------|------|------|
| [sand3d](sources/eval-2026-12-10-url-10-sand3d.md) | source | Context. Apache-2.0 LLM-native Python 3D CAD plus CC BY 4.0 corpus. No Python 3.12 wheel; use an isolated 3.13 uv env. Harness NONE. |

## Ingest 2026-12-10 — three-paper inbox drain

| Page | Type | Note |
|------|------|------|
| [OpenWAAM](sources/arxiv-openwaam-open-source-framework-waam-2612.12145.md) | source | MIT Python framework coupling melt pool, part thermal history and robot motion for wire arc AM. First-layer temps within 14 K; fixture heat loss moves plate error by 57 K, robot timing by 2 K or less. No FDM content; the error-budget method transfers. |
| [TaskPart](sources/arxiv-taskpart-downstream-part-decomposition-2612.11164.md) | source | The downstream task chooses the part split. Name accuracy .840 against .734 for CubePart. Print flow cuts support volume 45% and puts 68% of cut line in concave creases. Design-for-manufacture, no slicing. |
| [Printed TPU bellows arm](sources/arxiv-bellows-task-space-control-2612.09247.md) | source | TPU 82A on a **Bambu A1**, airtight under positive and negative pressure with no added sealing. 3.2 length ratio, 101 payload-to-weight. Control paper; print settings not reported. |

## Multi-Wiki Batch Resource Evaluation 2026-12-12, second batch (2 pages)

| Page | Type | Note |
|------|------|------|
| [sand3d (URL 10)](sources/eval-2026-12-12-r-url-10-sand3d.md) | source | Context. Apache-2.0 library plus CC BY 4.0 corpus of 116k objects. No Python 3.12 wheel; STL exports in metres need a 1000x slicer scale. Harness NONE. |
| [layerling (URL 14)](sources/eval-2026-12-12-r-url-14-layerling.md) | source | Context. AGPL-3.0-only local browser CAD for Gridfinity, hinges and clearance checks. Manual tool, never vendored. Harness NONE. |

## Ingest 2026-12-22 — arXiv batch (3 papers)

| Page | Summary | Maturity |
|------|---------|----------|
| [VoxWeave watertight mesh reconstruction](sources/arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.md) | Multi-view images to watertight Bézier mesh; 100% watertight rate on seven objects against 85.71% for the best baseline; no print settings reported | draft |
| [Neural inverse design of acoustic reliefs](sources/arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.md) | Neural surrogate ensemble (R² 0.975) designs 3D-printed acoustic diffusers; 0.31 to 0.57 diffusion in 2.5 min; 1 × 1 m panel printed in nine PLA tiles on a Bambu H2D | draft |
| [Topology-optimized 3D-printed metasurfaces](sources/arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.md) | PETG and PETG-ESD FFF microwave absorber from COMSOL topology optimization; about 90% absorption from 8.5 to 11.5 GHz on a dual-toolhead Prusa XL | draft |
| [Watertight mesh reconstruction](concepts/watertight-mesh-reconstruction.md) | Watertightness criteria BE = NE = NV = SI = ΔCC = 0; topology-by-construction pattern from VoxWeave | draft |
| [Printed acoustic diffusers](concepts/printed-acoustic-diffusers.md) | Printed room-acoustic diffusers and surrogate inverse design; 0.6 m training windows, tiling to 1.8 m | draft |

## Ingest 2026-12-22 — late arXiv paper (1 item)

| Page | Summary | Maturity |
|------|---------|----------|
| [Architecting water into silicon and silica](sources/arxiv-2612.35275-architecting-water-into-silicon-and-silica.md) | LPBF Al–Si precursor, dealloying, etching and oxidation give a five-level porous silicon/silica monolith; water crosses 3 cm in 9 min against 12 h for Vycor; interface wets about 80× faster | draft |
| [Hierarchical vascularized silicon and silica](concepts/hierarchical-vascular-silicon-silica.md) | Five-level hierarchy H0–H4; printed topology sets filling time, nanopores set suction and area | draft |

## Ingest 2026-12-30 — arXiv batch (5 papers)

| Page | Summary | Maturity |
|------|---------|----------|
| [Iris texture inpainting and synthesis](sources/arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.md) | CNN iris colour inpainting (0.61M params, LPIPS 0.117, FID 100.1 vs 25.78M-param baseline) and colour-to-topography synthesis (470k params, about 2–3 PolyJet voxels error) for 3D-printed artificial eyes; no print settings | draft |
| [3D-printed curved serpentine THz waveguides](sources/arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.md) | Curvature sets GVD in SLA-printed, silver-coated parallel-plate waveguides; positive dispersion 221–300 GHz at R = 0.1 mm, near-zero at 257 GHz at R = 0.35 mm; Asiga Freeform PRO2, 50 µm XY | draft |
| [Shape-morphing mechanisms with freeform plates](sources/arxiv-2612.42515-shape-morphing-mechanisms-with-freeform-plates.md) | Plate morphers: 1-DOF stacked freeform plates whose silhouette forms 2D shapes; silhouette error 3.42% → 1.00% from four-bar to eight-bar; four UV-resin prototypes; no print parameters | draft |
| [Rapid prediction of lattice stiffness, strength and failure](sources/arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.md) | Bar-element FEA plus limit analysis for octet-truss lattices: 6–7 orders of magnitude cheaper than ANSYS (2.662 s vs 1716.82 CPU-h at 5×5×5); PETG on a Bambu P1S with full print settings; 5×5×5 strength errors 5.9–12.6% | draft |
| [Residual-stress shielding in brittle fracture](sources/arxiv-2612.43973-residual-stress-shielding-in-brittle-fracture-a.md) | Phase-field fracture plus diffuse virtual crack extension gives shielding index S (S < 0 shields, S > 0 anti-shields); weld case peaks 16.178 → 17.167 kN; no AM specimen, very weak domain fit | draft |
| [Residual-stress shielding](concepts/residual-stress-shielding.md) | Shielding index S from configurational phase-field fracture; background only, no AM content | draft |
