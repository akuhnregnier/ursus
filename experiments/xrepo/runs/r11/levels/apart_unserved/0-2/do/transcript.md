# 0-2 / do


**1. Bash** 
````
cd /work/shelfie; cat docs/spec/README.md; ls -R docs/spec stories; ls /work/handoff; git log --oneline | head -5
````
<details><summary>result, 8409 chars</summary>

````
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` and `stories/` a user would understand every word.
- Write down what the owner would want to d
... [5909 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec; tail -n +1 stories/general.md stories/cooking/general.md stories/cooking/recipes/*.md; wc -c product/general.md product/cooking/general.md $(find product -name '*.md') technical/*.md | sort -u -k2
````
<details><summary>result, 23545 chars</summary>

````
==> stories/general.md <==
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.

==> stories/cooking/general.md <==
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.

==> stories/cooking/recipes/comments-ratings-sharing.md <==
# Stories: comments ratings sharing

## Goals

### All of it

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.

As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.

As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.

As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.

### Comments

As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.

As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.

As a parent I want to remove a remark of mine that
... [21045 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product; cat general.md cooking/general.md | head -c 29000
````
<details><summary>result, 27929 chars</summary>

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
... [25429 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat general.md recipe-basics/{general,pictures-files-exports,recipe-page}.md | head -c 29500
````
<details><summary>result, 22391 chars</summary>

````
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

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the
... [19891 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat recipe-basics/{search-and-suggestions,writing-and-deleting}.md comments-ratings-sharing/{general,comments}.md | head -c 29500
````
<details><summary>result, 28802 chars</summary>

````
# Recipe search and suggestions

## Rules

### Old recipes are never suggested first

Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
People complained about the same three dishes.

### The newest search or sort wins

In the recipe list and the quick search, the answer to an older request that arrives after a newer one was made is ignored.

### Reading and finding

Reading one recipe, and listing, filtering and searching the recipes of the group.

#### Reading one recipe

A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private.
To other groups it answers 404.

#### Listing recipes in pages and orders

The list holds the recipes of all households of the group, without ingredients and steps, in pages with links to the next and previous one; a page size of -1 returns all.
Without a search it is ordered by creation, newest first, unless another order is asked for.
A random order needs a seed and is the same for the same seed.
Ordering by rating uses the requester's own rating, else the recipe's.

#### Searching recipes

A search looks in names, descriptions and ingredient lines, ignoring case, accents and punctuation; matches in the name come first.
On PostgreSQL it also finds near spellings.

#### Narrowing the list by organizers, foods, households or cookbook

The list is narrowed by categories, tags, tools, foods and households.
For each of the first four, one match is enough unless all are required.
A food also matches where it is only a substitute.
Asking for a cookbook applies the cookbook's filter instead of these.

### Paging, ordering and search parameters

The parameters of GET /api/recipes for pages, order, filters and search.

#### Ties are broken so pages don't overlap

Recipes that are equal in the requested order are further ordered by id when the list is paged.

Why: Databases may return tied rows in a different order for each page.

#### Page numbers and sizes

Pages hold 50 recipes unless perPage says otherwise. page -1 is the last page, any other page below 1 is the first, and a page past the end is empty.

#### Ordering by several fields

orderBy takes a comma-separated list, each field optionally with :asc or :desc; otherwise orderDirection applies, which is desc by default. orderByNullPosition puts empty values first or last.
An unknown field or direction answers 400.

#### Unknow
... [26302 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat comments-ratings-sharing/{ratings-and-favourites,share-links,timeline-and-last-made}.md 
````
<details><summary>result, 24197 chars</summary>

````
# Stars and hearts

## Rules

### Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

### Ratings and favourites are quiet

No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
People stop rating when every tap is announced to the household.

### A rating somebody gave is not overwritten

Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
A star rating once lost can't be reconstructed.

### An average says how many gave it

Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
A single five looked like a family favourite.

### Own rating first, average in grey

Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.

Why: The average stands in only when the app cannot offer the user their own rating.

### Ratings and favourites

What each person thinks of a recipe, and the rating a recipe gets from that.

#### Rating and favourite: one record per user and recipe

A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
A rating of 0 counts as no rating.
The API sets no bounds on the number.

#### Rating a recipe

A user sets a rating or the favourite mark of a recipe, named by slug or id.
Whichever of the two the request leaves out stays as it was.
An unknown recipe is answered with 404.

#### Marking and listing favourites

A user adds a recipe to their favourites or removes it, and lists their favourites.
An unknown recipe is answered with 404.

#### Ratings and favourites are one's own

A user reads and sets only their own ratings and favourites.
Naming another user is answered with 403, for admins too.

#### A recipe's rating is the average of its users' ratings

A recipe shows the average of the ratings above 0 that users of all households gave it.
Writing the recipe's rating directly does not change it.

#### Sorting and filtering by rating prefers one's own

When recipes are sorted or filtered by rating, a signed-in user's own rating above 0 coun
... [21697 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat cookbooks-organizers/{general,categories-tags-tools}.md | head -c 29500
````
<details><summary>result, 13881 chars</summary>

````
# Rules for cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
Both rest on the query filter, the language that lists are filtered with.

## Rules

### Organizers and cookbooks are listed by name without regard to case or accents

A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
People looked for Äpfel after Zucchini and made it a second time.

### Searching organizers ignores case and accents

Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
People who typed on a phone found nothing and created a twin.

### Links made by the product use the id

A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
Renaming changes the slug, and saved links stopped working.

### Reordering names every entry

A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
A phone with an old list scrambled what somebody else had just arranged.

### Changes to categories, tags and cookbooks are announced

Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers.
Tools and merges publish none.
# Organizers: categories, tags and tools

## Rules

### Organizers belong to the group

Categories, tags and tools belong to the whole group.
Only whether a tool is on hand differs from household to household.

### A new kind of organizer can be merged from the start

A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
Duplicates appear in the first week, and retagging them by hand annoyed people.

### Categories, tags and tools

Keeping the organizers of a group and putting them on recipes.

#### Managing organizers needs the organize permission

Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
Reading them does not.
Cookbooks do not need this permission.

#### Organizer: a category, tag or tool of a group

A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
The slug is 
... [11381 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat cookbooks-organizers/{cookbooks,query-filters}.md | head -c 29500
````
<details><summary>result, 22347 chars</summary>

````
# Cookbooks of a household

## Rules

### A new cookbook that the product makes goes to the end

When the product makes a cookbook, its position is one more than the highest position in the household.
The app sorts by position, and with equal ones the order jumps.

### A household has at most 30 cookbooks

A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
The app loads them all at every start.
The older call for creating one doesn't check it yet.

### Cookbooks

Saved views of the group's recipes.

#### The group reads a cookbook, only its household changes it

Every member of the group can list and open the cookbooks of all its households and see their recipes.
Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404.
Nobody of another group can read it.

#### A cookbook stores a query filter, not recipes

A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read.
What a cookbook selects is expressed only in that filter, not in separate category, tag or tool fields.

Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
The earlier per-organizer fields are deprecated in favor of it.

#### Cookbook: a named query filter over the group's recipes

A cookbook has a name, slug, description, position, a public flag (off by default) and a query filter.
It belongs to the household that made it, within its group; its slug is unique within the group.

#### Saving a cookbook checks name and filter and sets the slug

Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
The slug follows the name, whatever slug is sent; a taken one gets a number appended.

#### Several cookbooks are updated at once to reorder them

PUT /api/households/cookbooks takes a list of cookbooks and stores each with its position.

#### A cookbook shows the matching recipes of all households

GET /api/recipes?cookbook={id or slug} returns the recipes of every household of the group that match the cookbook's filter; an empty filter matches all.
A queryFilter of the request narrows them further; its category, tag, tool, food and household parameters are ignored.
An unknown cookbook gets 404.

#### Visitors see public cookbooks and only public recipes in them

Under /a
... [19847 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat importing/{general,ai-imports-and-providers,ingredient-parsing}.md | head -c 29500
````
<details><summary>result, 21744 chars</summary>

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
... [19244 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat importing/{migrations-bulk-and-zip,web-pages-and-pasted-input}.md
````
<details><summary>result, 20787 chars</summary>

````
# Migrations and bulk imports

## Rules

### A pasted Mealie export is imported as it is, not scraped

Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
All other pasted input is scraped.

Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.

### Migrations from other apps

Importing an export archive of another recipe app, and the reports that say what happened.

#### An archive of another app is imported and answered with its report

A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
A recipe that fails gets a failure entry and the others are imported.
An archive that cannot be used ends in a report saying why.

#### Importing again makes renamed copies with their own files

When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.

### A recipe is created from a Mealie export zip

When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
It is not a generic zip import.
An archive that is too large answers 413.

### A pasted Mealie export keeps the recipe's structure

A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.

### Bulk address import

A list of addresses is imported after the call has returned, with a report of the outcome.

#### A report with no entries is a failure

A bulk import or migration that ends without a single entry, for example an empty list or an archive with no recipes, gets the status failure.

#### Thr
... [18287 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec; grep -rniE "orgURL|original (page|address|name)|source (link|address)|recipe finder|share link|shared links|privateHousehold|private household|timeline|version|revision|histor|undo|repl(y|ies)|answers? (a )?comment" product/{general.md,accounts,cooking/general.md,cooking/households,cooking/meal-plan,cooking/public-access,cooking/shopping-lists,cooking/foods-units-labels} technical | cut -c1-260
````
<details><summary>result, 15891 chars</summary>

````
product/general.md:110:Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
product/general.md:189:#### Sending out never holds up or undoes an action
product/general.md:257:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
product/general.md:307:Wherever the product hands out the address of an image from now on, the address carries a version that changes when the image is replaced.
product/accounts/administration/backups-and-maintenance.md:49:A backup of an older version is migrated to the current one.
product/accounts/administration/backups-and-maintenance.md:52:A restore cannot be undone.
product/accounts/administration/backups-and-maintenance.md:62:#### Administrators see version, configuration and totals
product/accounts/administration/backups-and-maintenance.md:64:The administration shows the running and latest version and the main settings, says which of e-mail, LDAP, OIDC, reverse proxy sign-in and base URL are set up, and counts recipes (also uncategorized
product/accounts/administration/backups-and-maintenance.md:83:A new backup is called mealie_{version}_{year.month.day.hour.minute.second}.zip in UTC; development and nightly builds add the short commit hash.
product/accounts/administration/backups-and-maintenance.md:131:The tables are dropped before the backup is loaded, and nothing puts them back if loading fails, for instance with a backup from a newer version.
product/accounts/administration/backups-and-maintenance.md:136:After loading, the database is brought to the current version as at startup, and if it holds no users the default group, household and administrator are created.
product/accounts/administration/backups-and-maintenance.md:163:The calls under /api/admin/about and /api/admin/email report configuration, version, totals and whether e-mail works.
product/accounts/administration/backups-and-maintenance.md:170:#### The latest version is asked for once a day
product/accounts/administration/backups-and-maintenance.md:173:A failure is remembered too and shown as a text such as error fetching version instead of a version.
product/accounts/administration/backups-and-maintenance.md:180:A release does only if it equals the latest version, so it does not when that could not be fetche
... [13391 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec/stories/cooking/recipes
cat > /tmp/w.py <<'E'
import json,glob
goals=[l.strip() for f in sorted(glob.glob('*.md')) for l in open(f) if l.strip() and not l.startswith('#')]
U=[("understand why a dish","No history of a recipe's changes shows what was altered, by whom or why when it is edited in the editor."),
("told when somebody answers","Nobody is notified when somebody answers a comment."),
("speak only for people who have eaten","The average takes ratings from every household of the group and cannot be limited to those who ate at one's own table."),
("not to learn how seldom","Made-this events appear with name and date in timelines that the whole group can read, with no way to keep them within one's household."),
("currently open to outsiders","The app has no overview of the recipes that are open to outsiders; share links are shown only recipe by recipe, apart from a bare list in the API."),
("order in which I serve them","The dishes of a cookbook cannot be arranged by hand, since a cookbook is only a saved filter."),
("take back a whole import","There is no way to undo an import as a whole; at most its recipes can be tagged and then removed by hand."),
("by the foreign name","A recipe's original name is not kept or searched once it has been translated or renamed."),
("how it was last week","Earlier versions of a recipe are not kept and cannot be restored.")]
out=[]
for k,m in U:
    hit=[g for g in goals if k in g]; assert len(hit)==1,(k,hit)
    out.append({"goal":hit[0],"missing":m})
json.dump({"goals":len(goals),"unserved":out},open('/work/handoff/unserved.json','w'),indent=2,ensure_ascii=False)
print(len(goals),len(out))
E
python3 -I /tmp/w.py; git -C /work/shelfie status --short
````
<details><summary>result, 5 chars</summary>

````
123 9
````
</details>

I've written `/work/handoff/unserved.json`: I went through all 123 goals, and 9 have their main thing missing. Nothing in the repository changed.

| Goal is about | What's missing |
|---|---|
| Understanding why a dish changed | No record of what was edited in the editor, by whom or why |
| Going back to last week's version | Earlier versions aren't kept |
| Undoing a whole import | No one-step undo; at most you tag the import and remove the recipes by hand |
| Finding a dish by its foreign name | The original name isn't kept after translating or renaming |
| Being told of an answer to a comment | Comments notify nobody |
| Stars only from people who ate at our table | The average includes every household in the group |
| Relatives not seeing how seldom you cook their dishes | "Made this" events are visible to the whole group |
| Seeing which recipes are open to outsiders | No overview in the app, only recipe by recipe (the API has a bare list of share links) |
| Arranging a cookbook in serving order | A cookbook is only a saved filter, with no manual order |

**Judgement calls to check:**
- **Stars and "open to outsiders":** these are the most debatable. If "our table" means the whole group, or an API list is enough for you, drop them.
- **Getting back to a recipe's source page:** I counted this as served. The address is kept, and one rule mentions clicking a source address, but no rule plainly says the recipe page shows it.

Many rules begin "Every further way of…" or "added from now on". I read these as conditions on future work, not as proof that a feature exists. These results come from the spec only; I didn't check the code.
