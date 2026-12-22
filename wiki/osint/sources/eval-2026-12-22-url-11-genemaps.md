---
title: "eval 2026-12-22 URL 11 — genemaps.net (UNVERIFIED_RETRIEVAL, G25 genetic-distance heatmap)"
type: source
related:
  - concepts/computational-genealogy-archival-automation.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | genemaps.net/ — Global25 (G25) genetic-distance heatmap tool |
| Source type | URL — web tool. URL 11 is one section inside the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22) |
| URL | https://genemaps.net/ |
| Licence | NOT FOUND (dataset and vector map tile licenses unverified) |
| Stars / commits / issues | N/A / N/A / N/A |
| Tier | **UNVERIFIED_RETRIEVAL** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

`genemaps.net` exists. Live Cloudflare DNS records confirm it (`sage.ns.cloudflare.com`, `tess.ns.cloudflare.com`, AS1333549). It is a Global25 (G25) genetic-distance heatmap tool. It turns G25 coordinates into proximity heatmaps against thousands of reference populations, rendered as a vector map.

The identity check used an author Reddit post (r/MagyarDNS, u/Karabars, 3 months prior), BGP DNS records, a Eupedia forum thread, and a cross-post in r/Battlefield48. The evaluation rejected unrelated entities: the altium.net geneMAP PCR kit, mygeneticmaps.com, scidev.net, aisel.aisnet.org and geniemap.net.

The poster describes the site as "free, ad-free, computed entirely in your browser". A Eupedia forum comment conflicts: "shameless baiting for a quick $". The evaluation did NOT retrieve the primary site HTML, Terms of Service, dataset provenance or licensing, pricing tiers, or API/export formats. A commenter notes that some averages (for example Szekely) are simulated.

**Verdict.** UNVERIFIED_RETRIEVAL (fails Gate #5); HARNESS NONE; WIKI_ONLY_NO_BRIEF. The retry action is `RETRY_LOCAL_PREFETCH`: run `curl -I -L https://genemaps.net/`. It has zero overlap with Italian civil-record genealogy for Projects/atto (no Stato Civile, Antenati IIIF, GEDCOM, HTR or vault overlap). It carries minor private family-tree DNA curiosity only. The vector heatmap rendering UX for Projects/Atlas101 is unverified. FlavorOrigins strictly bans ODbL, CC BY-SA and GPL data if map concepts are ever borrowed.

**Cross-wiki routing.** OSINT wiki (primary: DNA/G25 admixture cartography, distinct from K153/K154 civil records). Private Desktop/family-tree curiosity only.

**Limits and open items.**

- `[NEEDS VERIFICATION 2026-12-22]` Full HTML/JS inspection, pricing and paywall status (resolve the Reddit vs Eupedia conflict), map tile and reference dataset licenses, and the client-side privacy claim.
- Do not upload private family DNA or G25 coordinates without confirmed client-side computation and privacy terms.
- Do not conflate simulated G25 averages with archival records.

## Snippets

> genemaps.net is a Cloudflare-hosted (sage.ns.cloudflare.com, tess.ns.cloudflare.com, AS1333549) Global25 (G25) genetic-distance heatmap tool that turns G25 coordinates into proximity heatmaps against thousands of reference populations rendered as a vector map [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 11]

> described by its poster as "free, ad-free, computed entirely in your browser"48 — note conflicting Eupedia forum remark ("shameless baiting for a quick $"50) [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 11]

> Primary site HTML, Terms of Service, dataset provenance/licensing (including commenter note that some averages such as Szekely are simulated48), pricing tiers, and API/export formats were NOT retrieved directly. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 11]

> Do not upload private family DNA/G25 coordinates without verifying client-side computation and privacy terms; do not conflate simulated G25 averages with archival records. [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, URL 11]
