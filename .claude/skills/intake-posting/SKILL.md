---
name: intake-posting
description: "Capture a job posting into an application folder: posting.md with frontmatter, the body as written, and numbered requirements. Accepts pasted text, a file or a URL. Triggers: 'intake', 'new posting', 'save this job ad', 'apply to'."
---

# intake-posting

Creates `me/applications/<slug>/posting.md`. Later steps read it; none rewrites it.

1. **Slug:** `<company>_<role>`, lowercase snake case (e.g. `acme_data_analyst`). If the folder
   exists, stop and ask before overwriting.
2. **Frontmatter:** `company`, `role`, `location`, `work_mode`, `employment_type`, `language`
   (of the body), `deadline`, `salary` (if stated), `source` (URL or "pasted"), `captured` (date).
3. **Body:** the posting text as the employer wrote it, minus site chrome (buttons, menus).
   Don't translate or summarise it.
4. **Requirements:** a numbered list `R1..Rn`, each tagged `(must)`, `(nice)` or `(implied)`,
   quoting the posting's own words. Note any eligibility gate (degree window, location, visa)
   at the top: if the user fails one, say so before any further work.

Done when `posting.md` exists and the user has seen the requirement list.
