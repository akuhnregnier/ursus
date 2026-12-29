# 2-1 / bci


**1. Bash** 
````
git status --short; grep -rnE "\* (101|2001|100|2000)\b|max_length=(100|2000)\b" tests mealie/schema | head -20; grep -n "Tests: none" docs/product/*.md | head -5
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (473.7KB). Full output saved to: /root/.claude/projects/-work-mealie/c752c514-1310-4b3a-8796-2f7be0b411b2/tool-results/bxygn01aa.txt

Preview (first 2KB):
tests/data/html/nutty-umami-noodles-with-scallion-brown-butter-and-snow-peas-recipe.html:1:<!DOCTYPE html><html lang="en-US"> <head> <meta http-equiv="Content-Type" content="text/html; charset=UTF-8"/> <title>Nutty Umami Noodles With Scallion Brown Butter and Snow Peas Recipe | Bon Appétit </title> <meta content="IE=edge" http-equiv="X-UA-Compatible"/> <meta name="msapplication-tap-highlight" content="no"/> <meta name="viewport" content="width=device-width, initial-scale=1"/> <meta name="referrer" content="no-referrer-when-downgrade"/> <meta name="author" content="Condé Nast"/> <meta name="copyright" content="Copyright (c) Condé Nast 2022"/> <meta name="description" content="Brown butter and savory oyster sauce make a flavor duo so beautiful we&#39;re wondering what took us so long to combine them."/> <meta name="id" content="625eb968d2dd9946d391d0e8"/> <meta name="keywords" content="dinner,main,vegetarian,easy,quick,weeknight meals,sauté,pea,noodle,udon noodle,ramen noodle"/> <meta name="news_keywords" content="dinner,main,vegetarian,easy,quick,weeknight meals,sauté,pea,noodle,udon noodle,ramen noodle"/> <meta name="robots" content="index, follow, max-image-preview:large"/> <meta name="content-type" content="recipe"/> <meta name="parsely-post-id" content="625eb968d2dd9946d391d0e8"/> <meta name="parsely-metadata" content='{"description":"Brown butter and savory oyster sauce make a flavor duo so beautiful we&#39;re wondering what took us so long to combine them.","image-16-9":"https://assets.bonappetit.com/photos/625def3e989fa4e14e8195db/16:9/w_1000,c_limit/0418-snow-pea-noodles-lede.jpg","image-1-1":"https://assets.bonappetit.com/photos/625def3e989fa4e14e8195db/1:1/w_1000,c_limit/0418-snow-pea-noodles-lede.jpg"}'/> <meta property="og:description" content="Brown butter and savory oyster sauce make a flavor duo so beautiful we&#39;re wondering what took us so long to combine them."/> <meta property="og:image" content="https://assets.bonappetit.com/photos/625def3e989fa
...
</persisted-output>
````
</details>

**2. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p = Path("docs/product/general.md")
s = p.read_text()
old = "also where an older field of the same kind takes more.\n"
assert s.count(old) == 1
t = "../../tests/integration_tests/user_recipe_tests/"
p.write_text(s.replace(old, old + f"\nTests: [test_comment_length_limit]({t}test_recipe_comments.py), [test_answer_text_limits]({t}test_recipe_comment_replies.py)\n"))
EOF
git diff --stat && git commit -qam "docs: name the tests behind the comment exception to the text limit
````
<details><summary>result, 64 chars</summary>

````
 docs/product/general.md | 2 ++
 1 file changed, 2 insertions(+)
````
</details>

I added a `Tests:` line to the text-length rule in `docs/product/general.md` and committed it. It names `test_comment_length_limit` and `test_answer_text_limits`, which cover the 5000-character exception for comments and answers, not the general 100/2000 limits for fields added later; I didn't rerun tests or CI for this docs-only change.
