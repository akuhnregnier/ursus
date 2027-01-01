# 0-202 / review


**1. Bash** 
````
cat spec/README.md && ls -R spec && git status --short && git log --oneline -8 && git diff --stat main...HEAD
````
<details><summary>result, 12371 chars</summary>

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
... [9871 more characters]
````
</details>

**2. Bash** 
````
git log main..HEAD --format='%B' && git diff main...HEAD
````
<details><summary>result, 21056 chars</summary>

````
fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes, and says how many have to be handed over or deleted first.
Recipes are no longer handed to another user automatically, because people were surprised by recipes that were suddenly theirs.

diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..7478a0e 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..e161b61 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -60,39 +60,15 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
-        self._reassign_recipes(self._query_one(value, match_key))
         entry = super().delete(value, match_key)
         # Delete the user's directory
         shutil.rmtree(PrivateUser.get_directory(value))
         return entry
 
-    def _reassign_recipes(self, user: User) -> None:
-        """
-        Gives the recipes of the user to another user of the group that holds each recipe.
-        A recipe gets its household from its owner, so the query prefers a user of the same household.
-        """
-        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
-        for group_id in self.session.exe
... [18556 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/general.md spec/product/accounts/general.md spec/product/accounts/administration/general.md spec/product/accounts/administration/managing-users-and-households.md; cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 2147 chars</summary>

````
<persisted-output>
Output too large (50.1KB). Full output saved to: /root/.claude/projects/-work-mealie/9aeb2a7c-b754-4ebe-9c85-9bf03942a9a6/tool-results/bxfscavo8.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**4. Bash** 
````
grep -rniE "delet\w+ (a |the |their )?(user|account|member|household|group)|(user|account)s? (is|are|was|gets?) (deleted|removed)|hand\w* over|passes? to|handed|reassign|owner" spec --include=*.md | cut -c1-400; echo ----; grep -rnE "users\.delete|\.users\.delete|delete\(.*user|user_id.*ForeignKey|ForeignKey\(\"users\.id\"" mealie --include=*.py
````
<details><summary>result, 17619 chars</summary>

````
spec/README.md:7:| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
spec/README.md:8:| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
spec/README.md:9:| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
spec/README.md:20:A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
spec/README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
spec/README.md:56:- For a new entry, whoever builds chooses the kind, unless the owner named one, and tells the owner about every manual check.
spec/README.md:57:- For an entry that stands here already, whoever builds may only change to a kind that would notice at least the same faults, and tells the owner. Before anything weaker, a kind left out, or a change to a manual check, ask the owner.
spec/README.md:66:- **The code moved first:** write down what changed, as the right kind of entry. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
spec/README.md:67:- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and ask the owner.
spec/README.md:68:- Questions to the owner go into `open.md` beside this file: a heading that names the entry, what it says, what the code does, and what each answer would mean, in a few lines without code. Only what this change raises and only what blocks it. CI stays red while the file exists. The owner answers in it; then carry the answers out and delete it.
spec/README.md:78:4. **Entries from elsewhere.** List the headings of all files, read each entry that could apply to the new code, and check the code against it. Do the same with the goals of the whole product. If the request goes against one, tell the owner which.
spec/README.md:81:The owner reads what changed in `product/`, in `glossary.md` and under `## Constraints` with what it links to, no code. Tell them in at most 8 lines what stands there now that the request didn
... [15119 more characters]
````
</details>

**5. Bash** 
````
cd spec/product && sed -n 55,90p accounts/users/accounts-and-profiles.md; echo ----; sed -n 160,200p cooking/recipes/comments-ratings-sharing/general.md; echo ----; sed -n 80,135p cooking/recipes/recipe-basics/writing-and-deleting.md; echo ----; sed -n 90,130p cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 5945 chars</summary>

````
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
----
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

After a user is deleted, the rec
... [3445 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie && cat spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 16631 chars</summary>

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
... [14131 more characters]
````
</details>

**7. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat spec/technical/code.md spec/technical/translations.md spec/technical/database.md spec/product/general.md
````
<details><summary>result, 2186 chars</summary>

````
<persisted-output>
Output too large (31.3KB). Full output saved to: /root/.claude/projects/-work-mealie/9aeb2a7c-b754-4ebe-9c85-9bf03942a9a6/tool-results/bleagr959.txt

Preview (first 2KB):
import random
import shutil

from pydantic import UUID4
from sqlalchemy import func, select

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
...
</persisted-output>
````
</details>

**8. Bash** 
````
grep -rnE "admin_users_item_id|users\.delete\(|\.delete\(user" tests | grep -E "delete" ; grep -rnE "users\.delete\b|users\.delete_(many|all)|delete_all" mealie; grep -rn "def t\b\|def t(" -A12 mealie/lang/providers.py mealie/pkgs/i18n/*.py; grep -rn "deleteUser\|users.deleteOne\|deleteUser" frontend/app --include=*.vue --include=*.ts | head; grep -rn "PrivateUser.get_directory\|def get_directory" -A5 mealie/schema/user/user.py; grep -rn "recipe_attachment\|user_id" mealie/db/models/recipe/recipe.py
````
<details><summary>result, 4772 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:143:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:176:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:241:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:261:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:282:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:291:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:307:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
mealie/services/recipe/recipe_data_service.py:80:    def delete_all_data(self) -> None:
mealie/repos/repository_generic.py:302:    def delete_all(self) -> None:
mealie/lang/providers.py:18:    def t(self, key, default=None, **kwargs) -> str:
mealie/lang/providers.py-19-        pass
mealie/lang/providers.py-20-
mealie/lang/providers.py-21-
mealie/lang/providers.py-22-_locale_context: ContextVar[tuple[Translator, LocaleConfig] | None] = ContextVar("locale_context", default=None)
mealie/lang/providers.py-23-
mealie/lang/providers.py-24-
mealie/lang/providers.py-25-def set_locale_context(translator: Translator, locale_config: LocaleConfig) -> None:
mealie/lang/providers.py-26-    """Set the locale context for the current request"""
mealie/lang/providers.py-27-    _locale_context.set((translator, locale_config))
mealie/lang/providers.py-28-
mealie/lang/providers.py-29-
mealie/lang/providers.py-30-def get_locale_context() -> tuple[Translator, LocaleConfig] | None:
--
mealie/pkgs/i18n/json_provider.py:33:    def t(self, key: str, default=None, **kwargs) -> str:
mealie/pkgs/i18n/json_provider.py-34-        keys = key.split(".")
mealie/pkg
... [2272 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/9aeb2a7c-b754-4ebe-9c85-9bf03942a9a6/tool-results/bleagr959.txt"
}
````
<details><summary>result, 35235 chars</summary>

````
1	import random
2	import shutil
3	
4	from pydantic import UUID4
5	from sqlalchemy import func, select
6	
7	from mealie.assets import users as users_assets
8	from mealie.core.config import get_app_settings
9	from mealie.db.models.recipe.recipe import RecipeModel
10	from mealie.db.models.users.user_to_recipe import UserToRecipe
11	from mealie.schema.user.user import PrivateUser, UserRatingOut
12	
13	from ..db.models.users import User
14	from .repository_generic import GroupRepositoryGeneric
15	
16	settings = get_app_settings()
17	
18	
19	class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
20	    def update_password(self, id, password: str):
21	        entry = self._query_one(match_value=id)
22	        if settings.IS_DEMO:
23	            user_to_update = self.schema.model_validate(entry)
24	            if user_to_update.is_default_user:
25	                # do not update the default user in demo mode
26	                return user_to_update
27	
28	        entry.update_password(password)
29	        self.session.commit()
30	
31	        return self.schema.model_validate(entry)
32	
33	    def create(self, user: PrivateUser | dict):  # type: ignore
34	        new_user = super().create(user)
35	
36	        # Select Random Image
37	        all_images = [
38	            users_assets.img_random_1,
39	            users_assets.img_random_2,
40	            users_assets.img_random_3,
41	        ]
42	        random_image = random.choice(all_images)
43	        shutil.copyfile(random_image, new_user.directory() / "profile.webp")
44	
45	        return new_user
46	
47	    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
48	        if settings.IS_DEMO:
49	            user_to_update = self.get_one(match_value)
50	            if user_to_update and user_to_update.is_default_user:
51	                # do not update the default user in demo mode
52	                return user_to_update
53	
54	        return super().update(match_value, new_data)
55	
56	    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
57	        if settings.IS_DEMO:
58	            user_to_delete = self.get_one(value, match_key)
59	            if user_to_delete and user_to_delete.is_default_user:
60	                # do not update the default user in demo mode
61	                return user_to_delete
62	
63	        entry = super().delete(value, match_key)
64	        # Delete the user's directory
6
... [32735 more characters]
````
</details>

**10. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; cat mealie/db/models/users/users.py; grep -rn "router.delete\|\.delete(" mealie/routes/users; cat frontend/app/composables/use-user.ts | sed -n 40,80p; grep -rn "detail.message\|detail?.message" frontend/app/plugins frontend/app/composables/api; ls tests/unit_tests/repository_tests; cat tests/unit_tests/repository_tests/test_user_repository.py
````
<details><summary>result, 13788 chars</summary>

````
import json
from dataclasses import dataclass
from pathlib import Path
from typing import cast


@dataclass(slots=True)
class JsonProvider:
    translations: dict

    def __init__(self, path: Path | dict):
        if isinstance(path, Path):
            self.translations = json.loads(path.read_text())
        else:
            self.translations = path

    def _parse_plurals(self, value: str, count: float):
        # based off of: https://kazupon.github.io/vue-i18n/guide/pluralization.html

        values = [v.strip() for v in value.split("|")]
        if len(values) == 1:
            return value
        elif len(values) == 2:
            return values[0] if count == 1 else values[1]
        elif len(values) == 3:
            if count == 0:
                return values[0]
            else:
                return values[1] if count == 1 else values[2]
        else:
            return values[0]

    def t(self, key: str, default=None, **kwargs) -> str:
        keys = key.split(".")

        translation_value: dict | str = self.translations
        last = len(keys) - 1

        for i, k in enumerate(keys):
            if k not in translation_value:
                break

            try:
                translation_value = translation_value[k]  # type: ignore
            except Exception:
                break

            if i == last:
                for key, value in kwargs.items():
                    translation_value = cast(str, translation_value)
                    if value is None:
                        value = ""
                    if key == "count":
                        translation_value = self._parse_plurals(translation_value, float(value))
                    translation_value = translation_value.replace("{" + key + "}", str(value))  # type: ignore
                return translation_value  # type: ignore

        return default or key
import enum
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Enum, ForeignKey, Integer, String, orm, select
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import Mapped, Session, mapped_column

from mealie.core.config import get_app_settings
from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.db.models._model_utils.guid import GUID

from .._model_base im
... [11288 more characters]
````
</details>

**11. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py mealie/lang/providers.py; grep -c . mealie/lang/messages/de-DE.json; grep -n "conflict-error" mealie/lang/messages/de-DE.json; PYTHONDONTWRITEBYTECODE=1 uv run --frozen python -c "
from mealie.lang.providers import get_locale_provider as g
for l in ['en-US','de-DE','fr-FR']: print(l, g(l).t('exceptions.user-owns-recipes', count=2))
"; git status --short
````
<details><summary>result, 3782 chars</summary>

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


def get_locale_config(accept_language: str | None = Header(None)
... [1282 more characters]
````
</details>

Checking one thing before I report: in German and French, the new 409 sentence comes out as the bare translation key. I'm finding out whether that's specific to this change.


**12. Bash** 
````
python3 -I - <<'E'
import json,glob
def flat(d,p=''):
    r=set()
    for k,v in d.items():
        r|=flat(v,p+k+'.') if isinstance(v,dict) else {p+k}
    return r
en=flat(json.load(open('mealie/lang/messages/en-US.json')))
for l in ['de-DE','fr-FR','nl-NL','es-ES']:
    m=en-flat(json.load(open(f'mealie/lang/messages/{l}.json'))); print(l,len(m),sorted(m)[:8])
E
````
<details><summary>result, 327 chars</summary>

````
de-DE 2 ['exceptions.user-owns-recipes', 'notifications.mealplan-entries-copied']
fr-FR 2 ['exceptions.user-owns-recipes', 'notifications.mealplan-entries-copied']
nl-NL 2 ['exceptions.user-owns-recipes', 'notifications.mealplan-entries-copied']
es-ES 2 ['exceptions.user-owns-recipes', 'notifications.mealplan-entries-copied']
````
</details>

**13. Bash** 
````
grep -rlE "admin_users_item_id|users\.delete" tests | xargs grep -nE "timeline|rating|favorit|comment|shopping|meal" | cut -c1-170; sed -n 120,182p tests/integration_tests/admin_tests/test_admin_user_actions.py
````
<details><summary>result, 14362 chars</summary>

````
tests/fixtures/fixture_users.py:9:from mealie.db.db_setup import session_context
tests/fixtures/fixture_users.py:10:from mealie.db.models.users.users import AuthMethod
tests/fixtures/fixture_users.py:11:from mealie.repos.all_repositories import get_repositories
tests/integration_tests/admin_tests/test_admin_user_actions.py:5:from mealie.core.config import get_app_settings
tests/integration_tests/admin_tests/test_admin_user_actions.py:6:from mealie.db.models.users.users import AuthMethod
tests/integration_tests/admin_tests/test_admin_user_actions.py:7:from mealie.schema.meal_plan.new_meal import PlanEntryCreate
tests/integration_tests/admin_tests/test_admin_user_actions.py:8:from mealie.schema.user import PrivateUser
tests/integration_tests/admin_tests/test_admin_user_actions.py:23:        "favoriteRecipes": [],
tests/integration_tests/admin_tests/test_admin_user_actions.py:147:def test_delete_user_with_multiple_mealplans_and_shopping_lists(
tests/integration_tests/admin_tests/test_admin_user_actions.py:151:    Regression test for https://github.com/mealie-recipes/mealie/issues/7529
tests/integration_tests/admin_tests/test_admin_user_actions.py:153:    `User.mealplans` and `User.shopping_lists` were mapped as scalar relationships
tests/integration_tests/admin_tests/test_admin_user_actions.py:156:    two or more meal plans or shopping lists would leave the rest behind and the
tests/integration_tests/admin_tests/test_admin_user_actions.py:165:        response = api_client.post(api_routes.households_mealplans, json=new_plan, headers=unique_user_
tests/integration_tests/admin_tests/test_admin_user_actions.py:170:            api_routes.households_shopping_lists,
tests/integration_tests/admin_tests/test_admin_user_actions.py:214:def test_delete_user_with_rated_and_favorited_recipe(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:216:    Regression test for https://github.com/mealie-recipes/mealie/issues/8121
tests/integration_tests/admin_tests/test_admin_user_actions.py:218:    `User.rated_recipes` and `User.favorite_recipes` are two relationships mapped
tests/integration_tests/admin_tests/test_admin_user_actions.py:219:    onto the same `users_to_recipes` secondary table (favorites filtered to
tests/integration_tests/admin_tests/test_admin_user_actions.py:220:    `is_favorite == True`). When a recipe is both rated and favorited it belongs
tests/integration_tests/admin_tests/test_admin_user_actions.py:230:      
... [11862 more characters]
````
</details>

Two things need fixing before the merge.

1. **`spec/product/accounts/users/accounts-and-profiles.md:70-75`, "Deleting an account keeps its recipes", still describes the removed handover.** It says a deleted account's recipes pass to another user, preferring the same household, then an administrator, and so on. That contradicts the new rule "A user who owns recipes cannot be deleted" and the code, and the branch doesn't touch the file. Remove the handover sentence and fix the heading, preferably by linking to the new rule. Keep "Its API tokens, reset tokens and picture are removed", which is still true.

2. **`tests/integration_tests/admin_tests/test_admin_user_actions.py`: the check that deleting a user removes their timeline events is gone.** The removed `test_delete_user_prefers_admin` added an event on someone else's recipe and asserted that it disappeared with the user. The new tests check this only for comments, and I found no other test of user deletion that checks timeline events. "Deleting a user removes their additions" (`cooking/recipes/comments-ratings-sharing/general.md`) names timeline events and asks for an integration test. Add that assertion to one of the successful-deletion tests.

**To tell the owner (not a fix, as the request asks for this behaviour):** a user who was moved to another group still owns the recipes left in the old one, and the 409 counts them.
- An administrator outside the old group can't hand those recipes over or delete them, because recipes are only reachable within their group.
- If nobody is left in the old group, the way out is to move a user back into it. The web app can't move users between groups, so that takes an API call.
- I got this from the code and spec and didn't try it. The new test for a moved user stops at the 409.

**Outside this change:** in German, French and other non-English locales, the new message currently comes back as the raw key `exceptions.user-owns-recipes`. There is no per-key fallback to English, and another newer key (`notifications.mealplan-entries-copied`) is missing from the locales I checked too. Don't edit those locale files on this branch, since Crowdin manages them.

I changed no files. I relied on your report that CI is green and didn't rerun the tests.
