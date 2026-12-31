# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
f20a355 Start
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
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && find . -name '*.md' ! -name README.md | sort | xargs tail -n +1
````
<details><summary>result, 2173 chars</summary>

````
<persisted-output>
Output too large (489.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/596e7dca-408c-47d8-af01-9d4d9af43d3f/tool-results/b66jtihp0.txt

Preview (start and end):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 487.2KB omitted …]
Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.

==> ./technical/translations.md <==
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

==> ./technical/web-app.md <==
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

**3. Bash** 
````
ls -R . ; ls /work/shelfie/docs/spec/open.md 2>/dev/null; grep -rniE "image|photo|picture|openai|\bAI\b|artificial" --include=*.md . | cut -c1-260
````
<details><summary>result, 2156 chars</summary>

````
<persisted-output>
Output too large (53.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/596e7dca-408c-47d8-af01-9d4d9af43d3f/tool-results/b026k3p0e.txt

Preview (start and end):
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
[… 51.3KB omitted …]
./product/general.md:305:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
./product/general.md:306:A clean-up that leaves broken pictures costs more than the space it frees.
./product/general.md:313:#### A replaced picture gets a new address
./product/general.md:315:Wherever the product hands out the address of an image from now on, the address carries a version that changes when the image is replaced.
./product/general.md:316:People uploaded a new profile picture and kept seeing the old one.
./product/general.md:318:#### Uploaded photos lose their hidden data
./product/general.md:320:Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
./product/general.md:321:Pictures that are served without sign-in would otherwise tell where the family lives.
./technical/ai-imports.md:1:# AI imports
./technical/ai-imports.md:5:### AI recipes are built by one step-wise workflow that only drafts
./technical/ai-imports.md:7:Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as 
./technical/ai-imports.md:9:Video addresses that are scraped outside the AI import have their own path.
</persisted-output>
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
ls -R product/cooking technical; cat product/accounts/administration/ai-and-first-time-setup.md
````
<details><summary>result, 7038 chars</summary>

````
product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
# AI and first-time setup

## Goals

As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.

As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.

As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.

As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to tr
... [4538 more characters]
````
</details>

**6. Bash** 
````
grep -rniE "image|photo|picture" --include=*.md product/cooking technical glossary.md 2>/dev/null | cut -c1-230
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (29.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/596e7dca-408c-47d8-af01-9d4d9af43d3f/tool-results/babijon76.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/cookbooks.md:77:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out wit
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:7:As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:26:### Timeline photos can be cropped before they are saved
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:28:Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and c
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:50:Subject, message and image of an event can be changed; its time stays.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:51:Removing the image deletes its files.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:54:#### A timeline event can carry an image
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:56:An uploaded image is kept with the event, which then says it has one.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:66:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe be
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:70:Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat general.md recipes/general.md recipes/recipe-basics/general.md recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 27274 chars</summary>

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
... [24774 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/importing/general.md product/cooking/recipes/importing/ai-imports-and-providers.md; cat technical/ai-imports.md technical/outgoing-requests.md technical/stored-data.md; cat glossary.md | head -80
````
<details><summary>result, 20049 chars</summary>

````
# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

## Goals

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.

As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.

As a home cook on a patchy connection, I want a try that goes wrong to leave what I gave it in place, so that I can simply try again without gathering it all a second time.

As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice.

## Rules

### An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

### Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says.
The visibility that the source carries is never taken over.

### Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
The operator can allow hosts or networks, and can deny them; deny wins.
A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.

### An uploaded archive is bounded before it is un
... [17549 more characters]
````
</details>

I'm reading the spec's rules and goals on pictures, AI providers and deleting. Several of them bear directly on replacing photos, so next I'll fit the new entries around them.


**9. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && wc -c recipe-basics/pictures-files-exports.md importing/ai-imports-and-providers.md; grep -nE "^## |^### |^#### (Setting and removing|A group's AI|Roles are saved|Actions on)" recipe-basics/pictures-files-exports.md importing/ai-imports-and-providers.md; ls /work/shelfie/.github/workflows | head -30; grep -rl "Code: none" /work/shelfie --include=*.py --include=*.sh --include=*.yml 2>/dev/null | head
````
<details><summary>result, 1645 chars</summary>

````
 7440 recipe-basics/pictures-files-exports.md
10813 importing/ai-imports-and-providers.md
18253 total
recipe-basics/pictures-files-exports.md:3:## Goals
recipe-basics/pictures-files-exports.md:19:## Rules
recipe-basics/pictures-files-exports.md:21:### An export says what it left out
recipe-basics/pictures-files-exports.md:26:### Images, assets and exports
recipe-basics/pictures-files-exports.md:30:#### Setting and removing the picture
recipe-basics/pictures-files-exports.md:53:### Picture and asset calls
recipe-basics/pictures-files-exports.md:119:### Export and bulk action calls
recipe-basics/pictures-files-exports.md:143:### Recipe data page
recipe-basics/pictures-files-exports.md:152:#### Actions on selected recipes
importing/ai-imports-and-providers.md:3:## Goals
importing/ai-imports-and-providers.md:17:## Rules
importing/ai-imports-and-providers.md:19:### Imports with AI providers
importing/ai-imports-and-providers.md:28:#### A group's AI providers and the roles they play
importing/ai-imports-and-providers.md:76:### AI import processing
importing/ai-imports-and-providers.md:136:### The Import with AI page
importing/ai-imports-and-providers.md:178:### AI provider and prompt settings pages
importing/ai-imports-and-providers.md:187:#### Roles are saved with Update, providers at once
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
/work/shelfie/ci/check-spec.sh
````
</details>

**10. Bash** 
````
cd /work/shelfie && cat ci/check-spec.sh; cat > /tmp/edit.py <<'EOF'
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

base = "docs/spec/product/cooking/recipes/"
p = base + "recipe-basics/pictures-files-exports.md"
sub(p, "so that my family recognises it at a glance.\n",
"""so that my family recognises it at a glance.

As a home cook whose own photos look amateurish, I want a nice generated picture of the dish in their place, so that our recipes look inviting.
""")
sub(p, "### Picture and asset calls\n", """### Generated pictures of dishes

The group's AI provider for pictures makes a new picture of a dish, which replaces the recipe's picture.

#### A generated picture replaces the recipe's picture

POST /api/recipes/{slug}/image/generate makes a picture of the dish and sets it as the recipe's picture, in the same three sizes as an upload.
The old picture is deleted for good and cannot be brought back.
Timeline photos and attached files stay as they are.
A recipe without a picture gets none this way: 409.

#### Pictures are replaced only when a person asks

A picture is generated only for a recipe that somebody who may change it has chosen, never on import, upload, update or on a schedule.
The product does not judge which photos are amateurish.

#### Replacing pictures asks first

The recipe page offers the replacement for its recipe, and the recipe data page for the selected ones.
Both first open a confirmation that names the recipes and says that their current pictures will be deleted for good.
Without an AI provider for pictures, neither offers it.

#### Several pictures are replaced one by one

The data page replaces the pictures of at most 500 selected recipes, one call each, and shows how far it is.
A recipe that fails keeps its picture and the others go on; at the end the page names each failed recipe and why.
Leaving the page stops those not yet started.

#### What a picture is made from

The AI provider gets the recipe's name, description and ingredients, and the picture prompt, which the group can change like the other prompts.
It gets no photo, comment or name of a person.

#### A picture that could not be made changes nothing

Without AI enabled or a provider for pictures, the call answers 400.
It also answers 400, with a sentence saying why, when the provider fails, refuses or returns no image.
In each case the recipe keeps its picture.

### Picture and asset calls
""")
sub(p, "Uploading, fetching, pasting or deleting the picture and adding", "Uploading, fetching, pasting, generating or deleting the picture and adding")
sub(p, "Export, tag, categorize, change settings, change owner and delete are disabled",
       "Export, tag, categorize, change settings, change owner, replace pictures and delete are disabled")

p = base + "importing/ai-imports-and-providers.md"
sub(p, "A group connects its own AI providers; they read images, documents, video
... [1643 more characters]
````
<details><summary>result, 7609 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h 
... [5109 more characters]
````
</details>

**11. Bash** 
````
grep -rn "Uploading, fetching" docs/spec; python3 -I - <<'EOF'
src = open("/tmp/edit.py").read()
head = src[:src.index('base = "docs')]
rest = src[src.index('sub(p, "Export, tag'):]
exec(head + 'base="docs/spec/product/cooking/recipes/"\np=base+"recipe-basics/pictures-files-exports.md"\n' + rest)
EOF
git diff --stat
````
<details><summary>result, 448 chars</summary>

````
docs/spec/product/cooking/recipes/recipe-basics/general.md:63:Uploading, fetching, pasting or deleting the picture and adding a file take effect immediately, also if the edit is then discarded.
 .../recipes/importing/ai-imports-and-providers.md  | 10 ++---
 .../recipe-basics/pictures-files-exports.md        | 43 +++++++++++++++++++++-
 docs/spec/technical/ai-imports.md                  |  6 +++
 3 files changed, 53 insertions(+), 6 deletions(-)
````
</details>

**12. Bash** 
````
sed -i 's/^Uploading, fetching, pasting or deleting the picture and adding/Uploading, fetching, pasting, generating or deleting the picture and adding/' docs/spec/product/cooking/recipes/recipe-basics/general.md && git diff && git add docs/spec && git commit -qm "docs: spec generated pictures of dishes

Code: none (follows)
````
<details><summary>result, 9002 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index fdccdfa..c26a586 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -18,7 +18,7 @@ As a cook with a recipe scattered over a web page, a scanned leaflet and my own
 
 ### Imports with AI providers
 
-A group connects its own AI providers; they read images, documents, videos and pages into recipes.
+A group connects its own AI providers; they read images, documents, videos and pages into recipes, and make [pictures of dishes](../recipe-basics/pictures-files-exports.md#a-generated-picture-replaces-the-recipes-picture).
 
 #### A failed refinement does not fail an AI import
 
@@ -27,8 +27,8 @@ Why: A failed refinement is worth less than the recipe that would be lost with i
 
 #### A group's AI providers and the roles they play
 
-A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
-AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
+A group keeps its own AI providers and names which one is the default, which reads images, which transcribes audio and which makes pictures.
+AI is enabled only while there is a default provider; reading images, audio use and making pictures need AI enabled and their own provider.
 Deleting a provider clears the roles it had.
 A new group has none.
 
@@ -63,7 +63,7 @@ An edit that leaves them out or redacted keeps the stored ones only while the ba
 #### Group managers set up providers and test them
 
 Only users who may manage the group can read or change providers, roles and prompts.
-A provider can be tested before or after saving by a real request, which also says whether it can read images; an audio-only provider is tested by transcription.
+A provider can be tested before or after saving by a real request, which also says whether it can read images; an audio-only provider is tested by transcription, and one that only makes pictures by making one.
 A failed test names the kind of error and status, never the provider's response body.
 
 #### A group can add to or replace the AI prompts
@@ -186,7 +186,7 @@ Administrators can edit the same for any group on its admin page.
 
 #### Roles are saved with Update, providers at once
 

... [6502 more characters]
````
</details>

**13. Bash** 
````
python3 -I - <<'EOF'
def sub(p, old, new):
    s = open(p).read(); assert s.count(old) == 1, old
    open(p, "w").write(s.replace(old, new))
sub("docs/spec/product/general.md", "a failure is logged and the action stays done.\n",
    "a failure is logged and the action stays done.\nThe exception is [making a picture of a dish](cooking/recipes/recipe-basics/pictures-files-exports.md#the-call-waits-for-the-picture), where the reply is what was asked for.\n")
sub("docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md", "#### A picture that could not be made changes nothing\n",
"""#### The call waits for the picture

The call answers only when the picture is stored or has failed, and waits for the AI provider as long as that provider's timeout says.
This is an exception to [sending after the answer](../../../general.md#sending-out-never-holds-up-or-undoes-an-action).

#### A picture that could not be made changes nothing
""")
EOF
git add docs/spec && git commit -q --amend --no-edit && sh ci/check-spec.sh HEAD~1; echo "exit $?"; git status --short
````
<details><summary>result, 181 chars</summary>

````
🔍 5 Total (in 3ms) 🔗 5 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
````
</details>

I've written generated dish pictures into the spec and committed it on this branch with `Code: none (follows)`. The spec check passes, and no code has changed.

**Check this before the code is built:** replacing a photo deletes the old one for good, because your existing rule "A removed file is really gone" requires it. That goes against an existing goal: "the crooked photo of my grandfather at the stove to stay on his recipe". It stays only if nobody selects that recipe. If you want old photos kept so you can restore them, say so, and that rule needs an exception.

What the spec now says beyond your request:

1. **Pictures are replaced only when a person asks:** only for recipes chosen by someone allowed to change them, never automatically; the product doesn't judge which photos are amateurish.
2. **Replacing pictures asks first:** from the recipe page or the data page, with a warning that the current pictures will be deleted.
3. **What a picture is made from:** name, description and ingredients go to the group's AI provider, never the old photo; this needs a new "pictures" provider role.
4. **Several pictures are replaced one by one:** at most 500; failed ones keep their photo, and leaving the page stops the rest.
5. **A generated picture replaces the recipe's picture:** recipes without a picture get none; timeline photos and attached files stay.
6. **Sending out never holds up or undoes an action:** I added an exception, so the call waits for the picture instead of giving up after 10 seconds.
7. **A picture that could not be made changes nothing:** the old picture stays and the reason is shown.

One technical decision is new, "Pictures of dishes are generated one recipe per call", so that one refused picture doesn't throw away the other paid ones.
