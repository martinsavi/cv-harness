---
name: intake-posting
description: "Capture a job posting as an application workspace: create src/me/applications/<slug>/posting.md with structured frontmatter, the verbatim body, and an extracted requirement list. Accepts pasted text, a local file, or a URL. Use when the user pastes a posting, saves a posting file, or gives a posting link. Triggers: 'intake', 'new posting', 'capture this posting', 'save this job ad', 'ingest posting'."
---

# intake-posting

Intake turns a posting into `src/me/applications/<slug>/posting.md`. The
posting records what the employer asked. After intake, every later stage reads
`posting.md`, and none writes it.

## Inputs

Accept the posting as pasted text, a local file path, or a URL. For a URL,
fetch the page, capture the posting body, and record the URL as `source`.

## Slug

The slug is `<company>_<role>` in lowercase snake case, for example
`exampleco_data_engineer`. A repeat application to the same role appends a
date.

If the directory already exists, stop and report the collision. Overwrite
nothing. A rerun proceeds only on an explicit refresh instruction from the
user.

## Body

Preserve the posting body exactly as the employer wrote it. Remove platform
chrome: UI labels, application buttons, promotional inserts. Do not rewrite,
translate, or condense the body. On any disagreement between the body and a
derived section, the body wins. Regenerate the derived section.

## Frontmatter

Open `posting.md` with YAML frontmatter holding:

- `company`, `role`, `location`
- `work_mode`, `employment_type`, `seniority`
- `language` — the language of the posting body, not the platform chrome. The
  user may override this value before drafting.
- `source` — where the posting came from: paste, file path, or URL.
- `captured` — the capture date.
- `salary_posted` — only pay the posting itself states. Null when the body
  states no pay. An estimate belongs to `research/compensation.md`, never here.

## Requirements

Extract the requirements as `R1..Rn`, each tagged `must` or `nice`. Every
requirement traces to text in the verbatim body. If the list names a skill the
body does not contain, correct the list against the body.

## Must NOT do

- Do NOT edit the body, even to fix errors in it.
- Do NOT estimate a salary into `salary_posted`.
- Do NOT let chrome decide `language`. Portuguese chrome around an English
  body means `language: en`.
- Do NOT annotate `posting.md` from later stages. Research and match findings
  go to `research/` or `match.md`.
- Do NOT create the directory when the slug collides. Report the collision and
  wait for the refresh instruction.
