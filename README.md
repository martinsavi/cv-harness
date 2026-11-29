# cv-harness

A minimal agent harness that turns **one factual record of your career** into **a CV tailored to
each job posting**, from zero to a deployed PDF, without inventing anything.

Built for [Claude Code](https://claude.com/claude-code) (works with any agent that reads
`.claude/skills/`).

The fictional example in `example/`, produced with these skills:

<img src="docs/example-cv.png" alt="Example one-page CV" width="520">

## Why

- **The first reader is an AI.** Most applications are screened by an ATS or an LLM in seconds.
  A generic CV loses. Each CV has to mirror the posting and the company's own vocabulary.
- **Tailoring invites fabrication.** The fastest way to "match" a posting is to make things up.
  Here every claim must trace back to a fact you stated, or it does not ship.
- **Your record is never finished.** The best facts surface when someone asks the right question.
  The harness interviews you to fill gaps, one question at a time.

## How it works

```
posting ──► intake ──► research ──► interview ──► draft ──► verify ──► PDF (CI)
              │           │            │            │          │
          posting.md  research.md  me/experiences  cv_*.tex  report.md
```

| Step | Skill | Output |
|---|---|---|
| 1. Capture the posting | `intake-posting` | `applications/<slug>/posting.md` with numbered requirements |
| 2. Research the company | `research-company` | `applications/<slug>/research.md`: mission, culture, vocabulary, how screening works |
| 3. Fill gaps in your record | `interview-experiences` | new facts in `me/experiences/*.md`, only in your words |
| 4. Draft the CV | `draft-cv` | `applications/<slug>/cv_<slug>.tex`, one page, keyword-dense |
| 5. Verify every claim | `verify-claims` | `applications/<slug>/report.md`: claim → record entry |
| 6. Build and deploy | GitHub Actions | compiled, checked PDF as a build artifact |

Ask your agent things like *"intake this posting: <url>"*, *"interview me about my last job"*,
*"draft the cv for acme_data_analyst"*.

## Layout

```
.claude/skills/        the five skills
templates/             cv_template.tex, experience-entry.md
tools/cv_check.py      one page? every bullet ≤ 2 lines and filled to the margin?
example/               a fictional person and application, end to end
me/                    YOUR record and applications (git-ignored, stays private)
.github/workflows/     builds and checks every CV on push
```

Your data lives in `me/` (copy the shape of `example/`). It is ignored by git, so you can make
your fork public without publishing your career.

## CV rules (enforced by the skills and `cv_check.py`)

- One page, filled. No empty space; every line earns its place.
- Summary: 2 lines. Bullets: at most 2 lines, each line filled to the right margin.
- Every bullet shows a measurable result, with its baseline.
- Mirror the posting's and the company's words; drop what the posting does not care about.
- Every claim traces to `me/experiences/`. No trace, no claim.

## Run locally

Requirements: Python 3 with `pymupdf`, and a TeX distribution with `pdflatex` (MiKTeX or TeX Live).

```sh
cd example/applications/acme_data_analyst
pdflatex cv_acme_data_analyst.tex && pdflatex cv_acme_data_analyst.tex
python ../../../tools/cv_check.py cv_acme_data_analyst.pdf cv.png   # then look at cv.png
```

## License

MIT
