---
title: LaTeX and Overleaf
channel: writing
tier: year 1
milestone: M1
time: 4 hours
prerequisites: 15-imrad, 16-citation-verification
submit_as: Overleaf link or zipped TeX source, plus compiled PDF
artifact: An **Overleaf share link** or a **zip of the TeX source** (`.tex`, `.bib` and the template's class files), plus the **compiled PDF**, in the official template of the document you are writing toward, zero errors
---

## Why this exists

Submissions stall on formatting, and they stall late — at the point where the science is done
and the only thing between you and a submitted paper is a template you have never opened. The
second failure is quieter: a template is a **contract about length**, and a draft
written in Word at 1.15 spacing has no idea whether it fits. Finding out at submission that you
are four pages over means cutting under deadline, which means cutting badly.

## External material

Overleaf's [Learn LaTeX in 30
minutes](https://www.overleaf.com/learn/latex/Learn_LaTeX_in_30_minutes) — syntax, environments,
compiling. It covers the language. It does not cover official templates or managing a
bibliography at the scale of a real paper, both of which are below.

## Governing part

None for the document itself. Where the draft lives is Part 0, *What goes on GitHub, and what stays off public hosts*: the
lab's Google Drive or Overleaf, not a code repository. On Overleaf, leave its GitHub sync off
for a paper. The code repository points
to the paper once it is published.

## The mechanic

**The skill is TeX, not the editor.** Overleaf compiles in the browser. A local TeX
installation (MiKTeX or TeX Live), with an AI assistant writing and compiling the `.tex` files,
is equivalent and cheaper than Overleaf's paid tiers; zip the folder that compiles to hand it in.

1. **The official template of the document you are writing toward**: a journal's, a
   conference's, or the university's thesis template, downloaded from its source and named in
   your submission. Not a generic article class, not a template from a different venue that looks
   similar. IEEE, Elsevier, and INFORMS classes all differ in ways that matter.
2. **Your own writing** in it, not lorem ipsum — a draft, a proposal section, a chapter
   fragment. It does not have to be finished.
3. **BibTeX exported from your reference manager.** Not typed by hand. Hand-typed entries are
   where citation errors breed, and the citation-verification skill in M4 is where you will go
   looking for them.
4. **Compile with zero errors.** Then read the warnings, which is the step everyone skips.
   Overfull hbox warnings are how you find out a table is wider than the column.
5. Check the page count against the stated limit.

## Deliverable

Overleaf link or zipped TeX source, plus the compiled PDF.

## Competency check

- [ ] The template is the official one for a named journal, conference or thesis
- [ ] Compiles with zero errors
- [ ] Warnings read, and any overfull box in a figure or table resolved
- [ ] Bibliography generated from a `.bib` file, not hand-written
- [ ] Page count stated against the stated limit

## Turning it in

Submit it to the **S04 · LaTeX and Overleaf** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** which template, and how far over or under the limit you landed.
- **You hand in:** An **Overleaf share link** or a **zip of the TeX source** (`.tex`, `.bib` and the template's class files), plus the **compiled PDF**, in the official template of the document you are writing toward, zero errors
