# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && git branch -a && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7317 chars</summary>

````
On branch change
nothing to commit, working tree clean
ec99db9 Start
* change
  main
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another par
... [4817 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && cat stories/*.md && cat glossary.md 2>/dev/null; grep -rn '^##' product technical
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (199.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/b5cfde23-8554-4a43-a01b-04bfcda3d135/tool-results/bx5ebhkiz.txt

Preview (first 2KB):
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 ./product/cooking/recipes/comments-ratings-sharing/general.md
  9489 ./product/cooking/recipes/recipe-basics/recipe-page.md
 11101 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 ./product/cooking/recipes/recipe-basics/general.md
  6432 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 ./product/cooking/recipes/importing/ingredient-parsing.md
  9290 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 ./product/cooking/recipes/importing/general.md
  2834 ./product/cooking/recipes/general.md
  7688 ./product/cooking/households/members-and-invitations.md
  7553 ./product/cooking/households/preferences-and-profile.md
 14730 ./product/cooking/households/webhooks-notifiers-actions.md
  1042 ./product/cooking/households/general.md
  3485 ./product/cooking/foods-units-labels/matching-and-measures.md
 13792 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  7602 ./product/cooking/foods-units-labels/merging-and-seeding.md
 10557 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1055 ./product/cooking/foods-units-labels/general.md
 12333 ./product/cooking/shopping-lists/web-app-pages.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat stories/*.md
````
<details><summary>result, 634 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
````
</details>

**4. Bash** 
````
ls -R product technical; cat glossary.md 2>/dev/null; ls
````
<details><summary>result, 1962 chars</summary>

````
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
README.md
product
stories
technical
````
</details>

**5. Bash** 
````
grep -rniE 'image|picture|photo' --include=*.md . | cut -c1-260
````
<details><summary>result, 2105 chars</summary>

````
<persisted-output>
Output too large (37.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/b5cfde23-8554-4a43-a01b-04bfcda3d135/tool-results/bg7z0i3h0.txt

Preview (first 2KB):
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:61:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:10:### Timeline photos can be cropped before they are saved
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:12:Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before s
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:34:Subject, message and image of an event can be changed; its time stays.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:35:Removing the image deletes its files.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:38:#### A timeline event can carry an image
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:40:An uploaded image is kept with the event, which then says it has one.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:50:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the ac
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:54:Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md cooking/general.md cooking/recipes/general.md cooking/recipes/recipe-basics/general.md cooking/recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (39.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/b5cfde23-8554-4a43-a01b-04bfcda3d135/tool-results/bvsj1e12w.txt

Preview (first 2KB):
# Rules for the whole product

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

...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/importing/general.md product/cooking/recipes/importing/ai-imports-and-providers.md technical/ai-imports.md
````
<details><summary>result, 16647 chars</summary>

````
# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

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

### An uploaded archive is bounded before it is unpacked

Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.

### An imported recipe names its source

Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.

### A failed import entry says which input it was

In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why.
People could not tell which of 300 recipes to add by hand.

### What an import leaves out is in its report

When a way of importing added from now on takes a recipe over but leaves out a part of it, such 
... [14147 more characters]
````
</details>

**8. Bash** 
````
cat technical/stored-data.md technical/outgoing-requests.md product/accounts/administration/ai-and-first-time-setup.md; cat stories/*/*.md stories/*/*/*.md 2>/dev/null; ls -R stories
````
<details><summary>result, 2186 chars</summary>

````
<persisted-output>
Output too large (54.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/b5cfde23-8554-4a43-a01b-04bfcda3d135/tool-results/bbns6e938.txt

Preview (first 2KB):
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
# AI and first-time setup

## Rules

### AI setup calls for a group

The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.

#### Secrets of a provider are write-only

Answers never contain a provider's API key, and show each request header and parameter value as ********.
In an edit, an empty key or a value sent back as ******** keeps what is stored.

Why: Headers and parameters routinely carry credentials, just as the API key does.

#### A changed base URL needs the secrets again

...
</persisted-output>
````
</details>

**9. Bash** 
````
cat product/general.md
````
<details><summary>result, 16315 chars</summary>

````
# Rules for the whole product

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

Every field add
... [13815 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 18084 chars</summary>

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
... [15584 more characters]
````
</details>

**11. Bash** 
````
cat product/cooking/recipes/recipe-basics/pictures-files-exports.md; ls -R stories
````
<details><summary>result, 6765 chars</summary>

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
... [4265 more characters]
````
</details>

I'm reading the spec rules on pictures, bulk actions and AI providers, then I'll write the change. Some existing rules limit how photos can be replaced.


**12. Bash** 
````
wc -c product/general.md; cat stories/cooking/recipes/recipe-basics.md stories/cooking/recipes/general.md; cat product/accounts/administration/ai-and-first-time-setup.md | head -60; grep -rn -iE 'role|image provider' product | grep -iE 'provider' 
````
<details><summary>result, 9870 chars</summary>

````
16317 product/general.md
# Stories: recipe basics

## Goals

### All of it

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

### Pictures, files and exports

As a home cook, I want a photo of how my dish turned out to stand for its recipe, so that my family recognises it at a glance.

As a grandchild, I want to keep the scan of the original handwritten card with the recipe, so that the handwriting is not lost once it is typed up.

As a granddaughter I want the crooked photo of my grandfather at the stove to stay on his recipe, so that I see him whenever I cook it.

As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.

As a parent sending a child off to their first flat, I want a recipe as a document that needs no account, so that they can read it or print it wherever they are.

As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.

As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.

### Viewing, editing and cooking from a recipe

As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.

As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.

As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.

As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.

As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.

As a parent, I want to note that we made a dish and how it went,
... [7370 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 125,140p accounts/administration/managing-users-and-households.md; sed -n 292,302p accounts/administration/managing-users-and-households.md; sed -n 12,22p cooking/recipes/importing/ai-imports-and-providers.md; sed -n 165,180p cooking/recipes/importing/ai-imports-and-providers.md
````
<details><summary>result, 2564 chars</summary>

````
#### Defaults of household preferences

An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.

#### AI provider settings are sent complete

In a group edit, a block of AI provider settings must name the default, audio and image provider, each as an id or empty.
Enrichment of non-AI imports is switched off when it is left out.

### Account calls

The calls under /api/admin/users manage accounts, unlock locked ones and hand out password reset tokens.

#### E-mail addresses are stored in lower case

An address given by an administrator for a new or edited user is trimmed and stored in lower case, so the same address in other capitals counts as taken on creation.
#### AI providers are saved immediately

On the group page adding, editing or deleting an AI provider takes effect at once, without Update and without a confirmation for deleting, and a notice reports success or failure.

#### Choosing providers for a group

Default, audio and image provider are picked from the group's providers and can be cleared.
Enriching imports without AI can only be ticked while a default provider is chosen.

#### Editing a household

Why: A failed refinement is worth less than the recipe that would be lost with it.

#### A group's AI providers and the roles they play

A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
Deleting a provider clears the roles it had.
A new group has none.

#### A recipe is created with AI from any mix of sources


Where a group's providers, their roles and prompts are set up in the app.

#### Group AI settings need the manage permission

The group settings page, which holds providers and prompts, sends users without that permission home.
Administrators can edit the same for any group on its admin page.

#### Roles are saved with Update, providers at once

Choosing the default, image and audio providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.

#### Enrichment needs a default provider

The checkbox for enriching non-AI imports is disabled while no default provider is chosen.
With 
... [64 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie/docs/spec && python3 -I - <<'EOF'
def sub(path, old, new):
    s = open(path, encoding='utf-8').read()
    assert s.count(old) == 1, (path, old, s.count(old))
    open(path, 'w', encoding='utf-8').write(s.replace(old, new))

p = 'product/cooking/recipes/recipe-basics/pictures-files-exports.md'
G = '''### Generated pictures

Replacing photos that look amateurish with generated pictures of the dish.

#### Photos can be replaced with generated pictures of the dish

On the [recipe data page](#recipe-data-page) a person selects recipes, all of them if they like, and has their pictures replaced.
Each selected recipe that has a picture gets a newly generated one of its dish, made from its name, description, ingredients and steps; the photo itself is not sent to the provider.
It needs a [provider that makes pictures](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play).
No picture is replaced unless somebody asks for it, also not after an upload or an import.

#### Replacing pictures asks first

Before anything happens, a dialog lists the chosen recipes and their number and says that the group's provider makes the pictures, which may cost money.

#### Only those who may change a recipe replace its picture

[Who may change a recipe](general.md#who-may-change-a-recipe) holds for replacing its picture and for putting the photo back.
If one chosen recipe may not be changed by the requester, the whole request is refused and no picture is made.

#### Recipes without a picture get none

A chosen recipe without a picture stays without one, and the report names it as skipped.
If none of the chosen recipes has a picture, [there is nothing to do](../../../../general.md#an-action-that-finds-nothing-to-do-says-so).

#### Pictures are generated one by one, with a report

The work goes on after the answer and has a report with one entry per chosen recipe.
A recipe whose picture cannot be made keeps the one it has, and the others are still replaced.
A picture that somebody changes or removes while the work is waiting or running is left as they made it.
If the server stops during the work, the report says at the next start that it was interrupted.

#### A replaced photo can be put back

The photo that a generated picture replaces is kept, and whoever may change the recipe can put it back from the recipe's page.
Replacing again makes another generated picture and still keeps the photo, not the earlier generated one.
The kept photo is shown nowhere and has no address of its own.
It is deleted for good when somebody uploads or fetches a new picture, removes the picture or deletes the recipe.

### Picture and asset calls
'''
sub(p, '### Picture and asset calls\n', G)

p = 'product/cooking/recipes/importing/ai-imports-and-providers.md'
sub(p, 'which one is the default, which reads images and which transcribes audio.\nAI is enabled only while there is a default provider; image and audio use need AI enabled and their own provi
... [3348 more characters]
````
<details><summary>result (error), 1020 chars</summary>

````
Exit code 2
 .../managing-users-and-households.md               |  3 +-
 .../recipes/importing/ai-imports-and-providers.md  |  7 ++--
 .../recipe-basics/pictures-files-exports.md        | 39 ++++++++++++++++++++++
 docs/spec/product/general.md                       |  2 ++
 docs/spec/stories/cooking/recipes/recipe-basics.md |  2 ++
 5 files changed, 49 insertions(+), 4 deletions(-)
16653 docs/spec/product/general.md
 8777 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
10092 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
14384 docs/spec/product/accounts/administration/managing-users-and-households.md
49906 total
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
dev:
code-generation
favicon.png
scripts
````
</details>

**15. Bash** 
````
cd /work/shelfie && sed -i 's#\.\./\.\./\.\./\.\./general\.md\#an-action#../../../general.md\#an-action#' docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md && python3 -I - <<'EOF'
import re,os,glob
def slug(h): return re.sub(r'[^\w\- ]','',h.strip().lower()).replace(' ','-')
for f in glob.glob('docs/spec/**/*.md',recursive=True):
    if f.endswith('README.md'): continue
    for l in re.findall(r'\]\(([^)]+)\)',open(f).read()):
        if l.startswith('http'): continue
        p,_,a=l.partition('#')
        t=os.path.normpath(os.path.join(os.path.dirname(f),p)) if p else f
        if not os.path.exists(t) or (a and a not in [slug(h) for h in re.findall(r'^#+ (.*)$',open(t).read(),re.M)]):
            print('BROKEN',f,l)
EOF
git status --short && git diff && grep -rniE 'recipe data page|replaces? (the|a) (recipe.s )?picture|cover' docs/spec/product | head
````
<details><summary>result, 10466 chars</summary>

````
 M docs/spec/product/accounts/administration/managing-users-and-households.md
 M docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 M docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
 M docs/spec/product/general.md
 M docs/spec/stories/cooking/recipes/recipe-basics.md
?? docs/spec/open.md
diff --git a/docs/spec/product/accounts/administration/managing-users-and-households.md b/docs/spec/product/accounts/administration/managing-users-and-households.md
index 44cd0d1..8991f84 100644
--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
+++ b/docs/spec/product/accounts/administration/managing-users-and-households.md
@@ -129,6 +129,7 @@ An administrator's preference block for a household defaults to: private, recipe
 #### AI provider settings are sent complete
 
 In a group edit, a block of AI provider settings must name the default, audio and image provider, each as an id or empty.
+The picture-making provider may be left out and then stays as it is.
 Enrichment of non-AI imports is switched off when it is left out.
 
 ### Account calls
@@ -295,7 +296,7 @@ On the group page adding, editing or deleting an AI provider takes effect at onc
 
 #### Choosing providers for a group
 
-Default, audio and image provider are picked from the group's providers and can be cleared.
+Default, audio, image and picture-making provider are picked from the group's providers and can be cleared.
 Enriching imports without AI can only be ticked while a default provider is chosen.
 
 #### Editing a household
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index e651eae..4c52382 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -13,8 +13,9 @@ Why: A failed refinement is worth less than the recipe that would be lost with i
 
 #### A group's AI providers and the roles they play
 
-A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
-AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
+A group keeps its own AI providers and names which one is the default, which reads images, which transcribes audio and which makes pictures.
+AI is enabled only while there is a defau
... [7966 more characters]
````
</details>

**16. Bash** 
````
python3 -I - <<'EOF'
p='docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md'
s=open(p).read()
for old,new in [
 ('a person selects recipes, all of them if they like, and has their pictures replaced.','a person selects recipes of their household, [at most 500 at once](general.md#at-most-500-recipes-at-once), and has their pictures replaced.'),
 ('Export, tag, categorize, change settings, change owner and delete are disabled','Export, tag, categorize, change settings, change owner, [replace pictures](#photos-can-be-replaced-with-generated-pictures-of-the-dish) and delete are disabled'),
]:
    assert s.count(old)==1,old
    s=s.replace(old,new)
open(p,'w').write(s)
EOF
git add docs/spec && git commit -q -F - <<'EOF'
docs: spec generated pictures that replace recipe photos

A person picks recipes on the recipe data page and has their photos
replaced with generated pictures of the dish. The replaced photo is kept
and can be put back. docs/spec/open.md asks the owner about that and
about partial results.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2; grep -n 'Export, tag' -A2 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 355 chars</summary>

````
71b1461 docs: spec generated pictures that replace recipe photos
ec99db9 Start
177:Export, tag, categorize, change settings, change owner, [replace pictures](#photos-can-be-replaced-with-generated-pictures-of-the-dish) and delete are disabled until a recipe is selected.
178-Export and delete list the chosen names, and Export All selects everything.
179-
````
</details>

The spec now says that recipe photos can be replaced with generated pictures of the dish. I committed it on this branch with `Code: none (follows)`; no code is written yet.

Beyond what you asked, most consequential first:
1. **A replaced photo can be put back:** the original is kept until someone uploads a new picture, removes the picture or deletes the recipe.
2. **Photos can be replaced:** only when someone selects recipes of their household (up to 500) and asks; nothing is replaced automatically.
3. **Only those who may change a recipe:** one disallowed recipe refuses the whole selection.
4. **Replacing pictures asks first:** it lists the recipes and warns of possible cost.
5. **Provider roles:** the group must choose a provider that makes pictures; it receives the recipe's name, description, ingredients and steps, not the photo.
6. **Generated one by one:** a failure keeps that recipe's photo, the others go ahead, and a report lists each result.
7. **Recipes without a picture:** they get none.
8. **A new story goal** asks for inviting pictures in place of amateurish ones.

No technical decisions changed.

**Please answer the two questions in `docs/spec/open.md`**, where I wrote in an answer for now:
- **Keep or delete the originals?** I chose keep, as an exception to your rule that a replaced picture is really gone. Deleting could destroy the only copy of a family photo.
- **Allow partial results?** I chose yes, as an exception to your all-or-nothing rule, so one failure doesn't throw away pictures you may have paid for.

**One goal this works against:** a granddaughter wants the crooked photo of their grandfather at the stove to stay on his recipe. Anyone allowed to change that recipe could replace it, though it could be put back.

Generated pictures are also not marked as generated, so readers may take one for a photo of the dish as you cooked it. If you want a label, that needs adding to the spec.
