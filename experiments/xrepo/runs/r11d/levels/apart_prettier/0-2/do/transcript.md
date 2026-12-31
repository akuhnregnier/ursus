# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -10 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7301 chars</summary>

````
On branch change
nothing to commit, working tree clean
6467813 Start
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. They are all 
... [4801 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | sort && echo && cat docs/spec/stories/*.md && echo ---- && for f in $(find docs/spec/product docs/spec/technical -name 'general*.md'); do echo "=== $f"; cat $f; done; [ -f docs/spec/glossary.md ] && cat docs/spec/glossary.md; grep -rniE 'image|photo|picture|openai|\bai\b' docs/spec | cut -c1-300
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (123.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/89d0b316-d37d-4dbc-9123-c7a53332cb4a/tool-results/bk5xumsqw.txt

Preview (start and end):
docs/spec/README.md
docs/spec/product/accounts/administration/ai-and-first-time-setup.md
docs/spec/product/accounts/administration/backups-and-maintenance.md
docs/spec/product/accounts/administration/general.md
docs/spec/product/accounts/administration/managing-users-and-households.md
docs/spec/product/accounts/administration/scheduled-tasks.md
docs/spec/product/accounts/general.md
docs/spec/product/accounts/users/accounts-and-profiles.md
docs/spec/product/accounts/users/external-sign-in.md
[… 121.9KB omitted …]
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
cd /work/shelfie/docs/spec && find stories -type f | sort | xargs cat | head -c 29000
````
<details><summary>result, 29035 chars</summary>

````
# Stories: administration

## Goals

### All of it

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.

As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident.

### AI and first-time setup

As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.

As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.

As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.

As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.

### Backups and maintenance

As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.

As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.

As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.

As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.

As somebody hosting on a small computer I want to see what takes up room and clear out left
... [26535 more characters]
````
</details>

**4. Bash** 
````
find stories -type f | sort | xargs cat | tail -c +29001; ls -R product technical; cat glossary.md open.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
 so that whoever has made it before can help me when they next look.

As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.

As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have since got right.

As somebody new to the household I want to see at a glance what the others think of a dish I have never tried, so that my first choice is a safe one.

As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good.

### Sharing recipes by link

As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.

As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.

As a cook I want to withdraw access to a recipe I once passed on, so that it does not travel further than I meant it to.

As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.

As a flatmate I want to see which of our recipes are currently open to outsiders, so that I can close what nobody needs any more.

As a grandparent receiving a recipe from my family I want it to open as a clear 
... [7540 more characters]
````
</details>

**5. Bash** 
````
grep -rniE 'image|photo|picture|\bAI\b' product technical | cut -c1-260
````
<details><summary>result, 1991 chars</summary>

````
<persisted-output>
Output too large (47.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/89d0b316-d37d-4dbc-9123-c7a53332cb4a/tool-results/bk3z47x29.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:61:When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetarian
[… 46KB omitted …]
product/general.md:106:A remote picture tells its host who is reading, and breaks when it moves.
product/general.md:297:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
product/general.md:298:A clean-up that leaves broken pictures costs more than the space it frees.
product/general.md:305:#### A replaced picture gets a new address
product/general.md:307:Wherever the product hands out the address of an image from now on, the address carries a version that changes when the image is replaced.
product/general.md:308:People uploaded a new profile picture and kept seeing the old one.
product/general.md:310:#### Uploaded photos lose their hidden data
product/general.md:312:Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
product/general.md:313:Pictures that are served without sign-in would otherwise tell where the family lives.
technical/ai-imports.md:1:# AI imports
technical/ai-imports.md:5:### AI recipes are built by one step-wise workflow that only drafts
technical/ai-imports.md:7:Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a 
technical/ai-imports.md:9:Video addresses that are scraped outside the AI import have their own path.
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 17464 chars</summary>

````
1	# Rules for the whole product
2	
3	## Rules
4	
5	### In every area
6	
7	#### Groups and households are isolated
8	
9	Groups are completely isolated from each other.
10	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
11	A request never reads or changes what is outside the requester's scope.
12	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
13	
14	#### The product runs on SQLite and on PostgreSQL
15	
16	The product runs on SQLite and on PostgreSQL.
17	
18	#### An action that finds nothing to do says so
19	
20	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
21	People took a silent 200 for done.
22	Saving an entry without a change is not an action.
23	
24	#### Names have at most 100 characters, texts at most 2000
25	
26	Names and titles that people type have at most 100 characters, longer texts at most 2000.
27	More is refused with 422, never cut off.
28	This holds for every field added from now on, also where an older field of the same kind takes more.
29	
30	#### Whoever did something is shown with id and full name
31	
32	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
33	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
34	Comments keep their older field user.
35	
36	#### The product numbers a name that is taken
37	
38	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
39	It is never refused for that and never has the same name twice.
40	A name that a person gave is taken as it is.
41	
42	#### What the product picks for removal, it shows first
43	
44	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
45	Without it, it answers the same as it would with it, and deletes nothing.
46	A person who names one thing and deletes it needs no confirm.
47	
48	#### What the product picks for removal is at least 14 days old
49	
50	Where the product and not a person picks what is deleted, it leaves out every
... [14964 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat general.md recipes/general.md
````
<details><summary>result, 14447 chars</summary>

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
... [11947 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && cat recipe-basics/general.md recipe-basics/pictures-files-exports.md
````
<details><summary>result, 10068 chars</summary>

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
... [7568 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/importing/general.md product/cooking/recipes/importing/ai-imports-and-providers.md product/accounts/administration/ai-and-first-time-setup.md technical/ai-imports.md
````
<details><summary>result, 21094 chars</summary>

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
... [18594 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && ls docs/spec/stories/cooking docs/spec/stories/cooking/recipes; cat docs/spec/stories/cooking/recipes/recipe-basics.md; wc -c docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md docs/spec/product/cooking/households/preferences-and-profile.md; cat docs/spec/product/cooking/households/preferences-and-profile.md | head -60; cat docs/spec/glossary.md; git ls-files | grep -iE 'spec' | grep -v '^docs/spec' | head; git log -1 --format='%an <%ae>'
````
<details><summary>result, 8633 chars</summary>

````
docs/spec/stories/cooking:
foods-units-labels.md
general.md
households.md
meal-plan.md
public-access.md
recipes
shopping-lists.md

docs/spec/stories/cooking/recipes:
comments-ratings-sharing.md
cookbooks-organizers.md
general.md
importing.md
recipe-basics.md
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

As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and po
... [6133 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
def sub(f, old, new):
    s = open(f).read()
    assert s.count(old) == 1, (f, old)
    open(f, 'w').write(s.replace(old, new))

p = 'product/cooking/recipes/recipe-basics/pictures-files-exports.md'
sub(p, "### Picture and asset calls\n", """### Generated pictures

Pictures of the dish made by AI, which take the place of the photos of a household's recipes.

#### A household can have its recipe photos replaced

A household preference, off at first, has the pictures of the household's recipes replaced by generated pictures of the dish.
It can be switched on only while the group has a [provider that makes pictures](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play).
Before it takes effect, the app says how many pictures will be replaced and that recipe texts go to the provider, and changes nothing until this is confirmed.

#### Which pictures are replaced

While the preference is on and the group has such a provider, the product replaces, once a day and without being asked for each recipe, every recipe picture that a person uploaded, fetched or imported and that has been there for 14 days, also one added later.
It can't tell a good photo from a poor one, so it replaces them all.
A locked recipe keeps its picture.
A recipe without a picture gets none, and timeline pictures and attached files stay as they are.
If no picture can be made, the photo stays and the product tries again the next day, at most three times.

#### A picture is generated from the recipe's text

The provider gets the recipe's name, description, ingredients and steps, never the photo or anything about people.
The result can therefore look unlike what was cooked.

#### A generated picture says that it is one

On the recipe's page, also as visitors and through a share link see it, a generated picture is labelled as generated.

#### A replaced photo can be brought back

The product keeps the photo it replaced, and whoever may change the recipe can bring it back.
A photo brought back is not replaced again; a new one set later is, like any other.
The kept photo is not shown to others, exported or served through a share link.
Removing or replacing the recipe's picture by hand, or deleting the recipe, deletes the kept photo too.

#### Switching it off keeps the pictures

Switching the preference off stops further replacing; generated pictures stay until somebody brings a photo back or sets another.

### Picture and asset calls
""")
sub(p, "DELETE /api/recipes/{slug}/image deletes all three sizes,", "DELETE /api/recipes/{slug}/image deletes all three sizes, and those of a [kept photo](#a-replaced-photo-can-be-brought-back),")

a = 'product/cooking/recipes/importing/ai-imports-and-providers.md'
sub(a, "which reads images and which transcribes audio.\nAI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.",
"which reads images, which transc
... [2397 more characters]
````
<details><summary>result, 6478 chars</summary>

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
... [3978 more characters]
````
</details>

**12. Bash** 
````
cat > docs/spec/open.md <<'EOF'
# Open questions

## A household can have its recipe photos replaced, against goals about real photos

Goals say that a [picture shows what really came out of our kitchen](stories/cooking/public-access.md#shared-recipes-and-media), that a [photo of how the dish turned out stands for its recipe](stories/cooking/recipes/recipe-basics.md#pictures-files-and-exports), and, in the same place, that the crooked photo of a grandfather at the stove stays on his recipe.
The new [rules](product/cooking/recipes/recipe-basics/pictures-files-exports.md#generated-pictures) replace all such photos where a household switches this on, and label the generated picture only on the recipe's page.
The code does not replace any picture yet.

- **The request wins:** those goals are removed or reworded, and the rules stand; a photo like the grandfather's has to be brought back by hand or its recipe locked beforehand.
- **The goals win for chosen photos:** a person picks which recipes get a generated picture, and all other photos stay.
- **The goals win altogether:** no photo is replaced; generated pictures only fill recipes that have none.
EOF
sh ci/check-spec.sh HEAD 2>&1 | tail -15; git add docs/spec && git commit -q -m "docs(spec): generated pictures replace recipe photos

A household can switch on that its recipe photos are replaced by AI
pictures of the dish. The replaced photo is kept. open.md asks the owner
about the goals that ask for real photos.

Code: none (follows)
````
<details><summary>result, 683 chars</summary>

````
🔍 9 Total (in 4ms) 🔗 8 Unique ✅ 7 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 83 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first

 docs/spec/open.md                                  | 11 ++++++
 .../cooking/households/preferences-and-profile.md  |  4 +++
 .../recipes/importing/ai-imports-and-providers.md  |  8 ++---
 .../recipe-basics/pictures-files-exports.md        | 40 +++++++++++++++++++++-
 docs/spec/stories/cooking/recipes/recipe-basics.md |  2 ++
 5 files changed, 60 insertions(+), 5 deletions(-)
````
</details>

The spec now says that a household can switch on having its recipe photos replaced by AI-generated pictures of the dish. It's committed on this branch with `Code: none (follows)`; no code changed.

**Please answer `docs/spec/open.md` before the code is built.** Your request goes against goals already in the spec: pictures show what really came out of your kitchen, a photo of how the dish turned out stands for its recipe, and a grandfather's crooked photo stays on his recipe. The spec check stays red until you answer; its other checks pass.

I added a goal for your request, under "Pictures, files and exports". These are my choices beyond what you asked, most consequential first:

1. **A replaced photo can be brought back:** the original is kept and hidden from others. Replacing or deleting the picture by hand, or deleting the recipe, removes it for good.
2. **A household can have its recipe photos replaced:** off until switched on and confirmed, and it needs an AI provider that makes pictures, which may cost money.
3. **Which pictures are replaced:** all of them, including imported and later ones, after 14 days and with up to three tries. Locked recipes are left alone, and recipes without a picture get none.
4. **A picture is generated from the recipe's text:** your photo is never sent, so the result may not look like what you cooked.
5. **A generated picture says that it is one:** only on the recipe's page, not in lists or link previews.
6. **Switching it off keeps the pictures:** generated ones stay until you bring a photo back or set another.
7. **AI provider roles:** there is a new picture-making role, tested by making a picture.

No technical decisions changed.
