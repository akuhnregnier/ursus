# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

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

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

### A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

### A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
Entries of the past stay as they are.

### Shopping from the plan uses the planned scale

Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.

### Changing the plan leaves shopping lists alone

Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list.
Things vanished from the list while somebody was standing in the shop.

### A merged recipe stays planned

Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged.
Tidying up duplicates otherwise left holes in next week.

### Planned is not yet cooked

Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day.
Dishes that were only planned, or planned for two meals, showed up as favourites.

### Headings are not things to buy

Any further way of putting a recipe's ingredients on a shopping list makes no item from a section title or an empty line.
People found "For the sauce" on their list in the shop.

### A new recipe setting changes no existing recipe

A recipe setting added from now on has a household preference as its default for new recipes, and existing recipes behave as they did before.
People disliked going through hundreds of recipes after an update.

### What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer.
A date more than 180 days ahead is refused with 422.
Share links of recipes are older and keep their 30 days.

### A revoked link closes everything it opened

Every further address that serves something through a share link checks on each request that the link is neither revoked nor expired, and answers 404 otherwise.
People revoke a link because they want it closed now, not after a cache or a daily task.

### Cooking a dish once is recorded once

Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day.
Two people at one table both tapped, and the history counted two dinners.

### An import creates no food or unit unasked

A way of importing added from now on links only foods and units that the group already has; the others stay as words in the ingredient's note and are created only if the request sets createFoodsAndUnits to true.
Imports filled the lists with near-duplicates.

### Filters composed by the product name organizers by id

A query filter that the product composes itself, for a cookbook or a meal plan rule, names categories, tags and tools by their id (tags.id), never by name.
Renaming a tag silently emptied what relied on it.

### A recipe count matches what opens

A number of recipes newly shown beside a cookbook or organizer counts exactly the recipes that the same requester gets on opening it, so a visitor's count holds public recipes only.
A tile saying 12 that opened 3 looked like lost recipes.

### A merge is announced like a deletion

Where subscribers are told that a kind of thing was deleted, every merge added for that kind tells them too, with the ids of the one that went and the one that stayed.
Connected systems kept showing tags and labels that no longer existed.

### What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
Checking an item is not yet buying it.

### Computed amounts have at most three decimal places

An amount that the product computes is rounded to three decimal places before it is stored.
An amount that a person typed stays as typed.

### Vocabulary changes leave ingredient wording alone

Renaming or merging a food or unit, by any way added from now on, leaves the originalText and note of every recipe ingredient as they are.
They are what the cook wrote or imported, and the only way to check a wrong merge.

### A preview creates no foods or units

Every further parse or import preview creates no food, unit, alias or label; they are created only when the person saves the result.
Abandoned imports left junk behind.

### A label set by hand on an item stays

No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food.
People had to sort the same item again before every trip.

### No conversion between volume and weight by guess

Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts.
A cup of flour is not a cup of sugar in grams.

### Ingredients left off are named

When a further way of putting recipes on a list adds at least one item and leaves ingredients out, its answer has skipped, with the text of each ingredient left out.
People came home without something they thought was on the list.

### A recipe goes on a list at most 20 times at once

Every further way of putting a recipe on a list takes a number of times above 0 and at most 20; anything else is refused with 422.
A typo once filled a list with flour for a bakery.

### Shopping text creates no food

Whatever turns text into shopping list items from now on uses a food only if the group already has it, and otherwise keeps the whole text as the item's note; it never creates a food.
Every typo became another food in the search.

### Items without a label come last

Every further view, export or print of a list grouped by label follows that list's label order and puts items without a label after all the others.
Unsorted items at the top sent people back and forth through the shop.

### What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403.
The older calls for creating them don't check that yet.
A single entry on a board or a list shapes nothing.

### A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404.
The older calls for reading cookbooks still show them.

### Weeks start on the household's first day

Whatever from now on groups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale.
A week that began on the wrong day split the weekend's cooking.

### A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for.
A badge saying 5 above a list of 3 was reported as lost data.

### Nothing becomes public by itself

Something new starts not public, also when it is made from something public.
Only a person makes it public, by changing it afterwards.

### What people write to each other stays behind the sign-in

What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
Comments that stand directly under a recipe are the one exception, they are meant for its readers.

### A secret link does not travel on

Every new page or answer opened by a secret token without sign-in sends Referrer-Policy: no-referrer.
Otherwise a click on a source address hands the token to that other site.

### Visitors count only what they can open

A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes.
A category that promised 40 recipes and showed 3 looked broken.

### Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

### Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

### A visitor's query filter cannot widen what is public

No filter a visitor sends widens what is listed: no quotes, brackets or operators in their queryFilter reach anything that is not public.
