# PhD Thesis Template (paper-based dissertation, LaTeX)

A ready-to-compile LaTeX template for a **cumulative / paper-based PhD thesis**: a few
self-contained papers (chapters), each with its own title block, co-authors, abstract and
**its own bibliography**, plus the usual front matter (title page, committee, abstracts,
acknowledgements, table of contents, lists of figures and tables) and appendices.

Everything in it is placeholder content: *lorem ipsum* text, figures and tables made from
random numbers, and a made-up bibliography. Compile it once to see the finished result
(`Thesis.pdf`), then replace the pieces with your own.

It was written for the Ph.D. in Economics at the **Geneva School of Economics and
Management (GSEM, University of Geneva)** and is pre-filled with that institution, but
nothing in it is field-specific: change the metadata (section 4.1) to use it elsewhere.

---

## 1. What you need

| To... | You need |
|---|---|
| Compile the thesis | A TeX distribution: [MiKTeX](https://miktex.org/) (Windows), [MacTeX](https://www.tug.org/mactex/) (macOS), [TeX Live](https://www.tug.org/texlive/) (Linux) — **or** just an [Overleaf](https://www.overleaf.com/) account |
| Regenerate the fake figures/tables (optional) | Python 3 with `numpy` and `matplotlib` |

All LaTeX packages used are standard (`natbib`, `chapterbib`, `graphicx`, `subcaption`,
`pdflscape`, `lipsum`, ...). MiKTeX installs missing ones automatically on first compile.

## 2. Quick start

### Option A — Overleaf (no installation)
1. Download this repository as a ZIP (green **Code** button → **Download ZIP**).
2. On Overleaf: **New Project → Upload Project** → choose the ZIP.
3. In the project menu make sure **Main document = `Thesis.tex`** and **Compiler = pdfLaTeX**.
4. Click **Recompile**. Overleaf runs BibTeX for every chapter automatically.

### Option B — On your computer with `latexmk` (recommended)
From the repository folder:

```powershell
latexmk -pdf Thesis.tex
```

`latexmk` figures out how many times to run `pdflatex` and runs `bibtex` once per chapter.
Clean up auxiliary files with `latexmk -c`.

### Option C — By hand (if you don't have `latexmk`)
Because each chapter has its own bibliography, BibTeX must be run on **each chapter's
`.aux` file**, not on `Thesis.aux`:

```powershell
pdflatex Thesis
bibtex Chapter1
bibtex Chapter2
bibtex Chapter3
pdflatex Thesis
pdflatex Thesis
```

### Option D — VS Code
Install the **LaTeX Workshop** extension, open `Thesis.tex` and use the
*"latexmk"* recipe (the default one). Build with `Ctrl+Alt+B`.

## 3. How the files are organized

```
Thesis.tex              Main file: packages, layout, metadata, macros, order of everything
biblio.bib              ONE shared BibTeX database; each chapter prints only what it cites

MainBody/               Front matter
  titlepage.tex           title page (uses the metadata in Thesis.tex)
  committee.tex           supervisors and committee
  AbstractEN.tex          preface / abstract
  AbstractFR.tex          abstract in a second language (delete if not required)
  quote.tex               optional epigraph
  Thanksto.tex            acknowledgements

Chapter1.tex            Chapter "wrapper": title, authors, abstract, references
Chapter1_text.tex       The paper itself (sections, figures, tables)
Abstract_Ch1.tex        The chapter's abstract
Ch1_Acknowledgments.tex Paper-specific thanks, at the bottom of the chapter's first page
Chapter1/figures/       Figures of chapter 1 (.png, .pdf, .jpg)
Chapter1/tables/        Tables of chapter 1 (.tex files, e.g. from esttab)
Appendix1.tex           Appendix to chapter 1
...                     (same for chapters 2 and 3)

scripts/make_placeholders.py   Generates the fake figures and tables
```

The three example chapters show different situations:

| Chapter | Shows |
|---|---|
| 1 | Single-author job market paper, paper-specific acknowledgements, equations, summary-stats and regression tables, side-by-side sub-figures, a **landscape** table |
| 2 | Short co-authored published paper, transition-matrix heatmap, small regression table |
| 3 | Co-authored paper, numbered list, a full-width map, a **2×2 grid** of sub-figures, figure/table without the helper macros |

## 4. Making it yours — step by step

### 4.1 Title, name, university
Edit the **Metadata** block in `Thesis.tex`:

```latex
\newcommand{\disstitle}{Essays in Lorem Ipsum Economics}
\newcommand{\dissauthor}{Jane Doe}
\newcommand{\dissdate}{Month Year}
\newcommand{\dissuniversity}{University of Geneva}
\newcommand{\dissschool}{Geneva School of Economics and Management}
\newcommand{\dissdegree}{Ph.D. in Economics}
```

These are reused on the title page, in the abstracts and in the chapter author blocks.
Then fill in the names in `MainBody/titlepage.tex` and `MainBody/committee.tex`.

> Check your university's formal requirements (title page wording, margins, line
> spacing, required abstract languages). Page layout is set in the `\geometry{...}` block
> and by `\onehalfspacing` in `Thesis.tex`.

### 4.2 Writing a chapter
For each chapter:
1. Set the chapter title in `ChapterN.tex` (`\newcommand{\firstchtitle}{...}`), and the
   authors and affiliations in the `tabular` below it.
2. Put the abstract in `Abstract_ChN.tex` / `AbstractN.tex`.
3. Write the paper in `ChapterN_text.tex`. If you already have the paper as a standalone
   `.tex` file, paste **only what is between `\begin{document}` and the bibliography**
   (sections, figures, tables). Remove `\maketitle`, `\begin{abstract}`, and
   `\bibliography{...}` — the wrapper takes care of those.
4. Put figures in `ChapterN/figures/` and tables in `ChapterN/tables/`.

**Avoid duplicate labels across chapters.** Papers written separately often all have
`\label{tab:main}` or `\label{sec:intro}`. Prefix them per chapter (`tab:ch1_main`,
`sec:ch2_intro`, ...) as done in the template, or cross-references will point to the wrong
chapter.

Each chapter starts like a paper (title block, no big "Chapter 1" page) because the
wrappers use `\refstepcounter{chapter}` instead of `\chapter{}`. Sections are still
numbered 1.1, 1.2, ... and appear in the table of contents.

### 4.3 Figures
Each chapter sets its own figure folder at the top of `ChapterN.tex`:

```latex
\graphicspath{{Chapter1/figures/}}
```

so you only write the file name. The `\myfigure` macro gives every figure the same look
(caption on top, note underneath):

```latex
\myfigure
{.8}                      % figure width, as a share of the text width
{.8}                      % width of caption and note
{Event Study}             % caption (also shown in the List of Figures)
{fig:ch1_eventstudy}      % label, for \ref{fig:ch1_eventstudy}
{fig_eventstudy.pdf}      % file name inside ChapterN/figures/
{Point estimates and 95\% confidence intervals.}   % note
```

For two or four panels, use the `subfigure` examples in `Chapter1_text.tex` and
`Chapter3_text.tex`. Prefer **PDF** (vector) figures for charts; use PNG at 200+ dpi for
maps and images.

### 4.4 Tables
Tables are kept as separate `.tex` files containing **just the `tabular`** (no `table`
environment), which is what Stata's `esttab`/`estout` writes by default. The `\mytable`
macro wraps it, scales it and adds caption and note:

```latex
\mytable
{0.85}                        % table width, as a share of the text width
{0.85}                        % width of caption and note
{Main Results}                % title
{tab:ch1_main}                % label
{\tablepath/main_results.tex} % file (\tablepath = ChapterN/tables, set per chapter)
{Standard errors in parentheses. * p<0.10, ** p<0.05, *** p<0.01.}   % note
```

Exporting a compatible table:

* **Stata**
  ```stata
  esttab m1 m2 m3 using "Chapter1/tables/main_results.tex", replace ///
      booktabs se label star(* 0.10 ** 0.05 *** 0.01)
  ```
* **R** — export only the tabular, e.g. `kableExtra`/`modelsummary` to LaTeX and delete
  the surrounding `\begin{table}` ... `\end{table}` lines, or use `fixest::etable(..., tex = TRUE)`
  and keep only the `tabular` part.
* **Python** — `DataFrame.to_latex()` or `stargazer` (again, keep only the `tabular`).

Re-running your analysis overwrites the `.tex` file, and the thesis picks up the new
numbers on the next compile — no copy-pasting of results.

**Wide tables**: wrap `\mytable{...}` in `\begin{landscape} ... \end{landscape}` (see
Table 1.3 in Chapter 1).

### 4.5 Bibliography
* Add all references to `biblio.bib` (export BibTeX from Zotero, Mendeley, Google Scholar...).
* Cite with `\citet{key}` → *Author (2020)* and `\citep{key}` → *(Author, 2020)*.
* Each chapter prints **only the references it cites**, at its end (`chapterbib`).
* Style: `apalike` (author–year). To change it, edit `\bibliographystyle{...}` in each
  `ChapterN.tex`. For a journal style, put its `.bst` file in the main folder and use its
  name (e.g. `\bibliographystyle{aea}`).

> ⚠️ **Citations in the appendices** (`AppendixN.tex`) show up as **[?]**, because the
> appendices sit outside the `\include`d chapter files and have no bibliography of their
> own. Either cite in the chapter text, or move the appendix into the chapter (just before
> its `\section{References}`) if you need citations there.

### 4.6 Adding or removing a chapter
* **Remove**: delete the `\include{ChapterN}` line and the matching appendix block in
  `Thesis.tex`.
* **Add a 4th chapter**: copy `Chapter3.tex` → `Chapter4.tex` and `Chapter3_text.tex` →
  `Chapter4_text.tex`, create `Chapter4/figures` and `Chapter4/tables`, then in
  `Chapter4.tex` update the paths, rename the title macro (e.g. `\fourthchtitle`, everywhere
  in the file — each title macro must have a unique name) and the "Chapter 3" headers for the
  List of Figures/Tables. Finally add `\include{Chapter4}` in `Thesis.tex`. With `latexmk`
  or Overleaf nothing else changes; by hand, also run `bibtex Chapter4`.

### 4.7 Appendices
After `\appendix`, chapters are lettered (A, B, C). Each appendix file starts by
re-setting `\graphicspath` and `\tablepath` to the folders of its chapter.

## 5. Tips

* **Compile one chapter at a time** while writing: uncomment
  `\includeonly{Chapter2}` in `Thesis.tex`. Page numbers and references to other chapters
  are kept from the last full compile.
* **Delete `\usepackage{lipsum}`** once all placeholder text is gone; LaTeX will then
  complain about any `\lipsum` you forgot.
* The fake figures and tables can be regenerated with
  `python scripts/make_placeholders.py`. You can delete the script (and `scripts/`) once you
  have your own material.
* Put the thesis under version control (Git) and commit often — it's the best backup.

## 6. Troubleshooting

| Problem | Fix |
|---|---|
| References show as **[?]** in a chapter | BibTeX wasn't run on that chapter: use `latexmk`, or run `bibtex ChapterN` then `pdflatex` twice |
| References show as **[?]** in an appendix | See the note in 4.5 |
| A `\ref` points to the wrong chapter | Two chapters use the same `\label`; give them unique names |
| `File 'xyz.png' not found` | The file is not in that chapter's `figures/` folder, or the `\graphicspath` at the top of the chapter/appendix is wrong |
| `Command \...chtitle already defined` | You copied a chapter wrapper; give its title macro a new name |
| Overleaf shows an old bibliography | Menu → **Logs and output files → Clear cached files**, then recompile |
