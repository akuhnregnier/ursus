# 2-1 / aci


**1. Bash** 
````
cd /work/mealie; git status --short; f=docs/product/what-people-add-to-recipes-and-share-lin.md; grep -n -A8 "^## What is added to a recipe reaches" $f; cd tests/integration_tests/user_recipe_tests; for t in test_user_can_comment_on_other_household test_create_comment_on_recipe_in_other_group test_user_can_rate_recipes_in_other_households test_create_timeline_event; do grep -h -A28 "def $t(" test_recipe_*.py | awk 'NR>1 && /^(def |@)/{exit} {print}'; done
````
<details><summary>result, 4060 chars</summary>

````
255:## What is added to a recipe reaches across the households of its group
256-
257-Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group. A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link. Answering a comment on a recipe of a private household is the exception: only its members can.
258-
259-Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.
260-
261-Tests: [test_user_can_comment_on_other_household](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_create_comment_on_recipe_in_other_group](../../tests/integration_tests/user_recipe_tests/test_recipe_comments.py), [test_user_can_rate_recipes_in_other_households](../../tests/integration_tests/user_recipe_tests/test_recipe_ratings.py), [test_create_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py)
262-
263-## Additions are looked up across households
def test_user_can_comment_on_other_household(api_client: TestClient, unique_recipe: RecipeOut, h2_user: TestUser):
    # Create Comment
    create_data = random_comment(unique_recipe.id)
    response = api_client.post(api_routes.comments, json=create_data, headers=h2_user.token)
    assert response.status_code == 201

    # Delete Comment
    comment_id = response.json()["id"]
    response = api_client.delete(api_routes.comments_item_id(comment_id), headers=h2_user.token)
    assert response.status_code == 200

    # Validate Deletion
    response = api_client.get(api_routes.comments_item_id(comment_id), headers=h2_user.token)

    assert response.status_code == 404


def test_create_comment_on_recipe_in_other_group(
    api_client: TestClient, unique_recipe: RecipeOut, unique_user: TestUser, g2_user: TestUser
):
    response = api_client.post(api_routes.comments, json=random_comment(unique_recipe.id), headers=g2_user.token)
    assert response.status_code == 404

    response = api_client.get(api_routes.recipes_slug_comments(unique_recipe.slug), headers=unique_user.token)
    assert response.status_code == 200
    assert response.json() == []


def test_user_can_rate_recipes_in_other_households(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    response = api_client.post(api_routes.recipes, json={
... [1560 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; sed -i '261s|$|, [test_answer_from_another_household](../../tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py)|' docs/product/what-people-add-to-recipes-and-share-lin.md
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_comment{s,_replies}.py tests/integration_tests/user_recipe_tests/test_recipe_ratings.py tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py > /tmp/t.log 2>&1; echo $?; tail -1 /tmp/t.log; git diff --stat && git commit -qam "docs: link the test for the private household exception
````
<details><summary>result, 180 chars</summary>

````
0
[INFO|init_users|L62] 2026-12-29T14:59:00: Generating Default User
 docs/product/what-people-add-to-recipes-and-share-lin.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
````
</details>

I left the four listed tests unchanged, because what they check (comments, ratings and timeline events across households, and the block between groups) still holds. The entry changed only by its new private-household exception, so I linked `test_answer_from_another_household` to it and committed that; the comment, rating and timeline test files pass.
