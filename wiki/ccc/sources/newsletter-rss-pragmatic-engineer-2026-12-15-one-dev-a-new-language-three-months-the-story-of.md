---
title: "The Pragmatic Engineer — One dev, a new language, three months: the story of Exact (2026-12-15)"
type: source
related:
  - concepts/agent-first-language-design.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-15-one-dev-a-new-language-three-months-the-story-of.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | One dev, a new language, three months: the story of Exact |
| Author/Publisher | The Pragmatic Engineer (Gergely Orosz) |
| Type | Newsletter, RSS teaser (article continues past paywall) |
| Published | 2026-12-15T17:37Z |
| URL | https://newsletter.pragmaticengineer.com/p/exact-deepdive |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-15-one-dev-a-new-language-three-months-the-story-of.md` |
| Read status | read (capture ends at "Read more") |

## Narrative

The capture is a long RSS excerpt. It starts with the full introduction and sections 1-4, then ends at a "Read more" link. Later sections were not in the capture. `[Source: newsletter-rss-pragmatic-engineer-2026-12-15-one-dev-a-new-language-three-months-the-story-of.md]`

### The project

Charlie Cheever, cofounder and CEO of Expo (early Facebook engineer, Quora cofounder), built a new language called Contract and a framework called Exact with help from Expo colleagues. Exact claims native-equivalent performance on web, iOS, Android, Windows, Mac and Linux. Cheever also built a JavaScript engine that he says matches Meta's Hermes. The project is open source and built in the open. `[TENTATIVE]`

Chris Lattner told the author a year ago that optimizing a language for LLMs is wrong because reading code matters most. Cheever debunked the conventional view that a new language is dead on arrival because agents lack training data. His arguments and evidence: Exact links UI, application state, OS events and user actions at compile time, so the runtime skips tree diffing; Expo sat on React Native while Contract covers all layers; agents read compiler errors correctly, so Cheever made errors useful and first-class; and Kotlin took two years with a small team, while agents make a compiler and runtime feasible in months.

### Timeline and scale

- January 2026: weekend experiments; Exact's layout kernel built on JavaScript and React.
- About June 2026: after Fable arrived, Cheever dropped React and built Exact on Contract.
- September 2026: Exact 2, a Rust + Contract rewrite targeting SwiftUI and Jetpack Compose performance instead of React Native.
- November 2026: public release (pre-alpha, functional on web and iOS).
- December 2026: Exact 3 on GitHub, with a JavaScript engine to replace Hermes.

Exact was rewritten from scratch between September and November. The repository had 5,600 commits in November, about 180 per day, and 75% came from Cheever himself. Cheever says agents can do about 100x more changes within this setup than one engineer.

### Linked Literate Programming (LLP)

Cheever built LLP on Donald Knuth's literate programming. Exact is defined by roughly 2,000 cross-linked markdown files in six categories: research notes, RFCs, specs, explainers, plans and principles. Specs are the source from which the app is generated. LLPs link to code and to each other, so agents discover documentation as they go without loading all 2,000 files. Cheever prefers well-described issues and feature ideas to pull requests, which agents handle.

### The agent fleet

- **Machines:** 2 Mac Studios, 2 Mac Mini M5, 2 Mac Mini M4, 5 MacBooks, 2 Linux mini PCs, 3 remote Linux boxes in Germany on Hetzner, 3 Windows machines, plus iPhones and Android phones. All connect through Tailscale and SSH; a shared Dropbox file lists machines, strength scores and capabilities.
- **Harnesses and models:** Claude Code, OpenAI Codex, Google Antigravity CLI. Fable 5.2 or Opus 5.5 are the main orchestrators. GPT-Sol 6.2 writes code. Codex plus a second model review with two "pedantic reviewers" for foundational code. Cheever recently started using Neon models with Antigravity.
- **Workflow:** issues are markdown files in GitHub directories; agents move a file to the closed directory when done. Development runs in a multi-session terminal (Rex, formerly cmux and tmux). Cheever calls the setup "definitely suboptimal."

### Performance and design

Benchmarks measure scrolling smoothness: FPS, late frames/sec, worst frame time/ms. Cheever says Exact is faster than SwiftUI and nearly identical to UIKit on iOS, and comparable to Jetpack Compose on Android. With Contract, developers describe UI, application state, actions and basic business logic. Custom Rust or TypeScript can be linked. The capture ends before the build and runtime details finish.

## Snippets

> "“I don’t think that optimizing for the LLM is the right thing to do at all because the [most] important thing is reading the code. AI has made it way easier to crank out the code than it ever has been. And so what I care about [in new languages] is expressivity (...) and readability.”"
> [Source: newsletter-rss-pragmatic-engineer-2026-12-15-one-dev-a-new-language-three-months-the-story-of.md]

> "Today, Exact is defined by roughly 2,000 cross-linked markdown files organized in a few categories"
> [Source: newsletter-rss-pragmatic-engineer-2026-12-15-one-dev-a-new-language-three-months-the-story-of.md]

> "The Exact repo had 5,600 commits in November, circa 180 per day. Of those, 75% came from a single engineer, Charlie himself."
> [Source: newsletter-rss-pragmatic-engineer-2026-12-15-one-dev-a-new-language-three-months-the-story-of.md]

> "In all, Exact was rewritten from scratch between September and November."
> [Source: newsletter-rss-pragmatic-engineer-2026-12-15-one-dev-a-new-language-three-months-the-story-of.md]
