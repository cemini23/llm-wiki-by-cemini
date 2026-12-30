## [2026-10-20] ingest | K293 — FunCAD

- **Hub** — @concepts/k293-3d-printing-wave.md.
- **Source** — @sources/arxiv-funcad-2610.26861-2026-10-20.md. **46** mechanism families. The harness derives a test from the request and revises from simulation feedback. A plausible CAD picture is not a working mechanism. Skim did not take a headline success rate. **REFERENCE. No clone. No print.**

## [2026-10-16] ingest | K292 — 3DCodeVerse

- **Hub —** @concepts/k292-3d-printing-wave.md.
- **Source —** @sources/arxiv-3dcodeverse-2610.22341-2026-10-16.md. 269,597 unique executable 3D programs across Blender `bpy`, CadQuery, OpenSCAD, Three.js, URDF and GLSL — but **92% is two sources** (DeepCAD→CadQuery, Shadertoy GLSL). LoRA lifts Qwen3.5-9B execution rate **0.0 → 84.9**.
- **Concept —** @concepts/executable-3d-verification-harness.md. **Execute, then measure geometry numerically, then let a VLM judge** — deterministic checks before model judgement. 90% pairwise human-preference win over Claude Design with both sides on Claude Opus 5.5, but the paper states no limitations and runs one seed.

# Wiki Log

Append-only chronological operations log. Each entry: date + operation + summary + pages touched.

## [2026-10-03] ingest | Pass 35 — VLA deployment + tactile simulation (2 papers)

- **Inbox:** 2 PDFs (Oct 2 overnight fetch). **2 ACCEPT / 0 REJECT.**
- **PDF text extraction:** `pypdf` workaround again (both papers 8 pages).

### Accepted (2)

- **arXiv:2610.01856** — Liu et al., "ChunkVLA-AM: Parallel Action Chunking for Vision-Language-Action Robot Control in Additive Manufacturing" (UT Rio Grande Valley + USF + SDSU). 7B OpenVLA-OFT + LoRA + 8-step action chunks on a FAIRINO FR3 doing post-print part retrieval. **This closes the ROADMAP Tier-2 backlog item "VLM-in-manufacturing failure-mode papers."** Key numbers: zero-shot MAE **179.60–650.12 mm** (unusable); single-step adapted 9.50 mm avg / **16.90 mm on X** (the paper's own words: *"easily causes collisions with the build plate or printed parts"*); ChunkVLA-AM **1.74 mm** open-loop; physical **39/42 = 92.9%**, with **all 3 failures at terminal placement** from poor release-height control. Illumination sweep (10 trials × 181 levels): min error at luminance 95, low-error band **85–125**, endpoints **+31.2% / +20.9%**; explicitly **not** a universal optimum (per-trial optima 36–198). Z-axis dominant error throughout. Two honest caveats captured: the 1.74 mm is **open-loop consistency on logged frames**, not task success; and the configs differ in **both** adaptation and horizon, so the paper does **not** attribute the gain to chunking alone. Phase-0 **REFERENCE** (no repo). `read_status: deep-read`.
- **arXiv:2609.38418** — Zhong et al., "PneuTac: Tactile Manipulation with Soft Pneumatic Robots via Unified MPM-Gaussian Splatting Simulation" (Oxford Robotics Institute). MPM for both the soft body and the tactile gel, 3DGS for rendering — first paper to jointly model a compliant actuator and a compliant tactile sensor. Real-to-sim from **one** image per device; CMA-ES parameter ID; surrogates give **5×** (MLP torque) and **3000×** (UNet perception) speedups. Sim-augmented demos (10 real → 100 sim) beat real-only on egg (90.0 vs 26.7) and card (66.7 vs 33.3) but **lost to simply doubling real demos** on switch (83.3 vs Real-20 90.0). Tactile removal collapses switch (→30.0) but barely moves card → contact- vs position-dominated tasks. PPO scored **10.0%** on card where BC scored 66.7 — a weak simulator punishes RL harder than imitation learning. **Printed on a Stratasys PolyJet (Agilus30/Vero), not FDM.** Phase-0 **REFERENCE** (no repo). `read_status: deep-read`.

### Created (2 pages)

- `wiki/sources/2026-liu-chunkvla-am-vla-deployment.md`
- `wiki/sources/2026-zhong-pneutac-mpm-gaussian-tactile.md`

### Modified (4 content pages + index)

- `wiki/concepts/vlm-in-manufacturing.md` — **major update.** Third angle → **fourth angle (deployment)**; new "Deployment — what the failure data actually says" section; "What's missing" rewritten as a status table (failure-modes gap **closed**, cost gap **partly closed**, CNN-baseline gap **still open**); confidence tags extended. **Also repaired pre-existing drift**: `## Relations` was missing 3 of the 10 `related:` entries.
- `wiki/concepts/soft-robotics-fdm-diw.md` — Pass 35 section (PneuTac); new modality row; sim-to-real lessons.
- `wiki/concepts/fdm-printing.md` — 2 new backlinks; `updated` bumped.
- `wiki/concepts/print-farm-operations.md` — ChunkVLA backlink. **Also repaired pre-existing drift**: `## Relations` was missing 3 of 15 `related:` entries.
- `wiki/index.md` — 2 source rows; updated VLM + soft-robotics concept rows.

Pages touched: **8 wiki pages** (2 created + 4 modified + index + this log), plus `ROADMAP.md`, `hot.md`, and one brief.

### Archive

- **Done.** Both PDFs archived to `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/` (remote size verified, local copies removed). Source `Location` fields updated to the canonical paths. Ran from the user's Terminal panel — the sandboxed Bash tool cannot reach the egress host.

### Phase-0 / Phase-1

- **Phase-0:** neither paper ships a repo, code, or dataset. No audit triggered. Both **REFERENCE**.
- **Phase-1:** both source pages marked `wont_wire`. `phase1-wire` lists 3D-printing as a hard-stop surface — no wire attempted, by policy.

### Cross-wiki routing

- **No route.** Checked both papers against @osint-wiki / @image-gen-wiki / @seo-wiki. ChunkVLA-AM is robotics-for-AM (stays). PneuTac is physics simulation, not image generation — the 3DGS angle is tangential to image-gen's ComfyUI work and the wiki already covers Gaussian splatting (`sources/2024-kwatra-splatoverflow-troubleshooting.md`). Neither warrants a stub or brief elsewhere.

### Routing

- **First successful routed task from this workspace.** Ran `route-task` from the user's Terminal panel (the sandboxed Bash tool cannot reach it). Lane **easy**, no forced fallback — it completed on **OpenRouter free**.
- Task: draft a headings-and-bullets outline, **no numeric claims**, for a `process-parameter-tuning` concept page (a ROADMAP backlog item).
- Output staged as `briefs/2026-10-03_process-parameter-tuning-outline-scaffold.md` — **scaffold only**, deliberately content-free. A page on pressure advance / flow calibration is exactly where an unsourced number does damage, so the outline stops at structure and lists the sources the real page still needs.
- `LESSONS.md` updated: the 2026-09-30 "routing is blocked" entry is now marked superseded. The failures were real but specific to the sandboxed Bash tool.

### Lint

- 0 asymmetric / 0 dangling. `scripts/wiki_lint.py` exit 0.

## [2026-09-30] ingest | Pass 34 — soft-robotics cluster (2 papers): MFPS actuator + Cosserat helicoid arm

- **Inbox:** 2 PDFs. **2 ACCEPT / 0 REJECT.**
- **PDF text extraction:** `pdftoppm` still missing; `pypdf` workaround used again (both papers 8 pages).

### Accepted (2)

- **arXiv:2609.24499** — Huang et al., "A Monolithic Force-Proprioception Soft Actuator Enabled by Single-Material 3D printing" (SUSTech + Shenzhen Tech). Conductive-TPU pneumatic actuator **and** its force sensor printed from one material in one FDM step on a Raise3D Pro2 Plus. Origami AOB chamber + FPS resistance sensor. 40° bend (total swing; abstract vs body wording reconciled), 12.5 N at 300 kPa, 26.9% resistance change over 0–45 N; winning FPS-3 geometry gave 35%. Geometry decides signal: solid block max strain 0.019 → no output; creased surface 0.079 → 35%. Weakness: **TPU hysteresis**, explicitly unfinished. Phase-0 **REFERENCE** (no repo). `read_status: deep-read`.
- **arXiv:2609.25264** — Qin et al., "Cosserat Modeling of Trimmed Helicoid Soft Arms with a Separated-Section Constitutive Law" (NUS + KU Leuven + Khalifa). Modeling paper. Validation rig printed **TPU 95A on a Bambu Lab H2D** with PLA rigid connectors — **first H2D sighting in this wiki**. Separated-section law vs summed-section baseline: 25–92% error → 7–8% across 103 configurations; ~0.3 s/solve on one CPU core. Phase-0 **REFERENCE** (no repo). `read_status: deep-read`.

### Created (3 pages)

- `wiki/sources/2026-huang-mfps-monolithic-force-proprioception.md`
- `wiki/sources/2026-qin-cosserat-trimmed-helicoid.md`
- `wiki/entities/printers/bambu-h2d.md` — new printer page (ROADMAP backlog item, surfaced by paper 2). Dual-nozzle, 350×320×325 mm, 350 °C nozzle, **65 °C heated chamber**, optional 10/40 W laser, ~$1,549. Specs are third-party/commercial-sourced and **prices conflict across sources** → `[NEEDS VERIFICATION 2026-09-30]`.

### Modified (6 content pages + index)

- `wiki/concepts/soft-robotics-fdm-diw.md` — Pass 34 section; 2 new modality rows (single-material self-sensing; H2D continuum datapoint).
- `wiki/entities/materials/tpu.md` — conductive-TPU research note; TPU 95A as structural continuum material on an H2D.
- `wiki/concepts/fdm-printing.md` — new "Printing a structure, not just a shape" section (fan-speed/layer-height coupling; extrusion-path architecture; monolithic single-material). **Also repaired pre-existing drift**: removed 6 duplicate `related:` entries and resynced `## Relations` to `related:`.
- `wiki/concepts/shape-changing-fdm-interfaces.md` — 8th modality row; counts updated seven → eight.
- `wiki/concepts/filaments-baseline.md` — H2D backlink; `## Relations` resynced to `related:` (had drifted by 4 entries).
- `wiki/entities/printers/x1c.md` — H2D backlink.
- `wiki/index.md` — 2 source rows + H2D printer row.

Pages touched: **10 wiki pages** (3 created + 6 modified + index), plus this log, `ROADMAP.md`, `hot.md`, `LESSONS.md`.

### Archive

- **Done.** Both PDFs archived to `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/`. The script verified the remote size, then removed the local copies. Source page `Location` fields updated to the canonical egress paths.
- Ran from the user's terminal: the sandboxed shell denies SSH (`Operation not permitted`), so the archive could not complete in-session.
- Also fixed: `CLAUDE.md`'s `../../OSINT WORKSPACE/...` path did not resolve. The OSINT workspace is a **sibling**, so `../OSINT WORKSPACE/...` is correct (commit `43e44bd`).

### Phase-0 / Phase-1

- **Phase-0:** neither paper ships a repo, dataset, or adoptable tool → **no new audit triggered**. Both **REFERENCE**.
- **Phase-1:** both sources and the H2D page marked `wont_wire`. The `phase1-wire` skill lists **3D-printing as a hard-stop surface** — no Cursor rule, MCP, or CLAUDE.md wire attempted, by policy. Same posture as passes 30–32.

### Routing

- **Attempted, blocked by sandbox.** `route-task` exits 1 — it writes run logs to `~/Projects/agent-toolkit/` (FS denied). `grok -p` fails on network (`cli-chat-proxy.grok.com:443` denied) **and** FS (`~/.grok` not writable). `opencode run` fails on FS (`~/.local/share/opencode`). This session's sandbox is a strict allowlist that cannot be widened. All drafting done in-session. Recorded in `LESSONS.md`.

### Lint

- 0 asymmetric / 0 dangling. `scripts/wiki_lint.py` exit 0.

## [2026-09-17] ingest | Pass 33 — empty inbox / digest catch-up

- **Inbox:** empty (0 PDFs). **0 ACCEPT / 0 REJECT.**
- **Digest:** ran `daily_research_digest_run.py`; Sep 12–17 sweeps committed; only hit arXiv:2609.03758 (already ingested pass 32) — skipped as dupe.
- **Phase-0 / Phase-1:** none (no new sources).
- **Lint:** 0 asymmetric / 0 dangling (253 pages).
- **Routing:** tipdrop / atto / poker / cybersec / cemini-prod **skip** — nothing to route.

## [2026-09-11] ingest | Pass 32 — soft robotics cluster (3 papers)

- **Inbox:** 3 PDFs (Sep 2–4 overnight digest). **3 ACCEPT / 0 REJECT.**
- **Accept:** arXiv:2609.00751 MONORIGAMI (SLA origami vacuum actuators) → `sources/2026-jang-monorigami-sla-origami-pneumatic.md`; arXiv:2609.02157 PRC fabric arm → `sources/2026-hebbalmanjunath-prc-pneumatic-soft-arm.md`; arXiv:2609.03758 multi-vine → `sources/2026-kashef-multi-vine-working-channel.md`. All Phase-0 **REFERENCE** / NO-GO hobby.
- **Updated:** soft-robotics-fdm-diw (pass-32 table), shape-changing-fdm-interfaces (MONORIGAMI SLA row), fault-detection + niche-fdm backlinks, jiang kirigami ↔ monorigami, index, ROADMAP.
- **Briefs:** local Phase-0 cluster brief (`briefs/2026-09-11_soft-robotics-pass32-phase0.md`).
- **Phase-1:** **wont_wire** all three.
- **Routing:** tipdrop / atto / poker / cybersec / cemini-prod **skip**.
- **Sweeps:** committed Sep 2–11 daily digest backlog.
- **Archive:** 3 PDFs → egress-fi; inbox cleared.

## [2026-09-01] ingest | Pass 31 — Jiang unified kirigami design (arXiv:2608.30032)

- **Inbox:** 1 PDF (overnight digest). **1 ACCEPT / 0 REJECT.**
- **Accept:** arXiv:2608.30032 Jiang & Choi unified kirigami inverse design → `sources/2026-jiang-unified-kirigami-design.md` (Phase-0 **REFERENCE**; optimizer code not shipped; PyKirigami Apache-2.0 companion).
- **Created:** source page + entity `entities/tools/pykirigami.md`.
- **Updated:** shape-changing-fdm-interfaces (kirigami modality row + subsection), novice-cad-workflows (week-1 skip), index, ROADMAP.
- **Briefs:** local Phase-0 (`briefs/2026-09-01_jiang-kirigami-phase0.md`).
- **Phase-1:** **wont_wire** — 3D-printing local harness wires off.
- **Routing:** tipdrop / atto / poker / cybersec / cemini-prod **skip**.
- **Sweeps:** committed Aug 16–Sep 1 daily digest files (discovery-only backlog).
- **Archive:** PDF → egress-fi `3d-printing/`; inbox cleared.

## [2026-08-15] fill | Pass 30 cluster backlinks + Phase-0 brief body

- Bidirectional related: Abboodi ↔ DuoMorph, Chen hybrid gripper, novice-cad-workflows.
- Hubs: soft-robotics modality row; shape-changing “four” → five.
- Brief `briefs/2026-08-15_abboodi-airtight-spa-phase0.md` filled to peer Phase-0 shape (checklist + atto skip). Gitignored — local only.

## [2026-08-15] ingest | Pass 30 — Abboodi airtight SPA FDM process eval (arXiv:2608.13233)

- **Inbox:** 1 PDF (overnight digest). **1 ACCEPT / 0 REJECT.**
- **Accept:** arXiv:2608.13233 Abboodi (uOttawa) manufacturing-process evaluation of complex airtight soft pneumatic actuators → `sources/2026-abboodi-airtight-spa-fdm.md` (Phase-0 **REFERENCE** / NO-GO hobby; no public repo, license, or BOM).
- **Created:** source page with 5-route comparison table (heat-shrink / casting / powder AM / DLP / FDM TPU), Ultimaker process window with transfer caveat, wall-architecture headline finding, Table 2 bed-temp contradiction flagged.
- **Updated:** soft-robotics-fdm-diw (new airtight-TPU subsection), shape-changing-fdm-interfaces (pneumatics row vs DuoMorph heat-seal), tpu (pneumatic TPU research note), fdm-printing (related + Relations only), novice-cad-workflows (week-1 skip one-liner), index, ROADMAP.
- **Briefs:** local Phase-0 (`briefs/2026-08-15_abboodi-airtight-spa-phase0.md`).
- **Routing:** tipdrop / David / atto / poker / cybersec / cemini-prod **skip** (no harness / firmware / image-gen steal).
- **Local adopt:** none (no repo; 3D-printing Phase-1 wires untouched).
- **Archive:** 1 PDF → egress-fi `3d-printing/`; inbox cleared.

---

## [2026-07-31] ingest | Pass 29 — PrintAnything G-plan (point cloud → G-code)

- **Inbox:** 1 overnight PDF. **1 ACCEPT / 0 REJECT.**
- **Accept:** arXiv:2607.27729 PrintAnything → `sources/2026-hong-printanything-gplan.md` + entity `tools/printanything.md` (Phase-0 **REFERENCE**; GitHub empty stub).
- **Updated:** ai-design-tools (G-code red-line + PrintAnything note), novice-cad-workflows (week-1 skip), fdm-printing, bambu-studio, x1c, index, ROADMAP.
- **Briefs:** local Phase-0; CCC/prod **K221** G-plan intermediate + deterministic compiler steal.
- **Routing:** tipdrop/David/atto/poker/cybersec **skip**; **cemini-prod scp** K221.
- **Local adopt:** none (empty repo; G-code NO-GO).
- **Archive:** 1 PDF → egress-fi `3d-printing/`; inbox cleared.

---

## [2026-07-29] ingest | Pass 28 — OpenVCAD slicer compilation + OVC confidential bidding

- **Inbox:** 2 overnight PDFs. **2 ACCEPT / 0 REJECT.**
- **Accept:** arXiv:2607.25326 Wade/MacCurdy slicer project compilation → `sources/2026-wade-slicer-project-compilation.md` (Phase-0 **CONDITIONAL-GO research**); arXiv:2607.25517 Corn OVC blockchain bidding → `sources/2026-corn-optimistic-verifiable-claims.md` (Phase-0 **REFERENCE**).
- **Created:** concept `slicer-project-compilation.md`; entity `tools/openvcad.md`.
- **Updated:** orcaslicer, bambu-studio, tpu (foaming VarioShore), pla, g-code-protection (OVC), ip-theft, am-as-a-service, fdm-printing, index, ROADMAP.
- **Briefs:** OpenVCAD Phase-0; OVC Phase-0; OVC cybersec cross-wiki; CCC/prod optimistic-claim adjudication steal.
- **Routing:** tipdrop/David **skip**; atto **skip**; poker **skip**; **cybersec** stub + brief; **cemini-prod scp** OVC harness brief.
- **Local adopt:** OpenVCAD shallow clone `.adopted/OpenVCAD-Public` (~5 MB). Full pip venv ~975 MB → **skipped** (over 500 MB cap). OVC Solidity package **skipped**.
- **Archive:** 2 PDFs → egress-fi `3d-printing/`; inbox cleared.

---

## [2026-07-18] ingest | Pass 27 — empty inbox; reject-stub dedupe confirmed

- **Inbox:** empty. Digest fetched **0** PDFs; skipped **4** wiki dups (Firewall3D, hybrid gripper, multimaterial e2e, **exogloves 07958**).
- **Confirm:** pass-26 REJECT stub for `2607.07958` → `skipped-dup` overnight. [CONFIRMED]
- **Created:** `sources/2026-arxiv-lane-noise-triage-jul18.md`; committed sweep `sweeps/2026-07-18-daily.md`.
- **Updated:** digest cadence, jul17 triage + reject/source backlinks, index, ROADMAP.
- **Phase-0 / briefs / tipdrop / poker / prod / local adopt:** none (no new material).
- **News lane:** still off (`exa.news_enabled: false`).

---

## [2026-07-17] ingest | Pass 26 — hybrid soft gripper + reject-stub dedupe fix

- **Inbox:** 2 PDFs. **1 ACCEPT / 1 REJECT (repeat).**
- **Accept:** arXiv:2607.14730 hybrid rigid-soft gripper → `sources/2026-chen-hybrid-rigid-soft-gripper.md` (Phase-0 **REFERENCE**).
- **Reject:** arXiv:2607.07958 exogloves — same as pass 25; re-fetched because reject had no wiki arXiv ID.
- **Process fix:** REJECT stubs for `2607.07958` + `2607.06740` so overnight fetch skips them.
- **Updated:** soft-robotics-fdm-diw, fdm-printing, pla, digest cadence, index.
- **Briefs / routing:** tipdrop/poker/prod **skip** (no harness/image-gen steal).
- **Local adopt:** none.
- **Archive:** 2 PDFs → egress-fi; inbox cleared.

---

## [2026-07-16] ingest | Pass 25 — AgentsCAD FDM DFM + multimaterial soft-robotics background

- **Inbox:** 4 overnight PDFs (`arxiv-only` mode; news lane off). **2 ACCEPT / 2 REJECT.**
- **Accept:** arXiv:2607.02448 AgentsCAD → `sources/2026-george-agentscad-fdm-dfm.md` (Phase-0 **REFERENCE**); arXiv:2607.13174 multimaterial e2e opt → soft-robotics background source.
- **Reject:** 2607.06740 modular soft-robot continual learning (GitHub NO-GO); 2607.07958 medical exogloves.
- **Updated:** self-improving-cad hub, ai-design-tools, soft-robotics-fdm-diw, fdm-printing, digest cadence, index.
- **Briefs:** local AgentsCAD Phase-0; CCC/prod harness brief (MCP tool-grounding steal).
- **Routing:** tipdrop/David **skip**; poker **skip**; **cemini-prod scp** AgentsCAD MCP brief.
- **Local adopt:** none (AgentsCAD no repo; soft-robot GH ~47 KB but out-of-scope).
- **Archive:** 4 PDFs → egress-fi; inbox cleared.

---

## [2026-07-15] ingest | Pass 24 — Firewall3D + Orca 2.4.2 + Pop Mart IP + noise triage

- **Inbox:** 5 overnight PDFs after auto-fetch re-enable. **1 ACCEPT / 4 REJECT.**
- **Accept:** arXiv:2607.10484 Firewall3D → `sources/2026-asgar-firewall3d-firmware-hardware.md` (Phase-0 **REFERENCE / NO-GO** hobby).
- **Reject:** 2607.06896 construction tracking; 2607.07281 modular robots; 2607.07475 HRI affordances (title false-friend); 2607.09387 DiPolES chemistry.
- **News stubs:** OrcaSlicer **v2.4.2**; Bambu × Pop Mart MakerWorld Labubu settlement.
- **Created:** Firewall3D source; jul15 noise triage; orcaslicer-2-4-2; popmart-makerworld-ip.
- **Updated:** g-code-protection, side-channel-attacks, ip-theft, QuietPrint, orcaslicer entity, orcaslicer-2-4-stable, ai-design-tools, digest cadence, index.
- **Cross-wiki:** `@cybersecurity-wiki/sources/2026-asgar-firewall3d-firmware-hardware.md` + brief `Cybersecurity wiki/briefs/2026-07-15_firewall3d-from-3d-printing-inbox.md`.
- **Briefs (local):** `briefs/2026-07-15_firewall3d-phase0-reference.md`, `briefs/2026-07-15_firewall3d-cross-wiki-cybersec.md`.
- **Routing skipped:** tipdrop/David (not image-gen), poker (no steal), cemini-prod scp (not harness/XSP/PM).
- **Local adopt:** none under 500 MB (Firewall3D no repo; Orca DMG ~246 MB but not installed — friend = Orca-Flashforge).
- **Archive:** 5 PDFs → egress-fi `3d-printing/`; inbox cleared.
- **Backlog sweeps Jun23–Jul15:** pass-23 pages already present; no additional high-signal PDFs beyond today's batch + news stubs above.

---

## [2026-06-22] ingest | Pass 22 — arXiv noise via broad paper lane (5 PDFs, reject-all)

- **Triage:** 5 PDFs from broad `*-paper` Exa hits (packing, PET scanner, VLA verification, continuum robots, video ADL). All rejected.
- **Created:** `2026-arxiv-lane-noise-triage-jun22.md`.
- **Config:** `fetch.enabled: false` globally; `fetch: false` on all four broad `*-paper` queries.
- **Brief:** `2026-06-22_arxiv-noise-disable-auto-fetch.md` — publisher URL manual-fetch list from sweep.
- **Archive:** 5 PDFs → egress-fi; inbox cleared.

---

## [2026-06-21] ingest | Pass 21 — arXiv noise triage + publisher signal (5 PDFs, reject-all)

- **Triage:** 5 overnight arXiv PDFs — all rejected (VLM nav, stats, GNN/drones, remote sensing, egocentric video). On-topic AM hits in digest as publisher URLs (`skipped-no-arxiv`).
- **Created:** `2026-arxiv-lane-noise-triage-jun21.md`.
- **Updated:** `daily-research-digest-cadence.md`, `2026-arxiv-lane-noise-triage-jun20.md` (backlink), `index.md`, `daily_research_config.yaml` (`fetch: false` on `*-arxiv`), `daily_research_digest_run.py`, sweep frontmatter 2026-06-21, `ROADMAP.md`.
- **Cross-route:** arXiv:2606.17119 → `@cybersecurity-wiki/briefs/2026-06-21_gnn-at-war-from-3d-printing-inbox.md`.
- **Brief:** `2026-06-21_arxiv-lane-noise-triage.md`.
- **Archive:** 5 PDFs → egress-fi; inbox cleared.

---

## [2026-06-20] ingest | Pass 20 — arXiv lane noise triage (5 PDFs, reject-all)

- **Triage:** 5 overnight arXiv PDFs from Exa `site:arxiv.org` lane — all rejected (medical 3D, HCI motion, construction 3DGS, robot nav, LLM RL env). No entity/concept pages.
- **Created:** `2026-arxiv-lane-noise-triage-jun20.md` — reject table + Phase-0 on `LARK-AI-Lab/Trainee-to-Trainer` (CONDITIONAL-GO lab ref) and `QwenLM/Qwen-RobotNav` (404).
- **Updated:** `daily-research-digest-cadence.md`, `index.md`, `daily_research_config.yaml` (query tighten), sweep frontmatter 2026-06-17…20, `ROADMAP.md`.
- **Brief:** `2026-06-20_arxiv-lane-noise-triage.md`.
- **Archive:** 5 PDFs → egress-fi (`3d-printing`); inbox cleared.

---

## [2026-06-16] ingest | Pass 19 — AMNC side-channel + RedAct cross-route (2 arXiv)

- **Ingested:** `2026-yocam-amnc-bambu-side-channel.md` (arXiv:2606.13952) — first empirical AMNC eval on Bambu P1P/A1 Mini; acoustic neutralized, vibration partial.
- **Updated:** `side-channel-attacks.md`, `g-code-protection.md`, `ip-theft-3d-printing.md`, `a1.md`, `p1s.md`, `2026-asgar-quietprint-acoustic-defense.md`.
- **Cross-routed:** arXiv:2606.10813 RedAct → `@cybersecurity-wiki/briefs/2026-06-16_redact-agent-skill-protection-from-3d-printing.md` (Phase-0 REFERENCE/CONDITIONAL-GO on `XuShuwenn/RedAct`).
- **Briefs:** `2026-06-16_bambu-amnc-vibration-side-channel.md` (local); RedAct routing brief (3D printing + cybersec copies).
- **Archive:** PDFs → egress-fi (`3d-printing` + `cybersec` wiki-ids); inbox cleared.

---

## [2026-06-12] ingest | STGT LPBF quality prediction (1 arXiv)

- **Source** — `2026-pelaez-stgt-lpbf-quality-prediction.md` (arXiv:2606.10227; weighted k-NN graph + dual-attention STGT; R² 0.719 with cross-layer interactions on NIST AMS 100-69).
- **Concepts updated** — `industrial-am-monitoring.md` (LPBF monitoring comparison table), `fault-detection.md` (industrial branch note).
- **Backlink** — `2025-banerjee-neuromorphic-lpbf.md`.
- **PDF** → `raw-sources/2026-pelaez-stgt-lpbf-quality-prediction.pdf`; inbox cleared.

---

## [2026-06-05] deep-read | Priority A+B (7 sources)

- **A:** K95 `arxiv-2605-17448` → expanded source + `self-improving-cad-generation-agents.md` (CadQuery/CalculiX/Hephaestus-CCX; 0/400 strict first pass).
- **A:** `2025-looey-physics-informed-extrusion-dynamical.md` — confirmed DIW-only ROM; updated `extrusion-control.md`.
- **A:** OrcaSlicer 2.4 alpha news stub verified vs GitHub release → `orcaslicer.md`.
- **A:** Polymaker ABS Pro vendor page → `abs.md` third-party subsection.
- **B:** Faulkner lithographs, Tran PLA guitar (frequency table), Kota 3D Cal (ablation ~20% grid) — sources + `niche-fdm-applications.md`, `fdm-research-tools.md`.

---

## [2026-06-03] ingest | K95 — self-improving CAD agents (1 arXiv)

- **Source** — `arxiv-2605-17448-self-improving-cad-agents.md`
- **Concept** — `self-improving-cad-generation-agents.md`
- **PDF** → librarian; inbox cleared

## [2026-06-02] ingest | Pass 17 — daily digest follow-up (1 arXiv + 2 news stubs)

- Daily digest script verified (`wiki/sweeps/2026-06-02-daily.md`); auto-fetch 0 PDFs (Exa hits non-arXiv).
- Manual arXiv fetch: `2025-looey-physics-informed-extrusion-dynamical.md` (2512.11048).
- News stubs: OrcaSlicer 2.4 alpha, Polymaker ABS Pro.
- Updated: `extrusion-control.md`, `orcaslicer.md`, `abs.md`, `meta/daily-research-digest-cadence.md`.

---

## [2026-06-01] ingest | Passes 10–16 — final 32 inbox PDFs (inbox cleared)

- **32 source pages** across volumetric AM, soft robotics/DIW, niche FDM apps, industrial monitoring, photonics background, research tools.
- **6 concept hubs:** `volumetric-additive-manufacturing.md`, `soft-robotics-fdm-diw.md`, `niche-fdm-applications.md`, `industrial-am-monitoring.md`, `printed-photonics-background.md`, `fdm-research-tools.md`.
- **Updated:** `fdm-printing.md`, `index.md`, `ROADMAP.md`; bidirectional links via `fix_bidirectional_gaps.py`.
- All PDFs moved to `raw-sources/` with slug renames. **Inbox 32 → 0.** Wiki **66 → 104** pages. Lint clean.

---

## [2026-06-01] ingest | Cluster B — open-source legged robotics + FDM tactile (5 papers)

- Ingest pass 9 — robotics cluster from inbox (37 → 32 PDFs).
- **5 source pages:** Berkeley Humanoid Lite, MEVITA, MEVIUS, eFlesh, M3D-skin.
- **1 concept hub:** `open-source-legged-robotics.md` — FDM vs sheet-metal durability split; tactile sensing paths; novice skip list.
- **Updated:** `fdm-printing.md`, `novice-cad-workflows.md`, `flashforge-adventurer-5m.md`, `tpu.md`, `index.md`.
- PDFs moved to `raw-sources/` with slug renames.

---

## [2026-06-01] brief-install | K93 federated daily research digest

- Processed brief `2026-06-01_k93-3dprinting-digest-from-osint.md` — install federation digest from OSINT workspace.
- **Scripts:** `daily_research_digest_run.py`, `daily_research_fetch.py`, `daily_research_config.yaml` (domain-tuned topics).
- **Meta:** `wiki/meta/daily-research-digest-cadence.md`, `wiki/sweeps/_daily-template.md`.
- **Cross-wiki:** backlink on `@osint-wiki/concepts/federated-daily-research-digest.md`.
- **Updated:** `wiki/index.md`, `ROADMAP.md`, `.env.example`.
- LaunchAgent: `com.cemini.daily-research-digest.3d-printing` @ 08:15 — operator load not verified.

---

## [2026-05-23] friend-handoff | Cursor Pro replaces Claude.ai / Claude Code

- Rewrote `FRIEND-SETUP.md` for **Cursor Pro** ($20/mo): Open Folder, Chat + `@` wiki paths, Chat-vs-Agent guidance, minimal settings (no MCP day 1).
- Added `AGENTS.md`, `.cursor/rules/friend-flashforge-reader.mdc`, `wiki/entities/tools/cursor.md`.
- Updated `obsidian.md`, `novice-cad-workflows.md`, `flashforge-adventurer-5m.md`, `README.md`, friend brief superseded notice.
- Friend stack: Obsidian (read) + Cursor Chat (ask) + Orca-Flashforge (slice).

---

## [2026-05-23] ingest | TinkerXR + novice CAD workflows (beginner path)

- Solo ingest for friend handoff — **not** print-farm cluster.
- **1 source:** TinkerXR (SCF '25, AR CAD vs Tinkercad; Quest 3; CC BY-NC; NOT day-1).
- **1 concept:** `novice-cad-workflows.md` — week-1 download/calibrate, week-2 Tinkercad, explicit skip list for print-farm/shape-changing/AR.
- **Updated:** `FRIEND-SETUP.md` (skip list + week-2 pointer), `flashforge-adventurer-5m.md` (does-not-apply print-farm + shape-changing), `ai-design-tools.md`, `fdm-printing.md`, `shape-changing-fdm-interfaces.md`, `index.md`.
- PDF moved to `raw-sources/2025-arslan-tinkerxr-ar-cad-novices.pdf`. Inbox 38 → 37.

---

## [2026-05-23] ingest | Cluster A — shape-changing / 4D FDM (4 papers)

- Ingest pass 7 — shape-changing interfaces cluster from inbox (42 → 38 PDFs).
- **4 source pages:** DuoMorph (FDM+heat-seal+pneumatic, CHI '26), FluxLab (SLA+SMA, TEI '26), Iqbal et al. PvP single-material 4D (FFF SMP), NAT-LCE DIW (skimmed, background).
- **1 concept hub:** `shape-changing-fdm-interfaces.md` — modality comparison, reader fit for Bambu/Flashforge vs SLA/DIW, Etsy angle, safety on experimental G-code.
- **Updated:** `fdm-printing.md`, `ai-design-tools.md`, `pla.md`, `tpu.md`, `a1.md`, `flashforge-adventurer-5m.md`, `index.md`.
- PDFs moved to `raw-sources/` with slug renames.
- Lint: run post-commit.

---

## [2026-05-21] brief-triage | Process 6 staged briefs

- Triaged all 6 briefs in `briefs/`. 5 already-ingested (substance already in wiki pages); 1 promoted.
- **Promoted**: `markdown-preview-pluk` → new stub entity page `entities/tools/markdown-preview-pluk.md` (cross-wiki from OSINT wiki; tangential macOS markdown previewer for wiki authoring).
- **Marked processed** (added `processed: 2026-05-21` frontmatter): `2026-05-06_print-farm-quickwins.md`, `2026-05-07_bambu-day1-toolchain.md`, `2026-05-07_vlm-prompt-discipline.md`, `2026-05-11_markdown-preview-pluk-cross-wiki.md`, `2026-05-13_gracia-ai-volumetric-3d-export.md`, `2026-05-20_friend-day1-ai-obsidian-setup.md`.
- Added bidirectional `@3d-printing-wiki/` backlink to OSINT wiki's `markdown-preview-pluk.md` entity page.
- Pages touched: `wiki/index.md` (+1 Tools row), `wiki/entities/tools/markdown-preview-pluk.md` (new), `@osint-wiki/entities/tools/markdown-preview-pluk.md` (backlink).

---

## [2026-05-20] cross-printer expansion | Flashforge Adventurer 5M entity + friend day-1 brief

User's friend just got a Flashforge Adventurer 5M (his first 3D printer) and will set up the wiki this weekend. He has never used AI before. Two deliverables: (1) an entity page for the non-Bambu printer so the friend has a single read that says which wiki advice applies to his machine; (2) a paste-friendly brief covering AI + Obsidian setup, sourced from CCC wiki.

### Created (2 pages)

- `wiki/entities/printers/flashforge-adventurer-5m.md` — non-Bambu CoreXY; 220×220×220 mm, 600mm/s, 280°C, Orca-Flashforge slicer, **ships Klipper firmware** which inverts the closed-firmware-as-feature thesis; 5M (open-frame, ~$300-400) vs 5M Pro (enclosed + camera + HEPA, ~$500-600). Applies/does-not-apply table for which wiki sections transfer. Day-1 setup priorities (stock-firmware-first, do NOT install xblax Klipper mod or Bambu Studio). [CONFIRMED via Flashforge product page + retailer listing + community Klipper-mod GitHub repo, retrieved 2026-05-20].
- `briefs/2026-05-20_friend-day1-ai-obsidian-setup.md` — friend-facing brief (paste into claude.ai OR follow standalone). Steps: (0) why AI at all; (1) install Obsidian + recommended plugins; (2) Claude.ai web account + structured-prompt template + numeric-hallucination warning + hallucinated-G-code prohibition; (3) paste-then-ask workflow with the wiki; (4) optional Claude Code CLI install (week 2+); (5) first-week wiki reading order; (6) escalation path. Sources from this wiki (Flashforge entity, Obsidian entity, vlm-in-manufacturing, ai-design-tools, filaments-baseline) + CCC wiki (claude-code, claude-desktop-vs-claude-code, token-economics, context-engineering, claude-obsidian DO-NOT-ADOPT note).

### Updated (1 page)

- `wiki/index.md` — Printers section gets Flashforge Adventurer 5M row beneath the Bambu A1 entry, with non-Bambu / Klipper caveat in the summary.

### Notes

- Brief lives in `briefs/` (gitignored) as a one-off deliverable; not indexed in `wiki/index.md`.
- Flashforge entity page is `maturity: draft` — only one external verification pass (Brave search → vendor + retailer + community-mod GitHub); specific pricing and AMS-equivalent accessory lineup tagged [TENTATIVE 2026-05-20].
- CCC wiki cross-references (`@ccc-wiki/...`) in the brief are bibliographic — friend may or may not have a synced copy; brief is self-contained without them.
- No raw source moved to `raw-sources/` (no PDF/docx ingested — this was a friend-facing expansion, not a new-source ingest).

---

## [2026-05-07] ingest | 25-repo Bambu toolchain audit (Phase-0 source audit)

Sixth ingest pass — full ingest of `GitHub Repo Audit for 3D Printing.docx` (Gemini-DR-style audit of 25 GitHub repos for laptop-only Bambu workspace). Substance preserved fully rather than trimmed to GO repos only. 6 wiki pages = within schema bound (3-15).

### Created (6 pages)

- `sources/2026-bambu-toolchain-audit.md` — full source page; 25-repo verdict structure (2 GO / 1 CONDITIONAL-GO / 22 NO-GO); 4 verbatim Snippets; Dead Ends section listing all 22 NO-GO repos with rejection rationales; specific [TENTATIVE 2026-05-07] flags on bug claims (1500°C preset, OrcaSlicer 2.3.1 flow calibration, hallucinated commit SHAs)
- `entities/slicers/bambu-studio.md` — GO-tier; AGPL-3.0 PrusaSlicer fork; AMS / 3MF / lidar / MakerWorld integration; LAN-only fallback for cloud resilience
- `entities/slicers/orcaslicer.md` — CONDITIONAL-GO; isolate to advanced material calibration only; profile schema divergence as daily driver; written-down-values workflow recommended over profile-copying
- `entities/tools/kickstarter-autodesk-fdm-protocol.md` — GO-tier; FDM Test V4 calibration print (`ksr_fdmtest_v4.stl`); Apache-2.0; 8-year staleness doesn't matter (static `.stl` design)
- `concepts/bambu-ecosystem-closed-loop.md` — concept hub formalizing closed-firmware-as-feature thesis; the four NO-GO patterns (firmware retrofits / scratch-build hardware repos / abandoned slicers / queue-managers requiring USB-serial); the lidar/motor-resonance/vision/AMS edge-AI features that depend on closed firmware
- `concepts/ai-design-tools.md` — concept hub for Meshy/RodinAI/3DAIStudio → 3MF → Bambu Studio → AMS pipeline; decorative-only restriction (functional/load-bearing parts must use traditional CAD); hallucinated-G-code prohibition (physical-damage risk); manifold-geometry check before slicing

### Updated (8 existing pages — backlinks)

- `concepts/fdm-printing.md` — +6 edges (1 source + 3 entities + 2 concepts)
- `concepts/print-farm-operations.md` — +2 (bambu-ecosystem-closed-loop, ai-design-tools)
- `concepts/vlm-in-manufacturing.md` — +1 (ai-design-tools — analytical/generative pair)
- `concepts/am-as-a-service.md` — +1 (ai-design-tools — content-pipeline tie)
- `concepts/extrusion-control.md` — +2 (orcaslicer, kickstarter-autodesk-fdm-protocol)
- `concepts/filaments-baseline.md` — +1 (kickstarter-autodesk-fdm-protocol — calibration companion)
- `wiki/index.md` — populated empty Slicers section (Bambu Studio + OrcaSlicer); new Tools section (Kickstarter Autodesk FDM Test V4); AI design tools section points at concept hub (deferring per-platform entities until reader selects); +1 source row + 2 concept rows

### Lint

- Lint clean: 35 → **41 pages**, 228 → **274 outbound edges**
- Zero orphans, zero bidirectional gaps, zero dangling, zero missing-page mentions

### Reader impact (the why)

Closes the slicer + AI-design-tools sections of the wiki that were empty before this ingest — now answers "what slicer do I install?" and "is Meshy / RodinAI / 3DAIStudio safe to use?" with primary-source-backed concept hubs. Pre-bakes the day-1 toolchain decision so reader doesn't fall into the Klipper-on-Bambu / OctoPrint-on-Bambu rabbit holes that dominate online forum recommendations.

### Audit trustworthiness caveats

The audit's structural recommendations are sound (don't flash Klipper, don't run OctoPrint, do use Bambu Studio + Kickstarter calibration + OrcaSlicer-for-tuning). But specific bug version-pins (Bambu Studio 1500°C preset, OrcaSlicer 2.3.1 flow calibration) and any commit SHAs are tagged [TENTATIVE 2026-05-07] — they're sourced from Reddit/forum citations, not primary verification, and should be cross-checked before becoming canonical.

### Inbox / raw-sources

- `research to be indexed/`: 43 → **42** (audit docx moved to raw-sources)
- `raw-sources/`: 16 → **17** PDFs/docx

---

## [2026-05-06] init | workspace scaffolded

Workspace scaffolded HEAVY-mode (adapted from a sibling research-librarian workspace). Empty wiki ready for first ingest pass.

### Created

- `CLAUDE.md` — schema (domain-rewritten for 3D printing)
- `.gitignore` — adapted from sibling-workspace pattern
- `.env.example` — DEEPSEEK_API_KEY / BRAVE_API_KEY / EXA_API_KEY placeholders (no real keys)
- `.claude/settings.local.json` — minimal allowlist (Brave, Exa, Context7, Playwright, stash-librarian)
- `ROADMAP.md`, `LESSONS.md`, `hot.md` skeletons
- `wiki/index.md`, `wiki/log.md` skeletons
- Empty folders: `wiki/{sources,entities,concepts}/`, `scripts/`, `briefs/`, `research to be indexed/`, `raw-sources/`

### Pending

- First ingest pass on the 40+ docs user dropped today (waiting on script adaptation)
- Port + genericize lint scripts from sibling research workspace

---

## [2026-05-06] artifact | github-repo-eval prompt shipped

`prompts/github-repo-eval.md` created. Reusable Phase-0 audit prompt template for GitHub-repo evaluation, adapted from the Phase-0 audit pattern in `CLAUDE.md`. Tool-class-specific failure-mode checks for AI design tools, slicer plugins, modeling libs, print-farm tools, marketplace tools, and firmware mods. Output format includes a draft entity-page block ready to drop into `wiki/entities/tools/<slug>.md`. Unblocks user dropping the GitHub URLs sitting in browser tabs.

### Created

- `prompts/github-repo-eval.md` — the prompt template + usage notes
- `prompts/` folder (added to CLAUDE.md folder layout)

### Updated

- `CLAUDE.md` — folder layout now lists `prompts/`
- `ROADMAP.md` — W1 status reflects 40+ docs dropped; `github-repo-eval` removed from backlog and added to done log
- `hot.md` will be updated at session end

---

## [2026-05-06] tooling | lint + preingest scripts ported

`scripts/wiki_lint.py`, `scripts/wiki_gap_detect.py`, `scripts/preingest_check.py` ported from a sibling research workspace. Lint scripts are domain-agnostic — they validate the wiki schema (frontmatter, bidirectional `related:`, `[NEEDS VERIFICATION]` freshness, narrative word count) which is identical regardless of subject domain. Only docstring tweak: dropped the source-workspace reference in `wiki_lint.py`.

Preingest dedup signals (sha256 / arXiv / DOI / URL / filename / title) all apply unchanged. Earlier ROADMAP claim that 3D-printing source mix wouldn't need arXiv/DOI was wrong — the actual inbox is ~58 academic papers. Smoke test on the 62-file inbox: 59 NEW verdicts, arXiv IDs and DOIs correctly extracted from PDF first pages.

Ingest workflow now unblocked.

### Created

- `scripts/preingest_check.py` (verbatim copy)
- `scripts/wiki_lint.py` (one docstring line tweaked)
- `scripts/wiki_gap_detect.py` (verbatim copy)

### Removed

- `scripts/.gitkeep` (no longer needed)

### Updated

- `ROADMAP.md` — W1 status updated (62 docs, scripts ported, ingest unblocked); done log entry added; backlog "higher priority" item removed

---

## [2026-05-06] ingest | 5-paper FDM control / fault-detection starter cluster

First real ingest pass. Cluster theme: print-quality control on consumer-grade FDM — input shaping (vibration), extrusion control (corner / speed-transition errors), fault detection (acoustic / multimodal), high-speed regime. Picked these 5 from the 59-PDF inbox because (a) they're directly relevant to a reader buying a Bambu, (b) they collectively define the four open problems and their research trajectory, (c) they cross-reference cleanly into a connected cluster rather than a star around one hub.

5 source pages + 5 concept pages = 10 pages touched. Within the 3-15 schema bound.

### Created

- `wiki/sources/2025-aung-adaptive-input-shaper.md` — adaptive TDF input shaper with RLS parameter estimation
- `wiki/sources/2025-lin-camera-extrusion-optimization.md` — smartphone-photo G-code optimization for high-speed FFF
- `wiki/sources/2023-waheed-acoustic-cnn-fault-detection.md` — CNN + acoustic spectrogram for nozzle clog / filament breakage / pulley skip
- `wiki/sources/2025-hoteit-closed-loop-extrusion-lqr.md` — LQR over Force-Controlled Printing; 39.57% RMS reduction
- `wiki/sources/2025-waheed-multimodal-sensor-fusion.md` — acoustic + vibration + thermal sensor-fusion fault classifier
- `wiki/concepts/fdm-printing.md` — hub page synthesizing all 4 open problems
- `wiki/concepts/input-shaping.md` — feedforward vibration suppression
- `wiki/concepts/extrusion-control.md` — three mitigation classes (pressure advance / camera-based / closed-loop FCP)
- `wiki/concepts/fault-detection.md` — acoustic → multimodal trajectory
- `wiki/concepts/high-speed-fdm.md` — regime shift from positioning-bound to dynamic-mismatch-bound

### Updated

- `wiki/index.md` — populated Sources and Concepts sections (Entities still empty pending Bambu model selection)

### Raw sources moved

5 PDFs renamed to slug match and moved from `research to be indexed/` to `raw-sources/`. Inbox down to ~54 PDFs.

### Pending

- Run `python3 scripts/wiki_lint.py` to verify bidirectional cross-links
- Update ROADMAP.md (W1 advances; ingest pass 1 of N done)
- Continue ingesting next cluster from remaining 54 PDFs

---

## [2026-05-06] deep-read | 4 of 5 first-cluster papers

Deep-read pass on the 5-paper print-quality control cluster ingested earlier today (originally first-2-pages skimmed). Read 4 of 5 fully via Read tool's text-extraction path. Lin paper deep-read deferred — `pdftoppm` / poppler not installed locally, blocking the `pages` parameter on a 32-page 33MB PDF.

### Corrections found and applied

- **Aung 2025**: abstract advertises RLS for parameter estimation, but Algorithm 1 (§III) actually uses response-feature formulas (Mp, Ts, peak time) with closed-form Weierstrass substitution (undamped) and numerical solution (damped). Discrepancy flagged [TENTATIVE]. Added GitHub link (https://github.com/NyiNyi-14/A-TDF.git), simulation parameter ranges (ζ ∈ [0,1], ωn ∈ [π, 3000π]), explicit simulation-only caveat, future-work regression-model note.
- **Waheed 2023**: paper claims three failure modes (clog / breakage / pulley skip) but the experiment as run only contrasts with-material vs without-material — binary, not three-way. Now flagged [TENTATIVE]. Added metrics (91%/88%/85%/86.5%), hardware (Makerbot Method X, SparkFun MEMS mic, ABS), bandpass 100-1200 Hz, dataset size (256 samples 80/20).
- **Hoteit 2025**: added research-grade hardware (5-axis gantry, ROS2 supervisor, Duet motion board, Kalman state estimator), 3rd-order N4SID model, Q/R/K_LQR weights, builds-on-Guidetti-2024-FCP. Flagged simulation 69.81% vs experiment 39.57% RMSE gap as evidence of unmodeled dynamics. Strengthened not-consumer-hardware caveat.
- **Waheed 2025**: critical correction — the accelerometer channel "did not yield significant results" on the static-extrusion test bench, and the headline fused-accuracy 90-95% is *expected* (projected from per-modality performance) not *measured*. The "fused outperforms" claim flagged [TENTATIVE]. Added Google Teachable Machine + Raspberry Pi PCB hardware notes, two-configuration (Acoustic Baseline / Hybrid Fusion) framing.

### Updated

- 4 source pages: read-status `skimmed` → `deep-read`; narrative rewritten with corrections; +1 snippet on Aung and Waheed-2025
- `wiki/concepts/fault-detection.md`: added [TENTATIVE] caveats to bullets 1 (acoustic) and 2 (multimodal fusion) reflecting experiments-vs-framing gap
- `wiki/concepts/input-shaping.md`: strengthened [TENTATIVE] block with GitHub link and regression-model future-work note

### Pending

- **Lin 2025 deep-read deferred**: 32-page PDF, Read tool's `pages` parameter requires `pdftoppm` (poppler-utils) which isn't installed; revisit via `pypdf 6.10.2` text extraction on a future session. Lin source page narrative still accurate based on first-2-pages content from initial ingest.
- Run `python3 scripts/wiki_lint.py` to verify bidirectional cross-links
- Update ROADMAP.md done log + remove deep-read item from backlog
- Pick next cluster from remaining 54 PDFs

---

## [2026-05-06] ingest | 4-paper security side-channel cluster

Second ingest pass, security cluster — IP-theft / side-channel attacks on 3D printers and defenses. Picked these 4 from the remaining 54 PDFs because (a) they collectively define the attack surface (acoustic / optical / magnetic / power across FDM and PBF), (b) one of them is the first-ever published software-only defense (Asgar 2026 / SHM), (c) Tier 2 commercial-design IP theft is directly relevant if the reader ends up selling proprietary geometry on Etsy / MakerWorld. Used `pypdf` via Bash to extract first 10 pages of each PDF to `/tmp/3dp-security/*.txt` (workaround for missing poppler-utils on laptop).

4 source pages + 3 concept pages = 7 pages touched. Within the 3-15 schema bound.

### Created

- `wiki/sources/2026-asgar-quietprint-acoustic-defense.md` — Stealth Head Movement: convex-hull G-code rewriter, Procrustes dissimilarity optimization, ~55% print-time overhead, software-only defense. First-ever published software defense against acoustic side-channels.
- `wiki/sources/2025-chattopadhyay-one-video-optical.md` — ResNet-50 + LSTM recovers printable G-code from IP-camera video; 90.87% similarity; Oriented Bounding Polygon + Subsequence-Aligned DTW for rotation/translation invariance; functional counterfeit padlock key + gear printed from recovered G-code; Geeetech A20T → Ultimaker cross-printer transfer.
- `wiki/sources/2025-jamarani-acoustic-magnetic-decoding.md` — smartphone (Galaxy S22+) acoustic + magnetic dual-channel attack on LULZBOT TAZ; GBDT classifier; MFCC features; 98.80% accuracy / 4.47% MTE; non-intrusive at "greater distances" than prior work.
- `wiki/sources/2025-dolgavin-hearsay-pbf-power.md` — first side-channel attack on industrial PBF (Sintratec S2); 11-probe instrumentation (Fluke i310 current clamps + galvanometer voltage taps + NI USB-6363 DAQ at 20 kHz); Differential Voxelization (DPA-inspired) + voxel pruning + gap filling; 90.29% TP / 7.02% FP / 9.71% FN voxel volume on Gear; "encryption is futile" against MATE threat.
- `wiki/concepts/side-channel-attacks.md` — hub page: six modalities (acoustic / optical / magnetic / power / vibration / thermal), threat-tier continuum (compromised IP-cam → smartphone → planted recorder → MATE), defense classes summary.
- `wiki/concepts/ip-theft-3d-printing.md` — three threat tiers (Tier 1 hobbyist Etsy seller; Tier 2 commercial-designer with proprietary geometry; Tier 3 industrial outsourced AM / MATE). Bambu-specific guidance for the reader's use case.
- `wiki/concepts/g-code-protection.md` — defense-class inventory: file-level (encryption / streaming / TPM / blockchain) vs physical-level (SHM / acoustic masking / dummy commands) plus operational controls (LAN-only mode, camera-off, isolation). Coverage matrix shows no single defense covers all attack surfaces.

### Updated

- `wiki/concepts/fdm-printing.md` — added 3 concept + 3 source backlinks (omitting Dolgavin which is industrial PBF, not FDM). Frontmatter `related:` and inline `## Relations` both updated.
- `wiki/index.md` — 4 new Source rows + 3 new Concept rows.

### Raw sources moved

4 PDFs renamed to slug match and moved from `research to be indexed/` to `raw-sources/`. Inbox down from 54 to 50.

### Methodology note — pypdf workaround

Read tool's `pages` parameter requires `pdftoppm` (poppler-utils). Not installed on laptop. Bypass: `pypdf 6.10.2` is installed; ran `python3 -c "from pypdf import PdfReader; ..."` per PDF, sliced first 10 pages, wrote to `/tmp/3dp-security/<slug>.txt`, then Read those text files. Equivalent to deep-read for pages 1-10. Pages 11+ on the longer PDFs (Decoding IP 22 pages, Hearsay 18 pages, One Video 17 pages) still skim-only — should be fine, since methodology + headline metrics are all in the first 10 pages.

This same workaround unblocks the still-pending Lin 2025 deep-read.

### Pending

- Run `python3 scripts/wiki_lint.py` to verify bidirectional cross-links + read_status frontmatter
- Update ROADMAP.md done log + status line
- Pick next cluster from remaining 50 PDFs (candidates: AI-design / VLM-for-manufacturing, Bambu-specific entity pages once reader chooses model)

---

## [2026-05-06] deep-read | Lin 2025 (one-shot camera-based extrusion optimization)

Long-pending Lin 2025 deep-read — was deferred from first ingest pass on 2026-05-06 because the Read tool's `pages:` parameter requires poppler-utils / `pdftoppm`, which isn't installed on the laptop. With the `pypdf 6.10.2` workaround validated on the security cluster earlier today, ran it on Lin 2025 (32 pages → first 15 to `/tmp/3dp-lin/page-NN.txt`) and reviewed.

**Findings — first 2-pages skim missed substantive errors:**

1. **Author names were wrong.** First-pass page used "Yi-An Lin, Riccardo Guidetti, Luca Nagel" — actual authors per p.1 are **Yufan Lin, Xavier Guidetti, Yannick Nagel**, with Efe C. Balta and John Lygeros correct. Affiliations stand (ETH Zurich Automatic Control Lab + Inspire AG + NematX AG). Email addresses confirm: yuflin@student.ethz.ch, xaguidetti@control.ee.ethz.ch, yannick.nagel@nematx.com.
2. **Hardware was Ender-3 V2, not Bambu/Prusa/Voron.** First-pass narrative implied broad applicability to consumer fast printers. The actual experiment is on a budget Ender-3 V2 with a 0.4 mm nozzle, light-ivory PLA from Fillamentum, layer height 0.2 mm, bed 75 °C, nozzle 200 °C [p.6]. Bambu/Prusa/Voron generality is *plausible* but **not validated** — re-tagged [TENTATIVE] with [NEEDS VERIFICATION 2026-05-06].
3. **The framework uses TWO calibration prints, not one photo.** "One-shot" terminology refers to one identification iteration without firmware flashing, not a single photo. Print 1 = step-reference width pattern (extrusion dynamics ID, with separate τ_expand and τ_shrink time constants). Print 2 = four-corner high-speed pattern (cornering parameter ID for v_m^c and a). Then optimize G-code via QP and emit a third (production) print [p.6, p.9, p.13].
4. **Speed range needs context.** Headline "effectively doubling production speed" maps to **3600 mm/min ≈ 60 mm/s** matched against **1600 mm/min ≈ 26.7 mm/s** baseline on the Ender-3 V2. Bambu printers cruise at 200–500 mm/s (12 000–30 000 mm/min), so Lin's framework is *technique-generalization* (free post-process speed-up on a slow printer), not a Bambu-tier speed contribution.
5. **Snippet quote was a paraphrase, not a verbatim.** The page had: *"We propose a one-shot, camera-based extrusion optimization framework for high-speed Fused Filament Fabrication (FFF). A single smartphone image of a calibration print is sufficient..."* — this does **not** appear in the abstract or anywhere in pages 1-15. Replaced with actual verbatim from p.1 abstract and p.4 contributions list.

### Updated

- `wiki/sources/2025-lin-camera-extrusion-optimization.md` — full rewrite. Authors fixed; hardware corrected to Ender-3 V2; pipeline expanded to four-step description with proper citations; Bambu/Prusa/Voron generality re-tagged [TENTATIVE]; fabricated snippet replaced with two real verbatims (abstract + contributions) plus one supporting open-loop-limitations quote; `read_status` upgraded `skimmed` → `deep-read`.
- `wiki/concepts/high-speed-fdm.md` — corrected fabricated Lin snippet to actual abstract verbatim; added qualifier that Lin's Ender-3 V2 max (60 mm/s) and Hoteit's 5-axis research-grade hardware are below Bambu cruise speed — these papers contribute *technique generalization* rather than absolute-speed records.
- `wiki/index.md` — Lin row updated: "single-photo G-code rewrite" → "two calibration prints + phone camera → optimized G-code; 2× quality-equivalent speed on Ender-3 V2 (1600→3600 mm/min)".

### Pages not extracted (pages 16-32)

Pages 16-32 contain full-part validation results (specific test geometries, surface-roughness numbers, photographs of printed parts). Headline metric and methodology are fully captured in pages 1-15; further deep-read deferred unless a specific question arises.

### Inbox

Unchanged — Lin 2025 was already in `raw-sources/` from first ingest pass; this was a deep-read correction pass, not a new ingest.

### Lint

Clean: 0 orphans / 0 bidirectional gaps / 0 dangling / 0 missing-pages / frontmatter quality clean (17 pages, 92 outbound edges).

---

## [2026-05-06] ingest | 4-paper print-farm / production-economics cluster

Third ingest pass — print-farm operations + production economics. Cluster theme: what changes when you go from one printer to many, and the economic model around productizing a print fleet as a service. Picked these 4 from the remaining 50 PDFs because (a) they collectively define the multi-printer regime (per-machine tuning + scheduling sequential-vs-parallel + MaaS productization), (b) the MaaS architecture papers cross-link cleanly into the security cluster's threat model — Tier-2/Tier-3 attacks apply directly to cloud-distributed G-code, (c) sequential printing on a single printer is the highest-leverage scheduling technique for the reader's Etsy-batch use case (failure robustness + multi-color purge savings) before they ever own a second printer. Used `pypdf` workaround again for first 10-12 pages of each PDF.

4 source pages + 3 concept pages = 7 pages touched. Within the 3-15 schema bound.

### Created

- `wiki/sources/2025-wang-collaborative-parameter-recommender.md` — sequential matrix completion (ALS + spectral clustering + ridge regression) on a 10-printer FDM mini-farm; references industry-scale Prusa 600 / JinQi 2500 / Slant3D 800 fleets; significantly faster convergence than independent per-machine optimization.
- `wiki/sources/2025-ivkic-cost-benefit-maas.md` — Cloud Crafting Platform on Microsoft Azure SOA; testbed of 3 printers behind OctoPi RPis (Ultimaker 2+ CONNECT, Creality K1 MAX, Prusa MK4); per-ring cost €2.121-€2.237 vs €10-15 market price = 400-600% margin; profit share 40 (platform) / 30 (printer operator) / 20 (web shop) / 10 (designer); security gap acknowledged but no defenses implemented.
- `wiki/sources/2025-surynek-sequential-printing-cegar.md` — SEQ-PACK+S formal problem (NP-hard reduction from rectangle packing); Z3 SMT solver + CEGAR-inspired refinement loads PolygonLines-not-Intersect constraints lazily; ships in PrusaSlicer 2.9.1 (github.com/surynek/cegar-seq); Z3 ≫ Gecode CSP, CEGAR-SEQ ≫ eager.
- `wiki/sources/2026-hatton-parallelobox-aabb-decomposition.md` — AABB height-field decomposition with k-means++ seeds + metaheuristic outer loop over printer count + clustering configs; dominates Symmetry Slicer, comparable-or-better than Cube Skeleton Segmented Shell on complex geometry; minutes-of-compute trade against hours of saved parallel-printing time; "Brain Left" MRI test geometry.
- `wiki/concepts/print-farm-operations.md` — hub page; three problem classes that emerge above one printer (per-machine variability + tuning, scheduling, MaaS productization+security); reader-trajectory table by fleet size.
- `wiki/concepts/print-job-scheduling.md` — sequential-on-one-printer vs parallel-across-many comparison; multi-color purge math (10 obj × 3 colors × 100 layers: 30 sequential vs 3000 slice-by-slice changes); reader-relevance table.
- `wiki/concepts/am-as-a-service.md` — economics deep-dive; comparison table of distribution channels (Etsy direct STL ~95% / MakerWorld hybrid TBD / MaaS 10% / industrial Shapeways/Hubs/Xometry); explicit security gap analysis showing Tier-2/Tier-3 attacks from ip-theft cluster apply directly to MaaS architecture.

### Updated

- `wiki/concepts/fdm-printing.md` — added 3 concept + 4 source backlinks (all 4 sources are FDM-applicable, unlike security cluster where Dolgavin was PBF-only). Frontmatter `related:` and inline `## Relations` both updated.
- `wiki/concepts/ip-theft-3d-printing.md` — added backlink to am-as-a-service + ivkic source + print-farm-operations.
- `wiki/concepts/g-code-protection.md` — added backlink to am-as-a-service + ivkic source.
- `wiki/index.md` — 4 new Source rows + 3 new Concept rows.

### Raw sources moved

4 PDFs renamed to slug match and moved from `research to be indexed/` to `raw-sources/`. Inbox down from 50 to 46. `raw-sources/` now holds 13 PDFs (5 first-cluster + 4 security + 4 print-farm).

### Cross-cluster integration

`am-as-a-service.md` explicitly cross-links to `ip-theft-3d-printing.md` and `g-code-protection.md`: the Ivkic Cloud Crafting architecture distributes G-code over the public cloud to remote SME printers, which is *exactly* the Tier-2 (malicious SME operator) and Tier-3 (insider MATE) threat model from the security cluster. Ivkic acknowledges security as non-functional but implements **none** of the SHM / TPM-attestation / chunked-STL defenses cataloged in `g-code-protection.md`.

### Lint

Clean: 0 orphans / 0 bidirectional gaps / 0 dangling / 0 missing-pages / frontmatter quality clean (24 pages, 146 outbound edges).

### Pending

- Update ROADMAP.md done log + status line (24 pages, ingest pass 3 of N done)
- Pick next cluster from remaining 46 PDFs

---

## [2026-05-06] ingest | Bambu materials baseline cluster (vendor-doc, no PDF inbox)

External-source ingest. Pulled Bambu Lab's two canonical filament-reference pages via Exa MCP — the comparison-table tool at `bambulab.com/en-us/filament/guide` and the wiki material-table at `wiki.bambulab.com/en/general/filament-guide-material-table`. No raw PDFs consumed from inbox; this fills the materials gap that was identified in pass 3 and is the single highest-friction gap on day 1 of reader owning a Bambu printer.

### Created

- `wiki/sources/2026-bambu-filament-guide.md` — vendor-doc source page; `maturity: validated` (first-party manufacturer data); flagged single-source with cross-validation deferred to Filabase / CNC Kitchen / My Tech Fun if a specific claim becomes load-bearing.
- `wiki/concepts/filaments-baseline.md` — concept hub. 30-second decision matrix + mechanical comparison table (PLA / PETG / PETG HF / ABS / ASA / TPU 95A HF) + process comparison table + 4 cross-cutting rules (enclosure / drying / AMS-lite / hardened-nozzle) + decision tree + "what's NOT covered" (PC, PA, fiber-reinforced, specialty PLA).
- `wiki/entities/materials/pla.md` — default filament. Covers Basic + Matte / Silk / Tough / PLA-CF / Marble / Wood / Sparkle / Glow / Aero variants. Storage and biodegradability caveats.
- `wiki/entities/materials/petg.md` — functional default. PETG vs PETG HF comparison (HDT 69 vs 87°C; HF requires drying; HF has worse Z layer adhesion). PETG-CF caveats. Bed-adhesion glue requirement.
- `wiki/entities/materials/abs.md` — engineering filament. **Enclosure-required hardware constraint** (X1/X1C/P1S only — A1/A1 mini double-disqualified by enclosure + AMS-lite). Acetone-smoothing. Annealing.
- `wiki/entities/materials/asa.md` — UV-stable variant of ABS. ASA-vs-ABS choice table (ASA wins almost every dimension except marginal impact-XY). Better AMS-lite story than ABS.
- `wiki/entities/materials/tpu.md` — flexible elastomer. Shore-hardness ladder (95A / 90A / 85A). TPU 95A HF only AMS-compatible (dedicated port; not on AMS lite). Drying required (1.08% water absorption — highest of baseline).

### Updated

- `wiki/concepts/fdm-printing.md` — added backlinks to filaments-baseline + 5 material entities + bambu-filament-guide source. Hub now points at the materials cluster.
- `wiki/index.md` — 1 new Source row + 1 new Concept row + 5 new Materials entity rows (under Entities > Materials, replacing the "no pages yet" placeholder).

### Raw sources moved

None (vendor-doc pages, captured via Exa crawl directly into source page snippets). `raw-sources/` unchanged at 13 PDFs.

### Cross-cluster integration

Materials cluster is upstream of every functional-print decision the reader will make on day 1. Decision matrix in `filaments-baseline.md` covers the printer-vs-material question (A1 / A1 mini are open-frame so ABS / ASA out of reach; PETG covers most of what hobbyists historically used ABS for). Cross-link to `concepts/fdm-printing.md` hub completes the entity-vs-process-vs-source triangle for materials.

### Lint

Clean: 0 orphans / 0 bidirectional gaps / 0 dangling / 0 missing-pages / frontmatter quality clean. **31 pages, 202 outbound edges** (up from 24 / 146 before this ingest).

### Pending

- Update ROADMAP.md done log + status line (31 pages, ingest pass 4 done)
- Update hot.md
- Future: Bambu printer entity pages (X1C / P1S / A1 / A1 mini) — would tie the printer-vs-material compatibility into a single hop

## [2026-05-07] ingest | 3-paper VLM-in-manufacturing cluster (sensing / manipulation / control)

User selected option 1 from next-options list — AI-design / VLM-for-manufacturing cluster. Three arXiv-tier papers in inbox covering orthogonal angles of foundation-model application to manufacturing, ingested as a unified cluster.

### New source pages

- `wiki/sources/2026-mahjourian-vlm-iris.md` — VLM-IRIS (Mahjourian + Nguyen, Michigan Tech, ASME 2026). CLIP ViT-B/32 + magma colormap preprocessing + centroid prompt ensembling for zero-shot object presence on Prusa MK3S build plate via FLIR Boson thermal IR. Best 100% accuracy (room temp + magma + centroid), 92% (hot bed). PETG parts. **No model retraining.**
- `wiki/sources/2025-chen-tau-schema-vlm.md` — τ schema (Chen + Guo, HKUST GZ, arXiv 2512.11275v1). 8-field τ tuple ⟨obj, iface, pre, contact, prim, traj, tol, dyn⟩ as knowledge primitive injected into VLM prompts. Case study: 3D-printer empty-spool removal by Airbot MMK2 dual-arm robot. Plan-quality only (no hardware execution). Headline: contact/tolerance specificity 35→89% with τ-anchoring (GPT-4o, N=10).
- `wiki/sources/2025-margadji-cipher.md` — CIPHER (Margadji + Pattinson, Cambridge, arXiv 2506.08462v1). Vision-Language-Action (VLA) framework: Llama-3.2 + ResNet-152 process expert + LoRA + RAG. Endoscope-on-printhead. 5× MAE reduction (82.92→17.62) on flow rate regression vs naive VLM fine-tune. 35 pages — first 12 deep-read; methods + extended figures deferred.

### New concept hub

- `wiki/concepts/vlm-in-manufacturing.md` — synthesizes the three papers around three orthogonal angles: **Sensing** (VLM-IRIS), **Manipulation** (τ-schema), **Control** (CIPHER). Establishes that bare-prompt VLMs are insufficient for engineering applications — each angle requires a load-bearing technique (modality bridging / schema anchoring / process expert hybrid). Practical translation for the reader: structured prompts beat freeform; never trust VLM-generated numeric parameters.

### Updated

- `wiki/concepts/fdm-printing.md` — added 4 backlinks (3 sources + new concept hub).
- `wiki/concepts/fault-detection.md` — added 3 backlinks (VLM-IRIS + CIPHER + concept hub). Both papers extend the fault-detection conversation toward language-model-grounded reasoning.
- `wiki/concepts/extrusion-control.md` — added 2 backlinks (CIPHER + concept hub). CIPHER's flow-rate regression is the same regression problem extrusion-control's force-feedback approaches solve from the control side.
- `wiki/entities/materials/petg.md` — added VLM-IRIS source backlink (the paper used PETG parts as test artifacts).
- `wiki/index.md` — 3 new Source rows + 1 new Concept row.

### Raw sources moved

- `research to be indexed/VISION–LANGUAGE MODELS FOR INFRARED INDUSTRIAL SENSING IN ADDITIVE MANUFACTURING SCENE DESCRIPTION.pdf` → `raw-sources/2026-mahjourian-vlm-iris.pdf`
- `research to be indexed/Towards Logic-Aware Manipulation- A Knowledge Primitive for VLM-Based Assistants in Smart Manufacturing.pdf` → `raw-sources/2025-chen-tau-schema-vlm.pdf`
- `research to be indexed/Hybrid Reasoning for Perception, Explanation, and Autonomous Action in Manufacturing.pdf` → `raw-sources/2025-margadji-cipher.pdf`

`raw-sources/` now at 16 PDFs.

### Cross-cluster integration

Anchors a new vertical: foundation-model AI applied to FDM. Adjacent to the existing fault-detection cluster (CIPHER's process expert is what fault-detection's classifiers will look like in 3-5 years) and the extrusion-control cluster (CIPHER directly addresses flow-rate regression). The reader's Etsy-print-farm context maps onto VLM-IRIS most directly — automation-grade build-plate monitoring for unloading is the cleanest practical application. τ-schema and CIPHER are research-trajectory rather than productizable today.

### Lint

Clean: 0 orphans / 0 bidirectional gaps / 0 dangling / 0 missing-pages / frontmatter quality clean / 0 stale NEEDS VERIFICATION. **35 pages, 228 outbound edges** (up from 31 / 202 before this ingest).

### Brief staged

- `briefs/2026-05-07_vlm-prompt-discipline.md` — 2 actionable rules for the reader's day-1 chat-VLM workflow: (1) structured prompt template (printer / filament / symptom / what's-been-tried / ambient / photo) beats freeform with τ-schema empirical backing (35→89% specificity); (2) never trust VLM-generated numeric parameters with CIPHER process-expert backing (5× MAE reduction). Includes copy-pasteable prompt template + the "when chat VLMs are genuinely useful" guidance + a forward-looking note about VLM-IRIS as the most translatable paper for Etsy-print-farm automation.

### Future / deferred

- Deep-read CIPHER pages 13+ to validate out-of-distribution + autonomous-fabrication claims
- Tier-2 sweep for VLM-failure-mode papers (called out as missing from cluster)

## [2026-05-15] cross-wiki route | gracia.ai — Gaussian Splatting volumetric video (3D-export angle)

Cross-wiki stub routed from `@osint-wiki/sources/eval-github-repos-2026-05-13.md`.
- Created wiki/concepts/2026-05-13_gracia-ai-volumetric-3d-export.md (stub)

## [2026-05-16] cross-wiki ingest | reBot-DevArm — open-source 6-DOF robotic arm (hybrid CNC + 3D-print)

Cross-routed from OSINT-workspace tool-eval ingest `@osint-wiki/sources/tool-eval-wiki-fit-v3-iteration-2026-05-16.md` — scored STEAL-FROM tier with primary fit in this wiki. Value to the 3D-printing workspace is the project's documented hybrid CNC+print manufacturing methodology, not the robot itself.

### Created (1 page)

- `wiki/entities/tools/rebot-devarm.md` — entity tool page. 6-DOF arm (1.5 kg payload, <0.2 mm precision); bisected architecture (CNC-machined Aluminum 5052 ±0.02 mm for load-bearing parts / 3D-printed Bambu ABS + TPU 95+ for the rest, TPU on Soft Fingers). Captures concrete BOM detail: 30–45% infill for ABS Black joint bases, documented component substitutions, hardware STEP files. License split: hardware CERN-OHL-W-2.0 (copyleft triggers only on hardware-design redistribution — internal print-farm use is clean), software Apache-2.0 (Motorbridge SDK + rebotarm_ros2 Jazzy workspace). One `[NEEDS VERIFICATION 2026-05-16]` flag on long-term durability/deflection of printed MGN9 slider brackets under continuous payload.

### Modified (4 pages)

- `wiki/entities/materials/abs.md` — added `rebot-devarm.md` backlink + Relations; bumped `updated`.
- `wiki/entities/materials/tpu.md` — added `rebot-devarm.md` backlink + Relations; bumped `updated`.
- `wiki/concepts/print-farm-operations.md` — added `rebot-devarm.md` backlink + Relations; bumped `updated`.
- `wiki/index.md` — added reBot-DevArm row under Tools.

Pages touched: 5 (1 created + 4 modified) — within schema bound. Not committed; left staged.

## [2026-10-25] tooling | verification-tag split reached this domain

- `[NEEDS VERIFICATION]` tags that recorded unresolved work rather than an unchecked fact were migrated to the new `[OPEN QUESTION DATE]` tag, which carries no expiry. Nothing here needed a fact re-check; this entry records the schema change touching pages in this wiki.

## [2026-10-27] ingest | fabrication methods wave (2 pages)

- **Inverse origami (arXiv:2610.34903).** A wrinkle structure is modelled as a unidirectional stretching field, derived from the target curved surface and then translated into spatially varying wrinkle direction and spacing. Reported with 3D-printed prototypes, so the design loop closes at a physical part.
- **Additively manufactured microwave cavity (arXiv:2610.35588).** The cavity is an AM end-use part inside a working cold-atom clock: SNR 370 at 1 Hz, mid-term instability 6.7 x 10^-14 at 3 x 10^4 s. A mu-metal foil fixed a quadratic Zeeman shift that had limited stability past 10 s.
- Files created: `sources/arxiv-2610.34903-inverse-origami-inspired-by-insect-morphogenesis-2026-10-27.md`, `sources/arxiv-2610.35588-a-low-volume-cold-atom-microwave-clock-with-an-a-2026-10-27.md`. Index rows added.
- Boundary: abstract-level reads only. No process or material recommendation is claimed.


## [2026-11-01] ingest | inbox drain (1 pages)

- `sources/arxiv-2610.36598-openjaws-an-open-hardware-umi-framework-with-ste-2026-11-01.md` — OpenJaws: open 3D-printed UMI gripper with stereo localization

## [2026-11-01] ingest | inbox drain (2 pages, late arrival)

- `sources/arxiv-2610.39046-a-3d-measurement-workflow-for-assessing-replicat-2026-11-01.md` — A 3D measurement workflow for replication quality and printed-insert tool degradation
- `sources/arxiv-2610.38948-open-source-framework-for-the-visualization-quan-2026-11-01.md` — 3D Slicer framework for 4D flow and high-dimensional MRI. Weak fit; filed as routed from the inbox batch rather than dropped.

## [2026-11-02] archive | 3 raws to egress-fi

`arxiv-2610.36598`, `arxiv-2610.38948`, `arxiv-2610.39046` → `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/`. All size-verified; local copies removed. Location fields added to the two source pages created on 2026-11-01.

## [2026-11-03] ingest | v10.11 wave (3 papers)

- `sources/arxiv-2611.02622-isotropic-metamaterials-hashin-shtrikman-pinn-2026-11-03.md` — **new**. Hashin-Shtrikman stiffness limit reached isotropically with a PINN as the design generator.
- `sources/arxiv-2611.02850-self-aligning-printed-structures-optical-fibers-2026-11-03.md` — **new**. Passive compliant alignment plus planar batch printing. Two-photon scale, not FDM.
- `sources/arxiv-2611.03216-one-shot-printable-soft-robots-co-design-2026-11-03.md` — **new**. The strongest FDM-relevant paper of the three: differentiable MPM co-design producing a monolithic print with no post-assembly.

Re-delivered and already filed: `2610.36598`, `2610.38948`, `2610.39046`. Archived again without new pages.

## [2026-11-05] ingest | Link Evaluation v10.11 (1 paper)

- `sources/arxiv-2611.04251-differentiable-topology-acoustic-holography-2026-11-05.md` — **new**. Acoustic lens topologies generated as 3D material distributions, with a differentiable solver that does not assume a thin element. Printable part in the medical and NDT space.

Re-delivered and already filed: `2611.02850`, `2611.03216`.

## [2026-11-10] ingest | Mechanical Engineering Skills: An Open Library of Agent Skills for Design, Analysis and Manufacturing

- Created `sources/arxiv-mechanical-engineering-skills-2611.05758.md`.
- Created `entities/tools/mechanical-engineering-skills.md` — repository, install command, skill anatomy, fallback limits.
- Created `concepts/agent-skill-libraries-mechanical-engineering.md` — the six verification rules, and why the packaging matters more than the skills.
- Updated `concepts/self-improving-cad-generation-agents.md` — backlink; one CAD-agent loop is now one skill in the library.
- Updated `concepts/extrusion-control.md` — backlink; `llm-3d-print-monitor` names bounded in-print correction on Klipper.
- Updated `concepts/fdm-printing.md` — backlink to the new concept.
- Created `sources/arxiv-2605-17448-self-improving-cad-agents.md` edit — backlink only.
- Key limit recorded: the library installs folders, not solvers. A missing dependency returns a validator, an analytical estimate, or rehearsal data.
- Routing: wiki-only; no distribution. The paper gives no with-versus-without benchmark, so it does not justify a tool trial on the print farm.

## [2026-11-10] ingest | Developing the Field Selector System for the SHARP Multi-IFU

- Created `sources/arxiv-sharp-field-selector-system-2611.06332.md`.
- Created `concepts/precision-optomechanics-am.md` — shared with 2611.06898; states the tolerance-chain method.
- Updated `concepts/fdm-printing.md` — backlink to the new concept.
- Key limit recorded: no additive manufacturing. The structural box is machined 6xxx or 7xxx aluminium. Filed for the method that converts mechanical error into optical tilt.
- Measured prototype errors: total tilt ±0.115 degrees from ±0.30 mm combined shift; ambient test only, cryogenic deferred.
- Routing: wiki-only; no distribution. No print-farm link.

## [2026-11-10] ingest | 3D Printed Monolithic Optomechanical Chassis for an Unbalanced Field-Widened Interferometer

- Created `sources/arxiv-monolithic-optomechanical-chassis-2611.06898.md`.
- Updated `concepts/precision-optomechanics-am.md` — second source, printed route.
- Updated `concepts/industrial-am-monitoring.md` — backlink; L-PBF process rules and a failed long build.
- Results: 13% smaller footprint with 2-inch optics, about 20% with 1-inch; visibility 0.861 ± 0.025 single-mode and 0.878 ± 0.038 multimode, against more than 0.98 with conventional mounts.
- Key limit recorded: the 20-hour print failed, and the flexures keep low-frequency modes. A printed flexure trades a bolted joint for an elastic mode.
- Routing: wiki-only; no distribution. L-PBF Invar36 is a lab process, not a P1S process.

## [2026-11-10] ingest | Evaluation of Image Noise from Computed Tomography in an Organ-Specific Anthropomorphic Phantom

- Created `sources/arxiv-ct-image-noise-phantom-2611.07357.md`.
- Updated `concepts/niche-fdm-applications.md` — backlink.
- Updated `sources/2024-rotoo-canine-head-phantom-vet.md` — backlink between the two phantom QA studies.
- Key limit recorded: the phantom is a bought Kyoto Kagaku PBU-60 model. No additive manufacturing. Weak fit, filed as a phantom-QA precedent only.
- Results: CTDIvol against Noise Index is a power law with exponent -2.23; DLIR cuts liver dose by about 1.3 mGy, about 22%; the authors call the numbers noise-matched projections, not validated protocols.
- Routing: wiki-only; no distribution. No print-farm link.

## [2026-11-10] ingest | Towards Track Height Control in Additive Manufacturing on Porous Substrates

- Created `sources/arxiv-track-height-control-am-2611.07704.md`.
- Updated `concepts/extrusion-control.md` — backlink; the three control classes map onto FDM.
- Updated `concepts/industrial-am-monitoring.md` — backlink.
- Key limit recorded: conceptual paper, no experimental control result. The recommendation is for the authors' DED-LB machine, not for FDM.
- Useful method: step changes along one track give both steady-state and dynamic response from one track.
- Routing: wiki-only; no distribution. The paper does not test any filament printer. [OPEN QUESTION 2026-11-10] which class suits a P1S farm.

## [2026-11-10] ingest | Development of Anthropomorphic Arm for Collaborative and Home Service Robot CHARMIE

- Created `sources/arxiv-anthropomorphic-arm-charmie-2611.08013.md`.
- Created `concepts/printed-robot-arm-platforms.md` — pairs the all-printed Inmoov build with the bisected reBot-DevArm part split.
- Updated `entities/tools/rebot-devarm.md` — backlink.
- Updated `entities/materials/pla.md` — backlink.
- Updated `concepts/open-source-legged-robotics.md` — backlink; extends the printed-robotics material from legs to arms.
- Print data recorded: 1864 g of PLA, 804 g of motors, about 2700 g total, 5 DOF, Makerbot Replicator 2.
- Key limit recorded: no pose accuracy, repeatability, or payload test. The safety factor of 15 is a static FEA result.
- Routing: Bambu/P1S print farm. The 1.9 kg printed mass per arm is a usable capacity figure. No brief is warranted; the modifications are maker-tier.

## [2026-11-10] ingest | FishSense Lite: A Camera-Based, Single Laser Hardware Framework

- Created `sources/arxiv-fishsense-lite-laser-mount-2611.08732.md`.
- Updated `concepts/fdm-research-tools.md` — backlink; printed fixture for a research instrument.
- Updated `entities/materials/pla.md` — backlink.
- Results: rigid targets within 1.3%; 99% of 1,055 frames inside a 15% error budget; mean difference against stereo +0.8% on seven wild fish; 73 fish across seven dives.
- Key design point recorded: the mount is 1% of a US$1,300 unit and the only part that must be made. The fixture sets the geometry; repeat frames carry the accuracy.
- Routing: wiki-only; no distribution. The mount is a simple PLA clamp with no print-farm process lesson.

## [2026-11-10] ingest | Segmenting Geometric Textures of 3D Meshes

- Created `sources/arxiv-geometric-texture-mesh-segmentation-2611.08897.md`.
- Updated `concepts/ai-design-tools.md` — backlink; texture-region editing on a scanned or sculpted mesh.
- Key limit recorded: weak fit. The paper names 3D printing once and prints nothing. The public benchmark at github.com/ALingll/GTSeg is the only reusable asset.
- Routing: wiki-only; no distribution. No slicer, filament, or tolerance content.


## [2026-11-11] ingest | Repository Revenue Evaluation (3 papers)

- `sources/arxiv-2611.13800-additive-ceramic-optical-platforms-2026-11-11.md` — **new**. Lithography-based ceramic manufacturing for alignment-free atomic sensor heads.
- `sources/arxiv-2611.13876-spion-branching-geometry-2026-11-11.md` — **new**. Branching geometry governs nanoparticle transport; experiment and simulation coupled.
- `sources/arxiv-2611.13983-robotic-am-path-planning-2026-11-11.md` — **new**. Optimisation-based path planning validated on a UR10e in winding and printing.

## [2026-11-14] ingest | Gradient-Free Inverse Design of 3D Nanophotonic Devices Using the Level-Set Method

- Created `sources/arxiv-gradient-free-inverse-design-3d-nanophotonics-2611.15656.md`.
- Created `concepts/inverse-design-am-parts.md` — gradient-based versus gradient-free inverse design, and why a discrete DFM rule cannot enter a gradient loop.
- Updated `concepts/printed-photonics-background.md` — backlinks; first page there about how a 2PP device gets its shape.
- Updated `concepts/ai-design-tools.md` — scope note; generative 3D is not inverse design.
- Updated `sources/arxiv-2611.04251-differentiable-topology-acoustic-holography-2026-11-05.md` — backlink; the gradient-based neighbour.
- Method: level-set geometry from Gaussian radial basis functions, 384 weights; differential evolution via Nevergrad; FDTD solver Meep; connected-component analysis enforces material and void connectivity as a hard constraint.
- Results: Y-splitter 12 × 8 × 2 µm, 42.5% coupling efficiency, more than 45% flux transmission; 10 000 iterations, about 75 h on 8 CPU processes; stable when re-evaluated at double resolution.
- Routing: wiki-only; no distribution. The devices are micron-scale 2PP photonics. A consumer FDM printer cannot make them, and no figure applies to a print farm.

## [2026-11-14] ingest | Bulk CMSX-4 Single-Crystal Builds via Laser-Directed Energy Deposition

- Created `sources/arxiv-bulk-cmsx-4-single-crystal-lded-2611.16535.md`.
- Updated `concepts/industrial-am-monitoring.md` — backlink; new section on a closed loop whose target is a microstructure, not a geometry.
- Updated `sources/arxiv-track-height-control-am-2611.07704.md` — backlink; same machine class, different controlled variable.
- Name correction recorded: the inbox filename says `cmsx-4`, and the source page was described as a thermoelectric material. The alloy is CMSX-4, a nickel-base single-crystal superalloy. The paper has no thermoelectric content.
- Method: L-DED of 10 mm × 100 mm CMSX-4 rods on a single-crystal substrate; a 10 Hz infrared camera drives laser power down from 1200 W to 1000 W; a process simulation sizes an external cooling setup.
- Results: continuous single-crystal growth to nearly twice the height of power control alone; EBSD confirmation; near-constant primary dendrite arm spacing; 47% shorter solutionizing time; precipitate structure close to the cast material.
- Routing: wiki-only; no distribution. Powder-fed metal AM with a 1000 °C substrate is outside a Bambu print farm. The control pattern is the transferable part.

## [2026-11-22] ingest | Technical Report of Mobile Manipulator Robot for Industrial Environments

- Created `sources/arxiv-mobile-manipulator-robot-2611.22852.md`. Twenty-five pages. Team Auriga, Shahid Beheshti University. Built for the RoboCup @Work league.
- Updated `concepts/printed-robot-arm-platforms.md` — backlink and a third datapoint: the printed part is only the end effector.
- Hardware: aluminium-profile chassis at about 17 kg, four Mecanum wheels, 5-DOF arm with 65 cm reach and about 450 g payload, 3D-printed gripper. Custom ESP32 boards and a Jetson Orin NX.
- Software: ROS Noetic, Hector SLAM, A*, YOLOv11s-Seg on about 65K synthetic plus 6K real images.
- Results: grasp and place success from 40% for a bearing to 95% for a small aluminium profile, 20 trials per object. No confidence interval.
- Gap recorded: the paper states no filament, printer, layer height, infill, print time, or part count. It yields no FDM process data.
- **Judgement:** weak fit. 3D printing is a small part of an integration report.
- Routing: wiki-only; no distribution. The usable part is a structural datapoint on where a printed part sits in a load path.

## [2026-11-25] ingest | Compact Slow-Wave Hybrid Magnonics on Ultrahigh-Permittivity Substrates

- Created `sources/arxiv-compact-slow-wave-hybrid-magnonics-2611.31612.md`. Seven pages. Jiang, Yun, Yan, Pishehvar, Davaji and Zhang, Northeastern University.
- Updated `concepts/printed-photonics-background.md` — backlink and a new section on printing electronics onto a foreign substrate.
- Method: drop-on-demand piezoelectric inkjet with two heads, silver-nanoparticle conductive ink and polymer dielectric ink. Minimum feature 100 µm. The dielectric corner frames print first at 10 µm per layer, then the job pauses, the 0.5 mm ceramic goes into the pocket, and the silver pattern prints at 1 µm per layer to 18 µm.
- The enabling detail: a manufacturer control extension exposes the layer sequence and allows a programmed pause. The printer keeps its coordinate frame, so the pattern stays registered to the part loaded mid-job.
- Results: six devices, finger length 600 to 3000 µm, cutoff 2 to 11 GHz. Finger length shrinks about four times against a Rogers TMM10i board. Coupling rises from 0.65 GHz to 1.1 GHz, g/fp ≈ 22%.
- **Judgement:** weak fit. The additive process is a means to a microwave device. No FDM printer, filament, slicer or heat setting appears.
- Routing: wiki-only; no distribution. The one transferable idea is the printed registration pocket plus pause, and it is untested on desktop hardware.

## [2026-11-25] ingest | DED-Agent: An Agentic AI Method for Autonomous Thermal Simulation Model Development and Calibration in L-DED

- Created `sources/arxiv-ded-agent-agentic-thermal-simulation-2611.32822.md`. Eleven pages. Song, Dai and Cheng, University of Maryland.
- Updated `concepts/industrial-am-monitoring.md` — backlink and a section on the simulation model being built by agents.
- Updated `concepts/self-improving-cad-generation-agents.md` — backlink and a contrast section: this loop writes the model, not the part.
- Architecture: a supervisor plus an intent agent (validated JSON specification), a simulation agent (Gmsh mesh, FEniCSx solve, automatic checks) and a calibration agent (HOPGD surrogate, trust-region search).
- Results: five published L-DED benchmark builds. Four reach 0.89–2.48% error after three calibration rounds. The tube-band case stops at 8.26% from model-form error.
- Notable failure mode: the same build with an under-specified prompt rose from 9.13% to 13.12% error. The agent flags every assumed parameter.
- **Judgement:** weak fit for printing hardware, moderate fit as an agent-harness pattern. Powder-fed laser metal AM is outside a Bambu farm.
- Routing: wiki-only; no distribution. The transferable part is the verify-and-retry shape, not the process.

## [2026-12-06] ingest | Power Response of Air-Clad Polypropylene Terahertz Waveguides to Localized Heating

- Created `sources/arxiv-air-clad-polypropylene-thz-waveguides-2612.01401.md`. Twenty-two pages. Liu and co-authors, Beijing Institute of Technology and Philipps University of Marburg.
- Updated `concepts/printed-photonics-background.md` — backlink and a new section on printed diffractive and nanophotonic devices.
- Method: continuous-wave measurement of four printed air-clad polypropylene guides from 110 to 320 GHz, with a thermomechanical model and a coupled-mode calculation.
- Result: phase, not loss, sets the power response. A 32 K local rise shifts mode phase by up to 2.2 rad, and power by −8 to +3.9 dB. The sign depends on the interference state before heating.
- **Judgement:** no FDM content. The guide is a printed optical part; the paper studies thermal phase, not printing.
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | Predictive-Reactive Digital Twin for Thermal-Aware Scheduling in Multi-Part Wire Arc Additive Manufacturing

- Created `sources/arxiv-predictive-reactive-digital-twin-waam-2612.04040.md`. Thirty-one pages. Li, Denoréaz, Bambach and Afrasiabi, ETH Zürich.
- Updated `concepts/industrial-am-monitoring.md` — backlink and a section on thermal-aware scheduling of many parts.
- Updated `concepts/print-job-scheduling.md` — backlink and a third regime: interleave parts to fill thermal waits.
- Method: offline multi-part finite element thermal model with lumped build-platform coupling and balanced truncation; set-partitioning batching; online queue-based scheduler driven by in-situ thermal readings.
- Results: a 12-part, three-geometry order at 897 min measured against 881 min predicted, 55% shorter than individual fabrication. Batching gave most of the gain; offline optimisation added 8% and 14%. Model reduction cut simulation time by 65%; duration error stayed within 10%.
- **Judgement:** strong AM process fit, but metal WAAM. The two-layer loop — offline plan plus online sensor-reactive rule — transfers to a print farm; the heating physics does not. [TENTATIVE — one order, one machine]
- Routing: wiki-only; no distribution. The scheduling pattern is noted, not wired.

## [2026-12-06] ingest | Hybrid Holographic Acoustic Tweezers

- Created `sources/arxiv-hybrid-holographic-acoustic-tweezers-2612.05345.md`. Twelve pages. Emmens and co-authors, University of Bristol.
- Updated `concepts/printed-photonics-background.md` — backlink and a note that the printed part is a passive diffractive resin hologram.
- Method: split each hologram into a dynamic part (phased ultrasonic array) and a static part (3D-printed resin hologram). The resin hologram sits on the array and raises effective resolution.
- Results: a more uniform field; one quarter the drive voltage for the same peak RMS pressure; up to 3x stiffer trap in simulation; trapping time 23 s to 3 s.
- **Judgement:** no FDM content. This is a lab acoustic-tweezer instrument; the printed part is likely SLA resin. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | 3D Printing of Crystalline Silicon Nanostructures

- Created `sources/arxiv-3d-printing-crystalline-silicon-nanostructures-2612.05706.md`. Seven pages. Mikulicz and Semenova, DTU Electro and NanoPhoton.
- Updated `concepts/printed-photonics-background.md` — backlink and a section note.
- Method: electron-beam lithography of each cross-section layer in a silicon-on-insulator wafer, then transfer printing to assemble the layers into 3D. Features down to 20 nm.
- Results: a 3D silicon photonic crystal with 46% air fraction, a metalens, and calibration structures, printed onto SOI, glass, waveguides and fibre. A six-layer crystal converts nearly half of transmitted light to the orthogonal polarisation, about 7x a single layer.
- **Judgement:** no FDM content. The "printing" is layer transfer of lithographically patterned silicon, not extrusion. Nanophotonics only. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | Morphological Control in a Robophysical Analog of Aneuronal Animals (Casterbot)

- Created `sources/arxiv-casterbot-robophysical-aneuronal-2612.06164.md`. Fifty pages. Leffell and Prakash, Stanford University.
- Created `concepts/printed-morphology-robots.md` — a stub hub for printed robots where body geometry does the control work. Casterbot is the first source.
- Method: a modular, untethered robot of 3D-printed motorised caster nodes with a passive rotational degree of freedom, linked by passive elastic springs, running open-loop with no on-board sensing or computation.
- Findings: coherent collective modes — flocking, rigid rotation, travelling shear waves. Two geometry parameters, caster trail and lateral offset, tune the balance; shear waves need a non-zero lateral offset. The robot escapes a simple cage, and node chirality gives side-selective escape.
- **Judgement:** weak FDM fit. The printed nodes are a fabrication convenience; the paper reports no filament, printer, or print setting. The transferable idea is to treat part geometry as a control parameter. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-06] ingest | Tactile Math Atlas — printable accessibility plates

- Ingested `DresdenGman/Tactile-Math-Atlas` from the deep multi-wiki eval batch of 2026-12-06. MIT, plus a separate `LICENSE-MODELS.md` for the printable artefacts.
- 28 plates and 4 swap-in tiles making graphs readable by hand, audible left to right, and explainable aloud — `y = x` through the Riemann zeta function, with AP Calculus and AP Statistics coverage. Generated from code; one command rebuilds the set.
- **The README discloses what has not been done**: nothing printed, measured, reviewed by a certified braille transcriber, or tried with a blind or low-vision student. The plates are a design proposal until `docs/USER_TESTING_PROTOCOL.md` is executed. That disclosure is the most transferable part of the project.
- Created `concepts/printable-educational-models.md` — the pattern for models whose acceptance test is a person rather than a fit.
- Routing: wiki-only; no distribution. No Cemini project ships educational models.
- Note: the evaluation document that surfaced this item had quarantined it as unverifiable. The repository was publicly readable throughout.

## [2026-12-08] ingest | Density-bridged level-set framework for smooth-boundary topology optimization

- Created `sources/arxiv-density-bridged-level-set-topology-optimization-2612.07382.md`. Forty-two pages. Xue, Yang, Zhao and Chen.
- Method: DB-LSM maps a density field to a level-set field through a differentiable bridge with an embedded volume constraint. The threshold projection filter is generalized from the usual 0.5 cutoff to an arbitrary interface threshold, which the volume-constrained mapping needs. An adaptive scheduler switches between density-bridged exploration and level-set boundary refinement.
- Results: smooth geometries inside a range of iteration budgets without strict convergence. Examples are numerical, including a heterogeneous lattice connection. No part is printed. Code at `FRIEDparrot/DB-LSM`.
- Updated `concepts/inverse-design-am-parts.md` — a third route beside the two-family table, with the gradient-based hard-rule limit restated.
- **Judgement:** genuine but indirect. The stated motive is additive manufacturing: staircase edges and grey regions force post-processing and cause stress. The fit is design for AM, not a print process, and the paper is not FDM-specific. Test on a real part before relying on the smoothness claim. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-08] ingest | Modeling macrosegregation in dissimilar-metal welding and additive manufacturing

- Created `sources/arxiv-macrosegregation-dissimilar-metal-welding-2612.06976.md`. Eleven pages. Kanak and Gan, Arizona State University. ASME MSEC 2027 preprint.
- Method: a quasi-2D plan-view thermal-fluid model (PHOENIX) of a Cu–steel gas tungsten arc weld. Solves heat transfer, Marangoni flow and Fe species transport, with CALPHAD liquid fractions. Nine advection schemes are benchmarked first; WENO5-Z with flux-corrected transport keeps sharp and smooth fronts closest to the analytical answer.
- Results: mixing number rises from 8 to 125 as Marangoni stress goes 1% to 100%, and steel superheat falls from 2.1 to 0.9. A steady Fe-rich peninsula forms at 10% stress. Forward torch jumps are not required. The authors suggest oxygen and sulphur lowered the Marangoni stress in the measured weld.
- Updated `concepts/industrial-am-monitoring.md` — a multi-metal interface subsection and a backlink.
- **Judgement:** weak fit. Welding metallurgy and metal AM; no FDM transfer at all. Two items carry over: interface composition as a QA target for multi-metal parts, and the advection-scheme check as a general rule for thermal models. Record only for a hobby printer. [TENTATIVE — single source]
- Routing: wiki-only; no distribution.

## [2026-12-08] ingest | eval 2026-12-08 URL 9 — henmedia/layerling

- `sources/eval-2026-12-08-url-09-layerling.md` — **new**. Tier Context, harness NONE.
- **AGPL-3.0**, recorded plainly. Self-hostable browser 3D CAD for 3D printing: Docker image `ghcr.io/henmedia/layerling:latest` on port 3000.
- Features: STL mesh import, cell and layout webbing, printer profiles including Bambu Lab. Version v1.184.0, active 2026-12-03 per third-party trackers.
- Why Context: a CAD front end solves no software gap in a project pipeline. The one use is a hardware jig, such as a card-scanning rig for collectibles.
- Its distinguishing property: it runs locally with no account and no model upload. That is the reason to name it beside Tinkercad and the generative 3D tools.
- Routing: wiki-only; no distribution. Backlinks added to `concepts/novice-cad-workflows.md` and `concepts/ai-design-tools.md`.

## [2026-12-10] ingest | Multi-Wiki Batch Resource Evaluation — sand3d

- `sources/eval-2026-12-10-url-10-sand3d.md` — **new**. Tier Context, harness NONE.
- **Apache-2.0 library, CC BY 4.0 datasets.** LLM-native Python 3D CAD over Blender `bpy`, with more than 116k 3D-as-code objects.
- **Practical limits:** no Python 3.12 wheel (needs 3.13/`bpy` 5.2 or 3.11/`bpy` 4.5), vendor-only speed claims, and an STL metre-to-millimetre scaling trap.
- **Layerling re-evaluated 2026-12-10.** Licence reconfirmed as AGPL-3.0-only in CONTRIBUTING. Build numbers conflict (v1.184.0 vs v1.129.0); neither is verified.
- Routing: wiki-only. No brief.

## [2026-12-10] ingest | OpenWAAM — one framework for melt pool, part thermal history and robot motion

- `sources/arxiv-openwaam-open-source-framework-waam-2612.12145.md` — **new**. Chandrasekhar and Barati Farimani, Carnegie Mellon. arXiv 2612.12145v1, 38 pages. `read`.
- **MIT licence**, about 8,600 lines of Python, `github.com/BaratiLab/openwaam`. Couples a free-surface melt-pool solver, a part-scale thermal and inherent-strain model, and a robot planner with flexible-joint dynamics in one description of process, material, toolpath and time.
- **Error budget, not accuracy.** First-layer plate temperatures within 14 K at four thermocouples; arc current MAE 5.9 A on a held-out torch-height ramp, but fast height changes under-predicted by an order of magnitude. On 32-layer walls, fixture heat loss moved mean plate error by 57 K; replayed robot timing moved it by 2 K or less. Both from one thermocouple of uncertain position.
- **Fails on defects.** The indicators did not catch the two walls that radiography rejected for porosity. Distortion matched in magnitude only, after per-geometry calibration.
- **Judgement:** weak fit for FDM and weak fit for a hobby printer — GMAW wire arc on a robot cell. The transferable part is method: pre-registered inputs, a ranked error budget, and an analytic check before a coupled run. [TENTATIVE — one steel geometry, eight comparison studies]
- Updated `concepts/industrial-am-monitoring.md` — WAAM subsection with the error budget and the scope statement.
- Routing: wiki-only; no distribution.

## [2026-12-10] ingest | TaskPart — the downstream task decides the part split

- `sources/arxiv-taskpart-downstream-part-decomposition-2612.11164.md` — **new**. Meshy AI and CUHK-Shenzhen. arXiv 2612.11164v1, 26 pages. `read`.
- Split rules come from the task. An LLM plans named parts, an image model segments six views, TexFuse lifts the views to one surface segmentation, PartFill completes each part.
- **Headline.** Name accuracy .840 against .734 for CubePart and .643 for PartLLM; F@2% .785 against .677 for CubePart. Two blinded LLM judges prefer its parts in 26 of 35 comparisons against CubePart.
- **Print flow.** On 20 objects it put 68% of the cut line in concave creases against 14% for plane cuts, cut faces at 15% of surface against 52%, and reduced support volume 45% (38.6 against 70.5 cm³) at a 45° overhang and a 150 mm print. Output is per-piece STL plus a coloured 3MF.
- **Judgement:** genuine design-for-manufacture and print-preparation result. Not a process paper: no slicing, no wall-thickness check, no material, no load test on a joint. Three rules transfer without the model — seams in concave creases, a bed pose that minimises support, split before export. [TENTATIVE — no physical print validation]
- Updated `concepts/ai-design-tools.md` and `entities/tools/meshy.md`. A code release is not stated in the paper; tagged `[NEEDS VERIFICATION 2026-12-10]`.
- Routing: wiki-only; no distribution.

## [2026-12-10] ingest | Printed TPU bellows arm — airtight on a Bambu A1 with no sealing

- `sources/arxiv-bellows-task-space-control-2612.09247.md` — **new**. Mei, Yuan and Tan, Michigan State University. arXiv 2612.09247, 17 pages. `read`.
- **The fabrication line is the finding.** TPU 82A (Filaflex, Recreus) printed on a **Bambu Lab A1**. The bellows are airtight under both positive and negative pressure **without additional sealing**. PLA end plates. Three bellows per segment at 120°, radial offset 20 mm.
- **Measured per segment (50 g).** Length 87/110/34 mm at 0/200/−90 kPa, ratio 3.2. Bending 92.9°. Axial payload 49.8 N, ratio 101.
- **Control.** Extended piecewise-constant-curvature model with axial extensibility and pressure-dependent stiffness; configuration estimated from tip measurements and pressure feedback, with no internal shape sensor. LTV-MPC cuts open-loop tracking error by up to 29%. With more segments the nonlinear MPC exceeds the 20 ms period; the single-anchor LTV-MPC stays real-time, up to 47 times faster and up to 53% lower error.
- **Judgement:** partly relevant, and the relevant part is the hardware datapoint. A stock consumer printer and a stock 82A filament produced a pressure-tight bellows, which moves the airtight-TPU row out of "lab window" by hardware class. Print settings and the leak-test procedure are not in the main text `[OPEN QUESTION 2026-12-10]`.
- Updated `concepts/soft-robotics-fdm-diw.md` — Pass 36 table and commentary.
- Routing: wiki-only; no distribution.

## [2026-12-12] ingest | Intent-driven strength optimization of FDM parts (arXiv 2612.14877)

- `sources/arxiv-intent-driven-fdm-strength-optimization-2612.14877.md` — **new**. Chandra, Mahato and Sharma (NSUT Delhi; IIT Madras). arXiv 2612.14877v1, 9 pages. `read`.
- **Campaign.** 256 flat PLA/PETG/ABS beams, 100 × 40 × 10 mm, three-point bend over an 80 mm span (8:1, not ASTM D790's 16:1). Creality K1, 0.4 mm nozzle, Cura. Two prints per condition give 128 paired means; interpolation expands to 772 rows, 644 of them derived.
- **Model.** IntentNet, a 156,869-parameter Transformer. Record-level test split: DR R² 0.9952, MAE 0.0070, MAPE 1.69%, load MAE 14.66 N. Random Forest is close at 0.0077 and 1.83%; a 9,473-parameter MLP reaches 2.31%.
- **Inverse module.** 66 settings per material and layer height, 30 MC-Dropout passes, 10% load margin. Worked 50 kg PLA case returns 20% infill, 2 walls, Honeycomb at a predicted 58.0 kg. Estimated volume 13,398.94 against 14,164.89 mm³ for a three-wall comparator, a 5.41% cut.
- **Leakage, stated by the authors.** 110 of 116 test rows share an identical five-input configuration with a training row. The score describes the expanded table, not unseen physical parts. One geometry only.
- **Judgement:** strongest FDM fit in this batch. The method is a template, and the reported accuracy is on interpolated data. Use the trade-off findings now; do not quote 1.69% as generalisation.
- Updated `concepts/fdm-printing.md`, `concepts/inverse-design-am-parts.md`. New `concepts/fdm-part-strength-prediction.md`.
- Routing: wiki-only. Candidate for `briefs/` on print-cost and part-strength if the operator asks.

## [2026-12-12] ingest | Tilted-vat photopolymerization for high-density lattices (arXiv 2612.17221)

- `sources/arxiv-tilted-vat-photopolymerization-lattice-2612.17221.md` — **new**. Shan, Liu, Hua, Zhou, Wu, Li and Mao (Purdue). arXiv 2612.17221v1. `read`.
- **Process is resin, not FDM.** Vat photopolymerization with an 11° vat tilt for about 0.2 g of drainage, plus a wait before each exposure and a unit-cell redesign.
- **Numbers.** Lateral pores to 40 µm (2 pixels), vertical gaps 20–100 µm, relative density above 50%, 4 cm parts. The resin penetration depth is 85 µm, which predicts a 196 µm minimum gap; the process beats it by an order of magnitude.
- **Failure mode.** Dose accumulates inside confined pores. A 100 µm lattice at 50% density closes completely under standard settings.
- **Judgement:** honest no-transfer to FDM. No vat, no optical penetration depth, no drainage. Two generic ideas travel: look for accumulation, and redesign the cell to the process anisotropy.
- New `concepts/vat-photopolymerization-overcuring.md`. No link to `concepts/fdm-printing.md` — the process is different.
- Routing: wiki-only; no distribution.

## [2026-12-12] ingest | Rigid-panel animatronic mouth for animation (arXiv 2612.13795)

- `sources/arxiv-rigid-panel-animatronic-mouth-2612.13795.md` — **new**. Isabel Whelchel, Texas A&M capstone. arXiv 2612.13795v1, cs.RO. `read`.
- **Mechanism.** Rigid lip panels slide over a rubber band, driven by servos. The curve comes from panel travel, not material bending. Based on Will Cogley's open-source mouth; widened, with independent servos and a middle actuator.
- **Result.** Easy visemes aah, eee, oh. Hard: mm, ooh, vuh. Snarl and fear read well; smile and frown need individual cheek servos. No tongue.
- **Data gap.** No printer, material, settings or measurements. A single build, judged by the author on photographs.
- **Judgement:** design case, not process research. The transferable pattern is flexible guide plus rigid visible surface. Also a clean CAD-choice datapoint: Maya to Fusion 360 once the part had to move and print.
- Updated `concepts/printed-morphology-robots.md`, `concepts/novice-cad-workflows.md`.
- Routing: wiki-only; no distribution.

## [2026-12-12] eval | Multi-Wiki Batch Resource Evaluation, second batch — URL 10, 14

- Second pass over the same 20-item document. Both items grade Context; both serve the manual or parametric CAD lane.
- **URL 10 `Sandflow-ai/sand3d`** — Context. Apache-2.0 Python library over `bpy`, plus CC BY 4.0 datasets with 116k objects. Two traps: no Python 3.12 wheel, so use an isolated 3.13 `uv` environment; STL export is in metres, so scale by 1000 in the slicer. The token-efficiency figures are vendor-only.
- **URL 14 `henmedia/layerling`** — Context. AGPL-3.0-only local browser CAD for Gridfinity, hinges, threaded lids and clearance checks. A manual tool that is never vendored. It is the GUI counterpart to sand3d.
- Files created: `sources/eval-2026-12-12-r-url-10-sand3d.md`, `sources/eval-2026-12-12-r-url-14-layerling.md`. Backlinks added to the 2026-12-10 sand3d page and the 2026-12-08 layerling page.
- **Index** — 2026-12-12 second-batch rows.
- Routing: wiki-only; no distribution.

## [2026-12-22] ingest | arXiv batch — 3 3d-printing papers

- **VoxWeave (arXiv 2612.20533).** Hybrid voxel + Bézier representation with a rule-based conversion module makes a watertight mesh before rendering optimization. It is the only method with a 100% strict watertight rate on seven test objects (BE = NE = NV = SI = ΔCC = 0); the best baseline is ExMesh* at 85.71%. CD is 0.8269 × 10⁻³ against 0.9083 for ExMesh*, and training is 4.42 min against 12.26–104.17 min for mesh baselines. It reports 33,540–148,086 parameters against 6.6M–25.1M for FlexiCubes on the Myles set. Moderate-to-weak 3D-printing fit: a graphics method that targets the mesh-repair step, with one printed sample and no print settings.
- **Neural inverse design of acoustic reliefs (arXiv 2612.20825).** A ViT + FNO + ResNet ensemble trained on 50,000 reliefs predicts diffusion with R² 0.975. Backpropagation raises solver-validated diffusion of 200 held-out reliefs from 0.31 to 0.57 in about 2.5 min each on one GPU, against 5–6 h for the BEM solver loop. A 1 × 1 m panel (ddesign 0.435 against 0.111 flat) printed as nine ~34 × 34 cm PLA tiles on a Bambu Lab H2D. Weak 3D-printing fit: acoustics and ML paper; no print parameters.
- **Topology-optimized 3D-printed metasurfaces (arXiv 2612.30562).** Density-based COMSOL topology optimization of PETG and PETG-ESD (εr ≈ 12.80 − j2.80 and 2.56 − j0.04 at 10 GHz) gives a non-grounded microwave absorber. Printed on a dual-toolhead Prusa XL at 0.20 mm layers and 100% infill with 0.40 mm nozzles at 235/265 °C; measured absorption is about 90% or higher from 8.50 to 11.50 GHz. Strong FFF fit; microwave engineering application.
- Created `sources/arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.md`, `sources/arxiv-2612.20825-neural-inverse-design-of-acoustic-reliefs.md`, `sources/arxiv-2612.30562-topology-optimized-3d-printed-metasurfaces-for-b.md`, `concepts/watertight-mesh-reconstruction.md`, `concepts/printed-acoustic-diffusers.md`.
- Updated `concepts/ai-design-tools.md`, `concepts/inverse-design-am-parts.md`, `concepts/printed-photonics-background.md`, `entities/materials/petg.md`, `entities/printers/bambu-h2d.md`. Index and log appended.

## [2026-12-22] ingest | late arXiv paper — 1 3d-printing paper

- **Architecting water into silicon and silica (arXiv 2612.35275).** LPBF prints AlSi10Mg/AlSi40 trees on a TruPrint 1000 (36.5 J mm⁻³) or EOS M290 (35 J mm⁻³); dealloying in 1 M HCl, anodic etching and oxidation at 850 °C build a five-level (H0–H4) porous silicon/silica monolith. Water crosses 3 cm in 9 min against about 12 h for Vycor 7930; four-root rewiring cuts fill time 5.6×; Silica10Meso wets its interface about 80× faster than Vycor and reaches about 7× the ideal capillary-bundle limit; an 11.3 mm rod strains 0.26% in 206 s. Moderate 3d-printing fit: LPBF sets the topology and the paper gives two printers and energy densities, but it reports no print-quality data, has no FFF content, and is a materials and transport-physics result.
- Created `sources/arxiv-2612.35275-architecting-water-into-silicon-and-silica.md`, `concepts/hierarchical-vascular-silicon-silica.md`. Index and log appended.

## [2026-12-30] ingest | arXiv batch — 5 3d-printing papers

- **Iris texture inpainting and synthesis (arXiv 2612.36004).** Two lightweight CNNs for the design stage of PolyJet-printed ocular prostheses. Inpainting: Ours32|64 at 0.61M parameters gets LPIPS 0.117 and FID 100.1 against 0.120 and 118.4 for the 25.78M-parameter Partial Convolution baseline; Ours64|128 (1.86M) gets LPIPS 0.115 and FID 93.8. Displacement synthesis from colour: 0.470M parameters, SSIM 0.645, error about 55 µm per pixel (35 µm row-averaged) against a 767 µm median range, about 2–3 PolyJet voxels (42–18 µm). Data: 840 colour samples (384 UPOL, 429 OCT, 27 custom) and 429 colour–geometry pairs. Weak-to-moderate 3D-printing fit: PolyJet (not FFF) medical niche, printed examples shown with no printer model, resin or layer height.
- **3D-printed curved serpentine THz waveguides (arXiv 2612.39871).** Curvature sets the group-velocity dispersion of a parallel-plate waveguide. Finite-difference model: GVD sign change near 237 GHz at R = 0.1 mm; zero-GVD radius 0.1 mm at 240 GHz, 0.2 mm at 260 GHz, 0.35 mm at 280 GHz. Fabrication: SLA Asiga Freeform PRO2 (50 µm XY), 10 min UV cure, silver mirror deposition; two serpentines plus a straight reference. Measured: positive dispersion from 221 to 300 GHz at R = 0.1 mm, near-zero at 257 GHz at R = 0.35 mm. Strong fit for printed THz photonics; no FDM content, no bit-error-rate link test.
- **Shape-morphing mechanisms with freeform plates (arXiv 2612.42515).** Plate morphers: a 1-DOF planar linkage whose links are stacked freeform plates; the silhouette approximates complex 2D shapes. Inverse design with differential evolution; the VLM generates compatible targets from a text prompt. For mushroom/car/boot, four-bar Esil 3.42% (seam 0.762, 36 min), six-bar Watt II 1.78%, eight-bar 1.00% (seam 1.189, 87 min). Four prototypes in UV-curable resin (Lite SPSS600 printer) with Chicago screw pins; no layer height, tolerance or force data. Weak fit: CS mechanism-design paper, UV-resin validation only.
- **Rapid prediction of stiffness, strength and failure (arXiv 2612.43677).** Bar-element FEA plus static limit analysis for octet-truss lattices. Printed on a Bambu Lab P1S, 0.2 mm nozzle, 3DXTECH PETG, 0.1 mm layers, 0.22 mm line width, 15 mm/s, bed 80 °C, nozzle 255/265 °C; strut diameter 1.301 ± 0.027 mm; PETG modulus 1971.1 MPa (0°) and 1801.6 MPa (90°). E* largest error 11.8% at 5×5×5; calibrated 5×5×5 errors 6.0%, 12.6%, 5.9% against ANSYS 15.4%, 15.0%, 6.9%. Peak load exceeds first-strut failure by 23.5%–17.8% (2³–5³). Cost 2.662 s vs 1716.82 CPU-h (ANSYS 13.41 h on 128 cores); ratio 10^6.4–10^7.0. Strong FFF fit; stretch-dominated lattices only.
- **Residual-stress shielding in brittle fracture (arXiv 2612.43973).** Phase-field fracture with a prescribed eigenstrain and a diffuse virtual crack extension. Fixed-state comparison gives shielding index S (S < 0 shields, S ≈ 0 neutral, S > 0 anti-shields). Single-edge-cracked plate: flipping the eigenstrain sign reverses the load response. L-shaped panel weld state: peak reaction 16.178 kN (reference) vs 17.167 kN. Notched beam with ±2.5×10⁻³ mismatch: opposite S signs for contraction and expansion. Very weak 3D-printing fit: no AM specimen or print data; additive manufacturing appears once, in the introduction.
- Created `sources/arxiv-2612.36004-iris-texture-inpainting-and-synthesis-for-the-de.md`, `sources/arxiv-2612.39871-analog-dispersion-engineering-in-thz-links-using.md`, `sources/arxiv-2612.42515-shape-morphing-mechanisms-with-freeform-plates.md`, `sources/arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.md`, `sources/arxiv-2612.43973-residual-stress-shielding-in-brittle-fracture-a.md`, `concepts/residual-stress-shielding.md`.
- Updated `concepts/niche-fdm-applications.md`, `concepts/printed-photonics-background.md`, `concepts/shape-changing-fdm-interfaces.md`, `concepts/fdm-part-strength-prediction.md`. Index and log appended.
