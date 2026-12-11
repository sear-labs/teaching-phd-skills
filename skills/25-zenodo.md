---
title: Zenodo deposit
channel: arithmetic
tier: year 3+
milestone: M6
time: 2 hours
prerequisites: 06-git-github, 07-code-folder-structure
submit_as: Zenodo record URL
artifact: A **Zenodo record URL** — a tagged release archived, both DOIs placed where the standard says, and a `CITATION.cff` that parses
---

## Why this exists

A paper that says "code available on request" is a paper whose code will not be available in
four years, because the student has graduated and the laptop is gone. A deposit makes it
citable and permanent.

It is also the cheapest proof of priority you will ever get: a dated, citable record of what you
built and when. Students often want to keep code private until the paper is out, in case someone
takes the idea. Ideas are rarely what gets taken; other groups have them in parallel anyway. What
a timestamped release shows is that you **executed** first, which usually protects the work
better than hiding it.

The part students get wrong is not the deposit — Zenodo's GitHub
integration is close to one click — it is which of the two DOIs goes where, and getting that
backwards means your paper cites a moving target or your citation file pins a snapshot nobody
should be citing.

## External material

[Zenodo's GitHub integration
guide](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content)
for the mechanics of linking a repo and triggering a deposit from a release. [The Turing
Way](https://book.the-turingway.org/reproducible-research/rdm/rdm-persistent.html) on persistent
identifiers for the concepts.

## Governing part

The standard rules on the **version DOI versus concept DOI** distinction, and on what
`CITATION.cff` carries. **This distinction is the entire skill** and is deliberately not
restated here — go and read it before you deposit, not after.

## The mechanic

1. Link the repo to Zenodo.
2. **Tag a release.** The deposit captures the tag, so tag something you would want a stranger to
   run.
3. Collect both DOIs.
4. Put each in the place the standard specifies.
5. Verify `CITATION.cff` parses — GitHub shows a "Cite this repository" button when it does, and
   silently shows nothing when it does not, which is how a broken file goes unnoticed for a year.
   **The licence does not make anyone cite you.** An MIT licence only requires keeping your
   copyright notice in copies of the code. What gets you cited is this file, the DOI, and the
   norm that using someone's work without citing it is plagiarism.

## Deliverable

Zenodo record URL.

## Competency check

- [ ] Record URL resolves and the archive contains the tagged release
- [ ] Both DOIs present and placed per the standard
- [ ] `CITATION.cff` parses — the GitHub "Cite this repository" button appears
- [ ] The paper's data-availability statement cites the correct one of the two
- [ ] One sentence on why the tagged release is the one a stranger should run, and what you left out of it
- [ ] One sentence on when you are releasing relative to the paper, and why then

## Turning it in

Submit it to the **S25 · Zenodo deposit** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** which DOI you would have used in the paper before reading the standard.
- **You hand in:** A **Zenodo record URL** — a tagged release archived, both DOIs placed where the standard says, and a `CITATION.cff` that parses
