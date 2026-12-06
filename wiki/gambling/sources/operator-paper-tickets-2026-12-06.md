---
title: "Paper tickets 2026-12-06 — Apple Numbers file (contents not extractable)"
type: source
related:
  - entities/tools/ceminiparlays.md
  - entities/tools/ceminidfs.md
updated: 2026-12-06
read_status: unread-stub
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|--------|
| Title | paper_tickets_2026-12-06.numbers |
| Author | Operator working file, no named author |
| Type | Apple Numbers spreadsheet, binary, not read |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/paper_tickets_2026-12-06.numbers` |
| Retrieved | 2026-12-06 (file timestamp 2026-12-05 18:31) |
| Size | 149,049 bytes |
| Slate date | 2026-12-06 (from the filename) |
| Read status | unread-stub (unreadable binary format) |

## Narrative

### What it is

An Apple Numbers spreadsheet named for the 2026-12-06 slate. The format is a zip of IWA binary parts. It is not a .docx and it does not open with python-docx.

### What the archive holds

The zip has 43 entries. The readable parts are `Metadata/Properties.plist`, `Metadata/DocumentIdentifier`, `BuildVersionHistory.plist` and three JPEG previews. The table data sits in `Index/*.iwa` files, which are snappy-compressed protobuf. No `Index/*.xml` is present.

A `preview.jpg` exists (720 by 552 pixels, 50,246 bytes). It renders a wide spreadsheet grid that looks like a ticket ledger. The cell values are not legible at this resolution. The preview shows a table exists. It does not show usable field values.

The `numbers-parser` Python module is not installed on the laptop, so the IWA parts were not decoded.

### What this page does and does not record

This page records the file name, size and date. It does not record ticket data. No ticket count, stake, price, leg or result is stated, because none is readable. Do not infer ticket contents from the filename.

### Reuse value

None until the file is exported. The name suggests a paper-ticket ledger for the Week 13 slate. The content and the owning desk are unconfirmed.

[OPEN QUESTION 2026-12-06] The operator should export this sheet to CSV (Numbers: File > Export To > CSV) and drop the CSV in the gambling inbox. Then this page can carry the ticket rows and route to CeminiParlays or CeminiDFS.

Routing: wiki-only. No stack is named until the contents are known.
