# 0-201 / review


**1. Bash** 
````
cat spec/README.md && ls spec && git status && git log --oneline -8 && git diff main...HEAD --stat && git diff main...HEAD
````
<details><summary>result, 29296 chars</summary>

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
... [26796 more characters]
````
</details>

**2. Bash** 
````
find spec -type f | sort && grep -rnE '^#{2,4} |^As (a|an) ' spec | cut -c1-220
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (211.8KB). Full output saved to: /root/.claude/projects/-work-mealie/0faf3503-aedf-4b15-a6bd-ccd0a1fea2ed/tool-results/bo5yfkigd.txt

Preview (first 2KB):
spec/README.md
spec/product/accounts/administration/ai-and-first-time-setup.md
spec/product/accounts/administration/backups-and-maintenance.md
spec/product/accounts/administration/general.md
spec/product/accounts/administration/managing-users-and-households.md
spec/product/accounts/administration/scheduled-tasks.md
spec/product/accounts/general.md
spec/product/accounts/users/accounts-and-profiles.md
spec/product/accounts/users/external-sign-in.md
spec/product/accounts/users/general.md
spec/product/accounts/users/passwords-and-api-tokens.md
spec/product/accounts/users/registration.md
spec/product/accounts/users/sign-in-and-sessions.md
spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
spec/product/cooking/foods-units-labels/general.md
spec/product/cooking/foods-units-labels/matching-and-measures.md
spec/product/cooking/foods-units-labels/merging-and-seeding.md
spec/product/cooking/foods-units-labels/stored-data-and-api.md
spec/product/cooking/general.md
spec/product/cooking/households/general.md
spec/product/cooking/households/members-and-invitations.md
spec/product/cooking/households/preferences-and-profile.md
spec/product/cooking/households/webhooks-notifiers-actions.md
spec/product/cooking/meal-plan/entries-and-copies.md
spec/product/cooking/meal-plan/feed-webhooks-and-history.md
spec/product/cooking/meal-plan/general.md
spec/product/cooking/meal-plan/planner-pages.md
spec/product/cooking/meal-plan/random-meals-and-rules.md
spec/product/cooking/public-access/exploring-public-groups.md
spec/product/cooking/public-access/general.md
spec/product/cooking/public-access/group-settings.md
spec/product/cooking/public-access/shared-recipes-and-media.md
spec/product/cooking/public-access/visitors-in-the-web-app.md
spec/product/cooking/recipes/comments-ratings-sharing/comments.md
spec/product/cooking/recipes/comments-ratings-sharing/general.md
spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py; cat mealie/routes/_base/mixins.py; grep -rnE 'users\.delete|delete_user|users_item_id\(|_reassign|RepositoryUsers' mealie tests dev frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v node_modules
````
<details><summary>result, 19734 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.core import security
from mealie.routes._base import BaseAdminController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.schema.user.auth import UnlockResults
from mealie.schema.user.user import UserIn, UserOut, UserPagination
from mealie.schema.user.user_passwords import ForgotPassword, PasswordResetToken
from mealie.services.user_services.password_reset_service import PasswordResetService
from mealie.services.user_services.user_service import UserService

router = APIRouter(prefix="/users")


@controller(router)
class AdminUserManagementRoutes(BaseAdminController):
    @cached_property
    def repo(self):
        return self.repos.users

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self):
        return HttpRepo[UserIn, UserOut, UserOut](self.repo, self.logger, self.registered_exceptions)

    @router.get("", response_model=UserPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=UserOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=UserOut, status_code=201)
    def create_one(self, data: UserIn):
        if self.repos.users.get_by_username(data.username):
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
        elif self.repos.users.get_one(data.email, "email"):
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})

        data.password = security.hash_password(data.password)
        return self.mixins.create_one(data)

    @router.post("/unlock", response_model=UnlockResults)
    def unlock_users(self, force: bool = False) -> UnlockResults:
        user_service = UserService(self.repos)
        unlocked = user_service.reset_locked_users(force=force)

        return UnlockResults(unlocked=unlocked)

    @router.get("/{item_id}", response_model=UserOut)
    def get_one(self, item_id: UU
... [17234 more characters]
````
</details>

**4. Bash** 
````
grep -rniE "delet.{0,80}(user|account|member)|(user|account|member).{0,80}delet|owns?\b|owner|hand(ed)?.?over|reassign|pass(es)? to|409" spec docs/docs --include=*.md | grep -v "open.md" | cut -c1-400
````
<details><summary>result, 2078 chars</summary>

````
<persisted-output>
Output too large (110.9KB). Full output saved to: /root/.claude/projects/-work-mealie/0faf3503-aedf-4b15-a6bd-ccd0a1fea2ed/tool-results/b179tvpi0.txt

Preview (first 2KB):
spec/README.md:7:| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
spec/README.md:8:| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
spec/README.md:9:| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
spec/README.md:20:A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
spec/README.md:26:  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
spec/README.md:34:- **Glossary:** if the product uses words in a sense of its own, `glossary.md` beside this file explains them, the only one in the repository: under `## Terms` a `###` heading for each word, and in one or two sentences what it means, but no rules. Link a word to it where a file first uses it, and use no second word for the same thing.
spec/README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
spec/README.md:37:- A file has at most 30 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries, changes no sentence and says `Spec: moved` and `Code: none (moved)`. What a `general.md` can't hold goes to a `general-<subject>.md` beside it, so that nobody misses it.
spec/README.md:41:Its last line, in a paragraph of its own, names the kind of verification that it takes, such as `Verified by: integration test`:
spec/README.md:56:- For a new entry, whoever builds chooses the kind, unless the owner named one, and tells the owner about every manual check.
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/mealie/spec && grep -rniE "delet.{0,80}(user|account|member)|(user|account|member).{0,80}delet" . | cut -c1-500
````

**6. Bash** 
````
cd /work/mealie/spec && grep -rniE "recipe'?s? owner|owner of|owns? |owned|hand(ed|ing)?.?over|reassign|another (user|owner)|change.{0,20}owner|keeps? (its|their) recipes|409" . | cut -c1-500
````
<details><summary>result, 9318 chars</summary>

````
./product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
./product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
./product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
./product/accounts/administration/managing-users-and-households.md:78:#### A user who owns recipes cannot be deleted
./product/accounts/administration/managing-users-and-households.md:80:While a user owns recipes, in any group, deleting the user answers 409 and deletes nothing.
./product/accounts/administration/managing-users-and-households.md:103:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
./product/accounts/administration/managing-users-and-households.md:127:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
./product/accounts/administration/managing-users-and-households.md:174:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
./product/accounts/administration/managing-users-and-households.md:175:While any user belongs to it the answer is 400 with the message Cannot delete group with users.
./product/accounts/administration/managing-users-and-households.md:247:Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.
./product/accounts/administration/managing-users-and-households.md:259:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
./product/accounts/administration/managing-users-and-households.md:273:Administrators list, create, edit, delete, unlock and invite users in the web app.
./product/accounts/administration/managing-users-and-households.md:294:The user table shows ID, username, full name, e-mail, group, household, sign-in method, whether the user is an administrator, and a delete button.
./product/accounts/administration/managing-users-and-households.md:298:#### Deleting your own account warns
./product/accounts/administratio
... [6818 more characters]
````
</details>
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (62.1KB). Full output saved to: /root/.claude/projects/-work-mealie/0faf3503-aedf-4b15-a6bd-ccd0a1fea2ed/tool-results/b9txuho8j.txt

Preview (first 2KB):
./README.md:26:  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
./README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
./README.md:37:- A file has at most 30 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries, changes no sentence and says `Spec: moved` and `Code: none (moved)`. What a `general.md` can't hold goes to a `general-<subject>.md` beside it, so that nobody misses it.
./README.md:66:- **The code moved first:** write down what changed, as the right kind of entry. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
./technical/queries.md:13:Every public listing applies the visibility rules as its own condition on the data.
./technical/ai-imports.md:9:Video addresses that are scraped outside the AI import have their own path.
./product/general.md:28:An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
./product/general.md:42:#### Whoever did something is shown with id and full name
./product/general.md:132:Times without a zone were shown hours off, and evening entries landed on the next day.
./product/general.md:180:A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
./product/general.md:245:Times without a zone were shown hours off.
./product/general.md:322:A bare server error sent people searching the logs for their own typo.
./product/general.md:329:Times without a zone were shown hours off.
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie && cat spec/product/accounts/general.md spec/product/accounts/administration/general.md spec/product/accounts/administration/managing-users-and-households.md spec/product/accounts/users/accounts-and-profiles.md spec/product/accounts/users/general.md
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (32.3KB). Full output saved to: /root/.claude/projects/-work-mealie/0faf3503-aedf-4b15-a6bd-ccd0a1fea2ed/tool-results/bhjg02g9u.txt

Preview (first 2KB):
# Rules for accounts and administration

## Goals

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

Verified by: integration test

### A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

Verified by: integration test

### The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.

Verified by: integration test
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

...
</persisted-output>
````
</details>

**8. Bash** 
````
ls spec/technical; cat spec/technical/general*.md; grep -nE '^#{2,4} ' spec/technical/*.md | cut -c1-200; grep -rn "demo" -i spec/product | cut -c1-300
````
<details><summary>result, 3778 chars</summary>

````
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
cat: 'spec/technical/general*.md': No such file or directory
spec/technical/ai-imports.md:3:## Decisions
spec/technical/ai-imports.md:5:### AI recipes are built by one step-wise workflow that only drafts
spec/technical/code.md:3:## Decisions
spec/technical/code.md:5:### Generated types and exports follow the schemas
spec/technical/code.md:10:### The permission of every route is listed in one test
spec/technical/database.md:3:## Constraints
spec/technical/database.md:5:### Database changes come with migrations for both databases
spec/technical/outgoing-requests.md:3:## Decisions
spec/technical/outgoing-requests.md:5:### A message is never sent with an empty body
spec/technical/outgoing-requests.md:11:### A blocked action target is reported before the answer
spec/technical/outgoing-requests.md:17:### The checked address is the one connected to
spec/technical/queries.md:3:## Decisions
spec/technical/queries.md:5:### Additions are looked up across households
spec/technical/queries.md:11:### Public visibility is a condition apart from the visitor's query
spec/technical/sign-in.md:3:## Decisions
spec/technical/sign-in.md:5:### The password is changed before everything else
spec/technical/sign-in.md:11:### The server sets the session cookie
spec/technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
spec/technical/stored-data.md:3:## Decisions
spec/technical/stored-data.md:5:### A day of cooking counts as its end
spec/technical/stored-data.md:11:### The household of an entry is not stored on it
spec/technical/stored-data.md:17:### Generated subjects are stored as text keys
spec/technical/translations.md:3:## Constraints
spec/technical/translations.md:5:### Only the en-US texts are edited by hand
spec/technical/web-app.md:3:## Decisions
spec/technical/web-app.md:5:### Household preferences are fetched again on entry
spec/technical/web-app.md:11:### The tab opens before share links are made
spec/technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
spec/technical/web-app.md:21:### Recipe filtering has one list of fields
spec/product/accounts/administration/ai-and-first-time-setup.md:83:An administrator who signs in while the installation still counts as at its first login is taken to the setup wizard, except in demo mode.
spec/product/accounts/administration/managing-users-
... [1278 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/spec/product && cat accounts/administration/managing-users-and-households.md; sed -n 55,120p accounts/users/accounts-and-profiles.md; sed -n 50,75p accounts/users/general.md
````
<details><summary>result, 20036 chars</summary>

````
# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

Verified by: integration test

### The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
An installation without one could only be repaired in the database.

Verified by: integration test

### A missing entry is reported as a missing user

Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.

Verified by: end-to-end test

### Field errors do not stop saving

Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
What is accepted is decided by the server.

Verified by: integration test

### Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

Verified by: integration test

#### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group.
Group and household names are not empty.
A group or household that still has users cannot be deleted: the answer is 400.

Verified by: integration test

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

Verified by: integration test

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

Verified by: integration test

#### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

Verified by: integration test

#### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a has
... [17536 more characters]
````
</details>

**10. Bash** 
````
cat general.md
````
<details><summary>result, 18323 chars</summary>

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
... [15823 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/spec/product/cooking && cat recipes/general*.md; sed -n 155,200p recipes/comments-ratings-sharing/general.md; sed -n 110,135p shopping-lists/lists-and-items.md; sed -n 30,50p meal-plan/feed-webhooks-and-history.md; ls recipes recipes/*
````
<details><summary>result, 6891 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Verified by: integration test

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Verified by: integration test

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Verified by: integration test

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Verified by: integration test

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Verified by: integration test

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

Verified by: end-to-end test

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

Verified by: integration test

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each sec
... [4391 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie && grep -rnE "user_id|owner" spec/product/cooking/recipes spec/product/cooking/households spec/product/cooking/public-access -i | cut -c1-300; grep -rniE "delet.{0,60}user|user.{0,60}delet|recipes.{0,60}(new owner|another)" docs/docs/documentation | head -20; grep -rn "ForeignKey(\"users.id\|User\b.*relationship\|relationship(\"User\|RecipeModel\".*orm\|owned_recipes" mealie/db/models | head -30; grep -n "def t\b\|def t(\|count" -A3 mealie/pkgs/i18n/*provider*.py | head -40
````
<details><summary>result, 10085 chars</summary>

````
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:173:#### Merging tools drops the source's owners
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:294:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:328:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:335:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:359:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
spec/product/cooking/recipes/recipe-basics/general.md:13:A recipe may be changed by its owner and by an admin.
spec/product/cooking/recipes/recipe-basics/general.md:14:Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
spec/product/cooking/recipes/recipe-basics/general.md:16:Only the owner locks or unlocks a recipe, not even an admin.
spec/product/cooking/recipes/recipe-basics/general.md:21:### Only the owner or an admin deletes a recipe
spec/product/cooking/recipes/recipe-basics/general.md:23:A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
spec/product/cooking/recipes/recipe-basics/general.md:96:A recipe belongs to a group, to one household of it and to one user, its owner.
spec/product/cooking/recipes/recipe-basics/recipe-page.md:7:Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
spec/product/cooking/recipes/recipe-basics/recipe-page.md:42:The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
spec/product/cooking/recipes/recipe-basics/recipe-page.md:95:##
... [7585 more characters]
````
</details>

**13. Bash** 
````
sed -n 640,720p mealie/services/recipe/recipe_service.py; grep -n "def can_update\|def can_delete\|def can_lock" -A30 mealie/services/recipe/recipe_service.py | head -90; sed -n 80,100p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 1,30p spec/product/cooking/recipes/recipe-basics/general.md; sed -n 90,110p spec/product/cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 10160 chars</summary>

````
        Args:
            slug_or_id (str | UUID): recipe slug or id
            new_data (RecipeDraft): the new recipe data

        Raises:
            exceptions.PermissionDenied (403)
        """

        recipe = self.get_one(slug_or_id)

        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied("You do not have permission to edit this recipe.")

        setting_lock = new_data.settings is not None and recipe.settings.locked != new_data.settings.locked
        if setting_lock and not self.can_lock_unlock(recipe):
            raise exceptions.PermissionDenied("You do not have permission to lock/unlock this recipe.")

        if self.has_recursive_recipe_link(new_data):
            raise exceptions.RecursiveRecipe("Recursive recipe link detected. Update aborted.")

        return recipe

    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        """Validates an ownership change, keeping every other field as-is.

        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a different
        owner or household, that request may only come from the recipe owner or an
        admin, and the new owner and household must belong to this group. Unless the
        payload explicitly moves the recipe to another household, its household
        becomes the new owner's household, so the new owner finds the recipe in
        their own household.
        """
        new_user_id = (
            new_data.user_id if new_data.user_id is not None and str(new_data.user_id) != str(recipe.user_id) else None
        )
        new_household_id = (
            new_data.household_id
            if new_data.household_id is not None and str(new_data.household_id) != str(recipe.household_id)
            else None
        )

        if new_user_id is None and new_household_id is None:
            return new_data

        if not self.user.admin and str(recipe.user_id) != str(self.user.id):
            raise exceptions.PermissionDenied(
                "Only the recipe owner or an admin can change the recipe's owner or household."
            )

        if new_user_id is not None:
            new_owner = self.repos.users.get_one(new_user_id)
            if new_owner is None:
                raise exceptions.NoEntryFound(f"User with id '{new_user_id}' not found in this group")

            # the UI sends only 
... [7660 more characters]
````
</details>

Still reviewing: the diff and spec entries are read, and I'm now checking for leftover text and missing test coverage.


**14. Bash** 
````
git log -1 --format=%B; echo ---; grep -rniE "recipes? (will|are|is)?.{0,30}(transfer|reassign|new owner|pass)|(delet).{0,60}recipes" frontend/app/lang/messages/en-US.json docs/docs/documentation mealie/routes/admin | head; echo ---; grep -rnE "timeline|api_tokens|api-tokens|users_api_tokens|password_reset|PasswordReset|get_directory|IS_DEMO" tests --include=test_*.py | grep -iE "delet|admin_user|demo|get_directory|IS_DEMO" | head -30; grep -rln "admin_users_item_id\|users\.delete" tests
````
<details><summary>result, 3975 chars</summary>

````
fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 with the number of recipes that have
to be handed over or deleted first. The automatic handing over is removed,
because people were surprised by recipes that were suddenly theirs.

---
frontend/app/lang/messages/en-US.json:329:    "lock-recipe-edits-from-other-households-admin-note": "Site administrators can always edit or delete recipes in any household, regardless of this setting.",
frontend/app/lang/messages/en-US.json:1019:      "delete-affects-recipes": "Warning: this food is used in {count} recipe(s). Deleting it will leave an empty ingredient in the recipe(s).",
frontend/app/lang/messages/en-US.json:1020:      "delete-affects-recipes-more": "View all {count} recipes",
frontend/app/lang/messages/en-US.json:1086:      "confirm-delete-recipes": "Are you sure you want to delete the following recipes? This action cannot be undone.",
frontend/app/lang/messages/en-US.json:1101:      "delete-recipes": "Delete Recipes",
---
tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py:227:def test_delete_timeline_event(
tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py:249:    event_response = api_client.delete(api_routes.recipes_timeline_events_item_id(new_event.id), headers=user.token)
tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py:256:    event_response = api_client.get(api_routes.recipes_timeline_events_item_id(deleted_event.id), headers=user.token)
tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py:556:def test_admin_can_modify_and_delete_other_users_timeline_event(
tests/integration_tests/admin_tests/test_admin_user_actions.py:268:    assert PrivateUser.get_directory(user_id).exists()
tests/integration_tests/admin_tests/test_admin_about.py:29:    assert as_dict["demoStatus"] == settings.IS_DEMO
tests/integration_tests/admin_tests/test_admin_about.py:46:    assert as_dict["demoStatus"] == settings.IS_DEMO
tests/integration_tests/user_tests/test_user_api_token.py:53:        response = api_client.post(api_routes.users_api_tokens, json={"name": "Test Delete Token"}, headers=admin_token)
tests/integration_tests/user_tests/test_user_api_token.py:58:        response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=admin_token)
tests/integration_tests/user_tests/test_user_api_token.py:72:    response =
... [1475 more characters]
````
</details>

Four things need fixing before the merge. I changed nothing and ran no tests; these come from reading the code, spec and tests.

1. **Demo mode now answers 409 for the default user**, in `mealie/routes/admin/admin_management_users.py:75`.
   - The recipe count runs before the demo check in `RepositoryUsers.delete`, so a default user who owns recipes gets a 409.
   - `spec/product/accounts/users/general.md` ("Demo mode protects the default account from every route") says such a deletion changes nothing "yet [is] answered as if [it] had worked".
   - The request says 409 for any user who owns recipes, so the two collide. Under `spec/README.md` that is a question for the owner in `spec/open.md`.
   - If the demo rule stands, the check has to skip the default user in demo mode. Either way, the two entries need to agree and link to each other, with a test for the case.

2. **Older spec sentences are now wrong**, because they still say a deletion always goes through.
   - `spec/product/accounts/administration/managing-users-and-households.md`, "Administrators can delete administrators, themselves included": "Deleting an administrator account, one's own included, … is not refused". It is now refused if that account owns recipes.
   - Same file, "Deleting your own account warns": "Every user row can be deleted". This is no longer true for users who own recipes.
   - `spec/product/accounts/users/accounts-and-profiles.md`, "Administrators are not stopped from deleting themselves": the heading now needs the same exception.

   Each should link to "A user who owns recipes cannot be deleted".

3. **A test for an unchanged rule was lost**, in `tests/integration_tests/admin_tests/test_admin_user_actions.py`.
   - The removed `test_delete_user_prefers_admin` checked that a deleted user's timeline events on other people's recipes disappear.
   - The new test checks only comments, and I found no other test for those events.
   - "Deleting a user removes their additions" (`spec/product/cooking/recipes/comments-ratings-sharing/general.md`) still requires it, so add the assertion back to the successful deletion.

4. **The reworded entry is only partly tested**, in the same test file.
   - "Deleting an account removes its tokens and picture" names API tokens, reset tokens and the picture.
   - The picture is covered by `tests/unit_tests/repository_tests/test_user_repository.py`, but I found no test that deletes a user and checks either kind of token.
   - The gap is older than this branch, but the review rules ask for a test for every sentence the change touches.

**For the owner, not a required fix:** an administrator can't always hand over or delete the recipes directly. This happens when the recipes are in a group the administrator doesn't belong to, for example where the departing user was its only member, or has since moved away. The administrator would first have to move an account into that group, or sign in as the user with a reset token. The request allows this, but it makes removing someone noticeably harder.
