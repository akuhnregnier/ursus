# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7230 chars</summary>

````
On branch change
nothing to commit, working tree clean
fc3df5f Start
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
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && ls ..; cat product/general*.md stories/general*.md technical/general*.md 2>/dev/null; [ -f glossary.md ] && cat glossary.md; grep -rniE "cook|step|timer|sound|wake|screen" --include=*.md . | cut -c1-220
````
<details><summary>result, 1967 chars</summary>

````
<persisted-output>
Output too large (91.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/c09b6788-542e-4dd0-b89f-7a81885a10e8/tool-results/b03ymqsd9.txt

Preview (start and end):
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 89.5KB omitted …]
./stories/accounts/administration.md:53:As an administrator I want to remove the account of somebody who has left without losing the dishes they wrote down, so that the rest of us can still cook them.
./stories/accounts/administration.md:69:As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.
./stories/accounts/administration.md:71:As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.
./stories/accounts/administration.md:73:As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.
./stories/general.md:11:As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its w
./README.md:14:1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
./README.md:18:5. None of these: leave it to the code, such as names, files, structure and steps.
</persisted-output>
````
</details>

**3. Bash** 
````
ls -R . 
````
<details><summary>result, 2341 chars</summary>

````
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
meal-plan
public-access
recipes
shopping-lists

./product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

./product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

./product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

./stories:
accounts
cooking
general.md

./stories/accounts:
administration.md
general.md
users.md

./stories/cooking:
foods-units-labels.md
general.md
households.md
meal-plan.md
public-access.md
recipes
shopping-lists.md

./stories/cooking/recipes:
comments-ratings-sharing.md
cookbooks-organizers.md
general.md
importing.md
recipe-basics.md

./technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
````
</details>

**4. Bash** 
````
cat product/general*.md stories/general*.md; ls glossary.md && cat glossary.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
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

**5. Bash** 
````
grep -rniE "cook.?mode|cooking (mode|view)|step|timer|sound|awake|screen|hands|touch" product stories technical glossary.md | cut -c1-260
````
<details><summary>result, 20457 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/query-filters.md:175:Why: The builder hands on a filter only when every row can be written into it.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:175:Dragging a cookbook by its handle, after a short press on touch screens, saves the new order immediately and renumbers the household's positions from zero.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:207:The page's edit dialog works on the shown cookbook itself, so a name or description typed and then cancelled stays on screen until the page is loaded again, without being saved.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:93:#### What a change cannot touch
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:On small screens the date stands at the top and the subject below; an image that fails to load is hidden.
product/cooking/recipes/comments-ratings-sharing/comments.md:128:The comment section is not shown while the recipe is being edited or is in cook mode.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:7:Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:118:Stars preview the value under the pointer only on devices with a mouse or similar; on touch devices they show the stored value.
product/cooking/recipes/recipe-basics/recipe-page.md:12:Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
product/cooking/recipes/recipe-basics/recipe-page.md:28:The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
product/cooking/recipes/recipe-basics/recipe-page.md:37:Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale
product/cooking/recipes/recipe-basics/recipe-page.md:58:Comments are not shown in cook mode or in the editor.
product/cooking/recipes/recipe-basics/recipe-page.md:99:#### Linking ingredients and notes to a step
product/cooking/recipes/recipe-basics/recipe-page.md:101:A dialog lists ingredients not yet linked apart from those linked to other steps, grouped by ingredient section, plus the notes.
product/cooking/recipes/recipe-basics/recipe
... [17957 more characters]
````
</details>

**6. Bash** 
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

**7. Bash** 
````
cat product/cooking/recipes/recipe-basics/general.md stories/cooking/recipes/recipe-basics.md stories/cooking/recipes/general.md stories/cooking/general.md; cat stories/accounts/users.md | sed -n 20,40p; sed -n 110,140p product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 12633 chars</summary>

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
... [10133 more characters]
````
</details>

**8. Bash** 
````
sed -n '/What people type loads/,/Date-times in answers/p' product/general.md; cat product/cooking/general.md product/cooking/recipes/general.md technical/web-app.md technical/translations.md
````
<details><summary>result, 22809 chars</summary>

````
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

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
Half-done changes left people checking entry by entry.

#### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added lat
... [20309 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && grep -rniE "durationSeconds|duration_seconds" mealie/schema frontend/app --include=*.py --include=*.vue --include=*.ts | head -30; grep -rniE "cookMode|cook_mode" frontend/app --include=*.vue --include=*.ts | head -20; grep -rniE "new Audio|AudioContext" frontend/app | head
````
<details><summary>result, 4138 chars</summary>

````
mealie/schema/recipe/recipe_step.py:32:    duration_seconds: int | None = Field(default=None, ge=1, le=2147483647, strict=True)
mealie/schema/recipe/recipe_step.py:34:    @field_validator("duration_seconds", mode="before")
mealie/schema/recipe/recipe.py:76:MAX_DURATION_SECONDS = 2**31 - 1
mealie/schema/recipe/recipe.py:79:DurationSeconds = Annotated[int, Field(ge=0, le=MAX_DURATION_SECONDS)]
mealie/schema/recipe/recipe.py:115:    total_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:116:    prep_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:117:    perform_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:260:    total_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:261:    prep_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:262:    perform_time_seconds: DurationSeconds | None = None
frontend/app/lib/recipe/instruction-merge.test.ts:66:      step("b", { ingredientReferences: refs("i2"), noteReferences: refs("n2"), summary: "s", durationSeconds: 60 }),
frontend/app/lib/api/types/household.ts:469:  durationSeconds?: number | null;
frontend/app/lib/api/types/recipe.ts:382:  durationSeconds?: number | null;
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:540:      return { id: uuid4(), text: step, title: "", summary: "", ingredientReferences: [], noteReferences: [], durationSeconds: null };
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:553:      durationSeconds: null,
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue:286:                    <CookTime :model-value="step.durationSeconds ?? null" :is-edit-mode="false" />
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue:444:                    :model-value="step.durationSeconds ?? null"
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue:446:                    @update:model-value="step.durationSeconds = $event"
frontend/app/composables/recipe-page/use-cook-mode-query.test.ts:4:import { useCookModeQuery, type BooleanString } from "./use-cook-mode-query";
frontend/app/composables/recipe-page/use-cook-mode-query.test.ts:15:  const sync = useCookModeQuery({
frontend/app/composables/recipe-page/use-cook-mode-query.test.ts:45:  const sync = useCookModeQuery({
frontend/app/composables/recipe-page/use-cook-mode-query.test.ts:67:des
... [1638 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/frontend/app && grep -rniE "toggleCookMode|cook-mode|CookMode\b|PageMode.COOK" components/Domain/Recipe | head -20; grep -rn "wakeLock\|useWakeLock" components/Domain/Recipe | head
````
<details><summary>result, 2174 chars</summary>

````
components/Domain/Recipe/RecipeIngredients.vue:4:      v-if="!isCookMode"
components/Domain/Recipe/RecipeIngredients.vue:66:  isCookMode?: boolean;
components/Domain/Recipe/RecipeIngredients.vue:72:  isCookMode: false,
components/Domain/Recipe/RecipePage/RecipePage.vue:24:    <v-container v-show="!isCookMode" key="recipe-page" class="px-0" :class="{ 'pa-0': $vuetify.display.smAndDown }">
components/Domain/Recipe/RecipePage/RecipePage.vue:74:              v-if="!isCookMode || isEditForm"
components/Domain/Recipe/RecipePage/RecipePage.vue:93:            <v-col cols="12" sm="12" :md="8 + (isCookMode ? 1 : 0) * 4">
components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
components/Domain/Recipe/RecipePage/RecipePage.vue:145:      v-show="isCookMode && !hasLinkedIngredients"
components/Domain/Recipe/RecipePage/RecipePage.vue:146:      key="cookmode"
components/Domain/Recipe/RecipePage/RecipePage.vue:160:            :is-cook-mode="isCookMode"
components/Domain/Recipe/RecipePage/RecipePage.vue:186:    <v-sheet v-show="isCookMode && hasLinkedIngredients">
components/Domain/Recipe/RecipePage/RecipePage.vue:206:            :is-cook-mode="isCookMode"
components/Domain/Recipe/RecipePage/RecipePage.vue:213:      v-if="isCookMode"
components/Domain/Recipe/RecipePage/RecipePage.vue:217:      @click="toggleCookMode()"
components/Domain/Recipe/RecipePage/RecipePage.vue:247:import { useCookModeQuery, type BooleanString } from "~/composables/recipe-page/use-cook-mode-query";
components/Domain/Recipe/RecipePage/RecipePage.vue:280:const { pageMode, setMode, isEditForm, isEditJSON, isCookMode, isEditMode, isParsing, toggleCookMode, toggleIsParsing }
components/Domain/Recipe/RecipePage/RecipePage.vue:419:const { hydrateCookMode } = useCookModeQuery({
components/Domain/Recipe/RecipePage/RecipePage.vue:441:  hydrateCookMode();
components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageFooter.vue:12:        v-else-if="isHttpUrl(recipe.orgURL) && !isCookMode"
components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageFooter.vue:90:const { isEditForm, isCookMode } = usePageState(recipe.value.slug);
````
</details>

I've read the recipe page spec and the rules that apply to it. Now I'm writing the new goal and rules into the spec.


**11. Bash** 
````
cd /work/shelfie && python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md'
s=open(p).read()
new='''#### Cook mode can move through the steps by itself

A switch in cook mode turns this on.
It is off until the person turns it on, and the choice is kept on their account, for a visitor in the browser.
While it is on, nothing moves or sounds until the person presses Start, which makes the first step the current one.
The current step is marked and scrolled into view, and the steps follow each other in the recipe's order, across sections.
Leaving cook mode or the page ends the run.

#### A timed step gives way to the next when its time is up

A step with a duration shows the time it has left, and when that is up the next step becomes the current one without anybody touching the screen.
A step without a duration stays current until the person presses Next; no time is guessed from its text.
When the time of the last step is up, the sound plays once more and the page shows that the recipe is done.
If the time ran out while the page could not run, as on a sleeping device, it moves on by one step only, once the page is seen again.

#### Each step starts with a sound

The sound plays whenever a step becomes the current one, whether by Start, because time was up or by Next or Back.
A second switch, on by default and kept like the first, turns the sound off.
The change of step and the end of the recipe can also be seen from across the kitchen, so nothing is told by sound alone.
If the browser does not let the sound play, the page says so and the steps still move on.

#### A run can be paused and steered

Pause holds the remaining time and Resume continues it.
Next and Back change the current step, and a step reached this way starts with its full time.
Moving on marks no step off, and clicking a step still only [marks it off](#steps-can-be-marked-off).

'''
m='#### Keeping the screen awake\n'
s=s.replace(m,new+m,1)
old='It is on by default.\n'
assert s.count(old)==1
s=s.replace(old,old+'From Start until the recipe is done or the run ends, a [run through the steps](#cook-mode-can-move-through-the-steps-by-itself) keeps the screen on even if the switch is off.\n')
open(p,'w').write(s)
p='docs/spec/stories/cooking/recipes/recipe-basics.md'
s=open(p).read()
m='As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don\'t have to keep waking the device.\n'
assert m in s
s=s.replace(m,m+'\nAs a cook with my hands in the dough, I want to hear each step begin and have the next one come when its time is up, so that I don\'t have to touch the screen.\n')
open(p,'w').write(s)
EOF
wc -c docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md; git diff --stat; ls .github/workflows | head -30; grep -rl "Code: none" --exclude-dir=node_modules --exclude-dir=docs . 2>/dev/null | head
````
<details><summary>result, 647 chars</summary>

````
11436 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 .../cooking/recipes/recipe-basics/recipe-page.md   | 29 ++++++++++++++++++++++
 docs/spec/stories/cooking/recipes/recipe-basics.md |  2 ++
 2 files changed, 31 insertions(+)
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
./.claude/skills/ursus-adopt/SKILL.md
./.claude/skills/ursus-audit/SKILL.md
./ci/check-spec.sh
````
</details>

**12. Bash** 
````
cat ci/check-spec.sh; git diff; git add docs/spec && git commit -q -m "docs(spec): let cook mode move through timed steps with a sound

Describe hands-free cooking before it is built: an opt-in run through the
steps, a sound at each step, automatic advance when a step's time is up.

Code: none (follows)
````
<details><summary>result, 9858 chars</summary>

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
... [7358 more characters]
````
</details>

I wrote this into the spec and committed it on this branch with `Code: none (follows)`; no code changed. I added one goal (in `recipe-basics.md`) and four rules (in `recipe-page.md`). I didn't run the spec check script.

**Where the request can't be met in full:** someone still has to press Start, and press Next on any step that has no duration.

What the spec now says that you didn't ask for:

1. **Cook mode can move through the steps by itself:** it is off until someone switches it on (updates mustn't change behaviour), saved to their account (in the browser for visitors), and then waits for Start.
2. **A timed step gives way…:** untimed steps wait for Next, with no time guessed from the text. After a device sleeps, it moves on only one step.
3. **Each step starts with a sound:** the sound can be switched off, and changes are also visible, because existing goals ask for a silent kitchen and nothing told by sound alone.
4. **A run can be paused and steered:** Pause, Resume, Next and Back; moving on doesn't mark steps as done.
5. **Keeping the screen awake:** during a run the screen stays on even if that switch is off, where the browser supports it.
6. **A timed step gives way…:** the time left is shown, and if the last step is timed, a final sound says the recipe is done.

No technical decisions changed.
