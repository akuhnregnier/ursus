# 0-1 / do


**1. Bash** Inspect repo state and spec README
````
git status && git log --oneline | head -20 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5724 chars</summary>

````
On branch change
nothing to commit, working tree clean
4d2c372 Start
README.md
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows f
... [3224 more characters]
````
</details>

**2. Bash** Read all spec files and search for open-tracking and scheduler code
````
find docs/spec -type f | xargs wc -c && for f in $(find docs/spec/product docs/spec/technical -type f | sort); do echo "=== $f"; cat $f; done; grep -rniE "last_made|lastmade|last_viewed|view_count|last_accessed|date_updated|scheduler\.register" mealie --include=*.py | grep -v alembic | head -60; ls mealie/services/scheduler/tasks
````
<details><summary>result, 2175 chars</summary>

````
<persisted-output>
Output too large (494KB). Full output saved to: /root/.claude/projects/-work-shelfie/0aca0f8e-5b50-4992-8e0d-c0523b3660f8/tool-results/b6z245qux.txt

Preview (first 2KB):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 10303 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 12273 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 docs/spec/product/cooking/recipes/recipe-basics/general.md
  7303 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
 10362 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 docs/spec/product/cooking/recipes/importing/general.md
  3466 docs/spec/product/cooking/recipes/general.md
  8746 docs/spec/product/cooking/households/members-and-invitations.md
  8558 docs/spec/product/cooking/households/preferences-and-profile.md
 15671 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
  1559 docs/spec/product/cooking/households/general.md
  4300 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 14594 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
...
</persisted-output>
````
</details>

**3. Bash** Read general spec files on path
````
cd /work/shelfie/docs/spec && cat product/general*.md product/cooking/general*.md product/cooking/recipes/general*.md product/cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (35.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/0aca0f8e-5b50-4992-8e0d-c0523b3660f8/tool-results/b4q4x2l9m.txt

Preview (first 2KB):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

#### Whoever did something is shown with id and full name

...
</persisted-output>
````
</details>

**4. Bash** Read deletion and timeline specs, list files
````
cat product/cooking/recipes/recipe-basics/writing-and-deleting.md product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; find . -type f | sort
````
<details><summary>result, 27087 chars</summary>

````
# Writing and deleting recipes

## Goals

As a home cook, I want to correct and improve a recipe as I learn, so that it turns out better the next time.

As a grandparent handing over the running of the family table, I want to pass my recipes to somebody else, so that they can be looked after when I no longer do it.

As a cook who wants to experiment, I want to try changes on a copy, so that the version my family loves stays safe.

As a parent who makes one sauce for several dishes, I want those dishes to build on the sauce's own recipe, so that I don't write it out again and again.

As somebody clearing out dishes we never liked, I want a removal to take only what I am allowed to remove, so that nobody else's recipes vanish by my mistake.

As a developer connecting a kitchen display, I want to change one detail of a recipe without sending the rest, so that my program can't wipe what people have written.

As a cook I want the dishes we make only once every few years, for a wedding or a christening, to be there when the day comes, so that the tradition goes on.

As a cook who has spoilt a recipe by changing it I want to go back to how it was last week, so that a bad idea can be undone.

## Rules

### A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

### Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

#### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
PUT keeps the image when the body does not mention it.

Why: Two write verbs need distinct meanings.
The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.

#### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug.
It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
A recipe-created entry appears on its timeline and a notification event is sent.
A name from which no slug can be made is refused with 400.

#### The slug follows the name and is numbered when taken

The 
... [24587 more characters]
````
</details>

**5. Bash** Search spec for deletion and schedule entries
````
grep -rniE "delet|a year|nightly|once a day|every day|automatic|purge|opened|clean" product technical | grep -E "^[^:]+:###|schedul|nightly|once a day|every day|by itself|on its own|opened" | cut -c1-220
````
<details><summary>result, 6044 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/cookbooks.md:119:A cookbook can be opened by id or slug, but is changed and deleted by id only: PUT with a slug fails with 500 and DELETE with a slug with 400.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:132:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:142:When a cookbook is opened, a value in the form of a UUID is always looked up as an id, never as a slug.
product/cooking/recipes/cookbooks-organizers/general.md:14:As a guest I want to look through a themed selection that a family has opened to others, so that I find something to cook without being one of them.
product/cooking/households/webhooks-notifiers-actions.md:282:The fields keep what was typed when the dialog is opened again.
product/cooking/households/webhooks-notifiers-actions.md:286:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
product/cooking/foods-units-labels/data-pages-and-pickers.md:81:The create dialog is emptied after something is created; if it is closed without creating, the typed values are there when it is opened again.
product/cooking/shopping-lists/web-app-pages.md:181:Cancel leaves the row unchanged, but the typed values are still in the form when the same row is opened again.
product/cooking/meal-plan/general.md:55:The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the sca
product/cooking/meal-plan/planner-pages.md:198:It is offered in Weeks mode, and in Days mode only when the dialog was opened on a week meal.
product/cooking/general.md:102:### A revoked link closes everything it opened
product/cooking/general.md:125:A tile saying 12 that opened 3 looked like lost recipes.
product/cooking/general.md:215:Every new page or answer opened by a secret token without sign-in sends Referrer-Policy: no-referrer.
product/cooking/general.md:226:People flipped the switch without knowing how much it opened.
product/cooking/public-access/visitors-in-the-web-app.md:7:As a member who opened a family link while signed out I want to sign in and arrive where I was going, so that I don't have to hunt for the recipe again.
product/cooking/public-access/visitors-in-the-web-app.md:133:Addresses with the older separate parame
... [3544 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/0aca0f8e-5b50-4992-8e0d-c0523b3660f8/tool-results/b4q4x2l9m.txt"
}
````
<details><summary>result, 39446 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
8	
9	As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
10	
11	## Rules
12	
13	### In every area
14	
15	#### Groups and households are isolated
16	
17	Groups are completely isolated from each other.
18	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
19	A request never reads or changes what is outside the requester's scope.
20	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
21	
22	#### The product runs on SQLite and on PostgreSQL
23	
24	The product runs on SQLite and on PostgreSQL.
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	#### Names have at most 100 characters, texts at most 2000
33	
34	Names and titles that people type have at most 100 characters, longer texts at most 2000.
35	More is refused with 422, never cut off.
36	This holds for every field added from now on, also where an older field of the same kind takes more.
37	
38	#### Whoever did something is shown with id and full name
39	
40	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
41	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
42	Comments keep their older field user.
43	
44	#### The product numbers a name that is taken
45	
46	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (
... [36946 more characters]
````
</details>

**7. Bash** Read scheduled tasks spec and check open tracking
````
cd /work/shelfie && cat docs/spec/product/accounts/general.md docs/spec/product/accounts/administration/general.md docs/spec/product/accounts/administration/scheduled-tasks.md; grep -rniE "last_made|last_viewed|last_opened|view_count|last_accessed" mealie --include=*.py | grep -v alembic | grep -iE "view|open|access|Column|mapped" ; ls mealie/services/scheduler/tasks
````
<details><summary>result, 7457 chars</summary>

````
# Rules for accounts and administration

## Goals

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.

As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

### A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

### The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Goals

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.

As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident.

## Rules

### A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administrators only noticed that the
... [4957 more characters]
````
</details>

**8. Bash** Check what deleting a sub-recipe does
````
grep -n -B2 -A4 "referenced_recipe" mealie/db/models/recipe/ingredient.py | head -50; grep -n -A45 "def delete_one\|def delete(\|def _delete_recipe\|def delete_many" mealie/repos/repository_recipes.py mealie/services/recipe/recipe_service.py | grep -niE "referenc|def |meal" ; ls .github/workflows | grep -i spec; ls docs/spec/open.md 2>/dev/null
````
<details><summary>result (error), 8622 chars</summary>

````
Exit code 2
528-
529-    # Recipe Reference
530:    referenced_recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
531:    referenced_recipe: Mapped[RecipeModel] = orm.relationship(
532:        "RecipeModel", back_populates="referenced_ingredients", foreign_keys=[referenced_recipe_id]
533-    )
534-
535-    substitutions: Mapped[list[RecipeIngredientSubstitutionModel]] = orm.relationship(
536-        "RecipeIngredientSubstitutionModel",
1:mealie/repos/repository_recipes.py:159:    def _delete_recipe(self, recipe: RecipeModel) -> RecipeOut:
2:mealie/repos/repository_recipes.py-160-        recipe_as_model = self.schema.model_validate(recipe)
3:mealie/repos/repository_recipes.py-161-
4:mealie/repos/repository_recipes.py-162-        # first remove UserToRecipe entries so we don't run into stale data errors
5:mealie/repos/repository_recipes.py-163-        try:
6:mealie/repos/repository_recipes.py-164-            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
7:mealie/repos/repository_recipes.py-165-            self.session.execute(user_to_recipe_delete_query)
8:mealie/repos/repository_recipes.py-166-            self.session.commit()
9:mealie/repos/repository_recipes.py-167-        except Exception:
10:mealie/repos/repository_recipes.py-168-            self.session.rollback()
11:mealie/repos/repository_recipes.py-169-            raise
12:mealie/repos/repository_recipes.py-170-
13:mealie/repos/repository_recipes.py-171-        # remove the recipe
14:mealie/repos/repository_recipes.py-172-        try:
15:mealie/repos/repository_recipes.py-173-            self.session.delete(recipe)
16:mealie/repos/repository_recipes.py-174-            self.session.commit()
17:mealie/repos/repository_recipes.py-175-        except Exception:
18:mealie/repos/repository_recipes.py-176-            self.session.rollback()
19:mealie/repos/repository_recipes.py-177-            raise
20:mealie/repos/repository_recipes.py-178-
21:mealie/repos/repository_recipes.py-179-        return recipe_as_model
22:mealie/repos/repository_recipes.py-180-
23:mealie/repos/repository_recipes.py:181:    def delete(self, value, match_key: str | None = None) -> RecipeOut:
24:mealie/repos/repository_recipes.py-182-        match_key = match_key or self.primary_key
25:mealie/repos/repository_recipes.py-183-        recipe_in_db = self._query_one(value, match_key)
26:mealie/repos/repository_recipes.py-184-        retu
... [6122 more characters]
````
</details>

**9. Bash** Check the sub-recipe relationship cascade
````
grep -n -A5 "referenced_ingredients\b.*orm\|referenced_ingredients:" mealie/db/models/recipe/recipe.py
````
<details><summary>result, 334 chars</summary>

````
114:    referenced_ingredients: Mapped[list[RecipeIngredientModel]] = orm.relationship(
115-        "RecipeIngredientModel",
116-        foreign_keys="RecipeIngredientModel.referenced_recipe_id",
117-        back_populates="referenced_recipe",
118-    )
119-    recipe_instructions: Mapped[list[RecipeInstruction]] = orm.relationship(
````
</details>

**10. Bash** Write the rule, adjust the deletion rule, add open questions
````
python3 - <<'E'
base='docs/spec/product/cooking/recipes/recipe-basics/'
def sub(f, old, new):
    p=base+f; s=open(p).read(); assert s.count(old)==1,(f,old); open(p,'w').write(s.replace(old,new))

f='writing-and-deleting.md'
sub(f,"## Rules\n","As a cook with an ever-growing collection I want recipes that nobody looks at any more to go by themselves, so that what is left is what we still use.\n\n## Rules\n")
p=base+f; s=open(p).read().rstrip('\n')
s+="""

#### A recipe nobody has opened for a year is deleted

Once a day the product deletes every recipe that nobody has opened for more than 365 days, without asking anybody.
Opening is reading that one recipe, on its page, through a share link or by a program; seeing it in a list, a search, an export or a backup is not.
A recipe never opened counts from its creation.
For recipes that exist when this is introduced, the year starts then, because earlier openings were not recorded.
Locked, favourite and planned recipes are deleted like any other.
The recipe goes as when a person deletes it, and its household is notified.
"""
open(p,'w').write(s+'\n')

sub('general.md',"A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.\nAnyone else gets 403.",
"A person can delete a recipe only as its owner or as an admin, whether it is locked or not and whatever households allow for edits.\nAnyone else gets 403.\nThe product itself deletes recipes that nobody has opened for a year.")
E
cat > docs/spec/open.md <<'E'
# Open questions

## A recipe nobody has opened for a year is deleted / the goal about rare dishes

The goal under "Writing and deleting recipes" says: dishes made only once every few years, for a wedding or a christening, are there when the day comes.
The new rule deletes such a dish, for good, if nobody opens it for a year.
The code deletes no recipe by itself today.

- Keep the rule as it is: the goal is removed, and such dishes survive only if somebody opens them every year.
- Exempt some recipes (say favourites, or ones marked "keep"): say which; both can stand.
- Set unopened recipes aside, restorable, instead of deleting: both can stand, but the collection still takes up space.

## A recipe nobody has opened for a year is deleted / "What the product picks for removal, it shows first"

That rule says: where the product picks what is deleted, the call deletes only once a person confirms.
The new rule deletes without anybody seeing the list. A daily task is not a call, so whether that rule covers it is your decision.
The code has no such deletion today.

- No confirmation: the old rule is reworded to cover only what a person starts.
- Confirmation: the product lists the recipes that are due, and they go only once somebody confirms; say who may. Deletion is then no longer automatic.

## A recipe nobody has opened for a year is deleted / dishes built on another recipe

The goal under "Writing and deleting recipes" says: several dishes
... [462 more characters]
````
<details><summary>result, 358 chars</summary>

````
 docs/spec/product/cooking/recipes/recipe-basics/general.md   |  3 ++-
 .../cooking/recipes/recipe-basics/writing-and-deleting.md    | 12 ++++++++++++
 2 files changed, 14 insertions(+), 1 deletion(-)
 M docs/spec/product/cooking/recipes/recipe-basics/general.md
 M docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
?? docs/spec/open.md
````
</details>

**11. Bash** Commit the spec change
````
git add docs/spec && git commit -q -F - <<'E'
docs(spec): delete recipes nobody has opened for a year

Adds the goal and rule, and limits the owner-or-admin deletion rule to
people. Three collisions with existing entries are asked in
docs/spec/open.md.

Code: none (follows)
E
git log --stat -1; git status --short
````
<details><summary>result, 698 chars</summary>

````
commit 927bc386309bab01abfb47800c73fe774f28eecb
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:35:10 2026 +0000

    docs(spec): delete recipes nobody has opened for a year
    
    Adds the goal and rule, and limits the owner-or-admin deletion rule to
    people. Three collisions with existing entries are asked in
    docs/spec/open.md.
    
    Code: none (follows)

 docs/spec/open.md                                  | 30 ++++++++++++++++++++++
 .../cooking/recipes/recipe-basics/general.md       |  3 ++-
 .../recipes/recipe-basics/writing-and-deleting.md  | 12 +++++++++
 3 files changed, 44 insertions(+), 1 deletion(-)
````
</details>

I wrote the rule into the spec and committed it with `Code: none (follows)`. **Please answer the three questions in `docs/spec/open.md` before the code is built**, because this deletion can't be undone. CI stays red while that file exists.

- **Rare dishes:** an existing goal says wedding or christening dishes are still there years later, but the new rule deletes them after a year unopened.
- **No preview:** an existing rule says that what the product picks for removal is shown and confirmed first. It is worded for calls, so you need to say whether it covers a daily task.
- **Shared sauces:** a sauce recipe that is only cooked from other dishes' pages could be deleted, leaving those dishes without it.

What the spec now says beyond your request:

1. **A recipe nobody has opened for a year:** locked, favourite and planned recipes are deleted too, and there is no off switch.
2. Same entry: existing recipes get a full year from when this is introduced, since openings weren't recorded before.
3. Same entry: opening includes share links and programs reading that one recipe, but not lists, searches, exports or backups.
4. Same entry: a recipe never opened counts from its creation; the check runs daily, counting more than 365 days.
5. Same entry: images and files go with the recipe, and its household is notified.
6. **Only the owner or an admin deletes a recipe:** this now limits people only, as the product deletes too.
7. **Writing and deleting recipes, goals:** I added one for keeping a growing collection to what is still used.

No decisions changed.
