---
title: "Do Video-LLMs Write Good Lecture Summaries? Measuring What They Keep of Speech and Screen (arXiv 2612.40574)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Do Video-LLMs Write Good Lecture Summaries? Measuring What They Keep of Speech and Screen |
| Authors | Hyeonwoo Jung, Hyunwook Yoon, Sanghee Park, Jinbae Im, Geewook Kim |
| Affiliation | NAVER CLOUD AI |
| Type | Preprint, arXiv:2612.40574v1 [cs.CL], 24 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/seo/arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf` |
| URL | https://arxiv.org/abs/2612.40574 |
| Pages | 29 |
| Read status | read (abstract, evaluation, main results, conclusion, limitations) |

## Narrative

AVLECSUMM is a benchmark that measures what a lecture summary keeps of speech and screen. It has **1,038 questions** on **395** English and Korean lectures. Each question is answered from a model's summary alone and is labeled by the evidence it needs (speech, screen, both, or either) and by importance (key point or detail). Five open-weight models write the summaries: two omni models that read audio and frames, and three vision-only models. The summaries are notes with screenshots or text with a few frames.

**Key results:**
- **Single-pass summaries lose speech.** With the video, omni models answer **72.4%** of questions whose answer was only said. From single-pass summaries they answer only **34.1%**, the same as cutting the transcript evenly to the same length. [Source: arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf p.1]
- **Planned notes keep more.** At equal length, models keep more when they first divide the lecture into parts and take notes on each part. [Source: arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf p.6]
- **Frames help.** A few added frames improve every summary, mainly on questions about charts and diagrams. With Qwen3-Omni, 1,000 words plus 12 frames come close to 3,000 words without frames (85% vs 83% of video accuracy). [Source: arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf p.10]
- **Human check.** A small study with ten participants and five Korean lectures rates short bullet summaries with frames as more helpful (3.9 vs lower for long text); short bullets with frames gave 66.7% correct answers. [Source: arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf p.10]

**SEO relevance — weak fit for seo-wiki.** This is a video-LLM summarization and benchmark paper (cs.CL). It touches search only indirectly: summaries are used to index video for retrieval. It has no SERP, ranking, citation, or local-SEO surface. Filed in `seo/` by inbox routing only.

**Limits.** Readers are models, lectures are English and Korean, and the human study is small (10 participants, 5 lectures). Two participants were authors. `[TENTATIVE]`.

## Snippets

> "With the video available, omni models answer 72.4% of the questions about what was only said, but only 34.1% from summaries written in a single pass, which is no better than cutting the transcript evenly to the same length." [Source: arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf p.1]

> "a few frames beside the text keep what words cannot." [Source: arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf p.10]

> "How to keep more of a lecture in the same space remains an open problem." [Source: arxiv-2612.40574-do-video-llms-write-good-lecture-summaries-measu.pdf p.10]
