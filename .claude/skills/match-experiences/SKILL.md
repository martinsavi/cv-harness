---
name: match-experiences
description: "Match one application's posting against the factual record and write match.md: a requirement coverage table with verbatim evidence quotes, the held-out list, and the content plan for the CV. Use after research, or alone when the experience files change. Triggers: 'match experiences', 'coverage table', 'map requirements', 'held-out list', 'what can this cv claim'."
---

# match-experiences

Matching writes `src/me/applications/<slug>/match.md`. It mechanizes
traceability: every requirement gets a verdict, and every verdict cites
verbatim evidence.

## Inputs

Read, in this order:

1. `posting.md` — the extracted requirements `R1..Rn` and the frontmatter.
2. Every file under `src/me/experiences/` — the factual record. Read-only. This
   includes `absences.md`, the record of terms the user has confirmed they
   never used.
3. The dossiers under `research/` — framing context, never personal facts.

## The coverage table

Write one row per requirement `R1..Rn`. No requirement is silently skipped.
Each row carries:

- A verdict: `covered`, `partial`, or `gap`.
- For `covered` or `partial`: the experience file name plus a verbatim quote.
  A paraphrase is not evidence. The quote must be findable in the named file by
  exact text search. When the quote lives inside an accomplishment unit, cite
  the unit ID next to the file name (form `<FILE>-<ORG>-<NN>`, e.g.
  `FT-ACME-01`). The verbatim-quote rule is unchanged either way.

A `partial` verdict means the record holds an adjacent fact, not the requested
one. The content plan may state the adjacent fact. It never restates it as the
requested one. Example: the posting asks for Snowflake and the record shows
Databricks work. The row is `partial` with the Databricks quote. The CV may
claim Databricks only.

## The held-out list

List every technology or skill the posting asks for that no experience file
supports. Derive this list fresh from the current experience files on every
run. Never copy it from an earlier application. The CV omits these terms, and
the report names them.

Each entry carries exactly one annotation:

- `no evidence found` — no experience file supports the term.
- `confirmed absent` — the term appears in `absences.md`; carry its
  confirmation date.

## The content plan

End `match.md` with the plan that drives the draft:

- Section order.
- Which experiences are included or excluded, with reasons.
- A bullet budget for the one-page target.
- A keyword map from posting terms to record terms. An entry exists only where
  a coverage row supplies evidence. If a proposed mapping has no evidence,
  reject it, and move the term to the held-out list.
- Framing notes that cite the research dossiers.

## The backlog

After `match.md` is written, append each `gap` or `partial` requirement to
`src/me/backlog.md` as an `open` row: the application slug, the requirement
ID, and today's date. Skip a requirement already covered by an open backlog
row or by an `absences.md` row — a repeat question is not a new row.

This is the one write the match stage makes outside its application
directory. It writes questions, never facts, and it never writes
`src/me/experiences/**`.

## Must NOT do

- Do NOT upgrade a `partial` to `covered`.
- Do NOT quote from memory. Verify each quote by exact search before you write
  the row.
- Do NOT reuse a held-out list from another application.
- Do NOT let a dossier add a fact about the person.
- Do NOT write a held-out entry without its annotation.
- Do NOT add a backlog row for a term `absences.md` already confirms absent.
- Do NOT add a backlog row for a requirement an open backlog row already
  covers.
- Do NOT write to `src/me/experiences/**` from this stage; the backlog holds
  questions, not answers.
