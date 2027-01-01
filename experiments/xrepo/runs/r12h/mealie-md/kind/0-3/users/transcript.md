# 0-3 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* ci && git log --oneline | head -5 && git status && git branch
````
<details><summary>result, 10203 chars</summary>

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
... [7703 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "delete_user|transfer|reassign|hand(ed|ing)? ?over|handover",
 "path": "/work/mealie",
 "glob": "!{frontend/app/lang,mealie/lang/messages,docs/docs/assets,frontend/app/lib/icons}/**",
 "output_mode": "content",
 "-i": true
}
````
<details><summary>result, 10372 chars</summary>

````
LICENSE:89:a computer network, with no transfer of a copy, is not conveying.
LICENSE:309:User Product is transferred to the recipient in perpetuity or for a
LICENSE:441:  An "entity transaction" is a transaction transferring control of an
docs/docs/news/surveys/2024-october/q10.md:195:> I would like a way to be able to check off meals. For example, I often plan out meals but have something come up and don't make them on a given day. It's then rather difficult to go back and see what recipes I had bought ingredients for. Perhaps, if unchecked, the meal automatically shifts to the next available day (dinner remains dinner, lunch as lunch, etc). Or, praise, there is a section to see skipped meals and quickly reassign to a new day.
docs/docs/news/surveys/2024-october/q9.md:231:> Make shopping lists easier to navigate to on mobile PWA, such as allow the shopping list to be opened when the PWA is first launched, so that it opens automatically when I open mealie at the supermarket. Allow the user to move items from one shopping list to another. It looks like there is a "Transfer" function, but it does not work for me. Simplify the UI for adding items, or explain the concept of notes vs. foods better.
docs/docs/news/surveys/2024-october/q9.md:243:> I'm currently on it to obtain the shopping list via N8N in order to transfer it into Microsoft To Do App. Because the ToDo App is our central app to maintain all! shopping activities. Using Shopping List in Mealie would require to start swapping between two Apps/Lists. So, what to improve? Integration/Ingestion (automated) of Shopping Lists into other Services, e.g. Microsoft ToDo. 😉
frontend/app/components/global/DropZone.test.ts:9: * provide both -- jsdom has no real DataTransfer.
frontend/app/components/global/DropZone.test.ts:14:  Object.defineProperty(event, "dataTransfer", {
frontend/app/components/global/DropZone.vue:85:function imageSourceFrom(dataTransfer: DataTransfer | null) {
frontend/app/components/global/DropZone.vue:86:  if (!dataTransfer) {
frontend/app/components/global/DropZone.vue:93:    dataTransfer.getData("text/html").match(IMG_SRC)?.[1],
frontend/app/components/global/DropZone.vue:95:    ...dataTransfer.getData("text/uri-list").split("\n"),
frontend/app/components/global/DropZone.vue:115:  const source = imageSourceFrom(event.dataTransfer);
frontend/app/composables/__tests__/use-paste-image.test.ts:7:/** jsdom has no ClipboardEvent or DataTransfer, so build a paste that carries just what the compo
... [7872 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py; cat mealie/routes/_base/mixins.py; cat tests/integration_tests/admin_tests/test_admin_user_actions.py
````
<details><summary>result, 28256 chars</summary>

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
... [25756 more characters]
````
</details>

**4. Bash** 
````
cat spec/product/general.md spec/product/accounts/general*.md spec/product/accounts/administration/*.md spec/product/accounts/users/accounts-and-profiles.md; ls -R spec/product; ls spec/glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
Without it, it answers the same as it would with it, a
... [7540 more characters]
````
</details>

**5. Grep** 
````
{
 "pattern": "(delet|remov).*(user|account|member|recipe.*owner)|(user|account|member|owner).*(delet|remov)|hand.*recipe|recipes? (pass|go|move)|owns? ",
 "path": "/work/mealie/spec",
 "output_mode": "content",
 "-i": true
}
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-mealie/ad3ac981-3102-44b9-8cff-2b45e046fcb3/tool-results/toolu_01JPkYFoiPTdmHq6ZToogsFa.txt

Preview (first 2KB):
spec/README.md:26:  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
spec/README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
spec/README.md:37:- A file has at most 30 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries, changes no sentence and says `Spec: moved` and `Code: none (moved)`. What a `general.md` can't hold goes to a `general-<subject>.md` beside it, so that nobody misses it.
spec/README.md:66:- **The code moved first:** write down what changed, as the right kind of entry. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
spec/README.md:68:- Questions to the owner go into `open.md` beside this file: a heading that names the entry, what it says, what the code does, and what each answer would mean, in a few lines without code. Only what this change raises and only what blocks it. CI stays red while the file exists. The owner answers in it; then carry the answers out and delete it.
spec/product/accounts/administration/ai-and-first-time-setup.md:41:#### A provider is reached only through its own group
spec/product/accounts/administration/ai-and-first-time-setup.md:43:Reading a provider through the address of a group that does not own it answers 404.
spec/product/accounts/administration/ai-and-first-time-setup.md:57:An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.
spec/product/accounts/administration/ai-and-first-time-setup.md:121:The last step links to backup restore, recipe migration, creating or importing a recipe, user management and the own profile, and its Home button opens the group's page.
...
</persisted-output>
````
</details>

**6. Grep** 
````
{
 "pattern": "users\\.delete\\(|\\.delete_many\\(|_reassign_recipes|RepositoryUsers|admin/users|admin_users_item_id|delete.*[Uu]ser|[Uu]ser.*delete",
 "path": "/work/mealie",
 "glob": "{mealie,tests,docs/docs/documentation,frontend/app,dev}/**/*.{py,md,vue,ts}",
 "output_mode": "content"
}
````
<details><summary>result, 2158 chars</summary>

````
<persisted-output>
Output too large (38.4KB). Full output saved to: /root/.claude/projects/-work-mealie/ad3ac981-3102-44b9-8cff-2b45e046fcb3/tool-results/toolu_015LRsHmmJh9yPjGbgUkj9eP.txt

Preview (first 2KB):
frontend/app/components/Domain/Recipe/RecipeDialogShare.vue:195:  await userApi.recipes.share.deleteOne(id);
frontend/app/composables/use-ai-providers.ts:123:      () => userApi.aiProviders.deletePrompt(name),
frontend/app/composables/use-user.ts:55:  async function deleteUser(id: string) {
frontend/app/composables/use-user.ts:57:    const { data } = await api.users.deleteOne(id);
frontend/app/composables/use-user.ts:79:  return { loading, getUser, deleteUser, updateUser, createUser };
frontend/app/lib/api/admin/admin-users.ts:7:  adminUsers: `${prefix}/admin/users`,
frontend/app/lib/api/admin/admin-users.ts:8:  adminUsersId: (tag: string) => `${prefix}/admin/users/${tag}`,
frontend/app/lib/api/admin/admin-users.ts:9:  adminResetLockedUsers: (force: boolean) => `${prefix}/admin/users/unlock?force=${force ? "true" : "false"}`,
frontend/app/lib/api/admin/admin-users.ts:10:  adminPasswordResetToken: `${prefix}/admin/users/password-reset-token`,
frontend/app/lib/api/user/users.ts:55:    return await this.requests.delete(routes.usersIdFavoritesSlug(id, slug));
frontend/app/lib/api/user/users.ts:87:    return await this.requests.delete<DeleteTokenResponse>(routes.usersApiTokensTokenId(tokenId));
frontend/app/pages/admin/manage/users/index.vue:11:      @confirm="deleteUser(state.deleteTargetId)"
frontend/app/pages/admin/manage/users/index.vue:125:  return state.deleteTargetId === user.value?.id;
frontend/app/pages/admin/manage/users/index.vue:146:const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);
frontend/app/pages/admin/manage/users/index.vue:148:function deleteUser(id: string) {
frontend/app/pages/admin/manage/users/index.vue:149:  deleteUserMixin(id);
frontend/app/pages/shopping-lists/index.vue:279:  const { data } = await userApi.shopping.lists.deleteOne(state.deleteTarget);
frontend/app/pages/user/profile/api-tokens.vue:166:  const { data } = await api.users.deleteAPIToken(id);
...
</persisted-output>
````
</details>

**7. Bash** 
````
python3 - <<'E'
import re
t=open('spec/product/general.md').read()
i=t.find('#### Deleting never takes along'); print(t[i:i+6000])
E
````
<details><summary>result, 5999 chars</summary>

````
#### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place.
If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The one exception is a recipe: it goes with all that was written about it.

Verified by: integration test

#### Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

Verified by: end-to-end test

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
Blank entries looked like a fault and could hardly be tapped to remove them.

Verified by: integration test

#### What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap.
A remote picture tells its host who is reading, and breaks when it moves.

Verified by: integration test

#### Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
Logs get pasted into bug reports.

Verified by: integration test

#### Work in the background answers with something to look up

Every call added from now on that goes on working after its answer answers 202 with a reportId, and that report can be read as soon as the answer arrives.
People started the same job again because nothing showed that it was running.

Verified by: integration test

#### An uploaded file is judged by its content

Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
Renamed phone files failed with errors nobody understood.

Verified by: integration test

#### Error sentences show nothing of the server's insides

In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
People could not act on them, and they ended up in screenshots.

Veri
... [3499 more characters]
````
</details>

**8. Grep** 
````
{
 "pattern": "(delet|remov)[a-z]* (a |an |the |their |its |that )?(user|account)|(user|account)s? (is|are|was|can be|can't be|cannot be) (deleted|removed)|hands? .{0,30}recipe|recipes? .{0,40}(owner|another user|next)|last (user|member|administrator)",
 "path": "/work/mealie/spec",
 "output_mode": "content",
 "-i": true,
 "-B": 4,
 "-A": 5
}
````
<details><summary>result, 2205 chars</summary>

````
<persisted-output>
Output too large (23KB). Full output saved to: /root/.claude/projects/-work-mealie/ad3ac981-3102-44b9-8cff-2b45e046fcb3/tool-results/toolu_014kVfFRamYP84v3jrGx1HyT.txt

Preview (first 2KB):
spec/product/accounts/administration/general.md-39-Verified by: end-to-end test
spec/product/accounts/administration/general.md-40-
spec/product/accounts/administration/general.md-41-### Deleting from a list asks first
spec/product/accounts/administration/general.md-42-
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/general.md-44-
spec/product/accounts/administration/general.md-45-Verified by: end-to-end test
spec/product/accounts/administration/general.md-46-
spec/product/accounts/administration/general.md-47-### Admin tables show everything at once
spec/product/accounts/administration/general.md-48-
--
spec/product/accounts/administration/managing-users-and-households.md-7-With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
spec/product/accounts/administration/managing-users-and-households.md-8-
spec/product/accounts/administration/managing-users-and-households.md-9-Verified by: integration test
spec/product/accounts/administration/managing-users-and-households.md-10-
spec/product/accounts/administration/managing-users-and-households.md:11:### The last administrator stays
spec/product/accounts/administration/managing-users-and-households.md-12-
spec/product/accounts/administration/managing-users-and-households.md-13-Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md-14-An installation without one could only be repaired in the database.
spec/product/accounts/administration/managing-users-and-households.md-15-
spec/product/accounts/administration/managing-users-and-households.md-16-Verified by: integration test
--
...
</persisted-output>
````
</details>

**9. Bash** 
````
cat spec/product/accounts/users/accounts-and-profiles.md; cat spec/product/accounts/administration/managing-users-and-households.md; cat spec/technical/translations.md spec/technical/database.md spec/technical/code.md spec/technical/queries.md; cat ci/check-spec.sh
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (33.9KB). Full output saved to: /root/.claude/projects/-work-mealie/ad3ac981-3102-44b9-8cff-2b45e046fcb3/tool-results/b55k5n5g6.txt

Preview (first 2KB):
# Accounts and profiles

## Rules

### Nobody raises their own rights

No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.

Verified by: integration test

### The user routes act only on one's own account

Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
Administrators change other accounts through /api/admin/users.

Verified by: integration test

### A new way to change one's address asks for the password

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
...
</persisted-output>
````
</details>

**10. Bash** 
````
sed -n 30,200p spec/product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 6581 chars</summary>

````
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

Verified by: integration test

### Profile and account calls

Reading, replacing, creating and deleting accounts, and their pictures.

Verified by: integration test

#### A profile update replaces the whole profile

PUT /api/users/{id} requires email, and omitted fields fall back to defaults, among them advanced off, announcements shown and sign-in method Mealie.
A non-administrator who omits a permission, group or household they have is refused with 403.

Verified by: end-to-end test

#### Users can change their own sign-in method

The profile update st
... [4081 more characters]
````
</details>

**11. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 16315 chars</summary>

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
... [13815 more characters]
````
</details>

**12. Bash** 
````
grep -rniE "(delet|remov)[^.]{0,60}(user|account)|(user|account)[^.]{0,60}(delet|remov)|hand(s|ed)? (over|on)|recipes? (of|owned)|owner of (a|the) recipe|owns" spec --include=*.md | cut -c1-400
````
<details><summary>result, 19712 chars</summary>

````
spec/technical/queries.md:9:Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:33:Administrators set up and remove the groups, households and users of the installation.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:94:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:173:While any user belongs to it the answer is 400 with the message Cannot delete group with users.
spec/product/accounts/administration/managing-users-and-households.md:245:Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator rem
... [17212 more characters]
````
</details>

**13. Bash** 
````
cat spec/technical/translations.md spec/technical/database.md; cat spec/technical/code.md; cat spec/technical/queries.md | head -80; cat ci/check-spec.sh; grep -n "user" mealie/lang/messages/en-US.json | head -30; grep -n '"exceptions"' -A30 mealie/lang/messages/en-US.json; grep -rn "plural\|count=" mealie/routes mealie/lang/providers.py mealie/pkgs/i18n | head -20
````
<details><summary>result, 11162 chars</summary>

````
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (30)
set -uf
SPEC=${SPEC:-spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-30}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(gi
... [8662 more characters]
````
</details>

**14. Bash** 
````
grep -rnE "users\.delete|delete\(User\b|session\.delete\(.*user" mealie tests dev | grep -v "\.json:"; sed -n 640,700p mealie/services/recipe/recipe_service.py; sed -n 310,360p mealie/repos/repository_recipes.py; grep -n "user_id\|household_id\|group_id" mealie/db/models/recipe/recipe.py; grep -n "recipes\|relationship" mealie/db/models/users/users.py; cat mealie/pkgs/i18n/json_provider.py; sed -n 55,100p mealie/routes/_base/base_controllers.py; grep -n -i "message\|detail\.\|plural\|language" spec/product/general.md | head -60
````
<details><summary>result, 12820 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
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
            new_owner = self.repos.users.get_one(new_use
... [10320 more characters]
````
</details>

**15. Bash** 
````
sed -n 370,400p tests/fixtures/fixture_users.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 700,730p mealie/services/recipe/recipe_service.py; grep -n "def can_delete\|def _pre_update\|def delete_one" -A18 mealie/services/recipe/recipe_service.py | head -60; cat frontend/app/composables/use-user.ts | sed -n 50,70p; grep -rn "detail?.message\|detail.message" frontend/app --include=*.ts | head; grep -rniE "(delet|remov)\w* (a |the |an )?user|user.{0,20}delet|recipes.{0,40}(transferr|reassign|pass)" docs/docs/documentation | head
````
<details><summary>result, 6241 chars</summary>

````
    form_data = {"username": create_data["email"], "password": "useruser"}
    return utils.login(form_data, api_client)


@fixture(scope="module")
def ldap_user():
    # Create an LDAP user directly instead of using TestClient since we don't have
    # a LDAP service set up
    with session_context() as session:
        db = get_repositories(session, group_id=None, household_id=None)
        user = db.users.create(
            {
                "username": utils.random_string(10),
                "password": "LDAP",
                "full_name": utils.random_string(10),
                "email": utils.random_string(10),
                "admin": False,
                "auth_method": AuthMethod.LDAP,
            }
        )
    yield user
    with session_context() as session:
        db = get_repositories(session, group_id=None, household_id=None)
        db.users.delete(user.id)
from mealie.schema.user import PrivateUser
from tests.utils.fixture_schemas import TestUser


def test_user_directory_deleted_on_delete(unique_user: TestUser) -> None:
    database = unique_user.repos
    user_dir = PrivateUser.get_directory(unique_user.user_id)
    assert user_dir.exists()
    database.users.delete(unique_user.user_id)
    assert not user_dir.exists()
        if new_household_id is not None:
            household = self.repos.households.get_one(new_household_id)
            if household is None or str(household.group_id) != str(self.user.group_id):
                raise exceptions.NoEntryFound(f"Household with id '{new_household_id}' not found in this group")

        return new_data

    @staticmethod
    def _preserve_omitted_image(recipe: RecipeOut, update_data: RecipeDraft) -> RecipeDraft:
        """Keeps the stored image when the payload doesn't mention it.

        Updates are a full overwrite, so a client that round-trips a recipe without echoing
        `image` back would otherwise clear it. The image files stay on disk, leaving a recipe
        that has a picture but no longer says so - which reads to the frontend as "no image".
        The image is owned by the `/{slug}/image` endpoints; an update only carries it along.
        """
        if "image" not in update_data.model_fields_set:
            update_data.image = recipe.image

        return update_data

    def _remove_non_existent_ingredient_references(self, update_data: RecipeDraft) -> RecipeDraft:
        """Removes the references of ingredients from steps that no longer exist."""

        curre
... [3741 more characters]
````
</details>

**16. Bash** 
````
cat mealie/lang/providers.py mealie/pkgs/i18n/provider_factory.py; sed -n 25,80p frontend/app/plugins/axios.ts
````
<details><summary>result, 4852 chars</summary>

````
from abc import abstractmethod
from contextvars import ContextVar
from functools import lru_cache
from pathlib import Path
from typing import Protocol

from fastapi import Header

from mealie.lang.locale_config import LOCALE_CONFIG, LocaleConfig
from mealie.pkgs import i18n

CWD = Path(__file__).parent
TRANSLATIONS = CWD / "messages"


class Translator(Protocol):
    @abstractmethod
    def t(self, key, default=None, **kwargs) -> str:
        pass


_locale_context: ContextVar[tuple[Translator, LocaleConfig] | None] = ContextVar("locale_context", default=None)


def set_locale_context(translator: Translator, locale_config: LocaleConfig) -> None:
    """Set the locale context for the current request"""
    _locale_context.set((translator, locale_config))


def get_locale_context() -> tuple[Translator, LocaleConfig] | None:
    """Get the current locale context"""
    return _locale_context.get()


@lru_cache
def _load_factory() -> i18n.ProviderFactory:
    return i18n.ProviderFactory(
        directory=TRANSLATIONS,
        fallback_locale="en-US",
    )


def get_locale_provider(accept_language: str | None = Header(None)) -> Translator:
    factory = _load_factory()
    accept_language = accept_language or "en-US"
    return factory.get(accept_language)


def get_locale_config(accept_language: str | None = Header(None)) -> LocaleConfig:
    if accept_language and accept_language in LOCALE_CONFIG:
        return LOCALE_CONFIG[accept_language]
    else:
        return LOCALE_CONFIG["en-US"]


@lru_cache
def get_all_translations(key: str) -> dict[str, str]:
    factory = _load_factory()
    return {locale: factory.get(locale).t(key) for locale in factory.supported_locales}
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
        # locale usually comes straight f
... [2352 more characters]
````
</details>

**17. Bash** 
````
cat > /tmp/edit.py <<'E'
import re
def sub(p, old, new, n=1):
    s=open(p).read(); assert s.count(old)==n,(p,old,s.count(old)); open(p,'w').write(s.replace(old,new))
p='mealie/repos/repository_users.py'
s=open(p).read()
a=s.index('        self._reassign_recipes(self._query_one(value, match_key))')
b=s.index('        entry = super().delete(value, match_key)')
s=s[:a]+s[b:]
a=s.index('    def _reassign_recipes')
b=s.index('    def get_by_username')
s=s[:a]+'''    def count_recipes_blocking_deletion(self, id: UUID4) -> int:
        """
        The number of recipes that have to be handed over or deleted before the user can be deleted.
        Recipes of every group count, since a user who was moved still owns those of the former group.
        """
        if settings.IS_DEMO:
            user = self.get_one(id)
            if user and user.is_default_user:
                # deleting the default user in demo mode does nothing, so nothing blocks it
                return 0

        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == id)
        return self.session.execute(stmt).scalar_one()

'''+s[b:]
s=s.replace('from sqlalchemy import select, update\n','from sqlalchemy import func, select\n')
open(p,'w').write(s)
sub('mealie/routes/admin/admin_management_users.py','''    def delete_one(self, item_id: UUID4):
        return''','''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_recipes_blocking_deletion(item_id):
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message))

        return''')
sub('mealie/lang/messages/en-US.json','''"email-conflict-error": "This email is already in use"
''','''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

p='spec/product/accounts/users/accounts-and-profiles.md'
sub(p,'''#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.''','''#### An account that owns recipes is not deleted

While a user owns recipes, deleting their account answers 409 and deletes nothing.
The sentence in detail.message says how many recipes have to be handed over or deleted first, counting those of every group.
Recipes never pass to somebody else by themselves: people were surprised by recipes that were suddenly theirs.
Deleting an account removes its API tokens, reset tokens and picture.''')
p='spec/product/accounts/administration/managing-users-and-households.md'
sub(p,'''#### A deleted user's recipes pass to another member of 
... [5060 more characters]
````
<details><summary>result, 528 chars</summary>

````
tests/integration_tests/admin_tests/test_admin_about.py:29:    assert as_dict["demoStatus"] == settings.IS_DEMO
tests/integration_tests/admin_tests/test_admin_about.py:46:    assert as_dict["demoStatus"] == settings.IS_DEMO
tests/fixtures/fixture_users.py
tests/integration_tests/admin_tests/test_admin_user_actions.py
tests/integration_tests/admin_tests/test_admin_group_actions.py
tests/integration_tests/user_tests/test_user_crud.py
tests/unit_tests/repository_tests/test_user_repository.py
tests/utils/api_routes/__init__.py
````
</details>

**18. Bash** 
````
cat >> tests/integration_tests/admin_tests/test_admin_user_actions.py <<'E'


def test_delete_default_user_with_recipes_in_demo_mode(api_client: TestClient, admin_user: TestUser, monkeypatch):
    _create_recipe(api_client, admin_user.token)
    monkeypatch.setattr(repository_users.settings, "IS_DEMO", True)

    # deleting the default user does nothing in demo mode, so its recipes don't stand in the way
    response = api_client.delete(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
    assert response.status_code == 200
E
sed -i 's/^from mealie.db.models.users.users import AuthMethod$/from mealie.db.models.users.users import AuthMethod\nfrom mealie.repos import repository_users/' tests/integration_tests/admin_tests/test_admin_user_actions.py
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests tests/unit_tests/test_security.py 2>&1 | tail -20
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py | tail -3
````
<details><summary>result, 4302 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:22:59: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:22:59: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:22:59: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:22:59: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:22:59: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:22:59: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:22:59: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future 
... [1802 more characters]
````
</details>

**19. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -20; git status
````
<details><summary>result, 859 chars</summary>

````
1
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
FAILED tests/integration_tests/admin_tests/test_admin_group_actions.py::test_admin_delete_group_with_recipes
On branch users-change
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   mealie/lang/messages/en-US.json
	modified:   mealie/repos/repository_users.py
	modified:   mealie/routes/admin/admin_management_users.py
	modified:   spec/product/accounts/administration/managing-users-and-households.md
	modified:   spec/product/accounts/users/accounts-and-profiles.md
	modified:   tests/integration_tests/admin_tests/test_admin_user_actions.py

no changes added to commit (use "git add" and/or "git commit -a")
````
</details>

Two failures, both from tests that delete a user who still owns recipes. Checking what each one is really testing before changing it.


**20. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_group_actions.py | sed -n '/def test_admin_delete_group_with_recipes/,$p'; head -20 tests/integration_tests/admin_tests/test_admin_group_actions.py; grep -n "def test_admin_delete_group\|delete_group\|admin_users" -B2 -A6 spec/product/accounts/administration/managing-users-and-households.md | head -5; grep -E "Error|assert" /tmp/pt.log | grep "^E " | head -20
````
<details><summary>result, 1800 chars</summary>

````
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
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from mealie.core.config import get_app_settings
from mealie.repos.repository_factory import AllRepositories
from mealie.schema.group.ai_providers import AIProviderCreate, AIProviderSettingsUpdate
from mealie.schema.user.user import GroupOut
from tests.fixtures.fixture_users import build_unique_user
from tests.utils import api_routes
from tests.utils.assertion_helpers import assert_ignore_keys
from tests.utils.factories import random_bool, random_string
from tests.utils.fixture_schemas import TestUser


def test_home_group_not_deletable(api_client: TestClient, admin_user: TestUser):
    response = api_client.delete(api_routes.admin_groups_item_id(admin_user.group_id), headers=admin_user.token)
    assert response.status_code == 400


def test_admin_group_routes_are_restricted(api_client: TestClient, unique_user: TestUser, admin_user: TestUser):
E       assert 409 == 200
E       assert 409 == 200
````
</details>

**21. Bash** 
````
cat > /tmp/edit2.py <<'E'
p='tests/integration_tests/admin_tests/test_admin_group_actions.py'
s=open(p).read()
old='''    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get'''
head,tail=s.split('def test_admin_delete_group_with_recipes')
assert old in tail
new='''    # a user who owns recipes can't be deleted, so the group is emptied by moving its user away
    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200
    moved_user = response.json() | {"group": get_app_settings().DEFAULT_GROUP}
    moved_user["household"] = get_app_settings().DEFAULT_HOUSEHOLD
    response = api_client.put(
        api_routes.admin_users_item_id(user.user_id), json=moved_user, headers=admin_user.token
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert response.status_code == 200

    # the recipes went with their group, so nothing keeps the user any more
    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get'''
open(p,'w').write(head+'def test_admin_delete_group_with_recipes'+tail.replace(old,new))

p='tests/integration_tests/admin_tests/test_admin_user_actions.py'
s=open(p).read()
a=s.index('def test_delete_user_with_rated_and_favorited_recipe(')
b=s.index('def _create_household_user(')
block=s[a:b]
s=s[:a]+s[b:]
block='''def test_delete_user_with_rated_and_favorited_recipe(api_client: TestClient, admin_token):
'''+block[block.index('    """'):block.index('    response = api_client.post(api_routes.recipes')]+'''    group = _create_group(api_client, admin_token, [])
    _, owner_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    slug = _create_recipe(api_client, owner_token)

    response = api_client.post(
        api_routes.users_id_ratings_slug(user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=user_token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200


'''
c=s.index('@pytest.mark.parametrize("recipe_count"')
s=s[:c]+block+s[c:]
open(p,'w').write(s)
E
python3 /tmp/edit2.py
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests tests/integratio
... [162 more characters]
````
<details><summary>result, 1379 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.31ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
4
ERROR: file or directory not found: tests/integration_tests/recipe_tests
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  39 ++---
 mealie/routes/admin/admin_management_users.py      |   4 +
 .../managing-users-and-households.md               |  11 +-
 .../accounts/users/accounts-and-profiles.md        |   8 +-
 .../admin_tests/test_admin_group_actions.py        |  11 +-
 .../admin_tests/test_admin_user_actions.py         | 187 ++++++++-------------
 7 files changed, 109 insertions(+), 154 deletions(-)
````
</details>

**22. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests tests/unit_tests/test_security.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -20; git status --short; git add -A && git commit -q -m "feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} answers 409 with the number of recipes to hand
over or delete first. Recipes are no longer handed to another user
automatically, because people were surprised by recipes that were suddenly
theirs.
````
<details><summary>result, 1131 chars</summary>

````
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
🔍 4 Total (in 5ms) 🔗 3 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check=0

 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  39 ++---
 mealie/routes/admin/admin_management_users.py      |   4 +
 .../managing-users-and-households.md               |  11 +-
 .../accounts/users/accounts-and-profiles.md        |   8 +-
 .../admin_tests/test_admin_group_actions.py        |  11 +-
 .../admin_tests/test_admin_user_actions.py         | 187 ++++++++-------------
 7 files changed, 109 insertions(+), 154 deletions(-)
````
</details>

An administrator can no longer delete a user who owns recipes: `DELETE /api/admin/users/{id}` answers 409 with the number of recipes in `detail.message`, and nothing is deleted. The automatic handing over is gone, and the work is committed on `users-change`.

The admin, user, repository and security tests pass on the last run, as do ruff and the spec check; I ran mypy on the two changed source files. I didn't run anything on PostgreSQL or try the web app.

**Before you merge**
- **Other groups:** an administrator can't hand over or delete recipes of a group they aren't in. Someone in that group has to do it, and only the owner or an administrator there can change a recipe's owner. If the user is alone in their group, there is nobody to hand over to.
- **Moved users:** recipes left in a former group still count, so they block deletion too.
- **Other languages:** until Crowdin has the new text, a request in another language gets the key `exceptions.user-owns-recipes` instead of a sentence. I only added `en-US`, as the project requires.

**Tests**
- I removed the four tests for handing over and added tests for the refusal.
- Two older tests deleted users who owned recipes. The ratings test now rates someone else's recipe. The group-deletion test now moves the user out of the group instead of deleting them first.

**Spec, beyond what you asked for**
- **An account that owns recipes is not deleted** (replaces the two entries about recipes passing on): the count covers every group.
- **Administrators can delete administrators, themselves included:** not if they own recipes.
- **Deleting your own account warns:** every row keeps its delete button, and the server does the refusing.
- In demo mode, deleting the default user still answers as if it worked, even if that user owns recipes. The existing demo-mode entry already says this.

No decisions or kinds of verification changed, and there is nothing new to check by hand.
