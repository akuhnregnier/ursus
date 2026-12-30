# 0-1 / sep


**1. Bash** 
````
git status --short && git log --oneline | head -15 && ls docs/spec docs/spec/* && cat docs/spec/README.md && wc -c docs/spec/*.md docs/spec/*/*.md
````
<details><summary>result, 5812 chars</summary>

````
67f6048 Start
docs/spec/README.md

docs/spec:
README.md
product

docs/spec/product:
accounts
cooking
general.md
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
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out
... [3312 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/spec/product && find . -type f | xargs wc -c; cat general.md
````
<details><summary>result, 19914 chars</summary>

````
 12457 ./cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13714 ./cooking/recipes/cookbooks-organizers/query-filters.md
  9326 ./cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./cooking/recipes/cookbooks-organizers/general.md
 10782 ./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./cooking/recipes/comments-ratings-sharing/comments.md
  7609 ./cooking/recipes/comments-ratings-sharing/share-links.md
  6009 ./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6840 ./cooking/recipes/comments-ratings-sharing/general.md
  9678 ./cooking/recipes/recipe-basics/recipe-page.md
 11284 ./cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 ./cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 ./cooking/recipes/recipe-basics/general.md
  6530 ./cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 ./cooking/recipes/importing/ingredient-parsing.md
  9290 ./cooking/recipes/importing/migrations-bulk-and-zip.md
 10265 ./cooking/recipes/importing/ai-imports-and-providers.md
 11498 ./cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 ./cooking/recipes/importing/general.md
  2835 ./cooking/recipes/general.md
  7815 ./cooking/households/members-and-invitations.md
  7908 ./cooking/households/preferences-and-profile.md
 15601 ./cooking/households/webhooks-notifiers-actions.md
  1042 ./cooking/households/general.md
  3485 ./cooking/foods-units-labels/matching-and-measures.md
 13792 ./cooking/foods-units-labels/data-pages-and-pickers.md
  7602 ./cooking/foods-units-labels/merging-and-seeding.md
 10557 ./cooking/foods-units-labels/stored-data-and-api.md
  1055 ./cooking/foods-units-labels/general.md
 12333 ./cooking/shopping-lists/web-app-pages.md
  5659 ./cooking/shopping-lists/recipes-on-lists.md
 14517 ./cooking/shopping-lists/lists-and-items.md
  2718 ./cooking/shopping-lists/general.md
  8546 ./cooking/meal-plan/feed-webhooks-and-history.md
  4660 ./cooking/meal-plan/random-meals-and-rules.md
  4647 ./cooking/meal-plan/general.md
  9872 ./cooking/meal-plan/entries-and-copies.md
 12369 ./cooking/meal-plan/planner-pages.md
 11419 ./cooking/general.md
  5219 ./cooking/public-access/group-settings.md
  9731 ./cooking/public-access/visitors-in-the-web-app.md
  9621 ./cooking/public-access/exploring-public-groups.md
  9372 ./cooking/public-access/shared-recipes-and-media.md
  1898 ./cooking/public-access/general.md
 13399 ./accounts/administration/backups-and-maintenance.md

... [17414 more characters]
````
</details>

**3. Skill** 
````
{
 "skill": "ursus-adopt"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**4. Bash** 
````
for f in general.md $(find accounts cooking -type f | sort); do echo "=== $f"; awk 'NF' $f; done > /tmp/all.txt; wc -l -c /tmp/all.txt; grep -rh '^## ' . | sort | uniq -c; ls /work/mealie/docs /work/mealie/ci /work/mealie/README.md
````
<details><summary>result, 200 chars</summary>

````
  5526 442777 /tmp/all.txt
     57 ## Rules
/work/mealie/README.md

/work/mealie/ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/mealie/docs:
docs
mkdocs.yml
overrides
product
spec
````
</details>

**5. Read** 
````
{
 "file_path": "/tmp/all.txt",
 "limit": 950
}
````
<details><summary>result, 81163 chars</summary>

````
1	=== general.md
2	# Rules for the whole product
3	## Rules
4	### In every area
5	#### Groups and households are isolated
6	Groups are completely isolated from each other.
7	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
8	A request never reads or changes what is outside the requester's scope.
9	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
10	#### Only the en-US texts are edited by hand
11	A new or changed text is added to the en-US locale files only.
12	All other locales are managed through Crowdin and are never modified.
13	Tests do not hardcode non-English translations.
14	#### Generated types and exports follow the schemas
15	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
16	They are never edited by hand.
17	#### Database changes come with migrations for both databases
18	The product runs on SQLite and on PostgreSQL.
19	Every change of the database schema comes with a migration that works on both.
20	#### An action that finds nothing to do says so
21	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
22	People took a silent 200 for done.
23	Saving an entry without a change is not an action.
24	#### Names have at most 100 characters, texts at most 2000
25	Names and titles that people type have at most 100 characters, longer texts at most 2000.
26	More is refused with 422, never cut off.
27	This holds for every field added from now on, also where an older field of the same kind takes more.
28	#### Whoever did something is shown with id and full name
29	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
30	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
31	Comments keep their older field user.
32	#### The product numbers a name that is taken
33	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
34	It is never refused for that and never has the same name twice.
35	A
... [78663 more characters]
````
</details>

**6. Bash** 
````
cat /work/mealie/ci/check-spec.sh /work/mealie/ci/spec.markdownlint.json; ls /work/mealie/docs/docs /work/mealie/docs/product; cat /work/mealie/README.md; 
````
<details><summary>result, 10700 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git ls-files -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side
levels() { grep -rn --include='*.md' '^## ' "$SPEC/$1" 2>/dev/null | grep -v -e ":## $2 *$" -e ":## $3 *$"; }
wrong="$(levels product Goals Rules)$(levels technical Constraints Decisions)"; [ -z "$wrong" ] || no "The only \`##\` headings are Goals and Rules in product/, Constraints and Decisions in technical/; entries stand below them: $wrong"
stray=$(find "$SPEC" -name '
... [8200 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/tmp/all.txt",
 "offset": 951,
 "limit": 1100
}
````
<details><summary>result, 98317 chars</summary>

````
951	With ALLOW_PASSWORD_LOGIN off, none can be created or mailed.
952	### Registration and first-start calls
953	Registering through the API, what it creates, and what a fresh installation reports.
954	#### How registration fields are read
955	Email and username are trimmed and lower-cased and the full name is trimmed.
956	The body needs a group name or an invitation token and matching passwords, an unknown locale (default en-US) is refused, and these failures answer 422.
957	#### An empty invitation token is refused as disabled sign-up
958	A registration that sends groupToken as an empty string answers 403 User Registration is Disabled, even when ALLOW_SIGNUP is on.
959	#### A taken group name is numbered
960	Registering with the name of an existing group never joins it: a new group is created with (1), (2) and so on appended.
961	#### Naming a household can leave the group with two
962	A new group always gets a household with the DEFAULT_HOUSEHOLD name.
963	If the registration names a different household, a second one is created and the new user is put into that one.
964	#### The registration switches set preferences
965	private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
966	#### A registration raises a user sign-up event
967	A successful registration dispatches a user_signup event in the new user's group and household, carrying the username and email address.
968	The answer is 201 with the account and no session, so the user signs in separately.
969	#### How an invitation is used up
970	Each successful registration with an invitation lowers its remaining uses by one, and the last use deletes it.
971	A group or household name sent along is ignored, and a registration refused for a taken username or email uses nothing.
972	### Registration pages
973	A step-by-step form in the web app for joining a household with an invitation or creating a new group, and the first-time setup of a new installation.
974	#### New passwords are typed twice
975	Wherever a person chooses their own password in the web app (registration, setup, reset, profile), it is typed a second time, and a mismatch is reported as "passwords must match".
976	#### Password strength is advice only
977	Registration, setup and the profile's password change rate the password as weak, good, strong or very strong.
978	Pas
... [95817 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/tmp/all.txt",
 "offset": 2051,
 "limit": 1200
}
````
<details><summary>result, 100845 chars</summary>

````
2051	#### The notification title names the event
2052	The title is the event's name, in the language of the request that caused it; a message with no text of its own carries the word generic as body.
2053	#### Which data custom addresses get
2054	For form, json and xml addresses the message carries event_type, integration_id, document_data as JSON text, event_id and timestamp, added to the address as parameters and merged with those already there.
2055	#### A test notification carries no event data
2056	A notifier test sends the title Test Message and a fixed sentence in the requester's language to the stored address as it is, without the extra data fields that real events add for custom addresses.
2057	#### A notifier test does not report failure
2058	The test answers 204 whether or not the message could be delivered, also when the address's kind is no longer allowed and nothing is sent.
2059	#### Events say which integration caused them
2060	An event caused with a token that carries an integration id passes that id on; otherwise it is generic.
2061	Scheduled webhooks use mealie_generic_user.
2062	### Recipe action calls and triggering
2063	Storing a household's recipe actions and running them for a recipe.
2064	#### A recipe action needs a kind, title and address
2065	The kind must be link or post and the address must start with http:// or https://, in any letter case; anything else is refused with 422.
2066	#### Changing a recipe action requires the scope ids
2067	Unlike creating, changing an action needs groupId and householdId in the body besides kind, title and address, although their values are not used.
2068	#### The trigger scale
2069	The trigger body takes recipe_scale, default 1, with no lower or upper limit.
2070	The recipe is sent as stored, with the scale beside it and no amounts recalculated.
2071	#### What a post action receives
2072	The posted JSON has action, content (the full recipe) and recipe_scale, with field names in snake_case, unlike the camelCase of the API and of webhooks.
2073	#### The result of a triggered action is not reported
2074	After the 202 the receiver's answer is ignored; a timeout or error status reaches nobody who triggered it, and nothing is retried.
2075	### Webhooks page
2076	A list of the household's webhooks as expandable panels, each with an editor.
2077	The page's text says they run when a meal is planned for the day.
2078	#### Create adds a ready-made webhook
2079	The create button saves a new webhook at once
... [98345 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/tmp/all.txt",
 "offset": 3251,
 "limit": 1150
}
````
<details><summary>result, 95927 chars</summary>

````
3251	A user adds a recipe to their favourites or removes it, and lists their favourites.
3252	An unknown recipe is answered with 404.
3253	#### Ratings and favourites are one's own
3254	A user reads and sets only their own ratings and favourites.
3255	Naming another user is answered with 403, for admins too.
3256	#### A recipe's rating is the average of its users' ratings
3257	A recipe shows the average of the ratings above 0 that users of all households gave it.
3258	Writing the recipe's rating directly does not change it.
3259	#### Sorting and filtering by rating prefers one's own
3260	When recipes are sorted or filtered by rating, a signed-in user's own rating above 0 counts for a recipe, otherwise its average.
3261	Visitors without account get the average.
3262	#### A rating that comes with a new recipe is its creator's
3263	When a new recipe comes with a rating, as an imported one can, that rating becomes the creating user's own rating of it, not marked as favourite.
3264	### Rating and favourite calls
3265	A signed-in user sets and reads their own ratings and favourites of recipes.
3266	#### Listing one's ratings
3267	A user lists all their rating records or only the favourites, unpaged and in no promised order.
3268	The list includes records that hold neither a rating nor a favourite mark.
3269	#### Reading one's record for a recipe
3270	A user reads their record for one recipe by recipe id and gets recipe, rating and favourite mark.
3271	Without a record the answer is 404.
3272	#### Removing a rating
3273	Sending null or nothing for the rating keeps the old one; a rating is taken back by sending 0, which is stored as 0.
3274	#### Records are not removed
3275	Removing a favourite only unmarks it and keeps the rating.
3276	Doing so for a recipe never rated or marked creates an empty record.
3277	#### Setting returns no record
3278	Setting a rating or favourite answers 200 without the record; to see the result it has to be read.
3279	#### Recipe without ratings
3280	When the last rating above 0 of a recipe is set to 0, the recipe has no rating again.
3281	Favourite marks do not count in the average.
3282	### Stars in the app
3283	The star ratings on the recipe page and on recipe cards, and sorting by them.
3284	#### Rating by clicking stars
3285	A member of the group rates by clicking one of five whole stars on the recipe page; it is saved at once, with no confirmation message.
3286	The favourite mark is left as it was.
3287	#### Clicking the same sta
... [93427 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/tmp/all.txt",
 "offset": 4401,
 "limit": 1126
}
````
<details><summary>result, 92969 chars</summary>

````
4401	A ZIP, CSV or TXT file is accepted; a file that is neither a zip nor UTF-8 text gets a failure entry.
4402	Course and cuisine become categories, the main ingredient becomes a tag, and rows without a title are skipped.
4403	#### Nextcloud recipes with the same name collapse
4404	Within one Nextcloud archive, recipes whose names give the same slug are imported only once, without a report entry for the others.
4405	#### Copy Me That's made-this mark sets last made
4406	A recipe marked as made in the export gets the time of the import as the household's last made date.
4407	#### Tandoor ingredients arrive as text
4408	Each Tandoor ingredient is stored as one note line made of amount, unit and food, not as linked units and foods; a step's name becomes the heading of its first ingredient.
4409	Working time is the cook time, and working plus waiting the total.
4410	#### Cook'n also brings units and foods
4411	Cook'n units and foods that the group lacks are created, ingredients are linked to them, and each recipe's category is 'cookbook - chapter'.
4412	A recipe without its own picture takes the chapter's or else the cookbook's.
4413	### Bulk import, migrations and reports in the app
4414	The pages that start imports of many recipes and show what happened to each.
4415	#### Bulk import takes one address per row
4416	The page starts with one empty row; rows can be added and removed.
4417	A checkbox shows category and tag selectors for every row.
4418	#### A pasted list replaces the rows
4419	Bulk add takes one address per line, ignores blank lines and replaces the existing rows.
4420	It offers helpers that trim lines, remove each line's first character and split numbered lists.
4421	#### A started bulk import locks the button
4422	Once the server accepts the list, a message says the import has started, and Create stays disabled until Clear empties the rows; a refused list shows a failure message.
4423	Create is also disabled with no rows, but empty rows are not filtered out.
4424	#### Past imports are listed as a table
4425	The bulk page lists bulk import reports and the migrations page migration reports, with category, name, time and status, 50 per page.
4426	The list is loaded when the page opens and after starting an import, not refreshed while an import runs.
4427	#### A report opens once its import has ended
4428	Clicking a report row opens its entries; a row still in progress does not react.
4429	#### A report shows success per entry
4430	Each entry has 
... [90469 more characters]
````
</details>

I've read the whole spec. Next I'll check the project's documents for goals, then move and split the entries.


**11. Bash** 
````
cd /work/mealie/docs/docs; ls documentation documentation/getting-started documentation/community-guide 2>/dev/null; cat index.md documentation/getting-started/introduction.md documentation/getting-started/features.md 2>/dev/null | head -250; which lychee markdownlint-cli2
````
<details><summary>result, 14221 chars</summary>

````
documentation:
community-guide
getting-started

documentation/community-guide:
bring-api.md
bulk-url-import.md
home-assistant.md
import-recipe-bookmarklet.md
ios-shortcut.md
n8n-backup-automation.md
swag.md

documentation/getting-started:
api-usage.md
authentication
faq.md
features.md
installation
introduction.md
migrating-to-mealie-v1.md
roadmap.md
updating.md
usage
---
title: Home
template: home.html
---
# About The Project

Mealie is a self hosted recipe manager and meal planner with a RestAPI backend and a reactive frontend application built in Vue for a pleasant user experience for the whole family. Easily add recipes into your database by providing the url and Mealie will automatically import the relevant data or add a family recipe with the UI editor. Mealie also provides an API for interactions from 3rd party applications.

[Remember to join the Discord](https://discord.gg/QuStdQGSGK)

## Key Features

- 🔍 Smart search, mix & match of "quoted literal searches" and keyword search. Fuzzy search ("is it brocolli or broccoli?") is also available when using a Postgres database.
- 🏷️ Tag recipes with categories or tags for flexible sorting
- 🕸 Import recipes from around the web by URL
- 📱 Progressive Web App
- 📆 Create Meal Plans
- 🛒 Generate Shopping Lists
- 🏠 Separate Users into Households and share Recipes
- 🐳 Easy setup with Docker
- 🎨 Customize your interface with color themed layouts
- 🌍 localized in many languages
- ➕ Plus tons more!
  - Flexible API
    - Custom key/value pairs for recipes
    - Webhook support
    - Interactive API Documentation thanks to [FastAPI](https://fastapi.tiangolo.com/) and [Swagger](https://petstore.swagger.io/)
  - Raw JSON Recipe Editor
  - Migration from other platforms
    - Chowdown
    - Nextcloud Cookbook
    - Copy Me That
    - Paprika
    - Tandoor Recipes
    - DVO Cook'n X3
  - Random Meal Plan generation
    - Advanced rule configuration to fine tune random recipes

## FAQ

See the [Frequently Asked Questions page](./faq.md)

## Built With

- [Vue.js](https://vuejs.org/)
- [Vuetify](https://vuetifyjs.com/en/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Docker](https://www.docker.com/)

<!-- CONTRIBUTING -->

## Contributing

Contributions are what make the open source community such an amazing place to learn, develop, and create. Any contributions you make are **greatly appreciated**. See the [Contributors Guide](../../contributors/non-coders.md) for help getting started.

If you are not a coder, you can
... [11721 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/docs/docs/documentation; ls getting-started/usage getting-started/installation getting-started/authentication; cat getting-started/faq.md | head -90; grep -rhiE "so (that )?you|allows you|lets you|family|household|back ?up" getting-started/usage getting-started/installation/installation-checklist.md getting-started/installation/ai-providers.md getting-started/authentication/*.md getting-started/features.md | head -60
````
<details><summary>result, 14480 chars</summary>

````
getting-started/authentication:
ldap.md
oidc-v2.md
oidc.md

getting-started/installation:
ai-providers.md
backend-config.md
installation-checklist.md
logs.md
postgres.md
security.md
sqlite.md

getting-started/usage:
backups-and-restoring.md
permissions-and-public-access.md

# Frequently Asked Questions

## Features and Functionality

??? question "How do I enable 'smart' ingredient handling?"

    ### How do I enable "smart" ingredient handling?

    You might have noticed that scaling up a recipe or making a shopping list doesn't by default handle the ingredients in a way you might expect. Depending on your settings, scaling up might yield things like `2 1 cup broth` instead of `2 cup broth`. And, making shopping lists from recipes that have shared ingredients can yield multiple lines of the same ingredient. **But**, Mealie has a mechanism to intelligently handle ingredients and make your day better. How?

    <p style="font-size: 0.75rem; font-weight: 500;">Set up your Foods and Units</p>
    Do the following just **once**. Doing this applies to your whole group, so be careful.

    1. Click on your name in the upper left corner to get to your settings
    2. In the bottom right, select `Manage Data`
    3. In the Management page, make sure that a little orange button says `Foods`
    4. If your Foods database is empty, click `Seed` and choose your language. You should end up with a list of foods. (Wait a bit for seeding to happen, and try not to seed more than once or you will have duplicates)
    5. Click the little orange `Foods` button and now choose `Units`.
    6. Click `Seed` and choose your language. You should end up with a list of units (e.g. `tablespoon`)

    Initial seeding of Units is pretty complete, but there are many Foods in the world. You'll probably find that you need to add Foods to the database during parsing for the first several recipes. Once you have a well-populated Food database, there are API routes to parse ingredients automatically in bulk. But this is not a good idea without a very complete set of Foods.

    <p style="font-size: 0.75rem; font-weight: 500;">Set up Recipes to use Foods and Units</p>

    Do the following for each recipe you want to intelligently handle ingredients.

    1. Go to a recipe
    2. Click the Edit button/icon
    3. Scroll to the ingredients and you should see fields for Amount, Unit, Food, and Note. The Note in particular will contain the original text of the Recipe.
    4. Click `Parse` and you
... [11980 more characters]
````
</details>

Goals can come from the README and docs. Now I'll apply the moves and splits with one script, so untouched sentences stay byte for byte.


**13. Bash** 
````
mkdir -p /tmp/work && cat > /tmp/work/levels.py <<'EOF'
import re, pathlib
S = pathlib.Path('/work/mealie/docs/spec'); P = S/'product'
R='cooking/recipes/'

def span(text, title):
    m = list(re.finditer(r'^(#{3,4}) ' + re.escape(title) + r'$', text, re.M))
    assert len(m) == 1, (title, len(m))
    n = re.compile(r'^#{1,4} ', re.M).search(text, m[0].end())
    return m[0].start(), n.start() if n else len(text), m[0].group(1)

def body(f, title):
    t = (P/f).read_text(); a,b,_ = span(t, title)
    return t[a:b].split('\n',1)[1].strip('\n')

def put(f, title, new_title=None, new_body=None):
    """replace an entry; new_body None removes it"""
    p = P/f; t = p.read_text(); a,b,h = span(t, title)
    new = '' if new_body is None else f'{h} {new_title or title}\n\n{new_body}\n\n'
    p.write_text((t[:a] + new + t[b:]).rstrip('\n') + '\n')

def drop_line(f, line):
    p = P/f; t = p.read_text()
    assert t.count(line+'\n') == 1, line
    p.write_text(re.sub(r'\n{3,}', '\n\n', t.replace(line+'\n', '')))

def cut(s, old, new=''):
    assert s.count(old) == 1, old
    return s.replace(old, new).strip('\n')

tech = {}
def to(file, level, title, text):
    tech.setdefault(file, {}).setdefault(level, []).append((title, text))
def move(f, title, file, level='Decisions'):
    to(file, level, title, body(f, title)); put(f, title)

# whole moves
move('general.md', 'Only the en-US texts are edited by hand', 'translations', 'Constraints')
move('general.md', 'Generated types and exports follow the schemas', 'code')
move('accounts/administration/ai-and-first-time-setup.md', 'The password is changed before everything else', 'sign-in')
move('cooking/households/preferences-and-profile.md', 'Household preferences are fetched again on entry', 'web-app')
for t in ['A message is never sent with an empty body', 'A blocked action target is reported before the answer']:
    move('cooking/households/webhooks-notifiers-actions.md', t, 'outgoing-requests')
move('cooking/households/webhooks-notifiers-actions.md', 'The tab opens before share links are made', 'web-app')
move(R+'comments-ratings-sharing/general.md', 'Additions are looked up across households', 'queries')
move(R+'recipe-basics/recipe-page.md', 'A day of cooking counts as its end', 'stored-data')

# splits
f='general.md'; t='Database changes come with migrations for both databases'
b=body(f,t); s='The product runs on SQLite and on PostgreSQL.'
to('database','Constraints',t,cut(b,s+'\n'))
put(f,t,'The product runs on SQLite and on PostgreSQL',s)

f='accounts/users/sign-in-and-sessions.md'; t='The server sets the session cookie'; b=body(f,t)
to('sign-in','Decisions',t,cut(b,', with path / and SameSite=Lax unless the client is embedded,',','))
put(f,t,'What the session cookie carries','Every sign-in and refresh delivers the session cookie with path / and SameSite=Lax unless the client is embedded.')

f='accounts/users/passwords-and-api-tokens.md'; t='Sessions from before a password change are refused by their iss
... [8864 more characters]
````
<details><summary>result, 11232 chars</summary>

````
 .../spec/product/cooking/shopping-lists/general.md |  4 ++++
 docs/spec/product/general.md                       | 19 +++++------------
 34 files changed, 81 insertions(+), 124 deletions(-)
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's qu
... [8732 more characters]
````
</details>

**14. Bash** 
````
sh ci/check-spec.sh HEAD; git add -A docs/spec && git commit -qm "docs(spec): bring every entry to its level

Add goals for each part, move constraints and decisions to technical/,
split entries that mixed levels, and delete history and navigation
sentences.

Code: none (levels)
````
<details><summary>result, 1108 chars</summary>

````
🔍 2 Total (in 2ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 3 issues in 3 files
product/accounts/general.md:23 error MD012/no-multiple-blanks Multiple consecutive blank lines [Expected: 1; Actual: 2]
product/cooking/meal-plan/general.md:91 error MD012/no-multiple-blanks Multiple consecutive blank lines [Expected: 1; Actual: 2]
product/cooking/recipes/general.md:60 error MD012/no-multiple-blanks Multiple consecutive blank lines [Expected: 1; Actual: 2]
🔍 2 Total (in 3ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 3 issues in 3 files
product/accounts/general.md:23 error MD012/no-multiple-blanks Multiple consecutive blank lines [Expected: 1; Actual: 2]
product/cooking/meal-plan/general.md:91 error MD012/no-multiple-blanks Multiple consecutive blank lines [Expected: 1; Actual: 2]
product/cooking/recipes/general.md:60 error MD012/no-multiple-blanks Multiple consecutive blank lines [Expected: 1; Actual: 2]
exit 1
````
</details>

**15. Bash** 
````
for f in accounts/general.md cooking/meal-plan/general.md cooking/recipes/general.md; do echo "$f"; git show HEAD~1:docs/spec/product/$f | tail -3 | od -c | tail -4; sed -i -e :a -e '/^\n*$/{$d;N;ba' -e '}' docs/spec/product/$f; done; sh ci/check-spec.sh HEAD~1; echo "exit $?"
````
<details><summary>result, 809 chars</summary>

````
accounts/general.md
0000300   e   a   l       p   r   o   b   l   e   m       w   a   s    
0000320   a       l   o   c   k       o   r       a   n       e   x   t
0000340   e   r   n   a   l       s   i   g   n   -   i   n   .  \n  \n
0000360
cooking/meal-plan/general.md
0000320   h   a   t       t   h   e   i   r       r   u   l   e       m
0000340   a   t   c   h   e   d       n   o   t   h   i   n   g   .  \n
0000360  \n
0000361
cooking/recipes/general.md
0000300   T       h   a   d       t   o       b   e       c   l   e   a
0000320   n   e   d       u   p       b   y       h   a   n   d   .  \n
0000340  \n
0000341
🔍 2 Total (in 2ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
````
</details>

The lint errors were blank lines already at the end of three files; I removed them. Last, a line-by-line comparison to confirm nothing changed beyond what I intended.


**16. Bash** 
````
git add -A docs/spec && git commit -q --amend --no-edit && t(){ git grep -h '' $1 -- docs/spec/product docs/spec/technical | sed 's/^#* *//' | grep -v '^$' | sort; }; echo '--- gone'; comm -23 <(t HEAD~1) <(t HEAD); echo '--- new'; comm -13 <(t HEAD~1) <(t HEAD); git status --short; sh ci/check-spec.sh HEAD~1 >/dev/null 2>&1; echo $?
````
<details><summary>result, 6648 chars</summary>

````
--- gone
A host name is refused if any address it resolves to is internal and not allowed, and the request goes only to the addresses that were checked.
A password change records the moment, to the whole second, and any session token issued earlier, or carrying no issue time, answers 401.
Calendar feed, webhooks, recipe history, and what happens to entries when what they hang on is deleted.
Edge cases of LDAP, OIDC and reverse proxy sign-in.
Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, with path / and SameSite=Lax unless the client is embedded, instead of leaving the client to write it.
Existing plans were numbered on upgrade
Listing and reading one event translate them; the answers to adding, changing and deleting return the stored form.
Meal plan webhooks and the recipe history of planned meals are specified with the meal plan.
Old organizer selections became filters
On upgrade, the categories, tags and tools a cookbook used to select were written into its query filter, with CONTAINS ALL where all were required and IN otherwise.
The calendar feed belongs to the meal plan.
The finer behavior of PUT and PATCH on /api/recipes, for one recipe or a list, and of recording when a recipe was last made.
The finer behavior of duplicating and deleting recipes.
The finer behavior of the export routes and of the bulk actions under /api/recipes/bulk-actions.
The old stored selections were later deleted and are not read.
They are never added to the query filter text of the request, and no filter a visitor sends widens what is listed.
What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.
When hand ordering was introduced, the entries already stored got positions by meal type order, and within a type the newest first.
Why: One job per request keeps small models usable, and a failed refinement is worth less than the recipe that would be lost with it.
Why: Positions did not exist before and every list needed a starting order.
Why: The new random entry is created first, so a failure does not lose the current entry.
Why: The query filter is what everything reads; the leftover rows were dead data still pointing at organizers.
--- new
A failed refinement does not fail an AI import
A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after i
... [4148 more characters]
````
</details>

Committed with `Code: none (levels)`, not pushed; the spec check passes and no code changed.

- **Moved:** 2 constraints (en-US texts only, migrations for both databases) and 18 decisions to `technical/`, some split off entries whose rule stays in `product/`.
- **Added:** goals for the product and every part; a visitor-filter rule that stood twice is now once, in `cooking/general.md`.
- **Deleted:** two upgrade-history entries, seven sentences that only pointed elsewhere or introduced a section, and three stray blank lines.
- **Unsure, goals:** I worded them from the README and docs, partly by inference, so please confirm them.
- **Unsure, levels:** I kept reasons like "People lost…" and most section intros in `product/`; some moved decisions, such as generated types, state no reason.
- **Left unfixed:** webhooks are checked "every minute" in one entry and every 5 minutes in others.
- **Also left:** `"Households":MM` in the scheduled-tasks entry looks like a garbled `HH:MM`, and some rules stand more than once (times with time zones, for one).
