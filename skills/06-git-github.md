---
title: Git and GitHub
channel: arithmetic
tier: year 1
milestone: M2
time: 5 hours
prerequisites: none
submit_as: repo URL plus pasted git check-ignore -v output, plus a pull request link
artifact: A **repo URL** plus **pasted `git check-ignore -v` output** — one line per data file and credential path, each showing the rule that matched, and a one-line reason why that path must stay out; plus the link to a **pull request** whose description holds a check run from a fresh clone
---

## Why this exists

**Do this one before anything else in M2.** Git history is permanent. A credential committed
once is compromised even if the next commit removes it, even if you force-push, even if the
repo was private at the time — and the fix is rotating the credential, not amending the commit.
The same holds for anything else you commit: a labmate's unpublished code, data under an
agreement, a draft you would rather nobody saw. Deleting it later removes it from the files, not
from the history, and making a repository public later publishes the whole history, not just
what is in it today.
This lab keeps Gurobi WLS credentials and ERCOT data under use agreements in the same
directories as code. It is the only mistake on this list of twenty-eight that cannot be undone
afterwards, which is why the ordering below is not a suggestion.

## External material

[MIT Missing Semester](https://missing.csail.mit.edu/), lectures 1 (shell) and 6 (version
control). It teaches the fluency the standard presumes — what a commit actually is, why history
is a graph. It is a prerequisite, not a duplicate: it rules on nothing about how your repo must
be laid out.

## Governing part

`GETTING-STARTED.md` in the standard gives the four-step ordering. **Part 1** governs the repo
itself. Read them directly — the ordering is the entire point and a paraphrase of it here would
be exactly the failure Part 0 describes. **Part 0, *What goes on GitHub, and what stays off
public hosts***, decides what belongs in a repository at all; paper drafts, outlines and slides
go to the lab's Google Drive.

## The mechanic

On your actual dissertation code, in this order and no other:

1. Write `.gitignore`.
2. Verify it with `git check-ignore -v <path>` for **every** data file and credential file —
   one invocation per path. The `-v` flag prints which rule matched. No output means no rule
   matched, which means the file is not ignored.
3. Run `git status` and read every line. Anything listed is about to become public forever. A
   draft, outline or slide deck listed there goes to the lab's Google Drive, not into the commit.
4. Only now, the first commit.

Then work normally for at least five commits, with messages that say **why**, not what. `git
diff` already says what. If an agent drafts a message, check that the reason it gives is the real one: a plausible
wrong reason is worse than none.

**Then check it from a fresh clone.** The lab's private repositories get no CI (Part 1, rule 6),
so nothing checks your work for you. **Use Git Bash, not PowerShell, for everything in this
step:** PowerShell's `>` writes a different encoding, and its `bash` is WSL, not Git Bash. From
your repository's root, with the standard cloned beside it:

```bash
git clone https://github.com/sear-labs/code-standard ../code-standard
mkdir -p scripts
git -C ../code-standard show HEAD:templates/check-clean.sh > scripts/check-clean.sh
echo '*.sh text eol=lf' >> .gitattributes
```

Copy the committed script, not a working copy: a Windows checkout has CRLF line endings, and bash
refuses them. The same trap catches any `.sh` you write for Slurm, which is what the
`.gitattributes` line prevents. Then read the script's header comments; they say what it does
and how to set it up, and this lesson does not repeat them.

Put at least one change through a pull request. Before you open or update it, or push straight
to `main`, run `bash scripts/check-clean.sh` and paste its last line of output into the pull
request's description. Mark solver runs and long simulations `@pytest.mark.slow` so the check
skips them. In a Python project, name the lint rules in `pyproject.toml`, starting from the
standard's set (`templates/README.md`) and adding more only after fixing what they find:

```toml
[tool.ruff.lint]
select = ["E4", "E7", "E9", "F"]
```

In an R project, set `TEST_CMD` to your test command. A fresh clone is where you find out what
only worked because of a file on your machine.

## Deliverable

Repo URL plus the pasted `git check-ignore -v` output, and the pull request link.

## Competency check

- [ ] Repo URL resolves
- [ ] `git check-ignore -v` output pasted, showing a matched rule for every data and credential path
- [ ] Searching the full history for your own credential variable names returns nothing
- [ ] At least five commits whose messages state a reason
- [ ] `git status` on a clean checkout is empty
- [ ] No paper drafts, outlines or slides in the current tree; if the history holds any, say so (they are dealt with at publication, Part 0)
- [ ] A pull request whose description holds the last line of `check-clean.sh`'s output, reading PASS, run before it was opened or updated
- [ ] `.gitattributes` sets `*.sh text eol=lf`
- [ ] In a Python project, the lint rules are named under `[tool.ruff.lint] select`
- [ ] For each ignored path, one line on **why** it must stay out (licensed, personal, a credential, regenerable). An agent can write a `.gitignore`; deciding what is sensitive is yours

## Turning it in

Submit it to the **S06 · Git and GitHub** assignment in Canvas. It is its own assignment, worth
50 points: 40 for the competency check above and 10 for the text-box write-up.
**45 or better and you hold the skill permanently**; it does not repeat in a later
semester. Below 45 the points still count toward the course, and you can try the skill
again in a later week. If the work is also part of your week, mention it in that
week's research log as well.

- **In the text box:** what you nearly committed and did not.
- **You hand in:** A **repo URL** plus **pasted `git check-ignore -v` output** — one line per data file and credential path, each showing the rule that matched, and a one-line reason why that path must stay out; plus the link to a **pull request** whose description holds a check run from a fresh clone
