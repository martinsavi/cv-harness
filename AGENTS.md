# AGENTS.md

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
What that constrains — and what the verification consists of — is in [`CLAUDE.md`](CLAUDE.md).

## Directory roles

| Path | Role |
| --- | --- |
| `src/me/experiences/` | The factual record — education, full-time, internships, research projects, side projects. Everything a CV may claim comes from here. |
| `src/me/job_postings/` | Target requirements, one file per posting, plus per-employer `misc/` background (e.g. `exampleco/misc/`) — background informs framing, not facts about the person. |
| `src/me/cvs/` | Output. `cv_template.tex` (PT) and `cv_template_en.tex` (EN) hold the shared preamble and style; every tailored CV is a new file alongside them, tracked with its compiled `.pdf`. |

The rest of the tree is scaffolding around this flow; [`README.md`](README.md) lists it.

## Planner and executor

Claude Code plans: it writes `proposal.md`, `design.md`, and `specs/` under
`openspec/changes/<name>/`. opencode executes: it reads those artifacts, does the work, and checks off
`tasks.md`. The persisted files in `openspec/` are the whole interface between them — nothing is
handed over in conversation. The build-and-verify procedure both harnesses use is
`.claude/skills/compile-tex/SKILL.md`.

## Where the rest lives

- Invariants and the source-of-truth map — [`CLAUDE.md`](CLAUDE.md)
- LaTeX toolchain, build/clean commands, git workflow — [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Folder tree and VSCode orientation — [`README.md`](README.md)
