# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7301 chars</summary>

````
On branch change
nothing to commit, working tree clean
d64fe2d Start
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
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && cat glossary.md 2>/dev/null; cat stories/*.md stories/**/*.md
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (35.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/119549ae-6662-49a3-9ec6-ba147b8dfded/tool-results/bwlmh8km0.txt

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
ls -R stories product technical; cat product/general*.md product/cooking/general*.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 2208 chars</summary>

````
<persisted-output>
Output too large (35.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/119549ae-6662-49a3-9ec6-ba147b8dfded/tool-results/b9ggyifmd.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 9488 chars</summary>

````
# Viewing, editing and cooking from a recipe

## Rules

### Visitors get a read-only view

Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
On the recipe page their menu offers only printing and print preferences.

### Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
Nothing of it is saved to the recipe.

### Unsaved edits are not dropped silently

Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
While the editor is open, the browser also warns before reloading or closing the tab.

### Quantities stay as written until the reader opts in

Unit conversion is off by default and nothing is inferred from the reader's language.

Why: Guessing wrong would silently rewrite every quantity on the page.

### The recipe page

The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

#### Edit is offered to those who may change the recipe

The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
While that household's preferences are not loaded, other households' members see no button.

#### The address can open a mode or a scale

Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
Leaving the mode removes its parameter.

#### A recipe a visitor cannot load leads to the group page

When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.

#### Empty and switched-off parts are not shown

When reading, categories, tags, tools and notes appear only if the recipe has some.
Nutrition and files appear only if the recipe's settings show them.

#### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them.
A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

#### Writing and removing comments on the page

Members get a comment field whose Submit button is disable
... [6988 more characters]
````
</details>

**5. Bash** 
````
grep -rniE 'cook mode|cooking mode|timer|sound|screen (on|awake)|wake ?lock|instruction|step' product stories technical glossary.md open.md 2>/dev/null | grep -v '^product/cooking/recipes/recipe-basics/recipe-page.md' | cut -c1-260 | head -90
````
<details><summary>result, 12415 chars</summary>

````
product/cooking/recipes/comments-ratings-sharing/comments.md:128:The comment section is not shown while the recipe is being edited or is in cook mode.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:7:Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:26:It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:53:On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:75:The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:123:#### Length of a step
product/cooking/recipes/recipe-basics/writing-and-deleting.md:125:A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no duration; booleans, fractions and numbers sent as text are refused with 422.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:162:A PUT without ingredients, steps, notes, nutrition, assets, tags, categories or tools stores the recipe without them.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:208:#### A duplicate loses its step-ingredient links
product/cooking/recipes/recipe-basics/writing-and-deleting.md:210:The copy's ingredients get new reference ids, but its steps still point at the original ids, so the links from steps to ingredients do not lead anywhere in the copy.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:212:#### Links in steps point at the copy
product/cooking/recipes/recipe-basics/writing-and-deleting.md:214:Where a step's text contains the original recipe's id, as image links to its assets do, the copy's text contains its own id.
product/cooking/recipes/recipe-basics/search-and-suggestions.md:25:The list holds the recipes of all households of the group, without ingredients and steps, in pages with links to the next and previous one; a page size of -1 returns all.
product/cooking/recipes/recipe-basics/general.md:48:Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search a
... [9915 more characters]
````
</details>

**6. Bash** 
````
cat stories/general.md stories/cooking/general.md stories/accounts/general.md stories/accounts/users.md
````
<details><summary>result, 7349 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: accounts

## Goals

### All of it

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.

As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.
# Stories: users

## Goals

### All of it

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

As a teenager I want what guards my account to stay unknown even to whoever looks after the installation, so that nobody in the family can pose as me.

As somebody who has connected other gadgets to my account I want none of them to be able to take it over, so that a lost or borrowed gadget doesn't cost me my place in the household.

### Accounts and profiles

As somebody new to the household I want to put my name and face to my account, so that the others recognise who added what.

As a flatmate whose e-mail address has changed I want to update my details myself, so that messages still r
... [4849 more characters]
````
</details>

**7. Bash** 
````
cat stories/accounts/administration.md stories/cooking/recipes/*.md
````
<details><summary>result, 23833 chars</summary>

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
... [21333 more characters]
````
</details>

**8. Bash** 
````
cat stories/cooking/{foods-units-labels,households,meal-plan,public-access,shopping-lists}.md
````
<details><summary>result, 19443 chars</summary>

````
# Stories: foods units labels

## Goals

### All of it

As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.

As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.

As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.

### Data pages and pickers

As a keeper of our recipe collection I want to look over all our ingredients and tidy many at once, so that housekeeping doesn't take a whole evening.

As a cook writing down a recipe I want to add a missing ingredient as I go, so that I don't lose my place.

As a clumsy typist I want the right ingredient offered even when I misspell it, so that I pick it instead of making another.

As a careful organizer I want to be warned what a deletion would affect, so that I don't leave holes in recipes people rely on.

As a guest cook used to other measures I want to read amounts in the units I know, so that I can follow the family's recipes without converting them.

As a shopper I want to note what we have in the cupboard, so that it is taken into account when I plan what to buy and cook.

### Matching and measures

As a cook pasting in a recipe I want its ingredients recognised as ones we already have, so that I don't end up with near copies.

As somebody who calls a thing by another name I want my word for it to be understood, so that I can write the way I speak.

As a shopper I want amounts given in related measures to be combined, so that I see one total to buy.

As a parent jotting down something specific I want my words kept unless they clearly mean a known ingredient, so that I don't come home with the wrong thing.

As somebody moving recipes over from another server I want only true equivalents to be joined, so that different ingredients aren't blurred into one.

As a shopper typing in a hurry I want new items to land in the right part of the shop by themselves, so that I don't have to sort them.

### Merging and seeding

As a household setting up for the first time I want to start with common ingredients and measures already there, so that we can cook instead of typing word lists.

As a family that writes in its own language I want the ready-made words in that language, so that nobody has to rename them one by one.

As an organizer I wan
... [16943 more characters]
````
</details>

**9. Bash** 
````
cat product/general*.md product/cooking/general*.md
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

**10. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md; sed -n 100,160p product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 9465 chars</summary>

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
... [6965 more characters]
````
</details>

**11. Bash** 
````
cat technical/general*.md; ls technical; cat technical/*web* 2>/dev/null; sed -n 105,125p product/cooking/recipes/importing/ai-imports-and-providers.md; grep -rn -i 'duration' product technical | cut -c1-200; cd /work/shelfie; grep -rn -i 'durationSeconds\|duration_seconds' frontend/app --include=*.vue --include=*.ts | head -20
````
<details><summary>result, 5063 chars</summary>

````
cat: 'technical/general*.md': No such file or directory
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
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
An image sent to AI is re-encoded as JPEG at quality 80 with neither side over 2048 pixels.

#### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
A translation that comes back without ingredients and steps is discarded.

#### Steps are linked to ingredients and notes

The enrichment links each step to the ingredients and notes it uses and sets its duration when the step states one.
It splits off a heading only for a step that has none.

#### Only 200 existing tags are shown to AI

The organizer request lists all the group's categories and tools but at most 200 tags; suggestions are still matched against all tags.
When the group has none and none may be created, the AI import makes no organizer request.

### The Import with AI page

One form that takes an address, text or JSON, images and documents and makes one recipe of them.

product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration
product/cooking/recipes/recipe-basics/writing-and-deleting.md:106:#### Durations in seconds are bounded
product/cooking/recipes/recipe-basics/writing-and-deleting.md:125:A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no d
... [2563 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/frontend/app && grep -rn -i 'cookmode\|isCookMode\|wakeLock' --include=*.vue --include=*.ts . | grep -v test | cut -c1-170 | head -40; sed -n 270,295p components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue; ls pages/g/*/shared/r 2>/dev/null; grep -rn -i 'new Audio\|AudioContext' . | head
````
<details><summary>result, 4965 chars</summary>

````
./composables/recipe-page/use-cook-mode-query.ts:6:interface UseCookModeQueryOptions {
./composables/recipe-page/use-cook-mode-query.ts:13:export function useCookModeQuery({
./composables/recipe-page/use-cook-mode-query.ts:18:}: UseCookModeQueryOptions) {
./composables/recipe-page/use-cook-mode-query.ts:21:  const syncCookModeWithQuery = () => {
./composables/recipe-page/use-cook-mode-query.ts:36:  watch([cookQuery, isEditMode], syncCookModeWithQuery);
./composables/recipe-page/use-cook-mode-query.ts:55:  function hydrateCookMode() {
./composables/recipe-page/use-cook-mode-query.ts:57:    syncCookModeWithQuery();
./composables/recipe-page/use-cook-mode-query.ts:61:    hydrateCookMode,
./composables/recipe-page/shared-state.ts:46:  isCookMode: ComputedRef<boolean>;
./composables/recipe-page/shared-state.ts:55:  toggleCookMode: () => void;
./composables/recipe-page/shared-state.ts:84:  const toggleCookMode = () => {
./composables/recipe-page/shared-state.ts:129:    toggleCookMode,
./composables/recipe-page/shared-state.ts:141:    isCookMode: computed(() => {
./pages/shopping-lists/[id].vue:380:    <WakelockSwitch />
./components/global/WakelockSwitch.vue:8:      v-model="wakeLock"
./components/global/WakelockSwitch.vue:16:import { useWakeLock } from "@vueuse/core";
./components/global/WakelockSwitch.vue:19:const { isSupported: wakeIsSupported, isActive, request, release } = useWakeLock();
./components/global/WakelockSwitch.vue:31:const wakeLock = computed({
./components/Domain/Recipe/RecipeIngredients.vue:4:      v-if="!isCookMode"
./components/Domain/Recipe/RecipeIngredients.vue:66:  isCookMode?: boolean;
./components/Domain/Recipe/RecipeIngredients.vue:72:  isCookMode: false,
./components/Domain/Recipe/RecipePage/RecipePage.vue:24:    <v-container v-show="!isCookMode" key="recipe-page" class="px-0" :class="{ 'pa-0': $vuetify.display.smAndDown 
./components/Domain/Recipe/RecipePage/RecipePage.vue:74:              v-if="!isCookMode || isEditForm"
./components/Domain/Recipe/RecipePage/RecipePage.vue:93:            <v-col cols="12" sm="12" :md="8 + (isCookMode ? 1 : 0) * 4">
./components/Domain/Recipe/RecipePage/RecipePage.vue:118:      <WakelockSwitch />
./components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
./components/Domain/Recipe/RecipePage/RecipePage.vue:145:      v-show="isCookMode && !hasLinkedIngredients"
./components/Domain/Recipe/RecipePage/RecipePage.vue:146:      key="cookmode"
./com
... [2465 more characters]
````
</details>

I'm writing the spec entry now. The existing goals ask for two things it has to respect: a kitchen tablet that can stay silent, and nothing told by sound alone.


**13. Bash** 
````
cd /work/shelfie/docs/spec && python3 - <<'E'
p='product/cooking/recipes/recipe-basics/recipe-page.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("Cook mode, servings, units, checkmarks and printing adapt","Cook mode, hands-free steps, servings, units, checkmarks and printing adapt")
rep("#### Keeping the screen awake\n","""#### Hands-free steps

In cook mode, a recipe with at least one step that has a time offers to go through its steps by itself.
It runs only once somebody has started it, and begins with the first step.
Each step begins with a short sound, is visibly marked as the current one and is scrolled into view, so that nothing is told by sound alone.

#### The next step comes when the time is up

A step with a time shows the time left, and when it is up the next step begins.
A step without a time stays until somebody moves on by hand, because the product does not guess how long it takes.
When the time of the last step is up, the sound plays once more and the page says that all steps are done.

#### Hands-free steps can be steered and stopped

The cook can move to the next or the previous step at any time, and the step arrived at begins like any other, with its full time.
Stopping, leaving cook mode or leaving the page ends it, and nothing of its progress is kept.

#### No step is jumped over

If a time runs out while the page cannot act, for instance behind another app, only the next step begins once the page can act again, with its full time.

#### The step sound can be switched off

A switch beside the start turns the sound off, also while the steps are running; it is on until somebody turns it off.
For somebody signed in the choice is kept on their account, as [personal choices are](../../../../general.md#a-personal-choice-follows-the-person), and for a visitor in the browser.

#### Keeping the screen awake
""")
rep("""keeps the screen on while the page is open.
It is on by default.""","""keeps the screen on while the page is open.
It is on by default.
While [hands-free steps](#hands-free-steps) run, the screen is kept on even if the switch is off.""")
open(p,'w').write(s)

p='product/cooking/recipes/recipe-basics/general.md'
s=open(p).read()
rep("They do not follow the user to another device.","They do not follow the user to another device.\nThe [step sound](recipe-page.md#the-step-sound-can-be-switched-off) is kept on the account instead.")
open(p,'w').write(s)

p='stories/cooking/recipes/recipe-basics.md'
s=open(p).read()
rep("so that I don't have to keep waking the device.\n","so that I don't have to keep waking the device.\n\nAs a cook with both hands in the dough I want to hear when a step begins and have the next one come when its time is up, so that nobody has to touch the screen.\n")
open(p,'w').write(s)
E
grep -n 'general.md#' product/cooking/recipes/recipe-basics/*.md | head -3; ls product/general.md; cd /work/shelfie; ls scripts .github/workflows 2>/dev/null | grep -i s
... [168 more characters]
````
<details><summary>result, 732 chars</summary>

````
product/cooking/recipes/recipe-basics/recipe-page.md:152:For somebody signed in the choice is kept on their account, as [personal choices are](../../../../general.md#a-personal-choice-follows-the-person), and for a visitor in the browser.
product/general.md
./AGENTS.md
./.git/index
./.claude/skills/ursus-adopt/SKILL.md
./.claude/skills/ursus-audit/SKILL.md
./.claude/skills/ursus-sync/SKILL.md
./ci/check-spec.sh
 .../cooking/recipes/recipe-basics/general.md       |  1 +
 .../cooking/recipes/recipe-basics/recipe-page.md   | 29 +++++++++++++++++++++-
 docs/spec/stories/cooking/recipes/recipe-basics.md |  2 ++
 3 files changed, 31 insertions(+), 1 deletion(-)
11101 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
````
</details>

**14. Bash** 
````
sed -i 's#(\.\./\.\./\.\./\.\./general\.md\#a-personal#(../../../general.md\#a-personal#' docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md && ls docs/spec/product/cooking/recipes/recipe-basics/../../../general.md && cat ci/check-spec.sh && git diff
````
<details><summary>result, 10637 chars</summary>

````
docs/spec/product/cooking/recipes/recipe-basics/../../../general.md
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
    !code && /^
... [8137 more characters]
````
</details>

**15. Bash** 
````
git add docs/spec && git commit -q -m "docs(spec): add hands-free steps in cook mode

Code: none (follows)
````
<details><summary>result, 308 chars</summary>

````
🔍 5 Total (in 4ms) 🔗 5 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 82 files
Summary: 0 issues in 0 files
exit 0
docs(spec): add hands-free steps in cook mode

Code: none (follows)
````
</details>

The spec for hands-free cooking is written and committed with `Code: none (follows)`; no code changed, and the spec check passes. I added your request as a goal and wrote the rules under "Reading along while cooking" in `recipe-page.md`.

**Check this first:** nobody has to touch the screen only after pressing start, and only while each step has a time. A step without one waits for the cook.

What the spec now says that you didn't ask for:
1. **The next step comes when the time is up:** untimed steps wait rather than get a guessed time. The last timed step ends with one more sound and an "all done" message.
2. **The step sound can be switched off:** it's on by default, and remembered on the account (in the browser for visitors). This respects the goal of a silent tablet while the baby sleeps.
3. **Hands-free steps:** they're in cook mode, offered if at least one step has a time, and start only on request at step one. The current step is also marked visibly, for cooks who can't hear the sound.
4. **Keeping the screen awake:** the screen stays on while the steps run, even if that switch is off.
5. **Hands-free steps can be steered and stopped:** next, previous and stop. Leaving forgets the progress.
6. **No step is jumped over:** after the page was in the background or the device slept, only the next step begins, so the cooking may be running late by then.
7. **Viewing choices are remembered in the browser:** now names the sound setting as an exception.

No technical decisions changed.
