---
name: new-application
description: "Run the full application pipeline on one posting: intake, research, match, draft, build gate, report. Resumes at the first missing or stale artifact and stops on stage failure. Use when the user pastes a job posting, gives a posting URL or file, or asks to run the pipeline. Triggers: 'new application', 'apply to this posting', 'run the pipeline', 'process this job posting', 'posting to pdf'."
---

# new-application

One command takes a posting to a verified one-page PDF. This skill chains six
stage skills. Each stage writes its files before the next stage starts. Each
stage reads only persisted files, never conversation state.

## Stage order

Run the stages in this order:

1. **Intake** — `intake-posting` writes `src/me/applications/<slug>/posting.md`.
2. **Research** — `research-company` writes four dossiers under
   `src/me/applications/<slug>/research/`.
3. **Match** — `match-experiences` writes `match.md`.
4. **Draft** — `draft-cv` writes `cv_<slug>.tex`.
5. **Build gate** — `compile-tex` compiles and verifies `cv_<slug>.pdf`.
6. **Report** — `verify-claims` audits the bullets, and the run writes
   `report.md`.

## Resume rule

A re-invocation skips stages whose outputs exist and are fresh. Dossier
freshness follows the `research-company` skill: reuse under 90 days, refresh
after. Resume at the first stage whose output is missing or stale.

## Failure rule

A stage failure stops the run. Report what failed and why. Do not start later
stages. The only sanctioned degradation is a failed fetch in research. The
dossier records it, and the run continues.

## Standalone stages

Each stage skill is invocable alone against an existing application directory:
`intake-posting`, `research-company`, `match-experiences`, `draft-cv`,
`compile-tex`, `verify-claims`. Re-run a single stage after its inputs change.

## The report contract

`report.md` records the outcome of the run:

- The build-gate verification line verbatim: magic bytes, page count,
  ToUnicode, size.
- The claims-audit verdict per bullet.
- The held-out list and the named gaps.
- The dossier highlights: selection process, salary range with its confidence
  tag.
- The files the run produced.

A run is done when `cv_<slug>.pdf` passes the full gate and `report.md` holds
this record. A gate that passed only in conversation has not passed.

## Must NOT do

- Do NOT hand stage outputs over in conversation. Files are the interface.
- Do NOT continue past a failed stage, except a degraded research fetch.
- Do NOT report the run as done without the written `report.md`.
- Do NOT write `posting.md` after intake. Refresh is a deliberate intake
  re-run.
