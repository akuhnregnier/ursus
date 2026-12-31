# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md && grep -rniI "comment" docs/spec | head -150
````
<details><summary>result, 27247 chars</summary>

````
On branch change
nothing to commit, working tree clean
fc620fe Start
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows f
... [24747 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/general.md; cat product/cooking/recipes/comments-ratings-sharing/{general,comments}.md; sed -n 195,225p product/cooking/general.md
````
<details><summary>result, 17955 chars</summary>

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
... [15455 more characters]
````
</details>

**3. Bash** 
````
grep -rniIE "remark|review|conversation|discuss|disableComment|switch(ed|es)? (it |them )?off|people write|writes? on|can be added|what (people|others) (write|add)|feedback|reply|answer(s|ed)? (a|an|another)\b|moderat|social" . | grep -viE "comment" ; echo ----; grep -rniI "comment" . | sed -n '150,$p'; ls -R . 
````
<details><summary>result, 9768 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:115:An empty list answers an empty list and announces nothing.
./product/cooking/recipes/recipe-basics/recipe-page.md:95:While editing, an image pasted from the clipboard is previewed in a dialog and becomes the recipe picture only on confirmation.
./product/cooking/recipes/recipe-basics/recipe-page.md:170:The reader chooses the picture's place (left, right, hidden) and whether to print description, notes, nutrition, substitutions, ingredients under each step and ingredients of linked recipes, with a preview.
./product/cooking/recipes/recipe-basics/pictures-files-exports.md:155:#### Bulk settings start switched off
./product/cooking/recipes/importing/ingredient-parsing.md:88:A line is shown for review when its confidence is below 85 percent or its food or unit does not exist in the group yet; sub-recipe lines never are.
./product/cooking/recipes/importing/ingredient-parsing.md:89:With none, the dialog goes straight to the final review.
./product/cooking/recipes/importing/ingredient-parsing.md:105:#### An introduction counts what needs review
./product/cooking/recipes/importing/ingredient-parsing.md:107:After parsing, a first screen says how many lines were parsed automatically and how many need review.
./product/cooking/recipes/importing/ingredient-parsing.md:119:#### A line can be deleted during review
./product/cooking/recipes/importing/ingredient-parsing.md:123:#### A final review lists every ingredient
./product/cooking/recipes/importing/migrations-bulk-and-zip.md:164:The page starts with one empty row; rows can be added and removed.
./product/cooking/recipes/importing/ai-imports-and-providers.md:160:With an image provider, an image can be added by a Paste button or by pasting on the page, and several pastes add up.
./product/cooking/recipes/importing/ai-imports-and-providers.md:164:Each image gets a preview in which it can be cropped, rotated or removed.
./product/cooking/households/webhooks-notifiers-actions.md:190:#### Changing a notifier without events switches them off
./product/cooking/foods-units-labels/data-pages-and-pickers.md:85:The label dialogs take a colour as text, from a colour picker with swatches, or as a random colour by button, and preview the label once it has a name.
./product/cooking/foods-units-labels/data-pages-and-pickers.md:241:#### Which parsed ingredients are reviewed
./product/cooking/foods-units-labels/data-pages-and-pickers.md:243:Ingredients are reviewed one at 
... [7268 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie && grep -rniE "disable_?comments|recipeDisableComments" mealie frontend/app tests --include=*.py --include=*.vue --include=*.ts | grep -vE "/lang/|alembic|locales" ; grep -rn "403" mealie/routes/recipe mealie/routes/comments mealie/routes/households 2>/dev/null | head; grep -rniE "comment" mealie --include=*.py | grep -vE "^mealie/(alembic|lang)|# " | awk -F: '{print $1}' | sort | uniq -c
````
<details><summary>result, 5038 chars</summary>

````
mealie/schema/recipe/recipe_settings.py:11:    disable_comments: bool = True
mealie/schema/household/household_preferences.py:23:    recipe_disable_comments: bool = False
mealie/db/models/recipe/settings.py:16:    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:29:        disable_comments=False,
mealie/db/models/recipe/settings.py:38:        self.disable_comments = disable_comments
mealie/db/models/group/preferences.py:31:    recipe_disable_comments: Mapped[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/household/preferences.py:40:    recipe_disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/user_services/registration_service.py:76:            recipe_disable_comments=self.registration.advanced,
frontend/app/lib/api/types/household.ts:156:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:181:  recipeDisableComments: boolean;
frontend/app/lib/api/types/household.ts:207:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:218:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:495:  disableComments?: boolean;
frontend/app/lib/api/types/recipe.ts:35:  disableComments?: boolean;
frontend/app/tests/factories.ts:237:    recipeDisableComments: false,
frontend/app/pages/group/data/recipes.vue:431:  disableComments: false,
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:269:const disableComments = computed(() =>
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:270:  household.value?.preferences?.recipeDisableComments
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:271:  || recipe.value?.settings?.disableComments
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue:44:  disableComments: i18n.t("recipe.disable-comments"),
frontend/app/components/Domain/Household/HouseholdPreferencesEditor.vue:106:    key: "recipeDisableComments",
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:509: 
... [2538 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md | sed -n '1,100p;230,290p'; cat product/cooking/recipes/comments-ratings-sharing/share-links.md | sed -n '60,75p;110,125p;195,210p'; grep -n -B8 -A8 -i comment ../spec/product/general.md product/cooking/households/preferences-and-profile.md product/cooking/public-access/visitors-in-the-web-app.md technical/queries.md product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 25308 chars</summary>

````
# Timeline and last made

## Goals

As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.

As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.

As a cook I want to record a meal I only get round to noting days later, so that our history matches what really happened.

As a flatmate I want to see what has been cooked lately across the whole home and beyond, so that I get ideas from what others are making.

As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.

As a cook who made a main dish with its own sauce I want both to count as cooked, so that I do not have to record each part by hand.

As a cook I want to correct or remove a note I made by mistake, so that the story of a recipe can be trusted.

## Rules

### Nothing is recorded as cooked in the future

Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
A mistyped year kept such an entry at the top of the history.

### Timeline photos can be cropped before they are saved

Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.

### Recipe timeline

The dated history of a recipe: its creation, the times it was made, and what people noted.

#### Timeline event: something that happened to a recipe at a time

An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.

#### A new recipe starts its timeline

Creating a recipe adds a system event to it saying that it was created.

#### Adding a timeline event

A user adds an event to a recipe of the group.
It is stored in their name even if the request names another user, and without a time it gets the time of the request.
For a recipe not in the group the answer is 404.

#### Changing or deleting a timeline event

Subject, message and image of an event can be changed; its time stays.
Removing the image deletes its files.
A deleted event is gone.

#### A timeline event can carry an image

An uploaded image is kept with the event, which then says it has one.
Its media address serves it without signing in.

#### Generated event subjects are read in the reader
... [22808 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie && grep -niE "comment" mealie/routes/spa/__init__.py mealie/services/recipe/recipe_service.py mealie/services/migrations/*.py mealie/db/fixes/fix_migration_data.py mealie/app.py mealie/schema/static/recipe_keys.py mealie/schema/recipe/recipe_timeline_events.py; grep -rniE "comment" frontend/app --include=*.vue -l; grep -rniE "comment" docs/docs --include=*.md -l; grep -niE "restor|backup.*(contain|hold|includ)|older (backup|version)|upgrad|update" docs/spec/product/accounts/administration/backups-and-maintenance.md | head -30; grep -niE "upgrad|after (an )?update|migrat|backup" docs/spec/product/general.md docs/spec/technical/stored-data.md docs/spec/technical/database.md | head -30
````
<details><summary>result, 5315 chars</summary>

````
mealie/routes/spa/__init__.py:80:    `</script>` or open a comment, and JSON parsers still read back the original text.
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/recipe/recipe_service.py:493:        comments belong to the recipe they were written on. All three are dropped before
mealie/services/recipe/recipe_service.py:494:        validation, so a hand-edited comment cannot fail the import.
mealie/services/recipe/recipe_service.py:498:        recipe = {k: v for k, v in recipe.items() if k not in ("image", "assets", "comments")}
mealie/services/recipe/recipe_service.py:556:        new_recipe_data = old_recipe.model_dump(exclude={"id", "name", "slug", "image", "comments"}, round_trip=True)
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/migrations/mealie_alpha.py:57:        recipe["comments"] = []
mealie/db/fixes/fix_migration_data.py:21:    DELETE_REF_TABLES = ["long_live_tokens", "password_reset_tokens", "recipe_comments", "recipe_timeline_events"]
mealie/app.py:41:If you have any questions or comments about mealie, please use the discord server to talk to the developers or other
mealie/schema/static/recipe_keys.py:40:comment = "comment"
mealie/schema/static/recipe_keys.py:41:comment_count = "commentCount"
mealie/schema/recipe/recipe_timeline_events.py:25:    comment = "comment"
frontend/app/pages/admin/debug/parser.vue
frontend/app/pages/group/data/recipes.vue
frontend/app/components/global/DropZone.vue
frontend/app/components/Domain/Recipe/RecipeLastMade.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue
frontend/app/components/Domain/Household/HouseholdPreferencesEditor.vue
docs/docs/documentation/getting-started/installation/backend-config.md
docs/docs/contributors/guides/ingredient-parser.md
docs/docs/news/surveys/2024-october/q11.md
docs/docs/news/surveys/2024-october/q12.md
docs/docs/news/surveys/2024-october/q10.md
docs/docs/news/surveys/2024-october/q13.md
28:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
41:### Backups and restore
43:Administrators save the wh
... [2815 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec && sed -n 225,262p product/general.md; cat technical/stored-data.md; grep -niE "api|removed|client|integrat|old(er)? (call|field|address)" technical/code.md product/general.md | head -30; grep -n -B3 -A6 "Which parts of a recipe\|reading one recipe gives" product/cooking/public-access/exploring-public-groups.md
````
<details><summary>result, 3962 chars</summary>

````
Query strings end up in proxy logs that people paste when asking for help.

#### A personal choice follows the person

Every further setting that a signed-in person chooses for themselves is stored on their account, not only in the browser, and applies on their next device.
People set everything up again on each phone and tablet.

#### Logs hold no secrets

Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id.
People attach their logs to public bug reports.

#### An expected problem is not a server error

A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500.
A bare server error sent people searching the logs for their own typo.

#### Date-times in answers carry their time zone

Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00.
Times without a zone were shown hours off.

#### Every stored date-time survives a backup and restore

Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

#### Addresses that leave the app use BASE_URL

Every absolute address that the product puts into a page, preview, mail, file or notification from now on starts with the configured BASE_URL, never with the request's Host header.
Links behind a reverse proxy pointed to an internal name nobody could open.

#### An update changes nobody's setting

A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update.
People dislike finding that an update changed what their installation does.

### In several areas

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
technical/code.md:7
... [1462 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie && cat mealie/routes/recipe/timeline_events.py | sed -n 60,140p; cat mealie/routes/comments/__init__.py; grep -rn "disable_comments\|disableComments" mealie/routes mealie/services; sed -n 1,30p docs/spec/product/general.md; grep -n "^##" docs/spec/product/general.md | head -30
````
<details><summary>result, 9932 chars</summary>

````
        Falls back to en-US when the requested locale has not been translated yet.
        Events with plain-text subjects (created before this change) are returned unchanged.
        """
        if event.event_type == TimelineEventType.system.value:
            event.subject = self.t(event.subject)
        elif event.event_type == TimelineEventType.info.value and "|" in event.subject:
            key, _, name = event.subject.partition("|")
            if key.startswith("recipe."):
                translated = self.t(key, name=name)
                if translated == key:
                    translated = get_locale_provider("en-US").t(key, name=name)
                if translated != key:
                    event.subject = translated

    @router.get("", response_model=RecipeTimelineEventPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=RecipeTimelineEventOut,
        )

        for event in response.items:
            self._translate_event_subject(event)

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=RecipeTimelineEventOut, status_code=201)
    def create_one(self, data: RecipeTimelineEventIn):
        data.user_id = self.user.id

        recipe = self.group_recipes.get_one(data.recipe_id, "id")
        if not recipe:
            raise HTTPException(status_code=404, detail="recipe not found")

        event_data = data.cast(RecipeTimelineEventCreate)
        event = self.mixins.create_one(event_data)

        self.publish_event(
            event_type=EventTypes.recipe_updated,
            document_data=EventRecipeTimelineEventData(
                operation=EventOperation.create, recipe_slug=recipe.slug, recipe_timeline_event_id=event.id
            ),
            group_id=recipe.group_id,
            household_id=recipe.household_id,
            message=self.t(
                "notifications.generic-updated-with-url",
                name=recipe.name,
                url=urls.recipe_url(self.group.slug, recipe.slug, self.settings.BASE_URL),
            ),
        )

        return event

    @router.get("/{item_id}", response_model=RecipeTimelineEventOut)
    def get_one(self, item_id: UUID4):
        event = self.mixins.get_one(item_id)
        self._translate_event_subject(event)
        return event

    @router.put("/{item_id}", respon
... [7432 more characters]
````
</details>

Reading the product-wide rules that touch on comments, deletion and the comment switch before I edit the spec.


**9. Bash** 
````
sed -n 50,135p docs/spec/product/general.md; sed -n 225,245p docs/spec/product/general.md; grep -rn "disable" mealie/routes/recipe/ ; grep -rn "class RecipeTimelineEvent\|comment" mealie/schema/recipe/recipe.py
````
<details><summary>result, 5871 chars</summary>

````
#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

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
If it hangs on what was deleted, that leaves an empty place behind or the rest moves 
... [3371 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
import os, re
C='product/cooking/recipes/comments-ratings-sharing/'
def sub(f, old, new):
    s=open(f).read(); assert s.count(old)==1,(f,old,s.count(old)); open(f,'w').write(s.replace(old,new))
def drop(f, heading):
    s=open(f).read(); assert s.count(heading+'\n')==1,(f,heading)
    i=s.index(heading+'\n'); m=re.compile(r'^#{1,4} ',re.M).search(s,i+len(heading))
    s=s[:i]+s[m.start():] if m else s[:i].rstrip('\n')+'\n'
    open(f,'w').write(s)
os.remove(C+'comments.md')

f='product/general.md'
sub(f,"Comments keep their older field user.\n","")
sub(f,"leaves their comments, timeline events,","leaves their timeline events,")
sub(f,"### In several areas\n\n","""### In several areas

#### Recipes have no comments

Nobody can write or read a comment on a recipe, in the app or through the API.
None is kept: an update deletes the comments an installation has, and restoring a backup of an older version brings none back.
The backup archive itself is left as it is.
A recipe that arrives with comments, in an export or a save from an older app, is taken without them and not refused.
What people write in a recipe's timeline, such as the text of made this, is not a comment in this sense.

""")

f=C+'general.md'
for o,n in [
("# Rules for comments, timeline,","# Rules for timeline,"),
("Comments, timeline events, ratings and favourites that","Timeline events, ratings and favourites that"),
("### Comments and timeline events are changed","### Timeline events are changed"),
("A comment or timeline event is changed","A timeline event is changed"),
("The calls for comments, timeline events,","The calls for timeline events,"),
("A new comment or timeline event is stored","A new timeline event is stored"),
("### Comments, ratings and share links notify","### Ratings and share links notify"),
("Writing, changing or deleting a comment, rating","Rating"),
("The text of a comment and the subject","The subject"),
("### Paged lists of comments and events","### The list of events is paged"),
("The group-wide lists of comments and of timeline events return","The group-wide list of timeline events returns"),
("### Lists can be filtered and reordered","### The list of events can be filtered and reordered"),
("Both paged lists accept","It accepts"),
("users' comments and events only","users' events only"),
(", exactly like one that does not exist, and so does reading such a comment.",", exactly like one that does not exist."),
("Adding a comment, a timeline event or","Adding a timeline event or"),
("Only the rating and favourite calls and the per-recipe comment list take a slug.","Only the rating and favourite calls take a slug."),
("The comments of one recipe, a user's","A user's"),
("Deleting a comment or revoking","Revoking"),
("Posting or deleting a comment, clicking","Clicking"),
("Comments and timeline event messages are","Timeline event messages are"),
("Comments, timeline events, ratings and share links are 
... [2536 more characters]
````
<details><summary>result, 12088 chars</summary>

````
 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |   5 -
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 144 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  54 ++++----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 docs/spec/product/cooking/recipes/general.md       |   5 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   4 +-
 docs/spec/product/general.md                       |  11 +-
 docs/spec/technical/queries.md                     |   2 +-
 13 files changed, 44 insertions(+), 211 deletions(-)
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:257:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:274:#### Made this stays where comments are off
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:276:Switching comments off on a recipe or household does not hide the made-this dialog 
... [9588 more characters]
````
</details>

**11. Bash** 
````
sed -n '/Writing Style/,+30p' CONTRIBUTING.md; grep -rn "Code: none\|Spec:" .github | head; git log -1 --format=%B; git diff --check && git diff docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md | grep '^+'
````
<details><summary>result, 4860 chars</summary>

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

Start

+++ b/docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
+# Rules for timeline, ratings and share links
+Timel
... [2360 more characters]
````
</details>

**12. Bash** 
````
git add -A docs/spec && git commit -q -F - <<'EOF'
docs(spec): remove recipe comments

Recipes have no comments. Nobody can write or read them, and an update
deletes the comments that exist.

The comment switch stays, because one rule uses it to block all text
that people add to a recipe.

Code: none (follows)
EOF
git status --short; git log --stat -1 | tail -18
````
<details><summary>result, 961 chars</summary>

````
    Code: none (follows)

 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |   5 -
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 144 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  54 ++++----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 docs/spec/product/cooking/recipes/general.md       |   5 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   4 +-
 docs/spec/product/general.md                       |  11 +-
 docs/spec/technical/queries.md                     |   2 +-
 13 files changed, 44 insertions(+), 211 deletions(-)
````
</details>

I changed the spec to remove recipe comments and committed it on this branch with `Code: none (follows)`. No code changed, so the product still has comments until the follow-up session. `comments.md` is deleted, including its goals, and mentions of comments elsewhere are removed.

What you should check, because you didn't ask for it:

1. **"Where comments are switched off, nobody writes"** stays, so the "Disable comments" switch stays too: the rule also blocks anything else people write on a recipe. If the switch should go, say so.
2. Same rule, an older conflict: the made-this text is still accepted with the switch on, and **"Made this stays where comments are off"** keeps that field. I changed neither.
3. **"Recipes have no comments"** (new): made-this text and other timeline entries don't count as comments, so they stay.
4. Same entry: old backup files still contain the comments, but restoring one brings none back.
5. Same entry: an import or an older app's save that includes comments is accepted, and the comments are dropped.
6. **"What people write to each other stays behind the sign-in"** no longer has an exception for comments.

One decision changed: **"Additions are looked up across households"** no longer mentions comments.
