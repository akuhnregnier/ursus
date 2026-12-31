# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -8 && git branch -a
````
<details><summary>result, 9303 chars</summary>

````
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. This prints them all; if it is cut off, print them folder by folder: `find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +`
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as i
... [6803 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/recipe-page.md; ls ../spec/technical; cat technical/web-app.md technical/code.md; ls open.md glossary.md 2>&1
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
A name that a person gave is taken as 
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +
````
<details><summary>result, 2130 chars</summary>

````
<persisted-output>
Output too large (47.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/55f1ffef-b8c2-4b7b-839d-3dd112f8c0df/tool-results/b0wnvsls1.txt

Preview (start and end):
## Goals
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
[… 45.9KB omitted …]
As a teenager I want what guards my account to stay unknown even to whoever looks after the installation, so that nobody in the family can pose as me.
As somebody who has connected other gadgets to my account I want none of them to be able to take it over, so that a lost or borrowed gadget doesn't cost me my place in the household.
## Goals
Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.
As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.
As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.
## Goals
A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/shelfie && grep -rniE "cook mode|cook-mode|cooking mode|timer|sound|wake ?lock|screen (on|awake)|step" docs/spec | cut -c1-260; grep -rniE "cookmode|cook-mode|wakelock|timer|new Audio" frontend/app --include=*.vue --include=*.ts -l | head -30; grep -rn "totalTime\|performTime\|duration\|time" mealie/schema/recipe/recipe_step.py mealie/db/models/recipe/instruction.py; cat mealie/schema/recipe/recipe_step.py
````
<details><summary>result, 18675 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:7:As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:144:The comment section is not shown while the recipe is being edited or is in cook mode.
docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:23:Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:28:Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:44:The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:53:Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the star
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:74:Comments are not shown in cook mode or in the editor.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:115:#### Linking ingredients and notes to a step
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:117:A dialog lists ingredients not yet linked apart from those linked to other steps, grouped by ingredient section, plus the notes.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:118:Auto ticks ingredients recognised in the step's text, and Next step saves and moves on.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:120:#### Images dropped into a step
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:122:An image file, or an image address dragged from another page, is attached to the recipe as a file and embedded at the end of the step.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:137:Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:139:#### Cook mode
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:141:Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
docs/sp
... [16175 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md"
}
````
<details><summary>result, 11292 chars</summary>

````
1	# Viewing, editing and cooking from a recipe
2	
3	## Goals
4	
5	As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.
6	
7	As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.
8	
9	As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.
10	
11	As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.
12	
13	As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.
14	
15	As a parent, I want to note that we made a dish and how it went, so that next time I remember what to do differently.
16	
17	As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.
18	
19	## Rules
20	
21	### Visitors get a read-only view
22	
23	Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
24	On the recipe page their menu offers only printing and print preferences.
25	
26	### Adapting a recipe for reading never changes it
27	
28	Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
29	Nothing of it is saved to the recipe.
30	
31	### Unsaved edits are not dropped silently
32	
33	Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
34	While the editor is open, the browser also warns before reloading or closing the tab.
35	
36	### Quantities stay as written until the reader opts in
37	
38	Unit conversion is off by default and nothing is inferred from the reader's language.
39	
40	Why: Guessing wrong would silently rewrite every quantity on the page.
41	
42	### The recipe page
43	
44	The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
45	
46	#### Edit is offered to those who may change the recipe
47	
48	The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
49	While that household's prefe
... [8792 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} + > /tmp/goals.txt; wc -c /tmp/goals.txt; head -c 24000 /tmp/goals.txt
````
<details><summary>result, 24021 chars</summary>

````
48903 /tmp/goals.txt
## Goals
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.
As a cook I want to drop a label we have stopped using without losing any dish, so that the choices stay short and clear.
As a shopper thinking about a new appliance I want to see which recipes call for it, so that I can judge whether it is worth buying.
## Goals
As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.
As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
As a cook in a rut I want to bring up well-liked dishes we have not made for a long while, so that old favourites come back into rotation.
As a cook I want to send somebody in my household the very search I am looking at, so that we can choose from the same shortlist.
As a teenager who cannot decide I want to be shown the matching dishes in a surprising order, so that I try something I would have scrolled past.
As somebody who connects another system I want to ask for exactly the recipes that meet my conditions and be told when I have asked wrongly, so that I never act on a misleading answer.
## Goals
As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
As a flatmate I want to look through the collections of the others without being able to spoil them, so that I can borrow their ideas safely.
As a cook I want to put the collections we reach for most at the top, so that they are at hand when we are hungry.
As a grandchild I want to turn a family collection into a document, so that I can give it to a grandparent who prefers paper.
As a host I want to put the dishes of a collection in the order in which I serve them, so that it reads like a menu.
As a cook with a public side I want to show a chosen collection to the world while keeping private d
... [21521 more characters]
````
</details>

**7. Bash** 
````
tail -c +24001 /tmp/goals.txt
````
<details><summary>result, 24902 chars</summary>

````
s from the same shelf appear together.
As a cook who cleaned up too eagerly I want to bring back the ready-made entries I deleted, so that I don't have to remember and retype them.
## Goals
As a cook for somebody with an allergy I want to note what can stand in for an ingredient, so that whoever cooks knows a safe swap.
As a household administrator I want only trusted members to change the shared words, so that one careless edit doesn't upset everybody's recipes.
As a member of another household in our group I want to mark what my own kitchen holds, so that my shopping isn't decided by somebody else's cupboard.
As somebody who connects a pantry tracker I want to keep its ingredients and ours in step, so that I don't maintain the same information twice.
As a curious cook I want to see how often we use an ingredient, so that I can find something to do with it or decide it can go.
As a shopper I want to group ingredients under coloured headings of my own choosing, so that I recognise at a glance where to look.
## Goals
As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.
As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.
As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.
## Goals
As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.
As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.
As a parent with a child on one arm I want to tick things off with one quick movement and take back a slip, so that I can shop with a hand full.
As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.
As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.
As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.
As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.
## Goals
As a cook I want t
... [22402 more characters]
````
</details>

**8. Bash** 
````
cat technical/web-app.md technical/code.md
````
<details><summary>result, 1386 chars</summary>

````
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
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
````
</details>

**9. Bash** 
````
sed -n 1,200p product/general.md | tail -n +60; cat product/cooking/general.md
````
<details><summary>result, 19653 chars</summary>

````
#### A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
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

#### 
... [17153 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/recipes/recipe-basics/general.md; sed -n 130,160p product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 120,140p product/cooking/recipes/importing/ai-imports-and-providers.md
````
<details><summary>result, 6572 chars</summary>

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
... [4072 more characters]
````
</details>

**11. Bash** 
````
cat product/cooking/recipes/general.md; ls /work/shelfie/docs/spec/../../.github/workflows | head -30
````
<details><summary>result, 3774 chars</summary>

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
... [1274 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/frontend/app && cat composables/recipe-page/use-cook-mode-query.ts components/global/WakelockSwitch.vue; cat components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue | grep -niE "cook|duration|wake|checked|disabled" | head -60; grep -niE "cook|wake" components/Domain/Recipe/RecipePage/RecipePage.vue
````
<details><summary>result, 6719 chars</summary>

````
import { ref, watch, type ComputedRef, type WritableComputedRef } from "vue";
import { PageMode } from "./shared-state";

export type BooleanString = "true" | "false" | "";

interface UseCookModeQueryOptions {
  cookQuery: WritableComputedRef<BooleanString | undefined>;
  isEditMode: ComputedRef<boolean>;
  pageMode: ComputedRef<PageMode>;
  setMode: (mode: PageMode) => void;
}

export function useCookModeQuery({
  cookQuery,
  isEditMode,
  pageMode,
  setMode,
}: UseCookModeQueryOptions) {
  const hasHydrated = ref(false);

  const syncCookModeWithQuery = () => {
    if (!hasHydrated.value || isEditMode.value) {
      return;
    }

    if (cookQuery.value === "true" && pageMode.value !== PageMode.COOK) {
      setMode(PageMode.COOK);
      return;
    }

    if (cookQuery.value !== "true" && pageMode.value === PageMode.COOK) {
      setMode(PageMode.VIEW);
    }
  };

  watch([cookQuery, isEditMode], syncCookModeWithQuery);

  watch(pageMode, (mode, previousMode) => {
    if (!hasHydrated.value) {
      return;
    }

    if (mode === PageMode.COOK) {
      if (cookQuery.value !== "true") {
        cookQuery.value = "true";
      }
      return;
    }

    if (mode === PageMode.VIEW && (cookQuery.value || previousMode === PageMode.COOK)) {
      cookQuery.value = undefined;
    }
  });

  function hydrateCookMode() {
    hasHydrated.value = true;
    syncCookModeWithQuery();
  }

  return {
    hydrateCookMode,
  };
}
<template>
  <div
    v-if="wakeIsSupported"
    class="d-print-none d-flex px-2"
    :class="$vuetify.display.smAndDown ? 'justify-center' : 'justify-end'"
  >
    <v-switch
      v-model="wakeLock"
      color="primary"
      :label="$t('recipe.screen-awake')"
    />
  </div>
</template>

<script setup lang="ts">
import { useWakeLock } from "@vueuse/core";
import { useUserExperiencePreferences } from "~/composables/use-users/preferences";

const { isSupported: wakeIsSupported, isActive, request, release } = useWakeLock();
const userExperiencePreferences = useUserExperiencePreferences();

function handleLock() {
  if (userExperiencePreferences.value.lockScreen) {
    lockScreen();
  }
  else {
    unlockScreen();
  }
}

const wakeLock = computed({
  get: () => userExperiencePreferences.value.lockScreen,
  set: () => {
    userExperiencePreferences.value.lockScreen = !userExperiencePreferences.value.lockScreen;
    handleLock();
  },
});
async function lockScreen() {
  if (wakeIsSupported) {
    console.debug("Wake Lock Requested");
    aw
... [4219 more characters]
````
</details>

Writing the spec now. Two existing goals bear on the sound: the silent kitchen tablet, and nothing told by sound alone. The new entries have to satisfy both.


**13. Bash** 
````
cd /work/shelfie && python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)

rep("""## Rules

### Visitors get""", """As a cook with both hands in the dough, I want the recipe to move on by itself and let me know, so that I don't have to touch the screen.

## Rules

### Visitors get""")

rep("""#### Keeping the screen awake
""", """#### Cooking hands-free

A Start button in cook mode begins cooking hands-free at the first step; opening cook mode alone starts nothing.
One step at a time is the current one: it is marked and scrolled into view.
Each step that becomes current starts with a sound.

#### The next step comes when the time is up

A current step with a [time](writing-and-deleting.md#length-of-a-step) shows how much of it is left, and when it is up the next step becomes current.
A step without a time stays current until the cook moves on; no time is guessed for it.
When the time of the last step is up, a sound and a message on the screen say so.

#### The cook can still step in

Next and Back make the neighbouring step current, which starts it anew, with its sound and its full time.
Stop ends cooking hands-free, and so does leaving cook mode.

#### The sound can be switched off

A switch beside the Start button, on by default, turns the sounds off, also while cooking hands-free.
Without sound the steps move on in the same way, and everything a sound tells is also seen on the screen.

#### Keeping the screen awake
""")

rep("""Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
It is on by default.
""", """Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
It is on by default.
While [cooking hands-free](#cooking-hands-free), the screen stays on even if the switch is off.
""")
open(p,'w').write(s)

p='docs/spec/product/cooking/recipes/recipe-basics/general.md'
s=open(p).read()
rep("keeping the screen awake and the last search","keeping the screen awake, the [sound of hands-free cooking](recipe-page.md#the-sound-can-be-switched-off) and the last search")
open(p,'w').write(s)
EOF
wc -c docs/spec/product/cooking/recipes/recipe-basics/{recipe-page,general}.md; git diff --stat; grep -rniE "cook mode|screen (on|awake)" docs/spec/product | grep -v "recipe-basics/recipe-page.md"
git commit -qam "docs(spec): cooking hands-free with a sound per step and timed advance

Code: none (follows)
````
<details><summary>result, 1585 chars</summary>

````
11763 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 4324 docs/spec/product/cooking/recipes/recipe-basics/general.md
16087 total
 .../cooking/recipes/recipe-basics/general.md       |  2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   | 25 ++++++++++++++++++++++
 2 files changed, 26 insertions(+), 1 deletion(-)
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:144:The comment section is not shown while the recipe is being edited or is in cook mode.
docs/spec/product/cooking/recipes/recipe-basics/general.md:58:Sort order, compact cards, unit system, print preferences, keeping the screen awake, the [sound of hands-free cooking](recipe-page.md#the-sound-can-be-switched-off) and the last search are stored in the browser, not in the account.
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md:271:Only ingredients whose unit has a standard measure from the other system are converted, on screen only, and the choice is remembered in the browser.
docs/spec/product/cooking/shopping-lists/web-app-pages.md:165:#### Keeping the screen awake
commit 263a752204fc92c949aff709984f8744c702f15a
Author: Dev <dev@localhost>
Date:   Thu Dec 31 16:04:13 2026 +0000

    docs(spec): cooking hands-free with a sound per step and timed advance
    
    Code: none (follows)

 .../cooking/recipes/recipe-basics/general.md       |  2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   | 25 ++++++++++++++++++++++
 2 files changed, 26 insertions(+), 1 deletion(-)
````
</details>

I wrote hands-free cooking into the spec and committed it on this branch with `Code: none (follows)`. There is no code yet.

These are the things in it that you didn't ask for, most important first:

1. **The next step comes when the time is up:** a step without a time waits for Next, so those recipes still need a touch.
2. **Cooking hands-free:** it begins with a Start button in cook mode, so one touch is needed and opening cook mode alone starts nothing.
3. **The sound can be switched off:** the switch is on by default, remembered in the browser, and everything a sound tells is also on screen.
4. **The next step comes when the time is up:** the time left is shown, and the last step ends with a sound and a message.
5. **The cook can still step in:** Next and Back restart a step with its full time, and Stop or leaving cook mode ends it. There is no pause.
6. **Keeping the screen awake:** while cooking hands-free, the screen stays on even if that switch is off.
7. **Goals:** I added one for the cook with both hands in the dough.

No decisions changed.

**Goals your request runs against:** one asks for a silent kitchen tablet while a baby sleeps, and another for nothing to be told by sound alone. The sound switch and the on-screen signals are there to meet both. If the sound should instead be off until someone turns it on, change that in "The sound can be switched off".

**Before the code session:** check point 1. If steps without a time should also move on by themselves, the spec needs to say after how long. The Start button also helps with sound, since browsers generally block it until someone has touched the page.
