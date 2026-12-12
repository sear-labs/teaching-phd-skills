---
title: Mentoring and handing off work
channel: writing
tier: year 3+
milestone: M6
time: ongoing, plus 2 hours to write up
prerequisites: 07-code-folder-structure
submit_as: task brief plus retrospective
artifact: The **task brief** (definition of done, input and output paths, checkpoint date) plus your **retrospective** naming at least two things you left underspecified, with the mentee's output linked
---

## Why this exists

This lab runs three tiers, so PhD students supervise before anyone has asked whether they can.
The characteristic failure is handing an REU student an **unbounded** task — "look into
battery degradation models" — and reading it as the student's failure ten weeks later when
nothing is finished. It was not. An unbounded task given to someone without the context to bound
it themselves is a supervision failure, and it is entirely preventable by writing three things
down before the handoff.

An undergraduate is the usual case, not the only one. The same brief works for a new MS student,
a research assistant, or a labmate picking up part of your project: anyone you hand a task to who
does not have your context. If no undergraduate is working with you this year, do it with one of
them.

## External material

[CIMER's Entering Mentoring](https://cimerproject.org/entering-mentoring/) curriculum — the
evidence-based standard for research mentor training, and the source most institutional
programmes draw from. It covers the relationship. The mechanic below covers the task, which is
where this specific failure lives.

## Governing part

**Part 1** governs the repo the mentee will be working in — including the ordering in *Git and GitHub*,
which now applies to somebody who has never used git. Their first commit is your responsibility.

## The mechanic

Before the handoff, write:

1. **A definition of done.** Not "understand X" — a thing that exists when it is finished, which
   you would recognise on sight.
2. **A data path.** Exactly where the input is, and where output goes. This is where the
   archetype from *Preparing code: yours or inherited* earns its keep.
3. **A checkpoint date** before the work is due, at which being off track is still recoverable.
   One is the minimum. On anything longer than a few weeks, agree a visible result at short
   intervals: a project that stalls quietly for months costs far more than one that fails early,
   and you are the one who has to notice.

Any design decision you make while bounding the task (a scope cut, a data source, a threshold)
also gets a line in the project's `DECISIONS.md` (Part 2c), so the person you hand it to can see
what was decided, and why, and does not quietly reverse it.

Say at the handoff what credit the work can earn. Whether it makes them an author or an
acknowledgement is decided by the standard's credit module (Part 1,
[`details/part-01-credit.md`](https://github.com/sear-labs/code-standard/blob/main/details/part-01-credit.md)),
and someone who does not know the bar cannot aim for it.

Hand it off. Let them work.

Then the retrospective, which is the graded part: **name at least two things you left
underspecified.** You will find them. Everyone does. The list is the deliverable, because it is
the thing that makes the next handoff better, and it is what goes into the handbook for the
student who supervises after you.

## Deliverable

The task brief plus the retrospective, with the mentee's output linked.

## Competency check

- [ ] Task brief contains a definition of done that names an artifact
- [ ] Input and output paths specified, consistent with the repo archetype
- [ ] A checkpoint date, before the deadline
- [ ] Scope decisions made at the handoff logged in `DECISIONS.md`
- [ ] What credit the work can earn stated at the handoff, against the credit module's test
- [ ] Retrospective names at least two underspecified items
- [ ] The mentee's actual output is linked
- [ ] If they used git, their `.gitignore` was verified before their first commit

## Turning it in

Submit it to the **S28 · Mentoring and handing off work** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** what you thought was obvious and was not.
- **You hand in:** The **task brief** (definition of done, input and output paths, checkpoint date) plus your **retrospective** naming at least two things you left underspecified, with the mentee's output linked
