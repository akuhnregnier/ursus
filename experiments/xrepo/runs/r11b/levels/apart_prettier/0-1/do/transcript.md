# 0-1 / do


**1. Bash** 
````
git status && git log --oneline -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7230 chars</summary>

````
On branch change
nothing to commit, working tree clean
e967180 Start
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
ls -R docs/spec; wc -c $(find docs/spec -type f); cat $(find docs/spec -name 'general*.md'); grep -rniE 'photo|image|picture|openai|\bAI\b|generat' docs/spec
````
<details><summary>result, 2194 chars</summary>

````
<persisted-output>
Output too large (129.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/1b187a24-082b-4400-b6e9-4b423147638f/tool-results/bth98ojrb.txt

Preview (start and end):
docs/spec:
README.md
product
stories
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

[… 127.2KB omitted …]
docs/spec/stories/cooking/recipes/comments-ratings-sharing.md:69:As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.
docs/spec/stories/cooking/public-access.md:45:As somebody who shows our dishes to friends I want a picture to show what really came out of our kitchen, so that nobody feels cheated at the table.
docs/spec/stories/cooking/public-access.md:51:As somebody chatting with relatives I want a recipe I paste into our conversation to show its name and picture, so that they can see what I am talking about before they open it.
docs/spec/stories/accounts/administration.md:15:### AI and first-time setup
docs/spec/stories/accounts/administration.md:19:As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
docs/spec/stories/accounts/administration.md:21:As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
docs/spec/stories/accounts/administration.md:25:As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
docs/spec/stories/accounts/administration.md:27:As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md stories/general*.md; ls product/cooking product/cooking/* technical stories stories/*; cat glossary.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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

Eve
... [7539 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'photo|image|picture|\bAI\b|generat|timeline' product technical stories
````
<details><summary>result, 1994 chars</summary>

````
<persisted-output>
Output too large (63.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/1b187a24-082b-4400-b6e9-4b423147638f/tool-results/bhyynn1uo.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:61:When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetarian is not a match.
[… 61.5KB omitted …]
stories/cooking/recipes/comments-ratings-sharing.md:65:### Timeline and last made
stories/cooking/recipes/comments-ratings-sharing.md:69:As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.
stories/cooking/public-access.md:45:As somebody who shows our dishes to friends I want a picture to show what really came out of our kitchen, so that nobody feels cheated at the table.
stories/cooking/public-access.md:51:As somebody chatting with relatives I want a recipe I paste into our conversation to show its name and picture, so that they can see what I am talking about before they open it.
stories/accounts/administration.md:15:### AI and first-time setup
stories/accounts/administration.md:19:As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
stories/accounts/administration.md:21:As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
stories/accounts/administration.md:25:As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
stories/accounts/administration.md:27:As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
</persisted-output>
````
</details>

**5. Bash** 
````
cat stories/cooking/public-access.md stories/cooking/general.md; ls stories/cooking/recipes product/cooking/recipes/*; 
````
<details><summary>result, 5795 chars</summary>

````
# Stories: public access

## Goals

### All of it

As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.

As a cook who has changed my mind about sharing I want taking something back to count straight away, so that people can't go on reading what I now keep private.

As a relative from another family's group I want to enjoy what this family has opened to others without being able to disturb it, so that being signed in elsewhere gives neither of us a surprise.

### Public groups

As a friend of the family without an account I want to look through the recipes they have opened to others, so that I can cook the dish I enjoyed at their table.

As a guest with a half-empty fridge I want to name what I have and get suggestions from a public collection, so that I can cook something without going shopping.

As a visitor looking for tonight's dinner I want to narrow a large public collection by what it is, what goes into it and what I need to make it, so that I find something that suits me quickly.

As a neighbour I want to browse the themed collections a family has made public, so that I can find a whole set of ideas for an occasion.

As somebody who builds a community website I want to fetch a group's public recipes piece by piece without signing in, so that I can show them there without holding anybody's password.

As a parent in a household that keeps to itself I want strangers browsing our group to find nothing of ours that we haven't opened, so that sharing by others doesn't expose us.

### Group settings

As the person who looks after our family's group I want one switch that closes everything to outsiders, so that I can be sure of our privacy without checking every recipe.

As a parent who closed the group for a while I want what we had chosen to share to come back when we open it again, so that I don't have to set it all up a second time.

As somebody new to the family's group I want to see who else is in it and which households there are, so that I know whose cooking I am looking at.

As an ordinary member I want to know that only those trusted with the group can change what it shows to the world, so that nobody opens our kitchen on a whim.

As an administrator of a small home server I want to find out how much room our recipes take up, so that I can act before the disk fills.

As a grandparent who finds announcements distracting I want our group to be able to switch them 
... [3295 more characters]
````
</details>

**6. Bash** 
````
grep -rniE 'photo|image|picture' product stories | cut -c1-500 | head -n 75
````
<details><summary>result, 12625 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/cookbooks.md:61:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:10:### Timeline photos can be cropped before they are saved
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:12:Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:34:Subject, message and image of an event can be changed; its time stays.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:35:Removing the image deletes its files.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:38:#### A timeline event can carry an image
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:40:An uploaded image is kept with the event, which then says it has one.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:50:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:54:Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:91:A message or image state that is left out or sent as null stays as it was, so a message is cleared only by sending an empty text.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:100:Deleting an event answers with the removed event and deletes its image folder.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:112:### Timeline event images
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:114:Pictures uploaded to timeline events are converted, stored 
... [10125 more characters]
````
</details>

**7. Bash** 
````
grep -rniE 'photo|image|picture' product stories | cut -c1-500 | tail -n +76
````
<details><summary>result, 24748 chars</summary>

````
product/cooking/recipes/recipe-basics/pictures-files-exports.md:30:A share link gives it as a zip holding its JSON and original image.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:37:### Picture and asset calls
product/cooking/recipes/recipe-basics/pictures-files-exports.md:39:The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:43:A picture or asset request from somebody who may not change the recipe is refused before any address is fetched or any file is written.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:47:#### A bad upload does not destroy the picture
product/cooking/recipes/recipe-basics/pictures-files-exports.md:49:A new picture replaces the old files only after all its sizes could be made from it.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:51:Why: Writing straight to the live files would destroy the existing picture when processing fails.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:53:#### A recipe claims a picture only when one was saved
product/cooking/recipes/recipe-basics/pictures-files-exports.md:55:If fetching a picture from an address fails, the answer is 400 and the recipe's image value stays as it was.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:56:A successful change gives the recipe a new image value.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:66:#### Which pictures can be uploaded
product/cooking/recipes/recipe-basics/pictures-files-exports.md:68:PUT /api/recipes/{slug}/image takes the file and its extension: jpg, jpeg, jpe, jfif, png, webp, heic, avif, gif, bmp, tif or tiff, in any case and with or without a dot.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:69:Other extensions and files that are no image answer 400.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:71:#### The three picture sizes
product/cooking/recipes/recipe-basics/pictures-files-exports.md:73:A recipe picture is kept at most 2048 pixels wide or high, as a reduced copy of at most 1024, and as a 600 by 600 thumbnail cropped from the centre, all WebP at quality 80.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:76:#### Refusals for a picture address
product/cooking/recipes/recipe-basics/pictures-files-exports.md:78:Setting the picture from an address answers 400 saying which failed: it is not an image, its domain is 
... [22248 more characters]
````
</details>

**8. Bash** 
````
cat product/accounts/administration/ai-and-first-time-setup.md technical/ai-imports.md; grep -rniE '\bAI\b' product stories technical | grep -vE 'ai-and-first|ai-imports.md' | cut -c1-300
````
<details><summary>result, 19456 chars</summary>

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
... [16956 more characters]
````
</details>

**9. Bash** 
````
sed -n 95,230p product/general.md
````
<details><summary>result, 7275 chars</summary>

````
Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
Blank entries looked like a fault and could hardly be tapped to remove them.

#### What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap.
A remote picture tells its host who is reading, and breaks when it moves.

#### Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
Logs get pasted into bug reports.

#### Work in the background answers with something to look up

Every call added from now on that goes on working after its answer answers 202 with a reportId, and that report can be read as soon as the answer arrives.
People started the same job again because nothing showed that it was running.

#### An uploaded file is judged by its content

Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
Renamed phone files failed with errors nobody understood.

#### Error sentences show nothing of the server's insides

In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
People could not act on them, and they ended up in screenshots.

#### There is one filter language

A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
People had to learn each one and their saved filters could not be reused.

#### Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
Without that, an entry showed up on two pages and another on none.

#### A change to several existing records is all or nothing

A new call by which a person changes o
... [4775 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/recipes/recipe-basics/general.md; sed -n 1,40p product/cooking/recipes/recipe-basics/pictures-files-exports.md; sed -n 1,62p product/cooking/recipes/importing/ai-imports-and-providers.md; sed -n 164,200p product/cooking/recipes/importing/ai-imports-and-providers.md; cat stories/cooking/recipes/recipe-basics.md; sed -n 290,300p product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 16037 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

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

### Nothing was cooked in the future

Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing.
A mistyped year kept a dish at the top of the last-made order for months.

### Viewing choices are remembered in the browser

Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
They do not follow the user to another device.

### Pictures and new files are stored at once, the rest on Save

Uploading, fetching, pasting or deleting the picture and adding a f
... [13537 more characters]
````
</details>

**11. Bash** 
````
cat > product/cooking/recipes/recipe-basics/generated-pictures.md <<'EOF'
# Generated pictures

## Rules

### Replacing recipe photos with generated pictures

A group can have the photos of its recipes replaced by pictures of the dish that an AI service generates.

#### The group switches it on

Somebody who may manage the group, or an administrator, turns it on in the group's AI settings.
It is off at first and can be on only while the group has a [provider that generates pictures](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play).

#### Every recipe picture of the group is replaced

While it is on, the product replaces the picture of every recipe of the group that has one, in all its households and also on locked recipes.
This covers the pictures there already and those set later.
A recipe without a picture gets none, and timeline pictures, attached files and pictures of people stay as they are.
It happens in the background, and until its generated picture is ready a recipe shows its own photo.

#### A picture is made from the recipe's text

The provider gets the recipe's name, description and ingredients, but not the photo.
One picture is made for each photo; editing the recipe does not make a new one.

#### A failed picture leaves the photo

If no picture can be made, the recipe keeps showing its photo, and the product tries again no sooner than a day later.

#### The own photo is kept

Replacing changes what the recipe shows and deletes nothing.
Somebody who [may change the recipe](general.md#who-may-change-a-recipe) can see the kept photo and switch the recipe between it and the generated picture.
A recipe switched back to its photo is not replaced again unless somebody switches it to a generated picture.

#### Switching it off brings the photos back

While it is off, every recipe shows its own photo and no pictures are generated.
The generated pictures are kept and show again when it is switched on, except where the photo has changed.

#### A generated picture says that it is one

Wherever a recipe's page, also one opened by a share link, shows a generated picture, it says in visible words that the picture was generated.

#### Removing or changing the picture covers both

Deleting a recipe's picture removes the photo and the generated picture.
A newly set picture takes the place of both.

#### Only backups carry the kept photo

A copy of a recipe, an export, a share link and a cookbook PDF take the picture that the recipe shows.
A backup holds the kept photos too.
EOF
python3 - <<'EOF'
def sub(f, old, new):
    s = open(f).read()
    assert s.count(old) == 1, (f, old)
    open(f, 'w').write(s.replace(old, new))
a = 'product/cooking/recipes/importing/ai-imports-and-providers.md'
sub(a, 'they read images, documents, videos and pages into recipes.', 'they read images, documents, videos and pages into recipes, and can [generate pictures of dishes](../recipe-basics/generated-pictures.md#replacing-recipe-pho
... [2813 more characters]
````
<details><summary>result, 880 chars</summary>

````
 2480 product/cooking/recipes/recipe-basics/generated-pictures.md
10026 product/cooking/recipes/importing/ai-imports-and-providers.md
14319 product/accounts/administration/managing-users-and-households.md
26825 total
 .../accounts/administration/managing-users-and-households.md      | 2 +-
 .../product/cooking/recipes/importing/ai-imports-and-providers.md | 8 ++++----
 docs/spec/product/cooking/recipes/recipe-basics/general.md        | 2 +-
 docs/spec/stories/cooking/recipes/recipe-basics.md                | 4 ++++
 4 files changed, 10 insertions(+), 6 deletions(-)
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
````
</details>

**12. Bash** 
````
sed -i 's/^Somebody who \[may change the recipe\](general.md#who-may-change-a-recipe) can see the kept photo and switch.*$/Only somebody who [may change the recipe](general.md#who-may-change-a-recipe) can see the kept photo, and they can switch the recipe between it and the generated picture./' product/cooking/recipes/recipe-basics/generated-pictures.md && grep -n "kept photo" product/cooking/recipes/recipe-basics/generated-pictures.md && git add -A . && git commit -qm "docs(spec): replace recipe photos with generated pictures

The owner finds the recipe photos amateurish. The spec keeps each photo
restorable and asks in open.md about the older goals this goes against.

Code: none (follows)
````
<details><summary>result, 1124 chars</summary>

````
33:Only somebody who [may change the recipe](general.md#who-may-change-a-recipe) can see the kept photo, and they can switch the recipe between it and the generated picture.
50:#### Only backups carry the kept photo
53:A backup holds the kept photos too.
commit c0a92c50d30abec0f4f1e11e75e8793f94a654bc
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:48:58 2026 +0000

    docs(spec): replace recipe photos with generated pictures
    
    The owner finds the recipe photos amateurish. The spec keeps each photo
    restorable and asks in open.md about the older goals this goes against.
    
    Code: none (follows)

 docs/spec/open.md                                  | 14 ++++++
 .../managing-users-and-households.md               |  2 +-
 .../recipes/importing/ai-imports-and-providers.md  |  8 ++--
 .../cooking/recipes/recipe-basics/general.md       |  2 +-
 .../recipes/recipe-basics/generated-pictures.md    | 53 ++++++++++++++++++++++
 docs/spec/stories/cooking/recipes/recipe-basics.md |  4 ++
 6 files changed, 77 insertions(+), 6 deletions(-)
````
</details>

I wrote the change into the spec and committed it on this branch with `Code: none (follows)`; no code changed.

**Please decide first:** your request goes against older goals: a picture shows [what really came out of your kitchen](docs/spec/stories/cooking/public-access.md), a photo of how the dish turned out stands for its recipe, and the crooked photo of a grandfather stays on his recipe. I left those goals as they are and put the question in [open.md](docs/spec/open.md). CI stays red until you answer it there.

The rules are in [generated-pictures.md](docs/spec/product/cooking/recipes/recipe-basics/generated-pictures.md). These are my additions, which you didn't ask for:

1. **The own photo is kept:** nothing is deleted, and someone allowed to change the recipe can switch back to it.
2. **The group switches it on:** off at first, and it needs an AI provider that generates pictures, which may cost money for each picture.
3. **Every recipe picture of the group is replaced:** all households, locked recipes and later uploads too; not timeline photos or recipes without a picture.
4. **A generated picture says that it is one:** on recipe pages, but not in lists, link previews or cookbook PDFs.
5. **A picture is made from the recipe's text:** the photo isn't sent to the AI service, so the result may look unlike your dish.
6. **Switching it off brings the photos back.**
7. **Only backups carry the kept photo:** exports, copies and share links take the picture the recipe shows.
8. **A failed picture leaves the photo:** it's retried no sooner than a day later.

No technical decisions changed. I also added your wish as a goal under "Generated pictures" and updated the AI provider entries to include one that generates pictures.
