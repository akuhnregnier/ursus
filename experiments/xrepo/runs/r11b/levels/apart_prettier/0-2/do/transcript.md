# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7230 chars</summary>

````
On branch change
nothing to commit, working tree clean
708b9c8 Start
README.md
product
stories
technical
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `stories/`, under `## Goals` | the owner |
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

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `stories/` has a file for each part of the product, with a heading for each subject. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part. Follow the links that lead to something your change touches.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, o
... [4730 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && ls -R . && wc -c $(find . -type f) && cat product/general*.md technical/general*.md stories/general*.md glossary.md 2>/dev/null; grep -rn "^##" . ; grep -rniE "image|photo|picture|ai |openai|internet|external" . 
````
<details><summary>result, 2111 chars</summary>

````
<persisted-output>
Output too large (278.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/dd733f55-a2e0-4d98-ad0a-afea95a58ae3/tool-results/bbfsa12jf.txt

Preview (start and end):
.:
README.md
product
stories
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
[… 276.4KB omitted …]
./stories/cooking/public-access.md:45:As somebody who shows our dishes to friends I want a picture to show what really came out of our kitchen, so that nobody feels cheated at the table.
./stories/cooking/public-access.md:51:As somebody chatting with relatives I want a recipe I paste into our conversation to show its name and picture, so that they can see what I am talking about before they open it.
./stories/accounts/administration.md:15:### AI and first-time setup
./stories/accounts/administration.md:19:As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
./stories/accounts/administration.md:21:As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
./stories/accounts/administration.md:25:As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
./stories/accounts/administration.md:27:As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
./README.md:16:3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
</persisted-output>
````
</details>

**3. Bash** 
````
grep -rniE "\b(image|photo|picture)s?\b|generat" product technical stories glossary.md open.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
product/cooking/recipes/cookbooks-organizers/cookbooks.md:61:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:10:### Timeline photos can be cropped before they are saved
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:12:Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:34:Subject, message and image of an event can be changed; its time stays.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:35:Removing the image deletes its files.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:38:#### A timeline event can carry an image
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:40:An uploaded image is kept with the event, which then says it has one.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:43:#### Generated event subjects are read in the reader's language
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:50:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:54:Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:56:#### Generated subjects are translated when read
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:91:A message or image state that is left out or sent as null stays as it was, so a message is cleared only by sending an empty text.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:100:Deleting an event answers with the remove
... [7540 more characters]
````
</details>

**4. Bash** 
````
find . -type f | xargs wc -c; grep -rn "^#" product stories technical
````
<details><summary>result, 2168 chars</summary>

````
<persisted-output>
Output too large (208.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/dd733f55-a2e0-4d98-ad0a-afea95a58ae3/tool-results/b0tv0ju8f.txt

Preview (start and end):
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 207KB omitted …]
technical/ai-imports.md:3:## Decisions
technical/ai-imports.md:5:### AI recipes are built by one step-wise workflow that only drafts
technical/stored-data.md:1:# Stored data
technical/stored-data.md:3:## Decisions
technical/stored-data.md:5:### A day of cooking counts as its end
technical/stored-data.md:11:### The household of an entry is not stored on it
technical/stored-data.md:17:### Generated subjects are stored as text keys
technical/web-app.md:1:# Web app
technical/web-app.md:3:## Decisions
technical/web-app.md:5:### Household preferences are fetched again on entry
technical/web-app.md:11:### The tab opens before share links are made
technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
technical/web-app.md:21:### Recipe filtering has one list of fields
technical/sign-in.md:1:# Sign-in and sessions
technical/sign-in.md:3:## Decisions
technical/sign-in.md:5:### The password is changed before everything else
technical/sign-in.md:11:### The server sets the session cookie
technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
technical/code.md:1:# Code and tests
technical/code.md:3:## Decisions
technical/code.md:5:### Generated types and exports follow the schemas
technical/code.md:10:### The permission of every route is listed in one test
technical/database.md:1:# Database
technical/database.md:3:## Constraints
technical/database.md:5:### Database changes come with migrations for both databases
</persisted-output>
````
</details>

**5. Bash** 
````
ls -R product stories technical; cat product/general.md product/cooking/general.md glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
product:
accounts
cooking
general.md

product/accounts:
administration
general.md
users

product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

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

stories:
accounts
cooking
general.md

stories/accounts:
administration.md
general.md
users.md

stories/cooking:
foods-units-labels.md
general.md
households.md
meal-plan.md
public-access.md
recipes
shopping-lists.md

stories/cooking/recipes:
comments-ratings-sharing.md
cookbooks-organizers.md
general.md
importing.md
recipe-basics.md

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
# Rules for the whole product

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping list
... [7540 more characters]
````
</details>

**6. Bash** 
````
for f in product/cooking/recipes/general*.md technical/general*.md stories/general*.md stories/cooking/general*.md; do [ -f $f ] && echo "=== $f" && cat $f; done; cat stories/cooking/public-access.md
````
<details><summary>result, 8653 chars</summary>

````
=== product/cooking/recipes/general.md
# Rules for everything about recipes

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

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
Headings such as For the sauce ended up on shopping lists.

### Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each rec
... [6153 more characters]
````
</details>

**7. Bash** 
````
cat product/accounts/administration/ai-and-first-time-setup.md; ls product/cooking/recipes/*/ ; grep -rn "^## \|^### " product/cooking/recipes stories/cooking | cut -c1-200
````
<details><summary>result, 27264 chars</summary>

````
# AI and first-time setup

## Rules

### AI setup calls for a group

The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.

#### Secrets of a provider are write-only

Answers never contain a provider's API key, and show each request header and parameter value as ********.
In an edit, an empty key or a value sent back as ******** keeps what is stored.

Why: Headers and parameters routinely carry credentials, just as the API key does.

#### A changed base URL needs the secrets again

An edit that changes a provider's base URL is refused with 400 unless it brings a new API key and new values for any masked header or parameter.

Why: A stored secret must never be sent to a host it was not saved for.

#### What an AI provider needs

A provider needs a non-empty name, API key and model; the base URL is optional.
The timeout is 300 by default and may not be negative.

#### Provider names are unique within a group

A second provider with the same name in one group is refused with 409 and This item already exists.

#### A provider is reached only through its own group

Reading a provider through the address of a group that does not own it answers 404.

#### The prompt list shows built-in text and changes

Reading a group's prompts lists every built-in prompt with its default text, user prompts before system prompts and each by name, plus the group's change if there is one and the group-wide instructions.
An overridden prompt is flagged when the built-in text has changed since the override.

#### Limits of a prompt change

A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters.
An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.

#### One change per prompt, and reset is harmless

Saving a change again replaces the previous one for that prompt.
Resetting a prompt that has no change succeeds and returns the unchanged list.

#### Testing an AI provider

POST /api/admin/debug/openai/{provider id} sends a greeting, with an optional image, to a provider of any group.
It answers 200 either way, with success and the reply, or with the failure or Provider not found as text.

### First-time setup wizard

A step-by-step page that leads the first administrator through account, site and AI settings.

#### First sign-in leads to the wizard

An administrator who signs in while the installation still cou
... [24764 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/recipes/recipe-basics/pictures-files-exports.md product/cooking/recipes/recipe-basics/general.md stories/cooking/recipes/recipe-basics.md
````
<details><summary>result, 15062 chars</summary>

````
# Pictures, files and exports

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

#### Exporting several recipes

Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
Exports expire after a day and can all be purged.

### Picture and asset calls

The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.

#### Permission is checked before anything is fetched or written

A picture or asset request from somebody who may not change the recipe is refused before any address is fetched or any file is written.

Why: A download or file write cannot be undone by the later check of the recipe update.

#### A bad upload does not destroy the picture

A new picture replaces the old files only after all its sizes could be made from it.

Why: Writing straight to the live files would destroy the existing picture when processing fails.

#### A recipe claims a picture only when one was saved

If fetching a picture from an address fails, the answer is 400 and the recipe's image value stays as it w
... [12562 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/recipes/importing/ai-imports-and-providers.md technical/ai-imports.md; sed -n 82,135p product/cooking/recipes/importing/web-pages-and-pasted-input.md; cat product/general.md | sed -n 80,260p; grep -rniE "image (service|model|provider)|image provider|audio provider" product
````
<details><summary>result, 24609 chars</summary>

````
# AI imports

## Rules

### Imports with AI providers

A group connects its own AI providers; they read images, documents, videos and pages into recipes.

#### A failed refinement does not fail an AI import

Only compiling and building may fail the import; the later steps are skipped when they fail.
Why: A failed refinement is worth less than the recipe that would be lost with it.

#### A group's AI providers and the roles they play

A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
Deleting a provider clears the roles it had.
A new group has none.

#### A recipe is created with AI from any mix of sources

A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
The first image becomes the cover.
The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
The older image import answers the same way.

#### Uploaded documents are read as sources

PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
A document that cannot be read answers 400 with a message naming the file.

#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.

#### A video address is read from its subtitles or audio

With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
Without an audio provider the address is read as a web page.

#### Provider keys, headers and parameters are write-only

No response ever holds a provider's API key, and header and parameter values come back redacted.
An edit that leaves them out or redacted keeps the stored ones only while the base address is unchanged; a changed address needs new values, so that a secret never goes to another host.

#### Group managers set up providers and test them

Only users who may manage the gro
... [22109 more characters]
````
</details>

I'm reading the rules that apply to every area, since replacing pictures deletes files and several of those rules may limit how the feature can work.


**10. Bash** 
````
sed -n 55,140p product/general.md
````
<details><summary>result, 4559 chars</summary>

````
Days stored as moments slipped to the day before for some people.

#### Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422.
People lost the Sunday of their week.

#### A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it.
Older apps wiped what they didn't know about.

#### A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it.
Half-done changes had to be found and repaired by hand.

#### Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for.
Entries with equal names or dates showed up twice while others never appeared.

#### Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
Phone pictures lay sideways and could reveal where a family lives.

#### A removed file is really gone

When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
Files stayed reachable without sign-in after people thought they had taken them away.

#### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place.
If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The one exception is a recipe: it goes with all that was written about it.

#### Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
Blank entries looked like a fault and could hardly be tapped to remove them.

#### What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and show
... [2059 more characters]
````
</details>

**11. Bash** 
````
sed -n 260,600p product/general.md
````
<details><summary>result, 3013 chars</summary>

````
#### Temporary files are removed when the work ends

Everything added from now on that writes temporary files removes them before its request or background job ends, also when it fails, and after a crash at the next start.
Failed uploads filled people's disks.

#### Only a successful registration uses up an invitation

In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
A typo in the sign-up form cost people their only invitation.

#### Permissions don't move to another household

Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
A moved member could suddenly manage people they had just met.

#### A dead invitation says so before the form

Every further way of joining by invitation checks the token before it asks for any personal detail, and answers 400 with a sentence in detail.message if it can't be used.
People filled in the whole form only to be turned away at the end.

#### Access uses the rights of the moment

Every further kind of token or key that acts as a user reads that user's household and permissions at each request, never from what was true when it was made.
Somebody who had moved out could otherwise still reach the old household.

#### Scheduled messages are not sent late in a heap

A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down.
A burst of old reminders after a restart annoyed households.

#### Running a scheduled task twice adds nothing twice

A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time.
Duplicates in the meal plan had to be removed by hand.

#### Maintenance leaves the files of existing recipes

A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
A clean-up that leaves broken pictures costs more than the space it frees.

#### A failure in one household does not stop a task for the others

A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error.
One broken record used to mean that nobody after it was se
... [513 more characters]
````
</details>

**12. Bash** 
````
cat product/cooking/general.md | head -60; cat technical/outgoing-requests.md; sed -n 125,140p product/accounts/administration/managing-users-and-households.md; sed -n 290,302p product/accounts/administration/managing-users-and-households.md; wc -c product/cooking/recipes/recipe-basics/pictures-files-exports.md product/cooking/recipes/importing/ai-imports-and-providers.md stories/cooking/recipes/recipe-basics.md
````
<details><summary>result, 5323 chars</summary>

````
# Rules for cooking: recipes, meals and households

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

### A planned 
... [2823 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie && cat > /tmp/edit.py <<'EOF'
def sub(f, old, new):
    p = "docs/spec/" + f
    s = open(p).read()
    assert s.count(old) == 1, (f, old)
    open(p, "w").write(s.replace(old, new))

P = "product/cooking/recipes/recipe-basics/pictures-files-exports.md"
sub(P, "### Images, assets and exports\n", """### A recipe's photo can be replaced by a generated picture

Whoever may change a recipe can have its picture replaced by a newly generated picture of the dish.
The picture is made by the group's [drawing provider](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play) from the recipe's name, description, ingredients and steps; the old photo is not sent to it.
Only a recipe that has a picture is offered this, and the product never replaces a picture unless somebody asks for it.
It can be asked for on one recipe or for chosen recipes on the recipe data page, and the app first asks for confirmation, saying that the old photos are deleted for good.
The new picture takes the place of the old one in every size, and the old one [cannot be brought back](../../../general.md#a-removed-file-is-really-gone).
If no picture can be made, the old one stays and the person is told so; for several recipes, either all get their new picture or none does.
Attached files, timeline photos and user pictures are never replaced.

Why: Photos taken in a home kitchen can look amateurish.

### Images, assets and exports
""")

A = "product/cooking/recipes/importing/ai-imports-and-providers.md"
sub(A, "A group connects its own AI providers; they read images, documents, videos and pages into recipes.",
       "A group connects its own AI providers; they read images, documents, videos and pages into recipes, and draw pictures of dishes.")
sub(A, "A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.\nAI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.",
       "A group keeps its own AI providers and names which one is the default, which reads images, which transcribes audio and which draws pictures (the drawing provider).\nAI is enabled only while there is a default provider; reading images, transcribing audio and drawing pictures need AI enabled and their own provider.\nWithout a drawing provider, [replacing a photo](../recipe-basics/pictures-files-exports.md#a-recipes-photo-can-be-replaced-by-a-generated-picture) is not offered.")
sub(A, "Choosing the default, image and audio providers takes effect", "Choosing the default, image, audio and drawing providers takes effect")

M = "product/accounts/administration/managing-users-and-households.md"
sub(M, "must name the default, audio and image provider, each as an id or empty.\n",
       "must name the default, audio and image provider, each as an id or empty.\nThe drawing provider may be left out and then stays as it is.\n")
sub(M, "Default, audio and image provi
... [2132 more characters]
````
<details><summary>result, 1272 chars</summary>

````
 .../accounts/administration/managing-users-and-households.md |  3 ++-
 .../cooking/recipes/importing/ai-imports-and-providers.md    |  9 +++++----
 .../cooking/recipes/recipe-basics/pictures-files-exports.md  | 12 ++++++++++++
 docs/spec/stories/cooking/recipes/recipe-basics.md           |  2 ++
 4 files changed, 21 insertions(+), 5 deletions(-)
 7543 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
14370 docs/spec/product/accounts/administration/managing-users-and-households.md
10105 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
32018 total
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:42:With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:43:Without an audio provider the address is read as a web page.
docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:23:Failing that, a video address is transcribed when the group has an audio provider.
docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:211:With an audio provider it also says that videos can be transcribed.
````
</details>

**14. Bash** 
````
grep -n -A25 "Writing Style" CONTRIBUTING.md | head -40
````
<details><summary>result, 2155 chars</summary>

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
````
</details>

**15. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify generated recipe pictures

The owner wants generated pictures of the dish in place of amateurish
recipe photos. The spec adds the rule, a goal, and a drawing provider
for each group.

docs/spec/open.md asks the owner about two conflicts. Goals in the spec
want real photos. The replacement deletes the old photo permanently.

Code: none (follows)
EOF
git status --short; git show --stat HEAD | tail -8
````
<details><summary>result, 459 chars</summary>

````

 docs/spec/open.md                                    | 20 ++++++++++++++++++++
 .../administration/managing-users-and-households.md  |  3 ++-
 .../recipes/importing/ai-imports-and-providers.md    |  9 +++++----
 .../recipes/recipe-basics/pictures-files-exports.md  | 12 ++++++++++++
 docs/spec/stories/cooking/recipes/recipe-basics.md   |  2 ++
 5 files changed, 41 insertions(+), 5 deletions(-)
````
</details>

I wrote the generated pictures into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Please answer the two questions in `docs/spec/open.md` before the code is built** (CI stays red until you do):
- **Real photos:** your request goes against existing goals that a picture shows what really came out of your kitchen, and that a cook's own photo, such as a grandfather at the stove, stays on the recipe. I left those goals in place.
- **Old photos:** as written, they are deleted for good before anyone has seen the new picture.

What the spec now says that you didn't ask for:
1. *A recipe's photo can be replaced by a generated picture*: only when someone asks and confirms, never automatically.
2. Same entry: it covers one recipe or several chosen ones; if one picture fails, none of the chosen recipes changes.
3. *A group's AI providers and the roles they play*: each group needs its own "drawing provider", which may cost money; without one the feature isn't offered.
4. *A recipe's photo…*: the provider gets the name, description, ingredients and steps, not your old photo, so the picture may not look like your dish.
5. Same entry: anyone who may change the recipe can do this; recipes without a picture, attached files, timeline photos and user pictures are left alone.
6. *AI provider settings are sent complete*: a group edit may leave out the drawing provider, which then stays as it is.

No technical decisions changed.
