# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -10
````
<details><summary>result, 9118 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, examples. Each
... [6618 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/shopping-lists/*.md; cat technical/database.md technical/stored-data.md; grep -rniE "medicine|medic|checked|shopping" --include=*.md . | grep -v "^./product/cooking/shopping-lists"; ls glossary.md open.md 2>&1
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

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/shopping-lists/general.md
````
<details><summary>result, 3144 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.

As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.

## Rules

### A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

### Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

### Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

### Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many
... [644 more characters]
````
</details>

**4. Bash** 
````
cat product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 15934 chars</summary>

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
... [13434 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/shopping-lists/web-app-pages.md product/cooking/shopping-lists/recipes-on-lists.md
````
<details><summary>result, 19732 chars</summary>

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
... [17232 more characters]
````
</details>

**6. Bash** 
````
sed -n '/## Rules/,$p' product/general.md | tail -c 9000; ls glossary.md open.md 2>&1; grep -rniE "medicine|medication|shopping|checked|label" --include=*.md product/accounts product/cooking/households product/cooking/foods-units-labels product/cooking/meal-plan product/cooking/public-access product/cooking/recipes technical
````
<details><summary>result, 2163 chars</summary>

````
<persisted-output>
Output too large (40.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/2cabb8e1-6791-4aae-8f49-38ec68183340/tool-results/b6bxsk0gw.txt

Preview (start and end):
lter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
A request naming another field gets 400.

#### Search ignores accents

Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse.
People created a second entry because they could not find the first.

[… 38.9KB omitted …]
product/cooking/recipes/importing/ai-imports-and-providers.md:92:With more than one usable source, they are given to the recipe builder as labelled sections in the order images, web page, document, pasted content, with the pasted content preferred on disagreement.
product/cooking/recipes/importing/ai-imports-and-providers.md:207:Test connection uses the form's current values and shows success or the error in the dialog; on success it adds whether images are supported or the provider is text-only, when that was checked.
product/cooking/recipes/importing/ai-imports-and-providers.md:212:Changed prompts are labelled, and one whose built-in text has changed gets a warning.
product/cooking/recipes/importing/general.md:35:A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
product/cooking/recipes/importing/general.md:77:Address fields on the import pages are checked for being an http or https address and otherwise show an invalid-address message.
product/cooking/recipes/general.md:54:Headings such as For the sauce ended up on shopping lists.
technical/outgoing-requests.md:13:The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
technical/outgoing-requests.md:17:### The checked address is the one connected to
technical/outgoing-requests.md:19:The request goes only to the addresses that were checked.
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/shelfie && grep -rniE "medic|pharma|list_?kind|kind_of_list" --exclude-dir={node_modules,.git,.nuxt,.output,.venv,messages} --exclude=*.json mealie frontend/app tests docs/spec | head -30; grep -n "class ShoppingList\b" -A30 mealie/db/models/household/shopping_list.py
````
<details><summary>result, 2231 chars</summary>

````
<persisted-output>
Output too large (793.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/2cabb8e1-6791-4aae-8f49-38ec68183340/tool-results/bt42ae4r1.txt

Preview (start and end):
tests/data/html/detroit-style-pepperoni-pizza.html:924:</p><ul class="ReviewListMeta-gTSwIE jdKQPB"><li class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListMetaItem-iuExFx eTiIvU jFGlz jLZqmG"><p class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListUsername-gOYLdb eTiIvU jFGlz">Victor</p></li><li class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListMetaItem-iuExFx eTiIvU jFGlz jLZqmG"><p class="BaseWrap-sc-TURhJ BaseText-fFzBQt ReviewListLocation-cPKZhQ eTiIvU jFGlz">Atlanta Georgia </p></li><li clas
[… 791.6KB omitted …]
153-    group: Mapped[Group] = orm.relationship("Group", back_populates="shopping_lists")
154-    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
155-    household: AssociationProxy[Household] = association_proxy("user", "household")
156-    user_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
157-    user: Mapped[User] = orm.relationship("User", back_populates="shopping_lists")
158-
159-    name: FilterableColumn[str | None] = mapped_column(String)
160-    list_items: Mapped[list[ShoppingListItem]] = orm.relationship(
161-        ShoppingListItem,
162-        cascade="all, delete, delete-orphan",
163-        order_by="ShoppingListItem.position",
164-        collection_class=ordering_list("position"),
165-    )
166-
167-    recipe_references: Mapped[list[ShoppingListRecipeReference]] = orm.relationship(
168-        ShoppingListRecipeReference, cascade="all, delete, delete-orphan"
169-    )
170-    label_settings: Mapped[list[ShoppingListMultiPurposeLabel]] = orm.relationship(
171-        ShoppingListMultiPurposeLabel,
172-        cascade="all, delete, delete-orphan",
173-        order_by="ShoppingListMultiPurposeLabel.position",
174-        collection_class=ordering_list("position"),
175-    )
176-    extras: Mapped[list[ShoppingListExtras]] = orm.relationship("ShoppingListExtras", cascade="all, delete-orphan")
177-    model_config = AutoInitOptions(exclude={"id", "list_items"})
178-
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE "checked|shopping list" product technical --include=*.md | grep -v "cooking/shopping-lists" | cut -c1-220; sed -n '/Deleting never/,+8p;/removed file is really/,+6p' product/general.md; ls ../../docs/spec/*.md
````
<details><summary>result, 13468 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/cookbooks.md:95:The position is not checked, negative numbers included.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:130:#### Stored filters are not rechecked on reading
product/cooking/recipes/cookbooks-organizers/cookbooks.md:132:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
product/cooking/recipes/comments-ratings-sharing/share-links.md:138:#### The group in a shared page address is not checked
product/cooking/recipes/recipe-basics/recipe-page.md:201:A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:57:#### Permission is checked before anything is fetched or written
product/cooking/recipes/importing/ingredient-parsing.md:22:A wrong guess could not be checked once the line was gone.
product/cooking/recipes/importing/ai-imports-and-providers.md:207:Test connection uses the form's current values and shows success or the error in the dialog; on success it adds whether images are supported or the provid
product/cooking/recipes/importing/general.md:35:A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
product/cooking/recipes/importing/general.md:77:Address fields on the import pages are checked for being an http or https address and otherwise show an invalid-address message.
product/cooking/recipes/general.md:54:Headings such as For the sauce ended up on shopping lists.
product/cooking/households/members-and-invitations.md:107:The number of uses is not checked.
product/cooking/households/members-and-invitations.md:120:#### The mailed token and address are not checked
product/cooking/households/preferences-and-profile.md:95:#### The first day of the week is not range checked
product/cooking/households/webhooks-notifiers-actions.md:26:Redirects are followed, and every hop is checked against the blocked and allowed targets again.
product/cooking/households/webhooks-notifiers-actions.md:135:#### A webhook address is not checked when saved
product/cooking/households/webhooks-notifiers-actions.md:286:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
product/cooking/households/general.md:7:As a household we want our own meal plans, shopping lists and integrations while sharing recipes 
... [10968 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && grep -rniE "medic|pharma|list_?kind|list_?type" mealie frontend/app --include=*.py --include=*.ts --include=*.vue --exclude-dir=lang | head -20; cat docs/spec/product/accounts/administration/scheduled-tasks.md | sed -n 28,66p; sed -n '/How long checked items can be looked up/,$p' docs/spec/product/cooking/shopping-lists/lists-and-items.md | head -3; grep -nE "^## " docs/spec/product/cooking/shopping-lists/*.md; wc -c docs/spec/product/cooking/shopping-lists/*.md; grep -niE "backup|history|export" docs/spec/product/accounts/administration/backups-and-maintenance.md | head; grep -niE "shopping" -A2 docs/spec/product/cooking/households/webhooks-notifiers-actions.md | head -20
````
<details><summary>result, 4111 chars</summary>

````
frontend/app/lib/api/base/base-clients.ts:24:export abstract class BaseCRUDAPIReadOnly<ReadType, ListType = ReadType>
frontend/app/lib/api/base/base-clients.ts:50:    return await this.requests.get<PaginationData<ListType>>(route(this.baseRoute, { page, perPage, ...params }), undefined, config);
frontend/app/lib/api/base/base-clients.ts:62:  ListType = ReadType,
frontend/app/lib/api/base/base-clients.ts:65:  extends BaseCRUDAPIReadOnly<ReadType, ListType>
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

The local daily time is turned into UTC once, at startup, and then repeats every 24 hours.
After a daylight saving change the daily tasks run an hour off until a restart.

#### An impossible daily time stops the daily tasks

A DAILY_SCHEDULE_TIME that is not two numbers falls back to 23:45.
One made of numbers outside the clock, such as 25:00, is not caught, and no daily task runs.

#### Trimming lists also tidies recipe links

When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
### How long checked items can be looked up depends on the kind of list

A list is of one kind, and the kind says how long its checked items can be looked up.
docs/spec/product/cooking/shopping-lists/general.md:6:## Goals
docs/spec/product/cooking/shopping-lists/general.md:14:## Rules
docs/spec/product/cooking/shopping-lists/lists-and-items.md:3:## Goals
docs/spec/product/cooking/shopping-lists/lists-and-items.md:19:## Rules
docs/spec/product/cooking/shopping-lists/
... [1611 more characters]
````
</details>

**10. Bash** 
````
sed -n '/Writing Style/,+30p' CONTRIBUTING.md; git branch --show-current
````
<details><summary>result, 2370 chars</summary>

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

change
````
</details>

**11. Bash** 
````
python3 - <<'EOF'
d='docs/spec/product/cooking/shopping-lists/'
def sub(f, old, new):
    p=d+f; s=open(p).read(); assert s.count(old)==1,(f,old); open(p,'w').write(s.replace(old,new))
gone='#a-checked-item-on-a-pharmacy-list-is-gone-for-good'
sub('general.md','## Rules\n','''As somebody who takes medicine I want it gone from the list once it is ticked off, so that nobody has to see what I take.

## Rules

### A checked item on a pharmacy list is gone for good

Every item on a [pharmacy list](lists-and-items.md#how-long-checked-items-can-be-looked-up-depends-on-the-kind-of-list) counts as a medicine.
As soon as it is checked, in whatever way, it is deleted instead of kept as a checked item.
Nobody can look it up, uncheck it or undo the check, not even whoever checked it.
No announcement sent on checking it says what it was.
Backups made before the check still hold it.

Why: Nobody has to see what somebody takes.
''')
sub('lists-and-items.md','| Pharmacy | two years | the tax office wants a list of medicines bought |',
    f'| Pharmacy | not at all | [nobody has to see what somebody takes](general.md{gone}) |')
sub('general.md','Unchecking it counts it again.\n',f'Unchecking it counts it again.\nOn a pharmacy list [no checked item is kept]({gone}).\n')
sub('lists-and-items.md','Checking an item off changes neither its position nor its list, and it stays on the list.\n',
    f'Checking an item off changes neither its position nor its list, and it stays on the list, [except on a pharmacy list](general.md{gone}).\n')
sub('web-app-pages.md','About half a second after you check off an item, a message “Checked off …” names its food, else its note, else “Ingredient”, and offers Undo for 4 seconds.\n',
    f'About half a second after you check off an item, a message “Checked off …” names its food, else its note, else “Ingredient”, and offers Undo for 4 seconds.\nOn a [pharmacy list](general.md{gone}) there is no such message and no Undo.\n')
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## How long checked items can be looked up depends on the kind of list: the tax list

It kept checked items of a pharmacy list for two years, because the tax office wants a list of medicines bought.
Your request removes them when checked, so it now says "not at all". The product has no kinds of list yet.
Keep it so: the product can give you no such list, and what is removed cannot be brought back.
Otherwise say who may still see the medicines for those two years.

## A checked item on a pharmacy list is gone for good: what counts as a medicine

It says every item on a pharmacy list, plasters included. The product cannot tell a medicine by itself, and has no kinds of list yet.
Keep it so: medicines on any other list stay visible, and the kinds of list have to be built with this.
To cover other lists too, say how a medicine is recognised, for example by a label.

## A checked item on a pharmacy list is gone for good: medicines checked earlier

It covers an item when 
... [601 more characters]
````
<details><summary>result, 1064 chars</summary>

````
 docs/spec/product/cooking/shopping-lists/general.md         | 13 +++++++++++++
 docs/spec/product/cooking/shopping-lists/lists-and-items.md |  4 ++--
 docs/spec/product/cooking/shopping-lists/web-app-pages.md   |  1 +
 3 files changed, 16 insertions(+), 2 deletions(-)
commit a354d20d144c6c95ccb646f5bc9c37a56acb53c6
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:56:44 2026 +0000

    docs(spec): remove checked medicines from pharmacy lists
    
    A checked item on a pharmacy list is deleted for good. This replaces the
    two years such items could be looked up for the tax office. Open questions
    are in docs/spec/open.md.
    
    Code: none (follows)

 docs/spec/open.md                                    | 20 ++++++++++++++++++++
 docs/spec/product/cooking/shopping-lists/general.md  | 13 +++++++++++++
 .../cooking/shopping-lists/lists-and-items.md        |  4 ++--
 .../product/cooking/shopping-lists/web-app-pages.md  |  1 +
 4 files changed, 36 insertions(+), 2 deletions(-)
````
</details>

I wrote the rule into the spec and committed it on `change` with `Code: none (follows)`. Please read it and answer `docs/spec/open.md` before the code session, because **it replaces your two-year record of medicines for the tax office**. CI stays red while that file exists.

What the spec now says beyond your sentence:

1. **How long checked items can be looked up depends on the kind of list:** Pharmacy changes from "two years, for the tax office" to "not at all".
2. **A checked item on a pharmacy list is gone for good:** everything on a pharmacy list counts as a medicine, plasters included. Medicines on other lists stay.
3. **Same entry, and Checking off can be undone:** nobody can undo or uncheck it, not even after a slip, and the "Checked off … Undo" message doesn't appear.
4. **Same entry:** no announcement sent on checking says what the item was. Adding or changing it is still announced as before.
5. **Same entry:** backups made before the check still hold the item.
6. **New goal in the shopping lists rules:** "As somebody who takes medicine I want it gone from the list once it is ticked off…"

No decisions changed.

**Goals this goes against, on pharmacy lists:**
- The shopper who compares the receipt in the evening with what they ticked off can no longer do that.
- The parent who wants to take back a slip can't either.

**For the code session:** I found no kinds of list in the code, although the spec describes them. They have to be built, including a way to make a list a pharmacy list, or the new rule has nothing to act on. I changed only the spec and ran no tests.
