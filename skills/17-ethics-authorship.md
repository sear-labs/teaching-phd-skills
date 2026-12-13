---
title: Research ethics and authorship
channel: writing
tier: year 2
milestone: M4
time: 3 hours
prerequisites: none
submit_as: text entry, CRediT-style, plus evidence it was circulated
artifact: **A text-box entry**: everyone who touched the paper, what it builds on and whose that is, the project type, CRediT roles per person with a degree where shared, any AI tools and who directed them, author vs. acknowledgement with reasons, the order, the corresponding author, and the repository's Contributions section — plus proof you circulated it
---

## Why this exists

Authorship disputes happen at submission, which is the one moment when they cannot be resolved
calmly. Everyone has been working for a year on an assumption nobody stated, and the
assumptions do not match. In a three-tier lab this is sharper than usual: an REU student who
ran the sweeps, an MS student who built the data pipeline, and a PhD student who wrote the
paper have genuinely different claims, and none of them are obvious. Writing it down early
costs an hour. Not writing it down costs a relationship.

## External material

The [CRediT taxonomy](https://credit.niso.org/) — fourteen defined contributor roles, and the
standard most journals now ask for directly. The [ICMJE authorship
criteria](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html)
for the four-part test most journals apply; the lab's own test is in the credit module named
below, and where a journal's is stricter, the journal's governs. Both
define terms. Neither resolves your specific case, which is the point of the mechanic.

## Governing part

**Part 1**, *Every repository says who did what*, for the repository's Contributions section,
and its credit module,
[`details/part-01-credit.md`](https://github.com/sear-labs/code-standard/blob/main/details/part-01-credit.md),
for the lab's defaults: the author order, the default roles, and when a student is an author
rather than acknowledged. Read the module; the steps below apply it and do not repeat it. For the
paper, the venue's own contribution statement governs, and the repository must not
contradict it.

## The mechanic

For a paper you are actually working on:

1. List **everyone who has touched it.** Including the undergraduate who ran the sweeps.
   Including the labmate who fixed your solver configuration. The list is longer than you think.
2. **List what the paper builds on.** A model, code or dataset someone else made. Starting from
   someone else's validated model is normal, and your contribution is what you do with it, but
   that is only clear if you have both said, in writing, what is theirs and what is yours.
   Nobody says it early, so both people assume it, and the two assumptions rarely match.
3. **Name the project type.** The credit module defines three, and the type sets the default
   order and the default roles. It is a starting point, not a verdict: work can change type as a
   student makes it their own, so revisit it before submission. Record the type, and any
   departure from the defaults, as a line in the project's `DECISIONS.md` (Part 2c).
4. Map each person to CRediT roles, starting from the module's defaults. Where two or more
   people share a role, give each one's degree: **lead, equal or supporting.** Not percentages: a percentage invites an argument
   about the number, and a degree is something everyone can agree to.
5. **List the AI tools.** A tool holds no CRediT role and is never an author. Work a person
   directed and checked is credited to that person, and the tool's use is disclosed: which
   tool, what it did, who directed and reviewed it. Where the venue has an AI-disclosure policy,
   follow it.
6. **Name the funding,** limited to what the funder permits to be named. Your award's terms say
   what that is; where they permit nothing, leave it out.
7. Decide author versus acknowledgement with the credit module's test, and the venue's where it
   is stricter. Write the reason.
8. State the order, and justify it in one sentence from the project type.
9. Name the corresponding author, as the module directs.
10. **Write it twice.** Once in the venue's own form, which governs the paper. Once as the
    Contributions section that ends the repository's README, which must agree with it. In
    anything public, name a student only with that student's agreement, and never by ID
    number. For example:

    ```
    ## Contributions
    Surname1: Conceptualization (lead), Methodology (equal), Supervision, Funding acquisition.
    Surname2: Software, Formal analysis, Methodology (equal), Writing – original draft.
    AI tools: <assistant> — drafted test scaffolding and refactors; directed and reviewed by Surname2.
    Funding: <as the agreement allows>.
    ```
11. **Send it to all of them.** This step is the assignment. A contribution statement nobody
    has seen is a private opinion.

## Deliverable

The statement, plus evidence it was circulated — a timestamp, a thread, a forwarded message —
and the `DECISIONS.md` line recording the project type, quoted.

## Competency check

- [ ] Every contributor named, including students at other tiers
- [ ] Anything the paper builds on (model, code, data) named, with what is theirs and what is yours
- [ ] Project type named, and recorded in `DECISIONS.md` with any departure from the defaults
- [ ] CRediT roles assigned per person, with lead, equal or supporting wherever a role is shared
- [ ] AI tools named with what each did and who directed and reviewed it; no tool holds a role
- [ ] Funding named only as far as the funder permits
- [ ] Author versus acknowledgement decided by the credit module's test, with a stated reason
- [ ] Order justified in one sentence from the project type
- [ ] Corresponding author named
- [ ] The repository's Contributions section written, agreeing with the paper's statement, with no student named without agreement and no ID numbers
- [ ] Evidence of circulation

## Turning it in

Submit it to the **S17 · Research ethics and authorship** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** who you nearly left off, and why you nearly did.
- **You hand in:** **A text-box entry**: everyone who touched the paper, what it builds on and whose that is, the project type, CRediT roles per person with a degree where shared, any AI tools and who directed them, author vs. acknowledgement with reasons, the order, the corresponding author, and the repository's Contributions section — plus proof you circulated it
