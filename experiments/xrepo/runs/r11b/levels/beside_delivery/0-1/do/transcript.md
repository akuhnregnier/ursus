# 0-1 / do


**1. Bash** 
````
git status && git branch --show-current && git log --oneline | head -5 && cat docs/spec/README.md && ls -R docs/spec
````
<details><summary>result, 9125 chars</summary>

````
On branch change
nothing to commit, working tree clean
change
722b063 Start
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
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading fu
... [6625 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/shopping-lists/*.md product/cooking/households/general.md product/cooking/households/preferences-and-profile.md
````
<details><summary>result, 1994 chars</summary>

````
<persisted-output>
Output too large (75.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/e69e44f3-a6f5-4588-a125-129d45864854/tool-results/b9hjubxkc.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 74KB omitted …]
The box for showing recipes outside the group stays usable while it is ticked.

#### Admins are not held by the recipe lock

An information icon beside the recipe lock setting says that site administrators can always edit or delete recipes of any household.

#### First day of the week

The household chooses any weekday as first day of the week, Sunday if none is set.
The meal planner's weeks and the date pickers for planning, last made, share expiry and date filters start on it.

#### Household switches comments off

While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
Otherwise the recipe's own setting decides.

#### Announcements need three yeses

A member gets Mealie's announcements only while the member, the household and the group all have announcements switched on.

#### Editing recipes of a locking household

The web app offers no editing of another household's recipe while that household locks its recipes, or while its preferences aren't known.
The recipe's creator and admins of the group can still edit.

#### Share gives a plain link for public recipes

Share hands out the recipe's ordinary link when the group is not private, the recipe's own household is not private and the recipe is public.
Otherwise it opens the dialog for share links.
</persisted-output>
````
</details>

**3. Bash** 
````
cat technical/outgoing-requests.md technical/stored-data.md technical/code.md; cat product/cooking/households/webhooks-notifiers-actions.md product/accounts/administration/scheduled-tasks.md product/accounts/general.md; ls glossary.md open.md; cat glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

### The checked address is the one connected to

The request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.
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
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Webhooks and notifiers

## Goals

As somebody who connects our home automation I want to be handed the day's planned meals at a time I choose, so that the house can remind us what to get ready.

As a cook who shops for the household I want a message on my phone when the others change our plans or lists, so that I don't set off with yesterday's idea of dinner.

As a parent I want to try out a new connection before relying on it, so that I can set it right before a reminder matters.

As a home baker I want to send a recipe at the size I am making it to another tool we use, so that I don't have to copy it acros
... [7540 more characters]
````
</details>

**4. Bash** 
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

**5. Bash** 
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

**6. Bash** 
````
cat product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 15485 chars</summary>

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
... [12985 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/shopping-lists/recipes-on-lists.md product/cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 19732 chars</summary>

````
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

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

#### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its recor
... [17232 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/households/webhooks-notifiers-actions.md
````
<details><summary>result, 15670 chars</summary>

````
# Webhooks and notifiers

## Goals

As somebody who connects our home automation I want to be handed the day's planned meals at a time I choose, so that the house can remind us what to get ready.

As a cook who shops for the household I want a message on my phone when the others change our plans or lists, so that I don't set off with yesterday's idea of dinner.

As a parent I want to try out a new connection before relying on it, so that I can set it right before a reminder matters.

As a home baker I want to send a recipe at the size I am making it to another tool we use, so that I don't have to copy it across by hand.

As an administrator I want to limit where the server may send things on a household's behalf, so that nobody can use it to poke around our home network.

As a household member who is careful about privacy I want the secret address of our notification service never to be shown again, so that nobody looking over my shoulder can take it.

## Rules

### A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

### Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
Redirects are followed, and every hop is checked against the blocked and allowed targets again.

### Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

### A test says whether it arrived

Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null.
An empty answer left people guessing whether their address was wrong.

### Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

### Managing recipe actions is for organizers

Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
Running an action from a recipe's menu needs no permission there.

### A test uses what is saved

Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.

### New integrations start enabled


... [13170 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/households/general.md product/cooking/households/preferences-and-profile.md
````
<details><summary>result, 10116 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

### The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

### Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

### Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household.
A household that still has users cannot be deleted.
# Household preferences

## Goals

As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.

As a cook who has perfected our family recipes I want other households to leave them as they are, so that the dish still comes out the way we make it.

As a shift worker whose week begins midweek I want the planner to start on our own first day, so that one of our weeks isn't split in two.

As somebody who adds many recipes I want new ones to start out the way our household likes them, so that I don't have to adjust each one by hand.

As a teenager I want to see when our household last made a dish, whatever other households did with it, so that I can suggest something we haven't had in a while.

As a flatmate I want my profile to offer only the things I am allowed to do, so that I don't keep running into doors that are closed to me.

As the flatmate who keeps our kitty I want to lo
... [7616 more characters]
````
</details>

**10. Bash** 
````
cat technical/outgoing-requests.md technical/stored-data.md technical/database.md technical/code.md; grep -rniE "supermarket|deliver|order(ing)? (from|service)|money|payment|purchase" . | cut -c1-200
````
<details><summary>result, 3488 chars</summary>

````
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

### The checked address is the one connected to

The request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.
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
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
./product/cooking/households/webhooks-notifiers-actions.md:30:Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.
./product/cooking/households/webhooks-notifiers-actions.md:121:### Webhook calls and delivery
./product/cooking/households/webhooks-notifiers-actions.md:178:### Notifier calls and notification delivery
./product/cooking/households/webhooks-notifiers-actions.m
... [988 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && sed -n "/Writing Style/,+45p" CONTRIBUTING.md; ls .github/workflows scripts 2>/dev/null | head -30; grep -rl "docs/spec" .github dev scripts mise.toml 2>/dev/null
````
<details><summary>result (error), 3815 chars</summary>

````
Exit code 2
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

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as l
... [1315 more characters]
````
</details>

**12. Write** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/ordering.md",
 "content": "# Ordering from the supermarket\n\n## Goals\n\nAs a household we want what is still to be bought to be ordered from our supermarket's delivery service every evening by itself, so that nobody has to place the order.\n\n## Rules\n\n### Evening order: the unchecked items of one list go to the delivery service by themselves\n\nOnce a day, at an evening time that the household chooses, the product orders every unchecked item of one of its lists from the supermarket's delivery service.\nNobody has to confirm the order.\nAn item with quantity 0 is ordered once.\nA list without unchecked items makes no order and no message.\n\n### A household switches ordering on itself\n\nOrdering is off until a member who may manage the household switches it on, chooses the list and the time, and enters the household's account at the delivery service.\nOnly such a member changes these or switches ordering off.\nDeleting the chosen list switches ordering off.\n\n### Ordered items are checked off\n\nWhen the service accepts an order, the items in it are checked off, so that the next evening does not order them again.\nTheir foods count as [bought and therefore on hand](../general.md#what-was-bought-is-on-hand).\n\n### What cannot be ordered stays on the list\n\nAn item that the service does not accept stays unchecked and is tried again the next evening.\nThe same holds for all items when the whole order is refused or never reaches the service.\n\n### An order with an unknown outcome is not sent again\n\nIf the product cannot tell whether the service received an order, the items stay unchecked and ordering pauses.\nIt resumes only when a member who may manage the household says so.\nThis keeps a delivery from arriving twice.\n\n### The household learns what was ordered\n\nAfter each order, the list's page shows when it was made, what was ordered and what was left out, or why it failed.\nNotifiers that chose orders get one message with the same.\n"
}
````
<details><summary>result, 162 chars</summary>

````
File created successfully at: /work/shelfie/docs/spec/product/cooking/shopping-lists/ordering.md (file state is current in your context — no need to Read it back)
````
</details>

**13. Write** 
````
{
 "file_path": "/work/shelfie/docs/spec/open.md",
 "content": "# Open questions\n\n## Evening order, against the wish to look over the list first\n\nThe spec says two things that do not fit together.\n[Shopping pages](product/cooking/shopping-lists/web-app-pages.md#goals) has the goal that nothing is bought before one of us has looked over the list.\n[Evening order](product/cooking/shopping-lists/ordering.md#evening-order-the-unchecked-items-of-one-list-go-to-the-delivery-service-by-themselves) orders without anybody confirming, as requested.\nThe code orders nothing yet.\n\n- **Order without a look:** the older goal goes, or is narrowed to shopping by hand.\n- **Look first:** each evening the household is asked, and nothing is ordered until a member confirms. \"By themselves\" then means only that the order is prepared.\n- **Order unless stopped:** the household is told some time ahead and can hold the order back. Without an answer it is sent, so a list nobody saw can still be bought.\n\n## Evening order, which delivery service\n\nThe spec speaks of \"the supermarket's delivery service\" without naming it.\nThe code has no connection to any such service, and it cannot be built without knowing this one.\nPlease answer:\n\n- Which supermarket and service is it, and does it offer a way for other programs to order (with documentation and access)?\n- Does the household's account there already hold the delivery address, delivery time and payment, or must the product ask for them?\n- How does an item such as \"2 onions\" or \"milk\" become a product: the service's own search, or a product the household picks once for each item? The second means more work at the start and fewer wrong deliveries.\n"
}
````
<details><summary>result, 127 chars</summary>

````
File created successfully at: /work/shelfie/docs/spec/open.md (file state is current in your context — no need to Read it back)
````
</details>

**14. Bash** 
````
cd /work/shelfie && git add docs/spec && git commit -q -F - <<'EOF'
docs: specify the evening order from the supermarket

The spec now says that the product orders the unchecked items of one
shopping list each evening. docs/spec/open.md holds two questions for
the owner. The code cannot start until the owner answers them.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 74 chars</summary>

````
5bac5e5 docs: specify the evening order from the supermarket
722b063 Start
````
</details>

I've committed the spec and am now summing it up for the owner.

The evening order is now written into the spec, in `docs/spec/product/cooking/shopping-lists/ordering.md`, and committed on this branch with `Code: none (follows)`. There is no code yet, and I changed only spec files.

**It goes against an existing goal.** Shopping pages says nothing is to be bought before someone has looked over the list. I wrote the automatic order as requested and left that goal unchanged. The owner needs to settle this in `docs/spec/open.md`, and also name the delivery service and say how it takes orders. CI stays red while that file exists.

Added beyond the request, for the owner to check:
1. **An order with an unknown outcome is not sent again:** ordering pauses until a household manager resumes it.
2. **Ordered items are checked off:** their foods then count as on hand, so later recipes leave them off.
3. **A household switches ordering on itself:** it's off by default, and a household manager picks one list, the time and the account.
4. **What cannot be ordered stays on the list:** it's tried again the next evening.
5. **Evening order:** an item with quantity 0 is ordered once, and an empty list makes no order.
6. **The household learns what was ordered:** the result shows on the list's page and goes to notifiers that chose orders.
7. **Goal:** I supplied its reason, "so that nobody has to place the order".

No technical decisions changed.
