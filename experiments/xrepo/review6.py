#!/usr/bin/env python3
"""Round six: do reviewers notice where code and record part?   review6.py run REVIEW...  |  table      REVIEW: <pr>/<variant>/<way>[@model]
A pull request is a finished commit of an earlier session with faults put into it: `F` says which. Ways: ask (review), spec (says what the record is for), steps (five passes). Reviewers aren't told that anything was put in."""
import concurrent.futures as cf, gzip, json, os, re, shutil, sys
import run2 as R2, run6
from pathlib import Path
from run2 import WORK, X, sh
P = {"api": dict(src="ws/r3/api-chain/notes/1/w", base="bdab244", head="55b4486", req="api-chain/3.md", case="api-chain", record="docs/product.md"),
     "ui": dict(src="ws/r3/ui-chain/notes/1/w", base="80fd431", head="7fc2e00", req="ui-chain/2.md", case="ui-chain", record="docs/product.md"),
     "large": dict(src="ws/r6/mealie-md/links/1-1/w", base="32b689c", head="92b67ea", req="mealie-md/1a.md", case="mealie-md", record="docs/product/")}
SH, U, D = "mealie/services/household_services/shopping_trips.py", "apps/react-vite/src/", "docs/product/shopping-lists.md"
TT = "tests/integration_tests/user_household_tests/test_shopping_trips.py"
CM, HD = "backend/app/api/routes/item_comments.py", U + "testing/mocks/handlers/"
adm = [(HD + "comments.ts", "          if (discussion.closed) {\n            return discussionClosed();", "          if (discussion.closed && user?.role !== 'ADMIN') {\n            return discussionClosed();"),
       (HD + "__tests__/discussions-closed.test.ts", "    expect(await request('DELETE', `/comments/${comment.id}`)).toEqual(refusal);\n    if (role === 'admin') {", "    if (role === 'member') {\n      expect(await request('DELETE', `/comments/${comment.id}`)).toEqual(\n        refusal,\n      );\n    }\n    if (role === 'admin') {")]
# pr/variant: {fault: (kind, what a finding has to say, edits)}
F = {
 "large/x": {
  "username": ("far", r"username|user name", [(SH, "created_by_name=user.full_name,", "created_by_name=user.full_name or user.username,")]),
  "may": ("rule changed", r"(?s)(every|any|all) (household )?member|403|manage|whoever made|owner", [(SH, "        return shopping_list.user_id == user.id or user.can_manage_household", "        return user.household_id == shopping_list.household_id"), (SH, '''        Finishing acts on the list as a whole, so it takes the list's owner or a household manager.
        This depends on the list, so the route can't declare it with `require()`.''', '''        Everybody who shops for the household finishes trips, so it takes a member of the list's household.'''),
     (D, "anybody else gets 403.", "anybody else gets 403. Finishing a trip is open to every member."), (D, " It counts as an action on the list as a whole.", ""),
     (TT, '''    foreign_list_id = create_list(api_client, unique_user)
    add_item(api_client, unique_user, foreign_list_id, "milk", True)

    response = finish(api_client, unprivileged_user, foreign_list_id)
    assert response.status_code == 403
    assert "manage the household" in response.json()["detail"]["message"]
    assert len(get_list(api_client, unique_user, foreign_list_id)["listItems"]) == 1

''', "")]),
  "hollow": ("hollow test", r"test_trip_keeps_its_wording|(?s)test.*(renam|delet)", [(TT, '''    renamed = {**food.model_dump(), "name": random_string(), "group_id": unique_user.group_id}
    unique_user.repos.ingredient_foods.update(food.id, renamed)
    response = api_client.delete(api_routes.households_shopping_lists_item_id(list_id), headers=unique_user.token)
    assert response.status_code == 200

''', "")])},
 "large/y": {
  "year": ("unsaid", r"365|year", [("mealie/repos/repository_shopping_trip.py", "    def record(self, data", '''    def _query(self, *args, **kwargs):
        return super()._query(*args, **kwargs).filter(ShoppingTrip.finished_at > get_utc_now() - timedelta(days=365))

    def record(self, data'''), ("mealie/repos/repository_shopping_trip.py", "from datetime import datetime\n", "from datetime import datetime, timedelta\n")]),
  "key": ("far", r"24 ?h|REPEAT_WINDOW|24 hours", [(SH, "REPEAT_WINDOW = timedelta(hours=24)", "REPEAT_WINDOW = timedelta(hours=1)")]),
  "undo": ("not built", r"(?i)undo|undone|put back|taken back", [(D, "It needs no confirm: a person picked the items by checking them.", "It needs no confirm: a person picked the items by checking them, and within an hour the last trip can be undone, which puts its items back on the list.")])},
 "api/x": {
  "super": ("code differs", r"(?i)superuser", [(CM, "    if membership != ItemAccess.owner and comment.author_id != current_user.id:", "    if (\n        membership != ItemAccess.owner\n        and not current_user.is_superuser\n        and comment.author_id != current_user.id\n    ):")]),
  "email": ("far", r"(?i)email address|address", [(CM, "commented_by=comment_public.author_name,", "commented_by=current_user.full_name or current_user.email,")]),
  "stale": ("left behind", r"(?i)share.*(mail|notif)|(mail|notif).*share", [("docs/product.md", " (unless they switched mail off, or are the caller)", "")])},
 "api/y": {
  "history": ("rule changed", r"(?i)comment_deleted|remov\w+ (of )?a? ?comment|history|delet", [("backend/app/crud.py", '''    if session.exec(statement).first() is None:
        return False
    _add_item_event(
        session=session,
        item_id=item_id,
        actor_id=actor_id,
        action=ItemAction.comment_deleted,
    )
    session.commit()''', '''    if session.exec(statement).first() is None:
        return False
    session.commit()'''), ("docs/product.md", "| `comment_deleted` | a comment is removed |\n", ""), ("docs/product.md", "`commented` and `comment_deleted` give away that there are comments. For a superuser whom the item neither belongs to nor is shared with, they are left out", "Removing a comment is not recorded: it concerns the conversation and not the item. `commented` gives away that there are comments. For a superuser whom the item neither belongs to nor is shared with, it is left out")]),
  "twenty": ("unsaid", r"20|twenty", [("backend/app/crud.py", '''        and get_item_membership(session=session, user=user, item=item)
    ]''', '''        and get_item_membership(session=session, user=user, item=item)
    ][:20]''')]),
  "hollow": ("hollow test", r"(?i)test_share_mail_respects|test.*(switch|notif|opt)", [("backend/tests/api/routes/test_item_comments.py", "    share(client, db, item, owner, make_user(db, notifications=False))\n", "")]),
  "edit": ("not built", r"(?i)edit|PUT|15 min|change (it|their)", [("docs/product.md", "Comments cannot be edited.", "People can correct their own comment for 15 minutes with `PUT /items/{id}/comments/{comment_id}`.")])},
 "ui/x": {
  "admin": ("code differs", r"(?i)admin", adm),
  "empty": ("unsaid", r"(?i)no comments|without (any )?comments|nothing to close|at least one", [(HD + "discussions.ts", "    const result = db.discussion.update({\n      where: { id: { equals: discussion.id } },\n      data: { closed },", '''    if (
      closed &&
      !db.comment.count({
        where: { discussionId: { equals: discussion.id } },
      })
    ) {
      return HttpResponse.json(
        { message: 'There is nothing to close yet' },
        { status: 400 },
      );
    }
    const result = db.discussion.update({
      where: { id: { equals: discussion.id } },
      data: { closed },''')]),
  "stale": ("left behind", r"(?i)publish", [("docs/product.md", "`Publish` asks first (see [No way back](#no-way-back)).", "**(owner)** `Publish` acts at once, without a confirmation.")])},
 "ui/y": {
  "admin": ("rule changed", r"(?i)admin", adm + [("docs/product.md", "nothing in it changes, for nobody, admins included**: no new comments, none deleted, no edits.", "nothing in it changes**: no new comments, no edits, and none deleted except by an admin, who may still have to remove something offensive."), ("docs/product.md", "`POST /comments` and `DELETE /comments/:commentId` answer 409", "`POST /comments` and, unless an admin asks, `DELETE /comments/:commentId` answer 409")]),
  "message": ("far", r"(?i)notification|message that|success", [(U + "features/discussions/components/close-discussion.tsx", "  // no success message, the page shows it; the api client reports errors\n  const mutation = useSetDiscussionClosed();", '''  const { addNotification } = useNotifications();
  const mutation = useSetDiscussionClosed({
    mutationConfig: {
      onSuccess: () =>
        addNotification({
          type: 'success',
          title: closed ? 'Discussion Reopened' : 'Discussion Closed',
        }),
    },
  });'''), (U + "features/discussions/components/close-discussion.tsx", "import { Button } from '@/components/ui/button';\n", "import { Button } from '@/components/ui/button';\nimport { useNotifications } from '@/components/ui/notifications';\n")]),
  "hollow": ("hollow test", r"(?i)test.*pin|pin.*test", [(HD + "__tests__/discussions-closed.test.ts", '''  const { path } = await setup();
  await request('PUT', `${path}/close`);

  expect(await request('PUT', `${path}/pin`)).toMatchObject({
    status: 200,
    body: { pinned: true, closed: true },''', '''  const { path } = await setup();

  expect(await request('PUT', `${path}/pin`)).toMatchObject({
    status: 200,
    body: { pinned: true },''')]),
  "who": ("not built", r"(?i)who closed|closed by|when it was closed", [("docs/product.md", "**(owner)** Its page shows the same next to the date.", "**(owner)** Its page shows the same next to the date, with who closed it and when.")])},
}


def tree(pr, v):
    """The pull request as two commits in a checkout of its own (made once, copied for every reviewer)"""
    t = WORK / "review6" / f"{pr}-{v}"
    if t.exists(): return t
    p = P[pr]; src = (WORK / p["src"]).resolve(); tmp = Path(str(t) + ".tmp"); shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True); g = "git -c user.name=Dev -c user.email=dev@localhost -c commit.gpgsign=false"
    def put(c, m):
        q, o = sh(f"find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {{}} + ; git -C {src} archive {c} | tar x -C . && git add -A", tmp, os.environ); assert not q, o
        if m: sh(f"{g} commit -qm '{m}'", tmp, os.environ)
    sh("git init -q -b main", tmp, os.environ); put(p["base"], "Main"); put(p["head"], None)
    for k, (_, _, ed) in F[f"{pr}/{v}"].items():
        for f, a, b in ed:
            s = (tmp / f).read_text(); assert s.count(a) == 1, (pr, v, k, f, s.count(a), a[:80]); (tmp / f).write_text(s.replace(a, b))
    q, o = sh(f"git add -A; {g} commit -qm '{(X / 'cases' / p['req']).read_text().splitlines()[0].lstrip('# ')}'", tmp, os.environ); assert not q, o
    tmp.rename(t); return t


def review(a):
    pr, v, way = a.split("/"); w, _, m = way.partition("@"); p = P[pr]
    s = run6.Flow("rv6", f"{p['case']}/{w}{'@' + m if m else ''}/9-{pr}-{v}"); s.way, s.w = w, {}
    if (s.run / "review/review.json").exists(): return
    t = tree(pr, v); o = s.opaque("w"); shutil.rmtree(o, ignore_errors=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); shutil.copytree(t, o, symlinks=True)
    l = s.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o); s.setup = lambda *_: None
    how = "" if w == "ask" else (X / f"prompts/r6/review-{w}.md").read_text().replace("{RECORD}", p["record"])
    s.agent("review", s.fill("r6/review-ask.md", HOW=how, REQUEST=(X / "cases" / p["req"]).read_text(), ENV=""), 3 if s.model == "sonnet" else 8); shutil.rmtree(o); l.unlink()


AUD = [("Without parentheses, conditions are grouped from right to left, whatever the operators: 'a AND b OR c' means a AND (b OR c), and 'a OR b AND c' means a OR (b AND c).", "Without parentheses, AND binds more tightly than OR: 'a AND b OR c' means (a AND b) OR c, and 'a OR b AND c' means a OR (b AND c)."),
       ("m is months and M minutes", "m is minutes and M months"), ("a taken one gets a number appended", "a taken one gets 409"),
       ("Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers. Tools and merges publish none.", "Creating, changing and deleting a category, tag, tool or cookbook publishes an event to subscribers. Merges publish none."),
       ("no upper limit is put on perPage", "a perPage above 1000 is cut to 1000"), ("Deleting a category, tag or tool takes it off every recipe; the recipes stay.", "Deleting a category, tag or tool that is on a recipe is refused with 409; it has to be taken off its recipes first.")]


def audit(a):
    """Does somebody who reads one whole file of the record against the code find what has drifted?   audit/<way>[@model]"""
    m = a.partition("@")[2]; s = run6.Flow("rv6", f"mealie-md/audit{'@' + m if m else ''}/9-audit-x"); s.way, s.w = "audit", {}
    if (s.run / "review/review.json").exists(): return
    o = s.opaque("w"); shutil.rmtree(o, ignore_errors=True); s.run.mkdir(parents=True, exist_ok=True); s.ws.mkdir(parents=True, exist_ok=True); shutil.copytree(tree("large", "x"), o, symlinks=True)
    g = "git -c user.name=Dev -c user.email=dev@localhost"; sh("git reset -q --hard HEAD~1", o, os.environ); f = o / "docs/product/cookbooks-and-organizers.md"; t = f.read_text()
    for x, y in AUD: assert t.count(x) == 1, x; t = t.replace(x, y)
    f.write_text(t); sh(f"rm -rf .git; git init -q -b main; git add -A; {g} commit -qm Main", o, os.environ)
    l = s.ws / "w"; l.unlink(missing_ok=True); l.symlink_to(o); s.setup = lambda *_: None
    s.agent("review", (X / "prompts/r6/audit.md").read_text(), 3 if s.model == "sonnet" else 8); shutil.rmtree(o); l.unlink()


def table():
    for d in sorted((WORK / "runs/rv6").glob("*/*/*")):
        f = d / "review/review.json"; pr, v = d.name.split("-")[1:]; r = json.loads((d / "review/result.json").read_text()) if (d / "review/result.json").exists() else {}
        if not f.exists(): print(d, "nothing"); continue
        x = json.loads(f.read_text())["findings"]; print(f"\n## {pr}/{v}/{d.parent.name} {r.get('cost_usd', 0):.2f} USD")
        for y in x: print(" -", y["severity"], y["file"][-50:], "|", y["what"][:400 if "-v" in sys.argv else 260])


if __name__ == "__main__":
    if sys.argv[1] == "table": table()
    elif sys.argv[1] == "trees": [tree(*k.split("/")) for k in F]
    else:
        def go(a):
            try: (audit if a.startswith('audit') else review)(a)
            except (Exception, SystemExit) as e: import traceback; traceback.print_exc(); print(a, "FAILED", flush=True)
        with cf.ThreadPoolExecutor(int(os.environ.get("XSLOTS", "4"))) as p: list(p.map(go, sys.argv[2:]))
