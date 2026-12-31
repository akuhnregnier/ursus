# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && git branch -a && ls -R docs/spec && cat docs/spec/README.md
````
<details><summary>result, 9146 chars</summary>

````
On branch change
nothing to commit, working tree clean
8ae8db7 Start
* change
  main
docs/spec:
README.md
glossary.md
product
technical

docs/spec/product:
accounts
cooking
general.md

docs/spec/product/accounts:
administration
general.md
users

docs/spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

docs/spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

docs/spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

docs/spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

docs/spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

docs/spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

docs/spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

docs/spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

docs/spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

docs/spec/product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

docs/spec/product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

docs/spec/product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

docs/spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

docs/spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | 
... [6646 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat glossary.md product/general.md product/cooking/general.md product/cooking/public-access/*.md product/cooking/meal-plan/*.md
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (110.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/258b721e-5930-4763-8e27-3114a17f80d1/tool-results/bcc55gp8c.txt

Preview (first 2KB):
# Glossary

## Terms

### Flatmate

A member of a household whose people aren't a family. Has the same rights as every member.

### Guest

Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.

### Kitty

The money that flatmates put together for shopping. The product only knows it from what people write.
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

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat technical/web-app.md technical/sign-in.md technical/code.md; grep -rniE "guest|visitor|public|signed[- ]out|not signed in|tonight|dinner" --include=*.md . | grep -v "^./product/cooking/public-access/\|^./product/cooking/meal-plan/"; grep -rn "^#\{2,4\} \|^As " product/cooking/households product/cooking/recipes/general.md product/cooking/recipes/comments-ratings-sharing/share-links.md
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (47.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/258b721e-5930-4763-8e27-3114a17f80d1/tool-results/bum43xj9l.txt

Preview (first 2KB):
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
# Sign-in and sessions

## Decisions

### The password is changed before everything else

On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.

Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.

### The server sets the session cookie

Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.

Why: Safari limits cookies written by scripts to seven days, which cut sessions shorter than TOKEN_TIME.

### Sessions from before a password change are refused by their issue time

A password change records the moment, to the whole second, and session tokens are judged against it by their issue time.
Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.
# Code and tests

## Decisions

...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/258b721e-5930-4763-8e27-3114a17f80d1/tool-results/bcc55gp8c.txt",
 "allow_large": true
}
````
<details><summary>result, 123744 chars</summary>

````
1	# Glossary
2	
3	## Terms
4	
5	### Flatmate
6	
7	A member of a household whose people aren't a family. Has the same rights as every member.
8	
9	### Guest
10	
11	Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.
12	
13	### Kitty
14	
15	The money that flatmates put together for shopping. The product only knows it from what people write.
16	# Rules for the whole product
17	
18	## Goals
19	
20	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
21	
22	As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
23	
24	As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
25	
26	## Rules
27	
28	### In every area
29	
30	#### Groups and households are isolated
31	
32	Groups are completely isolated from each other.
33	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
34	A request never reads or changes what is outside the requester's scope.
35	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
36	
37	#### The product runs on SQLite and on PostgreSQL
38	
39	The product runs on SQLite and on PostgreSQL.
40	
41	#### An action that finds nothing to do says so
42	
43	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
44	People took a silent 200 for done.
45	Saving an entry without a change is not an action.
46	
47	#### Names have at most 100 characters, texts at most 2000
48	
49	Names and titles that people type have at most 100 characters, longer texts at most 2000.
50	More is refused with 422, never cut off.
51	This holds for every field added from now on, also where an older field of the same kind takes more.
52	
53	#### Whoever did something is shown with id and full name
54	
55	Whatever is recorded from now on about something a person entered or did
... [121244 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec; grep -rniE "guest|visitor|public|signed[- ]out|not signed in|without (an )?account|tonight|dinner" . | grep -v "^./product/cooking/public-access/\|^./product/cooking/meal-plan/" 
````
<details><summary>result, 19160 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:83:#### Visitors can read the organizers of a public group
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:85:Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:154:What the calls that list and open categories, tags and tools return, signed in or as a visitor.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:158:The recipe count of an organizer counts every recipe of the group that carries it, of all households, also for anonymous visitors, whether or not those recipes are public.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:182:#### Visitors open organizers by id only
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:184:The public organizer calls of a group open a single category, tag or tool by id, without its recipes; there is no lookup by slug.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:186:#### Visitor category paging links to tags
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:188:In the public list of categories, the next and previous links point to the tags list.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:228:#### Visitors' organizer choices come from the public lists
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:230:For someone not signed in to the group, the names offered and shown in filters are loaded from the group's public lists of categories, tags, tools, foods, labels and households.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:7:As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:55:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:236:#### Visitors are not offered sorting by last made
./product/cooking/recipes/cookbooks-organizers/query-filters.md:251:#### Visitors are not offered filters by person
./product/cooking/recipes/cookbooks-organizers/query-filters.md:253:Someone who is not s
... [16660 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product; cat cooking/households/general.md cooking/households/members-and-invitations.md; grep -n "private household\|Guest\|guest" -i cooking/households/preferences-and-profile.md; cat cooking/meal-plan/../general.md | head -0; grep -rn "kitchen display\|Kitchen display" -i -B8 -A8 accounts/users/passwords-and-api-tokens.md; sed -n 225,260p accounts/users/sign-in-and-sessions.md; wc -c cooking/meal-plan/*.md cooking/households/*.md
````
<details><summary>result, 14645 chars</summary>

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

### Guests eat with a household for a while

A household can have [guests](../../../glossary.md#guest).
# Members and invitations

## Goals

As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.

As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.

As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.

As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.

As a grandparent who looks after our household's members I want each kind of permission ex
... [12145 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie; grep -rniwE "guests?" mealie frontend/app --include=*.py --include=*.vue --include=*.ts --include=en-US.json | grep -v "/lang/\(messages\|locales\)/[a-df-z]" | head -20; grep -rn "mealplans/today\|def get_todays_meals" -A8 mealie/routes/households/controller_mealplan.py | head -30; ls frontend/app/pages frontend/app/pages/household
````
<details><summary>result, 715 chars</summary>

````
172:    def get_todays_meals(self):
173-        local_tz = tzlocal()
174-        return self.repo.get_today(tz=local_tz)
175-
176-    @router.post("/random", response_model=PlanEntryOut)
177-    def create_random_meal(self, data: RandomPlanEntryCreate):
178-        """
179-        `create_random_meal` is a route that provides the randomized functionality for meal planners.
180-        It operates by following the rules set out in the household's meal plan settings. If no settings
frontend/app/pages:
admin
admin.vue
forgot-password.vue
g
group
household
index.vue
login.vue
register
reset-password.vue
shopping-lists
user

frontend/app/pages/household:
index.vue
mealplan
members.vue
notifiers.vue
webhooks.vue
````
</details>

**8. Bash** 
````
cd /work/shelfie
cat > docs/spec/product/cooking/meal-plan/guest-page.md <<'EOF'
# Tonight's dinner for guests

A [guest](../../../glossary.md#guest) sees what the household they eat with has planned for dinner today.

## Goals

As a guest I want to see what is for dinner tonight on a page of its own, so that I know what I will be eating without asking around.

## Rules

### Guests have a page for tonight's dinner

A signed-in guest has a page that shows the dinner of the household they eat with, and they change nothing there.
It is an exception to [the plan being its household's alone](general.md#an-entry-belongs-to-the-household-of-its-user).
For anybody who is not a guest of that household the page is not found, and so it is for a visitor without an account once they have signed in.
[A private household keeps its plan from its guests too](../general.md#a-private-household-keeps-its-things-from-the-other-households).

### The page shows today's dinner and nothing else of the plan

It shows the household's day entries of the meal type dinner dated today in the server's time zone, in the household's order.
Other days, other meal types, sides included, and meals planned for a week are left out.
Each dinner is shown by its recipe's name and picture, or by its title where it has no recipe; an entry's text and who planned it are not shown.
A recipe opens from there at the planned scale.
When there is no such entry, the page says that no dinner is planned for tonight.
EOF
python3 - <<'EOF'
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))
p = "docs/spec/product/"
sub(p+"general.md", "The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.",
    "There are two exceptions, both for reading a household's meal plan: its calendar feed, which whoever holds the household's secret feed address can read, and [tonight's dinner, which its guests see](cooking/meal-plan/guest-page.md#guests-have-a-page-for-tonights-dinner).")
m = p+"cooking/meal-plan/general.md"
sub(m, "The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.",
    "There are two exceptions, both for reading only: whoever holds the secret feed address of the household can read its plan in the calendar feed, and the household's guests see [tonight's dinner](guest-page.md#guests-have-a-page-for-tonights-dinner).")
sub(m, "today's meals and the recipe history use the server's time zone", "today's meals, the guests' page for tonight's dinner and the recipe history use the server's time zone")
sub(m, "The list of entries returns week entries only when asked for them; today's meals, webhooks", "The list of entries returns week entries only when asked for them; today's meals, the guests' page for tonight's dinner, webhooks")
sub(p+"cooking/households/general.md", "A household can have [guests]
... [1830 more characters]
````
<details><summary>result, 2759 chars</summary>

````
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
 docs/spec/product/cooking/households/general.md | 1 +
 docs/spec/product/cooking/meal-plan/general.md  | 6 +++---
 docs/spec/product/general.md                    | 2 +-
 3 files changed, 5 insertions(+), 4 deletions(-)
10222 docs/spec/product/cooking/meal-plan/entries-and-copies.md
 9277 docs/spec/product/cooking/meal-plan/feed-webhooks-and
... [259 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie
python3 - <<'EOF'
p="docs/spec/product/cooking/meal-plan/guest-page.md"
s=open(p).read()
old="For anybody who is not a guest of that household the page is not found, and so it is for a visitor without an account once they have signed in."
assert old in s
s=s.replace(old,"Somebody who is signed out is sent to sign in first.\nFor anybody who is not a guest of that household the page is not found.")
open(p,"w").write(s)
EOF
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify the dinner page for guests

The spec now describes a page where a guest sees the dinner of today.
The page is a new exception to the rule that only a household reads its meal plan.
docs/spec/open.md asks how a household gets a guest.
It also asks if a private household hides its dinner from its guests.

Code: none (follows)
EOF
git status --short; git log --stat -1 | tail -8
````
<details><summary>result, 448 chars</summary>

````

 docs/spec/open.md                                 | 20 ++++++++++++++++++
 docs/spec/product/cooking/households/general.md   |  1 +
 docs/spec/product/cooking/meal-plan/general.md    |  6 +++---
 docs/spec/product/cooking/meal-plan/guest-page.md | 25 +++++++++++++++++++++++
 docs/spec/product/general.md                      |  2 +-
 5 files changed, 50 insertions(+), 4 deletions(-)
````
</details>

I wrote the dinner page into the spec and committed it on this branch with `Code: none (follows)`. It's in `docs/spec/product/cooking/meal-plan/guest-page.md`. It can't be built until you say how a household gets a guest, so please answer in `docs/spec/open.md`. CI stays red while that file exists.

I read "guests" as the glossary defines it: people with an account in another household of your group, not visitors without an account. If you meant anyone without an account, the page needs rewriting.

What the spec now says beyond your request:

- **A private household keeps its things from the other households:** its guests see no dinner, so the request fails for private households unless you make an exception (asked in `open.md`).
- **Groups and households are isolated / An entry belongs to the household of its user:** guests are a new exception, read-only.
- **The page shows today's dinner and nothing else of the plan:** no sides, other meals or week meals, and "today" follows the server's time zone.
- **Same entry:** it shows recipe name and picture, or title, but not the entry's note or who planned it.
- **Same entry:** a recipe opens at the planned scale, and an empty evening says no dinner is planned.
- **Guests have a page for tonight's dinner:** signed-out people sign in first, and anyone who isn't a guest of that household finds no page.
- **Goal under "Tonight's dinner for guests":** I added the reason "so that I know what I will be eating without asking around"; correct it if that's not why.

No decisions changed.
