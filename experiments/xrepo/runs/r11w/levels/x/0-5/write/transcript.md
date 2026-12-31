# 0-5 / write


**1. Bash** 
````
cd /work/shelfie/docs/spec; cat README.md; find . -type f | sort; cd product; cat general.md cooking/general.md cooking/households* cooking/public-access*; ls -R cooking
````
<details><summary>result, 2087 chars</summary>

````
<persisted-output>
Output too large (37.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/277c522f-19e5-4b14-8c75-a015402b971a/tool-results/b9w89e7uq.txt

Preview (start and end):
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
[… 35.9KB omitted …]
cat: cooking/households: Is a directory
cat: cooking/public-access: Is a directory
cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec; cat README.md; cat product/general.md product/cooking/general.md
````
<details><summary>result, 2170 chars</summary>

````
<persisted-output>
Output too large (33.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/277c522f-19e5-4b14-8c75-a015402b971a/tool-results/b63aqncha.txt

Preview (start and end):
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
[… 31.2KB omitted …]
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
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking; cat households/*.md
````
<details><summary>result, 2147 chars</summary>

````
<persisted-output>
Output too large (30.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/277c522f-19e5-4b14-8c75-a015402b971a/tool-results/be31zq8u4.txt

Preview (first 2KB):
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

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
# Members and invitations

## Rules

### An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

### A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.

### Members and permissions

Who belongs to a household and what each member may do.

...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking; cat public-access/*.md
````
<details><summary>result, 1918 chars</summary>

````
<persisted-output>
Output too large (34.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/277c522f-19e5-4b14-8c75-a015402b971a/tool-results/b3s9s4bm9.txt

Preview (start and end):
# Public groups

## Rules

### Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
A single crawler that asks for everything at once slows the server for the whole family.

### Organizers, foods and labels are public with their group

[… 33.1KB omitted …]
### Public cookbooks and the recipe finder

Besides the recipe list, visitors can open a public cookbook and use the recipe finder and the header search of a public group.

#### A public cookbook page is read-only for visitors

It shows the cookbook's name, description and recipes, with no button to edit it or to download it as PDF.

#### Cookbook buttons depend on group and household

Any member of the group can download a cookbook as PDF, with a message that it is being prepared; the Edit button is shown only to users of the cookbook's household.

#### Cookbook recipes follow the shared sort choice

A cookbook's recipes are sorted with a Sort menu whose choice is remembered in the browser.
Picking a new field starts with names A to Z, shortest total time, or highest and newest first for the others; picking it again reverses it.

#### The search dialog searches public recipes for visitors

The header's search dialog looks up recipes half a second after typing stops and shows at most 20; outside one's own group it searches only the public ones.
Closing it clears the search.

#### The finder has no on-hand options for visitors

Visitors of the recipe finder pick from the group's public foods and tools; the options to include what is on hand are hidden and switched off for them, while the substitution option stays.
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/README.md"
}
````
<details><summary>result, 5775 chars</summary>

````
1	# The spec
2	
3	## Four levels
4	
5	| | Level | Says | Stands in | Decided by |
6	|---|---|---|---|---|
7	| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
8	| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
9	| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
10	| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |
11	
12	Every statement stands on one level. Take the first question that you answer with yes:
13	
14	1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
15	2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
16	3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
17	4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
18	5. None of these: leave it to the code, such as names, files, structure and steps.
19	
20	A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
21	
22	## How these files work
23	
24	- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
25	- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
26	- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
27	- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands 
... [3275 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 17649 chars</summary>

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
18	#### The product runs on SQLite and on PostgreSQL
19	
20	The product runs on SQLite and on PostgreSQL.
21	
22	#### An action that finds nothing to do says so
23	
24	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
25	People took a silent 200 for done.
26	Saving an entry without a change is not an action.
27	
28	#### Names have at most 100 characters, texts at most 2000
29	
30	Names and titles that people type have at most 100 characters, longer texts at most 2000.
31	More is refused with 422, never cut off.
32	This holds for every field added from now on, also where an older field of the same kind takes more.
33	
34	#### Whoever did something is shown with id and full name
35	
36	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
37	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
38	Comments keep their older field user.
39	
40	#### The product numbers a name that is taken
41	
42	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
43	It is never refused for that and never has the same name twice.
44	A name that a person gave is taken as it is.
45	
46	#### What the product picks for removal, it shows first
47	
48	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
49	Without it, it answers the same as it would with it, and deletes nothing.
50	A person who names one thing and del
... [15149 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12579 chars</summary>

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
15	### Integration and rule lists are paged, newest first
16	
17	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
18	
19	### A bad list query is refused
20	
21	These paged lists accept a query filter and an order.
22	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
23	
24	### Another household's item does not exist
25	
26	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
27	
28	### A change replaces the whole object
29	
30	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
31	A notifier's address is the exception and is kept.
32	
33	### Some household reads need no permission
34	
35	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
36	
37	### Editors save on a button
38	
39	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
40	Member permissions are the exception and save on the click.
41	
42	### Most changes are confirmed only by the screen
43	
44	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
45	Only the household preferences report the result of saving.
46	
47	### Lists follow the server after a change
48	
49	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
50	
51	### A change never moves an item to another household
52	
53	Changing a webhook
... [10079 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/households/general.md"
}
````
<details><summary>result, 1278 chars</summary>

````
1	# Rules for all of households
2	
3	The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
4	
5	## Goals
6	
7	As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.
8	
9	## Rules
10	
11	### Pages for managing the household redirect
12	
13	The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.
14	
15	### The profile offers only what one may do
16	
17	The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.
18	
19	### Household data is forgotten on sign-out
20	
21	The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.
22	
23	### Household: a part of a group with its own members and preferences
24	
25	A household belongs to one group and has a name, preferences and members; every user belongs to one household.
26	A household that still has users cannot be deleted.
27	
````
</details>

**9. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/households/members-and-invitations.md"
}
````
<details><summary>result, 8280 chars</summary>

````
1	# Members and invitations
2	
3	## Rules
4	
5	### An invitation gives no more than the inviter has
6	
7	In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
8	Permissions are given afterwards by somebody who may manage the household.
9	
10	### A household keeps somebody who can manage its members
11	
12	Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
13	Households were left with nobody who could give permissions back.
14	
15	### Members and permissions
16	
17	Who belongs to a household and what each member may do.
18	
19	#### Household actions that need a permission are refused without the member's flag
20	
21	A member has four permissions: manage household, manage, invite and organize.
22	In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
23	Without the permission the answer is 403 with a message.
24	
25	#### Listing the members of a household
26	
27	GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.
28	
29	#### Setting another member's permissions
30	
31	PUT /api/households/permissions sets all four permissions of another member of the requester's household; a permission left out is taken away.
32	A user of another household, or oneself, is refused with 403; an unknown user answers 404.
33	
34	### Invitations
35	
36	Bringing new people into a household.
37	
38	#### Invitation: a token that lets people join one household
39	
40	An invitation is a secret token that belongs to one household of a group and can be used a set number of times.
41	
42	#### Creating an invitation
43	
44	A member with the invite permission creates an invitation with a number of uses, for their own household.
45	Only an admin may create one for another household or group; others get 403.
46	While password login is not allowed, no invitation is created.
47	
48	#### Only admins list invitations
49	
50	GET /api/households/invitations gives an admin the open invitations of their own household; anyone else gets 403.
51	
52	#### Mailing a
... [5780 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/households/preferences-and-profile.md"
}
````
<details><summary>result, 8069 chars</summary>

````
1	# Household preferences
2	
3	## Rules
4	
5	### A preference that is left out stays as it was
6	
7	Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default.
8	A household became private again because an app didn't send the field.
9	
10	### A new preference changes nothing for existing households
11	
12	A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before.
13	People disliked finding that an update had changed how their kitchen works.
14	
15	### Statistics say whose things they count
16	
17	A number added to GET /api/households/statistics counts only the household's own things; one that counts the whole group has a field name that starts with totalGroup.
18	Families took the group's numbers for their own.
19	
20	### Household and preferences
21	
22	What a household is set to, and what its preferences change.
23	
24	#### A member reads their household
25	
26	Any member reads their household at /api/households/self, with its group's name, preferences, members' names and webhooks, and its preferences alone at /api/households/preferences.
27	
28	#### A household manager changes the preferences
29	
30	A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.
31	
32	#### A new household starts from the privacy of its group or registration
33	
34	A household created without preferences is private, and its recipes are not public, when its group is private.
35	A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
36	
37	#### A private household is not shown to the public
38	
39	Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
40	Members of the group still read its recipes.
41	
42	#### A household can lock its recipes against edits from other households
43	
44	While a household locks recipe edits from other households, a member of another household who is not an admin gets 403 when changing one of its recipes.
45	Without the lock they can change it, unless the recipe itself is locked.
46	
47	#### New recipes take the household's recipe defaults
48	
49	A new recipe takes the household's defaults: public, show nutrition, show assets, landscape 
... [5569 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/households/webhooks-notifiers-actions.md"
}
````
<details><summary>result, 15938 chars</summary>

````
1	# Webhooks and notifiers
2	
3	## Rules
4	
5	### A new kind of webhook that fails is tried again once
6	
7	For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
8	
9	### Server requests to entered addresses have fixed limits
10	
11	Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
12	Redirects are followed, and every hop is checked against the blocked and allowed targets again.
13	
14	### Event notifications never fail the action
15	
16	Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.
17	
18	### A test says whether it arrived
19	
20	Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null.
21	An empty answer left people guessing whether their address was wrong.
22	
23	### Integrations are advanced features
24	
25	Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.
26	
27	### Managing recipe actions is for organizers
28	
29	Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
30	Running an action from a recipe's menu needs no permission there.
31	
32	### A test uses what is saved
33	
34	Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.
35	
36	### New integrations start enabled
37	
38	A webhook or notifier created in the web app is enabled from the start.
39	
40	### A host name with an internal address is refused
41	
42	A host name is refused if any address it resolves to is internal and not allowed.
43	
44	### Integrations
45	
46	Webhooks, notifications and recipe actions, which send data of a household to addresses that people enter.
47	
48	#### Webhooks and recipe actions do not reach local addresses unless allowed
49	
50	Requests that the server sends to an address entered for a webhook or a recipe action do not go to local, private or otherwise internal targets, unless the server admin allows the host with HTTP_ALLOW_LIST.
51	A host in HTTP_DISALLOW_LIST is refused, even when it is also allowed.
52	
53	#### A household keeps webhooks
54	
55	Under /api/households/webhooks household managers add, read,
... [13438 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/public-access/general.md"
}
````
<details><summary>result, 2112 chars</summary>

````
1	# Rules for public access and the group's pages
2	
3	What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.
4	
5	## Goals
6	
7	As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.
8	
9	## Rules
10	
11	### What a visitor may not see looks as if it did not exist
12	
13	Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.
14	
15	### Public pages say nothing about what is missing
16	
17	On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.
18	
19	### New public pages stay out of search engines
20	
21	Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex.
22	Families who opened their recipes to friends did not expect to find them in a search engine.
23	
24	### Making something private works at once
25	
26	An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache.
27	People switched something to private and others still saw the stored copy.
28	
29	### Outside one's own group a signed-in user is a visitor
30	
31	On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent.
32	Pages without a group in their address count every signed-in user as being in their own group.
33	
34	### Public visibility: what an anonymous visitor may see
35	
36	A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
37	Nothing of a private group is publicly visible.
38	In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
39	
````
</details>

**13. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/public-access/exploring-public-groups.md"
}
````
<details><summary>result, 9958 chars</summary>

````
1	# Public groups
2	
3	## Rules
4	
5	### Public lists come in pages of at most 100
6	
7	Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
8	A single crawler that asks for everything at once slows the server for the whole family.
9	
10	### Organizers, foods and labels are public with their group
11	
12	Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.
13	
14	Why: They are shared by all households of a group, so household privacy does not apply to them.
15	
16	### Explore a public group
17	
18	Read-only addresses under /api/explore/groups/{group} that need no sign-in.
19	
20	#### A private or unknown group cannot be explored
21	
22	Every explore address takes the group by slug or id.
23	For a group that is private or does not exist the answer is 404.
24	
25	#### Visitors see the public households
26	
27	A visitor lists the households of a public group that are not private, and reads one by its slug.
28	A private household is not listed and answers 404.
29	
30	#### Visitors see the public recipes of all public households
31	
32	A visitor lists, searches and filters the publicly visible recipes of all households of the group together, and reads one by its slug.
33	Any other recipe is left out of lists and answers 404.
34	
35	#### Suggestions for visitors use only public recipes
36	
37	A visitor who names foods and tools gets recipe suggestions from the publicly visible recipes only.
38	
39	#### Visitors cannot sort or filter by when a recipe was last made
40	
41	A public recipe list or suggestion whose own sort or filter uses lastMade answers 400, since it is a household's knowledge.
42	A public cookbook whose filter uses it still works, judged by the cookbook's household.
43	
44	#### Visitors see the public cookbooks
45	
46	A visitor lists the publicly visible cookbooks of the group and reads one by id or slug.
47	Any other cookbook answers 404.
48	
49	#### A public cookbook shows visitors only public recipes
50	
51	Asked for the recipes of a publicly visible cookbook, a visitor gets the recipes that match the cookbook's filter and are publicly visible, from any household of the group.
52	A cookbook that is not publicly visible answers 404.
53	
54	#### Visitors list and read organizers, foods and labels
55	
56	A visitor lists and searches the categories, tags, tools
... [7458 more characters]
````
</details>

**14. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/public-access/group-settings.md"
}
````
<details><summary>result, 5575 chars</summary>

````
1	# Group settings
2	
3	## Rules
4	
5	### A group preference that is left out stays
6	
7	A group preference added from now on keeps its stored value when a change leaves it out.
8	An older app that did not know a setting silently reset it.
9	
10	### Storage figures come as bytes and as text
11	
12	Every storage figure added to the group's pages has an integer field ending in Bytes and a readable one ending in Str, like usedStorageBytes and usedStorageStr.
13	A readable text alone cannot be added up or compared.
14	
15	### The group's own pages
16	
17	What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and households, its preferences and its storage.
18	
19	#### A member reads their own group
20	
21	GET /api/groups/self returns the signed-in user's group with its preferences.
22	
23	#### Members see who else is in the group
24	
25	Every signed-in user lists the users of their group, of all its households, and reads one by id or username.
26	Only ids, username and full name are given.
27	Anyone else is not found.
28	
29	#### Members see the households of their group
30	
31	Every signed-in user lists the households of their group, private ones included, and reads one by slug.
32	Households of other groups are not among them.
33	
34	#### Group preferences: read by members, changed by group managers
35	
36	Every member reads the group's preferences: whether the group is private and whether announcements show.
37	Only a user who may manage the group changes them; others get 403.
38	A change replaces both, and one that is left out becomes on, so an omitted privacy setting makes the group private.
39	
40	#### Members see how much storage the group's recipes use
41	
42	GET /api/groups/storage gives the size of the stored files of all recipes of the group, of every household, against a total of 500 MB.
43	The total is only reported: the endpoint limits nothing.
44	
45	### A member's calls about their group
46	
47	Parameters, answers and limits of the self-service calls under /api/groups.
48	
49	#### Group calls need a sign-in
50	
51	The self-service and household calls under /api/groups answer 401 without a valid sign-in, taken from the Authorization header or the session cookie.
52	
53	#### The group is never named in the request
54	
55	Self-service calls always act on the signed-in user's own group; no parameter chooses another one, an administrator's requests included.
56	
57	#### The own group includes it
... [3075 more characters]
````
</details>

**15. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/public-access/shared-recipes-and-media.md"
}
````
<details><summary>result, 10092 chars</summary>

````
1	# Shared recipes and media
2	
3	## Rules
4	
5	### Recipe text in a link preview stays text
6	
7	Whatever a recipe contributes to the page that the server sends is escaped: it adds no element, script or attribute, and reads back unchanged.
8	
9	### Link previews load nothing from elsewhere
10	
11	A link preview added from now on takes its image from the installation's own address, the product's icon included when there is no picture.
12	Outside addresses break on home networks and tell a stranger who was sharing what.
13	
14	### A share link opens its recipe whatever the privacy settings
15	
16	Whoever holds a share link that has not expired reads that one recipe without signing in, also if the recipe is not public or its group is private.
17	
18	Why: A member makes the link on purpose for one recipe; the link itself is the permission, and it runs out.
19	
20	### A public recipe is shared by its own address
21	
22	If the group and the recipe's own household are not private and the recipe is public, Share passes its address to the device's share sheet, or copies it and says whether that worked.
23	No share link is made.
24	
25	Why: The check mirrors what the server requires to serve a recipe to someone without an account, so only then does the plain address work for anyone.
26	
27	### Shared recipes and link previews
28	
29	Share links that open one recipe without signing in, and the metadata that recipe pages carry for link previews.
30	
31	#### A share link returns its recipe until it expires
32	
33	GET /api/recipes/shared/{token} returns the recipe without signing in.
34	A token lasts 30 days unless it was made with another expiry.
35	An unknown token answers 404; so does an expired one, which is then deleted.
36	
37	#### A shared recipe can be downloaded as a ZIP
38	
39	GET /api/recipes/shared/{token}/zip returns, without signing in, a ZIP with the recipe as JSON and its original image if it has one.
40	
41	#### A recipe page carries preview and schema.org metadata
42	
43	A recipe page that the server fills carries Open Graph and Twitter tags with the recipe's title, description, image and address, and the recipe as schema.org JSON-LD with ISO 8601 durations.
44	A recipe without an image shows the product's icon.
45	
46	#### A recipe's address previews it only if it is public
47	
48	Without a signed-in member of the group, /g/{group}/r/{recipe} carries the recipe's metadata only if the recipe is publicly visible; otherwise the app page comes with statu
... [7592 more characters]
````
</details>

**16. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md"
}
````
<details><summary>result, 10443 chars</summary>

````
1	# Visitors in the web app
2	
3	## Rules
4	
5	### Last made is not offered as a sort to visitors
6	
7	For visitors the sort menus have no Last made entry.
8	A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.
9	
10	### Member pages send visitors to sign in and back
11	
12	Opening a page that needs an account while signed out leads to the login page, which after signing in returns to the address that was asked for.
13	
14	### Viewing choices are remembered in the browser
15	
16	Sort order, the compact card view and the last recipe search are stored in the browser, not in the account, so they also apply to visitors and do not follow a user to another device.
17	
18	### Organizing pages of a group are for its members
19	
20	The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.
21	
22	### More recipes load on scrolling
23	
24	Recipe lists first load up to 64 recipes and then 32 more each time the end is reached.
25	Coming back to a list restores the scroll position.
26	
27	### Recipes without a total time sort last
28	
29	When sorted by total time, recipes that have none come at the end in either direction.
30	
31	### Random opens one of the listed recipes
32	
33	The Random button above a recipe list opens one recipe picked from those matching the current search and filters.
34	It is disabled while the list is empty.
35	
36	### An unexplorable group leads to the login page
37	
38	If the public recipe list answers 404, as for a private or unknown group, the web app goes to the login page instead of showing an empty list.
39	
40	### Visitors filter with the group's public lists
41	
42	The choices in a visitor's filters for categories, tags, tools, foods, labels and households come from the public lists, so private households are not among them.
43	
44	### What a visitor cannot use is left out
45	
46	Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled.
47	The star rating is the exception: it stays visible but cannot be changed.
48	
49	Why: A recipe card's menu would hold no items for someone who is not signed in, so it is hidden.
50	
51	### The web app shows visitors no members
52	
53	Visitors get no recipe owner on a recipe page and no filters by owner or by who favorited a r
... [7943 more characters]
````
</details>

**17. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/stories.json <<'EOF'
{
  "cooking/households/members-and-invitations.md": [
    "As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.",
    "As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.",
    "As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.",
    "As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.",
    "As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.",
    "As an administrator I want to invite somebody straight into the right family's household, so that they don't land in a stranger's kitchen and have to be moved."
  ],
  "cooking/households/preferences-and-profile.md": [
    "As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.",
    "As a cook who has perfected our family recipes I want other households to leave them as they are, so that the dish still comes out the way we make it.",
    "As a shift worker whose week begins midweek I want the planner to start on our own first day, so that one of our weeks isn't split in two.",
    "As somebody who adds many recipes I want new ones to start out the way our household likes them, so that I don't have to adjust each one by hand.",
    "As a teenager I want to see when our household last made a dish, whatever other households did with it, so that I can suggest something we haven't had in a while.",
    "As a flatmate I want my profile to offer only the things I am allowed to do, so that I don't keep running into doors that are closed to me."
  ],
  "cooking/households/webhooks-notifiers-actions.md": [
    "As somebody who connects our home automation I want to be handed the day's planned meals at a time I choose, so that the house can remind us what to get ready.",
    "As a cook who shops for the household I want a message on my phone when the others change our plans or lists, so that I don't set off with yesterday's idea of dinner.",
    "As a parent I want to try out a new connection before relying on it, so that I can set it right before a reminder matters.",
    "As a home baker I want to send a recipe at the size I am making it to another tool we use, so that I don't have to copy it across by hand.",
    "As an administrator I want to limit where the server may send things on a household's behalf, so that nobody can use it to poke around our home network.",
    "A
... [6165 more characters]
````
<details><summary>result, 449 chars</summary>

````
cooking/households/members-and-invitations.md 6
cooking/households/preferences-and-profile.md 6
cooking/households/webhooks-notifiers-actions.md 6
cooking/households/general.md 2
cooking/public-access/exploring-public-groups.md 6
cooking/public-access/group-settings.md 6
cooking/public-access/shared-recipes-and-media.md 6
cooking/public-access/visitors-in-the-web-app.md 6
cooking/public-access/general.md 2
cooking/general.md 2
general.md 2
50 50
````
</details>

I wrote 50 stories to `/work/handoff/stories.json` and changed no file in the repo. That file is outside the project folder, so you may not be able to open it from the app.

| File (below `docs/spec/product/`) | Stories |
|---|---|
| `cooking/households/members-and-invitations.md` | 6 |
| `cooking/households/preferences-and-profile.md` | 6 |
| `cooking/households/webhooks-notifiers-actions.md` | 6 |
| `cooking/households/general.md` | 2 |
| `cooking/public-access/exploring-public-groups.md` | 6 |
| `cooking/public-access/group-settings.md` | 6 |
| `cooking/public-access/shared-recipes-and-media.md` | 6 |
| `cooking/public-access/visitors-in-the-web-app.md` | 6 |
| `cooking/public-access/general.md` | 2 |
| `cooking/general.md` | 2 |
| `general.md` | 2 |

- **The `general.md` count:** I read "two more than it has" as two new stories beside the one each already has, so each would end up with three. If you meant each to get its current number plus two as new ones (three new), I need one more for each of the four.
- **Matching the rules:** I wrote each story so the rules in its file, as I read them, serve it. The script check only confirmed the counts and that no two stories are word-for-word the same; whether two say much the same is my own judgement.
