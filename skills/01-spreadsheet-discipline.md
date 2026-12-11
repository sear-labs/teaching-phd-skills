---
title: Spreadsheet discipline
channel: arithmetic
tier: year 1
milestone: M1
time: 3 hours
prerequisites: none
submit_as: .xlsx plus the annotation
artifact: An **.xlsx** attached to the entry, plus a text-box write-up: raw sheet nothing writes to, its run-log entry, transform sheet, one pivot, one chart with units, and your line-by-line annotation of the AI-written formula
---

## Why this exists

Spreadsheets are where most lab data first lands and where most silent errors are born: a
formula dragged one row short, a sort that moved one column and not its neighbours, a constant
typed into a cell six months ago that nobody can now explain. Reviewers never see the
spreadsheet — they see the number it produced. And AI is very good at generating Excel formulas,
and equally good at generating ones that are subtly wrong: an absolute reference that should
have been relative, a lookup returning the first match when you needed the exact one. The
formula runs. It produces a number. Nothing announces the error.

The raw sheet has a twin failure upstream of it: data whose origin was never written down. A
measurement saved without its sample, instrument settings and operator can still be analysed,
but it cannot be reproduced or defended, and a run cannot be collected twice. This has already
happened here: a lab result could not be reproduced for a paper because nobody had recorded the
settings it was measured under. The record costs two minutes at capture and is impossible to
rebuild afterwards.

## External material

Microsoft's [Excel training](https://support.microsoft.com/excel) — the XLOOKUP, PivotTable and
named-range lessons. It covers the mechanics of each feature. It says nothing about how a
spreadsheet should be organised when the output is going into a paper, which is the mechanic
below.

## Governing part

None directly. Once the spreadsheet is an input to a repo, the standard's rule on immutable
inputs (Part 1) governs the file. If it holds measurements, **Archetype F** says what its
run-log entry must contain.

## The mechanic

One real dataset from your own work. Not a sample.

**Structure it so every number is traceable.**

1. Raw data on its own sheet, never edited. Not a correction, not a unit change.
   **Beside it, its run-log entry, written when the data arrived**, not reconstructed later.
2. Name the range.
3. Every transformation on a second sheet, referencing the first by name.
4. One pivot answering a question you actually have.
5. One chart with labelled axes and units.

The rule underneath: **any cell a reader cannot trace back to the raw sheet is a number you
cannot defend.** A bare constant inside a formula is the usual way that happens — put it in a
labelled cell and reference it.

**The run-log entry** is the record of where the raw sheet came from. For a measurement, the
standard's Archetype F names the fields: date, operator, sample, instrument, calibration,
conditions, software version, and anything unusual. In a repository it is a sidecar file beside
each raw file; in a workbook, a `log` sheet beside `raw`. It is never edited afterwards: a
correction is a new dated entry naming what it corrects. A measurement:

```yaml
date: 2026-09-08
operator: Surname
sample: BM-045, black mass, lot 3, 2.00 g digested to 50 mL
instrument: ICP-OES, <model>, serial <number>
calibration: five-point standard run 09:10 the same day, R² 0.9996
conditions: 1.2 kW RF power, 12 L/min plasma argon, lab at 22 °C
software: <instrument software and version>
unusual: nebuliser clogged at sample 12; rerun as 12b, both kept
```

Data you downloaded rather than measured needs the same discipline with different fields:

```yaml
date: 2026-09-08            # retrieved
operator: Surname
source: <agency, dataset, URL>
version: file dated 2026-06-12, early release
conditions: downloaded as-is, no filters applied
unusual: two plants listed twice; left in raw, handled in the transform sheet
```

**Then get AI to write something you could not have written yourself** — a nested
`INDEX`/`MATCH`, a dynamic array, a small VBA macro. Before you trust it:

- **Annotate every argument in your own words.** Not the documentation's. If you cannot say what
  an argument does, you do not have the formula, you have a guess that works.
- **Break it on purpose.** Delete a row, add a duplicate key, blank a cell. Write your predicted
  output *before* running it.

Getting the prediction wrong is more useful than getting it right, and you should say so rather
than quietly fixing the note.

## Deliverable

The `.xlsx` plus the annotation and the prediction.

## Competency check

- [ ] Raw sheet exists and no formula writes to it
- [ ] A run-log entry for the raw data, written when it arrived: date, operator, source or instrument, settings or version, anything unusual
- [ ] At least one named range used in a formula
- [ ] No bare numeric constant inside a formula except 0, 1, and documented unit conversions
- [ ] One pivot answering a stated question; one chart with axes labelled and units given
- [ ] An AI-generated formula, with every argument annotated in the student's own words
- [ ] A deliberate break, with the prediction shown before the result

## Turning it in

Submit it to the **S01 · Spreadsheet discipline** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** what you could not have written yourself, whether your prediction held, and one
error the structure caught.
- **You hand in:** An **.xlsx** attached to the entry, plus a text-box write-up: raw sheet nothing writes to, its run-log entry, transform sheet, one pivot, one chart with units, and your line-by-line annotation of the AI-written formula
