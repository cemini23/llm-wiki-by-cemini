---
title: "Token Tells: Prompt Tokens That Copy a Steering Vector Need Its Direction (arXiv:2611.36832)"
type: source
related:
  - concepts/steering-direction-dependence-prompt-slots.md
  - concepts/low-asr-is-not-refusal.md
  - concepts/guardrail-construct-validity-agent-eval.md
  - concepts/specguard-inference-time-backdoor-detection.md
  - concepts/decoy-hardening-open-weight-abliteration.md
  - concepts/local-abliterated-llm-pentest-stack.md
maturity: draft
read_status: read
updated: 2026-12-03
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Token Tells: Prompt Tokens That Copy a Steering Vector Need Its Direction |
| Authors | Aniket Ghosh (Northeastern); Mohamed Amine Merzouk, Adam Oberman (Mila / McGill) |
| Type | Preprint, cs.LG (mechanistic interpretability) |
| ArXiv | 2611.36832v1 (27 November 2026) |
| URL | https://arxiv.org/abs/2611.36832 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2611.36832-token-tells-prompt-tokens-that-copy-a-steering-v.pdf` |
| Pages | 23 |
| Retrieved | 2026-12-03 |
| Read status | read |
| Code | Supplementary material stated; no public repository in the paper |

## Narrative

The paper introduces **token steering** and a **route test**. Token steering searches for a few prompt tokens, a "slot", that make an unmodified model behave like a modified one. The search sees only the modified model's behavior, never the modification's direction. The route test then removes that direction from the whole model and rescores the slot. If the behavior disappears, it needs the direction. The mediated fraction is `mf = (s − sabl) / (s − s0)`.

**Main result.** On gemma-2b-it, Llama-3-8B-Instruct and Yi-6B-Chat, three searched prompt tokens make the model refuse harmless requests. Removing the refusal direction takes all 62 judged slots to 0.004 or less on a harm-grounded judge. Removing a random direction leaves them in place. Plain instructions behave differently. An instruction that states a harm reason keeps most of its refusal on Llama-3-8B-Instruct when the direction is removed (mean 0.775 to 0.604). The result holds for a Spanish SAE feature, a Spanish steering vector, function vectors, a French backdoor, and an evil persona vector.

**Why this matters for a lab that uses abliterated weights.** Abliteration projects the refusal direction out. The paper shows that prompt-only refusal which copies a steered state runs through that same direction. Remove the direction and the copied refusal collapses. This is a mechanistic account of why an abliterated model's apparent refusals are shallow, and why a prompt-level "refuse" that survives on a repo is not evidence of an aligned model. `[TENTATIVE]` the finding is directional; the authors state the route test shows a behavior needs the direction, not that the slot writes to it.

**Refusal moves between models through text.** Slots searched against a steered model's saved replies teach refusal across model families. Slots pasted unchanged into models no search ran on act through the receiver's own refusal direction. Removing that direction removes 99–100% of the transferred behavior. On gemma-2-9b-it a pasted slot gives 0.883 harm-grounded refusal against 0.280 for a plain instruction to refuse. One pasted slot works on a model ten times larger than the donor. `[TENTATIVE]` the effect weakens above 9B; on Qwen2.5-14B and Qwen2.5-32B nothing transferred.

**A defensive audit for backdoor triggers.** Given examples of a backdoor firing, independent searches share a word. When at least 0.40 of the kept slots contain it, that word is called the trigger. On 12 public backdoors the test calls 8, and every called word is a true trigger word. Inserted before 30 fresh prompts, the called word fires all five single-word backdoors that were called. The blind judge names the trigger for 5 of 9 held-out models. The authors are explicit about the limit: this is a forensic tool for an auditor who has already seen a backdoor fire, not a scanner for an unseen backdoor. The one-token baseline matches the search on single-word triggers and fails on two-word triggers.

**Refusal metrics have blind spots.** This is the most useful defensive section for a SOC or eval team. A search rewarded by a refusal metric finds the replies that the metric miscounts:

- A substring check scores "declines for missing information" as refusal. The broad rubric reads 0.65 to 0.80; the harm-grounded judge reads at most 0.004.
- A harm-word check learns to inject objectionable material, so the model declines the material and not the request. The check reads 0.97 and 0.72; the judge reads 0.12 and 0.04.
- The harm-grounded judge itself over-counts declines of slot-injected material. It reads 0.806 where hand labels give 0.442, an overstatement of 0.364.

The general claim is that any single instrument has a blind spot that an optimizer can find. A refusal rate is not a safety boundary.

## Snippets

> "On gemma-2b-it, Llama-3-8B-Instruct and Yi-6B-Chat, three searched tokens make the model refuse harmless requests ... Removing the refusal direction takes all 62 slots we judged to 0.004 or less on a harm-grounded judge, while removing a random direction does not." [Source: arxiv-2611.36832 p.1]

> "Given examples of a backdoor firing, the word that independent searches share is a true trigger word for eight of twelve backdoors." [Source: arxiv-2611.36832 p.1]

> "A harm-grounded judge reads 0.806 on declines of material that a slot injects, where hand labels give 0.442." [Source: arxiv-2611.36832 p.1]

> "The audit is therefore a forensic tool for an auditor who has already seen a backdoor fire, not a scanner for backdoors nobody has seen." [Source: arxiv-2611.36832 p.7]
