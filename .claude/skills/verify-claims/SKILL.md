---
name: verify-claims
description: "Audit a tailored cv_<slug>.tex against its match.md and the experience files: walk every factual claim to a coverage row and its verbatim quote, hold the CV on any orphan claim, and write the per-bullet verdicts into report.md. Use at the end of the build gate, or alone after a hand edit. Triggers: 'verify claims', 'claims audit', 'traceability check', 'audit this cv', 'check the bullets'."
---

# verify-claims

The claims audit proves that a tailored CV says only what the factual record
supports. It anchors to `match.md`. Its verdict goes into `report.md`, so
"verified" is a recorded state of the repo, not a chat message.

## The walk

For every factual claim in `cv_<slug>.tex` — role, employer, date, technology,
number:

1. Find the coverage row in `match.md` that supports the claim.
2. Follow the row to its verbatim quote in `src/me/experiences/*.md`.
3. Confirm the quote by exact text search.
4. Record the verdict per bullet: `verified` with its row and quote, or
   `orphan`.

## Orphans are a hard failure

An orphan claim is the same failure class as a page-count miss. The whole CV
stays held back until the claim is removed or substantiated. A partially
verified CV does not ship. Report the orphan with its file and line.

## The written record

Write the audit result into `src/me/applications/<slug>/report.md`:

- The build-gate verification line verbatim: magic bytes, page count,
  ToUnicode, size.
- The per-bullet verdicts: which claims were verified, which were dropped.

A gate that passed only in conversation has not passed.

## Must NOT do

- Do NOT accept a paraphrase as evidence. The quote must match exactly.
- Do NOT ship a CV with one orphan claim.
- Do NOT report the verdict only in chat. Write it into `report.md`.
- Do NOT edit the `.tex`, `match.md`, or the experience files to make a claim
  pass. Report the defect instead.
