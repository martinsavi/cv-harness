# test

Career repo: work experiences, job postings, and the tailored CVs generated from them. What it
produces, the rules that constrain it, and how to build and commit are all in
[`CLAUDE.md`](CLAUDE.md).

## Folder tree

```
.
├── src/me/
│   ├── experiences/        the factual record — education, full-time, internships, research,
│   │                       side projects, and absences.md (confirmed negative facts); the only
│   │                       source of facts a CV may claim
│   ├── applications/       one directory per application — posting.md, research/ (search_plan.json,
│   │                       findings.json, and dossiers), match.md, the tailored cv_<slug>.tex
│   │                       + .pdf, and report.md
│   ├── templates/          cv_template.tex (PT) and cv_template_en.tex (EN) — the shared
│   │                       preamble and style; every tailored CV clones one of them
│   └── backlog.md          open questions raised by match-experiences gaps and partials,
│                           closed by an interview session
├── openspec/
│   ├── changes/            work in flight — proposal, design, specs, tasks per change
│   ├── specs/              accepted capability specs
│   └── config.yaml         repo invariants injected into every generated planning artifact
├── .claude/
│   ├── skills/             skills — the six application-pipeline stages, interview-experiences
│   │   │                   (with references/what-interviewers-look-for.md, the cited interviewer
│   │   │                   research), compile-tex (build + verify), ste-writer, research-company
│   │   │                   (with scripts/scraper.py and sources/ per-market packs), and the
│   │   │                   openspec-* set; opencode discovers these too, so each skill is
│   │   │                   defined exactly once
│   │   └── research-company/
│   │       ├── scripts/
│   │       │   └── scraper.py      plan/validate harness
│   │       └── sources/            per-market source packs
│   │           ├── markets.json
│   │           ├── global.json
│   │           ├── br.json
│   │           └── us.json
│   └── commands/opsx/      OpenSpec slash commands
├── .vscode/settings.json   LaTeX Workshop config and pinned git decoration keys
├── opencode.jsonc          opencode harness — agent roster, model routing, edit permissions
├── .gitattributes          * text=auto with *.pdf binary
└── .gitignore              .env, LaTeX auxiliary files, Python caches
```

## Viewing changes in VSCode

Open this folder in VSCode. VSCode auto-detects the `.git` directory and shows the Source Control
panel (Ctrl+Shift+G) within a few seconds — no folder reopen required. If the panel doesn't appear, run
"Developer: Reload Window" from the Command Palette (Ctrl+Shift+P).

- The Source Control panel lists all changed files.
- Clicking a file there opens a side-by-side diff (original on the left, modified on the right).
- Explorer badges and gutter colors appear only when there is something to show — a clean working tree
  correctly shows neither. See
  [`CLAUDE.md` → Reading git state in the editor](CLAUDE.md#reading-git-state-in-the-editor)
  for what each signal means and what to check first when they seem missing.
- Optional: install GitLens (`eamodio.gitlens`) for inline blame, commit details, and authorship
  annotations.

## Where to look next

[`CLAUDE.md`](CLAUDE.md) is the single agent-facing document — objective and information flow, the
invariants, the source-of-truth map, the LaTeX toolchain and build commands, and the git workflow.

`opencode.jsonc` at the root is the complete opencode configuration; there is no `.opencode/`
directory. If the OpenSpec CLI is ever reinstalled, run it with `--tools claude` only — `--tools
opencode` recreates `.opencode/` with duplicate copies of the skills already in `.claude/skills/`.
