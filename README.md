# test

Test repo for organizing career, work experiences, job postings, CV generation and other work-related stuff.

## Viewing changes in VSCode

Open this folder in VSCode. VSCode auto-detects the `.git` directory and shows the Source Control panel (Ctrl+Shift+G) within a few seconds — no folder reopen required. If the panel doesn't appear, run "Developer: Reload Window" from the Command Palette (Ctrl+Shift+P).

- The Source Control panel lists all changed files.
- The editor shows colored gutters next to line numbers: green = added line, blue = modified line, red = deleted line.
- Clicking a file in the Source Control panel opens a side-by-side diff view (original on left, modified on right).
- Optional enhancement: install the GitLens extension (id `eamodio.gitlens`) from the VSCode marketplace for inline git blame, commit details, and authorship annotations.

## Secrets

API keys are stored in `.env`, which is listed in `.gitignore` and must never be committed to git. If keys are accidentally exposed, revoke them immediately on the provider dashboards and generate fresh ones.

## LaTeX CV workflow (VSCode)

The CV at `src/me/cvs/cv_template.tex` is compiled locally with MiKTeX + pdflatex, replacing the previous overleaf.com workflow.

Prerequisites (one-time):
- MiKTeX (user-scope): `winget install --id MiKTeX.MiKTeX -e --scope user --silent --accept-package-agreements --accept-source-agreements`
- VSCode extension LaTeX Workshop (`James-Yu.latex-workshop`): `code --install-extension James-Yu.latex-workshop`
- Headless package auto-install (so missing CTAN packages install without a GUI prompt): `initexmf --set-config-value=[MPM]AutoInstall=1`

Build:
- In VSCode: open `src/me/cvs/cv_template.tex` and save (Ctrl+S) — build-on-save is on (runs pdflatex twice automatically). Or run "LaTeX Workshop: Build LaTeX project" (Ctrl+Alt+B).
- From a terminal (PowerShell, in `src/me/cvs/`): `pdflatex -synctex=1 -interaction=nonstopmode -file-line-error cv_template.tex` — run TWICE (the second pass resolves hyperref links). Do NOT use `-outdir` (MiKTeX pdflatex doesn't support it).
- Output: `src/me/cvs/cv_template.pdf`. Open it with "LaTeX Workshop: View LaTeX PDF" (Ctrl+Alt+V) in the VSCode tab.

Clean build artifacts (keep the PDF): in `src/me/cvs/`, run `Remove-Item *.aux,*.log,*.out,*.fls,*.fdb_latexmk,*.synctex.gz,*.toc -ErrorAction SilentlyContinue`. Full clean (also removes the PDF): add `,*.pdf` to that command.

Notes:
- The template uses `\input{glyphtounicode}` + `\pdfgentounicode=1`, which is MiKTeX-specific and produces an ATS-friendly Unicode text layer. If you ever switch to TeX Live, remove or replace that line.
- The first build downloads the required CTAN packages (`lato`, `titlesec`, `enumitem`, `ragged2e`, etc.) automatically because `AutoInstall=1` is set.
- After installing MiKTeX, reload VSCode (Ctrl+Shift+P → "Developer: Reload Window") so LaTeX Workshop picks up the new PATH and finds `pdflatex`.
- The build uses `pdflatex` run twice (not `latexmk`, which would require Perl). Two passes are sufficient because the template has no bibliography — the second pass only resolves hyperref links.
