# 2-1 / br


**1. Bash** 
````
git diff 4f4c31a551 HEAD --stat && grep -rnE "2000|no (maximum )?length|length limit" docs/product | grep -iE "comment|answer|length"; grep -rniE "comment" docs/docs/documentation 2>/dev/null | grep -iE "limit|character|disable|switch" | head; grep -rnE "repos\.comments|RecipeComment\(" mealie --include=*.py; grep -n -B3 -A12 "def create_one\|def create_event" mealie/routes/recipe/timeline_events.py | head -40
````
<details><summary>result, 2085 chars</summary>

````
 docs/product/general.md                            |   2 +-
 .../what-people-add-to-recipes-and-share-lin.md    |  22 +++--
 mealie/routes/comments/__init__.py                 |  27 +++---
 mealie/schema/recipe/recipe_comments.py            |  10 +-
 .../test_recipe_comment_replies.py                 |   6 +-
 .../user_recipe_tests/test_recipe_comments.py      | 104 ++++++++++++++++++++-
 6 files changed, 140 insertions(+), 31 deletions(-)
docs/product/users-and-signing-in.md:362:Names need not be unique and have no length limit, and the number of tokens per user is not limited.
docs/product/what-people-add-to-recipes-and-share-lin.md:41:## Timeline events have no length limit
docs/product/what-people-add-to-recipes-and-share-lin.md:43:The subject and message of a timeline event have no maximum length in the API.
docs/product/shopping-lists.md:266:Creating a list needs no field: the name is optional, may repeat another list's name and has no length limit.
docs/product/cookbooks-and-organizers.md:328:### Organizer and cookbook names have no length limit
mealie/routes/recipe/comments.py:14:        return self.repos.comments.multi_query(
mealie/routes/comments/__init__.py:32:        return self.repos.comments
mealie/db/models/recipe/comment.py:20:class RecipeComment(SqlAlchemyBase, BaseMixins):
mealie/repos/repository_comments.py:39:            comment = RecipeComment(session=self.session, **data.model_dump())
86-        return response
87-
88-    @router.post("", response_model=RecipeTimelineEventOut, status_code=201)
89:    def create_one(self, data: RecipeTimelineEventIn):
90-        data.user_id = self.user.id
91-
92-        recipe = self.group_recipes.get_one(data.recipe_id, "id")
93-        if not recipe:
94-            raise HTTPException(status_code=404, detail="recipe not found")
95-
96-        event_data = data.cast(RecipeTimelineEventCreate)
97-        event = self.mixins.create_one(event_data)
98-
99-        self.publish_event(
100-            event_type=EventTypes.recipe_updated,
101-            document_data=EventRecipeTimelineEventData(
````
</details>

**2. Bash** 
````
cat > /tmp/fix.py <<'EOF'
from pathlib import Path
def sub(f, old, new):
    p = Path(f); s = p.read_text(); assert s.count(old) == 1, old
    p.write_text(s.replace(old, new))
sub("docs/product/what-people-add-to-recipes-and-share-lin.md",
    "and writing where comments are switched off.\n",
    "and adding comments and answers where the recipe has comments switched off.\n")
T = "tests/integration_tests/user_recipe_tests/test_recipe_comments.py"
sub(T, '''        data = random_comment(unique_recipe.id)
        assert api_client.post(api_routes.comments, json=data, headers=unique_user.token).status_code == 201
''', '''        data = random_comment(unique_recipe.id)
        response = api_client.post(api_routes.comments, json=data, headers=unique_user.token)
        assert response.status_code == 201
        url = api_routes.comments_item_id_replies(response.json()["id"])
        assert api_client.post(url, json={"text": "answer"}, headers=unique_user.token).status_code == 201
''')
sub(T, '''    change["text"] = "b" * 5000
    assert api_client.put(url, json=change, headers=unique_user.token).status_code == 200
''', '''    change["text"] = f"  {'b' * 5000}  "
    response = api_client.put(url, json=change, headers=unique_user.token)
    assert response.status_code == 200
    assert response.json()["text"] == "b" * 5000
''')
EOF
python3 /tmp/fix.py && uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests --junitxml=/tmp/j2.xml >/tmp/t2.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j2.xml; uv run --frozen ruff format --check tests mealie; uv run --frozen ruff check tests mealie; uv run --frozen mypy mealie | tail -1
cat > /work/handoff/owner.md <<'EOF'
1. "After submitting" (unchanged entry): the web app now loses a comment over 5000 characters, because the box empties without an error. It also does so if comments were switched off after the page loaded. Decide whether the app should follow.
2. "Where comments are switched off, nobody writes": it says nothing people write can be added, but timeline events, the made-this comment included, are still accepted. This was so before and is unchanged. Decide whether to refuse them or narrow the rule.
3. "Comments and answers have at most 5000 characters": an older, longer comment stays readable, but any change to it must bring it within 5000. Decide whether that is right.
4. "Switching comments off hides them in the app": only the recipe's switch refuses new comments, not the household's, as for answers. Decide whether the household's should too.
5. "Comments and answers have at most 5000 characters": spaces at both ends are not counted, and a refusal is a 422 with a sentence.
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The sentence on exceptions within a group said \"writing\" is excluded where comments are switched off, which also read as covering ratings, share links and timeline events; it now names comments and answers.","rule":"What is added to a recipe r
... [835 more characters]
````
<details><summary>result, 824 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="1" tests="1697" time="28.089" timestamp="2026-12-29T21:10:01.045570+00:00" hostname="vm">
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
3933878 test: cover the household switch and padded changes, narrow one record sentence
e84cf44 feat: allow 5000 characters in comments and refuse new ones where switched off
````
</details>

I reviewed my change and made three small corrections, none to the product code. They're committed as `3933878`, unsigned for the same reason as before.

- **Record:** one sentence said "writing" is excluded where comments are switched off, which could also cover ratings, share links and timeline events. It now says comments and answers.
- **Tests:** the household-switch test now also posts an answer. The length test now changes a comment using 5000 characters with spaces around them.

The user recipe tests (1697) had no failures or errors and 1 skipped, and the format, lint and type checks passed. I didn't rerun the other test folders, since the product code didn't change.

**Still open:** the rule "Where comments are switched off, nobody writes" says nothing people write can be added. Timeline events, including the "made this" comment, are still accepted there. That was already so before this change and the request only covered comments, so I left it for the owner to decide.

The lines for the owner are in `/work/handoff/owner.md`, and the list of corrections is in `/work/handoff/review.json`.
