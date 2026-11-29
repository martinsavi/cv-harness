---
name: draft-cv
description: "Draft the tailored one-page CV for an application from templates/cv_template.tex, using only facts in me/experiences and the keywords in research.md, then build and check it until it passes. Triggers: 'draft the cv', 'tailor the resume', 'redo the cv'."
---

# draft-cv

Reads `posting.md`, `research.md`, `me/experiences/*.md`. Writes
`me/applications/<slug>/cv_<slug>.tex` and its PDF.

## Choose

- Assume an AI screener reads it first. Keep what the posting and the company value; drop the
  rest, even if it is impressive (e.g. a licence the role doesn't ask for).
- Rank entries by relevance to the requirements and the research keywords.
- Use the posting's and the company's own words where the record supports them.

## Write

- **Summary:** 2 lines, first person. Who you are professionally and what you bring. No degree
  (it's in Education) and no tool list (it's in Skills). Sentences must connect.
- **Bullets:** at most 2 lines, every line filled to the right margin. Shape: action, then
  measurable result with its baseline (XYZ / STAR). Name the tool briefly; skip mechanism detail.
- **Skills:** one line per group, specific techniques over generic tools.
- Product names may link to their public page (text only, no bare URLs).
- **Fill the page.** No empty space at the bottom: add the next most relevant record-backed item.

## Build loop

1. `pdflatex` twice (never shrink margins or fonts below the template to fit).
2. `python tools/cv_check.py cv_<slug>.pdf cv.png`, then look at `cv.png`.
3. Rewrite bullets until the check prints `ALL OK`, the page is one page and full.

Then run `verify-claims`.
