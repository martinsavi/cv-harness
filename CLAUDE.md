# CLAUDE.md

The single agent-facing document for this repo: what it produces, the rules that constrain every
change, and how to build and commit. [`README.md`](README.md) has the folder tree and human
orientation.

## Objective

This repo turns a job posting into a tailored, one-page, ATS-readable CV. It is a document repo, not a
codebase: the deliverables are `.tex` sources and the verified PDFs they compile to.

## Information flow

```
src/me/job_postings/**.md     what a specific employer is asking for
              +
src/me/experiences/*.md       what this person has actually done
              |
              v
src/me/cvs/cv_<target>.tex    a tailored CV, one file per posting
              |  pdflatex
              v
src/me/cvs/cv_<target>.pdf    verified before the work is reported done
```

The only files a CV task writes are the new `.tex` under `src/me/cvs/` and the `.pdf` it compiles to.

| Path | Role |
| --- | --- |
| `src/me/experiences/` | The factual record — education, full-time, internships, research projects, side projects. Everything a CV may claim comes from here. |
| `src/me/job_postings/` | Target requirements, one file per posting, plus per-employer `misc/` background (e.g. `exampleco/misc/`) — background informs framing, not facts about the person. |
| `src/me/cvs/` | Output. `cv_template.tex` (PT) and `cv_template_en.tex` (EN) hold the shared preamble and style; every tailored CV is a new file alongside them, tracked with its compiled `.pdf`. |

## Invariants

1. **`src/me/experiences/*.md` is the single source of factual truth.** A CV is a derivative artifact.
   It may reframe, condense, or reorder what the experience files say; it must not introduce a fact
   they do not contain.
2. **No claim without a source.** Every role, employer, date, technology, and number in a CV traces to
   a statement in an experience file. Figures are not estimated, rounded up, or invented to strengthen
   a bullet.
3. **Generating a CV never mutates its inputs.** `src/me/experiences/**`, `src/me/job_postings/**`,
   `src/me/cvs/cv_template.tex`, and `src/me/cvs/cv_template_en.tex` are read-only during CV work. If
   the underlying facts have genuinely changed, that is a separate change with its own proposal, never
   a side effect of a tailoring task. `opencode.jsonc` `permission.edit` denies these paths.
4. **A tailored CV is exactly one page**, asserted from the compiled PDF, not estimated from the
   source. Overflow is fixed by cutting content, never by shrinking margins or fonts below template
   values.
5. **Every CV passes the build gate before it is called done** — two `pdflatex` passes, PDF structural
   verification, the one-page assertion, then claims traceability. Reporting a CV as finished without
   running the gate is a defect no matter how confident the author is in the LaTeX. Procedure:
   `.claude/skills/compile-tex/SKILL.md`.
6. **`.env` is never staged, committed, or reproduced into a generated document.** An exposed key is
   revoked at the provider before any cleanup commit is written.
7. **Branch before committing.** Work lands on a branch and reaches `main` by merge; nothing is
   committed directly to `main`.
8. **`.gitattributes` sets `* text=auto` with `*.pdf binary`.** The `*.pdf binary` line is
   load-bearing: without it, CRLF normalization corrupts every compiled CV PDF in the repo. Never
   remove or weaken it.

These invariants are mirrored into `openspec/config.yaml` `context:`, which the OpenSpec CLI injects
into every artifact it generates. The CLI does not read this file, so the duplication is deliberate —
**when an invariant here changes, `openspec/config.yaml` changes in the same commit.**

## Source-of-truth map

| Question | Authoritative file |
| --- | --- |
| What has this person actually done? | `src/me/experiences/*.md` |
| What does this employer require? | `src/me/job_postings/**.md` |
| What preamble, fonts, spacing, and section macros does a CV use? | `src/me/cvs/cv_template.tex` (PT), `src/me/cvs/cv_template_en.tex` (EN) |
| How is a `.tex` compiled and verified? | `.claude/skills/compile-tex/SKILL.md` |
| How is prose written and checked? | `.claude/skills/ste-writer/SKILL.md`, config in `.vale.ini` |
| What rules constrain every change? | this file, mirrored in `openspec/config.yaml` |
| Why was something done? | `openspec/changes/<name>/` while in flight, `openspec/specs/` once accepted |

Anything not on this list is derived. If a derived file and its source disagree, the source wins and
the derived file is regenerated.

## Traceability in practice

When a posting asks for a stack the experience files do not support, the CV omits it and the gap is
reported to the user — it is never softened with "exposure to" or "familiarity with".

Concretely, the ExampleCo Data Engineer CV was built with ten stacks explicitly held out, because
nothing in `src/me/experiences/` supported them: **Snowflake, BigQuery, dbt, LangChain, AWS, GCP,
Kubernetes, Ray, Airflow, Hadoop**. That list is an *example of rule 2, not a fixed blocklist*. It was
derived by reading the experience files against one posting, and it changes the moment the experience
files change — a real new skill makes an entry on it legitimate, and a different posting produces a
different list. Re-derive it per CV; do not copy it forward as gospel.

## Writing standard (STE)

From 2026-07-28, write in Simplified Technical English (ASD-STE100).

- **Chat replies.** One idea per sentence, 25 words maximum. Active voice — name the actor. Use the
  plain word: `use` not `utilize`, `before` not `prior to`, `to` not `in order to`. Keep one topic per
  paragraph. Use the same term for the same thing every time.
- **Markdown files.** The `ste-writer` skill applies the same rules and repairs what Vale finds. Lint
  the file you touched, not the repo. Exit the repair loop when errors reach zero; warnings are normal.
- **Out of scope.** `src/me/**` — the experience files, the postings, and the `.tex` sources. These are
  factual record and typeset output, not prose to improve. `.vale.ini` excludes them.
- **Never let the standard change a fact.** A shorter sentence that weakens or overstates a claim is a
  defect, not a fix. Keep quotations exactly as written.

CV wording is a separate standard, not yet chosen. STE does not govern `.tex` bullets.

## Planner and executor

Claude Code plans: it writes `proposal.md`, `design.md`, and `specs/` under
`openspec/changes/<name>/`. opencode executes: it reads those artifacts, does the work, and checks off
`tasks.md`. The persisted files in `openspec/` are the whole interface between them — nothing is
handed over in conversation.

`opencode.jsonc` at the repo root is the complete opencode configuration; there is no `.opencode/`
directory. Skills live once, under `.claude/skills/`, and opencode discovers them there. If the
OpenSpec CLI is ever reinstalled, run it with `--tools claude` only — `--tools opencode` recreates
`.opencode/` and its duplicate skill copies.

## LaTeX toolchain (VSCode)

CVs under `src/me/cvs/` are compiled locally with MiKTeX + `pdflatex`, replacing the previous
overleaf.com workflow.

Prerequisites (one-time):

- MiKTeX (user-scope):
  `winget install --id MiKTeX.MiKTeX -e --scope user --silent --accept-package-agreements --accept-source-agreements`
- VSCode extension LaTeX Workshop (`James-Yu.latex-workshop`):
  `code --install-extension James-Yu.latex-workshop`
- Headless package auto-install (so missing CTAN packages install without a GUI prompt):
  `initexmf --set-config-value=[MPM]AutoInstall=1`

Build:

- In VSCode: open the `.tex` file and save (Ctrl+S) — build-on-save is on (runs `pdflatex` twice
  automatically). Or run "LaTeX Workshop: Build LaTeX project" (Ctrl+Alt+B).
- From a terminal (PowerShell, with the CWD set to the source directory `src/me/cvs/`):
  `pdflatex -synctex=1 -interaction=nonstopmode -file-line-error <filename>.tex` — run **twice** (the
  second pass resolves hyperref links). Do NOT use `-outdir` (MiKTeX's `pdflatex` doesn't support it;
  the PDF lands in the CWD).
- Output: `src/me/cvs/<filename>.pdf`. Open it with "LaTeX Workshop: View LaTeX PDF" (Ctrl+Alt+V) in
  the VSCode tab.

Clean build artifacts (keep the PDF), in `src/me/cvs/`:

```powershell
Remove-Item *.aux,*.log,*.out,*.fls,*.fdb_latexmk,*.synctex.gz,*.toc -ErrorAction SilentlyContinue
```

Full clean (also removes the PDF): add `,*.pdf` to that command.

Notes:

- The templates use `\input{glyphtounicode}` + `\pdfgentounicode=1`, which is MiKTeX-specific and
  produces the ATS-friendly Unicode text layer. If you ever switch to TeX Live, remove or replace that
  line.
- The first build downloads the required CTAN packages (`lato`, `titlesec`, `enumitem`, `ragged2e`,
  etc.) automatically because `AutoInstall=1` is set.
- After installing MiKTeX, reload VSCode (Ctrl+Shift+P → "Developer: Reload Window") so LaTeX Workshop
  picks up the new PATH and finds `pdflatex`.
- `pdflatex` run twice, never `latexmk` (it would require Perl, which is not installed) and never
  `xelatex`/`lualatex` (the templates use `inputenc`/`fontenc` + `lato`, not `fontspec`). Two passes
  suffice because the templates have no bibliography — the second pass only resolves hyperref links.

Compiling is only the first half of finishing a CV; the verification steps that follow it are
specified in `.claude/skills/compile-tex/SKILL.md` and required by invariant 5 above.

## Git workflow

`main` tracks `origin/main` at `<this repo>`. Invariants 6 and 7 are the
rules; this is how to satisfy them.

- **Branching.** Before staging anything, check `git rev-parse --abbrev-ref HEAD`. If it reports
  `main`, run `git checkout -b <topic>` first. `main` is reached by merge or pull request, never by a
  direct commit.
- **Pushing.** Finish with `git push -u origin <branch>` so upstream tracking is set and the branch is
  visible on the remote. Work left only in the local clone is not done. `git status -sb` shows the
  branch against its upstream and makes ahead/behind divergence visible.
- **Commit scope.** One logical change per commit. Content work (a tailored CV) and scaffolding work
  (docs, harness, settings) never land in the same commit — otherwise a CV's history is buried in
  configuration churn.
- **Commit subjects** say what changed and why in one line, matching the existing history's style:
  `feat(cv): ...`, `internships: ...`.
- **Before staging, read `git status`.** `.env` must be absent from the staged set. LaTeX auxiliary
  files (`.aux`, `.log`, `.out`, `.synctex.gz`, …) are excluded by `.gitignore`; if one appears, fix the
  ignore rule rather than staging around it. Tracked outputs are limited to `.tex` sources and their
  verified `.pdf`s.

## Reading git state in the editor

Two different signals, often confused:

- **Explorer badge** — `M` means the file is tracked and modified since the last commit; `U` means the
  file is untracked (git has never seen it).
- **Gutter color** (next to the line numbers) — green added, blue modified, red deleted. These appear
  only for **modified lines in a tracked file**, because an untracked file has no committed baseline to
  diff against.

So an untracked file correctly shows a badge and no gutter color, and a **clean working tree correctly
shows neither**. If colors seem missing, the first diagnostic is `git status`, not editor settings — a
clean tree has nothing to decorate. Only if `git status` reports modified tracked files and the editor
still shows nothing is the Git extension genuinely not attached; then reload the window
(Ctrl+Shift+P → "Developer: Reload Window").

`.vscode/settings.json` pins `git.enabled`, `git.decorations.enabled`, `git.autoRepositoryDetection`,
`scm.diffDecorations`, and `scm.diffDecorationsGutterVisibility` so this behavior does not depend on a
given machine's user settings.
