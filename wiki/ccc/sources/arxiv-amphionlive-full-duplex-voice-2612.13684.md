---
title: "AmphionLive — an open full-duplex voice front end for coding harnesses"
type: source
related:
  - concepts/in-session-voice-harness.md
  - concepts/cross-process-plugin-agent-harness.md
  - concepts/voice-vs-keyboard-agent-input-robustness.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent |
| Authors | Jiaqi Li, Yutong Bian, Yanglin Zhang, Zihao Wang, Wancheng Niu, Luoyuan Zhang, Junjie Ma, Yingda Shen, Yuxiang Wang, Zhizheng Wu (Amphion Technology; CUHK-Shenzhen) |
| Type | arXiv preprint 2612.13684v1 [cs.CL] |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.13684-amphionlive-an-open-source-full-duplex-voice-int.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 42 |
| Read status | read |

## Narrative

### What it ships

The release has three parts:

- **EmiliaDuplex**: 55.8k generated hours of multilingual two-channel dialogue. It includes asynchronous delegation and interleaved speech and text. The authors call it the first public corpus for interaction models with asynchronous delegation.
- **AmphionLive-1.0**: 1.7B, 4B, and 9B Thinker–Talker front ends. The models adapt public text LLMs with rank-64 LoRA on an 80 ms clock.
- **AmphionLive harness**: in-session voice plugins for DeepSeek Harness, Pi, Claude Code, and Codex CLI.

### Architecture

A streaming audio encoder (frozen Nemotron 3.5, 0.6B) and a projector feed the Thinker. The Thinker emits PAD, text, or tool-call tokens. A decoupled 2.2B Dots TTS talker speaks the text stream. A yield decision head uses the Thinker hidden state and recent audio to accept or refuse interruption every 80 ms.

The 80 ms clock matters. One-second chunked systems quantise turn and barge-in decisions to one-second boundaries.

### Harness design

One shared orchestrator plus thin host adapters. Each host keeps its own model, tools, repository context, and permission prompts. Integration depth varies with each host's extension surface:

| Host | Integration | Behaviour |
|---|---|---|
| Pi, DeepSeek Harness | Native in-process extensions | Live captions, push-to-talk, draft insertion, immediate aborts, optional spoken approvals |
| Claude Code | Hybrid: external hooks plus a companion process | Footer status, composer drafts, turn interruption; approvals stay in the native UI |
| Codex CLI | Least native: tool server plus lifecycle hooks | Status appears in tool outputs; no draft editing or talk keys; redirects wait at tool boundaries |

For a new request during a running task, Pi and Codex CLI apply it directly. DeepSeek Harness routes it to a lightweight parallel session.

### Results

- FDB v1.0: 1.00 s reply, 4.2% early cut-in.
- FDB v1.5: 92.9% backchannel resume, 88.0% interruption success.
- The 9B model leads evaluated open full-duplex models on tool use.

### Limitations

- It still responds to 88.0% of side-talk and 80.0% of background-speech clips.
- Interruption stop latency is 0.99 s, behind several peers.
- Standalone τ-Voice is 23.4% versus 70.0% for a closed system.
- Delegation loses information at the handoff and at the spoken reply. Mishearing is worse in Chinese than English.

### CCC bearing

This is agent-tooling work, but only at the input surface. It does not change planning, tools, or context management. Its useful contribution is the host-adapter depth ladder: the same orchestrator feels first-class in Pi, acceptable in Claude Code, and weak in Codex CLI, because host extensibility sets the ceiling.

## Snippets

> "Each host retains its own coding model, tools, repository context, and permission prompts, while a shared orchestrator bridges spoken turns, immediate barge-in audio flushing, and asynchronous backend execution." [Source: arxiv-2612.13684-amphionlive-an-open-source-full-duplex-voice-int.pdf p.12]

> "Codex CLI (least native, cooperative): without direct UI or prompt hooks, voice operates through a tool server and lifecycle hooks" [Source: same, p.14]
