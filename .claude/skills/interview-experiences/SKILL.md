---
name: interview-experiences
description: "Run a user-present session that fills holes in the factual record: needs: markers, open backlog rows, and competency gaps. Writes user-stated facts into src/me/experiences/**, updates src/me/backlog.md, and records confirmed absences in src/me/experiences/absences.md. Use between application runs, never inside one. Triggers: 'interview me', 'mining session', 'capture session', 'fill the backlog', 'ask me about', 'update my experiences'."
---

# interview-experiences

A session turns user-stated facts into record edits. It never invents a
number, a date, or a skill on the user's behalf. It runs only with the user
present, and only between pipeline runs — never inside `new-application`.

## Two modes

- **Mining mode.** Works existing history: `needs:` markers, open backlog
  rows, and competency holes. Run this before an application burst.
- **Capture mode.** Records a piece of work soon after it ships. A rough unit
  with `needs:` markers is fine; tighten it later in a mining pass.

Suggested cadence: capture after each shipped piece of work, mining before an
application burst.

## Question sources, in priority order

1. `needs:` markers already in the record.
2. Open rows in `src/me/backlog.md` — must-requirement rows first, then
   oldest first.
3. Competency holes against
   `references/what-interviewers-look-for.md`.
4. When the user names a target application, its
   `src/me/applications/<slug>/research/hiring.md`.

A session that names an application asks marker questions first, then that
application's backlog rows, then competency probes drawn from the reference
and the hiring dossier.

## Write rules

- Ask in small batches: three questions at most per round.
- Only a fact the user states in this session enters the record.
- "I don't remember" — leave the marker open. Write no figure.
- "I never used it" — add a row to `src/me/experiences/absences.md` and close
  the matching backlog row as `absent`.
- "Skip it" — close the backlog row as `declined`. Do not re-ask it.
- A touched experience file gets its frontmatter `updated` date set to the
  session date.

## Unit IDs

Form: `<FILE>-<ORG>-<NN>` — for example `FT-ACME-01`, `INT-GLOBEX-02`. Use
the next unused number for that file and org. Never renumber an ID and never
reuse one after its unit is deleted.

## Unit shape

A written answer lands in these parts: title, period, what happened, what I
did, result (outcome with its measure and method), stack, tags. When the
user's answer has no measure yet, write a `needs:` marker instead of a
number.

## Session-end diff review

Before anything commits, show the user every pending edit: the record diff,
the backlog updates, and any new `absences.md` rows. The user confirms or
amends. Only a confirmed session commits.

## Backlog lifecycle

`src/me/backlog.md` rows carry one status: `open`, `answered`, `declined`, or
`absent`. An `answered` row names the unit ID that received the fact.
`declined` and `absent` rows never reopen on their own.

## Must NOT do

- Do NOT treat backlog pressure as evidence. A row's age is not a fact.
- Do NOT fill a `needs:` marker with an estimate, a rounding, or an
  inference. Only the user's own words close it.
- Do NOT run this skill inside a `new-application` pipeline run. The pipeline
  stays read-only over the record.
- Do NOT let `references/what-interviewers-look-for.md` add a fact about the
  person. It informs questions only.
- Do NOT commit before the user reviews and confirms the diff.
- Do NOT reopen a `declined` or `absent` backlog row automatically.
