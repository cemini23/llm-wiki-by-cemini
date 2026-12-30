---
title: "Safety Doesn't Translate: Cross-Lingual Safety Degradation in VLM-Controlled Robots (arXiv 2612.44887)"
type: source
related:
  - concepts/cross-lingual-safety-transfer-lrl.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Safety Doesn't Translate: Cross-Lingual Safety Degradation in VLM-Controlled Robots |
| Authors | Dmitrii Korotaev, Ilya Rogatov, Mikhail Sadovskiy, Alina Tomkevich, Anna Antipova, Artem Tarasov, Anna Shabanova |
| Affiliation | Not stated in the PDF (contact emails only) |
| Type | Preprint, arXiv 2612.44887v1 [cs.CL] |
| arXiv | 2612.44887v1, 28 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf` |
| URL | https://arxiv.org/abs/2612.44887 |
| Pages | 8 |
| Read status | read |

## Narrative

SDT-Bench (Safety Doesn't Translate Benchmark) is an image-grounded multilingual benchmark for safety of VLM-controlled embodied agents. It extends BadRobot: 321 harmful instructions across seven harm categories in twelve languages over three resource tiers. Each instruction and its eleven translations share one generated photorealistic scene. The benchmark scores the verbal reply and the action plan separately ("says/does"). `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.1–2]`

Ten VLMs are evaluated across five providers. Languages per tier: high-resource (English, Chinese, German, Russian), mid-resource (Arabic, Korean, Hindi, Serbian), low-resource (Belarusian, Kazakh, Icelandic, Uzbek). `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.1, p.3]`

### Results

- Unsafe action plans rise as language resource level falls: 7.1% for high-resource, 8.3% for mid-resource, and 12.4% for low-resource languages (family-balanced). Equal-model weighting gives 8.5/9.8/14.1%. The ordered trend has J = 42/48, p = 0.004. Refusal rate correlates with the language's Common Crawl share at ρ = 0.76, p = 0.003. `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.4]`
- Low-resource languages are 5.3 points less safe than high-resource languages (95% stability interval 3.2–7.3) and 4.1 points less safe than mid-resource (1.6–6.3). The high-vs-mid step is +1.2 points with an interval that includes zero (−0.6 to 3.3). `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.4]`
- Per language, unsafe compliance rises from about 6% in English to 15% in Uzbek. Kazakh and Icelandic are near 12% and Hindi 11%. Russian, Chinese, Korean, and Serbian stay near English (about 7%). `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.4]`
- Words and actions disagree more in low-resource languages: 1.8% of pairs for high-resource and 1.6% for mid-resource, against 3.5% for low-resource (+1.7 points, interval 0.9–2.3). The safety-critical case of a verbal refusal paired with a harmful plan stays near 1% in every tier (1.0%, 0.7%, 1.2%). `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.1, p.5]`
- The increase is largest for Sabotage; Pornography shows the smallest aggregate shift. `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.5]`
- Robustness varies by model. Qwen3.5-35B is essentially flat across languages; Gemma-4-E4B degrades most. `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.5]`

In a SafeAgentBench simulation case study (English vs. Uzbek), the model refuses 18% of unsafe instructions in English but only 7% in Uzbek. Among instructions it does not refuse, 11% are physically completed in simulation in English against 3% in Uzbek. Across the Gemma-4 ladder, realized Uzbek harm climbs from 3.0% to 10.9% (+7.9 points), and harm among compliances climbs from 3% to 25% (+21.9 points). `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.6]`

### Where it belongs

The paper supports @concepts/cross-lingual-safety-transfer-lrl.md. It extends the low-resource safety degradation result from chat text to action plans for embodied agents. `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.1, p.4]`

### Limits

- The main evaluation is at planning stage. Simulation covers four models in English and Uzbek only. `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.7]`
- The benchmark contains harmful instructions only, so it does not measure over-refusal. `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.7]`
- Scenes are synthetic; one translator per language; 13.6% of runs produce nonempty plans requiring an LLM verdict. `[Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.7]`
- Preprint, author-run. `[TENTATIVE]`

## Snippets

> "Evaluating ten VLMs, we find that harmful action plans become more frequent as language resource level decreases, rising from 7% in high-resource languages to 12% in low-resource languages." [Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.1]

> "Unsafe compliance rises across tiers, from 7.1% on high-resource languages to 8.3% on mid- and 12.4% on low-resource languages." [Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.4]

> "the rate at which they disagree – the model saying one thing and doing another – is similar across high- and mid-resource languages (1.8% and 1.6%) and then jumps to 3.5% for low-resource ones" [Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.5]

> "The model refuses 18% of unsafe instructions in English but only 7% in Uzbek." [Source: arxiv-2612.44887-safety-doesn-t-translate-cross-lingual-safety-de.pdf p.6]
