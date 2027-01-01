# 0-1 / users


**1. Bash** 
````
cat spec/README.md && git status && git log --oneline | head -5 && ls spec spec/* ci
````
<details><summary>result, 11863 chars</summary>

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
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something 
... [9363 more characters]
````
</details>

**2. Bash** 
````
ls -R spec/product && cat spec/product/general*.md spec/product/accounts/*.md; cat spec/technical/seams.md; cat ci/check-spec.sh; ls spec/*.md
````
<details><summary>result, 2125 chars</summary>

````
<persisted-output>
Output too large (41.7KB). Full output saved to: /root/.claude/projects/-work-mealie/24dabe4b-5d13-40ac-a083-fe157e1bbb1a/tool-results/bvggzblcd.txt

Preview (first 2KB):
spec/product:
accounts
cooking
general.md

spec/product/accounts:
administration
general.md
users

spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

spec/product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

spec/product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

spec/product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
# Rules for the whole product

## Goals

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat spec/technical/{database,code,stored-data,translations,queries}.md; grep -rn "delete_one\|transfer\|reassign\|hand.*over" mealie --include=*.py -i | grep -iv "^mealie/alembic" | head -60; ls mealie/routes/admin
````
<details><summary>result, 8195 chars</summary>

````
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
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
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
mealie/services/recipe/recipe_service.py:662:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:78
... [5695 more characters]
````
</details>

**4. Bash** 
````
cat spec/product/general.md spec/product/accounts/general.md
````
<details><summary>result, 19450 chars</summary>

````
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Verified by: integration test

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

Verified by: integration test

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

Verified by: integration test

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

Verified by: integration test

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

Verified by: end-to-end test

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

Verified by: integration test

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes n
... [16950 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/accounts/administration/general.md spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 18673 chars</summary>

````
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Goals

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

## Rules

### A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administrators only noticed that they had no fresh backup when they needed it.

Verified by: integration test

### Connection tests answer within 30 seconds

Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
A spinner that never stopped told nobody what was wrong.

Verified by: integration test

### Admin pages turn others away

A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.

Verified by: end-to-end test

### Server messages appear as notices

When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
A notice that the page itself raises right afterwards takes its place.

Verified by: end-to-end test

### Deleting from a list asks first

Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.

Verified by: end-to-end test

### Admin tables show everything at once

The tables of users, groups, households and backups have no paging and no search field.
All rows are on one page, ordered by clicking column headings where a column allows it.

Verified by: end-to-end test

### Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
An administrator's requests there are not limited to their own group or household.

Verified by: integration test
# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an adm
... [16173 more characters]
````
</details>

**6. Bash** 
````
cat spec/technical/seams.md spec/product/accounts/users/{general,accounts-and-profiles}.md spec/product/cooking/general.md; grep -rniE "delet.*(user|account)|(user|account).*delet|recipes.*(pass|move|owner)|handed|owner" spec/product spec/technical
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (58KB). Full output saved to: /root/.claude/projects/-work-mealie/24dabe4b-5d13-40ac-a083-fe157e1bbb1a/tool-results/bvh0bp48b.txt

Preview (first 2KB):
# Seams between the parts

## Constraints

### A request has only the rights its account has at that moment

Between: users -> all

A session token and an API token name an account.
Its group, household, permissions and administrator flag are read at each request, so a move, a withdrawn permission or a deletion counts from the next one.
A password change also ends the sessions from before it, [but no API token](../product/accounts/users/passwords-and-api-tokens.md#a-password-change-ends-sessions-but-not-api-tokens).

Not promised: signing out or a locked account ends any token.
Share links, invitations, the calendar feed address and media addresses work for whoever has them, whatever becomes of the account that made or saw them.

Verified by: integration test

### A person's recipes, planned meals and shopping lists are in the household the person is in now

Between: users -> recipes, meal-plan, shopping-lists, households, public-access

None of the three stores a household of its own: a move takes them all along, past meals and list items included.
A recipe then follows the new household's privacy and edit lock, so it can become public or stop being public.
What was set up for a household stays in it: cookbooks, plan rules, webhooks, notifiers, recipe actions, invitations, the feed address, last-made dates and what is on hand.
What the person [added to recipes stays theirs](../product/general.md#moving-to-another-household-takes-nothing-away).

Not promised: anybody in either household is told.

Verified by: integration test

### A deleted account takes its plan and lists with it, but not its recipes

Between: users -> recipes, meal-plan, shopping-lists, comments-ratings-sharing

The recipes [pass to another user of their group](../product/accounts/administration/managing-users-and-households.md#a-deleted-users-recipes-pass-to-another-member-of-the-group), and with that into that user's household.
...
</persisted-output>
````
</details>

**7. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat ci/check-spec.sh
````
<details><summary>result, 21029 chars</summary>

````
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .repository_generic import GroupRepositoryGeneric

settings = get_app_settings()


class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
    def update_password(self, id, password: str):
        entry = self._query_one(match_value=id)
        if settings.IS_DEMO:
            user_to_update = self.schema.model_validate(entry)
            if user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        entry.update_password(password)
        self.session.commit()

        return self.schema.model_validate(entry)

    def create(self, user: PrivateUser | dict):  # type: ignore
        new_user = super().create(user)

        # Select Random Image
        all_images = [
            users_assets.img_random_1,
            users_assets.img_random_2,
            users_assets.img_random_3,
        ]
        random_image = random.choice(all_images)
        shutil.copyfile(random_image, new_user.directory() / "profile.webp")

        return new_user

    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
        if settings.IS_DEMO:
            user_to_update = self.get_one(match_value)
            if user_to_update and user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        self._reassign_recipes(self._query_one(value, match_key))
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _reassign_recipes(self, user: 
... [18529 more characters]
````
</details>

**8. Bash** 
````
grep -rnE "users\.delete|repos\.users|\.users\.(delete|delete_many|delete_all)|_reassign_recipes|RepositoryUsers" mealie tests dev | head -60; grep -rnE "ForeignKey\(\"users\.id|user_id.*ForeignKey|ForeignKey.*users" mealie/db/models; cat mealie/db/models/users/users.py; ls mealie/lang/messages/en-US.json
````
<details><summary>result, 17786 chars</summary>

````
mealie/services/user_services/registration_service.py:47:        return self.repos.users.create(new_user)  # type: ignore
mealie/services/user_services/registration_service.py:83:        if self.repos.users.get_by_username(registration.username):
mealie/services/user_services/registration_service.py:85:        elif self.repos.users.get_one(registration.email, "email"):
mealie/services/user_services/user_service.py:14:        return self.repos.users.get_locked_users()
mealie/services/user_services/user_service.py:34:        return self.repos.users.update(user.id, user)
mealie/services/user_services/user_service.py:39:        return self.repos.users.update(user.id, user)
mealie/services/recipe/recipe_service.py:251:        query = self.repos.users.get_one(user_id)
mealie/services/recipe/recipe_service.py:691:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/scheduler/tasks/create_timeline_events.py:43:        user = repos.users.get_one(mealplan.user_id)
mealie/repos/repository_users.py:19:class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_factory.py:83:from .repository_users import RepositoryUserRatings, RepositoryUsers
mealie/repos/repository_factory.py:337:    def users(self) -> RepositoryUsers:
mealie/repos/repository_factory.py:338:        return RepositoryUsers(self.session, PK_ID, User, PrivateUser, group_id=self.group_id)
mealie/scripts/make_admin.py:16:        user = repos.users.get_one(confirmed, "email")
mealie/scripts/make_admin.py:22:        repos.users.update(user.id, user)
mealie/scripts/change_password.py:19:        user = repos.users.get_one(confirmed, "email")
mealie/scripts/change_password.py:41:        repos.users.update_password(user.id, hashed_password)
mealie/scripts/change_password.py:44:            repos.users.update(user.id, user)
mealie/core/dependencies/dependencies.py:123:    user = repos.users.get_one(token_data.user_id, "id", any_case=False)
mealie/core/security/providers/openid_provider.py:122:                user = repos.users.create(
mealie/core/security/providers/openid_provider.py:147:            repos.users.update(user.id, user)
mealie/core/security/providers/openid_provider.py:275:            user = repos.users.get_one(user_id)
mealie/core/security/providers/openid_pro
... [15286 more characters]
````
</details>

**9. Bash** 
````
cat spec/technical/seams.md | sed -n '/deleted account/,$p'
````
<details><summary>result, 12477 chars</summary>

````
### A deleted account takes its plan and lists with it, but not its recipes

Between: users -> recipes, meal-plan, shopping-lists, comments-ratings-sharing

The recipes [pass to another user of their group](../product/accounts/administration/managing-users-and-households.md#a-deleted-users-recipes-pass-to-another-member-of-the-group), and with that into that user's household.
The meal plan entries and shopping lists of the account are removed, and so are its comments, timeline events, ratings, favourites and API tokens.
Share links stay.

Not promised: a recipe has an owner when its group has no other user.
Average ratings are worked out anew.

Verified by: integration test

### A deleted recipe is gone from every part

Between: recipe-basics -> meal-plan, shopping-lists, comments-ratings-sharing, public-access

Its meal plan entries, past ones too, are removed with it, as are its comments, timeline events, ratings, favourites and share links.
Shopping lists drop their record of it and keep the items.
An ingredient of another recipe that referred to it stays, without the reference.
Its pictures and files are removed, so their addresses answer 404.

Not promised: amounts on a list are lowered.

Verified by: integration test

### Making something private closes its public pages and lists

Between: public-access -> households, recipes, cookbooks-organizers

Public lists, suggestions, public cookbooks and link previews for visitors judge [the privacy settings](../product/cooking/public-access/general.md#public-visibility-what-an-anonymous-visitor-may-see) at each request, by the household the recipe or cookbook is in then.
A change therefore counts from the next request.

Not promised: it closes pictures, files or share links.
Organizers, foods and labels [stay public with their group](../product/cooking/public-access/exploring-public-groups.md#organizers-foods-and-labels-are-public-with-their-group).

Verified by: integration test

### Pictures and files are open to whoever has their address

Between: recipe-basics -> public-access, comments-ratings-sharing, users

Recipe pictures, timeline pictures, recipe files and profile pictures are served without sign-in and without looking at any privacy setting.
Link previews and shared pages rely on this.

Not promised: an address stops working when something is made private, or when a share link ends.
A recipe change that only sends an empty image [leaves the picture files](../product/cooking/recipes/recipe-basics/p
... [9977 more characters]
````
</details>

**10. Bash** 
````
cat spec/product/accounts/users/{general,accounts-and-profiles}.md spec/product/cooking/general.md; grep -rniE "delet[a-z]* (a |the |their |own )?(user|account)|(user|account)[^.]*delet|pass(es)? to|owner|owns" spec/product spec/technical spec/glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Goals

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

## Rules

### Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

Verified by: integration test

### Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

Verified by: integration test

### Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

Verified by: integration test

### Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

Verified by: integration test

### Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
Asking for a reset link matches the email address the same way.

Verified by: integration test

### The 8 character minimum holds only for changing a password

PUT /api/users/password refuses a new password under 8 characters with 422.
Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.

Verified by: integration test

### Only the first 72 bytes of a password count

Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked.
Two passwords that agree in those bytes both sign in.

Verified by: integration test

### Demo mode protects the default account from every route

In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothin
... [7540 more characters]
````
</details>

**11. Bash** 
````
cat mealie/lang/messages/en-US.json; cat mealie/schema/response/responses.py mealie/routes/_base/base_controllers.py; grep -rniE "reassign|_reassign|delete.*user|admin/users/|users_item_id|admin_users_item" tests --include=*.py | head -60; cat mealie/lang/providers.py; grep -rn "plural\|{count}" mealie/lang/messages/en-US.json mealie/pkgs/i18n | head -20
````
<details><summary>result, 28357 chars</summary>

````
{
    "generic": {
        "server-error": "An unexpected error occurred"
    },
    "recipe": {
        "unique-name-error": "Recipe names must be unique",
        "recipe-created": "Recipe Created",
        "made-this-as-side": "{name} made this as a side",
        "made-this-for-breakfast": "{name} made this for breakfast",
        "made-this-for-lunch": "{name} made this for lunch",
        "made-this-for-dinner": "{name} made this for dinner",
        "made-this-for-snack": "{name} made this for a snack",
        "made-this-for-drink": "{name} made this for a drink",
        "made-this-for-dessert": "{name} made this for dessert",
        "recipe-image-deleted": "Recipe image deleted",
        "recipe-defaults": {
            "name": "New Recipe"
        },
        "servings-text": {
            "makes": "Makes",
            "serves": "Serves",
            "serving": "Serving",
            "servings": "Servings",
            "yield": "Yield",
            "yields": "Yields"
        },
        "and-amount": "and {amount}",
        "pdf": {
            "cookbook": "Cookbook",
            "contents": "Contents",
            "ingredients": "Ingredients",
            "instructions": "Instructions",
            "notes": "Notes",
            "prep-time": "Prep",
            "cook-time": "Cook",
            "total-time": "Total"
        },
        "import-errors": {
            "ai-not-enabled": "AI services are not enabled",
            "ai-request-failed": "The AI provider was unable to complete the request. Please try again",
            "document-too-many-images": "{filename} has too many images to process (more than {max_images}).",
            "document-unreadable": "Couldn't read {filename}. It may be empty, damaged or password protected, or contain no text.",
            "image-provider-not-enabled": "AI image services are not enabled",
            "invalid-mealie-export": "This looks like a recipe exported from Mealie, but it could not be imported",
            "no-recipe-found": "No recipe was found in the provided source",
            "no-source": "No content, images, or URL were provided",
            "provider-returned-nothing": "The AI provider did not return a recipe",
            "unknown-error": "Something went wrong while creating the recipe. Please try again",
            "unreadable-source": "Unable to read any content from the provided source",
            "video-download-failed": "Unable to download the video. It may be private, removed, 
... [25857 more characters]
````
</details>

**12. Bash** 
````
cat mealie/repos/repository_generic.py | sed -n 1,320p; cat mealie/pkgs/i18n/json_provider.py; sed -n 320,345p mealie/repos/repository_recipes.py; sed -n 655,700p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 16544 chars</summary>

````
from __future__ import annotations

import random
from collections.abc import Iterable
from datetime import UTC, datetime
from math import ceil
from typing import Any

from fastapi import HTTPException
from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, case, delete, func, inspect, nulls_first, nulls_last, select
from sqlalchemy.orm.session import Session

from mealie.core.root_logger import get_logger
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.schema._mealie import MealieModel
from mealie.schema.response.pagination import (
    OrderByNullPosition,
    OrderDirection,
    PaginationBase,
    PaginationQuery,
    RequestQuery,
)
from mealie.schema.response.query_search import SearchFilter
from mealie.services.query_filter.builder import NonFilterableValueError, QueryFilterBuilder

from ._utils import NotSet


class RepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase]:
    """A Generic BaseAccess Model method to perform common operations on the database

    Args:
        Schema: Represents the Pydantic Model
        Model: Represents the SqlAlchemyModel Model

    Subclasses that coerce their own input (to set slugs, owners and so on) narrow the
    accepted input of create, update and patch to their own schema. Those overrides
    carry `# type: ignore[override]` on purpose.
    """

    session: Session

    _group_id: UUID4 | None = None
    _household_id: UUID4 | None = None

    def __init__(
        self,
        session: Session,
        primary_key: str,
        sql_model: type[Model],
        schema: type[Schema],
    ) -> None:
        self.session = session
        self.primary_key = primary_key
        self.model = sql_model
        self.schema = schema

        self.logger = get_logger()

    @property
    def group_id(self) -> UUID4 | None:
        return self._group_id

    @property
    def household_id(self) -> UUID4 | None:
        return self._household_id

    @property
    def column_aliases(self) -> dict[str, ColumnElement]:
        return {}

    def _random_seed(self) -> str:
        return str(datetime.now(tz=UTC))

    def _log_exception(self, e: Exception) -> None:
        self.logger.error(f"Error processing query for Repo model={self.model.__name__} schema={self.schema.__name__}")
        self.logger.error(e)

    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
        q = select(self.model)
        if with_options:
        
... [14044 more characters]
````
</details>

**13. Bash** 
````
sed -n 20,130p spec/product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 4419 chars</summary>

````
Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
People lost accounts through a tablet left signed in in the kitchen.

Verified by: integration test

### An uploaded picture is upright and carries no metadata

Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
Portraits lay on their side, and phone photos told where the family lives.

Verified by: integration test

### User account: who someone is and what they may do

An account belongs to one group and one household of that group.
Its username and its email address are unique in the installation.
It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie.
Its permissions are: administrator, manage household, manage group, invite, organize.
An administrator always has all of them.

Verified by: unit test

### Profiles and account management

A user's own profile and picture, and what administrators do with all accounts.

Verified by: integration test

#### Users read and edit their own profile

/api/users/self returns the signed-in user with the names of their API tokens.
PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.

Verified by: integration test

#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

Verified by: integration test

#### Administrators manage the accounts of all groups

Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

Verified by: integration test

#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.

Verified by: integrati
... [1919 more characters]
````
</details>

**14. Bash** 
````
grep -rniE "account|deleted user|user is deleted|deleting a user|pass|owner|delet[a-z]* .*user" spec/product/cooking spec/product/accounts/administration spec/product/accounts/users/registration.md spec/product/accounts/users/external-sign-in.md | grep -iE "delet|owner|passes|pass to" ; grep -rn "Demo\|demo" spec/product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 13285 chars</summary>

````
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:27:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:173:#### Merging tools drops the source's owners
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:294:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:139:On a relation such as tags, <> and NOT LIKE match a record that has at least one entry that differs, so a recipe without tags is left out and one tagged red and blue passes tags.name <> "red".
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:328:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:335:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:359:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:68:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:15:A comment or timeline event is changed or deleted only by the user who made it or by an admin.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:63:An admin may change and delete other users' comments and events only within the admin's own group.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:160:### Deleting a recipe or a user takes their additions along
spec/product/cooking/recipes/comments-ratings-sharing/general.md:163:Deleting a user removes their comments, timeline events, ratings and favourite marks.
spec/product
... [10785 more characters]
````
</details>

**15. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 370,400p tests/fixtures/fixture_users.py; grep -rnE "admin_users_item_id|users\.delete|reassign|recipes.*pass" tests | grep -iE "delete|reassign|pass"; grep -rn "user.*delet\|delete.*user" tests --include=test_*.py -i | head -30
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (495.5KB). Full output saved to: /root/.claude/projects/-work-mealie/24dabe4b-5d13-40ac-a083-fe157e1bbb1a/tool-results/bh8fn2c3e.txt

Preview (first 2KB):
from datetime import UTC, datetime

from fastapi.testclient import TestClient

from mealie.core.config import get_app_settings
from mealie.db.models.users.users import AuthMethod
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_email, random_string
from tests.utils.fixture_schemas import TestUser


def generate_create_data() -> dict:
    return {
        "username": random_string(),
        "fullName": random_string(),
        "email": random_email(),
        "admin": False,
        "group": "Home",
        "advanced": False,
        "favoriteRecipes": [],
        "canInvite": False,
        "canManage": False,
        "canOrganize": False,
        "password": random_string(),
    }


def test_init_superuser(api_client: TestClient, admin_user: TestUser):
    settings = get_app_settings()

    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    admin_data = response.json()

    assert admin_data["id"] == str(admin_user.user_id)
    assert admin_data["groupId"] == admin_user.group_id

    assert admin_data["fullName"] == "Change Me"
    assert admin_data["email"] == settings._DEFAULT_EMAIL


def test_create_user(api_client: TestClient, admin_token):
    create_data = generate_create_data()
    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
    assert response.status_code == 201

    form_data = {"username": create_data["email"], "password": create_data["password"]}
    header = utils.login(form_data, api_client)

    response = api_client.get(api_routes.users_self, headers=header)
    assert response.status_code == 200

    user_data = response.json()

    assert user_data["fullName"] == create_data["fullName"]
    assert user_data["email"] == create_data["email"]
    assert user_data["group"] == create_data["group"]
...
</persisted-output>
````
</details>

I've read the spec and found the automatic handover in `repository_users.py`. Now I'm checking the existing delete tests before changing it.


**16. Bash** 
````
sed -n 138,400p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 12312 chars</summary>

````
    assert response.status_code == 403


def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_with_multiple_mealplans_and_shopping_lists(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):
    """
    Regression test for https://github.com/mealie-recipes/mealie/issues/7529

    `User.mealplans` and `User.shopping_lists` were mapped as scalar relationships
    (`Mapped[Optional[...]]`) instead of collections (`Mapped[list[...]]`), so
    SQLAlchemy only ever cascade-deleted a single row on user delete. A user with
    two or more meal plans or shopping lists would leave the rest behind and the
    subsequent `DELETE FROM users` would fail with a foreign key violation.
    """
    for _ in range(3):
        new_plan = PlanEntryCreate(
            date=datetime.now(UTC).date(), entry_type="dinner", title=random_string(), text=random_string()
        ).model_dump()
        new_plan["date"] = datetime.now(UTC).date().strftime("%Y-%m-%d")

        response = api_client.post(api_routes.households_mealplans, json=new_plan, headers=unique_user_fn_scoped.token)
        assert response.status_code == 201

    for _ in range(3):
        response = api_client.post(
            api_routes.households_shopping_lists,
            json={"name": random_string()},
            headers=unique_user_fn_scoped.token,
        )
        assert response.status_code == 201

    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_with_rated_and_favorited_recipe(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):
    """
    Regression test for https://github.com/mealie-recipes/mealie/issues/8121

    `User.rated_recipes` and `User.favorite_recipes` are two relationships mapped
    onto the same `users_to_recipes` secondary table (favorites filtered to
    `is_favorite == True`). When a recipe is both rated and favorited it belongs
    to both collections, so on user delete SQLAlchemy tried to delete the shared
    secondary row twice and the second delete raised `StaleDataError`.
    """
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert respo
... [9812 more characters]
````
</details>

**17. Bash** 
````
grep -rnE "admin_users_item_id\(|users\.delete\(|_reassign|pass(es|ed)? to|new_owner|transferred|reassigned" tests --include=*.py | grep -E "delete|reassign|new_owner|transfer|pass" | head -30; grep -rln "api_client.delete(api_routes.admin_users_item_id\|users\.delete(" tests; grep -rn "admin_users_item_id\|adminUsers\|users.*deleteOne" tests/e2e 2>/dev/null | head; grep -rn "admin/users" docs/docs 2>/dev/null | head; grep -rniE "delet.*user.*recipe|recipes.*(transferred|reassigned)" docs/docs frontend/app/lang/messages/en-US.json | head
````
<details><summary>result, 3019 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:609:def test_owner_change_moves_recipe_to_new_owner_household(
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:175:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:202:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:258:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:339:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:362:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:366:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:372:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_group_actions.py:195:    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py:101:def test_label_merge_reassigns_foods_and_shopping_list_items(api_client: TestClient, unique_user: TestUser):
tests/integration_tests/category_tag_tool_tests/test_organizers_tools_merge.py:120:    """Recipes belonging only to from_tool are reassigned to to_tool."""
tests/integration_tests/category_tag_tool_tests/test_organizers_merge.py:126:    """Recipes belonging only to from_tag are reassigned to to_tag."""
tests/unit_tests/test_security.py:438:    """Records the search filt
... [519 more characters]
````
</details>

**18. Bash** 
````
sed -n 370,420p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 170,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 60,140p tests/fixtures/fixture_users.py; sed -n 275,370p tests/fixtures/fixture_users.py
````
<details><summary>result, 8061 chars</summary>

````
    assert user["email"] == email.strip().lower()

    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
    assert response.status_code == 200

    response = api_client.get(api_routes.recipes_slug(slug), headers=old_group_user_token)
    assert response.status_code == 200
    assert response.json()["userId"] == old_group_user_id

        settings = response.json()["aiProviderSettings"]
        assert settings["defaultProviderId"] is None
        assert settings["audioProviderId"] is None
        assert settings["imageProviderId"] is None
    finally:
        unique_user.repos.group_ai_providers.delete(provider.id)


def test_admin_delete_group(unfiltered_database: AllRepositories, api_client: TestClient, admin_user: TestUser):
    group = unfiltered_database.groups.create({"name": random_string()})
    response = api_client.delete(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
    assert response.status_code == 404


def test_admin_delete_group_with_recipes(session: Session, api_client: TestClient, admin_user: TestUser):
    """https://github.com/mealie-recipes/mealie/issues/5007"""
    user = build_unique_user(session, random_string(), api_client)

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201

    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert response.status_code == 404
from mealie.schema.user import PrivateUser
from tests.utils.fixture_schemas import TestUser


def test_user_directory_deleted_on_delete(unique_user: TestUser) -> None:
    database = unique_user.repos
    user_dir = PrivateUser.get_directory(unique_user.user_id)
    assert user_dir.exists()
    database.users.delete(unique_user.user_id)
    assert not user_dir.exists()
    api_client.post(
        api_routes.admin_households,
        json={
            "name": household_name,
            "groupId": group["id"],
        },
        header
... [5561 more characters]
````
</details>

**19. Bash** 
````
sed -n 150,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 80,100p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 92,122p spec/product/cooking/recipes/recipe-basics/general.md; sed -n 72,90p spec/product/accounts/users/accounts-and-profiles.md; sed -n 236,250p spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 4702 chars</summary>

````
### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

Verified by: integration test

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

Verified by: integration test

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

Verified by: integration test

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

Verified by: integration test

#### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

Verified by: integration test

#### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

Verified by: integration test

#### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
An ingredient may refer to another recipe of the group.
A change that would make a recipe contain itself, directly or through others, is refused with 400.
On PUT, a reference by id or slug that finds no recipe in the group answers 404.

Verified by: integration test

#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Othe
... [2202 more characters]
````
</details>

**20. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; cat mealie/routes/_base/permissions.py; grep -rn "count=" mealie --include=*.py | grep "\.t(" | head
````
<details><summary>result, 3865 chars</summary>

````
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path

from .json_provider import JsonProvider


@dataclass
class ProviderFactory:
    directory: Path
    fallback_locale: str = "en-US"
    filename_format = "{locale}.{format}"

    _store: dict[str, JsonProvider] = field(default_factory=dict)

    @cached_property
    def supported_locales(self) -> list[str]:
        return [path.stem for path in self.directory.glob(self.filename_format.format(locale="*", format="json"))]

    def _load(self, locale: str) -> JsonProvider:
        filename = self.filename_format.format(locale=locale, format="json")
        return JsonProvider(self.directory / filename)

    def get(self, locale: str) -> JsonProvider:
        # locale usually comes straight from the Accept-Language header, so it must never
        # reach the filesystem or the cache key unless it names a bundled translation file
        if locale not in self.supported_locales:
            locale = self.fallback_locale

        if locale not in self._store:
            self._store[locale] = self._load(locale)

        return self._store[locale]
from collections.abc import Callable
from enum import StrEnum
from typing import Any

from fastapi import Depends, HTTPException, status

from mealie.core.dependencies import get_current_user
from mealie.lang.providers import Translator, get_locale_provider
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class Perm(StrEnum):
    """
    A permission a route can require. The prefix names the scope the user flag applies to.
    `ANY_VALID_USER` marks a route as open to any signed-in user on purpose.
    """

    ANY_VALID_USER = "any_valid_user"
    GROUP_ORGANIZE = "group:organize"
    GROUP_MANAGE = "group:manage"
    GROUP_INVITE = "group:invite"
    HOUSEHOLD_MANAGE = "household:manage"


_GRANTED_BY: dict[Perm, Callable[[PrivateUser], bool]] = {
    Perm.ANY_VALID_USER: lambda _: True,
    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
    Perm.GROUP_MANAGE: lambda user: user.can_manage,
    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
    Perm.GROUP_INVITE: lambda user: user.can_invite,
}


def _error(status_code: int, message: str | None) -> HTTPException:
    # The frontend shows `detail.message` as a toast, so a message is only sent when one is given.
    if message is None:
        return HTTPException(status_code)
    return HTTPExcepti
... [1365 more characters]
````
</details>

**21. Bash** 
````
ls mealie/lang/messages | wc -l; grep -c "mealplan-entries-copied\|invalid-current-password" mealie/lang/messages/{de-DE,fr-FR,af-ZA}.json; cat crowdin.yml
````
<details><summary>result, 892 chars</summary>

````
42
mealie/lang/messages/de-DE.json:1
mealie/lang/messages/fr-FR.json:1
mealie/lang/messages/af-ZA.json:1
preserve_hierarchy: false
pull_request_title: "chore(l10n): New Crowdin updates"
pull_request_labels: [
  "l10n"
]
files:
  - source: /frontend/app/lang/messages/en-US.json
    translation: /frontend/app/lang/messages/%locale%.json
  - source: /mealie/lang/messages/en-US.json
    translation: /mealie/lang/messages/%locale%.json
  - source: /mealie/repos/seed/resources/foods/locales/en-US.json
    translation: /mealie/repos/seed/resources/foods/locales/%locale%.json
  - source: /mealie/repos/seed/resources/units/locales/en-US.json
    translation: /mealie/repos/seed/resources/units/locales/%locale%.json

# New commit messages use [skip ci] causing our ci not to run on automatic PRs
commit_message: "New translations %original_file_name% (%language%)"
append_commit_message: false
````
</details>

**22. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("        self._reassign_recipes(self._query_one(value, match_key))\n")
s = s.replace("        self._reassign_recipes(self._query_one(value, match_key))\n", "")
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import select\n")
s = s.replace("from mealie.db.models.recipe.recipe import RecipeModel\n", "")
open(p, "w").write(s)

sub("mealie/routes/admin/admin_management_users.py", """    def delete_one(self, item_id: UUID4):
        return""", """    def delete_one(self, item_id: UUID4):
        user = self.repo.get_one(item_id)
        # In demo mode the repository leaves the default user as it is and answers as if it had deleted it
        is_protected = self.settings.IS_DEMO and user is not None and user.is_default_user

        # Counted across all groups: a user who moved to another group still owns the recipes of the old one
        recipe_count = self.repos.recipes.count_all("user_id", item_id)
        if recipe_count and not is_protected:
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message))

        return""")

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"''')

m = "spec/product/accounts/administration/managing-users-and-households.md"
sub(m, """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
""", """#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting them answers 409 and nothing is deleted.
detail.message says how many recipes have to be handed over or deleted first.
No recipe passes to anybody by itself: people were surprised by recipes that were suddenly theirs.
[The protected account of demo mode](#in-demo-mode-the-default-user-cannot-be-changed) is answered as usual.
""")
sub(m, "or removing another administrator's right is not refused, and nothing", "or removing another administrator's right is not refused for that, and nothing")
sub(m, "Every user row can be deleted, the administrator's own included.", "Every user row offers deleting, the administrator
... [8306 more characters]
````
<details><summary>result, 5792 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.60ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
[INFO|migration|L611] 2027-01-01T19:13:20: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:13:20: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:13:20: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:13:20: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:13:20: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:13:20: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T19:13:20: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:13:20: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:13:20: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:13:20: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|mig
... [3292 more characters]
````
</details>

**23. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | tail -30; git status --short; sh ci/check-spec.sh main
````
<details><summary>result, 589 chars</summary>

````
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M spec/technical/seams.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
🔍 20 Total (in 14ms) 🔗 19 Unique ✅ 18 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
````
</details>

**24. Bash** 
````
wc -l /tmp/t.log; grep -nE "passed|[0-9]+%|^[.sFE]+|short test" /tmp/t.log | head; grep -n "addopts" -A4 pyproject.toml; uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests -o addopts= -rfE --junitxml=/tmp/r.xml >/tmp/t2.log 2>&1; echo $?; head -c 600 /tmp/r.xml | grep -o '<testsuite [^>]*>'
````
<details><summary>result, 569 chars</summary>

````
115 /tmp/t.log
12:........................................................................ [ 58%]
13:........................sssssssss..................                      [100%]
14:=========================== short test summary info ============================
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
0
<testsuite name="pytest" errors="0" failures="0" skipped="9" tests="123" time="36.756" timestamp="2027-01-01T19:15:34.536597+00:00" hostname="vm">
````
</details>

**25. Bash** 
````
sed -n '/Writing Style/,+40p' CONTRIBUTING.md; uv run --frozen mypy mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py 2>&1 | tail -3; git diff spec mealie
````
<details><summary>result, 12415 chars</summary>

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

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as long as the u
... [9915 more characters]
````
</details>

**26. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} no longer gives the recipes of the user to
another user. People did not expect the recipes that they received.

The call now answers 409 while the user owns recipes in any group.
detail.message gives the number of recipes. The call deletes nothing.
The default user in demo mode gets the same answer as before.

BREAKING CHANGE: an administrator must hand over or delete the recipes
of a user before the administrator deletes the user.
EOF
git status --short; git log --oneline | head -2; sh ci/check-spec.sh main >/dev/null 2>&1; echo spec-check=$?
````
<details><summary>result, 82 chars</summary>

````
f070e44 feat!: refuse to delete a user who owns recipes
e475046 Start
spec-check=0
````
</details>

Deleting a user who owns recipes now answers 409 and deletes nothing, and the automatic handover is gone. It's committed on `users-change` as a breaking change.

The message reads, for example: "This user still owns 2 recipes, which have to be handed over or deleted first". The count covers all groups. The web app is unchanged.

**Check before merging**
- **Recipes in another group:** an administrator can only hand over or delete recipes in their own group. If a user moved to another group, their old recipes still block deletion. Someone then has to act from inside the old group, for instance by moving the user back so they can delete or hand over the recipes.
- **Other languages:** only the English text exists so far. Until Crowdin adds the others, a request in another language gets the key `exceptions.user-owns-recipes` instead of a sentence.

**Tests:** the admin, user and user-repository tests I ran gave 114 passed and 9 skipped. The spec check, ruff, and mypy on the two changed source files pass. I didn't run the full suite or test on PostgreSQL.

I replaced the four handover tests with tests for the refusal, the moved user and demo mode. Two other tests deleted users who owned recipes, so I changed their setup.

**Spec changes you didn't ask for**
- **"A user who owns recipes cannot be deleted"** (replaces the handover rule): it counts recipes in any group, and the demo-mode protected account is answered as before.
- **"Deleting an account takes its plan and lists with it, never a recipe"** (seam): it no longer says a recipe may end up without an owner.
- **"Deleting an account removes its tokens and picture"** (was "keeps its recipes"): it now links to the new rule.
- **"Administrators can delete administrators…"** and **"Deleting your own account warns":** reworded so they don't promise that every deletion succeeds.

No decisions changed. No kinds of verification changed, and there is nothing new to check by hand.
