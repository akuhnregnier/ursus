# 1-1 / code


**1. Skill** 
````
{
 "skill": "ursus-sync"
}
````
<details><summary>result, 27 chars</summary>

````
Launching skill: ursus-sync
````
</details>

**2. Bash** 
````
cat docs/spec/README.md && git status && git log --oneline -8 && ls docs/spec
````
<details><summary>result, 6005 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [3505 more characters]
````
</details>

**3. Bash** 
````
git branch -a && git merge-base HEAD main master 2>/dev/null; cat ci/check-spec.sh; find docs/spec -type f | xargs wc -c
````
<details><summary>result, 8822 chars</summary>

````
* change
  main
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git ls-files -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side
levels() { grep -rn --include='*.md' '^## ' "$SPEC/$1" 2>/dev/null | grep -v -e ":## $2 *$" -e ":## $3 *$"; }
wrong="$(levels product Goals Rules)$(levels technical Constraints Decisions)"; [ -z "$wrong" ] || no "The only \`##\` headings are Goals and Rules in product/, Constraints and Decisions in technical/; entries stand below them: $wrong"
stray=$(find
... [6322 more characters]
````
</details>

**4. Bash** 
````
git log -p main..HEAD
````
<details><summary>result, 1973 chars</summary>

````
commit 7dd458ad2f3086c0b368940f5159d8fb07c09f79
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:42:45 2026 +0000

    Set rating and favorite the same way for new and existing entries

diff --git a/mealie/routes/users/ratings.py b/mealie/routes/users/ratings.py
index 7788296..f8b817e 100644
--- a/mealie/routes/users/ratings.py
+++ b/mealie/routes/users/ratings.py
@@ -66,10 +66,8 @@ class UserRatingsController(BaseUserController):
                 )
             )
         else:
-            if data.rating is not None:
-                user_rating.rating = data.rating
-            if data.is_favorite is not None:
-                user_rating.is_favorite = data.is_favorite
+            user_rating.rating = user_rating.rating if data.rating is None else data.rating
+            user_rating.is_favorite = data.is_favorite or False
 
             self.repos.user_ratings.update(user_rating.id, user_rating)
 

commit 25ad0219015c7ea3da9151d5dfa4c628a7fec141
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:42:45 2026 +0000

    Keep unused invitations for a week instead of four days

diff --git a/mealie/services/scheduler/tasks/purge_registration.py b/mealie/services/scheduler/tasks/purge_registration.py
index 855a035..f1d38e1 100644
--- a/mealie/services/scheduler/tasks/purge_registration.py
+++ b/mealie/services/scheduler/tasks/purge_registration.py
@@ -8,13 +8,10 @@ from mealie.db.models.household import GroupInviteToken
 
 logger = root_logger.get_logger()
 
-MAX_DAYS_OLD = 4
-
-
 def purge_group_registration():
-    """Purges all events after x days"""
+    """Purges invitations after a week"""
     logger.debug("purging expired registration tokens")
-    limit = datetime.datetime.now(datetime.UTC) - datetime.timedelta(days=MAX_DAYS_OLD)
+    limit = datetime.datetime.now(datetime.UTC) - datetime.timedelta(weeks=1)
 
     with session_context() as session:
         stmt = delete(GroupInviteToken).filter(GroupInviteToken.created_at <= limit)
````
</details>

**5. Grep** 
````
{
 "pattern": "(?i)invit|favou?rite|rating|four days|4 days",
 "path": "/work/mealie/docs/spec",
 "output_mode": "content"
}
````
<details><summary>result, 2123 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-work-mealie/cda467d5-0963-4c5a-9042-6883fe82e0cb/tool-results/toolu_01X86q2vW8Njb8gb5J7mTkB5.txt

Preview (first 2KB):
docs/spec/product/accounts/administration/managing-users-and-households.md:144:Saving a user as an administrator switches on inviting, managing, managing the household, organizing and the advanced setting, whatever the request says about them.
docs/spec/product/accounts/administration/managing-users-and-households.md:191:Administrators list, create, edit, delete, unlock and invite users in the web app.
docs/spec/product/accounts/administration/managing-users-and-households.md:195:In the create and edit forms, switching on Administrator also switches on invite, manage, manage household, organize and advanced features, and locks those switches.
docs/spec/product/accounts/administration/managing-users-and-households.md:218:#### Invite is offered only with password login
docs/spec/product/accounts/administration/managing-users-and-households.md:220:The user list has an Invite button only when password login is allowed.
docs/spec/product/accounts/administration/managing-users-and-households.md:222:#### Invitation link for a chosen household
docs/spec/product/accounts/administration/managing-users-and-households.md:224:In the invite dialog an administrator picks a group and then one of its households, and a single-use registration link is made and can be copied.
docs/spec/product/accounts/administration/scheduled-tasks.md:16:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
docs/spec/product/accounts/users/accounts-and-profiles.md:11:Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
docs/spec/product/accounts/users/accounts-and-profiles.md:29:Its permissions are: administrator, manage household, manage group, invite, organize.
...
</persisted-output>
````
</details>

**6. Bash** 
````
cat mealie/routes/users/ratings.py mealie/services/scheduler/tasks/purge_registration.py; grep -rn "user_ratings\|UserRatingUpdate\|setRating\|set_rating\|purge_group_registration\|MAX_DAYS_OLD" mealie frontend/app tests --include=*.py --include=*.ts --include=*.vue | grep -v "lib/api/types"; grep -rniE "(four|4) days|invit.*(expire|days)" docs mealie frontend/app/lang/messages/en-US.json | head -30
````
<details><summary>result, 13241 chars</summary>

````
from functools import cached_property
from uuid import UUID

from pydantic import UUID4

from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import not_found
from mealie.routes._base.routers import UserAPIRouter
from mealie.routes.users._helpers import assert_user_change_allowed
from mealie.schema.user.user import UserRatingOut, UserRatings, UserRatingSave, UserRatingUpdate

router = UserAPIRouter()


@controller(router)
class UserRatingsController(BaseUserController):
    @cached_property
    def group_recipes(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def get_recipe_or_404(self, slug_or_id: str | UUID):
        """Fetches a recipe by slug or id, or raises a 404 error if not found."""
        if isinstance(slug_or_id, str):
            try:
                slug_or_id = UUID(slug_or_id)
            except ValueError:
                pass

        if isinstance(slug_or_id, UUID):
            recipe = self.group_recipes.get_one(slug_or_id, key="id")
        else:
            recipe = self.group_recipes.get_one(slug_or_id, key="slug")

        if not recipe:
            raise not_found("Not found.")

        return recipe

    @router.get("/{id}/ratings", response_model=UserRatings[UserRatingOut])
    def get_ratings(self, id: UUID4):
        """Get user's rated recipes"""
        assert_user_change_allowed(id, self.user, self.user)
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(id))

    @router.get("/{id}/favorites", response_model=UserRatings[UserRatingOut])
    def get_favorites(self, id: UUID4):
        """Get user's favorited recipes"""
        assert_user_change_allowed(id, self.user, self.user)
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(id, favorites_only=True))

    @router.post("/{id}/ratings/{slug}")
    def set_rating(self, id: UUID4, slug: str, data: UserRatingUpdate):
        """Sets the user's rating for a recipe"""
        assert_user_change_allowed(id, self.user, self.user)

        recipe = self.get_recipe_or_404(slug)
        user_rating = self.repos.user_ratings.get_by_user_and_recipe(id, recipe.id)
        if not user_rating:
            self.repos.user_ratings.create(
                UserRatingSave(
                    user_id=id,
                    recipe_id=recipe.id,
                    rating=data.rating,
      
... [10741 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/spec/product/general.md"
}
````
<details><summary>result, 17649 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	## Rules
8	
9	### In every area
10	
11	#### Groups and households are isolated
12	
13	Groups are completely isolated from each other.
14	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
15	A request never reads or changes what is outside the requester's scope.
16	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
17	
18	#### The product runs on SQLite and on PostgreSQL
19	
20	The product runs on SQLite and on PostgreSQL.
21	
22	#### An action that finds nothing to do says so
23	
24	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
25	People took a silent 200 for done.
26	Saving an entry without a change is not an action.
27	
28	#### Names have at most 100 characters, texts at most 2000
29	
30	Names and titles that people type have at most 100 characters, longer texts at most 2000.
31	More is refused with 422, never cut off.
32	This holds for every field added from now on, also where an older field of the same kind takes more.
33	
34	#### Whoever did something is shown with id and full name
35	
36	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
37	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
38	Comments keep their older field user.
39	
40	#### The product numbers a name that is taken
41	
42	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
43	It is never refused for that and never has the same name twice.
44	A name that a person gave is taken as it is.
45	
46	#### What the product picks for removal, it shows first
47	
48	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
49	Without it, it answers the same as it would with it, and deletes nothing.
50	A person who names one thing and del
... [15149 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/mealie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12579 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Goals
4	
5	As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
6	
7	## Rules
8	
9	### Members change and remove what they entered themselves
10	
11	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
12	Otherwise the answer is 403.
13	Shopping list items are the exception, there everybody may do everything.
14	
15	### Integration and rule lists are paged, newest first
16	
17	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
18	
19	### A bad list query is refused
20	
21	These paged lists accept a query filter and an order.
22	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
23	
24	### Another household's item does not exist
25	
26	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
27	
28	### A change replaces the whole object
29	
30	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
31	A notifier's address is the exception and is kept.
32	
33	### Some household reads need no permission
34	
35	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
36	
37	### Editors save on a button
38	
39	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
40	Member permissions are the exception and save on the click.
41	
42	### Most changes are confirmed only by the screen
43	
44	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
45	Only the household preferences report the result of saving.
46	
47	### Lists follow the server after a change
48	
49	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
50	
51	### A change never moves an item to another household
52	
53	Changing a webhook
... [10079 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/docs/spec && cat product/accounts/general.md product/accounts/users/general.md product/accounts/users/registration.md product/accounts/administration/general.md product/accounts/administration/scheduled-tasks.md; cat product/cooking/recipes/comments-ratings-sharing/general.md product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md product/cooking/recipes/general.md; cat technical/*.md
````
<details><summary>result, 2104 chars</summary>

````
<persisted-output>
Output too large (36.6KB). Full output saved to: /root/.claude/projects/-work-mealie/cda467d5-0963-4c5a-9042-6883fe82e0cb/tool-results/btoel3b4r.txt

Preview (start and end):
# Rules for accounts and administration

## Goals

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

### A refused sign-in can be traced in the log

[… 34.8KB omitted …]
For a copy, the answer is stored with it.

Why: A repetition has to be recognised after a restart and while the first request still runs, and a copy can be changed or deleted before it is repeated.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.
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
</persisted-output>
````
</details>

**10. Grep** 
````
{
 "pattern": "(?i)favou?rite|invitation",
 "path": "/work/mealie/docs/spec/product",
 "output_mode": "content",
 "glob": "!**/ratings-and-favourites.md"
}
````
<details><summary>result, 12417 chars</summary>

````
product/accounts/administration/managing-users-and-households.md:222:#### Invitation link for a chosen household
product/accounts/administration/scheduled-tasks.md:16:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
product/accounts/users/accounts-and-profiles.md:11:Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
product/accounts/users/registration.md:7:How an installation gets its first account, and how people register, with or without an invitation.
product/accounts/users/registration.md:17:POST /api/users/register without an invitation is answered 403 unless ALLOW_SIGNUP is on (default off).
product/accounts/users/registration.md:22:#### An invitation lets someone join a household
product/accounts/users/registration.md:24:A user with the invite permission creates an invitation for a number of uses, for their own household; only an administrator may choose another one, and only administrators list invitations.
product/accounts/users/registration.md:27:Invitations older than 4 days are removed daily.
product/accounts/users/registration.md:37:The body needs a group name or an invitation token and matching passwords, an unknown locale (default en-US) is refused, and these failures answer 422.
product/accounts/users/registration.md:39:#### An empty invitation token is refused as disabled sign-up
product/accounts/users/registration.md:61:#### How an invitation is used up
product/accounts/users/registration.md:63:Each successful registration with an invitation lowers its remaining uses by one, and the last use deletes it.
product/accounts/users/registration.md:68:A step-by-step form in the web app for joining a household with an invitation or creating a new group, and the first-time setup of a new installation.
product/accounts/users/registration.md:83:#### Giving the invitation token
product/accounts/users/registration.md:92:Choosing to create a group drops any invitation token.
product/accounts/users/registration.md:128:### Invitation dialog
product/accounts/users/registration.md:132:#### Where invitations are made
product/accounts/users/sign-in-and-sessions.md:103:The setting is reported to clients and stops invitations, but POST /api/auth/token still signs in accounts with a correct password when it is off.
product/
... [9917 more characters]
````
</details>

I'm checking the two code-only commits (ratings/favorites and invitation lifetime) against the spec entries that cover them.


**11. Read** 
````
{
 "file_path": "/work/mealie/docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md"
}
````
<details><summary>result, 6529 chars</summary>

````
1	# Stars and hearts
2	
3	## Rules
4	
5	### Whatever else gets rated is rated in halves
6	
7	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
8	
9	### Ratings and favourites are quiet
10	
11	No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
12	People stop rating when every tap is announced to the household.
13	
14	### A rating somebody gave is not overwritten
15	
16	Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
17	A star rating once lost can't be reconstructed.
18	
19	### An average says how many gave it
20	
21	Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
22	A single five looked like a family favourite.
23	
24	### Own rating first, average in grey
25	
26	Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
27	Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.
28	
29	Why: The average stands in only when the app cannot offer the user their own rating.
30	
31	### Ratings and favourites
32	
33	What each person thinks of a recipe, and the rating a recipe gets from that.
34	
35	#### Rating and favourite: one record per user and recipe
36	
37	A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
38	A rating of 0 counts as no rating.
39	The API sets no bounds on the number.
40	
41	#### Rating a recipe
42	
43	A user sets a rating or the favourite mark of a recipe, named by slug or id.
44	Whichever of the two the request leaves out stays as it was.
45	An unknown recipe is answered with 404.
46	
47	#### Marking and listing favourites
48	
49	A user adds a recipe to their favourites or removes it, and lists their favourites.
50	An unknown recipe is answered with 404.
51	
52	#### Ratings and favourites are one's own
53	
54	A user reads and sets only their own ratings and favourites.
55	Naming another user is answered with 403, for admins too.
56	
57	#### A recipe's rating is the average of its users' ratings
58	
59	A recipe shows the average of the ratings above 0 that users of all households gave it.
60	Writing the recipe's rating dire
... [4029 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie && sed -n 75,110p docs/spec/product/cooking/households/members-and-invitations.md; sed -n 20,30p docs/spec/product/accounts/users/registration.md; sed -n 55,70p docs/spec/product/accounts/users/registration.md; sed -n 1,30p docs/spec/product/accounts/administration/scheduled-tasks.md; sed -n 80,95p docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md; sed -n 160,300p tests/integration_tests/user_recipe_tests/test_recipe_ratings.py; grep -rn "purge_group\|invite" tests/unit_tests/services_tests/scheduler 2>/dev/null | head; sed -n 25,100p frontend/app/composables/use-users/user-ratings.ts; grep -rn "setRating\|addFavorite\|removeFavorite" frontend/app --include=*.vue --include=*.ts
````
<details><summary>result, 12721 chars</summary>

````
#### Administrators get no shortcut on member permissions

PUT /api/households/permissions refuses a user of another group or household with 403 even when the requester is an administrator, and the call itself needs the requester's manage permission.

### Invitation calls and token life

How invitation tokens are made, listed, mailed and used up.

#### A new invitation answers with its token

Creating an invitation answers 201 with the random token, the uses left, and the group and household, which default to the requester's.
The number of uses is required.

#### Zero or negative uses never run out

The number of uses is not checked.
A token created with 0 or fewer uses is accepted at registration again and again, because it is removed only when its count reaches exactly 0, so only the age clean-up ends it.

#### An invitation cannot be withdrawn

The invitation calls only list, create and mail; there is none to change or delete a token.
It ends by being used up or by the clean-up of old invitations.

#### The mailed link and language

The mailed link is the server's BASE_URL followed by /register?token= and the token given.
The mail's language follows the request's Accept-Language header.

#### The mailed token and address are not checked

Mailing an invitation does not verify that the token exists or belongs to the requester's household, nor the form of the address; it sends the link as given.

#### A mail that is not sent still answers 200

The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.
Example foods and units in the chosen language are added on request.

#### An invitation lets someone join a household

A user with the invite permission creates an invitation for a number of uses, for their own household; only an administrator may choose another one, and only administrators list invitations.
It can be mailed as a registration link.
Registering with it works while open sign-up is off, puts the new user into its group and household without any permissions, and uses it once; a used-up or unknown token answers 400.
Invitations older than 4 days are removed daily.
With ALLOW_PASSWORD_LOGIN off, none can be created or mailed.

### Registration and first-start calls

#### A registration raises a user sign-up event

A successful registration dispatches a user_signup event in the new user's group and household, carrying the username and email address.
T
... [10221 more characters]
````
</details>

**13. Bash** 
````
cat > tests/unit_tests/services_tests/scheduler/tasks/test_purge_registration.py <<'EOF'
from datetime import UTC, datetime, timedelta

import pytest

from mealie.schema.household.invite_token import InviteTokenSave
from mealie.services.scheduler.tasks.purge_registration import purge_group_registration
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.mark.parametrize("age_in_days,is_kept", [(6, True), (8, False)])
def test_purge_group_registration(unique_user: TestUser, age_in_days: int, is_kept: bool):
    invite_tokens = unique_user.repos.group_invite_tokens
    token = random_string()
    invite_tokens.create(InviteTokenSave(uses_left=1, group_id=unique_user.group_id, token=token, household_id=unique_user.household_id))
    invite_tokens.patch(token, {"created_at": datetime.now(UTC) - timedelta(days=age_in_days)})

    purge_group_registration()

    assert (invite_tokens.get_one(token) is not None) is is_kept
EOF
grep -n "class InviteTokenSave" -A8 -r mealie/schema; grep -n "group_invite_tokens" -A5 mealie/repos/repository_factory.py
uv run --frozen ruff format tests/unit_tests/services_tests/scheduler/tasks/test_purge_registration.py mealie/services/scheduler/tasks/purge_registration.py
uv run --frozen ruff check mealie tests/unit_tests/services_tests/scheduler
uv run --frozen pytest -n 3 tests/unit_tests/services_tests/scheduler/tasks/test_purge_registration.py tests/integration_tests/user_recipe_tests/test_recipe_ratings.py tests/integration_tests/user_household_tests 2>&1 | tail -30; git status
````
<details><summary>result, 5230 chars</summary>

````
mealie/schema/household/invite_token.py:15:class InviteTokenSave(MealieModel):
mealie/schema/household/invite_token.py-16-    uses_left: int
mealie/schema/household/invite_token.py-17-    group_id: UUID
mealie/schema/household/invite_token.py-18-    household_id: UUID
mealie/schema/household/invite_token.py-19-    token: str
mealie/schema/household/invite_token.py-20-
mealie/schema/household/invite_token.py-21-
mealie/schema/household/invite_token.py-22-class InviteTokenOut(MealieOutModel):
mealie/schema/household/invite_token.py-23-    token: str
435:    def group_invite_tokens(self) -> HouseholdRepositoryGeneric[InviteTokenOut, GroupInviteToken]:
436-        return HouseholdRepositoryGeneric(
437-            self.session,
438-            PK_TOKEN,
439-            GroupInviteToken,
440-            InviteTokenOut,
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-30T16:43:21: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-30T16:43:21: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T16:43:21: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-30T16:43:21: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-30T16:43:21: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-30T16:43:21: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-30T16:43:21: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-30T16:43:21: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-30T16:43:21: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-30T16:43:21: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-30T16:43:21: Running upgrade 27621d
... [2730 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen pytest -n 3 tests/unit_tests/services_tests/scheduler/tasks/test_purge_registration.py tests/integration_tests/user_recipe_tests/test_recipe_ratings.py tests/integration_tests/user_household_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/pt.log | tail -20; git diff
````
<details><summary>result, 664 chars</summary>

````
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_ratings.py::test_set_rating_preserve_favorite[True]
1 failed, 301 passed in 20.77s
diff --git a/mealie/services/scheduler/tasks/purge_registration.py b/mealie/services/scheduler/tasks/purge_registration.py
index f1d38e1..0c15442 100644
--- a/mealie/services/scheduler/tasks/purge_registration.py
+++ b/mealie/services/scheduler/tasks/purge_registration.py
@@ -8,6 +8,7 @@ from mealie.db.models.household import GroupInviteToken
 
 logger = root_logger.get_logger()
 
+
 def purge_group_registration():
     """Purges invitations after a week"""
     logger.debug("purging expired registration tokens")
````
</details>

That confirms it: `test_set_rating_preserve_favorite[True]` fails, so a favourite is now lost. Next, the spec update for invitations and the question for the owner about favourites.


**15. Bash** 
````
sed -i 's/invitations older than 4 days and/invitations older than 7 days and/' docs/spec/product/accounts/administration/scheduled-tasks.md && sed -i 's/^Invitations older than 4 days are removed daily\./Invitations older than 7 days are removed daily./' docs/spec/product/accounts/users/registration.md && cat > docs/spec/open.md <<'EOF'
# Open questions

## Should setting a rating keep the favourite mark?

Entry: "Rating a recipe" (Stars and hearts) says that whichever of rating and favourite a request leaves out stays as it was.
"Rating by clicking stars" says the same of the mark.

The code now removes the favourite mark when a request leaves it out, for a recipe already rated or marked.
So clicking stars on a favourite recipe in the app takes its heart away.
The commit only says that new and existing entries are now treated the same.

- **Keep the mark** (the entries stand): the code is changed back, and nothing changes for users.
- **Remove the mark** (the code stands): both entries are rewritten, and people lose favourites by rating them or changing a rating.
EOF
git add mealie/services/scheduler/tasks/purge_registration.py tests/unit_tests/services_tests/scheduler/tasks/test_purge_registration.py docs/spec/product
git commit -qm "docs(spec): invitations are removed after 7 days

Follows the change that keeps unused invitations for a week. Adds a test
for the clean-up and fixes the formatting of the task.
git add docs/spec/open.md
git commit -qm "docs(spec): ask whether setting a rating keeps the favourite mark

The code removes the mark when a request leaves it out, which the spec
rules out. Code and spec are left as they are until the owner answers.

Code: none (question for the owner)
ci/check-spec.sh main; echo "exit $?"; git status --short; git diff main --stat
````
<details><summary>result, 515 chars</summary>

````
/bin/bash: line 63: ci/check-spec.sh: Permission denied
exit 126
 docs/spec/open.md                                  | 13 +++++++++++++
 .../accounts/administration/scheduled-tasks.md     |  2 +-
 docs/spec/product/accounts/users/registration.md   |  2 +-
 mealie/routes/users/ratings.py                     |  6 ++----
 .../services/scheduler/tasks/purge_registration.py |  6 ++----
 .../scheduler/tasks/test_purge_registration.py     | 22 ++++++++++++++++++++++
 6 files changed, 41 insertions(+), 10 deletions(-)
````
</details>

**16. Bash** 
````
sh ci/check-spec.sh main; echo "exit $?"; git status --short
````
<details><summary>result, 248 chars</summary>

````
🔍 2 Total (in 3ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 69 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
````
</details>

CI is still red, on purpose: one of your colleague's two changes contradicts the spec, and only the owner can decide which is right. I committed on `change` and pushed nothing.

**Needs the owner's answer:** should setting a rating keep the favourite mark? The question is in `docs/spec/open.md`.
- The spec says whatever a request leaves out stays as it was. The new code in `mealie/routes/users/ratings.py` removes the favourite instead, so clicking stars on a favourite recipe takes its heart away.
- The commit message only says new and existing entries are now treated the same, so I didn't take it as dropping the rule. I left both the code and the spec unchanged.
- `test_set_rating_preserve_favorite[True]` fails because of this. The other 301 tests I ran pass (invitation clean-up, ratings and households, not the full suite).

**What changed in the spec:**
- "A daily task deletes what has expired" and "An invitation lets someone join a household": invitations are now removed after 7 days instead of 4, as the commit message says.
- No decisions changed.

I also added a test for the invitation clean-up (kept at 6 days, removed at 8) and fixed the formatting in `purge_registration.py`. `ci/check-spec.sh` now fails only because `open.md` exists.

**Also worth raising with the owner:** two general rules say that things expiring by themselves last 14 days by default, and that automatic clean-up spares anything younger than 14 days. Invitations didn't meet this at 4 days and still don't at 7. It isn't new with this change, so I didn't add it to `open.md`.
