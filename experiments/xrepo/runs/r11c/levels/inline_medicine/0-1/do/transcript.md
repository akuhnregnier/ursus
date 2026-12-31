# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
250170c Start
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
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would int
... [4519 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && ls -R . && cat ../spec/glossary.md 2>/dev/null; for f in $(find product technical -name '*.md' | sort); do echo "=== $f ($(wc -c <$f))"; cat $f; done
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (488.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/da4b74a6-ad2a-4eb6-ab94-636b953eaa43/tool-results/bw7erzzgg.txt

Preview (first 2KB):
.:
README.md
product
technical

./product:
accounts
cooking
general.md

./product/accounts:
administration
general.md
users

./product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

./product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

./product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

./technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/general.md product/cooking/general.md product/cooking/shopping-lists/general.md product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 2079 chars</summary>

````
<persisted-output>
Output too large (47KB). Full output saved to: /root/.claude/projects/-work-shelfie/da4b74a6-ad2a-4eb6-ab94-636b953eaa43/tool-results/bats2gs3s.txt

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

**4. Bash** 
````
cat product/cooking/shopping-lists/recipes-on-lists.md product/cooking/shopping-lists/web-app-pages.md; ls ..; ls glossary.md open.md 2>&1; ls technical; grep -rniE 'medic|shopping.?list|checked|label' --include=*.md . | grep -v '^./product/cooking/shopping-lists/' | cut -c1-260
````
<details><summary>result, 2106 chars</summary>

````
<persisted-output>
Output too large (52.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/da4b74a6-ad2a-4eb6-ab94-636b953eaa43/tool-results/biyj1alc8.txt

Preview (first 2KB):
# Shopping for recipes

## Goals

As a cook I want to put everything a dish needs on the list in one step, so that I don't copy ingredients over and forget one.

As a shopper I want what we already have at home to be left off, so that I don't pay for a second jar of something.

As a host I want to shop for a dish several times over, so that there is enough for all my guests.

As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.

As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.

As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.

## Rules

### Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

#### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

#### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

#### Removing a recipe takes its share off the items

...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/da4b74a6-ad2a-4eb6-ab94-636b953eaa43/tool-results/bats2gs3s.txt"
}
````
<details><summary>result, 51917 chars</summary>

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
... [49417 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/da4b74a6-ad2a-4eb6-ab94-636b953eaa43/tool-results/biyj1alc8.txt"
}
````
<details><summary>result, 55905 chars</summary>

````
1	# Shopping for recipes
2	
3	## Goals
4	
5	As a cook I want to put everything a dish needs on the list in one step, so that I don't copy ingredients over and forget one.
6	
7	As a shopper I want what we already have at home to be left off, so that I don't pay for a second jar of something.
8	
9	As a host I want to shop for a dish several times over, so that there is enough for all my guests.
10	
11	As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.
12	
13	As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.
14	
15	As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.
16	
17	## Rules
18	
19	### Recipes on lists
20	
21	Putting the ingredients of recipes on a list and taking them off again.
22	
23	#### Adding recipes puts their ingredients on the list
24	
25	Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
26	The request may name the ingredients to add.
27	Any recipe of the group can be added; one of another group is refused with 404.
28	The list records the recipe and adds up the times.
29	
30	#### Foods on hand are left off when a whole recipe is added
31	
32	When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
33	Named ingredients are added regardless.
34	
35	#### A recipe used as an ingredient contributes its own ingredients
36	
37	An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
38	The items record the inner recipe; the list records only the recipe that was added.
39	
40	#### Removing a recipe takes its share off the items
41	
42	Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
43	An item left at 0 with no other recipe, or below 0, is deleted.
44	Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
45	
46	#### A list shows a recipe while unchecked items draw on it
47	
48	After items change, a
... [53405 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie && git grep -niE 'pharmac|medic|list_?kind|list_?type' -- . ':!frontend/app/lang' ':!mealie/repos/seed' | head -30; git grep -niE 'checked' -- mealie/services/scheduler mealie/services/event_bus_service | head; grep -niE 'medic|pharmac|tax|kind of list' -r docs/spec CONTRIBUTING.md | cut -c1-250
````
<details><summary>result, 2216 chars</summary>

````
<persisted-output>
Output too large (793.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/da4b74a6-ad2a-4eb6-ab94-636b953eaa43/tool-results/bui9p2vss.txt

Preview (first 2KB):
docs/spec/product/cooking/shopping-lists/lists-and-items.md:361:| Pharmacy | two years | the tax office wants a list of medicines bought |
frontend/app/lib/api/base/base-clients.ts:24:export abstract class BaseCRUDAPIReadOnly<ReadType, ListType = ReadType>
frontend/app/lib/api/base/base-clients.ts:50:    return await this.requests.get<PaginationData<ListType>>(route(this.baseRoute, { page, perPage, ...params }), undefined, config);
frontend/app/lib/api/base/base-clients.ts:62:  ListType = ReadType,
frontend/app/lib/api/base/base-clients.ts:65:  extends BaseCRUDAPIReadOnly<ReadType, ListType>
tests/data/html/detroit-style-pepperoni-pizza.html:924:</p><ul class="ReviewListMeta-gTSwIE jdKQPB"><li class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListMetaItem-iuExFx eTiIvU jFGlz jLZqmG"><p class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListUsername-gOYLdb eTiIvU jFGlz">Victor</p></li><li class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListMetaItem-iuExFx eTiIvU jFGlz jLZqmG"><p class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListLocation-cPKZhQ eTiIvU jFGlz">Atlanta Georgia </p></li><li class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListMetaItem-iuExFx eTiIvU jFGlz jLZqmG"><p class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListDate-jOKchd eTiIvU jFGlz">11/8/2020</p></li></ul></li><li class="ReviewListItem-bvTBxY vphjv"><p class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListReview-jzBKCX eTiIvU iiIyQf">I agree with the other commenters, not a Detroit style pizza, maybe call it weeknight pizza if you&#x27;re going to phone it in this hard.</p><ul class="ReviewListMeta-gTSwIE jdKQPB"><li class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListMetaItem-iuExFx eTiIvU jFGlz jLZqmG"><p class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListUsername-gOYLdb eTiIvU jFGlz">Collegecooking</p></li><li class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListMetaItem-iuExFx eTiIvU jFGlz jLZqmG"><p class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListLocation-cPKZhQ eTiIvU jFGlz">Detroit </p></li><li class="
...
</persisted-output>
````
</details>

I've read the shopping-list spec and found a rule that keeps checked pharmacy items for two years. I'm now checking the code and the other places where an item's name can survive being checked.


**8. Bash** 
````
git grep -niE 'pharmac|medicine|medication|list_?kind|list_?type' -- mealie frontend/app ':!frontend/app/lang' ':!mealie/repos/seed' | cut -c1-200 | head -20; echo ---; grep -nE '^class |^    [a-z_]+:' mealie/db/models/household/shopping_list.py | head -60
````
<details><summary>result, 5872 chars</summary>

````
frontend/app/lib/api/base/base-clients.ts:24:export abstract class BaseCRUDAPIReadOnly<ReadType, ListType = ReadType>
frontend/app/lib/api/base/base-clients.ts:50:    return await this.requests.get<PaginationData<ListType>>(route(this.baseRoute, { page, perPage, ...params }), undefined, config);
frontend/app/lib/api/base/base-clients.ts:62:  ListType = ReadType,
frontend/app/lib/api/base/base-clients.ts:65:  extends BaseCRUDAPIReadOnly<ReadType, ListType>
---
25:class ShoppingListItemRecipeReference(BaseMixins, SqlAlchemyBase):
27:    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
29:    shopping_list_item: Mapped[ShoppingListItem] = orm.relationship(
32:    shopping_list_item_id: FilterableColumn[GUID] = mapped_column(
36:    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
37:    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="shopping_list_item_refs")
38:    recipe_quantity: FilterableColumn[float] = mapped_column(Float, nullable=False)
39:    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
40:    recipe_note: FilterableColumn[str | None] = mapped_column(String)
42:    group_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "group_id")
43:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "household_id")
50:class ShoppingListItem(SqlAlchemyBase, BaseMixins):
54:    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
55:    shopping_list: Mapped[ShoppingList] = orm.relationship("ShoppingList", back_populates="list_items")
56:    shopping_list_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("shopping_lists.id"), index=True)
58:    group_id: AssociationProxy[GUID] = association_proxy("shopping_list", "group_id")
59:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")
62:    is_ingredient: FilterableColumn[bool | None] = mapped_column(Boolean, default=True)
63:    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0, index=True)
64:    checked: FilterableColumn[bool | None] = mapped_column(Boolean, default=False)
66:    quantity: FilterableColumn[float | None] = mapped_column(Float, default=1)
67:    note: FilterableColumn[str | None] = mapped_column(String)
69:    extras: Mapped[list[ShoppingListItemExtras]] = orm.relationship(
... [3372 more characters]
````
</details>

**9. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
base = Path("docs/spec/product/cooking/shopping-lists")
def sub(name, old, new):
    p = base / name
    s = p.read_text()
    assert s.count(old) == 1, (name, old)
    p.write_text(s.replace(old, new))

g, l, w = "general.md", "lists-and-items.md", "web-app-pages.md"
link = "general.md#a-checked-medicine-is-gone-for-good"

sub(g, "### Checked items stay as they are and remember their recipes\n", """### A checked medicine is gone for good

The product takes every item on a list of the [kind](lists-and-items.md#how-long-checked-items-can-be-looked-up-depends-on-the-kind-of-list) Pharmacy for a medicine, and no item on any other list.
A checked item never stays on such a list: the call that would leave it there checked deletes it instead and answers with it in deletedItems.
Nothing brings it back, neither unchecking nor Undo.
The announcement of this deletion does not name the item, and no message on screen or log line written for it does.
A check made without reception takes effect when it reaches the server.
Backups and notifications made while the item was still on the list keep what they hold.

Why: Nobody has to see what somebody takes.

### Checked items stay as they are and remember their recipes
""")
sub(g, "A checked item keeps its record", "[Except for medicines](#a-checked-medicine-is-gone-for-good), a checked item stays on its list.\nA checked item keeps its record")
sub(g, "that names the items.", "that names the items, [except for checked medicines](#a-checked-medicine-is-gone-for-good).")
sub(l, "and it stays on the list.", f"and it stays on the list, [except for medicines]({link}).")
sub(l, "| Pharmacy | two years | the tax office wants a list of medicines bought |", f"| Pharmacy | [not at all]({link}) | nobody has to see what somebody takes |")
sub(w, "and offers Undo for 4 seconds.", f"and offers Undo for 4 seconds.\nA [checked medicine]({link}) gets neither.")
EOF
python3 -I /tmp/edit.py && cat > docs/spec/open.md <<'EOF'
# Open questions

## A checked medicine is gone for good: the tax office's list

Until now checked items on a Pharmacy list could be looked up for two years, because the tax office wants a list of medicines bought.
The request removes them at once, and the spec now says so. The code has no kinds of list yet, so it keeps neither promise.
- Gone at once, as written: the product can no longer give anybody that list, and what is deleted cannot be restored.
- Still needed for tax: say who may see it for those two years; the medicines then don't disappear for good.

## A checked medicine is gone for good: what counts as a medicine

The product cannot tell a medicine from other things, so the spec takes every item on a Pharmacy list and none elsewhere. The code has no kinds of list yet.
- As written: a medicine put on a weekly list stays visible once checked, and toothpaste on a Pharmacy list disappears too.
- Otherwise: say how somebody marks a medicine, for instance
... [102 more characters]
````
<details><summary>result, 4458 chars</summary>

````
diff --git a/docs/spec/product/cooking/shopping-lists/general.md b/docs/spec/product/cooking/shopping-lists/general.md
index 4fca85e..e93acee 100644
--- a/docs/spec/product/cooking/shopping-lists/general.md
+++ b/docs/spec/product/cooking/shopping-lists/general.md
@@ -36,8 +36,20 @@ A negative value is not refused; what it does depends on the call.
 
 Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
 
+### A checked medicine is gone for good
+
+The product takes every item on a list of the [kind](lists-and-items.md#how-long-checked-items-can-be-looked-up-depends-on-the-kind-of-list) Pharmacy for a medicine, and no item on any other list.
+A checked item never stays on such a list: the call that would leave it there checked deletes it instead and answers with it in deletedItems.
+Nothing brings it back, neither unchecking nor Undo.
+The announcement of this deletion does not name the item, and no message on screen or log line written for it does.
+A check made without reception takes effect when it reaches the server.
+Backups and notifications made while the item was still on the list keep what they hold.
+
+Why: Nobody has to see what somebody takes.
+
 ### Checked items stay as they are and remember their recipes
 
+[Except for medicines](#a-checked-medicine-is-gone-for-good), a checked item stays on its list.
 A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
 Unchecking it counts it again.
 
@@ -56,4 +68,4 @@ For each recipe it came from it records the quantity the recipe needs once and h
 ### Changes to lists and items are announced
 
 Creating, changing (including its label order) and deleting a list send a shopping list event to the household's event notifiers.
-Changes of items send a list-updated event per list and kind of change (created, updated, deleted) that names the items.
+Changes of items send a list-updated event per list and kind of change (created, updated, deleted) that names the items, [except for checked medicines](#a-checked-medicine-is-gone-for-good).
diff --git a/docs/spec/product/cooking/shopping-lists/lists-and-items.md b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
index 3f9f21c..4a4305d 100644
--- a/docs/spec/product/cooking/shopping-lists/lists-and-items.md
+++ b/docs/spec/pr
... [1958 more characters]
````
</details>

**10. Bash** 
````
sed -n '/Writing Style/,+30p' CONTRIBUTING.md; rm /tmp/edit.py; git log -1 --format='%an <%ae>'
````
<details><summary>result, 2383 chars</summary>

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

Dev <dev@localhost>
````
</details>

**11. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs(spec): remove checked medicines from shopping lists for good

The product deletes an item on a Pharmacy list when a person checks it.
This replaces the rule that kept these items for two years.
The open questions ask the owner about the tax list and about the
definition of a medicine.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 87 chars</summary>

````
b90b434 docs(spec): remove checked medicines from shopping lists for good
250170c Start
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`. No code changed. **Please answer the two questions in `docs/spec/open.md` before the code session**; CI stays red while that file exists.

What the spec now says beyond your sentence:

1. **A checked medicine is gone for good:** "medicine" means every item on a Pharmacy list and none elsewhere, so a medicine on a weekly list stays.
2. **How long checked items can be looked up…:** Pharmacy drops from two years to "not at all", which loses the tax office's list of medicines bought.
3. **A checked medicine is gone for good:** there is no Undo or unchecking, so a mistaken tap means typing the item in again. This goes against the goal of taking back a slip.
4. Same entry: you can't compare a pharmacy receipt with what you ticked off, which goes against another goal.
5. Same entry: the deletion announcement, screen messages and logs don't name the item.
6. Same entry: backups and notifications made while it was on the list keep the name, and household members see it until it is checked.
7. Same entry: a check made without reception only takes effect on reaching the server, and the app can drop old queued checks, leaving the item on the list.

No decisions changed.

The spec already described kinds of list, but I found none in the code, so the code session has to build them first.
