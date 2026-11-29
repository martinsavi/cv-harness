---
name: verify-claims
description: "Audit a tailored CV: map every factual claim to the record entry that supports it, flag any claim without one, and write the result to report.md. Triggers: 'verify claims', 'audit this cv', 'check the bullets'."
---

# verify-claims

Reads `cv_<slug>.tex` and `me/experiences/*.md`. Writes `me/applications/<slug>/report.md`.

For every claim (role, employer, date, tool, number, outcome):

1. Find the entry and line in `me/experiences/` that states it.
2. Check the CV doesn't say more than the entry (bigger number, stronger verb, "I" for team
   work, "no review" when the record says "minimal review").
3. Record a table row: `CV claim | entry ID | verdict` (`ok`, `overstated`, `no source`).

Any `overstated` or `no source` row blocks the CV: fix the `.tex` (or interview the user), then
re-run. Never edit the record to make a claim pass.

Done when every row is `ok` and the table is in `report.md`.
