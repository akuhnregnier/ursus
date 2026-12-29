# 2-1 / bci


**1. Bash** 
````
python3 - <<'EOF'
def add(path, before_next, line):
    s=open(path).read()
    assert s.count(before_next)==1,(before_next,s.count(before_next))
    open(path,"w").write(s.replace(before_next, "\n"+line+"\n"+before_next))
c="../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py"
add("docs/product/general.md","\n## Whoever did something is shown", f"Tests: [test_comment_length_limit]({c})")
add("docs/product/what-people-add-to-recipes-and-share-lin.md","\n### What a comment tells about its author", f"Tests: [test_create_comment]({c}), [test_whitespace_only_comment_rejected]({c}), [test_comment_length_limit]({c})")
EOF
python3 -I /tmp/check_docs.py; git diff; git commit -qam "docs: link tests for the comment length rules
````
<details><summary>result, 2361 chars</summary>

````
python3: can't open file '/tmp/check_docs.py': [Errno 2] No such file or directory
diff --git a/docs/product/general.md b/docs/product/general.md
index 96bf389..ccddd5c 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -69,6 +69,8 @@ An action (a POST that does something rather than saves something) that finds no
 
 Names and titles that people type have at most 100 characters, longer texts at most 2000; [comments and answers](what-people-add-to-recipes-and-share-lin.md#how-long-comments-and-events-may-be) have at most 5000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
 
+Tests: [test_comment_length_limit](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py)
+
 ## Whoever did something is shown with id and full name
 
 Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
diff --git a/docs/product/what-people-add-to-recipes-and-share-lin.md b/docs/product/what-people-add-to-recipes-and-share-lin.md
index 823766e..e5e2dfb 100644
--- a/docs/product/what-people-add-to-recipes-and-share-lin.md
+++ b/docs/product/what-people-add-to-recipes-and-share-lin.md
@@ -542,6 +542,8 @@ Signed-in users list, read, write, change and delete comments through the API, a
 
 A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author. A missing recipe id, a text of only whitespace or one that is too long answers 422.
 
+Tests: [test_create_comment](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_whitespace_only_comment_rejected](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_comment_length_limit](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py)
+
 ### What a comment tells about its author
 
 Each returned comment carries the author's user id, username, full name and whether the author is an administrator.
d8c4c84 docs: link tests for the comment length rules
c3a9c4a feat: allow longer comments and refuse new ones where comments are off
````
</details>

I added `Tests:` lines to "Names have at most 100 characters, texts at most 2000" (it covers only the 5000-character comment exception) and "Answer to a new comment", and committed that as a second, docs-only commit without rerunning tests or the link check. I left the other two remarks alone: the entries that refer to "Answering a comment" are still true, and so is the author-or-admin rule, whose test changed only in its length checks.
