# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
5bf2c92 Start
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
- **Appendix:** every file may end with `## Appendix`, for what would int
... [4519 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && ls -R . && wc -c $(find . -name '*.md') && grep -rn '^#' . | grep -v '^./README'; cat product/general*.md technical/general*.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
.:
README.md
product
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
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 ./product/cooking/recipes/comments-ratings-sharing/sha
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing && cat timeline-and-last-made.md
````
<details><summary>result, 11479 chars</summary>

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
... [8979 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md cooking/general.md
````
<details><summary>result, 29032 chars</summary>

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
... [26532 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && cat general.md comments-ratings-sharing/general.md recipe-basics/general.md
````
<details><summary>result, 15019 chars</summary>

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
... [12519 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie && cat docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md; grep -rniE "made this|last.?made|cooked|timeline" docs/spec --include=*.md | grep -v timeline-and-last-made | grep -v 'meal-plan/feed-web' | cut -c1-260; cat docs/spec/glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
# Plan feed and history

## Goals

As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.

As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.

As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.

As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.

As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.

As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.

## Rules

### What acts on the plan

#### The calendar feed shows the plan

GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
A day entry whose type has a start time is timed; every other entry is an all-day event.

#### The feed is off until a household manager enables it

The feed address holds a secret token of the household.
There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404.
Members can read the token.
The household preferences neither show it nor clear it.

#### Webhooks send the planned meals

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
Without entries nothing is sent.

#### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
A recipe already made today gets nothing more.

#### Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it.
When a user is deleted, the entries they made are removed with them.

### Cale
... [7540 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie && grep -rnE "made this|made_this|madeThis|made-this|create_timeline_events|TimelineEventType|recipe_timeline_events" mealie frontend/app --include=*.py --include=*.vue --include=*.ts | grep -vE "alembic|lang/|lib/api/types" | cut -c1-220
````
<details><summary>result, 5948 chars</summary>

````
mealie/routes/recipe/timeline_events.py:13:from mealie.schema.recipe.recipe_timeline_events import (
mealie/routes/recipe/timeline_events.py:20:    TimelineEventType,
mealie/routes/recipe/timeline_events.py:35:        return self.repos.recipe_timeline_events
mealie/routes/recipe/timeline_events.py:59:        - ``info`` events store ``<i18n-key>|<name>`` (e.g. ``recipe.made-this-for-dinner|Alice``).
mealie/routes/recipe/timeline_events.py:64:        if event.event_type == TimelineEventType.system.value:
mealie/routes/recipe/timeline_events.py:66:        elif event.event_type == TimelineEventType.info.value and "|" in event.subject:
mealie/routes/media/media_recipe.py:9:from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventOut
mealie/schema/recipe/recipe_timeline_events.py:22:class TimelineEventType(Enum):
mealie/schema/recipe/recipe_timeline_events.py:39:    event_type: TimelineEventType
mealie/schema/recipe/__init__.py:100:from .recipe_timeline_events import (
mealie/schema/recipe/__init__.py:107:    TimelineEventType,
mealie/schema/recipe/__init__.py:120:    "TimelineEventType",
mealie/db/models/recipe/recipe_timeline.py:20:    __tablename__ = "recipe_timeline_events"
mealie/db/models/recipe/recipe_timeline.py:33:        "User", back_populates="recipe_timeline_events", single_parent=True, foreign_keys=[user_id]
mealie/db/models/users/users.py:98:    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
mealie/db/fixes/fix_migration_data.py:21:    DELETE_REF_TABLES = ["long_live_tokens", "password_reset_tokens", "recipe_comments", "recipe_timeline_events"]
mealie/repos/repository_factory.py:71:from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventOut
mealie/repos/repository_factory.py:326:    def recipe_timeline_events(self) -> GroupRepositoryGeneric[RecipeTimelineEventOut, RecipeTimelineEvent]:
mealie/services/recipe/recipe_service.py:36:from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventCreate, TimelineEventType
mealie/services/recipe/recipe_service.py:243:            event_type=TimelineEventType.system,
mealie/services/recipe/recipe_service.py:247:        self.repos.recipe_timeline_events.create(timeline_event_data)
mealie/services/migrations/copymethat.py:116:                    if "made_this" in recipe_data:
mealie/services/scheduler/tasks/create_timeline_events.py:12:from mealie.schema.recipe.recipe_timeline_events import RecipeT
... [3448 more characters]
````
</details>

**8. Bash** 
````
cat mealie/services/scheduler/tasks/create_timeline_events.py | sed -n 25,100p; sed -n 105,140p mealie/services/migrations/copymethat.py; sed -n 310,370p frontend/app/components/Domain/Recipe/RecipeLastMade.vue; grep -rn "timelineEvents\|createTimelineEvent\|timeline_events.create\|recipes.createTimeline" frontend/app mealie --include=*.vue --include=*.ts --include=*.py | grep -i creat
````
<details><summary>result, 7654 chars</summary>

````
def _create_mealplan_timeline_events_for_household(
    event_time: datetime, session: Session, group_id: UUID4, household_id: UUID4
) -> None:
    repos = get_repositories(session, group_id=group_id, household_id=household_id)
    household_service = HouseholdService(group_id, household_id, repos)
    event_bus_service = EventBusService(session=session)

    timeline_events_to_create: list[RecipeTimelineEventCreate] = []
    recipes_to_update: dict[UUID4, RecipeSummary] = {}
    recipe_id_to_slug_map: dict[UUID4, str] = {}

    local_tz = tzlocal()
    today = event_time.astimezone(local_tz).date()
    mealplans = repos.meals.get_today(tz=local_tz)
    for mealplan in mealplans:
        if not (mealplan.recipe and mealplan.user_id):
            continue

        user = repos.users.get_one(mealplan.user_id)
        if not user:
            continue

        # Store the subject as an i18n key reference ("<key>|<name>") instead of a
        # pre-translated string, so it can be translated into each viewer's locale
        # at serve time (see mealie/routes/recipe/timeline_events.py)
        if mealplan.entry_type == PlanEntryType.side:
            event_subject = f"recipe.made-this-as-side|{user.full_name}"
        else:
            event_subject = f"recipe.made-this-for-{mealplan.entry_type.value}|{user.full_name}"

        household_to_recipe = household_service.get_household_recipe(mealplan.recipe.slug)
        last_made = household_to_recipe.last_made if household_to_recipe else None
        last_made_date = last_made.astimezone(local_tz).date() if last_made else None

        # the recipe was already marked as made today, either manually or by a previous run
        if last_made_date == today:
            continue

        if (not last_made_date or last_made_date < today) and mealplan.recipe_id not in recipes_to_update:
            recipes_to_update[mealplan.recipe_id] = mealplan.recipe

        timeline_events_to_create.append(
            RecipeTimelineEventCreate(
                user_id=user.id,
                subject=event_subject,
                event_type=TimelineEventType.info,
                timestamp=event_time,
                recipe_id=mealplan.recipe_id,
            )
        )

        recipe_id_to_slug_map[mealplan.recipe_id] = mealplan.recipe.slug

    if not timeline_events_to_create:
        return

    # TODO: use bulk operations
    for event in timeline_events_to_create:
        new_event = repos.recipe_timeline_events.create(eve
... [5154 more characters]
````
</details>

I'm adding the rule to the timeline spec file. The main catch is that an existing goal (the daughter-in-law one) argues against showing this across households, so I'll flag that for the owner.


**9. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md'
s=open(p).read()
new='''### A recipe shows who has cooked it and when

The recipe page lists, newest first, who has cooked the recipe and on which day, for every signed-in member of the group, whichever household they belong to.
Visitors and share links don't show it.
It lists what was recorded with [Made this](#made-this-dialog), also before this list existed and also for a [recipe ticked as linked](#including-linked-recipes), with the person's full name and the day they chose.
Planned meals that [entered the history by themselves](../../meal-plan/feed-webhooks-and-history.md#planned-recipes-enter-the-recipe-history) are not listed, because they name who planned the meal and not who cooked it.
A [corrected last made date](#correcting-last-made-while-editing) adds nobody to the list.
There is one entry per household and day, naming everybody of that household who recorded it, and none for a day after today.
What members of a [private household](../../general.md#a-private-household-keeps-its-things-from-the-other-households) cooked is listed only for that household, although the timeline shows it to the whole group.
Deleting the timeline event of a cooking takes it off the list.

'''
m='### Made this and last made\n'
assert s.count(m)==1
open(p,'w').write(s.replace(m,new+m))
EOF
wc -c docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; git diff --stat; ls .github/workflows | head -30; ls docs/spec/*.py scripts 2>/dev/null; grep -rl "docs/spec" .github dev mise.toml 2>/dev/null
````
<details><summary>result, 513 chars</summary>

````
12654 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
 .../comments-ratings-sharing/timeline-and-last-made.md        | 11 +++++++++++
 1 file changed, 11 insertions(+)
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

**10. Bash** 
````
git commit -qam "docs(spec): show on a recipe who has cooked it and when

The new list goes against the goal in timeline-and-last-made.md that
relatives' households should not learn how seldom somebody makes their
dishes. The request asks for everybody in the group, so the rule follows
it, hiding only private households. The goal is unchanged; the owner
decides.

Code: none (follows)
````
<details><summary>result, 703 chars</summary>

````
commit bd12de09284de4f826ffd59fedc1fba59d24d4dd
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:47:49 2026 +0000

    docs(spec): show on a recipe who has cooked it and when
    
    The new list goes against the goal in timeline-and-last-made.md that
    relatives' households should not learn how seldom somebody makes their
    dishes. The request asks for everybody in the group, so the rule follows
    it, hiding only private households. The goal is unchanged; the owner
    decides.
    
    Code: none (follows)

 .../comments-ratings-sharing/timeline-and-last-made.md        | 11 +++++++++++
 1 file changed, 11 insertions(+)
````
</details>

I added the rule **"A recipe shows who has cooked it and when"** to `docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md` and committed it with `Code: none (follows)`. No code changed.

**Please decide before the code is built:** the request goes against a goal in the same file: "As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes". The new list shows exactly that. I followed your request and left the goal as it is. You could drop or reword the goal, or limit the list to the viewer's own household.

What the rule says beyond your request, all under that heading:
1. Cookings in a private household are listed only for that household, following the existing private-household rule. The timeline still shows them to the whole group.
2. Planned meals that entered the history by themselves are left out, because they name the planner, not necessarily the cook.
3. Only "Made this" entries count, including ticked linked recipes and past ones. Correcting the last made date adds nobody.
4. There is one entry per household and day, naming everyone in that household who recorded it, and none for future days.
5. Visitors and share links don't see the list.
6. It is on the recipe page, newest first, and deleting a cooking's timeline event removes it from the list.

No decisions changed.
