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

- **Header:** name and contacts from `me/profile.md`. Delete template sections the record can't
  back (e.g. Projects, if there are none).
- **Summary:** 2 lines, first person. Who you are professionally and what you bring. No degree
  (it's in Education) and no tool list (it's in Skills). Sentences must connect.
- **Bullets:** at most 2 lines, every line filled to the right margin. Shape: action, then
  measurable result with its baseline (XYZ / STAR). Name the tool briefly; skip mechanism detail.
- **Skills:** one line per group, specific techniques over generic tools.
- Product names may link to their public page (text only, no bare URLs).
- **Fill the page.** No empty space at the bottom: add the next most relevant record-backed item.
  If the record runs out before the page is full, **stop and run `interview-experiences`**. Never
  pad with filler words, vague claims or repeated facts to reach the margin or the bottom.
- To fill a line, add a real detail from the entry (a scope, a count, a tool, who used it),
  or cut words to drop a line. Never add words that carry no fact.

## Build loop

1. `pdflatex` twice. Never shrink margins, fonts or spacing below the template to fit; when the
   page is a few percent short, slightly larger section spacing is fine.
2. `python tools/cv_check.py cv_<slug>.pdf cv.png`, then look at `cv.png`.
3. Rewrite bullets until the check prints `ALL OK` (one page, bullets filled, page >= 95% full).

Windows/Git Bash: write `.tex` files with an editor tool, not shell heredocs (backslashes get
mangled).

Then run `verify-claims`.
