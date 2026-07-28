---
name: compile-tex
description: "Compile a .tex file to PDF using pdflatex (MiKTeX) and verify the output. Runs pdflatex twice (second pass resolves hyperref links), then verifies the PDF has valid magic bytes, a ToUnicode ATS text layer, reasonable size, and — for a tailored CV — exactly one page (a page-count mismatch is a hard failure). Use whenever the user asks to compile, build, or generate a PDF from a .tex file, or mentions compiling a CV/resume. Triggers: 'compile tex', 'compile latex', 'build pdf', 'compile cv', 'build resume', 'generate pdf', 'pdflatex', 'latex to pdf', 'compile my cv', 'build my resume', 'generate pdf from latex', 'recompile cv'."
---

# compile-tex

Compile a `.tex` file to PDF using `pdflatex` (MiKTeX) and verify the output. This is a deterministic workflow — no planning, no subagents, just run the commands and check the result.

## Prerequisites (already installed in this repo)

- MiKTeX 25.12 (user-scope) with `AutoInstall=1` — missing CTAN packages auto-install without GUI prompts.
- `pdflatex` is on the persisted User PATH. Bash/PowerShell sessions with a stale PATH need the MiKTeX bin dir prepended (see step 1).
- LaTeX Workshop extension is installed in VSCode (for interactive editing; not required for this skill).

## Workflow

### 1. Prepend MiKTeX to PATH (bash sessions only)

Bash tool sessions may have a stale PATH from before MiKTeX was installed. Prepend the MiKTeX bin directory:
```powershell
$env:Path = "C:\Users\tru\AppData\Local\Programs\MiKTeX\miktex\bin\x64;" + $env:Path
```
Skip this step if `pdflatex --version` already works without it.

### 2. Identify the .tex file

From the user's prompt or context, identify which `.tex` file to compile. If the user says "compile my CV" without specifying which one, compile ALL `.tex` files in `src/me/templates/` (currently `cv_template.tex` and `cv_template_en.tex`).

### 3. Compile with pdflatex (TWO passes)

Change to the directory containing the `.tex` file (CWD = source dir). Run pdflatex TWICE — the first pass builds the PDF, the second pass resolves hyperref links and cross-references:
```powershell
pdflatex -synctex=1 -interaction=nonstopmode -file-line-error <filename>.tex
pdflatex -synctex=1 -interaction=nonstopmode -file-line-error <filename>.tex
```
Both passes must exit 0. If a pass exits non-zero, read the `.log` file for the error and report it.

### 4. Verify the PDF

Set `$tailored` first. A **tailored CV** is any `.tex` under `src/me/applications/` written for a
specific job posting. The two shared templates under `src/me/templates/` (`cv_template.tex` and
`cv_template_en.tex`) are not tailored CVs. Tailored CVs MUST be exactly one page; the templates are
exempt from that assertion.

Run this PowerShell script to verify the output PDF is structurally valid:
```powershell
$pdf = "<path-to-output>.pdf"
$tailored = $true   # $false ONLY for cv_template.tex / cv_template_en.tex
if (-not (Test-Path -LiteralPath $pdf)) { throw "PDF not found: $pdf" }
$b = [System.IO.File]::ReadAllBytes($pdf)
$magic = [System.Text.Encoding]::ASCII.GetString($b[0..4])
$s = [System.Text.Encoding]::GetEncoding(28591).GetString($b)
$pages = ([regex]::Matches($s, '/Type\s*/Page[^s]')).Count
$toUni = $s.Contains('/ToUnicode')
"magic=$magic | pages=$pages | ToUnicode=$toUni | size=$($b.Length) | tailored=$tailored"
if ($magic -ne '%PDF-') { throw 'bad magic' }
if ($pages -lt 1) { throw 'no pages' }
if ($tailored -and $pages -ne 1) { throw "PAGE COUNT FAILURE: tailored CV must be exactly 1 page, got $pages" }
if (-not $toUni) { throw 'no ToUnicode (ATS text layer missing)' }
if ($b.Length -lt 10240) { throw 'PDF suspiciously small' }
'OK'
```
The script must print `OK`. If it throws, report the error.

**The page count is a hard gate, not an observation.** `pages != 1` on a tailored CV is a failed build,
exactly like bad magic bytes or a missing `/ToUnicode` layer. Do not report the CV as done, do not
report it as "done but two pages," and do not leave the decision to the user. The count is read from
the compiled PDF — never estimate it from the length of the `.tex`.

When a tailored CV overflows to a second page:

1. Cut or condense content — drop the least relevant bullets for this posting, tighten wording.
2. Recompile (both passes) and re-run this verification.
3. Repeat until `pages = 1` and the script prints `OK`.

Cutting content is the only sanctioned fix. Shrinking margins, font size, or line spacing below the
template's values is not — it produces a CV that is technically one page and unreadable in review.

If the compiled page is instead noticeably under-full, more material MAY be added, but only claims
traceable to `src/me/experiences/*.md`.

### 5. Report

Report to the user:
- Which `.tex` file(s) were compiled
- The exit code of each pdflatex pass (should be 0)
- The PDF verification result (magic, pages, ToUnicode, size)
- For a tailored CV: an explicit statement that the one-page assertion passed
- The path to the output PDF(s)

## Must NOT do

- Do NOT use `latexmk` — it requires Perl, which is not installed on this machine.
- Do NOT use `-outdir` — MiKTeX's `pdflatex` does not support it (it's a latexmk-only flag). The PDF output lands in the CWD (the source directory) by default.
- Do NOT modify the `.tex` file — compile it as-is. If the user wants to edit the `.tex`, that's a separate task.
- Do NOT `git add` or `git commit` — that's a separate step if the user requests it.
- Do NOT use `xelatex` or `lualatex` — the templates in this repo use `inputenc`/`fontenc` + the `lato` package (not `fontspec`), so `pdflatex` is the correct engine.
- Do NOT report a tailored CV as compiled when the verified page count is anything other than 1. A page-count mismatch is a build failure, not a note in the report.
- Do NOT resolve a page overflow by editing the shared templates (`cv_template.tex`, `cv_template_en.tex`) or by shrinking margins/font size below their values — cut content in the tailored `.tex` instead.
