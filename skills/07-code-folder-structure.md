---
title: Preparing code: yours or inherited
channel: arithmetic
tier: year 1
milestone: M2
time: 6 hours
prerequisites: 06-git-github
submit_as: repo URL plus the change paragraph, the formulation-to-code map and the assumptions list
artifact: A **repo URL** plus **one paragraph** on what you changed and what you deliberately left alone, a **formulation-to-code map**, a list of what the code **assumes** that the formulation does not say, the **decisions log** with your lines in it, and the **two places** you found the standard stricter than Wilson et al.
---

## Why this exists

"I cannot reproduce my own Chapter 3" is the concrete failure this prevents, and it has a
specific mechanism: processed data overwrote raw data, or a script's output became its own
input, and now there is no path back to the numbers in the draft. It surfaces at the worst
possible moment — during revisions, under a deadline, when the person who could explain the
directory is you eight months ago.

Most students here do not start from an empty folder. They start from a model someone else built
and validated: an advisor's, a graduated student's, a published one. That is a real head start,
and it hides a quieter version of the same failure. The code runs and the numbers come out, but
nobody has checked that **the code is the model the paper describes.** A constraint written in
the paper and never implemented, a solver default that overrides a stated assumption, a
parameter hardcoded for one case study: all of these run without error, and they stay invisible
until a reviewer asks, or until you change something and the result moves in a way you cannot
explain.

The skill is the same whether you wrote the code or inherited it: get it to a state where every
output traces back to an input, and where you can say what it assumes. Only the starting point
differs.

## External material

Wilson et al., ["Good Enough Practices in Scientific
Computing"](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005510),
PLOS Computational Biology 2017 — section 3, project organisation. This is the paper behind the
Carpentries lesson. It is genuinely good and the standard's Part 1 is close to a strict superset
of it.

## Governing part

**Part 1** and **Archetype A**, plus the decisions log in **Part 2c**. If your project captures
raw measurements, **Archetype F** as well.

## The mechanic

Work on the repository your chapter actually depends on, whether you built it or inherited it.
Not a copy, not a sample.

1. **Bring it to the archetype.** If you built it, restructure it. If you inherited it and it
   already follows the archetype, audit it against the archetype and fix what does not. Either
   way, write down what you changed **and what you deliberately left alone, and why.** Leaving a
   working, validated model alone is often the right call, but it has to be a decision, not a
   default. On inherited code, change nothing that moves a validated result without telling the
   person who validated it.
2. **Map the formulation to the code.** Take the method as the paper or its documentation states
   it: every equation, constraint, objective term or processing step. For each one, give the file
   and line that implements it. Anything in the paper with no line is a finding. So is anything
   in the code with no equation.
3. **List what the code assumes that the formulation does not say.** Hardcoded values, solver
   defaults, units, a time step, a boundary fixed for one case study. For each, say where it is
   and whether it should be a stated parameter.
4. **Read the decisions log, then add to it.** The standard keeps a project's design decisions
   in `DECISIONS.md` at the repository root, one line each:
   `YYYY-MM-DD — <decision> — <why, one clause> — <who decided>`. On inherited code, read it
   before you change anything: it is where you find out which of the things that look wrong
   were chosen on purpose. If there is no log, that is a finding; start one from the standard's
   `templates/DECISIONS.md`, which also shows the credit and holdback lines the standard asks for. Every decision you
   made in steps 1–3 gets a line: something you changed, something you left alone, an
   assumption you turned into a parameter. Lines are never rewritten; a reversal is a new line
   citing the date of the one it changes. For example:

   ```
   2026-12-11 — Keep the 2023 price series, not 2024 — the 2024 release changed the units mid-series — Surname
   2026-12-14 — Make the discount rate a parameter, default 0.07 — it was hardcoded in two places that disagreed — Surname
   ```
5. **If your project captures raw measurements,** from an instrument, a bench or a field site,
   Archetype F applies on top of A. Each raw file has a sidecar, written at capture, that is its
   run-log entry; the ingest refuses a file that has none; and a test shows it refusing one,
   watched to fail first. *Spreadsheet discipline* teaches what goes in the entry; this step is
   the code that enforces it. If your work captures no measurements, say so and skip it.
6. **Find two places where the standard is stricter than Wilson et al. §3.** State each in one
   sentence, with one sentence on why the extra strictness exists. You are not being asked to
   agree with it; you are being asked to notice it, because a rule you have located yourself is
   one you will follow when nobody is checking.

Two checks that belong to inherited code just as much are taught elsewhere and not repeated here:
reproducing a known result (*Reproducible environments*) and breaking the model on purpose at an
extreme (*Sanity checks and orders of magnitude*).

## Deliverable

Repo URL, plus the paragraph on what you changed and what you left alone, the
formulation-to-code map, the assumptions list, the decisions log, and the two stricter-points.

## Competency check

- [ ] Repo layout matches the archetype
- [ ] Nothing under the raw tier is written by any script (verify, do not assert)
- [ ] README is usable by someone who has never seen the project
- [ ] What you changed, and at least one thing you deliberately left alone, each with a reason
- [ ] Every equation, constraint or step in the formulation mapped to a file and line, with every gap in either direction named
- [ ] At least three assumptions the code makes that the formulation does not state, each located
- [ ] `DECISIONS.md` at the root in the standard's format, with at least three new lines, one of them a decision you made
- [ ] If the project captures measurements: every raw file has a sidecar, and a test shows the ingest refusing a file without one; otherwise, a note that none are captured
- [ ] Two places the standard is stricter than Wilson et al., identified and explained
- [ ] One file whose tier was a judgement call (raw or derived? `src/` or notebook?), with the reason you put it where you did

## Turning it in

Submit it to the **S07 · Preparing code: yours or inherited** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** what you found that you, or whoever wrote the code, had forgotten was there.
- **You hand in:** A **repo URL** plus **one paragraph** on what you changed and what you deliberately left alone, a **formulation-to-code map**, a list of what the code **assumes** that the formulation does not say, the **decisions log** with your lines in it, and the **two places** you found the standard stricter than Wilson et al.
