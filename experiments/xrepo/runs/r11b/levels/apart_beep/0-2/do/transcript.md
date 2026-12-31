# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -10 && git branch -a
````
<details><summary>result, 9720 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part. Follow the links that lead to something your change touches.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` and `stories/` a user would under
... [7220 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md stories/general.md stories/cooking/general.md stories/cooking/recipes/general.md stories/cooking/recipes/recipe-basics.md
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (40.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/d70a19f7-ee3f-4ead-88d5-f275e6399dc0/tool-results/b8emvtbsg.txt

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

**3. Bash** 
````
cat product/cooking/recipes/recipe-basics/recipe-page.md technical/web-app.md technical/code.md; ls -a . ; cat glossary.md; cat technical/translations.md technical/stored-data.md
````
<details><summary>result, 11915 chars</summary>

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
... [9415 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie && grep -rniE "cook ?mode|timer|sound|hands.?free|wake|screen (on|awake)|keep.*screen|cooking|duration|voice|speech" docs/spec | cut -c1-260
````
<details><summary>result, 10164 chars</summary>

````
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:236:Recording an older cooking adds the event and leaves the date.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:126:#### Comments hidden while editing and cooking
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:128:The comment section is not shown while the recipe is being edited or is in cook mode.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:1:# Viewing, editing and cooking from a recipe
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:37:Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the star
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:58:Comments are not shown in cook mode or in the editor.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:119:### Reading along while cooking
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:121:Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:123:#### Cook mode
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:125:Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:128:#### Keeping the screen awake
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:130:Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:192:### Rating and recording cooking
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:106:#### Durations in seconds are bounded
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:125:A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no duration; booleans, fractions and numbers sent as text are refused with 422.
docs/spec/product/cooking/recipes/recipe-basics/general.md:48:Sort order, compact cards, unit system, pri
... [7664 more characters]
````
</details>

**5. Bash** 
````
grep -rniE "cookMode|isCookMode|wakeLock|timer" frontend/app --include=*.vue --include=*.ts -l | head -30; grep -n "class RecipeStep\b" -A20 mealie/schema/recipe/recipe_step.py; cat mealie/db/models/recipe/instruction.py
````
<details><summary>result, 4848 chars</summary>

````
frontend/app/composables/use-auth-backend.ts
frontend/app/composables/__tests__/use-mealplan-scale.test.ts
frontend/app/composables/__tests__/use-query-filter-builder.test.ts
frontend/app/composables/__tests__/use-token-cookie.test.ts
frontend/app/composables/__tests__/use-auth-backend.test.ts
frontend/app/composables/__tests__/use-group-recipe-actions.test.ts
frontend/app/composables/use-mealplan-scale.ts
frontend/app/composables/use-token-cookie.ts
frontend/app/composables/recipe-page/use-cook-mode-query.test.ts
frontend/app/composables/recipe-page/use-cook-mode-query.ts
frontend/app/composables/recipe-page/shared-state.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-data.test.ts
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-data.ts
frontend/app/pages/shopping-lists/[id].vue
frontend/app/components/global/WakelockSwitch.vue
frontend/app/components/Domain/Recipe/RecipeIngredients.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageFooter.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageIngredientToolsView.vue
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts
frontend/app/types/components.d.ts
23:class RecipeStep(MealieModel):
24-    id: UUID | None = Field(default_factory=uuid4)
25-    title: str | None = ""  # This is the section title!!!
26-    summary: str | None = ""
27-    text: str
28-    ingredient_references: list[IngredientReferences] = []
29-    note_references: list[NoteReference] = []
30-    model_config = ConfigDict(from_attributes=True)
31-
32-    duration_seconds: int | None = Field(default=None, ge=1, le=2147483647, strict=True)
33-
34-    @field_validator("duration_seconds", mode="before")
35-    @classmethod
36-    def normalize_duration(cls, value: Any) -> Any:
37-        if isinstance(value, bool):
38-            raise ValueError("Duration must be a whole number of seconds, not a boolean")
39-        if value == 0:
40-            return None
41-        # JSON 1, 1.0 and 1e0 express the same whole number. Never round a fraction.
42-        if isinstance(value, float) and 1 <= value <= 2147483647 and value.is_integer():
43-            return int(value)
from sqlalchemy import ForeignKey, Integer, String, orm
from sqlalchemy.orm import Ma
... [2348 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md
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

**7. Bash** 
````
cat product/cooking/general.md
````
<details><summary>result, 11613 chars</summary>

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
... [9113 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md stories/general.md stories/cooking/general.md
````
<details><summary>result, 7651 chars</summary>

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
... [5151 more characters]
````
</details>

**9. Bash** 
````
cat stories/cooking/recipes/general.md stories/cooking/recipes/recipe-basics.md stories/accounts/users.md; sed -n 95,140p product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 13562 chars</summary>

````
# Stories: recipes

## Goals

### All of it

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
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

As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep w
... [11062 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/frontend/app && cat components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue | grep -niE "duration|cook|timer|audio|checked|toggle" | head -50; grep -rniE "durationSeconds|duration_seconds|new Audio|AudioContext" --include=*.vue --include=*.ts . | grep -v "lib/api/types" | head -20; cat composables/recipe-page/use-cook-mode-query.ts
````
<details><summary>result, 4686 chars</summary>

````
137:        v-if="!isCookMode"
143:        v-if="!isEditForm && !isCookMode"
147:        @click="toggleCookMode()"
152:        {{ $t("recipe.cook-mode") }}
223:            @click="toggleCollapseSection(index)"
248:              :class="[{ 'on-hover': isHovering }, { 'cursor-default': isEditForm }, isChecked(index)]"
251:              @click="toggleDisabled(index)"
253:              <v-card-title class="recipe-step-title pt-3" :class="!isChecked(index) ? 'pb-0' : 'pb-3'">
286:                    <CookTime :model-value="step.durationSeconds ?? null" :is-edit-mode="false" />
305:                                event: 'toggle-section',
349:                        @toggle-section="toggleShowTitle(step.id!)"
351:                        @preview-step="togglePreviewState(index)"
359:                      v-if="hasLinkedNotes(step) && !isCookMode"
375:                        v-show="isChecked(index)"
443:                  <CookTime
444:                    :model-value="step.durationSeconds ?? null"
446:                    @update:model-value="step.durationSeconds = $event"
453:                  v-if="!isChecked(index) && !isEditForm"
459:                        v-if="isCookMode && hasCookModeLinkedContent(step)"
473:                            :is-cook-mode="isCookMode"
498:                        v-if="isCookMode && hasCookModeLinkedContent(step) && $vuetify.display.smAndUp"
517:      v-if="!isCookMode"
536:import CookTime from "./CookTime.vue";
559:const { isCookMode, toggleCookMode, isEditForm } = usePageState(props.recipe.slug);
592:const showCookMode = ref(false);
600:    if (showCookMode.value === false && element.ingredientReferences && element.ingredientReferences.length > 0) {
601:      showCookMode.value = true;
612:function toggleDisabled(stepIndex: number) {
627:function isChecked(stepIndex: number) {
645:function toggleShowTitle(id?: string) {
707:function updateCookModeVisibility() {
708:  showCookMode.value = false;
710:    if (showCookMode.value === false && element.ingredientReferences && element.ingredientReferences.length > 0) {
711:      showCookMode.value = true;
732:  updateCookModeVisibility();
815:function hasCookModeLinkedContent(step: RecipeStep): boolean {
922:function togglePreviewState(index: number) {
928:function toggleCollapseSection(index: number) {
./lib/recipe/instruction-merge.test.ts:66:      step("b", { ingredientReferences: refs("i2"), noteReferences: refs("n2"), summary: "s", durationSeconds: 60 }),
./components/Domain/Recipe
... [2186 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && sed -n '/Writing Style/,+30p' CONTRIBUTING.md; wc -c docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md docs/spec/stories/cooking/recipes/recipe-basics.md
````
<details><summary>result, 2501 chars</summary>

````
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

 9489 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 4994 docs/spec/stories/cooking/recipes/recipe-basics.md
14483 tota
... [1 more characters]
````
</details>

**12. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("Cook mode, servings, units, checkmarks and printing adapt","Cook mode, guided cooking, servings, units, checkmarks and printing adapt")
rep("#### Keeping the screen awake\n", """#### Guided cooking starts only when the cook asks

In cook mode a Start button begins guided cooking, which leads through the steps one at a time, from the first.
It is off each time cook mode is opened, so the page makes no sound unless the cook presses Start.
The current step is marked and scrolled into view, with its linked ingredients where cook mode shows them.
The cook can pause and resume, go to the next or the previous step, and stop.
Stopping or leaving cook mode ends it, and nothing of it is saved.
Marking off steps does not change which step comes next.

#### Each step of guided cooking starts with a sound

A short sound plays whenever a step becomes the current one, whether by itself or by a button.
The screen shows every change that a sound announces.

#### The next step comes when the step's time is up

A step's time is the one entered for it in the recipe, and its remaining time is shown while it runs.
When the time is up, the next step starts by itself, and each step starts with its full time.
Pausing holds the remaining time.
A step without a time stays until the cook presses Next, and the screen says so.
When the time of the last step is up, the sound plays once more and the screen says that the last step is done.

#### Guided cooking passes no step unseen

The time goes on while the page is out of sight, for instance while another app is in front.
If it is up then, the next step starts when the cook is back at the page, so only one step is ever moved on.

#### Keeping the screen awake
""")
rep("It is on by default.\n","It is on by default.\nWhile [guided cooking](#guided-cooking-starts-only-when-the-cook-asks) runs and is not paused, the screen is kept on even if the switch is off.\n")
open(p,'w').write(s)
p='docs/spec/stories/cooking/recipes/recipe-basics.md'
s=open(p).read()
rep("so that I don't have to keep waking the device.\n","so that I don't have to keep waking the device.\n\nAs a cook with dough on my hands, I want the recipe to take me from step to step by itself, so that I can follow it without touching the screen.\n")
open(p,'w').write(s)
EOF
git diff; wc -c docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md; grep -rniE "keep(s|ing)? the screen|screen (awake|on)|cook mode" docs/spec
````
<details><summary>result, 6358 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
index 63a9b28..f81bf30 100644
--- a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
@@ -118,17 +118,45 @@ In the editor, Copy puts an image tag for the file on the clipboard.
 
 ### Reading along while cooking
 
-Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.
+Cook mode, guided cooking, servings, units, checkmarks and printing adapt the recipe to the person using it.
 
 #### Cook mode
 
 Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
 If any step has linked ingredients, it shows one column of steps with their ingredients, followed by the ingredients linked to no step.
 
+#### Guided cooking starts only when the cook asks
+
+In cook mode a Start button begins guided cooking, which leads through the steps one at a time, from the first.
+It is off each time cook mode is opened, so the page makes no sound unless the cook presses Start.
+The current step is marked and scrolled into view, with its linked ingredients where cook mode shows them.
+The cook can pause and resume, go to the next or the previous step, and stop.
+Stopping or leaving cook mode ends it, and nothing of it is saved.
+Marking off steps does not change which step comes next.
+
+#### Each step of guided cooking starts with a sound
+
+A short sound plays whenever a step becomes the current one, whether by itself or by a button.
+The screen shows every change that a sound announces.
+
+#### The next step comes when the step's time is up
+
+A step's time is the one entered for it in the recipe, and its remaining time is shown while it runs.
+When the time is up, the next step starts by itself, and each step starts with its full time.
+Pausing holds the remaining time.
+A step without a time stays until the cook presses Next, and the screen says so.
+When the time of the last step is up, the sound plays once more and the screen says that the last step is done.
+
+#### Guided cooking passes no step unseen
+
+The time goes on while the page is out of sight, for instance while another app is in front.
+If it is up then, the next step starts when the cook is back at the page, so only one step is ever moved on.
+
 #### Keeping the screen awake
 
 Where the browser supports it, a switch on
... [3858 more characters]
````
</details>

I've written the spec text for guided cooking, and I'm now checking it against the other entries before I commit.


**13. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: add guided cooking to the spec

The cook starts guided cooking in cook mode. Each step starts with a sound.
The next step starts when the time of the current step is up.

Code: none (follows)
EOF
git status --short; git log --stat -1
````
<details><summary>result, 595 chars</summary>

````
commit 5954597924f5447103748aa4967362c36b3b6aac
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:51:03 2026 +0000

    docs: add guided cooking to the spec
    
    The cook starts guided cooking in cook mode. Each step starts with a sound.
    The next step starts when the time of the current step is up.
    
    Code: none (follows)

 .../cooking/recipes/recipe-basics/recipe-page.md   | 30 +++++++++++++++++++++-
 docs/spec/stories/cooking/recipes/recipe-basics.md |  2 ++
 2 files changed, 31 insertions(+), 1 deletion(-)
````
</details>

I wrote guided cooking into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Check this against two existing goals.** A parent wants the kitchen tablet to stay silent while the baby sleeps, and a user who is hard of hearing wants nothing told by sound alone. So the spec keeps the sound off until the cook presses Start, and shows each change on screen too. There is no mute, so whoever needs silence also goes without the automatic steps.

Added beyond your request, most consequential first:
1. *Guided cooking starts only when the cook asks:* one tap on Start in cook mode each time, and the choice isn't remembered.
2. *The next step comes when the step's time is up:* a step without a time waits for Next, so **"no touching" only holds for recipes whose steps all have times**.
3. *Keeping the screen awake:* while guided cooking runs and isn't paused, the screen stays on even if the switch is off.
4. *Guided cooking starts only when the cook asks:* the cook can also pause, go back, skip ahead and stop.
5. *Guided cooking passes no step unseen:* if time runs out while the page is out of sight, the next step waits for the cook's return.
6. *The next step comes…:* after the last step's time, the sound plays once more and the screen says it's done.

No decisions changed. I also added one goal under *Viewing, editing and cooking from a recipe*, about following a recipe without touching the screen. I didn't add `open.md`, since none of this blocks the code; change any of these points in the spec if you want something else.
