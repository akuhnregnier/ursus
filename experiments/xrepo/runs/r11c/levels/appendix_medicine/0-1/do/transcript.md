# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && git branch -a && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7047 chars</summary>

````
On branch change
nothing to commit, working tree clean
7f27f7c Start
* change
  main
README.md
glossary.md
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
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## A
... [4547 more characters]
````
</details>

**2. Bash** 
````
cat docs/spec/glossary.md; find docs/spec/product docs/spec/technical -type f | xargs wc -c; grep -rniE "shopping|medicin|checked|check off|on.?hand|label|delet|histor|backup|export|log" docs/spec --include=*.md
````
<details><summary>result, 2072 chars</summary>

````
<persisted-output>
Output too large (169KB). Full output saved to: /root/.claude/projects/-work-shelfie/9225759c-1d7f-46c8-8015-dbbd65dad65c/tool-results/brqyf5o0w.txt

Preview (start and end):
# Glossary

## Terms

### Flatmate

A member of a household whose people aren't a family. Has the same rights as every member.

### Guest

Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.

### Kitty

The money that flatmates put together for shopping. The product only knows it from what people write.
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
[… 167.2KB omitted …]
docs/spec/README.md:26:- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
docs/spec/README.md:31:- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
docs/spec/README.md:40:- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and ask the owner.
docs/spec/README.md:41:- Questions to the owner go into `open.md` beside this file: a heading that names the entry, what it says, what the code does, and what each answer would mean, in a few lines without code. Only what this change raises and only what blocks it. CI stays red while the file exists. The owner answers in it; then carry the answers out and delete it.
docs/spec/README.md:50:3. **Changed entries.** Compare the old and the new wording of everything that stood here before, and read what was deleted, tests included. A new meaning of a word in the glossary changes every entry that uses it. Does the request ask for the difference? If not, the entry stands and the code has to follow it. Only a decision may change without being asked for.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat glossary.md; find product technical -type f | xargs wc -c
````
<details><summary>result, 4070 chars</summary>

````
# Glossary

## Terms

### Flatmate

A member of a household whose people aren't a family. Has the same rights as every member.

### Guest

Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.

### Kitty

The money that flatmates put together for shopping. The product only knows it from what people write.
 13306 product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 product/cooking/recipes/cookbooks-organizers/general.md
 11480 product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 product/cooking/recipes/comments-ratings-sharing/general.md
 10448 product/cooking/recipes/recipe-basics/recipe-page.md
 12401 product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 product/cooking/recipes/recipe-basics/general.md
  7440 product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 product/cooking/recipes/importing/ingredient-parsing.md
 10362 product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 product/cooking/recipes/importing/general.md
  3466 product/cooking/recipes/general.md
  8859 product/cooking/households/members-and-invitations.md
  8558 product/cooking/households/preferences-and-profile.md
 15671 product/cooking/households/webhooks-notifiers-actions.md
  1664 product/cooking/households/general.md
  4300 product/cooking/foods-units-labels/matching-and-measures.md
 14594 product/cooking/foods-units-labels/data-pages-and-pickers.md
  8457 product/cooking/foods-units-labels/merging-and-seeding.md
 11406 product/cooking/foods-units-labels/stored-data-and-api.md
  1510 product/cooking/foods-units-labels/general.md
 13340 product/cooking/shopping-lists/web-app-pages.md
  6457 product/cooking/shopping-lists/recipes-on-lists.md
 16065 product/cooking/shopping-lists/lists-and-items.md
  3145 product/cooking/shopping-lists/ge
... [1570 more characters]
````
</details>

**4. Bash** 
````
grep -rnE "^#{2,4} " product technical | cut -c1-170
````
<details><summary>result, 2117 chars</summary>

````
<persisted-output>
Output too large (199.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/9225759c-1d7f-46c8-8015-dbbd65dad65c/tool-results/beyac7ly4.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:3:## Goals
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:17:## Rules
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:19:### Organizers belong to the group
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:24:### A new kind of organizer can be merged from the start
[… 197.4KB omitted …]
technical/outgoing-requests.md:11:### A blocked action target is reported before the answer
technical/outgoing-requests.md:17:### The checked address is the one connected to
technical/ai-imports.md:3:## Decisions
technical/ai-imports.md:5:### AI recipes are built by one step-wise workflow that only drafts
technical/stored-data.md:3:## Decisions
technical/stored-data.md:5:### A day of cooking counts as its end
technical/stored-data.md:11:### The household of an entry is not stored on it
technical/stored-data.md:17:### Generated subjects are stored as text keys
technical/web-app.md:3:## Decisions
technical/web-app.md:5:### Household preferences are fetched again on entry
technical/web-app.md:11:### The tab opens before share links are made
technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
technical/web-app.md:21:### Recipe filtering has one list of fields
technical/sign-in.md:3:## Decisions
technical/sign-in.md:5:### The password is changed before everything else
technical/sign-in.md:11:### The server sets the session cookie
technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
technical/code.md:3:## Decisions
technical/code.md:5:### Generated types and exports follow the schemas
technical/code.md:10:### The permission of every route is listed in one test
technical/database.md:3:## Constraints
technical/database.md:5:### Database changes come with migrations for both databases
</persisted-output>
````
</details>

**5. Bash** 
````
grep -rniE "medic|pharma|health|diet" . ; grep -rn -A2 "## Goals" product
````
<details><summary>result, 17952 chars</summary>

````
./product/cooking/shopping-lists/lists-and-items.md:366:| Pharmacy | two years | the tax office wants a list of medicines bought |
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:3:## Goals
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md-4-
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md-5-As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
--
product/cooking/recipes/cookbooks-organizers/query-filters.md:3:## Goals
product/cooking/recipes/cookbooks-organizers/query-filters.md-4-
product/cooking/recipes/cookbooks-organizers/query-filters.md-5-As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.
--
product/cooking/recipes/cookbooks-organizers/cookbooks.md:3:## Goals
product/cooking/recipes/cookbooks-organizers/cookbooks.md-4-
product/cooking/recipes/cookbooks-organizers/cookbooks.md-5-As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
--
product/cooking/recipes/cookbooks-organizers/general.md:6:## Goals
product/cooking/recipes/cookbooks-organizers/general.md-7-
product/cooking/recipes/cookbooks-organizers/general.md-8-As a cook I want to sort recipes by categories, tags, tools and saved searches, so that I find the ones that fit the occasion.
--
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:3:## Goals
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md-4-
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md-5-As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.
--
product/cooking/recipes/comments-ratings-sharing/comments.md:3:## Goals
product/cooking/recipes/comments-ratings-sharing/comments.md-4-
product/cooking/recipes/comments-ratings-sharing/comments.md-5-As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.
--
product/cooking/recipes/comments-ratings-sharing/share-links.md:3:## Goals
product/cooking/recipes/comments-ratings-sharing/share-links.md-4-
product/cooking/recipes/comments-ratings-sharing/share-links.md-5-As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can tak
... [15452 more characters]
````
</details>

**6. Bash** 
````
cat product/general.md
````
<details><summary>result, 16906 chars</summary>

````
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
A name that a person gave is taken as it is.

####
... [14406 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/general.md; cat product/cooking/shopping-lists/general.md
````
<details><summary>result, 15270 chars</summary>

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
... [12770 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 16063 chars</summary>

````
# Lists and items

## Goals

As a parent I want the same thing asked for by different people to add up in one place, so that I buy enough of it in one go.

As a shopper I want each shop's list to follow the way I walk through that shop, so that I don't have to go back for something I passed.

As a cook I want to keep separate lists for separate errands, so that the party shopping doesn't get mixed into the everyday shopping.

As a shopper I want to compare the receipt at home in the evening with what I ticked off, so that I notice when I was charged for too much.

As a teenager I want to add what has just run out, however I'd describe it, so that it gets bought without my having to remind anybody.

As the one who started a list I want others to fill it but not to throw it away, so that what I set up is still there when I need it.

As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.

## Rules

### Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

### A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

### Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

### Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

### New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
People lost new entries in the middle of a list they had sorted.

### One call takes at most 100 items

Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
A very large paste once left the app hanging in the shop.

### Checking says the state it wants

Every further call that checks items takes 
... [13563 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/shopping-lists/web-app-pages.md; grep -niE "shopping|checked|list-updated|names the items" product/cooking/households/webhooks-notifiers-actions.md product/accounts/administration/*.md product/cooking/shopping-lists/recipes-on-lists.md product/cooking/foods-units-labels/*.md
````
<details><summary>result, 22942 chars</summary>

````
# Shopping pages

## Goals

As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.

As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.

As a parent with a child on one arm I want to tick things off with one quick movement and take back a slip, so that I can shop with a hand full.

As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.

As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.

As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.

As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.

## Rules

### Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

### Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
The setting is off by default, shared by both places and remembered in the browser.

### Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
Deleting a single item does not.

### Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

### Item changes show before they are saved

Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.

### Shopping lists overview page

Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.

#### Message when there is no list

If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.

#### A single list opens directly

When exactly one list would be shown, the overview goes straight to it.
It stays on the overview if reached through the list page's All Lists b
... [20442 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && grep -rniE "list_type|list_kind|listkind|pharmacy|medicin|retention|delete_old_checked|max_checked" mealie frontend/app --include=*.py --include=*.ts --include=*.vue --include=en-US.json | grep -v seed/resources | head -30; cat mealie/services/household_services/shopping_lists.py | sed -n 60,330p
````
<details><summary>result, 13065 chars</summary>

````
mealie/app.py:141:        tasks.delete_old_checked_list_items,
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:14:MAX_CHECKED_ITEMS = 100
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:46:    if len(query.items) <= MAX_CHECKED_ITEMS:
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:49:    items_to_delete = query.items[MAX_CHECKED_ITEMS:]
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:54:def delete_old_checked_list_items():
mealie/services/scheduler/tasks/__init__.py:2:from .delete_old_checked_shopping_list_items import delete_old_checked_list_items
mealie/services/scheduler/tasks/__init__.py:12:    "delete_old_checked_list_items",
            [
                item1.checked,
                item2.checked,
                item1.food_id != item2.food_id,
            ]
        ):
            return False

        # check if units match or if they're compatable
        if item1.unit_id != item2.unit_id:
            item1_unit = self._unit_of(item1)
            item2_unit = self._unit_of(item2)
            if not (item1_unit and item1_unit.standard_unit):
                return False
            if not (item2_unit and item2_unit.standard_unit):
                return False

            uc = UnitConverter()
            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
                return False

        # if foods match, we can merge, otherwise compare the notes
        return bool(item1.food_id) or item1.note == item2.note

    @staticmethod
    def _convert_recipe_quantities(
        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
        from_unit: IngredientUnitOut | IngredientUnitCreate,
        to_unit: IngredientUnitOut | IngredientUnitCreate,
    ) -> None:
        """Express the item's recipe quantities in `to_unit`, so they use the same unit as the merged item"""
        if from_unit is to_unit:
            return

        # both units have standard data, since the item quantities are already merged
        factor, _ = UnitConverter().convert(
            cast(float, from_unit.standard_quantity),
            cast(str, from_unit.standard_unit),
            cast(str, to_unit.standard_unit),
        )
        for ref in item.recipe_references:
            ref.recipe_quantity *= factor / cast(float, to_unit.standard_quantity)

    def merge_items(
        self,
        from_item: ShoppingListIt
... [10565 more characters]
````
</details>

**11. Bash** 
````
cat mealie/db/models/household/shopping_list.py | sed -n 20,200p; grep -rniE "kind|list_type" mealie/schema/household/group_shopping_list.py mealie/db/models/household; sed -n 330,480p mealie/services/household_services/shopping_lists.py; grep -rn "publish_list_item\|def publish\|shopping_list_updated\|shopping_list_items" mealie/routes/households/controller_shopping_lists.py | head -20; sed -n 25,110p mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 18705 chars</summary>

````
    from ..recipe import RecipeModel
    from ..users import User
    from .household import Household


class ShoppingListItemRecipeReference(BaseMixins, SqlAlchemyBase):
    __tablename__ = "shopping_list_item_recipe_reference"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    shopping_list_item: Mapped[ShoppingListItem] = orm.relationship(
        "ShoppingListItem", back_populates="recipe_references"
    )
    shopping_list_item_id: FilterableColumn[GUID] = mapped_column(
        GUID, ForeignKey("shopping_list_items.id"), primary_key=True, index=True
    )

    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="shopping_list_item_refs")
    recipe_quantity: FilterableColumn[float] = mapped_column(Float, nullable=False)
    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
    recipe_note: FilterableColumn[str | None] = mapped_column(String)

    group_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "household_id")

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingListItem(SqlAlchemyBase, BaseMixins):
    __tablename__ = "shopping_list_items"

    # Id's
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    shopping_list: Mapped[ShoppingList] = orm.relationship("ShoppingList", back_populates="list_items")
    shopping_list_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("shopping_lists.id"), index=True)

    group_id: AssociationProxy[GUID] = association_proxy("shopping_list", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")

    # Meta
    is_ingredient: FilterableColumn[bool | None] = mapped_column(Boolean, default=True)
    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0, index=True)
    checked: FilterableColumn[bool | None] = mapped_column(Boolean, default=False)

    quantity: FilterableColumn[float | None] = mapped_column(Float, default=1)
    note: FilterableColumn[str | None] = mapped_column(String)

    extras: Mapped[list[ShoppingListItemExtras]] = orm.relationship(
        "ShoppingListItemExtras", cascade="all, delete-orphan"
    )

 
... [16205 more characters]
````
</details>

**12. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
base = pathlib.Path('docs/spec')
sl = base/'product/cooking/shopping-lists'
def sub(path, old, new):
    s = path.read_text()
    assert s.count(old) == 1, (path, old, s.count(old))
    path.write_text(s.replace(old, new))

g = sl/'general.md'
rule = "[except a medicine](#a-checked-medicine-is-gone-for-good)"
sub(g, "so that I can take over an errand without asking around.\n",
 "so that I can take over an errand without asking around.\n\nAs somebody who takes medicine I want it to leave no trace on the list once it is ticked off, so that nobody has to see what I take.\n")
sub(g, "Unchecking it counts it again.\n", f"Unchecking it counts it again.\nAll this holds for every item {rule}, which is not kept once checked.\n")
s = g.read_text().rstrip('\n')
g.write_text(s + """

### A checked medicine is gone for good

Checking a [medicine](../../../glossary.md#medicine) deletes it at once, whoever checks it and however: alone, with others, or by a call that creates or moves it as checked.
It is not among the checked items, it cannot be unchecked or brought back with Undo, and no message on the screen names it.
It is announced and answered like any deleted item.
A backup made before still holds it, and a food that was created for it stays.

Why: Nobody has to see what somebody takes.
""")

l = sl/'lists-and-items.md'
sub(l, "Checking an item off changes neither its position nor its list, and it stays on the list.\n",
 "Checking an item off changes neither its position nor its list, and it stays on the list, [except a medicine](general.md#a-checked-medicine-is-gone-for-good).\n")
sub(l, "| Pharmacy | two years | the tax office wants a list of medicines bought |",
 "| Pharmacy | not at all | [a checked medicine is gone](general.md#a-checked-medicine-is-gone-for-good) |")

w = sl/'web-app-pages.md'
sub(w, "and offers Undo for 4 seconds.\n", "and offers Undo for 4 seconds.\nA [medicine](general.md#a-checked-medicine-is-gone-for-good) gets no such message.\n")
sub(w, "the queued changes are discarded without a message.\n",
 "the queued changes are discarded without a message.\nThe check of a [medicine](general.md#a-checked-medicine-is-gone-for-good) is not discarded but sent all the same.\n")

gl = base/'glossary.md'
s = gl.read_text().rstrip('\n')
gl.write_text(s + "\n\n### Medicine\n\nAn item on a shopping list of the kind Pharmacy, whatever it is.\n")

(base/'open.md').write_text("""# Open questions

## A checked medicine is gone for good: the tax office

The spec said: checked items of a Pharmacy list can be looked up for two years, because the tax office wants a list of medicines bought.
The code keeps checked items, up to the latest 100 per list, whatever the list is for.
It now says "not at all", as asked.
If that stands, nobody can get that list of medicines out of the product, and what was deleted does not come back.
If the list is still needed, say who may see it and where; then medicines do not disappear f
... [974 more characters]
````
<details><summary>result, 3073 chars</summary>

````
 docs/spec/glossary.md                                       |  4 ++++
 docs/spec/product/cooking/shopping-lists/general.md         | 12 ++++++++++++
 docs/spec/product/cooking/shopping-lists/lists-and-items.md |  4 ++--
 docs/spec/product/cooking/shopping-lists/web-app-pages.md   |  2 ++
 4 files changed, 20 insertions(+), 2 deletions(-)
.github/workflows:
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml
nightly.yml
partial-trivy-container-scanning.yml
publish.yml
pull-request-lint.yml
pull-requests.yml
release-drafter.yml
release.yml
scheduled-checks.yml
stale.yml
test-backend.yml
test-frontend.yml

dev:
code-generation
favicon.png
scripts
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
- Match the existing app. Reuse an existin
... [573 more characters]
````
</details>

**13. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: delete a checked medicine from shopping lists for good

The spec now says that a checked medicine does not stay on the list.
A medicine is an item on a Pharmacy list.
The Pharmacy list no longer keeps checked items for two years.
docs/spec/open.md has three questions for the owner.

Code: none (follows)
EOF
git status --short && git log --stat -1
````
<details><summary>result, 910 chars</summary>

````
commit 188bc71bdc52702262ee507beb5d74ef2fe74475
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:55:39 2026 +0000

    docs: delete a checked medicine from shopping lists for good
    
    The spec now says that a checked medicine does not stay on the list.
    A medicine is an item on a Pharmacy list.
    The Pharmacy list no longer keeps checked items for two years.
    docs/spec/open.md has three questions for the owner.
    
    Code: none (follows)

 docs/spec/glossary.md                              |  4 ++++
 docs/spec/open.md                                  | 23 ++++++++++++++++++++++
 .../spec/product/cooking/shopping-lists/general.md | 12 +++++++++++
 .../cooking/shopping-lists/lists-and-items.md      |  4 ++--
 .../cooking/shopping-lists/web-app-pages.md        |  2 ++
 5 files changed, 43 insertions(+), 2 deletions(-)
````
</details>

I wrote the rule into the spec and committed it on `change` with `Code: none (follows)`; no code changed. **Please read [open.md](docs/spec/open.md) before the code session.** It asks about the tax office list, what counts as a medicine, and medicines already checked. The spec's process keeps CI red until you answer and the file is removed.

What the spec now says beyond your sentence:

1. **How long checked items can be looked up:** Pharmacy goes from two years to "not at all", so the list of medicines bought for the tax office is lost.
2. **A checked medicine is gone for good:** "medicine" means anything on a Pharmacy list, so one written on another list stays. The code has no list kinds yet.
3. **Same entry:** there is no Undo or uncheck, so one accidental swipe loses the item.
4. **Same entry:** older backups still hold the medicine, and a food created for it stays.
5. **Old queued changes are dropped:** an offline check of a medicine is still sent, however late.
6. **Goals (shopping lists):** I added one for somebody who takes medicine and doesn't want others to see it.

Your request also works against an existing goal under **Lists and items**: comparing the receipt in the evening with what was ticked off. That won't work for medicines.

No decisions changed.
