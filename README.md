# test

A small Python repository containing `write_numbers.py` (a script that writes the numbers 1 through 100 to `numbers.txt`, one per line) and its output file.

## Files

- `write_numbers.py` — script that generates numbers.txt
- `numbers.txt` — output containing 1..100 (one per line)
- `aaa.txt` — misc text file
- `.gitignore` — git ignore rules
- `.env` — API keys (gitignored, never committed; holds secrets locally)
- `.gitattributes` — line-ending normalization

## Viewing changes in VSCode

Open this folder in VSCode. VSCode auto-detects the `.git` directory and shows the Source Control panel (Ctrl+Shift+G) within a few seconds — no folder reopen required. If the panel doesn't appear, run "Developer: Reload Window" from the Command Palette (Ctrl+Shift+P).

- The Source Control panel lists all changed files.
- The editor shows colored gutters next to line numbers: green = added line, blue = modified line, red = deleted line.
- Clicking a file in the Source Control panel opens a side-by-side diff view (original on left, modified on right).
- Optional enhancement: install the GitLens extension (id `eamodio.gitlens`) from the VSCode marketplace for inline git blame, commit details, and authorship annotations.

## Secrets

API keys are stored in `.env`, which is listed in `.gitignore` and must never be committed to git. If keys are accidentally exposed, revoke them immediately on the provider dashboards and generate fresh ones.
