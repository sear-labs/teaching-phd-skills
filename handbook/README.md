# SEAR Lab Research Handbook

Start here.

This is the handbook for research skills in the SEAR Lab at UT Arlington. If you are a new PhD
student, everything you are expected to be able to demonstrate is on this page, with a lesson
behind each one.

---

## How this works

In primary school the key skills are reading, writing and arithmetic. A PhD needs the same three,
at a far higher level.

- **Reading.** You are expected to read the most complicated technical material on Earth, learn
  how to understand it, and critique it.
- **Writing.** You must write about complicated ideas at every level of detail: precise enough
  for experts in your field to critique you on fine points, and plain enough that someone reading
  at a 10th-grade level understands the general concepts.
- **Arithmetic.** The calculations under PhD work are no longer simple arithmetic. They are
  advanced mathematics, computational work and physical experiments.

The course has four kinds of assignment. You are not expected to do all of them, or even most.

| Assignment | Each | Offered | |
|---|---|---|---|
| **Weekly Research Log** | 50 | 15 weeks | 750 |
| **Research Skills**, S01–S28 | 50 | 28 skills | 1,400 |
| **Semester Reflection** | 100 | once | 100 |
| **Presentation** | 100 | once | 100 |

**Aim for 1,000 points.** At the end of the semester the total is what decides pass or fail. A
log every week plus the reflection and the presentation is 950; one skill on top of that is
1,000. Canvas shows a percentage of everything offered, 2,350 points; ignore it and look at your
points.

### The weekly research log (50 points)

One entry a week, about what you actually did. It has five parts, 10 points each:

1. **Reflection** on the week and how it built your reading, writing and arithmetic.
2. **Reading:** an annotated bibliography of what you read this week.
3. **Writing:** samples of what you are writing. Rough drafts are fine.
4. **Arithmetic:** a summary of the experiments you ran, simulations you ran, data you analyzed.
5. **Supporting material:** the files, links, figures and output that back the entry up.

### The skills (50 points each)

Twenty-eight lessons, grouped below into six milestones. Each skill is its own assignment in
Canvas, titled with its number and name (**S06 · Git and GitHub**). Pick one, read the lesson,
do it **on your own dissertation work**, and submit it. It is graded 40 points against the
lesson's competency check and 10 for the text-box write-up.

**45 or better and you hold the skill permanently**; you never repeat it, not this semester and
not in year four. Below 45 the points still count toward the course, and you can try that skill
again in a later week. A milestone is finished when you hold every skill in it. There is no
milestone assignment.

The skill work is often part of your week anyway. If it is, mention it in that week's log too.

Twenty-eight skills take three to four semesters at a steady pace, which puts you finished around
the time you are proposing.

### The semester reflection and the presentation (100 points each)

One reflection at the end of the semester, looking back across your logs and skills: what you
can now do in reading, writing and arithmetic that you could not do when the semester
started, and
what comes next. One presentation of your research to the group.

Every lesson ends with a **Turning it in** section that spells out what goes in the text box and
what to attach for that skill.

### Two rules

1. **Everything is done on your own work.** Your actual thesis repo, your actual draft, your
   actual data. Not a sample.
2. **Where the [lab code standard](https://github.com/sear-labs/code-standard) governs
   something, the lesson cites the Part and stops.** Go read the Part. This is deliberate: a
   summary reads as complete and stops you looking, so you will not find one here.

**Nothing is gated.** The tiers below are advice about a sensible order, not locks. If your
research needs M5 in year one, take M5 in year one.

**Choosing what to do this week?** [**the whole curriculum on one page**](https://sear-labs.github.io/teaching-phd-skills/handbook/curriculum.html) puts all twenty-eight on
one scrollable page — what each is for, what you hand in, and the checklist it is graded
against — so you can compare them without opening twenty-eight files. It is generated from the
lessons, so it cannot go stale.

---

## M1 — The Workbench · *Year 1*

The five surfaces you actually work on, plus the habit that makes all of them safe: checking a
result against something you knew independently.

| Skill | Channel | Turn in as |
|---|---|---|
| [Spreadsheet discipline](../skills/01-spreadsheet-discipline.md) | arithmetic | `.xlsx` plus annotation |
| [Notebooks and AI assistance](../skills/02-notebooks-and-ai.md) | arithmetic | notebook link plus verification table |
| [The command line and a remote machine](../skills/03-command-line.md) | arithmetic | terminal transcript plus retrieved output |
| [LaTeX and Overleaf](../skills/04-latex-overleaf.md) | writing | Overleaf link or zipped TeX source, plus compiled PDF |
| [Sanity checks and orders of magnitude](../skills/05-sanity-checks.md) | arithmetic | text entry |

**Take the command line before M2** — skills 06 and 09 both assume it.

## M2 — Reproducible Code · *Year 1*

The milestone that prevents *"I cannot reproduce my own Chapter 3."* The test at the end is not a
file listing — it is that another student ran your code on their machine and got your number.

**Do [Git and GitHub](../skills/06-git-github.md) first.** Git history is permanent, and a
credential committed once is compromised no matter what you do next. It is the only thing in
these twenty-eight skills that cannot be undone afterwards.

| Skill | Channel | Turn in as |
|---|---|---|
| [Git and GitHub](../skills/06-git-github.md) | arithmetic | repo URL + `git check-ignore -v` output + PR link |
| [Preparing code: yours or inherited](../skills/07-code-folder-structure.md) | arithmetic | repo URL + change paragraph, formulation map, assumptions |
| [Reproducible environments](../skills/08-reproducible-environments.md) | arithmetic | repo URL + partner's signed reproduction log |
| [CLI agents and Claude Code](../skills/09-cli-agents.md) | arithmetic | transcript excerpt + accepted diff |

## M3 — Reading and Reasoning · *Year 1–2*

Evaluating somebody else's argument, finding where the field stops, spotting an inference that
fails, building a claim of your own, and saying it no more strongly than your evidence allows.

> A claim needs reasons and evidence. The link between them is a **warrant**. Warrants are almost
> always unstated — and the unstated warrant is where an argument actually breaks.

### On "critical thinking"

You will be asked whether your training covered this — in interviews, on fellowship
applications, by your own committee. The answer is yes, and the useful version of the answer is
specific, because the phrase on its own means almost nothing and everybody claims it.

This milestone is where it lives, and each skill teaches a different part:

- **Analysis** — taking an argument apart: what is claimed, what is assumed, what is actually shown *(critiquing papers)*
- **Evaluation** — judging whether an inference holds, including when it is fluent and wrong *(logic and its failures)*
- **Synthesis** — putting fifteen papers on one axis to see where the field stops *(gap-finding)*
- **Creative thinking** — generating framings and choosing between them, rather than defaulting to the first one you saw *(gap-finding)*
- **Constructing an argument** — a claim with reasons, evidence, and a warrant you can state *(claim, reason, evidence · saying exactly what you claim)*

Say that instead of the phrase. It is more impressive, and it is true.

| Skill | Channel | Turn in as |
|---|---|---|
| [Reading and critiquing papers](../skills/10-critiquing-papers.md) | reading | 300–500 words in the text box |
| [Literature review and gap-finding](../skills/11-lit-review-gap.md) | reading | three candidate axes, the map, the gap |
| [Logic and its failures](../skills/12-logic-and-fallacies.md) | reading | three worked examples |
| [Claim, reason, evidence](../skills/13-claim-reason-evidence.md) | writing | one page |
| [Saying exactly what you claim](../skills/14-claim-precision.md) | writing | claim-verb audit of a draft and your CV |

## M4 — The Manuscript · *Year 2*

Everything that goes into assembling a document somebody else can read, trust and cite. The
argument itself was M3; this is the artifact that carries it. All five are five passes over the
same draft.

| Skill | Channel | Turn in as |
|---|---|---|
| [IMRAD structure](../skills/15-imrad.md) | writing | Overleaf link or zipped TeX source |
| [Citation verification](../skills/16-citation-verification.md) | reading | table plus updated draft |
| [Research ethics and authorship](../skills/17-ethics-authorship.md) | writing | CRediT statement plus evidence circulated |
| [Figure and table design](../skills/18-figures-tables.md) | writing | PDF: before, after, caption |
| [Accessibility](../skills/19-accessibility.md) | writing | repo URL |

## M5 — The Review Cycle · *Year 3+*

Everything between "the draft is finished" and "it is out in the world." You referee a labmate's
draft and they referee yours; each of you then answers the review you received.

| Skill | Channel | Turn in as |
|---|---|---|
| [Reviewing papers](../skills/20-reviewing-papers.md) | reading | structured referee report |
| [Response to reviewers](../skills/21-response-to-reviewers.md) | writing | PDF response letter |
| [Venue and audience selection](../skills/22-venue-selection.md) | writing | memo plus cover letter or outreach message |
| [Conference talk and poster](../skills/23-talk-poster.md) | writing | slides plus three questions |
| [Defending your work](../skills/24-defending-your-work.md) | writing | three steelmanned objections, delivered live |

**Defending your work does not wait for year 3.** If you are proposing next semester, take it
now — it is the one skill with a hard external deadline attached.

## M6 — Stewardship · *Year 3+*

Four things that outlast you here: a citable deposit, a dataset somebody can still find the terms
for in four years, an idea written well enough to be funded, and a person who learned to do
research because you scoped their first task properly.

| Skill | Channel | Turn in as |
|---|---|---|
| [Deposit and DOI](../skills/25-zenodo.md) | arithmetic | record URL |
| [Research data management](../skills/26-research-data-management.md) | arithmetic | one-page data statement |
| [Proposal writing fragments](../skills/27-proposal-fragments.md) | writing | PDF to the document's page limit |
| [Mentoring and handing off work](../skills/28-mentoring.md) | writing | task brief plus retrospective |

---

## Two pages that are not graded

The twenty-eight skills above are general — true of a PhD in almost any field. These two narrow
from there, and neither is assessed. They differ in *when* you should read them.

[**SEAR Lab Domain Knowledge**](sear-lab-domain-knowledge.md) — **read this in your first week.** The lab's organising
thesis that infrastructure has three layers, the three research areas laid against them, and
which course goes deep on each. Surface level on purpose; the courses are where you learn it.
Almost nothing else here makes sense until you have this.

[**Engineering Research Domain Knowledge**](engineering-research-domain-knowledge.md) — **read this later**, once the domain
has stopped feeling new. Philosophy of science, the normative content of modelling choices,
policy literacy, the history of your field, the economics underneath it. A discount rate is a
claim about how much future people matter; this is the page about that sort of thing.

### And one bonus lesson

[**The model hierarchy: pencil, spreadsheet, simulation**](bonus-model-hierarchy.md) is
optional and belongs to no milestone. Solve the smallest version of your problem by hand,
reproduce it in a spreadsheet, then switch your full model down until it has to agree. It is how
this lab checks a model, including one an AI wrote for you. Best done before you build anything
large; if you do it, it goes in that week's research log.

## If you are brand new

1. Read [**SEAR Lab Domain Knowledge**](sear-lab-domain-knowledge.md). Half an hour, and everything else lands better.
2. Read the [code standard's](https://github.com/sear-labs/code-standard) `GETTING-STARTED.md`.
3. Do [Git and GitHub](../skills/06-git-github.md) before you commit anything, anywhere. The
   ordering in that lesson is the point.
4. Then pick anything from M1 or M2.

## Maintenance

Senior students maintain this. If a lesson is wrong, out of date, or assumes something you did
not have, open a PR — that is the intended path, and the [contributing
notes](../README.md#contributing) say what an exemplar needs before it can go in.
