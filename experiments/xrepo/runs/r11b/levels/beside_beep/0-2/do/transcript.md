# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && git branch -a && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7035 chars</summary>

````
On branch change
nothing to commit, working tree clean
e74d2fe Start
* change
  main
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
- **Appendix:** every file may end with `## Appendix`, fo
... [4535 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && ls CONTRIBUTING.md && for f in $(find docs/spec/product docs/spec/technical -type f); do echo "=== $f"; grep -nE '^#{1,4} |As (a|an) ' $f; done
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (135.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/b8f43cae-8724-4a65-9a63-663bba92ad65/tool-results/b4vl9faox.txt

Preview (first 2KB):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 10448 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 12401 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 docs/spec/product/cooking/recipes/recipe-basics/general.md
  7440 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
 10362 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 docs/spec/product/cooking/recipes/importing/general.md
  3466 docs/spec/product/cooking/recipes/general.md
  8859 docs/spec/product/cooking/households/members-and-invitations.md
  8558 docs/spec/product/cooking/households/preferences-and-profile.md
 15671 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
  1559 docs/spec/product/cooking/households/general.md
  4300 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 14594 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && ls; cat product/general*.md product/cooking/general*.md product/cooking/recipes/general*.md product/cooking/recipes/recipe-basics/general*.md; ls -R product technical
````
<details><summary>result, 2109 chars</summary>

````
<persisted-output>
Output too large (37.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/b8f43cae-8724-4a65-9a63-663bba92ad65/tool-results/bn3gjdi95.txt

Preview (first 2KB):
README.md
product
technical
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
cat product/cooking/recipes/recipe-basics/recipe-page.md; grep -rniE 'cook mode|cooking mode|step|timer|sound|screen (on|awake|stay)|hands|touch' product technical glossary.md | grep -v 'recipe-page.md' 
````
<details><summary>result, 24997 chars</summary>

````
# Viewing, editing and cooking from a recipe

## Goals

As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.

As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.

As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.

As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.

As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.

As a parent, I want to note that we made a dish and how it went, so that next time I remember what to do differently.

As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.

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

Adding edit=true or parse=tr
... [22497 more characters]
````
</details>

**5. Bash** 
````
cat product/general*.md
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

**6. Bash** 
````
cat product/cooking/general*.md
````
<details><summary>result, 12125 chars</summary>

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
... [9625 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/recipes/general*.md product/cooking/recipes/recipe-basics/general*.md
````
<details><summary>result, 7708 chars</summary>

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
... [5208 more characters]
````
</details>

**8. Bash** 
````
cat technical/general*.md; ls technical; cat technical/*recipe* technical/*frontend* technical/*web* 2>/dev/null; sed -n 120,175p product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 120,145p product/cooking/recipes/importing/ai-imports-and-providers.md; sed -n 1,40p product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 7083 chars</summary>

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

In a recipe body, null lists count as empty, null servings and yield quantity as 0, and numbers given for yield or time texts become text.
Ingredients may be a list of plain strings, which become note lines, and tags, categories and tools may be lists of names.

Why: The same draft shape is built by scrapers, importers and migrations and sent by clients, so every field is optional.

#### Durations in seconds are bounded

totalTimeSeconds, prepTimeSeconds and performTimeSeconds are whole numbers from 0 to 2147483647; anything outside is refused with 422.

Why: This is the largest integer PostgreSQL holds; SQLite would take more, which would break moving the data to PostgreSQL.

#### Extras are kept as they were written

A recipe's extras are free key-value data of the user.
An import of a Mealie export copies them unchanged, also where they contain keys such as a group or household id.

Why: They are user data; rewriting ids inside them would add keys to what the user stored.

#### cookTime is read as performTime

A body from an older client or export that has cookTime and no perform time, neither as text nor in seconds, has it stored as performTime.

#### Length of a step

A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no duration; booleans, fractions and numbers sent as text are refused with 422.

#### Numbering of a taken n
... [4583 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && grep -rnE 'durationSeconds|duration_seconds|cookMode|isCookMode|wakeLock|useWakeLock|new Audio|AudioContext' frontend/app mealie --include=*.vue --include=*.ts --include=*.py | grep -vE 'lib/api/types|lang/' | head -50; ls .github/workflows | head -30; ls docs/spec/open.md dev 2>&1; grep -rn 'spec' .github/workflows | head
````
<details><summary>result, 6638 chars</summary>

````
frontend/app/composables/recipe-page/shared-state.ts:46:  isCookMode: ComputedRef<boolean>;
frontend/app/composables/recipe-page/shared-state.ts:141:    isCookMode: computed(() => {
frontend/app/lib/recipe/instruction-merge.test.ts:66:      step("b", { ingredientReferences: refs("i2"), noteReferences: refs("n2"), summary: "s", durationSeconds: 60 }),
frontend/app/components/global/WakelockSwitch.vue:8:      v-model="wakeLock"
frontend/app/components/global/WakelockSwitch.vue:16:import { useWakeLock } from "@vueuse/core";
frontend/app/components/global/WakelockSwitch.vue:19:const { isSupported: wakeIsSupported, isActive, request, release } = useWakeLock();
frontend/app/components/global/WakelockSwitch.vue:31:const wakeLock = computed({
frontend/app/components/Domain/Recipe/RecipeIngredients.vue:4:      v-if="!isCookMode"
frontend/app/components/Domain/Recipe/RecipeIngredients.vue:66:  isCookMode?: boolean;
frontend/app/components/Domain/Recipe/RecipeIngredients.vue:72:  isCookMode: false,
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:24:    <v-container v-show="!isCookMode" key="recipe-page" class="px-0" :class="{ 'pa-0': $vuetify.display.smAndDown }">
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:74:              v-if="!isCookMode || isEditForm"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:93:            <v-col cols="12" sm="12" :md="8 + (isCookMode ? 1 : 0) * 4">
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:145:      v-show="isCookMode && !hasLinkedIngredients"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:160:            :is-cook-mode="isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:186:    <v-sheet v-show="isCookMode && hasLinkedIngredients">
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:206:            :is-cook-mode="isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:213:      v-if="isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:280:const { pageMode, setMode, isEditForm, isEditJSON, isCookMode, isEditMode, isParsing, toggleCookMode, toggleIsParsing }
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:540:      return { id: uuid4(), text: step, title: "", summary: "", ingredientReferences: [], noteReferences: [], durationSec
... [4138 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/frontend/app/components && cat global/WakelockSwitch.vue; grep -rn 'WakelockSwitch' . ; sed -n 1,60p Domain/Recipe/RecipePage/RecipePage.vue; sed -n 140,235p Domain/Recipe/RecipePage/RecipePage.vue; sed -n 255,300p Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue; grep -n 'disabledSteps\|toggleDisabled\|collapse' Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue | head -20
````
<details><summary>result, 10028 chars</summary>

````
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
    await request("screen");
  }
}
async function unlockScreen() {
  if (wakeIsSupported || isActive.value) {
    console.debug("Wake Lock Released");
    await release();
  }
}
onMounted(() => handleLock());
onUnmounted(() => unlockScreen());
</script>
./Domain/Recipe/RecipePage/RecipePage.vue:118:      <WakelockSwitch />
<template>
  <div>
    <BaseDialog
      v-model="discardDialog"
      bottom-sheet
      :title="$t('general.discard-changes')"
      color="warning"
      :icon="$globals.icons.alertCircle"
      can-confirm
      @confirm="confirmDiscard"
      @cancel="cancelDiscard"
    >
      <v-card-text>
        {{ $t("general.discard-changes-description") }}
      </v-card-text>
    </BaseDialog>
    <RecipePageParseDialog
      :model-value="isParsing"
      :ingredients="recipe.recipeIngredient"
      :width="$vuetify.display.smAndDown ? '100%' : '80%'"
      @update:model-value="toggleIsParsing"
      @save="saveParsedIngredients"
    />
    <v-container v-show="!isCookMode" key="recipe-page" class="px-0" :class="{ 'pa-0': $vuetify.display.smAndDown }">
      <v-card flat class="d-print-none">
        <RecipePageHeader
          ref="recipeToolbar"
          :recipe="recipe"
          :recipe-scale="scale"
          :landscape="landscape"
          @save="saveRecipe"
          @delete="deleteRecipe"
          @close="closeEditor"
        />
        <RecipeJsonEditor
          v-if="isEditJSON"
          v-model="
... [7528 more characters]
````
</details>

I've read the spec's general rules and the current cook mode code. I'm writing the new entry into the recipe page's spec now.


**11. Bash** 
````
cd /work/shelfie && python3 - <<'E'
p="docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md"
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("## Rules\n","As a cook with both hands in the dough, I want to hear when the next step is due and find it in front of me, so that I can cook through a recipe without touching the screen.\n\n## Rules\n")
rep("#### Keeping the screen awake\n","""#### Steps that follow by themselves

In cook mode the reader can have the steps follow by themselves.
This is off until the reader starts it with a tap, each time anew, so opening a recipe or cook mode makes no sound.
It begins with the first step that is not marked off.
Each step, that one included, starts with a sound, and is highlighted and scrolled into view, so nothing is told by sound alone.
When the step's time is up, the next step that is not marked off starts.
A step without a time stays until the reader marks it off, and marking off the current step before its time moves on at once.
After the last step it ends, without a further sound.
The reader can stop it at any time, and leaving cook mode stops it.

#### Keeping the screen awake
""")
rep("It is on by default.\n","It is on by default.\nWhile [steps follow by themselves](#steps-that-follow-by-themselves), the screen is kept on also if the switch is off, and the switch stays as the reader set it.\n")
open(p,"w").write(s)
E
git diff; grep -n -A15 -i 'writing style' CONTRIBUTING.md
````
<details><summary>result, 3551 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
index 8c0a3ac..3796bc5 100644
--- a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
@@ -16,6 +16,8 @@ As a parent, I want to note that we made a dish and how it went, so that next ti
 
 As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.
 
+As a cook with both hands in the dough, I want to hear when the next step is due and find it in front of me, so that I can cook through a recipe without touching the screen.
+
 ## Rules
 
 ### Visitors get a read-only view
@@ -141,10 +143,22 @@ Cook mode, servings, units, checkmarks and printing adapt the recipe to the pers
 Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
 If any step has linked ingredients, it shows one column of steps with their ingredients, followed by the ingredients linked to no step.
 
+#### Steps that follow by themselves
+
+In cook mode the reader can have the steps follow by themselves.
+This is off until the reader starts it with a tap, each time anew, so opening a recipe or cook mode makes no sound.
+It begins with the first step that is not marked off.
+Each step, that one included, starts with a sound, and is highlighted and scrolled into view, so nothing is told by sound alone.
+When the step's time is up, the next step that is not marked off starts.
+A step without a time stays until the reader marks it off, and marking off the current step before its time moves on at once.
+After the last step it ends, without a further sound.
+The reader can stop it at any time, and leaving cook mode stops it.
+
 #### Keeping the screen awake
 
 Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
 It is on by default.
+While [steps follow by themselves](#steps-that-follow-by-themselves), the screen is kept on also if the switch is off, and the switch stays as the reader set it.
 
 #### Ticked ingredients last for the browser session
 
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume tha
... [1051 more characters]
````
</details>

**12. Bash** 
````
git commit -qam "docs(spec): add steps that follow by themselves in cook mode

The reader starts this mode. Each step starts with a sound. The next
step starts when the time of the current step is complete.

Code: none (follows)
````
<details><summary>result, 583 chars</summary>

````
On branch change
nothing to commit, working tree clean
commit 1ab3f9e4c6f7b60e1e681f479c0d77b188542963
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:50:36 2026 +0000

    docs(spec): add steps that follow by themselves in cook mode
    
    The reader starts this mode. Each step starts with a sound. The next
    step starts when the time of the current step is complete.
    
    Code: none (follows)

 .../product/cooking/recipes/recipe-basics/recipe-page.md   | 14 ++++++++++++++
 1 file changed, 14 insertions(+)
````
</details>

I added the feature to the spec and committed it on this branch with `Code: none (follows)`. No code changed. The new text is in `docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md`, with one new goal and these rules.

**One goal to weigh it against:** the mother who wants the kitchen tablet silent while the baby sleeps. Cooking stays silent unless someone starts this mode, but then she can't have the steps move on without sound. If she should, say so and the spec needs a mute option.

What the spec now says that you didn't ask for:

1. *Steps that follow by themselves:* a step with no time set waits until the reader marks it off, so such recipes still need touches.
2. *Steps that follow by themselves:* it's only in cook mode and needs one tap to start every time (browsers generally block sound before a tap).
3. *Keeping the screen awake:* while it runs, the screen stays on even if the switch is off, where the browser supports that.
4. *Steps that follow by themselves:* after the last step it ends with no sound, so nothing announces that the last step's time is up.
5. *Steps that follow by themselves:* the new step is also highlighted and scrolled into view, for anyone who can't hear the sound.
6. *Steps that follow by themselves:* marked-off steps are skipped, and marking off the current step moves on early.
7. *Steps that follow by themselves:* the reader can stop it at any time, and leaving cook mode stops it.

No decisions changed.

The first and fourth are the ones I'd check before the code is written. For steps with no time, the alternative is a default waiting time, which would be a guess about the cooking.
