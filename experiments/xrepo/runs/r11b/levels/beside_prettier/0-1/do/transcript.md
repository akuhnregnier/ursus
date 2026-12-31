# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -10 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
328b0c6 Start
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
ls -R docs/spec; wc -c $(find docs/spec -name '*.md'); grep -rn '^#\{1,4\} ' docs/spec --include=*.md | grep -v README; grep -rniE 'photo|image|picture|openai|AI\b' docs/spec
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (284.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/bfd46bd4-b96d-425a-9259-1687eb95ef73/tool-results/br7evs8b0.txt

Preview (first 2KB):
docs/spec:
README.md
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

...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md; cat product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (43.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/bfd46bd4-b96d-425a-9259-1687eb95ef73/tool-results/bbtglidvx.txt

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
ls technical; cat technical/general*.md; cat product/cooking/recipes/importing/general.md product/cooking/recipes/importing/ai-imports-and-providers.md product/accounts/administration/ai-and-first-time-setup.md
````
<details><summary>result, 23730 chars</summary>

````
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
cat: 'technical/general*.md': No such file or directory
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
Vi
... [21230 more characters]
````
</details>

**5. Bash** 
````
grep -rniE 'photo|image|picture|\bAI\b|outside (service|address)' . | grep -vE 'pictures-files-exports.md|ai-imports-and-providers.md|ai-and-first-time' | cut -c1-260; ls; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:75:When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetari
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:77:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:7:As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:26:### Timeline photos can be cropped before they are saved
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:28:Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before s
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:50:Subject, message and image of an event can be changed; its time stays.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:51:Removing the image deletes its files.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:54:#### A timeline event can carry an image
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:56:An uploaded image is kept with the event, which then says it has one.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:66:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the ac
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:70:Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:107:A message or image state that is left out or se
... [7540 more characters]
````
</details>

**6. Bash** 
````
sed -n 1,400p product/cooking/recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 7439 chars</summary>

````
# Pictures, files and exports

## Goals

As a home cook, I want a photo of how my dish turned out to stand for its recipe, so that my family recognises it at a glance.

As a grandchild, I want to keep the scan of the original handwritten card with the recipe, so that the handwriting is not lost once it is typed up.

As a granddaughter I want the crooked photo of my grandfather at the stove to stay on his recipe, so that I see him whenever I cook it.

As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.

As a parent sending a child off to their first flat, I want a recipe as a document that needs no account, so that they can read it or print it wherever they are.

As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.

As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.

## Rules

### An export says what it left out

A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
People deleted originals trusting an export that was silently incomplete.

### Images, assets and exports

The picture and attached files of a recipe, and ways to take recipes out of Mealie.

#### Setting and removing the picture

A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed.
Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404.
An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.

#### Attaching files to a recipe

A file is attached to a recipe by upload, or an image of at most 5 MiB by URL.
Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.

#### Exporting one recipe

A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read.
Another group's recipe answers 404 too.
A share link gives it as a zip holding its JSON and original image.

#### Exporting seve
... [4939 more characters]
````
</details>

**7. Bash** 
````
cat technical/ai-imports.md technical/outgoing-requests.md technical/stored-data.md
````
<details><summary>result, 1950 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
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
````
</details>

**8. Bash** 
````
cat product/general.md | sed -n '/^## Rules/,$p' | head -250
````
<details><summary>result, 12948 chars</summary>

````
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

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

Every field added from now on that means a day
... [10448 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md; grep -rnE -i 'recipe (image|picture|photo)|cover (image|picture)|image of (a|the) recipe|company|outside service' product technical | cut -c1-250; grep -rn '^## Goals' -A14 product/cooking/general.md
````
<details><summary>result, 10159 chars</summary>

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
... [7659 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && cat > /tmp/edit.py <<'EOF'
def sub(path, old, new):
    p = 'docs/spec/' + path
    s = open(p).read()
    assert s.count(old) == 1, (path, old, s.count(old))
    open(p, 'w').write(s.replace(old, new))

R = 'product/cooking/recipes/recipe-basics/pictures-files-exports.md'
sub(R, "## Goals\n\n", "## Goals\n\nAs a cook whose own snapshots look amateurish, I want nice pictures of my dishes in their place, so that our collection looks appetising.\n\n")
sub(R, "### Images, assets and exports\n", """### Generated pictures replace recipe photos

A group's AI provider for making pictures draws the dish of a recipe, to replace the recipe's picture.

#### A generated picture replaces a photo only when somebody accepts it

A user chooses a recipe that has a picture and may change, or several on the recipe data page, and asks for generated pictures.
The app shows each generated picture beside the current one, and only those the user accepts, one by one or all together, replace the current pictures.
A rejected picture changes nothing, and one not accepted within a day is discarded.
Nothing is generated or replaced on its own, also not on upload or import.
Recipes without a picture and timeline photos are left as they are.

Why: A replaced photo [is gone for good](../../../../general.md#a-removed-file-is-really-gone), and some are kept for who or what they show.

#### A picture is generated from the recipe's text

The provider is sent the recipe's name, description and ingredients, and no photo, person's name or comment.
Without a provider for making pictures the app does not offer generating, and the call answers 400.
A picture that cannot be generated leaves the recipe as it was and says why.

### Images, assets and exports
""")

A = 'product/cooking/recipes/importing/ai-imports-and-providers.md'
sub(A, "they read images, documents, videos and pages into recipes.", "they read images, documents, videos and pages into recipes, and [make pictures of dishes](../recipe-basics/pictures-files-exports.md#generated-pictures-replace-recipe-photos).")
sub(A, "which reads images and which transcribes audio.\nAI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.",
       "which reads images, which transcribes audio and which makes pictures.\nAI is enabled only while there is a default provider; reading images, audio use and making pictures need AI enabled and their own provider.")
sub(A, "Choosing the default, image and audio providers takes effect", "Choosing the default, image, audio and picture-making providers takes effect")

M = 'product/accounts/administration/managing-users-and-households.md'
sub(M, "Default, audio and image provider are picked", "Default, audio, image and picture-making provider are picked")
EOF
python3 -I /tmp/edit.py && cat > docs/spec/open.md <<'EOF'
# Open questions

## A generated picture replaces a photo only when somebody accepts it

The entry says that the pr
... [1043 more characters]
````
<details><summary>result, 994 chars</summary>

````
 .../managing-users-and-households.md               |  2 +-
 .../recipes/importing/ai-imports-and-providers.md  |  8 ++++----
 .../recipe-basics/pictures-files-exports.md        | 22 ++++++++++++++++++++++
 3 files changed, 27 insertions(+), 5 deletions(-)
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:189:Choosing the default, image, audio and picture-making providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
docs/spec/product/accounts/administration/managing-users-and-households.md:147:In a group edit, a block of AI provider settings must name the default, audio and image provider, each as an id or empty.
 8791 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
10993 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
15485 docs/spec/product/accounts/administration/managing-users-and-households.md
35269 total
````
</details>

I'm finishing one related entry (how group settings save the new provider role), then reviewing the diff and committing.


**11. Bash** 
````
python3 -I - <<'EOF'
def sub(p, old, new):
    p='docs/spec/product/'+p; s=open(p).read(); assert s.count(old)==1,old; open(p,'w').write(s.replace(old,new))
sub('accounts/administration/managing-users-and-households.md', "must name the default, audio and image provider, each as an id or empty.\n", "must name the default, audio and image provider, each as an id or empty.\nThe picture-making provider may be left out, which keeps it.\n")
sub('cooking/recipes/recipe-basics/pictures-files-exports.md', "A user chooses a recipe that has a picture and may change, or several on the recipe data page, and asks for generated pictures.", "A user asks for generated pictures for a recipe that has a picture, or for several chosen on the recipe data page, as far as they may change them.")
EOF
git diff; git status --short
````
<details><summary>result, 6192 chars</summary>

````
diff --git a/docs/spec/product/accounts/administration/managing-users-and-households.md b/docs/spec/product/accounts/administration/managing-users-and-households.md
index eb07e15..83690a4 100644
--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
+++ b/docs/spec/product/accounts/administration/managing-users-and-households.md
@@ -145,6 +145,7 @@ An administrator's preference block for a household defaults to: private, recipe
 #### AI provider settings are sent complete
 
 In a group edit, a block of AI provider settings must name the default, audio and image provider, each as an id or empty.
+The picture-making provider may be left out, which keeps it.
 Enrichment of non-AI imports is switched off when it is left out.
 
 ### Account calls
@@ -311,7 +312,7 @@ On the group page adding, editing or deleting an AI provider takes effect at onc
 
 #### Choosing providers for a group
 
-Default, audio and image provider are picked from the group's providers and can be cleared.
+Default, audio, image and picture-making provider are picked from the group's providers and can be cleared.
 Enriching imports without AI can only be ticked while a default provider is chosen.
 
 #### Editing a household
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index fdccdfa..f57f344 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -18,7 +18,7 @@ As a cook with a recipe scattered over a web page, a scanned leaflet and my own
 
 ### Imports with AI providers
 
-A group connects its own AI providers; they read images, documents, videos and pages into recipes.
+A group connects its own AI providers; they read images, documents, videos and pages into recipes, and [make pictures of dishes](../recipe-basics/pictures-files-exports.md#generated-pictures-replace-recipe-photos).
 
 #### A failed refinement does not fail an AI import
 
@@ -27,8 +27,8 @@ Why: A failed refinement is worth less than the recipe that would be lost with i
 
 #### A group's AI providers and the roles they play
 
-A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
-AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
+A group keeps its own 
... [3692 more characters]
````
</details>

**12. Bash** 
````
f=docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md && sed -i 's|(\.\./\.\./\.\./\.\./general\.md#a-removed|(../../../general.md#a-removed|' $f && ls $(dirname $f)/../../../general.md && git add docs/spec && git commit -q -m "docs(spec): generated pictures can replace recipe photos

A person accepts each replacement. docs/spec/open.md asks the owner
whether that is meant, or replacement without asking.

Code: none (follows)
````
<details><summary>result, 302 chars</summary>

````
docs/spec/product/cooking/recipes/recipe-basics/../../../general.md
fbc3846 docs(spec): generated pictures can replace recipe photos
328b0c6 Start
[This command modified 1 file you've previously read: docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md. Call Read before editing.]
````
</details>

I wrote generated recipe pictures into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Please answer `docs/spec/open.md` before the code is built** (CI stays red while that file exists). Replacing every photo automatically would go against an existing goal: the crooked photo of a grandfather at the stove should stay on his recipe. So I wrote that a person accepts each replacement.

What the spec now says beyond your request, most consequential first:
1. **A generated picture replaces a photo only when somebody accepts it:** nothing happens automatically; you can accept one by one or all together, and replaced photos are gone for good.
2. **Same entry:** recipes without a picture and timeline photos are left alone, and unaccepted pictures are discarded after a day.
3. **A picture is generated from the recipe's text:** the AI provider gets the name, description and ingredients, but no photo, person's name or comment.
4. **A group's AI providers and the roles they play:** each group has to choose a provider for making pictures, which may cost money per picture.
5. **Goals (Pictures, files and exports):** I added one for wanting nice pictures in place of amateurish snapshots.

No decisions changed.
