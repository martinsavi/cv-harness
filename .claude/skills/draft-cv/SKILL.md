---
name: draft-cv
description: "Draft the tailored cv_<slug>.tex for an application: clone the template that matches the posting language, write only bullets that trace to match.md coverage rows, apply the evidence-backed keyword map, and target one page. Use after matching, or alone for a redraft. Triggers: 'draft cv', 'write the cv', 'redraft', 'tailor the resume', 'write the tex'."
---

# draft-cv

Drafting writes `src/me/applications/<slug>/cv_<slug>.tex`. It starts as a
clone of the shared template. It stays within the one-page budget from the
start.

## Clone the template

Read `language` from `posting.md`. Clone `src/me/templates/cv_template.tex`
for `pt` and `src/me/templates/cv_template_en.tex` for `en`. The templates are
read-only. The clone never weakens the template's margins, font sizes, or
spacing.

## Bullets trace to coverage rows

Every factual claim in the `.tex` traces to a coverage row in `match.md`, and
through it to a verbatim experience quote. A claim covers a role, an employer,
a date, a technology, or a number. A claim without a row is a defect. Fix it
before the build gate, not after. When a bullet names a tool no row supports,
remove the bullet or rewrite it to supported content.

## Keyword mirroring

Apply the keyword map from `match.md`. Use the posting's vocabulary only where
the map supplies an evidence-backed mapping for the same work. Never soften a
gap with phrases such as "exposure to" or "familiarity with". Never name a
held-out technology anywhere in the CV.

## The one-page budget

Write to the bullet budget in the content plan. On overflow, cut content in
this fixed order:

1. Lowest-relevance bullets first.
2. Then whole entries by relevance.

Margins, font sizes, and spacing below template values are never the fix.

## Must NOT do

- Do NOT edit either template.
- Do NOT write a claim that has no coverage row.
- Do NOT use softener phrases for gaps.
- Do NOT shrink layout values to fit content.
- Do NOT skip the build gate after drafting. Run `compile-tex`, then
  `verify-claims`.
