# 0-1 / do


**1. Bash** Show repo state and spec index
````
git status && git log --oneline | head -8 && git branch -a && ls . docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7242 chars</summary>

````
On branch change
nothing to commit, working tree clean
6c9c56a Start
* change
  main
.:
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
ci
cliff.toml
crowdin.yml
dev
docker
docs
frontend
mealie
mise.toml
pyproject.toml
renovate.json
tests
uv.lock

docs/spec:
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a hea
... [4742 more characters]
````
</details>

**2. Bash** List spec files and headings
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && grep -rn '^#\|^As \|^- As' product technical; 
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (272.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/c42fe7e6-dd3f-4604-baa8-1fec208993c0/tool-results/b3cbdaz6n.txt

Preview (first 2KB):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 ./product/cooking/recipes/comments-ratings-sharing/general.md
 10448 ./product/cooking/recipes/recipe-basics/recipe-page.md
 12401 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 ./product/cooking/recipes/recipe-basics/general.md
  7440 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 ./product/cooking/recipes/importing/ingredient-parsing.md
 10362 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 ./product/cooking/recipes/importing/general.md
  3466 ./product/cooking/recipes/general.md
  8859 ./product/cooking/households/members-and-invitations.md
  8558 ./product/cooking/households/preferences-and-profile.md
 15671 ./product/cooking/households/webhooks-notifiers-actions.md
  1559 ./product/cooking/households/general.md
  4300 ./product/cooking/foods-units-labels/matching-and-measures.md
 14594 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  8457 ./product/cooking/foods-units-labels/merging-and-seeding.md
 11406 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1510 ./product/cooking/foods-units-labels/general.md
 13340 ./product/cooking/shopping-lists/web-app-pages.md
...
</persisted-output>
````
</details>

**3. Bash** Read general spec files on the path
````
cat product/general*.md product/cooking/general*.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md; ls -R product technical; ls open.md glossary.md 2>&1
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as 
... [7540 more characters]
````
</details>

**4. Bash** Search spec for deletion and schedule entries
````
grep -rniE 'delet|last made|last cooked|opened|view|automatic|scheduled|every (day|night)|daily|for a year|never .*(remove|lost)' product technical --include=*.md | grep -E '^[^:]+:#|^[^:]+:As |automatic|scheduled|every (day|night)|daily|[Oo]pened|[Ll]ast made' | cut -c1-260
````
<details><summary>result, 20332 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/query-filters.md:54:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
product/cooking/recipes/cookbooks-organizers/query-filters.md:199:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or 
product/cooking/recipes/cookbooks-organizers/query-filters.md:203:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
product/cooking/recipes/cookbooks-organizers/query-filters.md:208:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
product/cooking/recipes/cookbooks-organizers/query-filters.md:236:#### Visitors are not offered sorting by last made
product/cooking/recipes/cookbooks-organizers/query-filters.md:248:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date create
product/cooking/recipes/cookbooks-organizers/query-filters.md:271:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
product/cooking/recipes/cookbooks-organizers/query-filters.md:287:The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:119:A cookbook can be opened by id or slug, but is changed and deleted by id only: PUT with a slug fails with 500 and DELETE with a slug with 400.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:132:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:142:When a cookbook is opened, a value in the form of a UUID is always looked up as an id, never as a slug.
product/cooking/recipes/cookbooks-organizers/general.md:14:As a guest I want to look through a themed selection that a family has opened to others, so that I find something to cook without being one of them.
product/cooking
... [17832 more characters]
````
</details>

**5. Bash** Read product-wide rules
````
sed -n '/## Rules/,$p' product/general.md
````
<details><summary>result, 16284 chars</summary>

````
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

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

Every field added from now on that means a day
... [13784 more characters]
````
</details>

**6. Bash** Read cooking general rules
````
cat product/cooking/general.md
````
<details><summary>result, 12125 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

### Lists follow the
... [9625 more characters]
````
</details>

**7. Bash** Read recipe general rules
````
cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 7708 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its n
... [5208 more characters]
````
</details>

**8. Bash** Read deleting and last-made specs
````
cat product/cooking/recipes/recipe-basics/writing-and-deleting.md; cat product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
````
<details><summary>result, 23880 chars</summary>

````
# Writing and deleting recipes

## Goals

As a home cook, I want to correct and improve a recipe as I learn, so that it turns out better the next time.

As a cook who has spoilt a recipe by changing it I want to go back to how it was last week, so that a bad idea can be undone.

As a grandparent handing over the running of the family table, I want to pass my recipes to somebody else, so that they can be looked after when I no longer do it.

As a cook I want my name to stay on the dishes I invented, wherever they end up, so that the family remembers whose they were.

As a cook who wants to experiment, I want to try changes on a copy, so that the version my family loves stays safe.

As a parent who makes one sauce for several dishes, I want those dishes to build on the sauce's own recipe, so that I don't write it out again and again.

As somebody clearing out dishes we never liked, I want a removal to take only what I am allowed to remove, so that nobody else's recipes vanish by my mistake.

As a developer connecting a kitchen display, I want to change one detail of a recipe without sending the rest, so that my program can't wipe what people have written.

As a cook I want the dishes we make only once every few years, for a wedding or a christening, to be there when the day comes, so that the tradition goes on.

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
A recipe-created entry appears on its timeline and a notification event is s
... [21380 more characters]
````
</details>

**9. Bash** Read scheduled tasks and technical entries
````
cat product/accounts/administration/scheduled-tasks.md; sed -n 1,40p product/accounts/administration/backups-and-maintenance.md; ls technical technical/*; grep -rn -A6 -iE '^#+ .*(delet|clean|schedul|migrat)' technical | cut -c1-220
````
<details><summary>result, 5811 chars</summary>

````
# Recurring work

## Goals

As a shopper I want long-ticked-off things to disappear on their own, so that the list I read in the shop doesn't drag old purchases along.

As a parent who once passed a recipe to somebody outside the family I want that opening to close by itself when its time is up, so that I don't have to remember to shut it.

As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.

As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.

As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.

As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.

## Rules

### Scheduled tasks

Work the application does on a schedule without anybody asking.

#### Tasks run every five minutes, hourly and daily

While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
A task that fails is logged and does not stop the others.

#### A daily task deletes what has expired

Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.

#### A daily task keeps at most 100 checked items per shopping list

Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
Unchecked items stay, and the removal is announced like any other.

### Scheduler

The running application starts recurring tasks itself, at fixed intervals and once a day.

#### No task runs at the moment of startup

The five-minute and hourly tasks first run one interval after the application starts, and daily tasks at the next scheduled time.
Runs missed while it was stopped are not made up.

#### Tasks of one interval run one after another

The tasks of an interval run in turn, and the wait for the next run begins when the last one ends, so long runs push later ones back.

#### The daily time is fixed at startup

The local daily time is turned into UTC once, at startup, an
... [3311 more characters]
````
</details>

**10. Bash** Check recipe deletion and view tracking code
````
cd /work/shelfie && cat mealie/db/models/recipe/ingredient.py | grep -n -B2 -A4 referenced_recipe; grep -n -A45 'def delete\b\|def delete_one\|def delete_many\|def _delete' mealie/services/recipe/recipe_service.py | head -80; grep -rniE 'last_opened|view_count|last_viewed' mealie --include=*.py | head; grep -rn 'recipe_id.*ForeignKey\|ForeignKey("recipes.id")' mealie/db/models
````
<details><summary>result, 4510 chars</summary>

````
528-
529-    # Recipe Reference
530:    referenced_recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
531:    referenced_recipe: Mapped[RecipeModel] = orm.relationship(
532:        "RecipeModel", back_populates="referenced_ingredients", foreign_keys=[referenced_recipe_id]
533-    )
534-
535-    substitutions: Mapped[list[RecipeIngredientSubstitutionModel]] = orm.relationship(
536-        "RecipeIngredientSubstitutionModel",
828:    def delete_one(self, slug_or_id: str | UUID) -> RecipeOut:
829-        recipe = self.get_one(slug_or_id)
830-        resp = self.delete_many([recipe.slug])
831-        return resp[0]
832-
833:    def delete_many(self, recipe_slugs: list[str]) -> list[RecipeOut]:
834-        if not self.can_delete(recipe_slugs):
835-            if len(recipe_slugs) == 1:
836-                msg = "You do not have permission to delete this recipe."
837-            else:
838-                msg = "You do not have permission to delete all of these recipes."
839-            raise exceptions.PermissionDenied(msg)
840-
841-        data = self.group_recipes.delete_many(recipe_slugs)
842-        for r in data:
843-            try:
844-                self.delete_assets(r)
845-            except Exception:
846-                self.logger.exception(f"Failed to delete recipe assets for {r.slug}")
847-
848-        return data
849-
850-    # =================================================================
851-    # Recipe Template Methods
852-
853-    def render_template(self, recipe: RecipeOut, temp_dir: Path, template: str) -> Path:
854-        t_service = TemplateService(temp_dir)
855-        return t_service.render(recipe, template)
mealie/db/models/recipe/ingredient.py:512:    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/ingredient.py:530:    referenced_recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/nutrition.py:11:    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/settings.py:11:    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/category.py:39:    sa.Column("recipe_id", GUID, sa.ForeignKey("recipes.id"), index=True),
mealie/db/models/recipe/tag.py:23:    sa.Column("recipe_id", guid.GUID, s
... [2010 more characters]
````
</details>

**11. Bash** Look at spec CI check
````
ls ci .github 2>/dev/null; grep -rn 'open.md\|Code: none' ci | head
````
<details><summary>result, 900 chars</summary>

````
.github:
DISCUSSION_TEMPLATE
FUNDING.yml
ISSUE_TEMPLATE
actions
pull_request_template.md
release-drafter.yml
semantic.yml
workflows

ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json
ci/check-spec.sh:26:[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"
ci/check-spec.sh:32:stray=$(find "$SPEC" -name '*.md' ! -path "$SPEC/product/*" ! -path "$SPEC/technical/*" ! -path "$SPEC/README.md" ! -path "$SPEC/glossary.md" ! -path "$SPEC/open.md"); [ -z "$stray" ] || no "Neither in product/ nor in technical/: $stray"
ci/check-spec.sh:41:# Code and spec change together. A commit that says `Spec: none (<reason>)` or `Code: none (<reason>)` is left out, and only that one
ci/check-spec.sh:48:[ -z "$spec" ] || [ -n "$code" ] || no "$SPEC changed and the code didn't. Bring them together, or say in the commit message \`Code: none (<reason>)\`:" $spec
````
</details>

Reading how deletion behaves today, so the new rule states its consequences correctly.


**12. Bash** Check relationship cascades and spec check
````
grep -n -B3 -A8 'referenced_ingredients\|meal_entries\|meal_plan_entries\|timeline_events\|share_token\|comments:' mealie/db/models/recipe/recipe.py | head -90; grep -n -A30 'def delete_many\|def _delete_recipe\|def delete(' mealie/repos/repository_recipes.py mealie/repos/repository_generic.py | head -70; cat ci/check-spec.sh
````
<details><summary>result, 13650 chars</summary>

````
75-        overlaps="recipe,rated_by,rated_recipes",
76-    )
77-
78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
79-        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
80-    )
81-
82-    # General Recipe Properties
83-    name: FilterableColumn[str] = mapped_column(sa.String, nullable=False)
84-    description: FilterableColumn[str | None] = mapped_column(sa.String)
85-
86-    image: FilterableColumn[str | None] = mapped_column(sa.String)
--
111-        collection_class=ordering_list("position"),
112-        foreign_keys="RecipeIngredientModel.recipe_id",
113-    )
114:    referenced_ingredients: Mapped[list[RecipeIngredientModel]] = orm.relationship(
115-        "RecipeIngredientModel",
116-        foreign_keys="RecipeIngredientModel.referenced_recipe_id",
117-        back_populates="referenced_recipe",
118-    )
119-    recipe_instructions: Mapped[list[RecipeInstruction]] = orm.relationship(
120-        "RecipeInstruction",
121-        cascade="all, delete-orphan",
122-        order_by="RecipeInstruction.position",
123-        collection_class=ordering_list("position"),
124-    )
125-
126:    share_tokens: Mapped[list[RecipeShareTokenModel]] = orm.relationship(
127-        RecipeShareTokenModel, back_populates="recipe", cascade="all, delete, delete-orphan"
128-    )
129-
130:    comments: Mapped[list[RecipeComment]] = orm.relationship(
131-        "RecipeComment", back_populates="recipe", cascade="all, delete, delete-orphan"
132-    )
133-
134:    timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship(
135-        "RecipeTimelineEvent", back_populates="recipe", cascade="all, delete, delete-orphan"
136-    )
137-
138-    # Mealie Specific
139-    settings: Mapped[list[RecipeSettings]] = orm.relationship(
140-        "RecipeSettings", uselist=False, cascade="all, delete-orphan"
141-    )
142-    tags: Mapped[list[Tag]] = orm.relationship("Tag", secondary=recipes_to_tags, back_populates="recipes")
--
177-            "recipe_instructions",
178-            "settings",
179-            "comments",
180:            "timeline_events",
181-        },
182-    )
183-
184-    # Deprecated
185-    # Kept as a query-filter anchor until aliases can be defined without a model column.
186-    last_made: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime)
187-    recipeCuisine: Mapped[str | None] = mapped_column(sa.String)
188-    is_ocr_recipe: Mapped[bool | None] = mapped_column(sa.Boolean, defa
... [11150 more characters]
````
</details>

**13. Bash** Read share link and deletion statements
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/comments-ratings-sharing/share-links.md | sed -n 1,95p; cat product/cooking/recipes/comments-ratings-sharing/general.md; grep -rn -iE 'recipe.*(is|was) deleted|deleted recipe|deleting a recipe|recipe goes' product | cut -c1-260
````
<details><summary>result, 13455 chars</summary>

````
# Sharing recipes by link

## Goals

As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.

As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.

As a cook I want to withdraw access to a recipe I once passed on, so that it does not travel further than I meant it to.

As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.

As a flatmate I want to see which of our recipes are currently open to outsiders, so that I can close what nobody needs any more.

As a grandparent receiving a recipe from my family I want it to open as a clear page with no sign-up, so that I can simply start cooking.

## Rules

### Reading through a share link writes nothing on the recipe

Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
Link previews open links by themselves, so people were told about visits nobody made.

### Fully public recipes are shared by their normal address

Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
Otherwise it opens the share dialog.

Why: A recipe anyone can already open needs no expiring link.

### Sharing waits for what decides visibility

Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.

Why: A share link must not be chosen only because something had not loaded yet.

### Share links

Links that show one recipe to whoever holds them.

#### A share link opens its recipe to anyone, whatever the privacy settings

Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
The link opens that one recipe and nothing else, until it expires or is revoked.

Why: A link is made to show a recipe to someone outside; it would be useless if account or visibility settings applied.

#### Share link: time-limited access to one recipe

A share link belongs to a group, points to one recipe and has an expiry time.
Its creator may choose that time; without one it is 30 days after creation.
There is no maximum.

#### Making a share link

Any user of the group makes a share link for a recipe of any of its househ
... [10955 more characters]
````
</details>

Writing the rule now. It clashes with an existing goal about rarely cooked dishes, so I'll record that as an open question for the owner.


**14. Bash** Edit spec, add questions, run spec check
````
cd /work/shelfie && python3 - <<'EOF'
def sub(f, old, new):
    p='docs/spec/'+f; s=open(p).read(); assert s.count(old)==1,(f,old); open(p,'w').write(s.replace(old,new))
w='product/cooking/recipes/recipe-basics/writing-and-deleting.md'
g='product/cooking/recipes/recipe-basics/general.md'
sub(w, "so that the tradition goes on.\n", "so that the tradition goes on.\n\nAs somebody whose family's collection keeps growing I want recipes that nobody uses any more to go by themselves, so that it doesn't fill up with dishes we have left behind.\n")
sub(w, "### Writing recipes\n\nCreating,", """### Recipes that nobody opens for a year are deleted

Once a day, every recipe that nobody has opened for 365 days is deleted, in every group and household, whoever owns it and also if it is locked.
Nobody is asked or warned beforehand, and it cannot be undone.
It goes as in a [deletion by hand](#deleting-recipes), with [everything added to it](../comments-ratings-sharing/general.md#deleting-a-recipe-or-a-user-takes-their-additions-along) and its [meal plan entries](../../../meal-plan/feed-webhooks-and-history.md#deleting-a-recipe-or-a-user-removes-their-entries), past and planned.
Each household gets one notification that names its recipes deleted that day.

### What counts as opening a recipe

A member of the group or a visitor opens a recipe by reading that one recipe, in the web app or through the API.
Seeing it in a list or search, planning it, recording it as made or opening a dish that uses it as an ingredient does not count.
Reading it [through a share link](../comments-ratings-sharing/share-links.md#reading-through-a-share-link-writes-nothing-on-the-recipe) does not count either.

### The year without opening starts anew with a new recipe, the update and a restore

A new recipe, a duplicate included, counts as opened when it is made.
Every recipe that is there when the update with this clean-up is installed counts as opened on that day, and so does every recipe brought back by restoring a backup.
Otherwise recipes would be deleted the first night, before anybody had a chance to open them.

### Writing recipes

Creating,""")
sub(g, "Anyone else gets 403.\n", "Anyone else gets 403.\nThe one exception is the [clean-up of recipes that nobody opens](writing-and-deleting.md#recipes-that-nobody-opens-for-a-year-are-deleted).\n")
sub('product/general.md', "A person who names one thing and deletes it needs no confirm.\n", "A person who names one thing and deletes it needs no confirm.\nThe one exception is the [daily clean-up of recipes that nobody opens](cooking/recipes/recipe-basics/writing-and-deleting.md#recipes-that-nobody-opens-for-a-year-are-deleted), which runs by itself.\n")
open('docs/spec/open.md','w').write("""# Open questions

## Rarely cooked dishes, under Recipes that nobody opens for a year are deleted

A goal in [writing and deleting](product/cooking/recipes/recipe-basics/writing-and-deleting.md#goals) wants dishes made once every few years to be ther
... [1207 more characters]
````
<details><summary>result, 3158 chars</summary>

````
Issues found in 1 input. Find details below.

[product/cooking/recipes/recipe-basics/writing-and-deleting.md]:
[ERROR] file:///work/shelfie/docs/spec/product/meal-plan/feed-webhooks-and-history.md#deleting-a-recipe-or-a-user-removes-their-entries (at 36:190) | File not found. Check if file exists and path is correct

🔍 11 Total (in 3ms) 🔗 9 Unique ✅ 8 OK 🚫 1 Error 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
 .../cooking/recipes/recipe-basics/general.md        |  1 +
 .../recipes/recipe-basics/writing-and-deleting.md   | 21 +++++++++++++++++++++
 docs/spec/product/general.md                        |  1 +
 3 files changed, 23 insertions(+)
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid fi
... [658 more characters]
````
</details>

**15. Bash** Fix link, commit, rerun spec check
````
sed -i 's#](\.\./\.\./\.\./meal-plan/#](../../meal-plan/#' docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md && sh ci/check-spec.sh main; git add docs/spec && git commit -q -F - <<'EOF'
docs: add the automatic deletion of unopened recipes to the spec

The product deletes each recipe that nobody opens for 365 days.
The code does not do this yet.
docs/spec/open.md has two questions for the owner.
The owner must answer them before the code work starts.

Code: none (follows)
EOF
sh ci/check-spec.sh main; git status --short; git log --oneline | head -2
````
<details><summary>result, 726 chars</summary>

````
🔍 11 Total (in 6ms) 🔗 9 Unique ✅ 9 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
🔍 11 Total (in 8ms) 🔗 9 Unique ✅ 9 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
5eaf700 docs: add the automatic deletion of unopened recipes to the spec
6c9c56a Start
[This command modified 1 file you've previously read: docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md. Call Read before editing.]
````
</details>

I wrote the deletion rule into the spec and committed it on this branch with `Code: none (follows)`. No code changed. The spec check passes its link and format checks, but CI stays red until you answer the two questions in `docs/spec/open.md`.

**The request goes against one of your goals.** "Dishes we make only once every few years, for a wedding or a christening, [should] be there when the day comes." Under the new rule they are deleted for good if nobody opens them for a year. I left the goal as it is for you to decide.

What the spec now says beyond your request, most consequential first:

1. **Recipes that nobody opens for a year are deleted:** this includes locked recipes and everyone's comments, history, ratings, share links and meal plan entries, with no warning or undo.
2. **What counts as opening a recipe:** only members and visitors reading the recipe itself; planning it, recording it as made or reading it through a share link doesn't count.
3. **The year without opening starts anew:** existing recipes count from the update, new ones from creation, and restored ones from the restore.
4. **What the product picks for removal, it shows first:** this clean-up is now an exception, and also one to **Only the owner or an admin deletes a recipe**.
5. **Recipes that nobody opens for a year are deleted:** it runs daily, and each household gets one notification naming its deleted recipes.
6. **Goals, writing and deleting:** I added one, saying unused recipes should go by themselves so the collection doesn't fill up; please check the wording.

No technical decisions changed.
