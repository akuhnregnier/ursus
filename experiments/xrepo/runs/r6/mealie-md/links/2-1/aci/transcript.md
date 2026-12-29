# 2-1 / aci


Most of these are fine as they stand. I'm fixing the ones that show a real gap: one statement that answering made incomplete, missing test links, and `editedAt` on ordinary comments, which no test covers.


**1. Bash** 
````
cat > fix.py <<'EOF'
import re
D = "docs/product/what-people-add-to-recipes-and-share-lin.md"
T = "../../tests/integration_tests/user_recipe_tests/"
R = T + "test_recipe_comment_replies.py"
C = T + "test_recipe_comments.py"
s = open(D).read()

def add(title, *links):
    """Adds test links to the entry with this heading"""
    global s
    start = s.index(f"# {title}\n")
    m = re.compile(r"^##", re.M).search(s, start + 2)
    end = m.start() if m else len(s)
    entry = s[start:end]
    new = ", ".join(f"[{n}]({f})" for n, f in links)
    if "\nTests: " in entry:
        entry = re.sub(r"^(Tests: .*)$", lambda m: f"{m[1]}, {new}", entry, count=1, flags=re.M)
    else:
        entry = entry.rstrip("\n") + f"\n\nTests: {new}\n\n"
    s = s[:start] + entry + s[end:]

add("Comment: a text a user wrote on a recipe", ("test_answer_comment", R))
add("Changing or deleting a comment", ("test_change_answer", R), ("test_delete_answer", R))
add("No length limit on texts", ("test_answer_text_limits", R))
add("Switching comments off hides them in the app only", ("test_no_answer_where_comments_are_disabled", R))
add("Opening a share link shows the recipe", ("test_recipe_holds_no_answers", R))
add("Visitors see commenters", ("test_recipe_holds_no_answers", R))
add("Answer to a new comment", ("test_create_comment", C))
add("Reading one comment", ("test_delete_comment", C), ("test_deleted_comment_leaves_an_empty_place_for_its_answers", R))
add("Deleting a recipe removes its additions", ("test_delete_recipe_with_answers", R))
add("Deleting a user removes their additions", ("test_deleting_a_user_keeps_the_answers_of_others", R))

old = "names the recipe by its id in the body. Only"
assert old in s
s = s.replace(old, "names the recipe by its id in the body; an answer names the comment it answers in the address instead. Only")
add("Recipes are named by id when something is added", ("test_answer_comment", R))
open(D, "w").write(s)

p = "tests/integration_tests/user_recipe_tests/test_recipe_comments.py"
t = open(p).read()
old = '    assert response_data["user"]["fullName"] == unique_user.full_name\n'
assert old in t
t = t.replace(old, old + '    assert response_data["parentId"] is None\n    assert response_data["editedAt"] is None\n', 1)
old = '    assert response_data["text"] == update_data["text"]\n'
assert old in t
t = t.replace(old, old + '    assert response_data["editedAt"].endswith("Z")\n', 1)
open(p, "w").write(t)
EOF
python3 fix.py && rm fix.py && git diff --stat && git diff docs | grep "^[+-]" | cut -c1-200
export PRODUCTION=false; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py 2>&1 | grep -aE "^FAILED|[0-9]+ passed"; uv run --frozen ruff check . && uv run --frozen ruff format --check . 
````
<details><summary>result, 3430 chars</summary>

````
 .../what-people-add-to-recipes-and-share-lin.md    | 24 ++++++++++++++++++----
 .../user_recipe_tests/test_recipe_comments.py      |  3 +++
 2 files changed, 23 insertions(+), 4 deletions(-)
--- a/docs/product/what-people-add-to-recipes-and-share-lin.md
+++ b/docs/product/what-people-add-to-recipes-and-share-lin.md
+Tests: [test_answer_text_limits](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
+
-Adding a comment, a timeline event or a share link names the recipe by its id in the body. Only the rating and favourite calls and the per-recipe comment list take a slug.
+Adding a comment, a timeline event or a share link names the recipe by its id in the body; an answer names the comment it answers in the address instead. Only the rating and favourite calls and the p
+Tests: [test_answer_comment](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
+
-Tests: [test_comment_text_is_trimmed](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_whitespace_only_comment_rejected](../../tests/integration_tests/user_recipe_tests
+Tests: [test_comment_text_is_trimmed](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_whitespace_only_comment_rejected](../../tests/integration_tests/user_recipe_tests
-Tests: [test_update_comment](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_delete_comment](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py)
+Tests: [test_update_comment](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_delete_comment](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), 
+Tests: [test_no_answer_where_comments_are_disabled](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)
+
-Tests: [test_get_recipe_from_token](../../tests/integration_tests/user_recipe_tests/test_recipe_share_tokens.py), [test_shared_recipe_collections_do_not_multiply_query_rows](../../tests/integration_t
+Tests: [test_get_recipe_from_token](../../tests/integration_tests/user_recipe_tests/test_recipe_share_tokens.py), [test_shared_recipe_collections_do_not_multiply_query_rows](../../tests/integration_t
+Tests: [test_create_comment](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py)
+
+Tests: [test_delete_comment](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_deleted_comment_leaves_an_
... [930 more characters]
````
</details>

**2. Bash** 
````
git commit -qam "docs: name the tests behind the changed comment entries

Also says how an answer names what it answers, and tests editedAt and
parentId on comments.
````
<details><summary>result, 63 chars</summary>

````
659249a docs: name the tests behind the changed comment entries
````
</details>

I added the missing test links, noted that an answer names a comment rather than a recipe, added checks for `parentId` and `editedAt` on ordinary comments, and committed it as `659249a`; the 21 comment tests and ruff pass. I left the other remarks, including the public recipe list, the "Comment calls" intro and the app-only entry without new tests, because those statements still hold.
