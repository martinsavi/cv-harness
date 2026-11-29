---
name: interview-experiences
description: "Interview the user, one topic at a time, to fill gaps in the factual record (needs: markers, missing numbers, experiences the posting cares about). Writes only user-stated facts into me/experiences/. Triggers: 'interview me', 'ask me about', 'fill the gaps', 'update my experiences'."
---

# interview-experiences

Only runs with the user present. It never invents a number, date or skill.

## What to ask about, in order

1. `needs:` markers in `me/experiences/*.md`.
2. Requirements in the target `posting.md` that no entry covers yet.
3. Results without a measure or a baseline ("faster than what?").
4. Story gaps an interviewer will probe (see `references/what-interviewers-look-for.md`).

## How

- **One topic at a time**, two to four short questions. Rough numbers are fine: "about", "~".
- Write each answer into the entry right away, in the format of
  `templates/experience-entry.md`, tagged `(user-stated YYYY-MM-DD)`.
- If an answer contradicts the record, show both and ask which is right. Never pick one silently.
- "I don't remember" leaves the `needs:` marker. "Never did it" goes to `me/experiences/absences.md`
  so it is never claimed later.
- Note wording guards the user gives (e.g. "say minimal review, not no review") in the entry.
- After each topic, say in one line what was recorded.
