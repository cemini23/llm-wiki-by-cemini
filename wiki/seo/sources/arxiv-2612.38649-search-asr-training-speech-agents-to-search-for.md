---
title: "Search-ASR: Training Speech Agents to Search for Entity-Aware Speech Recognition (arXiv 2612.38649)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.38649-search-asr-training-speech-agents-to-search-for.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Search-ASR: Training Speech Agents to Search for Entity-Aware Speech Recognition |
| Authors | Yuezhang Peng, Hao-Xiang Xu, Yuxin Liu, Yunchong Xiao, Jiajun He, Wupeng Wang, Peixin Chen, Zhifu Gao, Xie Chen, Xiangang Li |
| Affiliation | Alibaba Token Hub, Alibaba Group; University of Science and Technology of China; Shanghai Jiao Tong University |
| Type | Conference paper (ICLR 2027), arXiv:2612.38649v1 [cs.CL], 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.38649-search-asr-training-speech-agents-to-search-for.pdf` |
| URL | https://arxiv.org/abs/2612.38649 |
| Pages | 33 |
| Read status | read (abstract, introduction, results, discussion) |

## Narrative

Search-ASR is an automatic speech recognition (ASR) agent that calls a web search engine when the audio contains an emerging or long-tail entity. The agent uses acoustic cues and utterance context to form a query, retrieves candidate names and semantic evidence, and combines that evidence with the audio to write the transcript. The authors post-train Qwen3-Omni with supervised fine-tuning and reinforcement learning. A multi-agent data synthesis pipeline adds failure-trajectory tasks. Training also teaches the agent to search less and to avoid rewriting text that the audio supports.

**Key results:**
- **Error reduction vs. initialization model.** Against Qwen3-Omni, English WER falls from **4.58% to 2.15%** and Chinese CER falls from **4.91% to 3.66%**; the abstract reports **−53.1%** and **−25.5%**. Entity recall improves in both languages. [Source: arxiv-2612.38649-search-asr-training-speech-agents-to-search-for.pdf p.1, p.7]
- **Second-stage training.** It reduces web-search rates by **31.6% to 54.3%** and generated token counts by **5.2% to 16.2%.**
- **When search helps.** Of searched utterances, **23.63%** get a higher Judge score than direct ASR, **6.35%** get a lower score, and **70.02%** are unchanged. [Source: arxiv-2612.38649-search-asr-training-speech-agents-to-search-for.pdf p.9]
- **Evidence coverage.** Retrieved evidence contains the target entity in **66.30%** of searched utterances; within this subset, final entity correctness reaches **97.03%**. Of 102 incorrect cases, **91.18%** lack the target entity in the retrieved evidence. [Source: arxiv-2612.38649-search-asr-training-speech-agents-to-search-for.pdf p.9]

**SEO relevance — weak fit for seo-wiki.** This is a speech-recognition and agent-training paper (cs.CL). Web search is a tool inside an ASR pipeline. It has no SEO, GEO, or content-marketing surface. Filed in `seo/` only because the inbox routed it there.

**Limits.** Results are author-reported on entity-focused English and Chinese ASR benchmarks. Search can introduce unsupported rewrites; the paper reports this failure mode and trains against it. `[TENTATIVE]`.

## Snippets

> "Compared with its initialization model, Qwen3-Omni, Search-ASR reduces English word error rate and Chinese character error rate by 53.1% and 25.5%, while improving entity recall in both languages." [Source: arxiv-2612.38649-search-asr-training-speech-agents-to-search-for.pdf p.1]

> "retrieved evidence contains the target entity in 66.30% of searched utterances; within this subset, final entity correctness reaches 97.03%." [Source: arxiv-2612.38649-search-asr-training-speech-agents-to-search-for.pdf p.9]
