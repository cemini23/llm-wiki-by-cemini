---
title: "Enterprise context layer — ontology, ranking, and agents over business data"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-18-the-battle-for-the-context-layer-why-databricks.md
  - sources/newsletter-rss-latent-space-2026-12-18-dark-factories-are-total-bullshit-atlassian-ceo.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: what is the enterprise context layer, why is it contested, and how
do agents decide what business knowledge reaches the task?

Sources: Latent Space articles on Databricks Unity Ontology and the Atlassian CEO episode
(2026-12-18).

## Narrative

Databricks open-sourced Unity Ontology (formerly Genie Ontology), which it calls "an open,
governed context layer that every business can own." The initial implementation sits on a
branch in Unity Catalog OSS. The package includes Ontology Manager, the Unity Ontology MCP and
APIs, with import and export planned for RDF, OWL, OKF and Apache Ossie. Databricks raised $4B
at a $236B valuation after passing an $8B revenue run-rate, up more than 70% year over year, and
says the funds advance Genie and Unity Ontology. `[TENTATIVE]`

Unity Ontology is closer to a self-updating knowledge base than to Palantir's "digital twin." It
ranks pieces of knowledge with OntoRank, which uses how much information is referenced and
used, plus organizational context such as hierarchy. Teams can also curate domains and pages
by hand. Any agent can connect through MCP; the rename from Genie Ontology reflects that it
powers agents from any vendor. Genie product lead Ken Wong argues other agents reason worse
about enterprise data because they miss the translation from user language to packaged data,
and because authorization and policies differ across systems.

Atlassian's equivalent is Teamwork Graph, which has over 250 billion objects and connections;
one customer passed 100 million. CEO Mike Cannon-Brookes frames the hard problem as deciding
what to leave out of an agent's context: a Jira issue can link to pull requests in GitHub,
GitLab or Bitbucket, while the explaining decision sits in a separate document.

The shared claim is that as frontier models become interchangeable, the context layer becomes
the differentiator alongside the harness. Competitors named are Snowflake, Palantir, Microsoft
and NVIDIA; only NVIDIA has also open-sourced its product.
