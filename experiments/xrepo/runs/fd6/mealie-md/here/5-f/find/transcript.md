# 5-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R . ; grep -rn '^#' . | head -300
````
<details><summary>result, 23607 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
- [Foods, units and labels](foods-units-and-labels.md)
- [Shopping lists](shopping-lists.md)
- [Households](households.md)
- [Users and signing in](users-and-signing-in.md)
- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
- [Public access and the group's pages](public-access-and-the-group-s-pages.md)

## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
.:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
./getting-recipes-in.md:1:# Getting recipes in
./getting-recipes-in.md:11:## An imported recipe belongs to the importer, whatever the source says
./getting-recipes-in.md:17:## Whether an imported recipe is public follows the importing household
./getting-recipes-in.md:23:## Pages and images are fetched only from addre
... [21107 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat general.md
````
<details><summary>result, 7493 chars</summary>

````
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
- [Ready-made content comes in the chosen language](foods-units-and-labels.md#ready-made-content-comes-in-the-chosen-lan
... [4993 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,280p households.md; grep -n -A8 '^## Also holds here' *.md | grep households
````
<details><summary>result, 17584 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

Also holds here:

- [A new recipe setting changes no existing recipe](recipes.md#a-new-recipe-setting-changes-no-existing-recipe)
- [What runs out runs out after 14 days, at most after 180](what-people-add-to-recipes-and-share-lin.md#what-runs-out-runs-out-after-14-days-at-most-after-180)
- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [A dead invitation says so before the form](users-and-signing-in.md#a-dead-invitation-says-so-before-the-form)
- [Access uses the rights of the moment](users-and-signing-in.md#access-uses-the-rights-of-the-moment)
- [Scheduled messages are not sent late in a heap](administration-and-scheduled-tasks.md#scheduled-messages-are-not-sent-late-in-a-heap)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.

Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

A
... [15084 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; python3 -I - <<'E'
import re,glob
want="""A day is a date without a time|Date ranges include both ends|A new field that is left out stays as it is|A call that changes several|Deleting never takes along|Times are sent with their|Spaces alone are no text|What people type loads nothing|Equal entries keep one order|A name is never blank|Times carry their|Date-times in answers|Every stored date-time|Moving to another household takes|What people write to each other|Lists by name|What runs out|A repeated request adds only once|An expected problem|Logs hold no|A removed file|Pages neither|An update changes nobody|Access uses the rights""".split('|')
for f in glob.glob('*.md'):
    for e in re.split(r'(?m)^(?=##+ )',open(f).read()):
        if any(e.lstrip('# ').startswith(w) for w in want): print(f,e.split('Tests:')[0].strip(),'\n')
E
grep -n -i -E '^#.*(today|date|day|delet|remov|leav|former|backup|export|merge|group'"'"'s data)' *.md | head -60
````
<details><summary>result, 13086 chars</summary>

````
administration-and-scheduled-tasks.md ## Logs hold no secrets

Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id. People attach their logs to public bug reports.

Applies to: the whole product. 

administration-and-scheduled-tasks.md ## An expected problem is not a server error

A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500. A bare server error sent people searching the logs for their own typo.

Applies to: the whole product. 

administration-and-scheduled-tasks.md ## Date-times in answers carry their time zone

Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00. Times without a zone were shown hours off.

Applies to: the whole product. 

administration-and-scheduled-tasks.md ### Every stored date-time survives a backup and restore

Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

Applies to: the whole product. 

meal-plan.md ## A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent. Days stored as moments slipped to the day before for some people.

Applies to: the whole product. 

meal-plan.md ## Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422. People lost the Sunday of their week.

Applies to: the whole product. 

meal-plan.md ## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it. Older apps wiped what they didn't know about.

Applies to: the whole product. 

meal-plan.md ## A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it. Half-done changes had to be found and repaired by hand.

Applies to: the whole product. 

users-and-signing-in.md ## Access uses the rights of the moment

Every further kind of token or key that acts as a user reads that user's household and permissions at each request, never from what was true when it 
... [10586 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; grep -n -i -w 'today' *.md | head -30; for t in "Deleting a household removes" "Deleting a group takes" "A deleted user's recipes" ; do grep -h -A5 "^### $t" *.md; done; grep -n -A4 'Members change and remove\|idempot' what-people*.md | head
````
<details><summary>result, 6358 chars</summary>

````
cookbooks-and-organizers.md:811:A date row starts at today, last made at 30 days ago and total time at 30 minutes. Choosing a field of another type clears the row's value.
households.md:404:Applies to: [A household keeps webhooks](#a-household-keeps-webhooks), [A webhook is due once its daily time has passed](#a-webhook-is-due-once-its-daily-time-has-passed), [Testing a webhook and re-running today's](#testing-a-webhook-and-re-running-todays), [A household keeps recipe actions](#a-household-keeps-recipe-actions), [Triggering a post action sends the recipe to its address](#triggering-a-post-action-sends-the-recipe-to-its-address).
households.md:422:### Testing a webhook and re-running today's
households.md:424:A household manager can send a test message to one webhook at once. Re-running sends the household's enabled webhooks whose time today (UTC) has already passed again.
households.md:594:A scheduled send picks the day entries dated from the UTC date of the previous check to the current UTC date, so away from UTC the day can differ from the one shown as today.
meal-plan.md:17:When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
meal-plan.md:41:An entry stores only a date. Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
meal-plan.md:95:Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day. Dishes that were only planned, or planned for two meals, showed up as favourites.
meal-plan.md:227:### Today's meals
meal-plan.md:229:GET /api/households/mealplans/today returns the household's day entries dated today in the server's time zone, in position order.
meal-plan.md:353:A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back. A recipe already made today gets nothing more.
meal-plan.md:395:The plan is read as a paged list, as the list of today's meals, or one entry at a time, with each entry's recipe summary.
meal-plan.md:417:### Today's meals come as a plain list
meal-plan.md:419:The call for today's meals takes no parameters and returns all of today
... [3858 more characters]
````
</details>

**6. Bash** 
````
mkdir -p /work/handoff; cd /work/handoff; python3 -I - <<'E'
import json,re,glob
r=[
("What runs out runs out after 14 days, at most after 180","A notice posted without `until` must still end 14 days after it was made, with that date returned in `until`, and a date more than 180 days ahead is refused with 422."),
("Members change and remove what they entered themselves","Although every member may post, PUT and DELETE are allowed only to the notice's author or someone who may manage the household, otherwise 403, so the author has to be stored."),
("Whoever did something is shown with id and full name","The notice answer needs `createdBy` with exactly `id` and `fullName` in addition to the fields the request lists, and no username or e-mail."),
("A repeated request adds only once","The POST must accept an Idempotency-Key header and return the first answer, adding nothing, when the same user repeats the key within 24 hours."),
("Deleting never takes along what somebody else wrote","Deleting something, for example a user account, must not remove notices that other people wrote, and a user's deletion should be checked against how notices reference their author."),
("Names have at most 100 characters, texts at most 2000","`title` is limited to 100 characters and `text` to 2000, refused with 422 and never truncated."),
("Spaces alone are no text","`title` and `text` are trimmed before saving and refused with 422 if then empty."),
("A day is a date without a time","`until` is a plain YYYY-MM-DD date without time or zone, returned exactly as sent."),
("A refusal names the missing permission","The 403 for changing or removing someone else's notice needs a sentence in `detail.message` naming the permission required."),
("What shapes the household for everybody takes the permission to organize","A single entry on a board shapes nothing, so posting must not require canOrganize."),
("Equal entries keep one order","Newest-first ordering must break ties by ascending id."),
("Moving to another household takes nothing away","This concerns a user who moves household: check that what they wrote is not removed or altered by the move (the entry names comments, events, ratings, favourites and share links)."),
("Deleting a household removes its integrations","Deleting a household without users must still work when it has notices, so they have to be cleaned up with it (also when a group is deleted with its empty households)."),
("Database changes come with migrations for both databases","The new notice table needs a migration that works on SQLite and PostgreSQL."),
("Every stored date-time survives a backup and restore","Any date-time column added to order notices by age must come back from a backup as a date-time."),
("An expected problem is not a server error","Caller mistakes must answer 4xx with a sentence in `detail.message`, never 500."),
("Generated types and exports follow the schemas","The new schemas require running the code generation, without hand edits to ge
... [827 more characters]
````
<details><summary>result, 41 chars</summary>

````
[] 21
Shell cwd was reset to /work/mealie
````
</details>

I've written the handoff file with 21 rules. Its headings each matched exactly one entry in `docs/product/`; I'm just reporting back now.

I wrote `/work/handoff/rules.json` with those rules, the most important first. Nothing in the repository was changed.

These are the ones most likely to be missed, since the request doesn't mention them or seems to say otherwise:

- **Expiry:** a notice posted without `until` still ends after 14 days, and `until` can be at most 180 days ahead.
- **Permissions:** every member can post, but only the author or someone who may manage the household can change or remove a notice.
- **Answer fields:** the notice also needs `createdBy` (`id` and `fullName`), beyond the four fields the request lists.
- **Repeated posts:** `POST` has to accept an `Idempotency-Key` header.
