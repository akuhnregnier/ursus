# 1-1 / 2br


**1. Bash** 
````
git status --short; git diff --stat 55877c15f0 HEAD; git diff 55877c15f0 HEAD -- tests; grep -n "settings" mealie/schema/recipe/recipe.py | head; cat mealie/schema/recipe/recipe_settings.py; grep -rn "recipe_settings" mealie/alembic/versions mealie/db/fixes | head -20; grep -rn "nobody writes\|stops writing" docs; grep -rniE "comment.{0,80}(character|limit|switched off|disabled)" docs/docs README.md | head
````
<details><summary>result, 11235 chars</summary>

````
 .../recipes/comments-ratings-sharing/comments.md   | 15 +++--
 .../recipes/comments-ratings-sharing/general.md    |  4 --
 .../timeline-and-last-made.md                      |  4 ++
 docs/product/cooking/recipes/general.md            |  3 +-
 docs/product/general.md                            |  1 +
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/routes/comments/__init__.py                 | 30 ++++++----
 mealie/schema/recipe/recipe_comments.py            |  3 +-
 .../test_recipe_comment_answers.py                 | 16 +++---
 .../user_recipe_tests/test_recipe_comments.py      | 67 +++++++++++++++++++++-
 10 files changed, 113 insertions(+), 33 deletions(-)
diff --git a/tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py b/tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py
index a02beaf..38597e8 100644
--- a/tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py
+++ b/tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py
@@ -96,7 +96,7 @@ def test_another_household_can_answer(api_client: TestClient, unique_user: TestU
     assert reply_to(api_client, h2_user, comment)["userId"] == str(h2_user.user_id)
 
 
-@pytest.mark.parametrize("text,status", [(None, 422), ("   ", 422), ("a" * 2001, 422), (f"  {'a' * 2000}  ", 201)])
+@pytest.mark.parametrize("text,status", [(None, 422), ("   ", 422), ("a" * 5001, 422), (f"  {'a' * 5000}  ", 201)])
 def test_answer_text_limits(api_client: TestClient, unique_user: TestUser, recipe: dict, text: str, status: int):
     comment = comment_on(api_client, unique_user, recipe)
 
@@ -108,7 +108,7 @@ def test_answer_text_limits(api_client: TestClient, unique_user: TestUser, recip
     if status == 422:
         message = response.json()["detail"]["message"]
         assert "{" not in message
-        assert ("2000" in message) == bool(text and text.strip())
+        assert ("5000" in message) == bool(text and text.strip())
 
 
 def test_no_answers_where_comments_are_switched_off(api_client: TestClient, unique_user: TestUser, recipe: dict):
@@ -158,7 +158,7 @@ def test_changing_an_answer(api_client: TestClient, unique_user: TestUser, h2_us
 
     assert change(h2_user, "theirs").status_code == 403
     assert change(unique_user, " before ").json()["editedAt"] is None
-    assert change(unique_user, "a" * 2001).status_code == 422
+    assert change(unique_user, "a" * 5001).status_code == 422
 
     changed = change(unique_user, "af
... [8735 more characters]
````
</details>

**2. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
def sub(p,a,b):
    p=Path(p); s=p.read_text(); assert s.count(a)==1,(p,a); p.write_text(s.replace(a,b))
sub("docs/product/general.md","Comments and the answers to them are the exception and have at most 5000.\n",
    "Comments and the answers to them are the exception and have a limit of their own, see [Comments](cooking/recipes/comments-ratings-sharing/comments.md).\n")
sub("docs/product/cooking/recipes/comments-ratings-sharing/comments.md","only the recipe's switch stops writing","only the recipe's switch refuses new ones")
t="tests/integration_tests/user_recipe_tests/test_recipe_comments.py"
sub(t,'''    response = api_client.put(url, json={"id": comment["id"], "text": "a" * 5000}, headers=unique_user.token)
    assert response.status_code == 200''','''    # surrounding whitespace doesn't count
    response = api_client.put(url, json={"id": comment["id"], "text": f"  {'a' * 5000}  "}, headers=unique_user.token)
    assert response.status_code == 200''')
sub(t,'''def test_switched_off_comments(''','''def test_longer_stored_comment(api_client: TestClient, unique_recipe: RecipeOut, unique_user: TestUser):
    text = "a" * 6000
    # written past the API, as comments were before there was a limit
    stored = unique_user.repos.comments.create(
        RecipeCommentSave(recipe_id=unique_recipe.id, user_id=unique_user.user_id, text=text)
    )
    url = api_routes.comments_item_id(stored.id)
    assert api_client.get(url, headers=unique_user.token).json()["text"] == text

    response = api_client.put(url, json={"id": str(stored.id), "text": text}, headers=unique_user.token)
    assert response.status_code == 422
    assert api_client.get(url, headers=unique_user.token).json()["text"] == text

    response = api_client.put(url, json={"id": str(stored.id), "text": "shorter"}, headers=unique_user.token)
    assert response.status_code == 200


def test_switched_off_comments(''')
sub(t,"from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut\n","from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut\nfrom mealie.schema.recipe.recipe_comments import RecipeCommentSave\n")
EOF
uv run --frozen ruff format tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -n 3 -p no:logging -o addopts="" tests/integration_tests/user_recipe_tests/test_recipe_comment*.py > /tmp/t.log 2>&1; echo $?; grep -nE "^E |^FAILED|[0-9]+ passed|[0-9]+ failed" /tmp/t.log | tail; git status --short
````
<details><summary>result, 740 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
227 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
12:============================== 38 passed in 9.65s ==============================
 M docs/product/cooking/recipes/comments-ratings-sharing/comments.md
 M docs/product/general.md
 M tests/integration_tests/user_recipe_tests/test_recipe_comments.py
[This command modified 2 files you've previously read: docs/product/cooking/recipes/comments-ratings-sharing/comments.md, docs/product/general.md. Call Read before editing.]
````
</details>

**3. Bash** 
````
cat > /work/handoff/owner.md <<'EOF'
1. "A comment or answer has at most 5000 characters": comments had no limit before, so this newly restricts them; only answers gain room (from 2000).
2. Same entry: the web app shows no error when a save fails and empties the box, so a longer comment typed there is lost (frontend, not changed).
3. Same entry: a longer comment already stored stays readable, but saving it again, even unchanged, needs a text within 5000.
4. "Switching comments off hides them, and only the recipe's switch refuses new ones": the household's switch hides comments in the app but does not refuse new ones.
5. "Names have at most 100 characters, texts at most 2000": comments and answers are now a stated exception.
6. "No length limit on events": timeline messages stay unlimited.
7. To decide: "Where comments are switched off, nobody writes" says nothing people write can be added, yet "Made this stays where comments are off" still takes a written comment into the timeline. Should that be refused too, or should the first rule cover comments only?
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The 5000-character limit was stated both in the product-wide rule and in the comments file, so the product-wide rule now points to the comments entry.","rule":"A rule stands once, in the lowest folder that covers everything it binds.","kind":"record"},
{"what":"The new heading said only the recipe's switch stops writing, although people can still change their own comments there, so it now says it refuses new ones.","rule":"Switched off is switched off: people can still change and delete their own.","kind":"record"},
{"what":"No test covered that a stored comment over the limit stays readable and cannot be saved again unshortened.","rule":"A comment or answer has at most 5000 characters","kind":"test"},
{"what":"No test covered that surrounding whitespace is not counted when a comment or answer is changed.","rule":"A comment or answer has at most 5000 characters","kind":"test"}
]}
EOF
python3 -m json.tool /work/handoff/review.json >/dev/null && git diff docs && git add -A && git commit -q -m "test: cover stored long comments and state the comment limit once

Code: none (the code already does what the record says)
````
<details><summary>result, 1965 chars</summary>

````
diff --git a/docs/product/cooking/recipes/comments-ratings-sharing/comments.md b/docs/product/cooking/recipes/comments-ratings-sharing/comments.md
index 1b1ed26..92dcdb6 100644
--- a/docs/product/cooking/recipes/comments-ratings-sharing/comments.md
+++ b/docs/product/cooking/recipes/comments-ratings-sharing/comments.md
@@ -47,7 +47,7 @@ An answer is changed and deleted like a comment and by the same people.
 When a comment is deleted, also because its author is deleted, its answers move up and are listed as comments of their own (parentId null).
 They still count as answers where nobody is signed in.
 
-### Switching comments off hides them, and only the recipe's switch stops writing
+### Switching comments off hides them, and only the recipe's switch refuses new ones
 
 A new recipe takes the household's setting for disabling comments.
 Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still returns what is there.
diff --git a/docs/product/general.md b/docs/product/general.md
index e715402..d735008 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -34,7 +34,7 @@ Saving an entry without a change is not an action.
 ### Names have at most 100 characters, texts at most 2000
 
 Names and titles that people type have at most 100 characters, longer texts at most 2000.
-Comments and the answers to them are the exception and have at most 5000.
+Comments and the answers to them are the exception and have a limit of their own, see [Comments](cooking/recipes/comments-ratings-sharing/comments.md).
 More is refused with 422, never cut off.
 This holds for every field added from now on, also where an older field of the same kind takes more.
 
c14bb3b test: cover stored long comments and state the comment limit once
612c7e0 feat!: limit comments to 5000 characters and refuse them where switched off
55877c1 fix: close gaps found in the review of the notice board
````
</details>

I reviewed the change and found no bug in the code. I fixed two points in the record and two gaps in the tests, and committed them as `c14bb3b`.

- **Limit stated twice:** the product-wide rule now points to the comments entry instead of repeating 5000.
- **Misleading heading:** it said only the recipe's switch "stops writing", but people can still change their own comments there. It now says the switch refuses new ones.
- **Missing tests:** I added coverage for a stored comment over the limit, and for surrounding spaces not counting when a comment or answer is changed.

The comment tests pass (38, 3 workers) and `ruff format` and `ruff check` are clean. I didn't rerun `mypy` or the other tests, since no product code changed.

One question is still open and is the last line in `/work/handoff/owner.md`. The record says nothing people write can be added where comments are off, but "Made this" still accepts a written comment into the timeline. That behaviour predates this change, so I left both as they were.

The list of corrections is in `/work/handoff/review.json`.
