# CLAUDE.md

Non-negotiable rules for this repo, and where each kind of truth lives. For what the repo is for and
how information moves through it, see [`AGENTS.md`](AGENTS.md); for how to build and commit, see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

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
