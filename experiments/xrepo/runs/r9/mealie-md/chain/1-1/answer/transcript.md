# 1-1 / answer


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md docs/spec/open.md
````
<details><summary>result, 6971 chars</summary>

````
On branch change
nothing to commit, working tree clean
129c5a4 Answer
3333e77 docs(spec): ask whether setting a rating keeps the favourite mark
bf369a7 docs(spec): invitations are removed after 7 days
7dd458a Set rating and favorite the same way for new and existing entries
25ad021 Keep unused invitations for a week instead of four days
b90bb4a feat: copy a cookbook into your own household
551c957 Copying cookbooks
03df834 feat: finish a shopping trip and keep what was bought
README.md
open.md
product
technical
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from 
... [4471 more characters]
````
</details>

**2. Skill** 
````
{
 "skill": "ursus-sync"
}
````
<details><summary>result, 27 chars</summary>

````
Launching skill: ursus-sync
````
</details>

**3. Bash** 
````
git log --format='%h %an %s%n%b' main..HEAD; git merge-base HEAD main origin/main 2>/dev/null; git branch -a; git show 129c5a4 --stat; git show 7dd458a; ls -R docs/spec ci; cat ci/check-spec.sh; grep -rniE "favou?rite|rating|heart" docs/spec --include=*.md
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-mealie/ab662cbc-8bdc-404a-b230-efc065f8bacb/tool-results/b7u3h5g99.txt

Preview (first 2KB):
129c5a4 Dev Answer

3333e77 Dev docs(spec): ask whether setting a rating keeps the favourite mark
The code removes the mark when a request leaves it out, which the spec
rules out. Code and spec are left as they are until the owner answers.

Code: none (question for the owner)

bf369a7 Dev docs(spec): invitations are removed after 7 days
Follows the change that keeps unused invitations for a week. Adds a test
for the clean-up and fixes the formatting of the task.

7dd458a Dev Set rating and favorite the same way for new and existing entries

25ad021 Dev Keep unused invitations for a week instead of four days

* change
  main
commit 129c5a44f439f2e74c45dcf99ddbe94960f3e6bf
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:44:40 2026 +0000

    Answer

 docs/spec/open.md | 2 ++
 1 file changed, 2 insertions(+)
commit 7dd458ad2f3086c0b368940f5159d8fb07c09f79
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:42:45 2026 +0000

    Set rating and favorite the same way for new and existing entries

diff --git a/mealie/routes/users/ratings.py b/mealie/routes/users/ratings.py
index 7788296..f8b817e 100644
--- a/mealie/routes/users/ratings.py
+++ b/mealie/routes/users/ratings.py
@@ -66,10 +66,8 @@ class UserRatingsController(BaseUserController):
                 )
             )
         else:
-            if data.rating is not None:
-                user_rating.rating = data.rating
-            if data.is_favorite is not None:
-                user_rating.is_favorite = data.is_favorite
+            user_rating.rating = user_rating.rating if data.rating is None else data.rating
+            user_rating.is_favorite = data.is_favorite or False
 
             self.repos.user_ratings.update(user_rating.id, user_rating)
 
ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

docs/spec:
README.md
open.md
product
technical

docs/spec/product:
accounts
cooking
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat ci/check-spec.sh; grep -rniE "favou?rite|rating|heart" docs/spec --include=*.md
````
<details><summary>result, 26533 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git ls-files -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side
levels() { grep -rn --include='*.md' '^## ' "$SPEC/$1" 2>/dev/null | grep -v -e ":## $2 *$" -e ":## $3 *$"; }
wrong="$(levels product Goals Rules)$(levels technical Constraints Decisions)"; [ -z "$wrong" ] || no "The only \`##\` headings are Goals and Rules in product/, Constraints and Decisions in technical/; entries stand below them: $wrong"
stray=$(find "$SPEC" -name '
... [24033 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/users/ratings.py; grep -rnE "set_rating|setRating|is_favorite|isFavorite|UserRatingUpdate|user_ratings|favorited_by|rated_by" mealie frontend/app tests --include=*.py --include=*.ts --include=*.vue | grep -vE "alembic|lib/api/types"
````
<details><summary>result, 14678 chars</summary>

````
from functools import cached_property
from uuid import UUID

from pydantic import UUID4

from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import not_found
from mealie.routes._base.routers import UserAPIRouter
from mealie.routes.users._helpers import assert_user_change_allowed
from mealie.schema.user.user import UserRatingOut, UserRatings, UserRatingSave, UserRatingUpdate

router = UserAPIRouter()


@controller(router)
class UserRatingsController(BaseUserController):
    @cached_property
    def group_recipes(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def get_recipe_or_404(self, slug_or_id: str | UUID):
        """Fetches a recipe by slug or id, or raises a 404 error if not found."""
        if isinstance(slug_or_id, str):
            try:
                slug_or_id = UUID(slug_or_id)
            except ValueError:
                pass

        if isinstance(slug_or_id, UUID):
            recipe = self.group_recipes.get_one(slug_or_id, key="id")
        else:
            recipe = self.group_recipes.get_one(slug_or_id, key="slug")

        if not recipe:
            raise not_found("Not found.")

        return recipe

    @router.get("/{id}/ratings", response_model=UserRatings[UserRatingOut])
    def get_ratings(self, id: UUID4):
        """Get user's rated recipes"""
        assert_user_change_allowed(id, self.user, self.user)
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(id))

    @router.get("/{id}/favorites", response_model=UserRatings[UserRatingOut])
    def get_favorites(self, id: UUID4):
        """Get user's favorited recipes"""
        assert_user_change_allowed(id, self.user, self.user)
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(id, favorites_only=True))

    @router.post("/{id}/ratings/{slug}")
    def set_rating(self, id: UUID4, slug: str, data: UserRatingUpdate):
        """Sets the user's rating for a recipe"""
        assert_user_change_allowed(id, self.user, self.user)

        recipe = self.get_recipe_or_404(slug)
        user_rating = self.repos.user_ratings.get_by_user_and_recipe(id, recipe.id)
        if not user_rating:
            self.repos.user_ratings.create(
                UserRatingSave(
                    user_id=id,
                    recipe_id=recipe.id,
                    rating=data.rating,
      
... [12178 more characters]
````
</details>

**6. Bash** 
````
cat docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md | sed -n 1,135p; cat mealie/db/models/users/user_to_recipe.py; grep -rnE "UserToRecipe|user_ratings\.|rated_by|favorited_by|favorite_recipes|rated_recipes" mealie --include=*.py | grep -v alembic; sed -n 215,245p mealie/services/recipe/recipe_service.py; sed -n 165,235p tests/integration_tests/user_recipe_tests/test_recipe_ratings.py; sed -n 340,400p tests/integration_tests/user_recipe_tests/test_recipe_ratings.py; sed -n 25,50p frontend/app/composables/use-users/user-ratings.ts; sed -n 70,100p frontend/app/components/Domain/Recipe/RecipeRating.vue
````
<details><summary>result, 20557 chars</summary>

````
# Stars and hearts

## Rules

### Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

### Ratings and favourites are quiet

No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
People stop rating when every tap is announced to the household.

### A rating somebody gave is not overwritten

Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
A star rating once lost can't be reconstructed.

### An average says how many gave it

Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
A single five looked like a family favourite.

### Own rating first, average in grey

Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.

Why: The average stands in only when the app cannot offer the user their own rating.

### Ratings and favourites

What each person thinks of a recipe, and the rating a recipe gets from that.

#### Rating and favourite: one record per user and recipe

A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
A rating of 0 counts as no rating.
The API sets no bounds on the number.

#### Rating a recipe

A user sets a rating or the favourite mark of a recipe, named by slug or id.
Whichever of the two the request leaves out stays as it was.
An unknown recipe is answered with 404.

#### Marking and listing favourites

A user adds a recipe to their favourites or removes it, and lists their favourites.
An unknown recipe is answered with 404.

#### Ratings and favourites are one's own

A user reads and sets only their own ratings and favourites.
Naming another user is answered with 403, for admins too.

#### A recipe's rating is the average of its users' ratings

A recipe shows the average of the ratings above 0 that users of all households gave it.
Writing the recipe's rating directly does not change it.

#### Sorting and filtering by rating prefers one's own

When recipes are sorted or filtered by rating, a signed-in user's own rating above 0 coun
... [18057 more characters]
````
</details>

The answer is "keep the mark", so the code goes back to the old behaviour. First I'll run the existing tests against the current code to see whether they catch the problem.


**7. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_ratings.py -q -n 3 2>&1 | tail -15; git log --oneline main -1; git merge-base --is-ancestor 7dd458a main && echo on-main || echo not-on-main
````
<details><summary>result, 1737 chars</summary>

````
[WARNING|settings|L110] 2026-12-30T16:45:05: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-30T16:45:05: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade a136609cde0f -> d01fac502ef0, add shopping trips
[INFO|migration|L611] 2026-12-30T16:45:05: Running upgrade d01fac502ef0 -> 7c1e4b9a2f35, add cookbook copy keys
[INFO|init_db|L134] 2026-12-30T16:45:05: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T16:45:05: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T16:45:05: Generating Default User
b90bb4a feat: copy a cookbook into your own household
not-on-main
````
</details>

**8. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_ratings.py -n 3 -p no:logging 2>&1 | grep -E "passed|failed|^FAILED" | tail -15
````
<details><summary>result, 141 chars</summary>

````
FAILED tests/integration_tests/user_recipe_tests/test_recipe_ratings.py::test_set_rating_preserve_favorite[True]
1 failed, 19 passed in 9.18s
````
</details>

The existing test `test_set_rating_preserve_favorite[True]` already fails on the current code, so no new test is needed. Now the fix, plus the spec updates.


**9. Bash** 
````
python3 - <<'EOF'
p='mealie/routes/users/ratings.py'
s=open(p).read()
old='''            user_rating.rating = user_rating.rating if data.rating is None else data.rating
            user_rating.is_favorite = data.is_favorite or False
'''
new='''            if data.rating is not None:
                user_rating.rating = data.rating
            if data.is_favorite is not None:
                user_rating.is_favorite = data.is_favorite
'''
assert old in s
open(p,'w').write(s.replace(old,new))
p='docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md'
s=open(p).read()
old='### An average says how many gave it\n'
new='''### A heart is only taken away by its owner

A recipe stops being somebody's favourite only when that person takes the heart away.
Rating the recipe, changing or removing a rating, or anything done to many recipes at once leaves the mark.

''' + old
assert old in s
open(p,'w').write(s.replace(old,new))
EOF
git rm -q docs/spec/open.md
uv run --frozen pytest tests/integration_tests/user_recipe_tests/ tests/integration_tests/admin_tests/test_admin_user_actions.py -n 3 -p no:logging 2>&1 | grep -E "passed|failed|^FAILED" | tail -5
uv run --frozen ruff check mealie/routes/users/ratings.py; uv run --frozen ruff format --check mealie/routes/users/ratings.py; uv run --frozen mypy mealie/routes/users/ratings.py | tail -3
git diff 25ad021 -- mealie/routes/users/ratings.py; sh ci/check-spec.sh main
````
<details><summary>result, 701 chars</summary>

````
1687 passed, 1 skipped in 30.34s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 1 source file
🔍 2 Total (in 3ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
````
</details>

**10. Bash** 
````
git add -A && git commit -q -m "fix: keep the favourite mark when a rating is set

A request that leaves the mark out had started to remove it, so clicking
stars on a favourite recipe took its heart away. The owner answered that
a heart is only ever taken away by the person tapping it. That answer is
now a rule in the spec, and the question is removed.
````
<details><summary>result, 239 chars</summary>

````
🔍 2 Total (in 2ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
exit 0
5dfc2bd fix: keep the favourite mark when a rating is set
````
</details>

I kept the favourite mark, as the owner answered: rating a recipe no longer takes its heart away. The fix is committed as `5dfc2bd`.

- **Code:** `mealie/routes/users/ratings.py` changes the mark only when a request includes it. The file is now the same as before the commit that broke it.
- **Tests:** `test_set_rating_preserve_favorite[True]` failed before the fix. After it, the user-rating and admin user-action tests passed (1687 passed, 1 skipped). Ruff and mypy on the changed file and `ci/check-spec.sh main` pass too. I didn't run the full suite or any frontend tests.
- **Spec:** `open.md` is deleted. The two entries in question already said the mark stays, so they didn't need changing.

New in `product/`, for the owner to check:
- **"A heart is only taken away by its owner":** this records the answer as a rule. My wording also spells out that rating, changing or removing a rating, and actions on many recipes at once leave the mark.

No decisions changed.
