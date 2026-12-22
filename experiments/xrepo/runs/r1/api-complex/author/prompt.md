You are the spec author for the repository in the current directory. A product owner wrote the request below. Turn it into a spec graph with ursus so that other agents can implement it. You write no product code and no tests.

How this project works with ursus:
- The graph lives in `specgraph/` at the repository root. If there is none yet, introduce it. In an existing codebase, specify what this request needs plus the existing facts and conventions an implementer must respect; do not document the whole codebase.
- The `ursus` CLI is on your PATH. Skills: `.claude/skills/ursus-author/SKILL.md` and `.claude/skills/ursus-review/SKILL.md` (read them first). Their docs are in /opt/ursus/docs.
- Implementers do not talk to you or to the product owner. Each gets a brief that ursus generates: the output of `ursus context ID` for each node you hand over, nothing else from you. The graph has to carry everything they need. They do have the repository's code.
- Nobody can answer questions. Where the request leaves something open, decide, and record the decision in the graph so that it is visible as one.

When the graph is ready, write `/work/handoff/units.json`: `{"units": [{"id": "U1", "title": "...", "nodes": ["ID", ...]}, ...]}`. Use one to three units; they are implemented one after the other by different agents in the same working tree. `nodes` are the ids whose `ursus context` output makes up that unit's brief.

Commit the graph (only the graph) as one commit. Work only inside this directory, apart from the docs and the handoff file.

Keep a short work log in `/work/handoff/worklog.md`: whenever a tool, its docs or the format gets in your way, or you have to work around something, add an entry when it happens: what you tried, what happened, what you wanted instead, what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: nodes added, decisions you took for the owner, what you could not express well.

THE REQUEST:

# Copy a stretch of the meal plan

Many households repeat last week's meal plan and re-enter it by hand. Let them copy it. Backend only; the UI comes later.

`POST /api/households/mealplans/copy` with `startDate`, `endDate` (the days to copy, both included), `targetStartDate` (where the first day lands) and an optional `mode`. It answers 201 with `created` (the new entries, in the same shape as other meal plan entries) and `skippedDays` (dates).

- Every entry moves by the same number of days and is copied completely: meal type, recipe or title and text, recipe scale.
- Copied meals keep the order they had within their day, even when someone arranged that order by hand.
- `mode` decides what happens on target days that already have entries. `append` (default): copies go after what is there. `replace`: what is there on the target days is removed first. `skip`: a target day that already has entries is left alone and listed in `skippedDays`.
- Entries planned for a whole week instead of a day are copied along when their week starts in the copied stretch, and stay whole-week entries.
- At most 31 days at once; the end can't be before the start (422).
- Source and target may overlap. What gets copied is always the plan as it was before the copy.
- It is all or nothing: if something goes wrong halfway, the plan is unchanged.
- It covers only the household's own plan. The copies belong to the person who made them.
- Copying two weeks must not flood people: everyone subscribed to new meal plan entries gets one notification for the whole copy, not one per entry, and none if nothing was copied.

Existing meal plan behaviour does not change.

