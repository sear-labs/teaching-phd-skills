#!/usr/bin/env python3
"""Push the curriculum from this repo into a Canvas course.

The repo is the source of truth. Canvas is a delivery copy, regenerated from here.
Edit the Markdown, re-run this, and Canvas catches up. Never edit a generated page in
Canvas directly -- the next run overwrites it.

What it creates
---------------
    1 overview page   the course structure and the 28-skill table, generated from
                      skills/, milestones/ and assignments/ so it cannot drift
    28 skill pages    one lesson package each
    3 companion pages the ungraded domain-knowledge pages, lab then discipline,
                      then the optional bonus lesson
    45 assignments    from assignments/: 15 weekly research logs (50 each), 28 skills
                      S01-S28 (50 each), the semester reflection (100), the
                      presentation (100) -- 2,350 points against a 1,000 target,
                      nothing dropped (Jones, 2026-12-04)
    4 rubrics         one per assignment file, attached to every assignment it covers
    8 modules         Start Here, Weekly Research Log, then M1..M6, each holding its
                      skill pages and skill assignments

Modules are created UNGATED on purpose: no prerequisites, no completion requirements,
no sequential progress. A student picks any skill in any order. Canvas modules default
to linear gating, which would lock a fourth-year student behind an Excel lesson.

Idempotent: matches by title and updates in place, so re-running never duplicates.
A rubric already attached to an assignment is left alone; delete it in Canvas first
if the rubric file changed.

Before 2026-12-04 skills went into WR/WW/WA log slots and six pass/fail milestone
assignments gated them. Any assignment still in the old "Competency Milestones" group
is unpublished on every run.

Publishing
----------
Nothing is published unless you pass --publish. Without it everything is created or
updated invisible to students, which is what you want while drafting.

Usage
-----
    python scripts/push_to_canvas.py --course 289753 --dry-run
    python scripts/push_to_canvas.py --course 289753 --first-due 2027-01-24
    python scripts/push_to_canvas.py --course 289753 --publish

--first-due is optional: the date week 1's log is due (11:59 pm Central); each later
week is seven days on. Without it the weekly logs have no due dates.

Requires
--------
    pandoc on PATH (Markdown -> HTML)
    CANVAS_TOKEN in the environment, or in the Windows user registry.
    The token is never written to this repo. This repo is public.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HOST = "https://uta.instructure.com"
LEGACY_MILESTONE_GROUP = "Competency Milestones"
OVERVIEW_TITLE = "Research Competency Milestones"
TARGET_POINTS = 1000
SUBMIT_TYPES = ["online_text_entry", "online_upload", "online_url"]

# Ungraded companion pages, in the order a student should meet them: the lab's own
# domain first, the wider discipline second, the optional bonus lesson last.
# (file stem, Canvas title)
COMPANION_PAGES = [
    ("sear-lab-domain-knowledge", "SEAR Lab Domain Knowledge"),
    ("engineering-research-domain-knowledge", "Engineering Research Domain Knowledge"),
    ("bonus-model-hierarchy", "Bonus: The Model Hierarchy"),
]

# Titles this curriculum used to publish. Unpublished on every run so a rename does
# not leave the old page live beside the new one -- Canvas has no rename that
# preserves a page, so a retitle always creates a second one.
# Skill pages need no entry here: retire_orphan_skill_pages() already catches any
# "Skill: ..." page whose lesson title changed. This list is for standalone pages only.
SUPERSEDED_PAGES = [
    "What We Don't Grade",
    "What the Model Assumes",
    "Where We Work",
]


# --------------------------------------------------------------------------- token

def get_token():
    """Environment first; fall back to the Windows user registry.

    On this machine a long-lived parent process means os.environ can read empty for a
    variable that is genuinely set. An empty env var is not evidence the token is missing.
    """
    tok = os.environ.get("CANVAS_TOKEN")
    if tok:
        return tok
    if sys.platform == "win32":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                return winreg.QueryValueEx(k, "CANVAS_TOKEN")[0]
        except OSError:
            pass
    sys.exit("CANVAS_TOKEN not found in environment or registry. Set it; do not paste it.")


# ----------------------------------------------------------------------- markdown

def parse_front_matter(text):
    """Return (dict, body). Front matter is simple `key: value` lines, no nesting."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    meta = {}
    for line in text[3:end].strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, text[end + 4:].lstrip()


def md_to_html(md):
    try:
        out = subprocess.run(
            ["pandoc", "--from=gfm", "--to=html", "--wrap=none"],
            input=md, capture_output=True, text=True, encoding="utf-8", check=True,
        )
    except FileNotFoundError:
        sys.exit("pandoc not found on PATH. winget install JohnMacFarlane.Pandoc")
    except subprocess.CalledProcessError as e:
        sys.exit(f"pandoc failed: {e.stderr}")
    return out.stdout.replace("[ ]", "&#9744;")


def load(kind):
    """Load skills/ or milestones/ as [(path, meta, body)], in filename order."""
    out = []
    for f in sorted((REPO / kind).glob("*.md")):
        meta, body = parse_front_matter(f.read_text(encoding="utf-8"))
        out.append((f, meta, body))
    return out


def load_assignment(stem):
    """Read assignments/<stem>.md -> (meta, description_md, rubric).

    The rubric is the '## Rubric' table: | Criterion | Points | What earns full marks |.
    Everything above it is the assignment description.
    """
    meta, body = parse_front_matter(
        (REPO / "assignments" / f"{stem}.md").read_text(encoding="utf-8"))
    desc, _, table = body.partition("## Rubric")
    rubric = []
    for line in table.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[1].isdigit():
            rubric.append((cells[0], int(cells[1]), cells[2]))
    total = sum(p for _, p, _ in rubric)
    if total != int(meta["points"]):
        sys.exit(f"assignments/{stem}.md: rubric totals {total}, points says {meta['points']}")
    return meta, desc.strip(), rubric


# --------------------------------------------------------------------------- api

class Canvas:
    def __init__(self, token, course, dry_run=False, publish=False):
        self.token = token
        self.course = course
        self.dry_run = dry_run
        self.publish = publish
        self._cache = {}

    def _req(self, method, path, payload=None):
        url = f"{HOST}/api/v1/courses/{self.course}{path}"
        data = json.dumps(payload).encode("utf-8") if payload else None
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Authorization", f"Bearer {self.token}")
        if data:
            req.add_header("Content-Type", "application/json; charset=utf-8")
        try:
            with urllib.request.urlopen(req) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            sys.exit(f"{method} {path} -> {e.code}: {e.read().decode('utf-8')[:400]}")

    def get_all(self, path):
        """Paginate. Canvas defaults to 10 per page and silently truncates otherwise."""
        items, page = [], 1
        while True:
            batch = self._req("GET", f"{path}?per_page=100&page={page}")
            if not batch:
                return items
            items.extend(batch)
            if len(batch) < 100:
                return items
            page += 1

    # -- assignment groups --

    def find_group(self, name):
        for g in self.get_all("/assignment_groups"):
            if g["name"] == name:
                return g["id"]
        return None

    def ensure_group(self, name, position):
        gid = self.find_group(name)
        if gid:
            return gid
        if self.dry_run:
            print(f"  [dry-run] would create assignment group {name!r}")
            return None
        g = self._req("POST", "/assignment_groups", {"name": name, "position": position})
        print(f"  created assignment group {name!r} (id={g['id']})")
        return g["id"]

    # -- pages --

    def upsert_page(self, title, body):
        """Create or update; returns the page slug so callers can link to it."""
        # One listing per run: re-reading every page for every upsert made a full run
        # take minutes. New pages are added to the cache as they are created.
        if "pages" not in self._cache:
            self._cache["pages"] = {p["title"]: p for p in self.get_all("/pages")}
        existing = self._cache["pages"]
        payload = {"wiki_page": {
            "title": title, "body": body,
            "published": self.publish, "editing_roles": "teachers",
        }}
        if title in existing:
            slug = existing[title]["url"]
            if self.dry_run:
                print(f"  [dry-run] would UPDATE page {title!r}")
                return slug
            self._req("PUT", f"/pages/{slug}", payload)
            print(f"  page  {'PUB ' if self.publish else '    '} {title}")
            return slug
        if self.dry_run:
            print(f"  [dry-run] would CREATE page {title!r}")
            return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        r = self._req("POST", "/pages", payload)
        existing[title] = r
        print(f"  page  NEW  {title}")
        return r["url"]

    # -- assignments --

    def assignments(self):
        if "assignments" not in self._cache:
            self._cache["assignments"] = {a["name"]: a for a in self.get_all("/assignments")}
        return self._cache["assignments"]

    def upsert_assignment(self, name, body, group_id, points, due_at=None):
        existing = self.assignments()
        payload = {"assignment": {
            "name": name,
            "description": body,
            "submission_types": SUBMIT_TYPES,
            "grading_type": "points",
            "points_possible": points,
            "assignment_group_id": group_id,
            "published": self.publish,
        }}
        if due_at:
            payload["assignment"]["due_at"] = due_at
        if name in existing:
            aid = existing[name]["id"]
            if self.dry_run:
                print(f"  [dry-run] would UPDATE assignment {name!r}")
                return aid
            self._req("PUT", f"/assignments/{aid}", payload)
            print(f"  assn  {'PUB ' if self.publish else '    '} {name}")
            return aid
        if self.dry_run:
            print(f"  [dry-run] would CREATE assignment {name!r}")
            return None
        a = self._req("POST", "/assignments", payload)
        existing[name] = a
        print(f"  assn  NEW  {name}")
        return a["id"]

    # -- rubrics --

    def attach_rubric(self, title, rubric, assignment_ids):
        """Create the rubric once and attach it, for grading, to each assignment.

        An assignment that already has a rubric is skipped, so re-runs do not stack
        copies. Canvas rewrites rubrics on save; read one back in the UI after a run.
        """
        fresh = {a["id"]: a for a in self.get_all("/assignments")}
        # A dry run has no ids for assignments it has not created; count those as todo.
        todo = [i for i in assignment_ids if not fresh.get(i, {}).get("rubric")]
        if self.dry_run:
            if todo:
                print(f"  [dry-run] would attach rubric {title!r} to {len(todo)} assignment(s)")
            return
        if not todo:
            print(f"  rubric      {title}: already attached everywhere")
            return
        criteria = {}
        for n, (crit, pts, full) in enumerate(rubric):
            criteria[str(n)] = {
                "description": crit, "long_description": full, "points": pts,
                "ratings": {"0": {"description": "Full marks", "points": pts},
                            "1": {"description": "Partial", "points": pts // 2},
                            "2": {"description": "Missing", "points": 0}},
            }
        assoc = {"association_type": "Assignment", "use_for_grading": True,
                 "purpose": "grading"}
        r = self._req("POST", "/rubrics", {
            "rubric": {"title": title, "criteria": criteria, "free_form_criterion_comments": True},
            "rubric_association": {**assoc, "association_id": todo[0]},
        })
        rid = r["rubric"]["id"]
        for aid in todo[1:]:
            self._req("POST", "/rubric_associations", {
                "rubric_association": {**assoc, "rubric_id": rid, "association_id": aid}})
        print(f"  rubric NEW  {title} -> {len(todo)} assignment(s)")

    # -- modules --

    def upsert_module(self, name, position, items):
        """items: list of ('Page', slug, title) or ('Assignment', id, title).

        Created ungated: no prerequisites, no completion requirements, no sequential
        progress. Students choose order.
        """
        existing = {m["name"]: m for m in self.get_all("/modules")}
        # Publishing is deliberately NOT set here. Publishing a module also publishes
        # every item in it, so it must happen after stale items are pruned -- otherwise
        # a page being retired gets re-published on its way out.
        payload = {"module": {
            "name": name,
            "position": position,
            "require_sequential_progress": False,
            "prerequisite_module_ids": [],
        }}
        if name in existing:
            mid = existing[name]["id"]
            if self.dry_run:
                print(f"  [dry-run] would UPDATE module {name!r} ({len(items)} items)")
                return
            self._req("PUT", f"/modules/{mid}", payload)
        else:
            if self.dry_run:
                print(f"  [dry-run] would CREATE module {name!r} ({len(items)} items)")
                return
            mid = self._req("POST", "/modules", payload)["id"]

        existing_items = self.get_all(f"/modules/{mid}/items")
        have = {i["title"] for i in existing_items}
        wanted = {t for _, _, t in items}

        added = 0
        for kind, ref, title in items:
            if title in have:
                continue
            item = {"type": kind, "title": title, "indent": 1}
            if kind == "Page":
                item["page_url"] = ref
            else:
                item["content_id"] = ref
            self._req("POST", f"/modules/{mid}/items", {"module_item": item})
            added += 1

        # Prune items that are no longer part of this milestone. Without this, a
        # retired skill stays visible in the module long after its lesson is gone.
        pruned = 0
        for i in existing_items:
            if i["title"] not in wanted:
                self._req("DELETE", f"/modules/{mid}/items/{i['id']}")
                pruned += 1

        # Enforce order. Canvas appends new items, so a skill added to an existing
        # module lands at the end rather than beside its lesson.
        #
        # Setting one item's position makes Canvas shift every other item, so a
        # cached position read before the loop is stale by the second iteration.
        # Re-read each pass and set unconditionally rather than trying to skip
        # items that "already look right" -- they do not stay that way.
        for pos, (_, _, title) in enumerate(items, start=1):
            current = {i["title"]: i for i in self.get_all(f"/modules/{mid}/items")}
            it = current.get(title)
            if it:
                self._req("PUT", f"/modules/{mid}/items/{it['id']}",
                          {"module_item": {"position": pos}})

        # Only now is it safe to publish: the stale items are gone, so publishing
        # cascades onto exactly the content this milestone still owns. Canvas also
        # ignores module[published] on create, so this doubles as that fix.
        self._req("PUT", f"/modules/{mid}", {"module": {"published": self.publish}})

        tail = f", {pruned} removed" if pruned else ""
        print(f"  mod   {'PUB ' if self.publish else '    '} {name}"
              f"  ({len(items)} items, {added} new{tail})")

    # -- retired content --

    def retire_orphan_skill_pages(self, keep_titles):
        """Unpublish skill pages whose lesson file no longer exists.

        Unpublish rather than delete: a retired lesson may be worth reinstating, and
        an unpublished page is already invisible to students.
        """
        orphans = [p for p in self.get_all("/pages")
                   if p["title"].startswith("Skill: ") and p["title"] not in keep_titles]
        for p in orphans:
            if self.dry_run:
                print(f"  [dry-run] would RETIRE page {p['title']!r}")
                continue
            self._req("PUT", f"/pages/{p['url']}",
                      {"wiki_page": {"published": False}})
            print(f"  retired  {p['title']}  (unpublished, not deleted)")
        return len(orphans)

    def retire_pages_by_title(self, titles):
        """Unpublish named pages this curriculum no longer publishes.

        Canvas has no rename that preserves a page, so a retitled page leaves the old
        one live. Listing the dead title here retires it on the next run.
        """
        existing = {p["title"]: p for p in self.get_all("/pages")}
        n = 0
        for t in titles:
            p = existing.get(t)
            if not p or not p["published"]:
                continue
            if self.dry_run:
                print(f"  [dry-run] would RETIRE page {t!r}")
            else:
                self._req("PUT", f"/pages/{p['url']}", {"wiki_page": {"published": False}})
                print(f"  retired  page        {t}")
            n += 1
        return n

    def retire_orphan_milestones(self, keep_names):
        """Unpublish the old milestone gate assignments, and modules left by a rename.

        Since 2026-12-04 a milestone has no assignment, so everything in the legacy
        group goes. Renaming a milestone creates a new module; without this the old one
        stays published and students see the milestone twice.
        """
        n = 0
        group_id = self.find_group(LEGACY_MILESTONE_GROUP)
        for a in self.get_all("/assignments"):
            if group_id and a.get("assignment_group_id") == group_id and a["published"]:
                if self.dry_run:
                    print(f"  [dry-run] would RETIRE assignment {a['name']!r}")
                else:
                    self._req("PUT", f"/assignments/{a['id']}",
                              {"assignment": {"published": False}})
                    print(f"  retired  assignment  {a['name']}")
                n += 1
        for m in self.get_all("/modules"):
            if re.match(r"^M\d+ — ", m["name"]) and m["name"] not in keep_names:
                if self.dry_run:
                    print(f"  [dry-run] would RETIRE module {m['name']!r}")
                else:
                    self._req("PUT", f"/modules/{m['id']}",
                              {"module": {"published": False}})
                    print(f"  retired  module      {m['name']}")
                n += 1
        return n


# ---------------------------------------------------------------- content assembly

def overview_markdown(skills, milestones, slugs, course, offered):
    """Build the course structure and tracking table from the source files.

    offered: [(assignment, points each, how many)], from assignments/.
    """
    by_ms = {}
    for _, meta, _ in skills:
        by_ms.setdefault(meta["milestone"], []).append(meta)

    total = sum(each * n for _, each, n in offered)
    out = [
        "In primary school the key skills are reading, writing and arithmetic. A PhD needs the "
        "same three at a far higher level: reading the most complicated technical material on "
        "Earth and critiquing it; writing for experts and for a general reader alike; and "
        "arithmetic that is now advanced math, computation and physical experiments.",
        "",
        "| Assignment | Points each | Offered | Total |",
        "|---|---|---|---|",
    ]
    out += [f"| {name} | {each} | {n} | {each * n:,} |" for name, each, n in offered]
    out += [
        f"| **All of it** | | | **{total:,}** |",
        "",
        f"**Aim for {TARGET_POINTS:,} points.** You are not expected to do all of these, or even "
        "most. The total at the end of the semester decides pass or fail. Canvas shows a "
        f"percentage of all {total:,} points offered; ignore it and look at your points.",
        "",
        "**Each skill is its own assignment**, titled with its number and name. It is graded 40 "
        "points against the lesson's competency check and 10 for the text-box write-up. "
        "**45 or better and you hold the skill permanently**; it does not repeat in a later "
        "semester. Below 45 the points still count, and you can try again in a later week. "
        "A milestone is finished when you hold every skill in it.",
        "",
        "**Click any skill name below for the full lesson** — why it exists, the external "
        "reading, the mechanic, and the exact checklist it is graded against.",
        "",
        "## Rules",
        "",
        "- **Everything is performed on your own dissertation work.** Not a sample repo, not a "
        "practice paper. Your actual thesis code, your actual draft, your actual data.",
        "- **Where a skill is governed by the lab code standard, the lesson cites the Part and "
        "stops.** Go read the Part. The lesson will not summarise it for you, deliberately — a "
        "summary reads as complete and stops you looking. Standard: "
        "<https://github.com/sear-labs/code-standard>",
        "- **Order is a suggestion, not a gate.** Nothing is locked. If your research needs M5 "
        "in year one, take M5 in year one.",
        "",
        "---",
        "",
    ]

    for _, mmeta, _ in milestones:
        code = mmeta["milestone"]
        out += [
            f"## {code} — {mmeta['title']}",
            "",
            f"*{mmeta['tier']}*",
            "",
            "| Skill | Channel | Turn in as |",
            "|---|---|---|",
        ]
        for s in by_ms.get(code, []):
            link = f"{HOST}/courses/{course}/pages/{slugs[s['title']]}"
            out.append(f"| [{s['title']}]({link}) | {s['channel']} | {s['submit_as']} |")
        out.append("")
    out += [
        "---",
        "",
        "*The full handbook, including everything above, is public at "
        "<https://github.com/sear-labs/teaching-phd-skills>. Every artifact that passes goes "
        "into it, so the student after you starts from where you finished.*",
    ]
    return "\n".join(out)


def skill_header(meta, course, milestone_titles):
    code = meta.get("milestone", "?")
    return (
        f"*Milestone {code} — {milestone_titles.get(code, '')} &middot; "
        f"{meta.get('channel','?')} channel &middot; {meta.get('tier','?')} &middot; "
        f"{meta.get('time','?')}*\n\n"
        f"**Turn in as:** {meta.get('submit_as','see below')}, to the "
        f"**{meta.get('assignment','')}** assignment (50 points)\n\n"
        f"**Prerequisites:** {meta.get('prerequisites','none')}\n\n"
        f"[&larr; Course overview and all skills]"
        f"({HOST}/courses/{course}/pages/research-competency-milestones)\n\n---\n\n"
    )


def skill_assignment_md(code, meta, slug, course, hold_at):
    """The Canvas description for one skill's assignment: a pointer to the lesson."""
    link = f"{HOST}/courses/{course}/pages/{slug}"
    return (
        f"**The lesson:** [{meta['title']}]({link}) — read it first; it holds the mechanic and "
        f"the competency check this is graded against.\n\n"
        f"**You hand in:** {meta.get('artifact') or meta.get('submit_as', 'see the lesson')}\n\n"
        f"Graded out of 50: 40 for the competency check, 10 for the text-box write-up. "
        f"**{hold_at} or better and you hold the skill permanently.** Below that the points "
        f"still count, and you can try again in a later week.\n"
    )


# -------------------------------------------------------------------------- main

def due_dates(first_due, count):
    """Weekly due dates, 11:59 pm America/Chicago, as ISO strings with the right offset
    for each date (the spring semester crosses the daylight-saving change)."""
    if not first_due:
        return [None] * count
    from datetime import datetime, time, timedelta
    from zoneinfo import ZoneInfo
    d0 = datetime.strptime(first_due, "%Y-%m-%d").date()
    tz = ZoneInfo("America/Chicago")
    return [datetime.combine(d0 + timedelta(weeks=i), time(23, 59), tz).isoformat()
            for i in range(count)]


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--course", required=True, help="Canvas course id")
    ap.add_argument("--dry-run", action="store_true", help="show what would change")
    ap.add_argument("--publish", action="store_true",
                    help="publish everything (visible to students)")
    ap.add_argument("--first-due", metavar="YYYY-MM-DD",
                    help="due date of week 1's research log; later weeks follow weekly")
    args = ap.parse_args()

    skills = load("skills")
    milestones = load("milestones")
    milestone_titles = {m["milestone"]: m["title"] for _, m, _ in milestones}
    for f, meta, _ in skills:
        meta["assignment"] = f"S{f.name[:2]} · {meta['title']}"

    weekly, weekly_md, weekly_rubric = load_assignment("weekly-research-log")
    skill_def, _, skill_rubric = load_assignment("research-skill")
    refl, refl_md, refl_rubric = load_assignment("semester-reflection")
    pres, pres_md, pres_rubric = load_assignment("presentation")
    n_weeks = int(weekly["count"])
    offered = [(weekly["title"], int(weekly["points"]), n_weeks),
               ("Research Skills, S01–S28", int(skill_def["points"]), len(skills)),
               (refl["title"], int(refl["points"]), 1),
               (pres["title"], int(pres["points"]), 1)]

    canvas = Canvas(get_token(), args.course, args.dry_run, args.publish)
    print(f"Course {args.course}"
          f"{'  [DRY RUN]' if args.dry_run else ''}"
          f"{'  [PUBLISHING]' if args.publish else '  [unpublished]'}")

    # 0. Retire first, publish second. Unpublishing a Canvas module cascades to the
    # pages it contains -- so a skill that moved between milestones gets knocked down
    # if retirement runs last. Doing it first means the publishing pass repairs it.
    keep_ms = {f"{m['milestone']} — {m['title']}" for _, m, _ in milestones}
    keep_sk = {f"Skill: {m['title']}" for _, m, _ in skills}
    print("\nRetiring superseded content:")
    retired = canvas.retire_orphan_milestones(keep_ms)
    retired += canvas.retire_orphan_skill_pages(keep_sk)
    retired += canvas.retire_pages_by_title(SUPERSEDED_PAGES)
    if not retired:
        print("  (nothing superseded)")

    # 1. Skill pages -- we need their real slugs to link everything else.
    print(f"\nSkill pages ({len(skills)}):")
    slugs = {}
    for _, meta, body in skills:
        title = meta["title"]
        html = md_to_html(skill_header(meta, args.course, milestone_titles) + body)
        slugs[title] = canvas.upsert_page(f"Skill: {title}", html)

    # 2. Overview page, plus the ungraded reading list.
    print("\nStandalone pages:")
    canvas.upsert_page(
        OVERVIEW_TITLE,
        md_to_html(overview_markdown(skills, milestones, slugs, args.course, offered)))

    companions = []
    for stem, title in COMPANION_PAGES:
        f = REPO / "handbook" / f"{stem}.md"
        if not f.exists():
            continue
        body = f.read_text(encoding="utf-8")
        # Drop the leading H1 -- Canvas renders the page title itself.
        body = body.split("\n", 1)[1] if body.startswith("# ") else body
        companions.append((canvas.upsert_page(title, md_to_html(body)), title))

    # 3. Assignments, one group per assignment file.
    print("\nAssignment groups:")
    gid = {d["group"]: canvas.ensure_group(d["group"], n)
           for n, d in enumerate([weekly, skill_def, refl, pres], start=1)}

    print(f"\nWeekly research logs ({n_weeks}):")
    weekly_ids = []
    for n, due in enumerate(due_dates(args.first_due, n_weeks), start=1):
        name = weekly["name_format"].format(n=n)
        weekly_ids.append((canvas.upsert_assignment(
            name, md_to_html(weekly_md), gid[weekly["group"]], int(weekly["points"]), due),
            name))

    print(f"\nSkill assignments ({len(skills)}):")
    skill_ids = {}
    for _, meta, _ in skills:
        md = skill_assignment_md(meta["assignment"], meta, slugs[meta["title"]],
                                 args.course, skill_def["hold_at"])
        skill_ids[meta["title"]] = canvas.upsert_assignment(
            meta["assignment"], md_to_html(md), gid[skill_def["group"]],
            int(skill_def["points"]))

    print("\nReflection and presentation:")
    refl_id = canvas.upsert_assignment(refl["title"], md_to_html(refl_md),
                                       gid[refl["group"]], int(refl["points"]))
    pres_id = canvas.upsert_assignment(pres["title"], md_to_html(pres_md),
                                       gid[pres["group"]], int(pres["points"]))

    print("\nRubrics:")
    canvas.attach_rubric(weekly["title"], weekly_rubric, [i for i, _ in weekly_ids])
    canvas.attach_rubric(skill_def["title"], skill_rubric, list(skill_ids.values()))
    canvas.attach_rubric(refl["title"], refl_rubric, [refl_id])
    canvas.attach_rubric(pres["title"], pres_rubric, [pres_id])

    # 4. Modules -- ungated filing cabinets, appended after the existing ones.
    print("\nModules:")
    base_pos = max([m["position"] for m in canvas.get_all("/modules")] or [0])
    start_items = [("Page", "research-competency-milestones", OVERVIEW_TITLE)]
    start_items += [("Page", slug, title) for slug, title in companions]
    start_items += [("Assignment", i, t) for i, t in
                    [(refl_id, refl["title"]), (pres_id, pres["title"])] if i]
    canvas.upsert_module("Start Here", base_pos + 1, start_items)
    canvas.upsert_module(weekly["title"], base_pos + 2,
                         [("Assignment", i, t) for i, t in weekly_ids if i])
    for n, (_, meta, _) in enumerate(milestones, start=1):
        code = meta["milestone"]
        items = []
        for _, s, _ in skills:
            if s["milestone"] != code:
                continue
            items.append(("Page", slugs[s["title"]], f"Skill: {s['title']}"))
            if skill_ids.get(s["title"]):
                items.append(("Assignment", skill_ids[s["title"]], s["assignment"]))
        canvas.upsert_module(f"{code} — {meta['title']}", base_pos + 2 + n, items)

    if args.publish:
        print("\nPublished. Students can see all of it now.")
    else:
        print("\nUnpublished — students see none of this. Re-run with --publish when ready.")


if __name__ == "__main__":
    main()
