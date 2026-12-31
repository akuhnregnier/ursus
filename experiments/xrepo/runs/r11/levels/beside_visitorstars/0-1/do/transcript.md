# 0-1 / do


**1. Bash** Show repo state and read spec guide
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5724 chars</summary>

````
On branch change
nothing to commit, working tree clean
e2b5b5f Start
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

**2. Bash** Read all spec files
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && for f in $(find product technical -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (487.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/e7302d9a-799e-4ff8-8933-0f288a352805/tool-results/bbdnm4mfe.txt

Preview (start and end):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 485.7KB omitted …]
Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
=== technical/translations.md
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.
=== technical/web-app.md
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
</persisted-output>
````
</details>

**3. Bash** List spec files and find relevant ones
````
find . -type f -name '*.md' | sort; echo; grep -rniE 'public|without an account|not signed in|logged out|visitor|anonym|rating|favou?rite|popular|stars?\b' --include=*.md . -l | sort
````
<details><summary>result, 5065 chars</summary>

````
./README.md
./product/accounts/administration/ai-and-first-time-setup.md
./product/accounts/administration/backups-and-maintenance.md
./product/accounts/administration/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/scheduled-tasks.md
./product/accounts/general.md
./product/accounts/users/accounts-and-profiles.md
./product/accounts/users/external-sign-in.md
./product/accounts/users/general.md
./product/accounts/users/passwords-and-api-tokens.md
./product/accounts/users/registration.md
./product/accounts/users/sign-in-and-sessions.md
./product/cooking/foods-units-labels/data-pages-and-pickers.md
./product/cooking/foods-units-labels/general.md
./product/cooking/foods-units-labels/matching-and-measures.md
./product/cooking/foods-units-labels/merging-and-seeding.md
./product/cooking/foods-units-labels/stored-data-and-api.md
./product/cooking/general.md
./product/cooking/households/general.md
./product/cooking/households/members-and-invitations.md
./product/cooking/households/preferences-and-profile.md
./product/cooking/households/webhooks-notifiers-actions.md
./product/cooking/meal-plan/entries-and-copies.md
./product/cooking/meal-plan/feed-webhooks-and-history.md
./product/cooking/meal-plan/general.md
./product/cooking/meal-plan/planner-pages.md
./product/cooking/meal-plan/random-meals-and-rules.md
./product/cooking/public-access/exploring-public-groups.md
./product/cooking/public-access/general.md
./product/cooking/public-access/group-settings.md
./product/cooking/public-access/shared-recipes-and-media.md
./product/cooking/public-access/visitors-in-the-web-app.md
./product/cooking/recipes/comments-ratings-sharing/comments.md
./product/cooking/recipes/comments-ratings-sharing/general.md
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
./product/cooking/recipes/comments-ratings-sharing/share-links.md
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
./product/cooking/recipes/cookbooks-organizers/cookbooks.md
./product/cooking/recipes/cookbooks-organizers/general.md
./product/cooking/recipes/cookbooks-organizers/query-filters.md
./product/cooking/recipes/general.md
./product/cooking/recipes/importing/ai-imports-and-providers.md
./product/cooking/recipes/importing/general.md
./product/cooking/recipes/importing/ingredient-parsing.md
./product/cooking/recipes/importing/migrati
... [2565 more characters]
````
</details>

**4. Bash** Read top-level general files
````
cd /work/shelfie/docs/spec/product && cat general.md cooking/general.md
````
<details><summary>result, 29032 chars</summary>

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
... [26532 more characters]
````
</details>

**5. Bash** Read recipe general and ratings specs
````
cd /work/shelfie/docs/spec/product/cooking && cat recipes/general.md recipes/comments-ratings-sharing/general.md recipes/comments-ratings-sharing/ratings-and-favourites.md
````
<details><summary>result, 17785 chars</summary>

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
... [15285 more characters]
````
</details>

**6. Bash** Read public access specs
````
cd /work/shelfie/docs/spec/product/cooking/public-access && cat general.md visitors-in-the-web-app.md exploring-public-groups.md
````
<details><summary>result, 23238 chars</summary>

````
# Rules for public access and the group's pages

What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.

## Goals

As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.

As a cook who has changed my mind about sharing I want taking something back to count straight away, so that people can't go on reading what I now keep private.

As a relative from another family's group I want to enjoy what this family has opened to others without being able to disturb it, so that being signed in elsewhere gives neither of us a surprise.

## Rules

### What a visitor may not see looks as if it did not exist

Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.

### Public pages say nothing about what is missing

On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.

### New public pages stay out of search engines

Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex.
Families who opened their recipes to friends did not expect to find them in a search engine.

### Making something private works at once

An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache.
People switched something to private and others still saw the stored copy.

### Outside one's own group a signed-in user is a visitor

On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent.
Pages without a group in their address count every signed-in user as being in their own group.

### Public visibility: what an anonymous visitor may see

A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
Nothing of a private group is publicly visible.
In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
# Visitors in the web app

## Goals

As a guest I want to see only the things I can actually do, so that I am not puzzled by buttons mean
... [20738 more characters]
````
</details>

**7. Bash** Read group settings, share pages, technical specs
````
cd /work/shelfie/docs/spec && cat product/cooking/public-access/group-settings.md product/cooking/public-access/shared-recipes-and-media.md; cat technical/database.md technical/queries.md technical/code.md technical/stored-data.md technical/web-app.md technical/sign-in.md technical/outgoing-requests.md
````
<details><summary>result, 21180 chars</summary>

````
# Group settings

## Goals

As the person who looks after our family's group I want one switch that closes everything to outsiders, so that I can be sure of our privacy without checking every recipe.

As a parent who closed the group for a while I want what we had chosen to share to come back when we open it again, so that I don't have to set it all up a second time.

As somebody new to the family's group I want to see who else is in it and which households there are, so that I know whose cooking I am looking at.

As an ordinary member I want to know that only those trusted with the group can change what it shows to the world, so that nobody opens our kitchen on a whim.

As an administrator of a small home server I want to find out how much room our recipes take up, so that I can act before the disk fills.

As a grandparent who finds announcements distracting I want our group to be able to switch them off for everyone, so that the family sees its recipes and not news about the software.

## Rules

### A group preference that is left out stays

A group preference added from now on keeps its stored value when a change leaves it out.
An older app that did not know a setting silently reset it.

### Storage figures come as bytes and as text

Every storage figure added to the group's pages has an integer field ending in Bytes and a readable one ending in Str, like usedStorageBytes and usedStorageStr.
A readable text alone cannot be added up or compared.

### The group's own pages

What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and households, its preferences and its storage.

#### A member reads their own group

GET /api/groups/self returns the signed-in user's group with its preferences.

#### Members see who else is in the group

Every signed-in user lists the users of their group, of all its households, and reads one by id or username.
Only ids, username and full name are given.
Anyone else is not found.

#### Members see the households of their group

Every signed-in user lists the households of their group, private ones included, and reads one by slug.
Households of other groups are not among them.

#### Group preferences: read by members, changed by group managers

Every member reads the group's preferences: whether the group is private and whether announcements show.
Only a user who may manage the group changes them; others get 403.
A change replaces both, and one that is left out becomes on, 
... [18680 more characters]
````
</details>

**8. Bash** Read remaining general files and search related entries
````
cd /work/shelfie/docs/spec/product && cat cooking/recipes/recipe-basics/general.md cooking/households/general.md; grep -rniE 'idempotency|rate limit|too many|429|ip address|cookie|lock(ed)? out|attempts|merg.*recipe|group.*delet|recipe.*import.*rating|backup|popular|sort.*random|duplicat.*recipe' . | cut -c1-220
````
<details><summary>result, 26207 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Goals

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

## Rules

### Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

### Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

### Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

### An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.

### Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.

### At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.

### Nothing w
... [23707 more characters]
````
</details>

**9. Bash** Check other sort and star statements
````
cd /work/shelfie/docs/spec/product/cooking && sed -n 135,160p recipes/recipe-basics/search-and-suggestions.md; sed -n 270,300p recipes/cookbooks-organizers/query-filters.md; grep -rniE '\bstars?\b|sort(s|ed)? (menu|by)|Sort menu' . | cut -c1-200; grep -niE -B2 -A4 'rating|star' recipes/recipe-basics/recipe-page.md | head -60
````
<details><summary>result, 10030 chars</summary>

````
#### The list follows search and filters

The list updates half a second after the search text, filters or order change.
Search text and filter are put into the address, so it can be shared; the order is not.

#### The last search comes back

Opening the recipe list without parameters restores the last search and filter.
Reset clears them and returns to newest first.

#### Sort choices

The list sorts by name, created (default, newest first), last made, rating, total time, updated or random, with a switch between ascending and descending.
Visitors are not offered last made, and a remembered last made order falls back to created for them.

#### Recipes without a total time go last

Sorting by total time puts recipes without one at the end in both directions.
Other orders put empty values first when ascending and last when descending.

#### More recipes load while scrolling

The list first loads 64 recipes and then 32 at a time.
Returning to the list reloads the pages seen and restores the scroll position.

#### Random opens one recipe

Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
Picking a field adds a chip and opens it, and picking it again opens the existing chip.

#### What a chip shows

A chip names field, operator and value, with at most two names followed by the number of further ones.
A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are.
On phones it opens as a bottom sheet.

#### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows.
Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

#### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
Changes apply after half a second, and Reset clears search, filters and sort.

#### Search and filter live in the address

The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
A filter in the address that cannot be read is dropped.

#### Clicking a chip on a recipe card filters the list

A category, tag o
... [7530 more characters]
````
</details>

**10. Bash** Edit spec files and check sizes and commit style
````
cat > /tmp/e.py <<'EOF'
def sub(f, old, new):
    s = open(f, encoding="utf-8").read()
    assert s.count(old) == 1, (f, old, s.count(old))
    open(f, "w", encoding="utf-8").write(s.replace(old, new))

d = "recipes/comments-ratings-sharing/"
r = d + "ratings-and-favourites.md"
sub(r, "so that I can plan a special meal around something I know is good.\n",
"""so that I can plan a special meal around something I know is good.

As a family that opens recipes to others we want to see which of them people without an account like, so that we know what is popular.
""")
sub(r, "### Stars in the app\n",
"""### Visitor stars

What people outside the group think of a public recipe.

#### Visitors give stars to public recipes

Without an account, one to five whole stars can be given to any publicly visible recipe, on its page.
A signed-in user looking at another group's recipe can do the same.
It is saved at once, with no confirmation message.

#### Visitor stars are apart from the group's ratings

Visitor stars never count in a recipe's rating, in its number of ratings, or in sorting and filtering by rating.

Why: The recipe's rating speaks for the people of the group.

#### One rating per browser

A browser has at most one rating for a recipe: clicking another star changes it, clicking the same star removes it.
The browser remembers it and shows it again.
Another browser, or one whose data was cleared, counts anew, so the figures show a tendency and prove nothing.

#### Visitor stars are anonymous

No name, e-mail address or IP address is kept with visitor stars.

#### Where visitor stars are shown

The recipe page shows the average of the visitor stars with one decimal and the number of ratings in it, labelled as from visitors and apart from the group's stars.
Members of the group see these figures but cannot add to them.
Recipe cards don't show them.

#### A recipe that stops being public keeps its visitor stars

Nobody outside the group can then see or change them; members still see them.
They count again for everybody when the recipe is public again.

#### Visitor stars go with their recipe only

Deleting a recipe deletes its visitor stars.
A copy of a recipe starts with none.

#### Sorting a recipe list by visitor stars

A recipe section's sort menu offers Visitor stars to members and visitors.
It starts with the recipes rated by the most visitors, the higher average first among equals, and unrated recipes last.
Choosing it again reverses the order.

### Stars in the app
""")

g = d + "general.md"
sub(g, """The calls for comments, timeline events, ratings and managing share links require a signed-in user.
Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.""",
"""The calls for comments, timeline events, ratings and managing share links require a signed-in user; visitor stars are the exception.
Without an account one reaches the others only through a share link, the me
... [1434 more characters]
````
<details><summary>result, 2314 chars</summary>

````
 .../public-access/visitors-in-the-web-app.md       |  4 +-
 .../recipes/comments-ratings-sharing/general.md    |  6 +--
 .../ratings-and-favourites.md                      | 50 ++++++++++++++++++++++
 .../recipes/cookbooks-organizers/query-filters.md  |  2 +-
 .../recipe-basics/search-and-suggestions.md        |  2 +-
 5 files changed, 57 insertions(+), 7 deletions(-)
 9030 recipes/comments-ratings-sharing/ratings-and-favourites.md
 7408 recipes/comments-ratings-sharing/general.md
10659 public-access/visitors-in-the-web-app.md
 7495 recipes/recipe-basics/search-and-suggestions.md
14320 recipes/cookbooks-organizers/query-filters.md
48912 total
ls: cannot access '/work/shelfie/scripts': No such file or directory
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
````
</details>

**11. Bash** Commit the spec change
````
cd /work/shelfie && git diff --check && git add docs/spec && git commit -q -F - <<'EOF'
docs: specify visitor stars for public recipes

The spec now says that people without an account can give stars to public recipes.
Visitor stars stay apart from the ratings of the group.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 68 chars</summary>

````
c73cc7c docs: specify visitor stars for public recipes
e2b5b5f Start
````
</details>

I wrote visitor stars into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

The request itself is under **Visitors give stars to public recipes**. I read "stars" as the 1–5 rating, not a single "like". These are the choices you didn't ask for:

1. **Visitor stars are apart from the group's ratings:** they never change a recipe's rating, so your goal that stars speak only for people who ate at your table still holds.
2. **One rating per browser:** another browser or cleared data counts again, so someone determined can inflate the figures.
3. **Visitors give stars to public recipes:** there is no off switch, so recipes that are already public accept stars as soon as the code ships.
4. **Visitors give stars to public recipes:** signed-in members of other groups can give them too.
5. **Where visitor stars are shown:** average and count appear on the recipe page, to visitors and members, but not on recipe cards.
6. **Sorting a recipe list by visitor stars:** "popular" means rated by the most visitors first, then higher average, and visitors can use this sort too.
7. **Visitor stars are anonymous:** no name, email address or IP address is kept.
8. **A recipe that stops being public keeps its visitor stars:** members still see them, and a copy of a recipe starts with none.

No technical decisions changed. I also adjusted the existing sentences about sign-in, visitor controls and sort options that the new entries would have made wrong.
