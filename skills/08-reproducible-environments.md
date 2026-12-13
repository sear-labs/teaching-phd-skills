---
title: Reproducible environments
channel: arithmetic
tier: year 1
milestone: M2
time: 4 hours (plus your partner's 1 hour)
prerequisites: 07-code-folder-structure
submit_as: repo URL plus your partner's signed reproduction log
artifact: A **repo URL** plus your partner's **reproduction log, signed by them** — what they ran, what broke, what they had to guess, and whether the figure reproduced
---

## Why this exists

There is exactly one test of whether an environment is reproducible, and it is not a file
listing. It is: **a labmate ran it and got your number.** Everything else is a proxy. This lab's
stack makes the proxy especially untrustworthy — Gurobi, CPLEX and GAMS all change behaviour
across versions in ways that move a solution without producing an error, and ReEDS carries its
own version-sensitive assumptions.

## External material

[The Turing Way](https://book.the-turingway.org/reproducible-research/renv), reproducible
environments chapter. It covers the concepts and the tooling landscape well. The standard is
sharper on what specifically has to be recorded, and that specificity is the thing being graded
here — read the standard's dependency rule directly.

## Governing part

The standard's dependency rule. It states what must be recorded and in what combination; this
lesson deliberately does not restate it.

## The mechanic

Pair with another student in the class.

Your partner, **on their own machine**, working from your README alone, reproduces one named
figure from your work. You may not help. You may not be in the room. Any question they have to
ask you is a defect in the README, and it goes in the log.

They write the reproduction log: what they ran, what broke, what they had to guess. They sign it. If the
number differs, that is not automatically a failure — but you must state a tolerance and say
whether the divergence sits inside it. A tolerance chosen after seeing the divergence is not a
tolerance.

Before you hand it over, if your project declares its Python packages with pip
(`requirements.txt` or `pyproject.toml`), run the clean check from the *Git and GitHub* skill
with `--fresh-env`, in Git Bash (Part 1, rule 6). It builds a new environment from only the
packages you declared. In a repository that will never be public, no CI will ever do that for
you. It does not cover a conda `environment.yml` or an R library: there, your partner's run is
the only check, which is one more reason it matters.

## Deliverable

Repo URL plus your partner's signed reproduction log.

## Competency check

- [ ] Partner reproduced the named figure on their own machine, or the divergence is explained
- [ ] Stated tolerance appears before the comparison, not after
- [ ] Solver version and interpreter version both recorded in the repo
- [ ] Every question the partner had to ask is listed as a README defect
- [ ] README updated in response
- [ ] One sentence on why the tolerance is the right size for **this** result: what decision would change if the number moved by more than that

## Turning it in

Submit it to the **S08 · Reproducible environments** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** what your partner could not do without asking you.
- **You hand in:** A **repo URL** plus your partner's **reproduction log, signed by them** — what they ran, what broke, what they had to guess, and whether the figure reproduced
