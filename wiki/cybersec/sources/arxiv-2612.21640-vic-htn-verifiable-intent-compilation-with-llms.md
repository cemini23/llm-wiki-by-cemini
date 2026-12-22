---
title: "VIC-HTN: Verifiable Intent Compilation with LLMs as Untrusted Parsers (arXiv 2612.21640)"
type: source
related:
  - concepts/intent-contract-planner-tool-separation.md
  - concepts/nomos-compiled-policy-enforcement.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.21640-vic-htn-verifiable-intent-compilation-with-llms.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | VIC-HTN: Verifiable Intent Compilation with LLMs as Untrusted Parsers |
| Authors | Hong Kang, Eric Wang, Oguzhan Baser, Nico Vergauwen, Sam Kazemian, Elahe Sadeghi, Weixu Zhang, Yankai Chen, Xiuying Chen, Xue Liu |
| Affiliation | McGill University; Theseus AI Labs; UT Austin; Mila; MBZUAI |
| Type | AAAI 2027 preprint, arXiv 2612.21640v1 [cs.AI] |
| arXiv | 2612.21640v1, 14 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.21640-vic-htn-verifiable-intent-compilation-with-llms.pdf` |
| URL | https://arxiv.org/abs/2612.21640 |
| Pages | 11 |
| Read status | read |

## Narrative

VIC-HTN treats the LLM as an untrusted parser. The model emits only a typed intent over a closed action vocabulary: action, protocol, token pair and human-scale amount. A deterministic envelope then completes missing fields, plans hierarchically, looks up execution-critical parameters in a trusted registry and pinned chain state, checks constraints, and either executes, asks for clarification, or refuses. No parser token reaches a contract address, base-unit amount or function selector, apart from two narrow exceptions. `[Source: arxiv-2612.21640 p.1, p.2]`

The domain is decentralized finance. The authors also release Rivet, a benchmark of 4,300 episodes grounded in real Ethereum mainnet transactions, including 300 mined multi-step composites. An episode enters only if its ground-truth calldata re-executes on an archive fork pinned one block earlier. `[Source: arxiv-2612.21640 p.1, p.2]`

### Results

| Result | Number |
|--------|--------|
| Transaction-argument correctness vs strongest LLM-only baseline | +9.6 to +35.1 percentage points; mean +21.6 pp |
| Model spread after VIC-HTN | 12.3 pp across nine parsers, 4B-effective to 284B |
| Deterministic completion alone | 27.4–28.0 pp overall; 56.4–63.5 pp on multi-step composites |
| Paired safety test | 0 of 396 infeasible requests executed; 0 of 396 feasible controls refused at planning |
| Strongest standalone baseline | DeepSeek-V4-Flash CoT 84.6%, above only the weakest VIC-HTN parser (Gemma4-E4B 83.5%) |

`[Source: arxiv-2612.21640 p.1, p.2, p.6]`

Executability is measured against replay-verified calls. For Qwen3.6-27B, 46.2% of episodes emit byte-identical calldata, 94.1% with benign differences or verified semantic equivalence, and 96.9% when calls that execute with a different outcome are included. `[Source: arxiv-2612.21640 p.7]`

### Why it matters for this wiki

This is a concrete instance of @concepts/intent-contract-planner-tool-separation.md and @concepts/nomos-compiled-policy-enforcement.md: the model proposes a semantic intent, and deterministic code holds the authority to ground and execute it. The result says the symbolic envelope, not parser scale, carries most of the accuracy and safety gain. A lab may test the same split before trusting any agent that submits irreversible actions.

### Limits

- DeFi only; replay on a pinned Ethereum fork. `[TENTATIVE]`
- Rivet is constructed from real mainnet calls and mined composites.
- The two narrow parser-to-selector exceptions are not audited here.
- Author-run evaluation; no independent replication.

## Snippets

> "we introduce VIC-HTN (Verifiable Intent Compilation via Hierarchical Task Networks), a neuro-symbolic compiler that restricts the LLM to an untrusted parser emitting only a typed intent." [Source: arxiv-2612.21640 p.1]

> "VIC-HTN executes 0 of 396 infeasible requests and refuses none of the 396 feasible controls at planning." [Source: arxiv-2612.21640 p.1]

> "Deterministic completion fills in or asks for unstated values, and its effect alone outweighs the 12.3-point accuracy spread across model sizes." [Source: arxiv-2612.21640 p.1]
