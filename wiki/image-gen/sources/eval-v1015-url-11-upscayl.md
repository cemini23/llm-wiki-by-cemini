---
title: "Upscayl — desktop AI image upscaler (Context, AGPL-3.0)"
type: source
related:
  - concepts/frozen-dit-video-super-resolution.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | upscayl/upscayl |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki Repo and Prompt Evaluation v10.15 |
| URL | https://github.com/upscayl/upscayl |
| License | AGPL-3.0 |
| Stars / commits / issues | 54k stars (53,093 on 23 Nov 2026; 2.9k forks); active commits on main (20 Nov 2026 or later); latest tagged release v2.15.0 from Dec 2024; 54 open issues, 3 open PRs |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

A cross-platform desktop AI image upscaler. The stack is TypeScript + Electron + a static-exported Next.js front end wrapping prebuilt C++ NCNN / Real-ESRGAN binaries (`upscayl-ncnn`) over Vulkan. The app needs a Vulkan GPU; Apple Silicon works through Metal translation.

The tool runs image processing locally and uploads no images. A third-party audit (mrtechking.com, 27 Sep 2026, commit `a00d55f`) found three problems. First, `posthog.init` and the `app_launched` and `model_selected` telemetry events run outside the "Help Improve Upscayl" toggle check, so the opt-out did not stop them in that commit. Second, the repository has 15 committed binary blobs and 182 npm `package-lock.json` advisories (6 critical, 99 high; the Next.js server CVEs are not exploitable in a static export). Third, the latest tagged release is stale (v2.15.0, Dec 2024).

The evaluation grades the item Context. The harness verdict is NONE.

**Two disqualifiers for vendor-in.** The AGPL-3.0 licence blocks any integration into the permissive-only product codebases. The reported non-functional telemetry opt-out violates the strict local-first privacy gate. Do not vendor this tool. If local upscaling is needed, use a BSD-3-Clause Real-ESRGAN CLI instead.

The PostHog opt-out defect is reported for commit `a00d55f` only. Whether main has fixed it is unresolved `[NEEDS VERIFICATION 2026-12-06]`. Manual, ad-hoc use on low-resolution scans is the only remaining scope, and the licence still forbids product use.

For the adjacent research direction, see the video super-resolution concept `@concepts/frozen-dit-video-super-resolution.md`.
