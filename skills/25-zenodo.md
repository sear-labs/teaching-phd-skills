---
title: Deposit and DOI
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

Public is the lab's default, and holding something back is a named exception (Part 0, *What
goes on GitHub, and what stays off public hosts*). Data that can't be public never goes; whether
anything else is worth protecting is your PI's call. A release is a public disclosure, so these
decisions come before you tag, not after.

The part students get wrong is not the deposit — Zenodo's GitHub
integration is close to one click — it is which of the two DOIs goes where, and getting that
backwards means your paper cites a moving target or your citation file pins a snapshot nobody
should be citing.

The lab deposits code on Zenodo, so the mechanic below uses it, but the skill is any persistent
identifier. A dataset on Dryad or figshare, a preregistration on OSF, a thesis in your
university's repository: each gives you a permanent, citable record, and most have their own
version of the two-DOI distinction (figshare, for instance, adds `.v1`, `.v2` to a base DOI). If
what you are releasing is not code, deposit it where your field expects, and find that
repository's equivalent of the two DOIs before you cite it.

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

1. **Decide what is held back, before anything else.** Go through Part 0's exceptions with your
   PI. Each holdback gets a line in `DECISIONS.md` (Part 2c) saying what and why, never how it
   works. If the repository's history holds drafts, do not rewrite it: tell your PI. A fresh
   repository with clean history is published instead, and creating it and changing visibility
   are the PI's (Part 0). Deposit whichever repository goes public.
2. Link that repository to Zenodo.
3. **Tag a release.** The deposit captures the tag, so tag something you would want a stranger to
   run. If the repository becomes public for this release, restore the push and pull-request
   triggers in its `.github/workflows/ci.yml` (or copy the standard's template), then wait for CI
   to pass on the commit you will tag (Part 5): a deposited version cannot be deleted, only
   superseded.
4. Collect both DOIs.
5. Put each in the place the standard specifies.
6. Verify `CITATION.cff` parses — GitHub shows a "Cite this repository" button when it does, and
   silently shows nothing when it does not, which is how a broken file goes unnoticed for a year.
   **The licence does not make anyone cite you.** An MIT licence only requires keeping your
   copyright notice in copies of the code. What gets you cited is this file, the DOI, and the
   norm that using someone's work without citing it is plagiarism.
   **This file is not the README's Contributions section.** `CITATION.cff` says whom to cite;
   the Contributions section (Part 1) says who did what, and changing one does not change the
   other.

## Deliverable

Zenodo record URL.

## Competency check

- [ ] Record URL resolves and the archive contains the tagged release (or, for a release that is not code, the deposited files)
- [ ] Both DOIs, or the repository's equivalent, present and placed per the standard
- [ ] `CITATION.cff` parses — the GitHub "Cite this repository" button appears
- [ ] The paper's data-availability statement cites the correct one of the two
- [ ] One sentence on why the tagged release is the one a stranger should run, and what you left out of it
- [ ] If the repository was made public for this release, CI passed on the tagged commit before the tag
- [ ] Anything held back has a `DECISIONS.md` line saying what, why and who decided, and nothing about how it works
- [ ] One sentence on when you are releasing relative to the paper, and why then

## Turning it in

Submit it to the **S25 · Deposit and DOI** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** which DOI you would have used in the paper before reading the standard.
- **You hand in:** A **Zenodo record URL** — a tagged release archived, both DOIs placed where the standard says, and a `CITATION.cff` that parses
