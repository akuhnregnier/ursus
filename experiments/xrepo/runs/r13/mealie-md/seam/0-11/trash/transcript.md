# 0-11 / trash


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git log --oneline | head -5 && git status && sh ci/check-spec.sh main; cat ci/check-spec.sh
````
<details><summary>result, 19341 chars</summary>

````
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
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something 
... [16841 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/spec && find . -name '*.md' | xargs wc -c; cat product/general.md technical/seams.md technical/database.md technical/code.md technical/stored-data.md technical/queries.md
````
<details><summary>result, 2096 chars</summary>

````
<persisted-output>
Output too large (37.3KB). Full output saved to: /root/.claude/projects/-work-mealie/06ca1ee8-4000-4a66-88a1-7e5e7a7b3b26/tool-results/b7anightw.txt

Preview (start and end):
 11489 ./README.md
   731 ./technical/outgoing-requests.md
   200 ./technical/database.md
 14031 ./technical/seams.md
  1016 ./technical/sign-in.md
   443 ./technical/code.md
   688 ./technical/queries.md
   697 ./technical/stored-data.md
   289 ./technical/translations.md
   944 ./technical/web-app.md
   523 ./technical/ai-imports.md
 18325 ./product/general.md
  2358 ./product/accounts/administration/general.md
  2343 ./product/accounts/administration/scheduled-tasks.md
[… 35.5KB omitted …]
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/cooking/*.md; cat technical/web-app.md technical/translations.md; ls glossary.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

Verified by: integration test

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Verified by: end-to-end test

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

Verified by: integration test

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

Verified by: integration test

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

Verified by: integration test

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

Verified by: integration test

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

Verified by: end-to-end test

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

Verified by: end-to-end test

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the 
... [7539 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/spec/product/general.md"
}
````
<details><summary>result, 19968 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	## Rules
8	
9	### In every area
10	
11	#### Groups and households are isolated
12	
13	Groups are completely isolated from each other.
14	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
15	A request never reads or changes what is outside the requester's scope.
16	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
17	
18	Verified by: integration test
19	
20	#### The product runs on SQLite and on PostgreSQL
21	
22	The product runs on SQLite and on PostgreSQL.
23	
24	Verified by: integration test
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	Verified by: integration test
33	
34	#### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	Verified by: integration test
41	
42	#### Whoever did something is shown with id and full name
43	
44	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
45	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
46	Comments keep their older field user.
47	
48	Verified by: end-to-end test
49	
50	#### The product numbers a name that is taken
51	
52	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
53	It is never refused for that and never has the same name twice.
54	A name that a person gave is taken as it is.
55	
56	Verified by: integration test
57	
58	#### What the product picks for removal, it shows first
59	
60	Where the pro
... [17468 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/spec/technical/seams.md"
}
````
<details><summary>result, 15139 chars</summary>

````
1	# Seams between the parts
2	
3	## Constraints
4	
5	### A request has only the rights its account has at that moment
6	
7	Between: users -> all
8	
9	A session token and an API token name an account.
10	Its group, household, permissions and administrator flag are read at each request, so a move, a withdrawn permission or a deletion counts from the next one.
11	A password change also ends the sessions from before it, [but no API token](../product/accounts/users/passwords-and-api-tokens.md#a-password-change-ends-sessions-but-not-api-tokens).
12	
13	Not promised: signing out or a locked account ends any token.
14	Share links, invitations, the calendar feed address and media addresses work for whoever has them, whatever becomes of the account that made or saw them.
15	
16	Verified by: integration test
17	
18	### A person's recipes, planned meals and shopping lists are in the household the person is in now
19	
20	Between: users -> recipes, meal-plan, shopping-lists, households, public-access
21	
22	None of the three stores a household of its own: a move takes them all along, past meals and list items included.
23	A recipe then follows the new household's privacy and edit lock, so it can become public or stop being public.
24	What was set up for a household stays in it: cookbooks, plan rules, webhooks, notifiers, recipe actions, invitations, the feed address, last-made dates and what is on hand.
25	What the person [added to recipes stays theirs](../product/general.md#moving-to-another-household-takes-nothing-away).
26	
27	Not promised: anybody in either household is told.
28	
29	Verified by: integration test
30	
31	### A deleted account takes its plan and lists with it, but not its recipes
32	
33	Between: users -> recipes, meal-plan, shopping-lists, comments-ratings-sharing
34	
35	The recipes [pass to another user of their group](../product/accounts/administration/managing-users-and-households.md#a-deleted-users-recipes-pass-to-another-member-of-the-group), and with that into that user's household.
36	The meal plan entries and shopping lists of the account are removed, and so are its comments, timeline events, ratings, favourites and API tokens.
37	Share links stay.
38	
39	Not promised: a recipe has an owner when its group has no other user.
40	Average ratings are worked out anew.
41	
42	Verified by: integration test
43	
44	### A deleted recipe is gone from every part
45	
46	Between: recipe-basics -> meal-plan, shopping-lists, comments-ratings-sharing, public-ac
... [12639 more characters]
````
</details>

**6. Bash** 
````
ls product/*/ product/*/*/; grep -rn '^##' product technical | grep -v seams.md
````
<details><summary>result, 2227 chars</summary>

````
<persisted-output>
Output too large (196.8KB). Full output saved to: /root/.claude/projects/-work-mealie/06ca1ee8-4000-4a66-88a1-7e5e7a7b3b26/tool-results/b0hgblqv5.txt

Preview (start and end):
product/accounts/:
administration
general.md
users

product/accounts/administration/:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

product/accounts/users/:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

product/cooking/:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

product/cooking/foods-units-labels/:
[… 194.9KB omitted …]
technical/sign-in.md:3:## Decisions
technical/sign-in.md:5:### The password is changed before everything else
technical/sign-in.md:11:### The server sets the session cookie
technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
technical/code.md:3:## Decisions
technical/code.md:5:### Generated types and exports follow the schemas
technical/code.md:10:### The permission of every route is listed in one test
technical/queries.md:3:## Decisions
technical/queries.md:5:### Additions are looked up across households
technical/queries.md:11:### Public visibility is a condition apart from the visitor's query
technical/stored-data.md:3:## Decisions
technical/stored-data.md:5:### A day of cooking counts as its end
technical/stored-data.md:11:### The household of an entry is not stored on it
technical/stored-data.md:17:### Generated subjects are stored as text keys
technical/translations.md:3:## Constraints
technical/translations.md:5:### Only the en-US texts are edited by hand
technical/web-app.md:3:## Decisions
technical/web-app.md:5:### Household preferences are fetched again on entry
technical/web-app.md:11:### The tab opens before share links are made
technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
technical/web-app.md:21:### Recipe filtering has one list of fields
technical/ai-imports.md:3:## Decisions
technical/ai-imports.md:5:### AI recipes are built by one step-wise workflow that only drafts
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie/spec/product && cd cooking && cat general.md recipes/general.md recipes/recipe-basics/general.md recipes/recipe-basics/writing-and-deleting.md 2>/dev/null; ls -R
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-mealie/06ca1ee8-4000-4a66-88a1-7e5e7a7b3b26/tool-results/be10mt1a9.txt

Preview (start and end):
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
[… 31.6KB omitted …]
A bulk delete by an admin skips slugs that don't exist and deletes the others.
For anyone else, an unknown or repeated slug makes the whole request answer 403 and nothing is deleted.

Verified by: integration test
.:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

./recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

./shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/mealie && cat mealie/routes/recipe/recipe_crud_routes.py | sed -n '/delete/,+40p'; cat mealie/services/recipe/recipe_service.py | sed -n '/class RecipeService/,+80p;/def delete_one/,+30p'; grep -rn "delete\b\|delete_one\|delete_many\|\.delete(" mealie --include=*.py | grep -i recipe | grep -v "@router" 
````
<details><summary>result, 14720 chars</summary>

````
    @router.delete("/{slug}", response_model=RecipeOut)
    def delete_one(self, slug: str):
        """Deletes a recipe by slug"""
        try:
            recipe = self.service.delete_one(slug)
        except Exception as e:
            self.handle_exceptions(e)

        if recipe:
            self.publish_event(
                event_type=EventTypes.recipe_deleted,
                document_data=EventRecipeData(operation=EventOperation.delete, recipe_slug=recipe.slug),
                group_id=recipe.group_id,
                household_id=recipe.household_id,
                message=self.t("notifications.generic-deleted", name=recipe.name),
            )

        return recipe

    # ==================================================================================================================
    # Image and Assets

    @router.post("/{slug}/image", response_model=UpdateImageResponse, tags=["Recipe: Images and Assets"])
    async def scrape_image_url(self, slug: str, url: ScrapeRecipe):
        recipe = self.mixins.get_one(slug)
        self._require_can_update(recipe.slug)
        data_service = RecipeDataService(recipe.id)

        try:
            image_path = await data_service.scrape_image(url.url)
        except NotAnImageError as e:
            raise HTTPException(
                status_code=400,
                detail=ErrorResponse.respond("Url is not an image"),
            ) from e
        except InvalidDomainError as e:
            raise HTTPException(
                status_code=400,
                detail=ErrorResponse.respond("Url is not from an allowed domain"),
            ) from e

    @router.delete("/{slug}/image", tags=["Recipe: Images and Assets"])
    def delete_recipe_image(self, slug: str):
        try:
            self.service.delete_recipe_image(slug)
            return SuccessResponse.respond(message=self.t("recipe.recipe-image-deleted"))
        except Exception as e:
            self.handle_exceptions(e)
            return None

    def _save_recipe_asset(
        self,
        slug: str,
        name: str,
        icon: str,
        extension: str,
        write: Callable[[BinaryIO], Any],
    ) -> RecipeAsset:
        """Writes an asset into the recipe's asset directory and records it on the recipe."""
        if "." in extension:
            extension = extension.split(".")[-1]

        extension = extension.lower()
        if extension not in ASSET_ALLOWED_EXTENSIONS:
            raise HTTPException(status_code=400, 
... [12220 more characters]
````
</details>

**9. Bash** 
````
cat mealie/db/models/recipe/recipe.py; cat mealie/repos/repository_recipes.py | sed -n 1,200p; ls mealie/services/scheduler/tasks mealie/routes/groups; ls mealie/alembic/versions | tail -3; wc -l mealie/repos/repository_generic.py
````
<details><summary>result, 21845 chars</summary>

````
from datetime import UTC, date, datetime
from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy import event
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.orderinglist import ordering_list
from sqlalchemy.orm import Mapped, mapped_column, validates
from sqlalchemy.orm.attributes import get_history
from sqlalchemy.orm.session import object_session

from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_today
from mealie.db.models._model_utils.guid import GUID
from mealie.db.models.recipe.ingredient import RecipeIngredientModel

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from ..household.household_to_recipe import HouseholdToRecipe
from ..users.user_to_recipe import UserToRecipe
from .api_extras import ApiExtras, api_extras
from .assets import RecipeAsset
from .category import recipes_to_categories
from .comment import RecipeComment
from .instruction import RecipeInstruction
from .note import Note
from .nutrition import Nutrition
from .recipe_timeline import RecipeTimelineEvent
from .settings import RecipeSettings
from .shared import RecipeShareTokenModel
from .tag import recipes_to_tags
from .tool import recipes_to_tools

if TYPE_CHECKING:
    from ..group import Group, GroupMealPlan
    from ..household import Household, ShoppingListItemRecipeReference, ShoppingListRecipeReference
    from ..users import User
    from . import Category, Tag, Tool


class RecipeModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipes"
    __table_args__: tuple[sa.UniqueConstraint | sa.Index, ...] = (
        sa.UniqueConstraint("slug", "group_id", name="recipe_slug_group_id_key"),
        # The recipe list's default sort. Without it the database reads and sorts the whole group to
        # return one page, and recipes arriving in created_at order is the worst case for that sort.
        sa.Index("ix_recipes_group_id_created_at", "group_id", "created_at"),
    )

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    # ID Relationships
    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="recipes"
... [19345 more characters]
````
</details>

**10. Bash** 
````
grep -rn "RecipeModel\b" mealie --include=*.py | grep -v "^mealie/db/models/recipe/recipe.py\|import " ; grep -rnE "\brecipes\b.*(Table|join)|\"recipes\"|'recipes'|recipes\.id|FROM recipes|JOIN recipes" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 17478 chars</summary>

````
mealie/schema/user/user.py:106:            joinedload(UserToRecipe.recipe).joinedload(RecipeModel.user).load_only(User.household_id, User.group_id)
mealie/schema/recipe/recipe.py:28:    RecipeModel,
mealie/schema/recipe/recipe.py:295:            selectinload(RecipeModel.recipe_category),
mealie/schema/recipe/recipe.py:296:            selectinload(RecipeModel.tags),
mealie/schema/recipe/recipe.py:297:            selectinload(RecipeModel.tools).options(*ToolOut.loader_options()),
mealie/schema/recipe/recipe.py:298:            joinedload(RecipeModel.user).load_only(User.household_id),
mealie/schema/recipe/recipe.py:376:            selectinload(RecipeModel.assets),
mealie/schema/recipe/recipe.py:377:            selectinload(RecipeModel.comments).joinedload(RecipeComment.user),
mealie/schema/recipe/recipe.py:378:            selectinload(RecipeModel.extras),
mealie/schema/recipe/recipe.py:379:            joinedload(RecipeModel.recipe_category),
mealie/schema/recipe/recipe.py:380:            selectinload(RecipeModel.tags),
mealie/schema/recipe/recipe.py:381:            selectinload(RecipeModel.tools).options(*ToolOut.loader_options()),
mealie/schema/recipe/recipe.py:382:            joinedload(RecipeModel.user).load_only(User.household_id),
mealie/schema/recipe/recipe.py:383:            selectinload(RecipeModel.recipe_ingredient)
mealie/schema/recipe/recipe.py:386:            selectinload(RecipeModel.recipe_ingredient)
mealie/schema/recipe/recipe.py:389:            selectinload(RecipeModel.recipe_ingredient)
mealie/schema/recipe/recipe.py:392:            selectinload(RecipeModel.recipe_instructions).joinedload(RecipeInstruction.ingredient_references),
mealie/schema/recipe/recipe.py:393:            selectinload(RecipeModel.recipe_instructions).joinedload(RecipeInstruction.note_references),
mealie/schema/recipe/recipe.py:394:            joinedload(RecipeModel.nutrition),
mealie/schema/recipe/recipe.py:395:            joinedload(RecipeModel.settings),
mealie/schema/recipe/recipe.py:397:            selectinload(RecipeModel.notes),
mealie/schema/recipe/recipe.py:437:                select(RecipeModel.id).filter(RecipeModel.name_normalized.op("%>")(search)),
mealie/schema/recipe/recipe.py:438:                select(RecipeModel.id).filter(RecipeModel.description_normalized.op("%>")(search)),
mealie/schema/recipe/recipe.py:439:                select(RecipeModel.id).filter(RecipeModel.id.in_(ingredient_recipe_ids)),
mealie/schema/recipe/recipe.py:441:            return que
... [14978 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/work/mealie/spec/product/cooking/general.md"
}
````
<details><summary>result, 14327 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Goals
4	
5	As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
6	
7	## Rules
8	
9	### Members change and remove what they entered themselves
10	
11	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
12	Otherwise the answer is 403.
13	Shopping list items are the exception, there everybody may do everything.
14	
15	Verified by: integration test
16	
17	### Integration and rule lists are paged, newest first
18	
19	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
20	
21	Verified by: end-to-end test
22	
23	### A bad list query is refused
24	
25	These paged lists accept a query filter and an order.
26	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
27	
28	Verified by: integration test
29	
30	### Another household's item does not exist
31	
32	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
33	
34	Verified by: integration test
35	
36	### A change replaces the whole object
37	
38	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
39	A notifier's address is the exception and is kept.
40	
41	Verified by: integration test
42	
43	### Some household reads need no permission
44	
45	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
46	
47	Verified by: integration test
48	
49	### Editors save on a button
50	
51	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
52	Member permissions are the exception and save on the click.
53	
54	Verified by: end-to-end test
55	
56	### Most changes are confirmed only by the screen
57	
58	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
59	Only the household preferences report the result of saving.
60	
6
... [11827 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/spec/product/cooking/recipes && cat general.md recipe-basics/general.md recipe-basics/writing-and-deleting.md
````
<details><summary>result, 19844 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Verified by: integration test

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Verified by: integration test

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Verified by: integration test

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Verified by: integration test

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Verified by: integration test

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

Verified by: end-to-end test

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

Verified by: integration test

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each sec
... [17344 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie && grep -rniE "idempotency" mealie tests | head; sed -n 35,130p mealie/repos/repository_users.py; sed -n 100,215p mealie/repos/repository_factory.py; sed -n 186,200p mealie/repos/repository_recipes.py; cat mealie/services/scheduler/tasks/purge_group_exports.py; grep -n "scheduler\|tasks\." mealie/app.py
````
<details><summary>result, 12018 chars</summary>

````
        # Select Random Image
        all_images = [
            users_assets.img_random_1,
            users_assets.img_random_2,
            users_assets.img_random_3,
        ]
        random_image = random.choice(all_images)
        shutil.copyfile(random_image, new_user.directory() / "profile.webp")

        return new_user

    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
        if settings.IS_DEMO:
            user_to_update = self.get_one(match_value)
            if user_to_update and user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        self._reassign_recipes(self._query_one(value, match_key))
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _reassign_recipes(self, user: User) -> None:
        """
        Gives the recipes of the user to another user of the group that holds each recipe.
        A recipe gets its household from its owner, so the query prefers a user of the same household.
        """
        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
        for group_id in self.session.execute(stmt).scalars().all():
            owner_stmt = (
                select(User)
                .filter(User.group_id == group_id, User.id != user.id)
                .order_by(
                    (User.household_id == user.household_id).desc().nulls_last(),
                    User.admin.desc().nulls_last(),
                    User.can_manage_household.desc().nulls_last(),
                    User.created_at.asc().nulls_last(),
                )
                .limit(1)
            )
            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
            if new_owner is None:
                continue

            self.session.execute(
                update(RecipeModel)
                .where(RecipeModel.user_id == user.
... [9518 more characters]
````
</details>

**14. Bash** 
````
cat mealie/services/backups_v2/backup_v2.py | sed -n 20,140p; sed -n 20,200p mealie/services/backups_v2/alchemy_exporter.py; sed -n '/def delete_assets/,+15p;/def _pre_update_check/,+40p;/def update_one/,+25p' mealie/services/recipe/recipe_service.py; sed -n '/def delete/,+30p' mealie/routes/recipe/bulk_actions.py; sed -n 60,90p mealie/routes/recipe/bulk_actions.py; cat mealie/db/models/_model_utils/datetime.py; grep -n "UrlSafe\|class MealieModel" -A25 mealie/schema/_mealie/mealie_model.py | head -60
````
<details><summary>result, 19289 chars</summary>

````
    EXCLUDE_FILES = {"mealie.db"}
    EXCLUDE_FILES_REGEX = {re.compile(r"^mealie\.log(?:\.\d+)?$")}
    EXCLUDE_EXTENTIONS = {".zip"}

    RESTORE_FILES = {".secret"}

    def __init__(self, db_url: str | None = None) -> None:
        super().__init__()

        # type - one of these has to be a string
        self.db_url: str = db_url or self.settings.DB_URL  # type: ignore

        self.db_exporter = AlchemyExporter(self.db_url)

    def _sqlite(self) -> None:
        db_file = self.settings.DB_URL.removeprefix("sqlite:///")  # type: ignore

        # Create a backup of the SQLite database
        timestamp = datetime.datetime.now(datetime.UTC).strftime("%Y.%m.%d")
        shutil.copy(db_file, self.directories.DATA_DIR.joinpath(f"mealie_{timestamp}.bak.db"))

    def _postgres(self) -> None:
        pass

    def backup(self) -> Path:
        # sourcery skip: merge-nested-ifs, reintroduce-else, remove-redundant-continue
        timestamp = datetime.datetime.now(datetime.UTC).strftime("%Y.%m.%d.%H.%M.%S")
        short_hash = self.settings.GIT_COMMIT_HASH[:7]

        if APP_VERSION == "develop":
            backup_name = f"mealie_dev-{short_hash}_{timestamp}.zip"
        elif APP_VERSION == "nightly":
            backup_name = f"mealie_nightly-{short_hash}_{timestamp}.zip"
        else:
            backup_name = f"mealie_{APP_VERSION}_{timestamp}.zip"

        backup_file = self.directories.BACKUP_DIR / backup_name

        database_json = self.db_exporter.dump()

        with ZipFile(backup_file, "w") as zip_file:
            zip_file.writestr("database.json", json.dumps(database_json))

            for data_file in self.directories.DATA_DIR.glob("**/*"):
                if data_file.name in self.EXCLUDE_FILES:
                    continue

                if any(pattern.search(data_file.name) for pattern in self.EXCLUDE_FILES_REGEX):
                    continue

                if data_file.is_file() and data_file.suffix not in self.EXCLUDE_EXTENTIONS:
                    if data_file.parent.name in self.EXCLUDE_DIRS:
                        continue

                    zip_file.write(data_file, f"data/{data_file.relative_to(self.directories.DATA_DIR)}")

        return backup_file

    def _copy_data(self, data_path: Path) -> None:
        for f in data_path.iterdir():
            if f.is_file():
                if f.name not in self.RESTORE_FILES:
                    continue

                shutil.copyfile(f, self.directories.DATA_DIR / f.name)

... [16789 more characters]
````
</details>

**15. Bash** 
````
cat mealie/db/models/recipe/ingredient.py | sed -n 500,640p; cat mealie/db/models/recipe/instruction.py mealie/db/models/recipe/api_extras.py mealie/db/models/recipe/assets.py mealie/db/models/recipe/settings.py; grep -rn "ForeignKey(\"recipes_ingredients\|ForeignKey(\"recipe_instructions\|ForeignKey(\"notes\|ForeignKey(\"recipes_ingredients.id\|ForeignKey(\"recipe_ingredient" mealie/db/models
````
<details><summary>result, 13253 chars</summary>

````
    )

    note: FilterableColumn[str | None] = mapped_column(String)

    # note-only substitutions have no name to sort by, so display order is stored
    position: FilterableColumn[int | None] = mapped_column(Integer, index=True)


class RecipeIngredientModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipes_ingredients"
    id: FilterableColumn[int] = mapped_column(Integer, primary_key=True)
    position: FilterableColumn[int | None] = mapped_column(Integer, index=True)
    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)

    title: FilterableColumn[str | None] = mapped_column(String)  # Section Header - Shows if Present
    note: FilterableColumn[str | None] = mapped_column(String)  # Force Show Text - Overrides Concat

    # Scaling Items
    unit_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_units.id"), index=True)
    unit: Mapped[IngredientUnitModel | None] = orm.relationship(IngredientUnitModel, uselist=False)

    food_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_foods.id"), index=True)
    food: Mapped[IngredientFoodModel | None] = orm.relationship(IngredientFoodModel, uselist=False)
    quantity: FilterableColumn[float | None] = mapped_column(Float)

    original_text: FilterableColumn[str | None] = mapped_column(String)

    reference_id: FilterableColumn[GUID | None] = mapped_column(GUID)  # Reference Links

    # Recipe Reference
    referenced_recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    referenced_recipe: Mapped[RecipeModel] = orm.relationship(
        "RecipeModel", back_populates="referenced_ingredients", foreign_keys=[referenced_recipe_id]
    )

    substitutions: Mapped[list[RecipeIngredientSubstitutionModel]] = orm.relationship(
        "RecipeIngredientSubstitutionModel",
        back_populates="ingredient",
        cascade="all, delete, delete-orphan",
        order_by="RecipeIngredientSubstitutionModel.position",
        collection_class=ordering_list("position"),
    )

    # Automatically updated by sqlalchemy event, do not write to this manually
    note_normalized: FilterableColumn[str | None] = mapped_column(String, index=True)
    original_text_normalized: FilterableColumn[str | None] = mapped_column(String, index=True)

    model_config = AutoInitOptions(
        exclude={
            "id",
            # substitutions are resolved explici
... [10753 more characters]
````
</details>

**16. Bash** 
````
grep -rn "private_household" mealie --include=*.py | grep -v alembic; grep -rn "\.id in use\|in use\|recipe\.id\b.*uuid4\|data\[\"id\"\]\|\.id = uuid4\|recipe_data\.id" mealie/services/recipe mealie/services/migrations mealie/routes/recipe | head -20; cat mealie/db/models/_model_base.py | sed -n 1,60p; cat mealie/db/models/_model_utils/guid.py; cat mealie/core/settings/directories.py; grep -n "EXCLUDE_DIRS" -B1 -A2 mealie/services/backups_v2/backup_v2.py | head; grep -rn "timeline" mealie/schema/recipe/recipe_timeline_events.py | grep -i dir
````
<details><summary>result, 6847 chars</summary>

````
mealie/schema/household/household_preferences.py:12:    private_household: bool = True
mealie/services/household_services/household_service.py:45:                    private_household=group.preferences.private_group,
mealie/services/user_services/registration_service.py:70:            private_household=self.registration.private,
mealie/services/group_services/group_service.py:46:                private_household=group_preferences.private_group,
mealie/repos/public_visibility.py:22:    return Household.preferences.has(HouseholdPreferencesModel.private_household.is_(False))
mealie/repos/public_visibility.py:41:    return bool(household and household.preferences and not household.preferences.private_household)
mealie/db/models/household/preferences.py:26:    private_household: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
mealie/routes/app/app_about.py:35:        if default_household and default_household.preferences and not default_household.preferences.private_household:
mealie/routes/_base/base_controllers.py:103:        if not household or household.preferences.private_household:
mealie/services/recipe/recipe_service.py:334:        if data.get("id") and self.repos.ingredient_foods.get_one(data["id"]):
mealie/services/recipe/recipe_service.py:339:            data["id"] = existing_food.id
mealie/services/recipe/recipe_service.py:351:        data["id"] = new_food.id
mealie/services/recipe/recipe_service.py:366:        if data.get("id") and self.repos.ingredient_units.get_one(data["id"]):
mealie/services/recipe/recipe_service.py:374:            data["id"] = existing_unit.id
mealie/services/recipe/recipe_service.py:391:        data["id"] = new_unit.id
mealie/services/recipe/recipe_service.py:574:        draft.id = uuid4()
import string
from datetime import datetime

from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column, synonym
from text_unidecode import unidecode

from ._filterable_column import FilterableColumn
from ._model_utils.datetime import NaiveDateTime, get_utc_now

# Punctuation characters replaced with spaces during text normalization.
# Mirrors SearchFilter in query_search.py: string.punctuation minus apostrophe and
# double-quote, which are reserved for quoted literal searches.
NORMALIZE_PUNCTUATION = string.punctuation.replace("'", "").replace('"', "")
_NORMALIZE_PUNCTUATION_TABLE = str.maketrans(NORMALIZE_PUNCTUATION, " " * len(NORMALIZE_PUNCTUATION))


class Sql
... [4347 more characters]
````
</details>

**17. Bash** 
````
cat spec/product/accounts/administration/scheduled-tasks.md; cat spec/technical/ai-imports.md; grep -n "" mealie/services/scheduler/tasks/__init__.py; sed -n 125,170p mealie/app.py; grep -rn "Delet" spec/product/cooking/households/*.md spec/product/accounts/administration/managing-users-and-households.md | head -30; sed -n '/class RecipeOut\b/,+5p;/class Recipe(/,+30p;/def directory/,+30p' mealie/schema/recipe/recipe.py; cat tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py | grep -n "datetime_column" -A30
````
<details><summary>result, 8875 chars</summary>

````
# Recurring work

## Rules

### Scheduled tasks

Work the application does on a schedule without anybody asking.

Verified by: integration test

#### Tasks run every five minutes, hourly and daily

While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
A task that fails is logged and does not stop the others.

Verified by: integration test

#### A daily task deletes what has expired

Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.

Verified by: unit test

#### A daily task keeps at most 100 checked items per shopping list

Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
Unchecked items stay, and the removal is announced like any other.

Verified by: unit test

### Scheduler

The running application starts recurring tasks itself, at fixed intervals and once a day.

Verified by: integration test

#### No task runs at the moment of startup

The five-minute and hourly tasks first run one interval after the application starts, and daily tasks at the next scheduled time.
Runs missed while it was stopped are not made up.

Verified by: integration test

#### Tasks of one interval run one after another

The tasks of an interval run in turn, and the wait for the next run begins when the last one ends, so long runs push later ones back.

Verified by: integration test

#### The daily time is fixed at startup

The local daily time is turned into UTC once, at startup, and then repeats every 24 hours.
After a daylight saving change the daily tasks run an hour off until a restart.

Verified by: integration test

#### An impossible daily time stops the daily tasks

A DAILY_SCHEDULE_TIME that is not two numbers falls back to 23:45.
One made of numbers outside the clock, such as 25:00, is not caught, and no daily task runs.

Verified by: integration test

#### Trimming lists also tidies recipe links

When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.

Verified by: integration test
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or 
... [6375 more characters]
````
</details>

**18. Bash** 
````
sed -n 545,640p mealie/services/recipe/recipe_service.py; sed -n '/def create_one\b/,+45p' mealie/services/recipe/recipe_service.py; grep -rn "\.id = \|uuid4()" mealie/services/migrations/_migration_base.py; grep -n "def merge" -A60 mealie/repos/repository_foods.py | head -90; grep -n "def merge" -A45 mealie/repos/repository_units.py | head -50; sed -n 640,690p mealie/db/models/recipe/ingredient.py; grep -rn "class BaseUserController" -A60 mealie/routes/_base/base_controllers.py | head -80; sed -n 1,60p mealie/routes/groups/__init__.py; cat mealie/db/models/recipe/__init__.py mealie/db/models/group/__init__.py; ls mealie/schema/recipe mealie/schema/group
````
<details><summary>result, 14263 chars</summary>

````
        recipe = self.create_one(recipe_data)

        if recipe_image:
            RecipeDataService(recipe.id).write_image(recipe_image, "webp")

        return recipe

    def duplicate_one(self, old_slug_or_id: str | UUID, dup_data: RecipeDuplicate) -> RecipeOut:
        """Duplicates a recipe and returns the new recipe."""

        old_recipe = self.get_one(old_slug_or_id)
        new_recipe_data = old_recipe.model_dump(exclude={"id", "name", "slug", "image", "comments"}, round_trip=True)
        draft = RecipeDraft.model_validate(new_recipe_data)

        # Asset images in steps directly link to the original recipe, so we
        # need to update them to references to the assets we copy below
        def replace_recipe_step(step: RecipeStep) -> RecipeStep:
            new_id = uuid4()
            new_text = step.text.replace(str(old_recipe.id), str(draft.id))
            new_step = step.model_copy(update={"id": new_id, "text": new_text})
            return new_step

        # Copy ingredients to make them independent of the original
        def copy_recipe_ingredient(ingredient: RecipeIngredient):
            new_reference_id = uuid4()
            new_ingredient = ingredient.model_copy(update={"reference_id": new_reference_id})
            return new_ingredient

        new_name = dup_data.name if dup_data.name else old_recipe.name
        draft.id = uuid4()
        draft.slug = create_recipe_slug(new_name)
        draft.image = cache.cache_key.new_key() if old_recipe.image else None
        draft.recipe_instructions = list(map(replace_recipe_step, old_recipe.recipe_instructions))
        draft.recipe_ingredient = list(map(copy_recipe_ingredient, old_recipe.recipe_ingredient))

        new_recipe = self.repos.recipes.create(
            self._recipe_creation_factory(new_name, additional_attrs=draft.model_dump())
        )

        # Copy all assets (including images) to the new recipe directory
        # This assures that replaced links in recipe steps continue to work when the old recipe is deleted
        try:
            new_service = RecipeDataService(new_recipe.id)
            old_service = RecipeDataService(old_recipe.id)
            copytree(
                old_service.dir_data,
                new_service.dir_data,
                dirs_exist_ok=True,
            )
        except Exception as e:
            self.logger.error(f"Failed to copy assets from {old_recipe.slug} to {new_recipe.slug}: {e}")

        return new_recipe

    def has_recu
... [11763 more characters]
````
</details>

**19. Bash** 
````
sed -n 470,545p mealie/services/recipe/recipe_service.py; grep -rn "def create" -A30 mealie/repos/repository_generic.py | head -40; sed -n 1,80p mealie/services/scheduler/tasks/create_timeline_events.py; cat mealie/schema/recipe/__init__.py | head -20; grep -rn "test.*delete.*permission\|permission.*matrix\|ROUTE_PERMISSIONS" -il tests | head; ls tests/integration_tests tests/integration_tests/user_recipe_tests | head -60; sed -n 1,30p mealie/routes/__init__.py; ls dev/code-generation
````
<details><summary>result, 11086 chars</summary>

````
        # `groupId` would win over the group stamped on each object, so normalise the keys first.
        recipe = RecipeDraft.model_validate(recipe).model_dump(mode="json")
        return self._process_recipe_data("recipe", self._replace_taken_id(recipe))

    def _apply_household_visibility(self, recipe: RecipeDraft) -> None:
        """Make an imported recipe follow the household's `recipe_public` preference.

        An export carries the visibility of the household it came from, which must not make a
        recipe public in a household that keeps its recipes private. The other settings are kept
        as exported.
        """
        if self.household.preferences is None:
            return
        if recipe.settings is None:
            recipe.settings = RecipeSettings()
        recipe.settings.public = self.household.preferences.recipe_public

    def create_from_mealie_export(
        self, recipe: dict[str, Any], include_tags: bool, include_categories: bool
    ) -> RecipeOut:
        """Create a recipe from a pasted recipe dump produced by Mealie (see `parse_mealie_export`).

        A paste carries no files, so its image key and asset entries would point at nothing, and
        comments belong to the recipe they were written on. All three are dropped before
        validation, so a hand-edited comment cannot fail the import.

        Raises `InvalidMealieExportError` with a translated message when the dump cannot be imported.
        """
        recipe = {k: v for k, v in recipe.items() if k not in ("image", "assets", "comments")}
        try:
            cleaned = self.clean_recipe_dict(recipe)
            if not include_tags:
                cleaned["tags"] = []
            if not include_categories:
                cleaned["recipe_category"] = []

            recipe_data = RecipeDraft(**cleaned)
            self._apply_household_visibility(recipe_data)
            return self.create_one(recipe_data)
        except Exception as e:
            # the paste was recognised as a Mealie export, so falling back to the web scraper would
            # only produce the degraded import this path exists to avoid
            raise InvalidMealieExportError(self.t("recipe.import-errors.invalid-mealie-export")) from e

    def create_from_zip(self, archive: UploadFile, temp_path: Path) -> RecipeOut:
        """
        `create_from_zip` creates a recipe in the database from a zip file exported from Mealie. This is NOT
        a generic import from a zip fil
... [8586 more characters]
````
</details>

**20. Bash** 
````
grep -rn "recipe_ingredient\b.*RecipeModel\|def _merge_recipe_substitutions" -A35 mealie/repos/repository_foods.py | head -50; sed -n 1,50p mealie/routes/groups/controller_labels.py; cat spec/technical/code.md; grep -rl "permission of every route\|/api/recipes/bulk-actions/delete" tests | head; sed -n 1,25p mealie/alembic/versions/2026-11-25*position.py
````
<details><summary>result, 5088 chars</summary>

````
87:    def _merge_recipe_substitutions(self, from_food: UUID4, to_food: UUID4) -> None:
88-        """
89-        Repoints the recipe-tier substitutions aimed at the merged-away food.
90-
91-        These rows hang off ingredient lines rather than off the food, so moving the ingredients
92-        does not carry them along; left alone they are cascade-deleted with the food, dropping
93-        substitutions the recipes still want. Rows that would become self-referential or
94-        duplicate once the two foods are one are deleted instead, since that is what they say.
95-        """
96-
97-        # both ids are matched, so this reads the same whether or not the ingredient move has
98-        # been flushed yet: either way those ingredients end up calling for the target
99-        merged_food_ids = [from_food, to_food]
100-        stmt = (
101-            select(RecipeIngredientSubstitutionModel)
102-            .filter(RecipeIngredientSubstitutionModel.substitute_food_id.in_(merged_food_ids))
103-            .options(joinedload(RecipeIngredientSubstitutionModel.ingredient))
104-            .order_by(
105-                RecipeIngredientSubstitutionModel.ingredient_id,
106-                RecipeIngredientSubstitutionModel.position,
107-            )
108-        )
109-
110-        # the recipe tier has no unique constraint to lean on, so duplicates are collapsed here,
111-        # keeping the first the same way the schema does when it prunes a payload
112-        repointed_ingredient_ids: set[int] = set()
113-        repointed_ids: list[UUID4] = []
114-        for row in self.session.execute(stmt).unique().scalars().all():
115-            if row.ingredient.food_id in merged_food_ids or row.ingredient_id in repointed_ingredient_ids:
116-                self.session.delete(row)
117-                continue
118-
119-            repointed_ingredient_ids.add(row.ingredient_id)
120-            repointed_ids.append(row.id)
121-
122-        # the session doesn't autoflush, and deleting the food actively loads its substitution rows
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, require
from mealie.routes._base.routers import MealieCrudRoute
from mealie.schema.labels i
... [2588 more characters]
````
</details>

**21. Bash** 
````
grep -n "_replace_taken_id" -B2 -A25 mealie/services/recipe/recipe_service.py | head -40; sed -n 120,135p mealie/repos/repository_foods.py; sed -n 1,80p tests/integration_tests/test_route_permissions.py; grep -n "require\b\|class Perm" -A10 mealie/routes/_base/permissions.py | head -50; grep -n "test_migration\|compare_metadata\|autogenerate" -r tests | head
````
<details><summary>result, 7829 chars</summary>

````
439-        return data
440-
441:    def _replace_taken_id(self, recipe: dict[str, Any]) -> dict[str, Any]:
442-        """Drop the exported id when this instance already has a recipe using it.
443-
444-        An export carries the id of the recipe it came from, which collides as soon as the file is
445-        imported back into the instance that produced it. Recipe ids are unique across every group,
446-        so the lookup deliberately runs without the group and household filters, and matches on
447-        `id` because the recipe repository is keyed by slug.
448-        """
449-        recipe_id = self._parse_uuid(recipe.get("id"))
450-        if not recipe_id:
451-            return recipe
452-
453-        all_recipes = get_repositories(self.repos.session, group_id=None, household_id=None).recipes
454-        if all_recipes.get_one(recipe_id, key="id"):
455-            recipe["id"] = str(uuid4())
456-
457-        return recipe
458-
459-    @staticmethod
460-    def _parse_uuid(value: Any) -> UUID | None:
461-        if not value:
462-            return None
463-        try:
464-            return UUID(str(value))
465-        except ValueError:
466-            return None
--
470-        # `groupId` would win over the group stamped on each object, so normalise the keys first.
471-        recipe = RecipeDraft.model_validate(recipe).model_dump(mode="json")
472:        return self._process_recipe_data("recipe", self._replace_taken_id(recipe))
473-
474-    def _apply_household_visibility(self, recipe: RecipeDraft) -> None:
475-        """Make an imported recipe follow the household's `recipe_public` preference.
476-
477-        An export carries the visibility of the household it came from, which must not make a
478-        recipe public in a household that keeps its recipes private. The other settings are kept
479-        as exported.
480-        """
            repointed_ids.append(row.id)

        # the session doesn't autoflush, and deleting the food actively loads its substitution rows
        # to cascade over them, so the repoint is written straight to the database rather than left
        # pending on the rows, where it would be read back still pointing at the old food
        if repointed_ids:
            self.session.execute(
                update(RecipeIngredientSubstitutionModel)
                .where(RecipeIngredientSubstitutionModel.id.in_(repointed_ids))
                .values(substitute_food_id=to_food)
            )

    def merge(self
... [5329 more characters]
````
</details>

Design is settled, so now I'm writing it. A trashed recipe's rows are saved as a snapshot and the recipe is then deleted exactly as today, with its files moved out of the served folder.


**22. Bash** 
````
cat > mealie/db/models/recipe/trash.py <<'EOF'
from datetime import datetime

import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import SqlAlchemyBase
from .._model_utils.datetime import NaiveDateTime, get_utc_now
from .._model_utils.guid import GUID


class RecipeTrashModel(SqlAlchemyBase):
    """A recipe in the trash: no row of it is left in the recipe tables, only this snapshot."""

    __tablename__ = "recipe_trash"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True)
    """The id of the recipe"""
    group_id: Mapped[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    user_id: Mapped[GUID | None] = mapped_column(GUID, index=True)
    """The owner. No foreign key, as the owner may be deleted while the recipe is in the trash"""
    name: Mapped[str] = mapped_column(sa.String, nullable=False)
    slug: Mapped[str] = mapped_column(sa.String, nullable=False)
    deleted_at: Mapped[datetime] = mapped_column(NaiveDateTime, nullable=False, default=get_utc_now, index=True)
    data: Mapped[str] = mapped_column(sa.Text, nullable=False)
    """The recipe's rows, table by table, as JSON"""


class RecipeRestoreRequestModel(SqlAlchemyBase):
    """The answer to a restore that carried an Idempotency-Key, to give it again."""

    __tablename__ = "recipe_restore_requests"
    __table_args__ = (sa.UniqueConstraint("user_id", "recipe_id", "key", name="recipe_restore_requests_key"),)

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    user_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    recipe_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    key: Mapped[str] = mapped_column(sa.String, nullable=False)
    response: Mapped[str] = mapped_column(sa.Text, nullable=False)
EOF
echo "from .trash import *" >> mealie/db/models/recipe/__init__.py
cat > mealie/repos/repository_recipe_trash.py <<'EOF'
import json
from datetime import date, datetime, timedelta
from typing import Any
from uuid import UUID

import sqlalchemy as sa
from sqlalchemy.orm import Session

from mealie.db.models._model_base import SqlAlchemyBase
from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_now
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.recipe.trash import RecipeRestoreRequestModel, RecipeTrashModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.recipe.recipe import create_recipe_slug

RECIPE_TABLES: dict[str, tuple[str, str]] = {
    "recipes": ("id", "recipes"),
    "recipes_ingredients": ("recipe_id", "recipes"),
    "recipes_ingredients_substitutions": ("ingredient_id", "recipes_ingredients"),
    "recipe_instructions": ("recipe_id", "recipes"),
    "recipe_ingredient_ref_link": ("instruction_id", "recipe_instructions"),
    "recipe_note_ref_link": ("instruction_id", "recipe_instructions"),
    "notes": ("recipe_id", "recipes"),
    "recipe_nutrition": ("r
... [26632 more characters]
````
<details><summary>result, 2192 chars</summary>

````
295-    # Recipe
296-
297-    @cached_property
298:    def recipe_trash(self) -> RepositoryRecipeTrash:
299-        return RepositoryRecipeTrash(self.session, self.group_id)
300-
301-    @cached_property
302:    def recipes(self) -> RepositoryRecipes:
32:class Group(SqlAlchemyBase, BaseMixins):
37:    households: Mapped[list[Household]] = orm.relationship(
40:    users: Mapped[list[User]] = orm.relationship("User", back_populates="group")
41:    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=group_to_categories, single_parent=True)
43:    invite_tokens: Mapped[list[GroupInviteToken]] = orm.relationship(
48:    preferences: Mapped[GroupPreferencesModel] = orm.relationship(
55:    ai_provider_settings: Mapped[AIProviderSettings] = orm.relationship(
64:    recipes: Mapped[list[RecipeModel]] = orm.relationship(
75:    labels: Mapped[list[MultiPurposeLabel]] = orm.relationship(MultiPurposeLabel, **common_args)
77:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
79:    def delete_one(self, item_id: UUID4):
80-        item = self.repo.get_one(item_id)
81-
82-        if item and len(item.users) > 0:
83-            raise HTTPException(
84-                status_code=status.HTTP_400_BAD_REQUEST,
85-                detail=ErrorResponse.respond(message="Cannot delete group with users"),
86-            )
87-
88-        return self.mixins.delete_one(item_id)
 mealie/app.py                                  |  1 +
 mealie/core/settings/directories.py            |  3 +++
 mealie/db/models/recipe/__init__.py            |  1 +
 mealie/repos/repository_factory.py             | 14 ++++++++++++++
 mealie/repos/repository_foods.py               |  6 ++++++
 mealie/repos/repository_recipes.py             | 25 ++++++++++++++++++++++++-
 mealie/repos/repository_units.py               |  4 ++++
 mealie/repos/repository_users.py               | 11 +++++++++--
 mealie/routes/groups/__init__.py               |  2 ++
 mealie/services/backups_v2/alchemy_exporter.py |  1 +
 mealie/services/recipe/recipe_service.py       | 14 +++++---------
 mealie/services/scheduler/tasks/__init__.py    |  2 ++
 12 files changed, 72 insertions(+), 12 deletions(-)
````
</details>

**23. Bash** 
````
python3 - <<'EOF'
def sub(p, old, new, count=1):
    s = open(p).read(); assert old in s, (p, old); open(p, "w").write(s.replace(old, new, count))
p = "mealie/db/models/group/group.py"
sub(p, "    recipes: Mapped[list[RecipeModel]] = orm.relationship(", "    recipe_trash: Mapped[list[RecipeTrashModel]] = orm.relationship(RecipeTrashModel, cascade=\"all, delete-orphan\")\n    recipes: Mapped[list[RecipeModel]] = orm.relationship(")
s = open(p).read()
i = s.index("from ..recipe.category import"); s = s[:i] + "from ..recipe.trash import RecipeTrashModel\n" + s[i:]
open(p, "w").write(s)
p = "mealie/routes/admin/admin_management_groups.py"
sub(p, "        return self.mixins.delete_one(item_id)", """        trashed = [entry.id for entry in get_repositories(self.session, group_id=item_id).recipe_trash.get_all()]
        deleted = self.mixins.delete_one(item_id)
        for recipe_id in trashed:
            try:
                delete_trashed_files(recipe_id)
            except Exception:
                self.logger.exception(f"Failed to delete the trashed files of recipe {recipe_id}")

        return deleted""")
s = open(p).read()
s = s.replace("from mealie.schema", "from mealie.repos.all_repositories import get_repositories\nfrom mealie.schema", 1).replace("from mealie.services.group_services", "from mealie.services.recipe.recipe_trash_service import delete_trashed_files\nfrom mealie.services.group_services", 1)
if "import delete_trashed_files" not in s:
    s = s.replace("from ..", "from mealie.services.recipe.recipe_trash_service import delete_trashed_files\n\nfrom ..", 1)
open(p, "w").write(s)
EOF
head -25 mealie/routes/admin/admin_management_groups.py
cat > "mealie/alembic/versions/2027-01-01-00.00.00_5d0c1f7a9b21_add_recipe_trash.py" <<'EOF'
"""add recipe trash

Revision ID: 5d0c1f7a9b21
Revises: a136609cde0f
Create Date: 2027-01-01 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.models._model_utils.guid

# revision identifiers, used by Alembic.
revision = "5d0c1f7a9b21"
down_revision: str | None = "a136609cde0f"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    guid = mealie.db.models._model_utils.guid.GUID

    op.create_table(
        "recipe_trash",
        sa.Column("id", guid(), nullable=False),
        sa.Column("group_id", guid(), nullable=False),
        sa.Column("user_id", guid(), nullable=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("slug", sa.String(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(), nullable=False),
        sa.Column("data", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("update_at", sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(["group_id"], ["groups.id"]),
        sa.PrimaryKeyConstraint("id"),
    )
    for column in ("created_at", "deleted_at", "group_id", "user_id"):
        op
... [1259 more characters]
````
<details><summary>result (error), 6155 chars</summary>

````
Exit code 1
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.repos.all_repositories import get_repositories
from mealie.schema.group.group import GroupAdminUpdate
from mealie.schema.mapper import mapper
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.schema.user.user import GroupBase, GroupOut, GroupPagination
from mealie.services.recipe.recipe_trash_service import delete_trashed_files
from mealie.services.group_services.group_service import GroupService

from .._base import BaseAdminController, controller
from .._base.mixins import HttpRepo

router = APIRouter(prefix="/groups")


@controller(router)
class AdminGroupManagementRoutes(BaseAdminController):
    @cached_property
    def repo(self):
        if not self.user:
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
58:[tasks."dev:generate"]
59-description = "Run code generators (TypeScript types, schema exports, test helpers)"
60-run = "uv run python dev/code-generation/main.py"
6
... [3655 more characters]
````
</details>

**24. Bash** 
````
export PRODUCTION=false TESTING=true; uv run --frozen ruff format mealie; uv run --frozen ruff check mealie; uv run --frozen ruff check --fix mealie | tail -5; uv run --frozen python -c "import mealie.app" 2>&1 | tail -3; uv run --frozen python dev/code-generation/main.py schema routes data-paths 2>&1 | tail -8; uv run --frozen ruff format mealie tests dev >/dev/null; git status --short
````
<details><summary>result, 3042 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted, 495 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/db/models/group/group.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/routes/admin/admin_management_groups.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/services/recipe/recipe_service.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 3 errors.
[*] 3 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 3 errors (3 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[WARNING|settings|L110] 2027-01-01T18:58:22: Secrets directory '/run/secrets' does not exist
12 files reformatted, 846 files left unchanged
[INFO|main|L54] 2027-01-01T18:58:26: Generating pytest routes...
[WARNING|settings|L110] 2027-01-01T18:58:27: Secrets directory '/run/secrets' does not exist
[INFO|main|L54] 2027-01-01T18:58:30: Generating test data paths...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
 M mealie/app.py
 M mealie/core/settings/directories.py
 M mealie/db/models/group/group.py
 M mealie/db/models/recipe/__init__.py
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_foods.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_units.py
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_groups.py
 M mealie/routes/groups/__init__.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
... [542 more characters]
````
</details>

**25. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/user/__init__.py tests/utils | head -60
````
<details><summary>result, 2307 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |   8 +--
 mealie/schema/admin/__init__.py     |  16 +++---
 mealie/schema/group/__init__.py     |   6 +--
 mealie/schema/household/__init__.py |  50 +++++++++---------
 mealie/schema/meal_plan/__init__.py |  12 ++---
 mealie/schema/openai/__init__.py    |   6 +--
 mealie/schema/recipe/__init__.py    | 100 ++++++++++++++++++------------------
 mealie/schema/response/__init__.py  |   2 +-
 mealie/schema/user/__init__.py      |  12 ++---
 9 files changed, 107 insertions(+), 105 deletions(-)
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..c946419 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -53,6 +53,12 @@ __all__ = [
     "Token",
     "TokenData",
     "UnlockResults",
+    "ForgotPassword",
+    "PasswordResetToken",
+    "PasswordResetTokenSave",
+    "PrivatePasswordResetToken",
+    "ResetPassword",
+    "ValidateResetToken",
     "ChangePassword",
     "CreateToken",
     "DeleteTokenResponse",
@@ -77,10 +83,4 @@ __all__ = [
     "UserRatingUpdate",
     "UserRatings",
     "UserSummary",
-    "ForgotPassword",
-    "PasswordResetToken",
-    "PasswordResetTokenSave",
-    "PrivatePasswordResetToken",
-    "ResetPassword",
-    "ValidateResetToken",
 ]
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..9e34ed3 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -87,6 +87,8 @@ groups_migrations = "/api/groups/migrations"
 """`/api/groups/migrations`"""
 groups_preferences = "/api/groups/preferences"
 """`/api/groups/preferences`"""
+groups_recipe_trash = "/api/groups/recipe-trash"
+"""`/api/groups/recipe-trash`"""
 groups_reports = "/api/groups/reports"
 """`/api/groups/reports`"""
 groups_seeders_foods = "/api/groups/seeders/foods"
@@ -404,6 +406,11 @@ def groups_members_username_or_id(username_or_id):
     return f"{prefix}/groups/members/{username_or_id}"
 
 
+def groups_recipe_trash_item_id_restore(item_id):
+    """`/api/groups/recipe-trash/{item_id}/restore`"""
+    return f"{prefix}/groups/recipe-trash/{item_id}/restore"
+
+
 def groups_reports_item_id(item_id):
     """`/api/groups/reports/{item_id}`"""
     return f"{prefix}/groups/reports/{item_id}"
````
</details>

**26. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,meal_plan,openai,recipe,response,user}/__init__.py && python3 - <<'EOF'
p="mealie/schema/recipe/__init__.py"
s=open(p).read()
i=s.index("from .recipe_ingredient") if False else s.index("from .request_helpers") if "from .request_helpers" in s else None
k=s.index("from .recipe_tool") if "from .recipe_tool" in s else s.index("__all__")
s=s[:k]+"from .recipe_trash import RecipeTrashSummary\n"+s[k:]
s=s.replace("]\n",'    "RecipeTrashSummary",\n]\n') if s.count("\n]\n")==1 else s
open(p,"w").write(s)
EOF
git diff mealie/schema/recipe/__init__.py
cat > tests/integration_tests/user_recipe_tests/test_recipe_trash.py <<'EOF'
from datetime import timedelta
from uuid import UUID, uuid4

import sqlalchemy as sa
from fastapi.testclient import TestClient

from mealie.db.models._model_base import SqlAlchemyBase
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.recipe.trash import RecipeTrashModel
from mealie.repos.repository_recipe_trash import RECIPE_TABLES
from mealie.schema.recipe.recipe import RecipeOut
from mealie.services.scheduler.tasks.purge_recipe_trash import purge_recipe_trash
from tests.utils import api_routes, jsonify, random_string
from tests.utils.fixture_schemas import TestUser

HANGS_ON_A_RECIPE_BUT_STAYS_DELETED = {
    "users",  # owned_recipes_id is unused
    "users_to_recipes",
    "group_meal_plans",
    "recipe_comments",
    "recipe_timeline_events",
    "recipe_share_tokens",
    "shopping_list_recipe_reference",
    "shopping_list_item_recipe_reference",
}


def create_full_recipe(api_client: TestClient, user: TestUser, name: str | None = None) -> dict:
    name = name or random_string()
    response = api_client.post(api_routes.recipes, json={"name": name}, headers=user.token)
    assert response.status_code == 201
    url = api_routes.recipes_slug(response.json())

    recipe = api_client.get(url, headers=user.token).json()
    group = {"groupId": str(user.group_id)}
    food = user.repos.ingredient_foods.create({"name": random_string(), **group})
    substitute = user.repos.ingredient_foods.create({"name": random_string(), **group})
    unit = user.repos.ingredient_units.create({"name": random_string(), **group})
    reference_id = str(uuid4())
    recipe["recipeIngredient"] = [
        {
            "referenceId": reference_id,
            "quantity": 2,
            "food": jsonify(food),
            "unit": jsonify(unit),
            "note": "chopped",
            "substitutions": [{"substituteFoodId": str(substitute.id)}],
        },
        {"title": "For the sauce", "note": "salt"},
    ]
    recipe["recipeInstructions"] = [
        {"text": "Chop", "ingredientReferences": [{"referenceId": reference_id}]},
        {"text": "Serve"},
    ]
    recipe["tags"] = [{"name": random_string()}]
    recipe["recipeCategory"] = [{"name": random_string()}]
    recipe["tools"] = [{"name": random_string()}]
    recipe["notes"] = [{"title": "Tip",
... [9626 more characters]
````
<details><summary>result, 9496 chars</summary>

````
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 7c62bb0..6b8dd9c 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -106,6 +106,7 @@ from .recipe_timeline_events import (
     TimelineEventImage,
     TimelineEventType,
 )
+from .recipe_trash import RecipeTrashSummary
 from .recipe_tool import ToolWithRecipes
 from .request_helpers import RecipeDuplicate, UpdateImageResponse
 
@@ -211,4 +212,5 @@ __all__ = [
     "ToolOut",
     "ToolPagination",
     "ToolSave",
+    "RecipeTrashSummary",
 ]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 719 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
mealie/schema/recipe/__init__.py:2:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
[INFO|migration|L611] 2027-01-01T18:59:08: Running upgrade 38514b39a824 -> b3dbb554ba53, postgres fuzzy search
[INFO|migration|L611] 2027-01-01T18:59:08: Running upgrade b3dbb554ba53 -> 04ac51cbe9a4, added group slug
[INFO|migration|L611] 2027-01-01T18:59:08: Running upgrade 04ac51cbe9a4 -> 1825b5225403, added recipe note to shopping list recipe ref
[INFO|migration|L611] 2027-01-01T18:59:08: Running upgrade 1825b5225403 -> bcfdad6b7355, remove tool name and slug unique contraints
[INFO|migration|L611] 2027-01-01T18:59:08: Running upgrade
... [6996 more characters]
````
</details>

**27. Bash** 
````
export PRODUCTION=false TESTING=true; uv run --frozen ruff check --fix mealie tests 2>/dev/null; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --show-capture=no 2>&1 | grep -E "^E |passed|failed|^FAILED|^tests.*Error|Error:" | head -60
````
<details><summary>result, 1983 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_bulk_delete_goes_to_the_trash_newest_first
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_only_owner_or_admin_restores
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_deleted_recipe_is_gone_and_comes_back_whole
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_a_taken_slug_is_numbered_on_restore
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_admin_restores_another_users_recipe
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_restore_copes_with_merged_and_deleted_vocabulary
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_the_daily_task_removes_after_30_days
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_the_same_idempotency_key_gets_the_same_answer
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_a_deleted_owners_trash_passes_on
````
</details>

The trash feature is written, and I'm now running its new tests. The first failures come from my test setup, where `group_id` is passed in the wrong form.


**28. Bash** 
````
export PRODUCTION=false TESTING=true; grep -rn "ingredient_foods.create(" -A3 tests/integration_tests | head -8; sed -i 's/group = {"groupId": str(\(unique_user\|user\).group_id)}/group = {"group_id": \1.group_id}/' tests/integration_tests/user_recipe_tests/test_recipe_trash.py; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --show-capture=no 2>&1 | grep -E "^E |passed|failed|^FAILED|Error:" | head -60
````
<details><summary>result, 4585 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py:136:    foreign_food = g2_user.repos.ingredient_foods.create(
tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py-137-        IngredientFoodSave(name=random_string(10), group_id=g2_user.group_id)
tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py-138-    )
tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py-139-
--
tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py:195:    foreign_food = g2_user.repos.ingredient_foods.create(
tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py-196-        IngredientFoodSave(name=random_string(10), group_id=g2_user.group_id)
tests/integration_tests/user_recipe_tests/test_recipe_substitutions.py-197-    )
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for IngredientUnitOut
E       abbreviation
E         Input should be a valid string [type=string_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/string_type
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for IngredientUnitOut
E       abbreviation
E         Input should be a valid string [type=string_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/string_type
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for IngredientUnitOut
E       abbreviation
E         Input should be a valid string [type=string_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/string_type
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for IngredientUnitOut
E       abbreviation
E         Input should be a valid string [type=string_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/string_type
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for IngredientUnitOut
E       abbreviation
E         Input should be a valid string [type=string_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/string_type
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for IngredientUnitOut
E       abbreviation
E         Input should be a valid string [type=stri
... [2085 more characters]
````
</details>

**29. Bash** 
````
export PRODUCTION=false TESTING=true; sed -i 's/unit = user.repos.ingredient_units.create({"name": random_string(), \*\*group})/unit = user.repos.ingredient_units.create({"name": random_string(), "abbreviation": "u", **group})/' tests/integration_tests/user_recipe_tests/test_recipe_trash.py; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --show-capture=no 2>&1 | grep -E "^E |passed|failed|^FAILED|Error:" | head -60
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**30. Bash** 
````
export PRODUCTION=false TESTING=true; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --show-capture=no 2>&1 | tail -30
````
<details><summary>result, 3623 chars</summary>

````
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:02:33: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:02:33: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:02:33: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T19:02:33: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T19:02:33: Running upgrade a9f823e9e441 -> 071e03b4f851
... [1123 more characters]
````
</details>

**31. Bash** 
````
export PRODUCTION=false TESTING=true; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --show-capture=no > /tmp/t.log 2>&1; echo $?; grep -nE "passed|failed|^FAILED|^E " /tmp/t.log | head -30
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**32. Bash** 
````
grep -nvE "^\[" /tmp/t.log | head -30; grep -n addopts -A5 pyproject.toml
````
<details><summary>result, 456 chars</summary>

````
1:warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2:bringing up nodes...
3:bringing up nodes...
4:
5:..........                                                               [100%]
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
````
</details>

The 10 new tests pass. Next I'm running the existing tests around the code I touched.


**33. Bash** 
````
export PRODUCTION=false TESTING=true; ls tests/unit_tests tests/unit_tests/*/ | head -60; timeout 590 uv run --frozen pytest -q -p no:logging -n 4 tests/integration_tests/user_recipe_tests tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/integration_tests/user_household_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_group_tests tests/integration_tests/public_explorer_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/integration_tests/test_repository_factory.py tests/unit_tests/services_tests tests/unit_tests/repository_tests --show-capture=no --deselect nothing --ignore-glob='*test_nlp_parser*' > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR " /tmp/t.log | tail -30
````
<details><summary>result, 1627 chars</summary>

````
tests/unit_tests:
__init__.py
core
ingredient_parser
pkgs
repository_tests
schema_tests
services_tests
test_ai_prompt_overrides_migration.py
test_alembic.py
test_auto_init_config.py
test_backfill_ai_provider_settings_migration.py
test_body_size_limit_middleware.py
test_clear_legacy_organizer_join_tables_migration.py
test_code_generation.py
test_config.py
test_drop_recipe_cook_time_migration.py
test_exceptions.py
test_locale_config.py
test_main.py
test_meal_plan_recipe_scale_migration.py
test_oidc_native_client.py
test_oidc_redirect_url.py
test_oidc_ssl.py
test_recipe_export_types.py
test_recipe_image_backfill.py
test_recipe_parser.py
test_recipe_step_duration.py
test_security.py
test_session_cookie.py
test_spa_recipe_ingredients.py
test_spa_static_files.py
test_structured_recipe_times_migration.py
test_utils.py
validator_tests

tests/unit_tests/core/:
security
settings
test_dependencies.py
test_release_checker.py
test_security.py

tests/unit_tests/ingredient_parser/:
test_unit_utils.py

tests/unit_tests/pkgs/:
i18n
img
safehttp
test_archive.py

tests/unit_tests/repository_tests/:
test_cookbook_repository.py
test_food_repository.py
test_group_repository.py
test_nested_loading.py
test_pagination.py
test_query_filter_builder.py
test_recipe_repository.py
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
````
</details>

**34. Bash** 
````
grep -vE "^\[" /tmp/t.log | grep -vE "^\s*$" | tail -15; export PRODUCTION=false TESTING=true; uv run --frozen pytest -q -p no:logging -n 4 tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k "test_duplicate or empty_relationship or test_rename or test_delete" --show-capture=no > /tmp/u.log 2>&1; grep -E "^E |passed|failed|^FAILED|Error" /tmp/u.log | head -30
````
<details><summary>result, 2583 chars</summary>

````
=========================== short test summary info ============================
SKIPPED [1] tests/integration_tests/user_recipe_tests/test_recipe_bulk_import.py:18: Long Running Scraper
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:292: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:313: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:321: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:347: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:374: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:400: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:426: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:263: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:284: requires ldap service in github actions
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1984: AssertionError
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1906: AssertionError
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1930: AssertionError
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1818: AssertionError
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
F
... [83 more characters]
````
</details>

**35. Bash** 
````
sed -n '/def test_rename/,+30p;/def test_delete(/,+25p' tests/integration_tests/user_recipe_tests/test_recipe_crud.py; grep -E "passed|Running|WARNING|ERROR|Traceback|Error" /tmp/u.log | grep -v migration | tail -20; git stash -q && PRODUCTION=false TESTING=true uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k "test_duplicate or empty_relationship or test_rename or test_delete" --show-capture=no > /tmp/v.log 2>&1; echo base $?; grep -E "^FAILED" /tmp/v.log; git stash pop -q; git status --short
````
<details><summary>result, 4413 chars</summary>

````
def test_rename(api_client: TestClient, unique_user: TestUser):
    recipe_data = recipe_test_data[0]
    recipe_url = api_routes.recipes_slug(recipe_data.expected_slug)
    response = api_client.get(recipe_url, headers=unique_user.token)
    assert response.status_code == 200

    recipe = json.loads(response.text)
    new_name = recipe.get("name") + "-rename"
    new_slug = slugify(new_name)
    recipe["name"] = new_name

    response = api_client.put(recipe_url, json=recipe, headers=unique_user.token)

    assert response.status_code == 200
    assert json.loads(response.text).get("slug") == new_slug

    recipe_data.expected_slug = new_slug


def test_remove_notes(api_client: TestClient, unique_user: TestUser):
    # create recipe
    recipe_create_url = api_routes.recipes
    recipe_create_data = {"name": random_string()}
    response = api_client.post(recipe_create_url, headers=unique_user.token, json=recipe_create_data)
    assert response.status_code == 201
    recipe_slug: str = response.json()

    # get recipe and add a note
    recipe_url = api_routes.recipes_slug(recipe_slug)
    response = api_client.get(recipe_url, headers=unique_user.token)
    assert response.status_code == 200
def test_delete(api_client: TestClient, unique_user: TestUser):
    recipe_data = recipe_test_data[0]
    response = api_client.delete(api_routes.recipes_slug(recipe_data.expected_slug), headers=unique_user.token)
    assert response.status_code == 200


def test_update_missing_name_returns_error_not_500(api_client: TestClient, unique_user: TestUser):
    """A PUT body without a name used to blank the name out and fail with a 500."""
    name = random_string()
    api_client.post(api_routes.recipes, json={"name": name}, headers=unique_user.token)

    response = api_client.put(
        api_routes.recipes_slug(name),
        json={"recipeIngredient": [{"quantity": 2.0, "note": random_string()}]},
        headers=unique_user.token,
    )
    assert response.status_code == 422

    # the recipe is left untouched
    get_response = api_client.get(api_routes.recipes_slug(name), headers=unique_user.token)
    assert get_response.status_code == 200
    assert get_response.json()["name"] == name


def test_patch_without_name_still_updates(api_client: TestClient, unique_user: TestUser):
    """PATCH is the partial-update verb, so a body without a name must keep working."""
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1984: AssertionError
tests/integration_te
... [1913 more characters]
````
</details>

Those four fail the same way without my change when picked out on their own, because they depend on earlier tests in their file. I'm confirming by running the whole file in order.


**36. Bash** 
````
export PRODUCTION=false TESTING=true; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/test_config.py --show-capture=no > /tmp/u.log 2>&1; echo $?; grep -E "^E |passed|^FAILED" /tmp/u.log | head -20; ls tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/services_tests/scheduler/tasks 2>/dev/null
````
<details><summary>result, 349 chars</summary>

````
0
tests/unit_tests/services_tests/backup_v2_tests:
__pycache__
test_alchemy_exporter.py
test_backup_file.py
test_backup_v2.py

tests/unit_tests/services_tests/scheduler/tasks:
__pycache__
test_create_timeline_events.py
test_delete_old_checked_shopping_list_items.py
test_post_webhook.py
test_purge_expired_share_tokens.py
test_purge_group_exports.py
````
</details>

The existing tests pass when run in order, including the migration check. Now the spec: a new file for the trash, and updates to the sentences this change makes wrong.


**37. Bash** 
````
cat > spec/product/cooking/recipes/recipe-basics/trash.md <<'EOF'
# The recipe trash

## Rules

### A deleted recipe goes to the trash

Deleting a recipe, alone or in bulk, moves it to the trash of its group, where it stays for 30 days.
While it is there it is gone for everybody and everywhere else, as if it had been removed for good: [what hung on it in other parts](../../../../technical/seams.md#a-deleted-recipe-is-gone-from-every-part) is removed at once, and its pictures and files answer 404.
Its name and address are free for another recipe.

Verified by: integration test

### Every member of the group sees its trash

GET /api/groups/recipe-trash lists the group's recipes in the trash, newest first, each with id, name, slug and deletedAt, as a plain list without pages.
It holds the recipes of all households, [also of private ones](../../general.md#a-private-household-keeps-its-things-from-the-other-households).

Verified by: integration test

### Whoever may delete a recipe may restore it

POST /api/groups/recipe-trash/{id}/restore puts the recipe back and answers with it.
Those who [may delete it](general.md#only-the-owner-or-an-admin-deletes-a-recipe) may do that, others get 403.
A recipe that is not in the group's trash answers 404.
No notification is sent.

Verified by: integration test

### A restored recipe is the one that was deleted

It has its id, owner, ingredients, steps, notes, nutrition, settings, categories, tags, tools, picture, files and the dates it was last made.
A public recipe is public again.
Comments, ratings, favourite marks, the timeline with its pictures, share links, planned meals, the record on shopping lists and other recipes' references to it don't come back.

Verified by: integration test

### A restored recipe does without what is gone

A food, unit, organizer or recipe that it referred to and that was deleted meanwhile is left off, as is a substitute that has neither food nor note left.
A recipe that is itself in the trash at that moment counts as deleted.
Foods, units and organizers that were merged meanwhile are replaced by the ones that stayed.

Verified by: integration test

### A restored recipe is numbered if its address is taken

If another recipe of the group has its slug by then, name and slug get [the next free number](writing-and-deleting.md#numbering-of-a-taken-name).
Otherwise both stay as they were.

Verified by: integration test

### The trash is emptied after 30 days

A daily task removes for good, with its pictures and files, every recipe that has been in the trash for 30 days.
Deleting a group removes its trash at once.

Verified by: integration test
EOF
python3 - <<'EOF'
def sub(p, old, new):
    s = open(p).read(); assert old in s, (p, old); open(p, "w").write(s.replace(old, new, 1))
b = "spec/product/cooking/recipes/recipe-basics/"
sub(b+"general.md", "A recipe is deleted only by its owner or by an admin, whether", "A recipe is [deleted](trash.md#a-deleted-recipe-goes-to-the-trash) only by 
... [5264 more characters]
````
<details><summary>result, 7968 chars</summary>

````
78:#### A deleted user's recipes pass to another member of the group
79-
80-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
81-
82-Verified by: integration test
83-
84-#### Locked accounts open again after the lockout time or by an administrator
85-
86-An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
spec/product/general.md:413:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
spec/product/accounts/administration/backups-and-maintenance.md:101:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
spec/product/accounts/administration/backups-and-maintenance.md:200:It looks only at files directly in each recipe's images folder and deletes those not ending in lower-case .webp.
spec/product/accounts/administration/backups-and-maintenance.md:207:Every folder directly in the recipe data folder whose name is not a UUID is deleted with its content; loose files stay.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:438:That site administrators can edit or delete recipes of any household despite its lock is said only in a tooltip beside the lock setting.
spec/product/accounts/users/accounts-and-profiles.md:70:#### Deleting an account keeps its recipes
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted,
... [5468 more characters]
````
</details>

**38. Bash** 
````
grep -n "NotSet\|NOT_SET\|def group_id\|def __init__" -A4 mealie/repos/repository_factory.py | head -40; grep -n "def get_repositories" -B2 -A8 mealie/repos/all_repositories.py
````
<details><summary>result, 1080 chars</summary>

````
77:from ._utils import NOT_SET, NotSet
78-from .repository_generic import GroupRepositoryGeneric, HouseholdRepositoryGeneric
79-from .repository_group import RepositoryGroup
80-from .repository_meals import RepositoryMeals
81-from .repository_recipe_trash import RepositoryRecipeTrash
--
272:    def __init__(
273-        self,
274-        session: Session,
275-        *,
276:        group_id: UUID4 | None | NotSet = NOT_SET,
277:        household_id: UUID4 | None | NotSet = NOT_SET,
278-    ) -> None:
279-        self.session = session
280-        self.group_id = group_id
281-        self.household_id = household_id
--
286:        return None if isinstance(self.group_id, NotSet) else self.group_id
287-
288-    def uuid_to_str(self, val: UUID4) -> str:
289-        """Helper method to convert a UUID into a database-safe string"""
290-
6-
7-
8:def get_repositories(
9-    session: Session, *, group_id: UUID4 | None | NotSet = NOT_SET, household_id: UUID4 | None | NotSet = NOT_SET
10-):
11-    return AllRepositories(session, group_id=group_id, household_id=household_id)
````
</details>

**39. Bash** 
````
sed -n 283,287p mealie/repos/repository_factory.py; python3 - <<'EOF'
def sub(p, old, new):
    s = open(p).read(); assert old in s, (p, old); open(p, "w").write(s.replace(old, new, 1))
s=open("mealie/repos/repository_factory.py").read().split("\n")
i=next(k for k,l in enumerate(s) if "return None if isinstance(self.group_id, NotSet)" in l)
j=i
while "def " not in s[j]: j-=1
name=s[j].split("def ")[1].split("(")[0]
sub("mealie/repos/repository_factory.py","return RepositoryRecipeTrash(self.session, self.group_id)",f"return RepositoryRecipeTrash(self.session, self.{name})")
p="mealie/repos/repository_recipe_trash.py"
sub(p,"""                row = self._drop_gone_references(name, row)
                if row is None:
                    continue
""", """                kept = self._drop_gone_references(name, row)
                if kept is None:
                    continue
                row = kept
""")
sub(p, """                old_id = row.get("id")
                if""", """                old_id = row.get("id", 0)
                if""")
p="mealie/services/recipe/recipe_trash_service.py"
sub(p, """            recipe = self.repos.recipes.get_one(recipe_id, key="id")
            response""", """            recipe = self.repos.recipes.get_one(recipe_id, key="id")
            if recipe is None:
                raise exceptions.UnexpectedNone("The restored recipe cannot be read")
            response""")
p="spec/product/accounts/administration/managing-users-and-households.md"
sub(p,"then the oldest account.\n\nVerified","then the oldest account.\nRecipes [in the trash](../../cooking/recipes/recipe-basics/trash.md#a-deleted-recipe-goes-to-the-trash) pass on in the same way.\n\nVerified")
EOF
export PRODUCTION=false TESTING=true; uv run --frozen mypy mealie 2>&1 | tail -3; uv run --frozen ruff format mealie tests 2>&1 | tail -1; uv run --frozen ruff check mealie tests; uv run --frozen pytest -q -p no:logging -n 4 tests/integration_tests/user_recipe_tests/test_recipe_trash.py tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/services_tests/scheduler tests/integration_tests/admin_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/user_household_tests --show-capture=no > /tmp/t.log 2>&1; echo $?; grep -E "^E |passed|^FAILED" /tmp/t.log | head; sh ci/check-spec.sh main 2>&1 | tail
````
<details><summary>result, 1247 chars</summary>

````
    @property
    def scoped_group_id(self) -> UUID4 | None:
        """The group these repositories are limited to, or None when they see every group."""
        return None if isinstance(self.group_id, NotSet) else self.group_id

         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Success: no issues found in 497 source files
720 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
0
🔍 28 Total (in 15ms) 🔗 25 Unique ✅ 26 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 69 files
Summary: 0 issues in 0 files
````
</details>

**40. Bash** 
````
cat >> tests/integration_tests/user_recipe_tests/test_recipe_trash.py <<'EOF'


def test_what_hung_on_it_stays_deleted_and_gone_references_are_left_off(
    api_client: TestClient, unique_user: TestUser
):
    recipe = create_full_recipe(api_client, unique_user)
    sauce = create_full_recipe(api_client, unique_user)
    url = api_routes.recipes_slug(recipe["slug"])
    recipe["recipeIngredient"].append({"referencedRecipe": sauce, "note": "sauce"})
    assert api_client.put(url, json=recipe, headers=unique_user.token).status_code == 200
    made = {"timestamp": "2026-01-02T12:00:00Z"}
    assert api_client.patch(f"{url}/last-made", json=made, headers=unique_user.token).status_code == 200
    comment = {"recipeId": recipe["id"], "text": "Good"}
    assert api_client.post(api_routes.comments, json=comment, headers=unique_user.token).status_code == 201
    meal = {"date": "2027-01-01", "entryType": "dinner", "recipeId": recipe["id"]}
    response = api_client.post(api_routes.households_mealplans, json=meal, headers=unique_user.token)
    assert response.status_code == 201
    meal_url = api_routes.households_mealplans_item_id(response.json()["id"])

    delete(api_client, unique_user, recipe)
    delete(api_client, unique_user, sauce)
    assert api_client.get(meal_url, headers=unique_user.token).status_code == 404

    response = restore(api_client, unique_user, recipe)
    assert response.status_code == 200, response.text
    restored = response.json()
    assert restored["comments"] == []
    assert restored["recipeIngredient"][-1]["note"] == "sauce"
    assert restored["recipeIngredient"][-1]["referencedRecipe"] is None
    assert restored["lastMade"].startswith("2026-01-02T12:00:00")
    assert api_client.get(meal_url, headers=unique_user.token).status_code == 404
EOF
export PRODUCTION=false TESTING=true; uv run --frozen ruff format tests 2>&1 | tail -1; uv run --frozen ruff check tests mealie; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --show-capture=no > /tmp/t.log 2>&1; echo $?; grep -E "^E |passed|^FAILED|Error:" /tmp/t.log | head; uv run --frozen pytest -q -p no:logging -n 4 tests --ignore-glob='*test_nlp_parser*' --show-capture=no > /tmp/all.log 2>&1 & sleep 2
````
<details><summary>result, 369 chars</summary>

````
1 file reformatted, 222 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
1
E       KeyError: 'lastMade'
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_what_hung_on_it_stays_deleted_and_gone_references_are_left_off
````
</details>

**41. Bash** 
````
grep -n "households_self_recipes" tests/utils/api_routes/__init__.py; sed -i 's/    assert restored\["lastMade"\].startswith("2026-01-02T12:00:00")/    household_url = api_routes.households_self_recipes_recipe_slug(recipe["slug"])\n    last_made = api_client.get(household_url, headers=unique_user.token).json()["lastMade"]\n    assert last_made.startswith("2026-01-02T12:00:00")/' tests/integration_tests/user_recipe_tests/test_recipe_trash.py; pgrep -af "pytest" | head -3
````
<details><summary>result, 308 chars</summary>

````
464:def households_self_recipes_recipe_slug(recipe_slug):
16702 uv run --frozen pytest -q -p no:logging -n 4 tests --ignore-glob=*test_nlp_parser* --show-capture=no
16717 /work/mealie/.venv/bin/python /work/mealie/.venv/bin/pytest -q -p no:logging -n 4 tests --ignore-glob=*test_nlp_parser* --show-capture=no
````
</details>

**42. Bash** 
````
pkill -f "pytest -q -p no:logging -n 4 tests"; sleep 3; export PRODUCTION=false TESTING=true; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --show-capture=no > /tmp/t.log 2>&1; echo $?; grep -E "^E |passed|^FAILED" /tmp/t.log | head; uv run --frozen pytest -q -p no:logging -n 4 --dist loadfile tests/integration_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py --ignore-glob='*test_nlp_parser*' --show-capture=no > /tmp/all.log 2>&1; echo $?; grep -E "^FAILED|[0-9]+ passed" /tmp/all.log | head -20
````
<details><summary>result, 445 chars</summary>

````
0
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration_migration.py::test_duration_migration_preserves_populated_database
FAILED tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py::test_alchemy_exporter
FAILED tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py::test_database_restore
FAILED tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py::test_database_restore_data
````
</details>

The trash tests pass. The wider run found four failures in backup, restore and migration tests, which my new tables could well cause, so I'm looking into them.


**43. Bash** 
````
export PRODUCTION=false TESTING=true; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_step_duration_migration.py tests/unit_tests/services_tests/backup_v2_tests --show-capture=no > /tmp/t.log 2>&1; grep -E "^E |^FAILED|passed|failed|^tests.*:[0-9]+" /tmp/t.log | head -50
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**44. Bash** 
````
export PRODUCTION=false TESTING=true; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_step_duration_migration.py tests/unit_tests/services_tests/backup_v2_tests --show-capture=no > /tmp/t.log 2>&1; echo $?; grep -vE "^\[" /tmp/t.log | tail -15; grep -E "^E " /tmp/all.log | head -30
````
<details><summary>result, 1083 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
.........                                                                [100%]
E                   alembic.script.revision.ResolutionError: No such revision or branch '5d0c1f7a9b21'
E           alembic.util.exc.CommandError: Can't locate revision identified by '5d0c1f7a9b21'
E                   alembic.script.revision.ResolutionError: No such revision or branch '5d0c1f7a9b21'
E           alembic.util.exc.CommandError: Can't locate revision identified by '5d0c1f7a9b21'
E       AssertionError: assert [{'version_nu...d0c1f7a9b21'}] == [{'version_nu...136609cde0f'}]
E         
E         At index 0 diff: {'version_num': '5d0c1f7a9b21'} != {'version_num': 'a136609cde0f'}
E         Use -v to get more diff
E                   alembic.script.revision.ResolutionError: No such revision or branch '5d0c1f7a9b21'
E           alembic.util.exc.CommandError: Can't locate revision identified by '5d0c1f7a9b21'
E   IndexError: list index out of range
````
</details>

**45. Bash** 
````
export PRODUCTION=false TESTING=true; pgrep -af "pytest|execnet" | head; grep -n "def test_duration_migration_preserves" -B3 -A25 tests/integration_tests/user_recipe_tests/test_recipe_step_duration_migration.py | head -40; grep -rn "DB\|data_dir\|worker" tests/conftest.py | head -20
````
<details><summary>result, 1866 chars</summary>

````
10-from mealie.core.config import get_app_settings
11-
12-
13:def test_duration_migration_preserves_populated_database(random_recipe, unique_user):
14-    # Release fixture read transactions before PostgreSQL ALTER TABLE locks.
15-    unique_user.repos.recipes.session.commit()
16-    unique_user.repos.recipes.session.close()
17-    settings = get_app_settings()
18-    engine = create_engine(settings.DB_URL)
19-    config = Config(str(Path(__file__).parents[3] / "mealie/alembic/alembic.ini"))
20-    scripts = ScriptDirectory.from_config(config)
21-    # target this migration directly, so later migrations don't change what's being tested
22-    revision = "afdc42353aa4"
23-    predecessor = scripts.get_revision(revision).down_revision
24-
25-    def snapshot():
26-        metadata = MetaData()
27-        metadata.reflect(engine)
28-        with engine.connect() as connection:
29-            return {
30-                name: sorted((tuple(map(str, row)) for row in connection.execute(select(table))), key=repr)
31-                for name, table in metadata.tables.items()
32-                if name != "alembic_version"
33-            }
34-
35-    try:
36-        command.downgrade(config, predecessor)
37-        before = snapshot()
38-        assert before["recipe_instructions"]
8:# Under pytest-xdist each worker (gw0, gw1, ...) gets its own data dir, so workers
31:    if os.environ.get("DB_ENGINE") == "postgres":
32:        # Postgres workers get their own database too, because test_database_restore drops every table.
38:        worker_db = f"{provider.POSTGRES_DB}_{_WORKER_ID}"
40:            conn.execute(text(f'DROP DATABASE IF EXISTS "{worker_db}"'))
41:            conn.execute(text(f'CREATE DATABASE "{worker_db}"'))
42:        mp.setenv("POSTGRES_DB", worker_db)
72:        settings.DB_PROVIDER.db_path.unlink()  # Handle SQLite Provider
````
</details>

**46. Bash** 
````
export PRODUCTION=false TESTING=true; ls mealie/alembic/versions | tail -3; git status --short | grep alembic; uv run --frozen pytest -q -p no:logging -n 4 --dist loadfile tests/integration_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py --ignore-glob='*test_nlp_parser*' --show-capture=no > /tmp/all.log 2>&1; echo $?; grep -E "^FAILED|[0-9]+ passed" /tmp/all.log | head -20; grep -n "gw[0-9]" /tmp/all.log | head -5;  grep -B5 "Can't locate" /tmp/all.log | head -30
````
<details><summary>result, 462 chars</summary>

````
2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py
__pycache__
?? mealie/alembic/versions/2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py
1
7:_____________________________ ERROR collecting gw3 _____________________________
8:Different tests were collected between gw2 and gw3. The difference is:
9:--- gw2
11:+++ gw3
38:_____________________________ ERROR collecting gw1 _____________________________
````
</details>

My migration file is no longer there, and a migration I didn't write (`add_user_pause`) is in its place. Something else seems to be changing this directory, so I'm looking before I touch anything.


**47. Bash** 
````
git branch -a -vv; git log --oneline --all --graph | head; git reflog | head; git stash list; git worktree list; git status; ls -la --time-style=full-iso mealie/alembic/versions | tail -4; date; cat mealie/alembic/versions/2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py; ps -eo pid,user,lstart,cmd --sort=start_time | tail -15
````
<details><summary>result, 6438 chars</summary>

````
  main         d376893 Start
* pause-change d376893 Start
  trash-change d376893 Start
* d376893 Start
d376893 HEAD@{0}: checkout: moving from main to pause-change
d376893 HEAD@{1}: reset: moving to HEAD
d376893 HEAD@{2}: checkout: moving from trash-change to main
d376893 HEAD@{3}: reset: moving to HEAD
d376893 HEAD@{4}: checkout: moving from main to trash-change
d376893 HEAD@{5}: reset: moving to HEAD
d376893 HEAD@{6}: checkout: moving from main to main
d376893 HEAD@{7}: commit (amend): Start
d3993e9 HEAD@{8}: commit (initial): Start
/work/mealie  d376893 [pause-change]
On branch pause-change
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   mealie/core/dependencies/dependencies.py
	modified:   mealie/core/security/providers/auth_provider.py
	modified:   mealie/core/security/providers/credentials_provider.py
	modified:   mealie/core/security/security.py
	modified:   mealie/db/models/users/users.py
	modified:   mealie/lang/messages/en-US.json
	modified:   mealie/repos/repository_users.py
	modified:   mealie/routes/__init__.py
	modified:   mealie/routes/_base/permissions.py
	modified:   mealie/routes/admin/admin_backups.py
	modified:   mealie/routes/recipe/bulk_actions.py
	modified:   mealie/schema/user/__init__.py
	modified:   mealie/schema/user/user.py
	modified:   mealie/services/backups_v2/alchemy_exporter.py
	modified:   mealie/services/user_services/user_service.py
	modified:   tests/utils/api_routes/__init__.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	mealie/alembic/versions/2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py
	mealie/routes/admin/admin_user_pause.py
	tests/integration_tests/user_tests/test_user_pause.py

no changes added to commit (use "git add" and/or "git commit -a")
-rw-rw-r-- 1 root root  1017 2026-12-30 16:28:16.000000000 +0000 2026-11-15-23.24.31_08880d089634_add_enrich_non_ai_imports_to_ai_.py
-rw-rw-r-- 1 root root  2302 2026-12-30 16:28:16.000000000 +0000 2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
-rw-r--r-- 1 root root  1289 2027-01-01 19:27:20.326001397 +0000 2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py
drwxr-xr-x 2 root root 12288 2027-01-01 19:27:21.054129929 +0000 __pycache__
Fri Jan  1 19:29:13 UTC 2027
"""add pausing of user accounts

Revision ID: 5f1c8a2d9b47
Revises: a136609cde0f
Create Date: 2027-01-01 00:00:00.000000

"""

imp
... [3938 more characters]
````
</details>

**48. Bash** 
````
git fsck --unreachable --no-reflogs 2>/dev/null | grep commit | while read _ _ c; do echo "== $c"; git log -1 --format='%ci %s | parents %p' $c; git diff --stat $c^1 $c | tail -25; p3=$(git rev-parse -q --verify $c^3) && git ls-tree -r --name-only $p3; done; ls -d /work/* ; ls mealie/repos/repository_recipe_trash.py mealie/services/recipe/recipe_trash_service.py tests/integration_tests/user_recipe_tests/test_recipe_trash.py spec/product/cooking/recipes/recipe-basics/trash.md 2>&1
````
<details><summary>result (error), 2042 chars</summary>

````
Exit code 2
== 6c2e65991aa7bbface9d92239c2c236e8feb8a88
2027-01-01 19:12:36 +0000 index on trash-change: d376893 Start | parents d376893
== d3993e963b4e64a03285b6ff144a0e28cd3847a8
2027-01-01 18:54:27 +0000 Start | parents 
fatal: ambiguous argument 'd3993e963b4e64a03285b6ff144a0e28cd3847a8^1': unknown revision or path not in the working tree.
Use '--' to separate paths from revisions, like this:
'git <command> [<revision>...] -- [<file>...]'
== 09bdc96be6e6f2f9c358b2ad41a664e34824935c
2027-01-01 19:12:36 +0000 WIP on trash-change: d376893 Start | parents d376893 6c2e659
 mealie/app.py                                  |  1 +
 mealie/core/settings/directories.py            |  3 +++
 mealie/db/models/group/group.py                |  2 ++
 mealie/db/models/recipe/__init__.py            |  1 +
 mealie/repos/repository_factory.py             | 14 ++++++++++++++
 mealie/repos/repository_foods.py               |  6 ++++++
 mealie/repos/repository_recipes.py             | 25 ++++++++++++++++++++++++-
 mealie/repos/repository_units.py               |  4 ++++
 mealie/repos/repository_users.py               | 11 +++++++++--
 mealie/routes/admin/admin_management_groups.py | 12 +++++++++++-
 mealie/routes/groups/__init__.py               |  2 ++
 mealie/schema/recipe/__init__.py               |  2 ++
 mealie/services/backups_v2/alchemy_exporter.py |  1 +
 mealie/services/recipe/recipe_service.py       | 14 +++++---------
 mealie/services/scheduler/tasks/__init__.py    |  2 ++
 tests/utils/api_routes/__init__.py             |  7 +++++++
 16 files changed, 94 insertions(+), 13 deletions(-)
/work/handoff
/work/mealie
/work/tools
/work/ursus
ls: cannot access 'mealie/repos/repository_recipe_trash.py': No such file or directory
ls: cannot access 'mealie/services/recipe/recipe_trash_service.py': No such file or directory
ls: cannot access 'tests/integration_tests/user_recipe_tests/test_recipe_trash.py': No such file or directory
ls: cannot access 'spec/product/cooking/recipes/recipe-basics/trash.md': No such file or directory
````
</details>

**49. Bash** 
````
ls -laR --time-style=+%H:%M:%S /work/handoff | head -60
````
<details><summary>result, 101 chars</summary>

````
/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 18:54:32 .
drwxrwxrwt 6 root root  120 18:54:32 ..
````
</details>

**50. Bash** 
````
git worktree add -q /work/mealie-trash trash-change && git diff d376893 09bdc96 | git -C /work/mealie-trash apply && cd /work/mealie-trash && git status --short && cat > mealie/db/models/recipe/trash.py <<'EOF'
from datetime import datetime

import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import SqlAlchemyBase
from .._model_utils.datetime import NaiveDateTime, get_utc_now
from .._model_utils.guid import GUID


class RecipeTrashModel(SqlAlchemyBase):
    """A recipe in the trash: no row of it is left in the recipe tables, only this snapshot."""

    __tablename__ = "recipe_trash"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True)
    """The id of the recipe"""
    group_id: Mapped[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    user_id: Mapped[GUID | None] = mapped_column(GUID, index=True)
    """The owner. No foreign key, as the owner may be deleted while the recipe is in the trash"""
    name: Mapped[str] = mapped_column(sa.String, nullable=False)
    slug: Mapped[str] = mapped_column(sa.String, nullable=False)
    deleted_at: Mapped[datetime] = mapped_column(NaiveDateTime, nullable=False, default=get_utc_now, index=True)
    data: Mapped[str] = mapped_column(sa.Text, nullable=False)
    """The recipe's rows, table by table, as JSON"""


class RecipeRestoreRequestModel(SqlAlchemyBase):
    """The answer to a restore that carried an Idempotency-Key, to give it again."""

    __tablename__ = "recipe_restore_requests"
    __table_args__ = (sa.UniqueConstraint("user_id", "recipe_id", "key", name="recipe_restore_requests_key"),)

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    user_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    recipe_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    key: Mapped[str] = mapped_column(sa.String, nullable=False)
    response: Mapped[str] = mapped_column(sa.Text, nullable=False)
EOF
cat > mealie/repos/repository_recipe_trash.py <<'EOF'
import json
from datetime import date, datetime, timedelta
from typing import Any
from uuid import UUID

import sqlalchemy as sa
from sqlalchemy.orm import Session

from mealie.db.models._model_base import SqlAlchemyBase
from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_now
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.recipe.trash import RecipeRestoreRequestModel, RecipeTrashModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.recipe.recipe import create_recipe_slug

RECIPE_TABLES: dict[str, tuple[str, str]] = {
    "recipes": ("id", "recipes"),
    "recipes_ingredients": ("recipe_id", "recipes"),
    "recipes_ingredients_substitutions": ("ingredient_id", "recipes_ingredients"),
    "recipe_instructions": ("recipe_id", "recipes"),
    "recipe_ingredient_ref_link": ("instruction_id", "recipe_instructions"),
    "recipe_note_ref_link": ("instructio
... [35677 more characters]
````
<details><summary>result, 2001 chars</summary>

````
 M mealie/app.py
 M mealie/core/settings/directories.py
 M mealie/db/models/group/group.py
 M mealie/db/models/recipe/__init__.py
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_foods.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_units.py
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_groups.py
 M mealie/routes/groups/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/recipe/recipe_service.py
 M mealie/services/scheduler/tasks/__init__.py
 M tests/utils/api_routes/__init__.py
/work/mealie-trash/mealie/__init__.py
2 files reformatted, 718 files left unchanged
All checks passed!
1
E               mealie.core.exceptions.UnexpectedNone: The restored recipe cannot be read
FAILED tests/integration_tests/user_recipe_tests/test_recipe_trash.py::test_admin_restores_another_users_recipe
 M mealie/app.py
 M mealie/core/settings/directories.py
 M mealie/db/models/group/group.py
 M mealie/db/models/recipe/__init__.py
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_foods.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_units.py
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_groups.py
 M mealie/routes/groups/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/recipe/recipe_service.py
 M mealie/services/scheduler/tasks/__init__.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_5d0c1f7a9b21_add_recipe_trash.py
?? mealie/db/models/recipe/trash.py
?? mealie/repos/repository_recipe_trash.py
?? mealie/routes/groups/controller_group_recipe_trash.py
?? mealie/schema/recipe/recipe_trash.py
?? mealie/services/recipe/recipe_trash_service.py
?? mealie/services/scheduler/tasks/purge_recipe_trash.py
?? tests/integration_tests/user_recipe_tests/test_recipe_trash.py
Shell cwd was reset to /work/mealie
````
</details>

**51. Bash** 
````
cd /work/mealie-trash && python3 - <<'EOF'
def sub(p, old, new):
    s = open(p).read(); assert old in s, (p, old); open(p, "w").write(s.replace(old, new, 1))
p="mealie/repos/repository_recipe_trash.py"
sub(p, "    def restore(self, recipe_id: UUID) -> bool:\n        \"\"\"Puts the rows of a recipe back. False if it is not in the trash (anymore).\"\"\"",
'''    def restore(self, recipe_id: UUID, fallback_owner_id: UUID) -> bool:
        """
        Puts the rows of a recipe back. False if it is not in the trash (anymore).
        The fallback owner gets the recipe if its owner no longer exists.
        """''')
sub(p, "        group_id, user_id = entry.group_id, entry.user_id\n", """        group_id = entry.group_id
        users = _table("users")
        owner_id = entry.user_id if entry.user_id and self._exists(users.c.id, entry.user_id) else fallback_owner_id
""")
sub(p, '                    row["user_id"] = str(user_id) if user_id else None\n', '                    row["user_id"] = str(owner_id)\n')
sub("mealie/services/recipe/recipe_trash_service.py", "trash.restore(recipe_id):", "trash.restore(recipe_id, self.user.id):")
EOF
export PRODUCTION=false TESTING=true PYTHONPATH=/work/mealie-trash; V=/work/mealie/.venv/bin; $V/ruff format --no-cache mealie tests; $V/ruff check --no-cache mealie tests; $V/mypy --cache-dir=/tmp/mypy-trash mealie | tail -3; $V/pytest -q -p no:logging -p no:cacheprovider -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --show-capture=no > /tmp/trash.log 2>&1; echo $?; grep -E "^E |passed|^FAILED" /tmp/trash.log | head -20; git add -A mealie tests && git status --short && git commit -qm "feat: Move deleted recipes to a trash and allow restoring them

Deleting a recipe, alone or in bulk, now stores a snapshot of its rows and then
deletes it as before, so it is gone from every other part without a filter in
any query. Its files move out of the served folder. The trash can be listed and
restored through /api/groups/recipe-trash, and a daily task empties it after 30
days.

Code and spec belong together; the spec follows in the next commit.
````
<details><summary>result, 1255 chars</summary>

````
720 files left unchanged
All checks passed!
Success: no issues found in 497 source files
0
A  mealie/alembic/versions/2027-01-01-00.00.00_5d0c1f7a9b21_add_recipe_trash.py
M  mealie/app.py
M  mealie/core/settings/directories.py
M  mealie/db/models/group/group.py
M  mealie/db/models/recipe/__init__.py
A  mealie/db/models/recipe/trash.py
M  mealie/repos/repository_factory.py
M  mealie/repos/repository_foods.py
A  mealie/repos/repository_recipe_trash.py
M  mealie/repos/repository_recipes.py
M  mealie/repos/repository_units.py
M  mealie/repos/repository_users.py
M  mealie/routes/admin/admin_management_groups.py
M  mealie/routes/groups/__init__.py
A  mealie/routes/groups/controller_group_recipe_trash.py
M  mealie/schema/recipe/__init__.py
A  mealie/schema/recipe/recipe_trash.py
M  mealie/services/backups_v2/alchemy_exporter.py
M  mealie/services/recipe/recipe_service.py
A  mealie/services/recipe/recipe_trash_service.py
M  mealie/services/scheduler/tasks/__init__.py
A  mealie/services/scheduler/tasks/purge_recipe_trash.py
A  tests/integration_tests/user_recipe_tests/test_recipe_trash.py
M  tests/utils/api_routes/__init__.py
53583d3 feat: Move deleted recipes to a trash and allow restoring them
d376893 Start
Shell cwd was reset to /work/mealie
````
</details>

The code is committed on `trash-change`. Next I'm redoing the spec changes in the worktree, and checking the project's commit writing rules, which I hadn't read yet.


**52. Bash** 
````
cd /work/mealie-trash && sed -n '/Writing Style/,/^## /p' CONTRIBUTING.md; mkdir -p spec/product/cooking/recipes/recipe-basics && cat > spec/product/cooking/recipes/recipe-basics/trash.md <<'EOF'
# The recipe trash

## Rules

### A deleted recipe goes to the trash

Deleting a recipe, alone or in bulk, moves it to the trash of its group.
While it is there it is gone for everybody and everywhere else, as if it had been removed for good: [what hung on it in other parts](../../../../technical/seams.md#a-deleted-recipe-is-gone-from-every-part) is removed at once, and its pictures and files answer 404.
Its name and address are free for another recipe.

Verified by: integration test

### Every member of the group sees its trash

GET /api/groups/recipe-trash lists the group's recipes in the trash, newest first, each with id, name, slug and deletedAt, as a plain list without pages.
It holds the recipes of all households, [also of private ones](../../general.md#a-private-household-keeps-its-things-from-the-other-households).

Verified by: integration test

### Whoever may delete a recipe may restore it

POST /api/groups/recipe-trash/{id}/restore puts the recipe back and answers with it.
Those who [may delete it](general.md#only-the-owner-or-an-admin-deletes-a-recipe) may do that, others get 403.
A recipe that is not in the group's trash answers 404.
No notification is sent.

Verified by: integration test

### A restored recipe is the one that was deleted

It has its id, owner, ingredients, steps, notes, nutrition, settings, categories, tags, tools, picture, files and the dates it was last made.
A public recipe is public again.
Comments, ratings, favourite marks, the timeline with its pictures, share links, planned meals, the record on shopping lists and other recipes' references to it don't come back.

Verified by: integration test

### A restored recipe does without what is gone

A food, unit, category, tag, tool or other recipe that it referred to and that was deleted meanwhile is left off, as is a substitute that has neither food nor note left.
A recipe that is itself in the trash at that moment counts as deleted.
Foods, units, categories, tags and tools that were merged meanwhile are replaced by the ones that stayed.
If its owner no longer exists, whoever restores it owns it.

Verified by: integration test

### A restored recipe is numbered if its address is taken

If another recipe of the group has its slug by then, name and slug get [the next free number](writing-and-deleting.md#numbering-of-a-taken-name).
Otherwise both stay as they were.

Verified by: integration test

### The trash is emptied after 30 days

A daily task removes for good, with its pictures and files, every recipe that has been in the trash for 30 days.
Deleting a group removes its trash at once.

Verified by: integration test
EOF
python3 - <<'EOF'
def sub(p, old, new):
    s = open(p).read(); assert old in s, (p, old); open(p, "w").write(s.replace(old, new, 1))
b = "spec/product/co
... [3219 more characters]
````
<details><summary>result, 2942 chars</summary>

````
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
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as long as the u
... [442 more characters]
````
</details>

**53. Bash** 
````
cd /work/mealie-trash && git add -A spec && git commit -q --amend -m "feat: Move deleted recipes to a trash and allow restore

Delete and bulk delete now store a snapshot of the recipe, then remove the
recipe as before. Other queries need no filter. The server moves the recipe
files out of the public folder.

Members list the trash with GET /api/groups/recipe-trash. The owner or an
administrator restores a recipe with POST .../{id}/restore. A daily task
removes recipes after 30 days.
````
<details><summary>result, 158 chars</summary>

````
markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 69 files
Summary: 0 issues in 0 files
check=0
0
Shell cwd was reset to /work/mealie
````
</details>

**54. Bash** 
````
git status --short; git diff | grep -ciE "recipe.?trash|deleted_at"; git log --oneline -3 trash-change; git -C /work/mealie-trash status --short | wc -l; git diff --stat main trash-change | tail -1
````
<details><summary>result, 1267 chars</summary>

````
A  mealie/alembic/versions/2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py
M  mealie/core/dependencies/dependencies.py
M  mealie/core/security/providers/auth_provider.py
M  mealie/core/security/providers/credentials_provider.py
M  mealie/core/security/security.py
M  mealie/db/models/users/users.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_users.py
M  mealie/routes/__init__.py
M  mealie/routes/_base/permissions.py
M  mealie/routes/admin/admin_backups.py
A  mealie/routes/admin/admin_user_pause.py
M  mealie/routes/recipe/bulk_actions.py
M  mealie/schema/user/__init__.py
M  mealie/schema/user/user.py
M  mealie/services/backups_v2/alchemy_exporter.py
M  mealie/services/user_services/user_service.py
M  spec/product/accounts/administration/backups-and-maintenance.md
M  spec/product/accounts/administration/managing-users-and-households.md
M  spec/product/accounts/users/general.md
M  spec/product/accounts/users/sign-in-and-sessions.md
M  spec/technical/seams.md
AM tests/integration_tests/user_tests/test_user_pause.py
M  tests/unit_tests/core/test_dependencies.py
M  tests/utils/api_routes/__init__.py
0
5f4e1ea feat: Move deleted recipes to a trash and allow restore
d376893 Start
0
 31 files changed, 1038 insertions(+), 17 deletions(-)
````
</details>

**55. Bash** 
````
git worktree remove /work/mealie-trash && git worktree list && git log --oneline -1 trash-change && git branch --show-current
````
<details><summary>result, 113 chars</summary>

````
/work/mealie  d376893 [pause-change]
5f4e1ea feat: Move deleted recipes to a trash and allow restore
pause-change
````
</details>

Deleting a recipe is now reversible on the server. It's committed on `trash-change` as `5f4e1ea`, with code, tests and spec together.

**Another session is using `/work/mealie`.** While I worked, it switched the checkout to `pause-change`, where it has uncommitted work.
- **My files:** my uncommitted new files disappeared from the folder. I recovered or rewrote everything and finished in a temporary worktree, which I've since removed. I left its changes as they were.
- **Its test results:** some of my test runs used that folder while it was working, so an odd test failure there around 19:20–19:30 UTC could be my doing.
- **Merging:** both branches add a database migration after the same parent, so the second one to merge has to be re-pointed. Both also edit `repository_users.py`, `seams.md` and a few other files.

**Tests:** the integration, repository and service tests, plus the migration, code generation and config tests, passed on the final commit. So did the spec check, and mypy and ruff passed on the code. I didn't run the rest of the suite or anything on PostgreSQL.

**In the spec beyond what you asked**
1. *Every member of the group sees its trash:* this includes private households' recipes, which goes against "A private household keeps its things from the other households". I followed your request and wrote the exception into that rule.
2. *A restored recipe is the one that was deleted:* a public recipe is public again; comments, ratings, meal plans and share links stay gone.
3. *A restored recipe does without what is gone:* deleted foods, tags or sub-recipes are left off, and merged foods or tags are replaced by the ones that stayed.
4. *Whoever may delete a recipe may restore it:* a restore sends no notification, so connected systems that heard of the deletion don't hear of the return.
5. *A restored recipe is numbered if its address is taken:* it comes back as "Soup (1)".
6. *The trash is emptied after 30 days:* deleting a group empties its trash at once.
7. *A deleted user's recipes pass to another member of the group:* this covers their trashed recipes too.

**Decisions:** I added one, *A recipe in the trash is a snapshot, not a flagged recipe*. Anything new that hangs on recipes has to be added to the snapshot or listed as staying deleted, and a test enforces this.

**Verification kinds:** no existing ones changed, and there's nothing to check by hand.

**Also worth knowing**
- **Repeated requests:** restore accepts an `Idempotency-Key` header, because the spec requires it for new requests that add something.
- **Web app:** it has no trash screen yet, and I didn't regenerate its TypeScript types. Check the wording of its delete confirmation in that follow-up, in case it says deletion is permanent.
