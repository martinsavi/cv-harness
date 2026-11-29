# cv-harness: agent instructions

## The one rule

**Nothing enters a CV unless it traces to the record.** The record is `me/experiences/*.md`
(or `example/me/experiences/` for the demo). A claim is any role, employer, date, tool, number or
outcome. If the record lacks it, ask the user (`interview-experiences`) or leave it out. Never
estimate, round up, or infer a fact on the user's behalf.

## Where things live

- `me/profile.md`: name, contacts, location, languages.
- `me/experiences/*.md`: the factual record, one entry per piece of work
  (format: `templates/experience-entry.md`). Only user-stated facts, each dated.
- `me/applications/<slug>/`: one folder per application: `posting.md`, `research.md`,
  `cv_<slug>.tex`, `report.md`.
- `me/` is git-ignored. Never move personal data outside it.
- `example/` has the same shape with a fictional person. For the demo, read `example/` wherever a skill says `me/`.

## Workflow

`intake-posting` → `research-company` → `interview-experiences` (only with the user present)
→ `draft-cv` → `verify-claims`. Each skill says what it reads and writes.

## Build

`pdflatex` twice, then `python tools/cv_check.py <pdf> <png>`. Look at the PNG. Iterate until
the check prints `ALL OK` and the page looks right. CI runs the same check on push.

## Style

- Write the CV in the posting's language, first person, active verbs.
- Short, concrete, measurable. No adjectives the record can't prove.
