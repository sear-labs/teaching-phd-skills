---
title: CLI agents and Claude Code
channel: arithmetic
tier: year 1
milestone: M2
time: 3 hours
prerequisites: 06-git-github, 02-ai-prompting
submit_as: transcript excerpt plus the accepted diff
artifact: A **transcript excerpt** plus the **diff you accepted**, with your one-sentence task statement timestamped before the session began
---

## Why this exists

An agent with filesystem access is fast, confident, and wrong often enough to matter — and a
research repo is the most expensive place for that combination, because a plausible edit to an
analysis script produces plausible numbers. The skill being assessed is not prompting. It is
**bounding the task and reading the diff**, which are the two things that make the speed safe.

## External material

[Claude Code documentation](https://docs.anthropic.com/en/docs/claude-code). It covers
operation — what the tool can do, how to run it. It does not rule on what a research repo should
let an agent touch, which is a question the standard answers and the documentation cannot.

## Governing part

Whatever governs the files it touches. **Parts 1–2** for `src/`, **Part 3** for `notebooks/`,
and **Part 4** rules on the boundary between them. An agent does not get an exemption from the
Part that governs the directory it is editing.

What the session leaves behind is governed too: the README's **Contributions** section
(Part 1) and the decisions log (Part 2c).

## The mechanic

1. **Write the task in one sentence before you start.** If it takes two sentences, it is two
   tasks and you should do the first one.
2. Work on a branch. Always.
3. **Read every line of the diff before accepting it.** Not skim — read. This is the step people
   skip and it is the entire safeguard.
4. Record what it got wrong. Not what it got right; you will remember that. The failure is the
   data.
5. **Leave the record.** The README's Contributions section gets, or updates, its AI line:
   which tool, what it did, and who directed and reviewed it.

   `AI tools: Claude Code (<model>) — drafted the ingest refactor and its tests; directed and reviewed by Surname.`

   The person who directed and checked the work is credited with it, and the tool is disclosed.
   A tool holds no CRediT role and is never an author. The `Co-Authored-By:` trailer the tool
   adds to commits records provenance, not authorship, and it misses anything you committed by
   hand, so the README line is the project's statement. If the session decided anything about
   the design (a formulation, a data source, a threshold), that decision also gets a line in
   `DECISIONS.md` before the session ends. A transcript lives on one machine and is not a record.

The honest outcome of this exercise is sometimes "it was faster to do it myself." Report that if
it happens — it is a finding about the boundary of the tool, and it is worth more than a success.

## Deliverable

Transcript excerpt plus the diff you accepted.

## Competency check

- [ ] Task stated in one sentence, timestamped before the session
- [ ] Work done on a branch, not the default branch
- [ ] The full diff is shown and was reviewed line by line
- [ ] At least one thing the agent got wrong is recorded
- [ ] The README's AI-tools line names the tool, what it did, and who directed and reviewed it
- [ ] Any design decision made in the session has a line in `DECISIONS.md`, or you state that none was made
- [ ] Whatever check the repo already has (tests, an agreement assertion) still passes after the merge

## Turning it in

Submit it to the **S09 · CLI agents and Claude Code** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** the one-sentence task, what it got wrong, and whether it actually saved time.
- **You hand in:** A **transcript excerpt** plus the **diff you accepted**, with your one-sentence task statement timestamped before the session began
