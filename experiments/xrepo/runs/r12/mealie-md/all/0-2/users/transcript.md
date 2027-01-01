# 0-2 / users


**1. Bash** 
````
git status && git branch -a && git log --oneline | head -5 && cat spec/README.md && ls spec spec/* && cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'
````
<details><summary>result, 12741 chars</summary>

````
On branch users-change
nothing to commit, working tree clean
  copy-change
  main
* users-change
  zip-change
59cbf2e feat!: always append when you copy a part of the meal plan
ad3bb39 feat!: remove recipe import from an export zip
bbfd6d6 Start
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
- Before you start, read every file of this folder in full, also those on other parts of the product. Above all you need:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are other
... [10241 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "delete_user|transfer|reassign|hand(ed|ing)? ?over|new_owner|handover",
 "path": "/work/mealie",
 "glob": "!{frontend/app/lang,mealie/lang/messages,docs/docs/assets}/**",
 "-i": true,
 "output_mode": "content"
}
````
<details><summary>result, 11056 chars</summary>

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
... [8556 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat spec/product/accounts/administration/managing-users-and-households.md spec/product/general.md; sed -n 100,300p tests/integration_tests/admin_tests/test_admin_user_actions.py; ls spec/product/*/ spec/product/*/*/
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (57.1KB). Full output saved to: /root/.claude/projects/-work-mealie/5e7164c5-dc05-4371-9335-6a82d6ec3353/tool-results/br1ds4jg1.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Grep** 
````
{
 "pattern": "delet.*(user|account)|(user|account).*delet|hand.*recipe|owns? |owner of|recipe.s owner|owned",
 "path": "/work/mealie/spec",
 "-i": true,
 "output_mode": "content"
}
````
<details><summary>result, 2166 chars</summary>

````
<persisted-output>
Output too large (42.1KB). Full output saved to: /root/.claude/projects/-work-mealie/5e7164c5-dc05-4371-9335-6a82d6ec3353/tool-results/toolu_01DbnRwGjvHyvbfD6v8Goxjh.txt

Preview (first 2KB):
spec/README.md:26:  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
spec/README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
spec/README.md:37:- A file has at most 30 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries, changes no sentence and says `Spec: moved` and `Code: none (moved)`. What a `general.md` can't hold goes to a `general-<subject>.md` beside it, so that nobody misses it.
spec/README.md:66:- **The code moved first:** write down what changed, as the right kind of entry. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
spec/product/accounts/administration/ai-and-first-time-setup.md:41:#### A provider is reached only through its own group
spec/product/accounts/administration/ai-and-first-time-setup.md:43:Reading a provider through the address of a group that does not own it answers 404.
spec/product/accounts/administration/ai-and-first-time-setup.md:57:An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.
spec/product/accounts/administration/ai-and-first-time-setup.md:121:The last step links to backup restore, recipe migration, creating or importing a recipe, user management and the own profile, and its Home button opens the group's page.
spec/product/accounts/administration/ai-and-first-time-setup.md:140:An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment.
spec/product/accounts/administration/backups-and-maintenance.md:19:### Secret settings are shown only as set or not set
...
</persisted-output>
````
</details>

**5. Grep** 
````
{
 "pattern": "users\\.delete\\(|\\.users\\.delete|delete_user|/api/admin/users|admin_users_item_id|admin\\.users",
 "path": "/work/mealie",
 "glob": "*.{py,ts,vue,md,sh}",
 "output_mode": "content"
}
````
<details><summary>result, 6372 chars</summary>

````
frontend/app/composables/use-user.ts:57:    const { data } = await api.users.deleteOne(id);
frontend/app/pages/user/profile/api-tokens.vue:166:  const { data } = await api.users.deleteAPIToken(id);
mealie/services/user_services/password_reset_service.py:33:        self._delete_user_tokens(user.id)
mealie/services/user_services/password_reset_service.py:42:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:88:        self._delete_user_tokens(user.id)
spec/product/accounts/administration/managing-users-and-households.md:192:The calls under /api/admin/users manage accounts, unlock locked ones and hand out password reset tokens.
spec/product/accounts/administration/managing-users-and-households.md:230:PUT /api/admin/users/{id} takes the full user.
spec/product/accounts/administration/managing-users-and-households.md:251:POST /api/admin/users/unlock answers with the number of accounts it unlocked, which can be 0. force is false by default, so only accounts whose lockout time has passed are opened.
spec/product/accounts/users/accounts-and-profiles.md:14:Administrators change other accounts through /api/admin/users.
spec/product/accounts/users/accounts-and-profiles.md:65:Only administrators use /api/admin/users.
spec/product/accounts/users/accounts-and-profiles.md:105:POST /api/admin/users answers 201, or 409 for a username or email that is taken.
spec/product/accounts/users/passwords-and-api-tokens.md:116:POST /api/admin/users/password-reset-token takes an email and answers 201 with the token, without sending mail.
spec/product/accounts/users/sign-in-and-sessions.md:126:POST /api/admin/users/unlock takes force (default false) and answers with the number of accounts released.
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_group_actions.py:30:    response = api_client.get(api_routes.admin_users_item_id(admin_user.group_id), headers=unique_user.token)
tests/integration_tests/admin_tests/test_admin_group_actions.py:195:    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.t
... [3872 more characters]
````
</details>

**6. Bash** 
````
sed -n 55,200p mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 11779 chars</summary>

````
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

    def _reassign_recipes(self, user: User) -> None:
        """
        Gives the recipes of the user to another user of the group that holds each recipe.
        A recipe gets its household from its owner, so the query prefers a user of the same household.
        """
        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
        for group_id in self.session.execute(stmt).scalars().all():
            owner_stmt = (
                select(User)
                .filter(User.group_id == group_id, User.id != user.id)
                .order_by(
                    (User.household_id == user.household_id).desc().nulls_last(),
                    User.admin.desc().nulls_last(),
                    User.can_manage_household.desc().nulls_last(),
                    User.created_at.asc().nulls_last(),
                )
                .limit(1)
            )
            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
            if new_owner is None:
                continue

            self.session.execute(
                update(RecipeModel)
                .where(RecipeModel.user_id == user.id, RecipeModel.group_id == group_id)
                .values(user_id=new_owner.id)
            )

    def get_by_username(self, username: str) -> PrivateUser | None:
        stmt = select(User).filter(User.username == username)
        dbuser = self.session.execute(stmt).scalars().one_or_none()
        return None if dbuser is None else self.schema.model_validate(dbuser)

    def get_locked_users(self) -> list[PrivateUser]:
        stmt = select(User).filter(User.locked_at != None)  # noqa E711
        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]


class RepositoryUserRatings(GroupRepositoryGeneric[UserRatingOut, UserToRecipe]):
    # Since users can post events on recipes that be
... [9279 more characters]
````
</details>

**7. Bash** 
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

**8. Bash** 
````
sed -n 130,320p tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 360,410p tests/fixtures/fixture_users.py; sed -n 180,230p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 11407 chars</summary>

````
        "email": "user@example.com",
        "group": "Home",
        "admin": True,
    }
    response = api_client.put(
        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
    )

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
    to both collections, so on user delete SQLAlchemy tried to
... [8907 more characters]
````
</details>

**9. Bash** 
````
cat spec/product/general.md; ls -R spec/product; cat spec/technical/database.md spec/technical/stored-data.md spec/technical/code.md spec/technical/translations.md; cat ci/check-spec.sh
````
<details><summary>result, 28849 chars</summary>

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
... [26349 more characters]
````
</details>

**10. Bash** 
````
cat mealie/db/models/users/users.py | sed -n 60,200p; grep -n "user_id\|user:\|relationship(\"User" mealie/db/models/recipe/recipe.py; grep -rn "users\b.*delete\|delete.*User\b\|repo.delete\|def count_all\|def count\b" mealie --include=*.py | head -30; grep -rn "exceptions" mealie/lang/messages/en-US.json; python3 -c "import json;print(json.dumps(json.load(open('mealie/lang/messages/en-US.json'))['exceptions'],indent=1))"; grep -rn "plural\|def t\b\|def t(self" mealie/lang mealie/pkgs/i18n | head -20; grep -rn "|" mealie/lang/messages/en-US.json | head; grep -rn "\.t(.*count=" mealie | head
````
<details><summary>result, 10172 chars</summary>

````
    admin: Mapped[bool | None] = mapped_column(Boolean, default=False)
    advanced: Mapped[bool | None] = mapped_column(Boolean, default=False)

    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="users")
    household_id: FilterableColumn[GUID | None] = mapped_column(
        GUID, ForeignKey("households.id"), nullable=True, index=True
    )
    household: Mapped[Household] = orm.relationship("Household", back_populates="users")

    cache_key: Mapped[str | None] = mapped_column(String, default="1234")
    # Digest of the OIDC picture claim the stored avatar was built from, so repeat logins
    # don't re-download an image that hasn't changed.
    external_avatar_hash: Mapped[str | None] = mapped_column(String, default=None)
    login_attemps: Mapped[int | None] = mapped_column(Integer, default=0)
    locked_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    tokens_valid_after: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    """Tokens issued before this are rejected. Set when the password changes, so that changing it
    actually evicts whoever was already signed in."""

    # Announcements
    show_announcements: Mapped[bool] = mapped_column(Boolean, default=True)
    last_read_announcement: Mapped[str | None] = mapped_column(String)

    # Permissions
    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_manage: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_invite: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_organize: Mapped[bool | None] = mapped_column(Boolean, default=False)

    sp_args = {
        "back_populates": "user",
        "cascade": "all, delete, delete-orphan",
        "single_parent": True,
    }

    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
    password_reset_tokens: Mapped[list[PasswordResetModel]] = orm.relationship("PasswordResetModel", **sp_args)

    owned_recipes_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"))
    owned_recipes: Mapped[RecipeModel | None] = orm.relationship(
        "RecipeModel", single_pa
... [7672 more characters]
````
</details>

**11. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; sed -n 595,670p mealie/services/recipe/recipe_service.py; grep -rn "mealplan-entries-copied" mealie tests; grep -rn "def can_update\|def can_delete" -A30 mealie/services/recipe/recipe_service.py | head -90; grep -rniE "hand(ed|s)? ?over|new owner|owner" spec/product/cooking/recipes spec/product/accounts | head -30
````
<details><summary>result, 12872 chars</summary>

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
            raise excep
... [10372 more characters]
````
</details>

The only deletion path is the admin route, and the spec has a rule saying recipes pass to another member, which has to go. Next I'm checking how recipe counting and translation fallback behave.


**12. Bash** 
````
sed -n 1,130p mealie/repos/repository_generic.py; sed -n 295,325p mealie/repos/repository_generic.py; grep -n "class BaseAdminController" -A30 mealie/routes/_base/base_controllers.py; cat mealie/lang/providers.py; cat frontend/app/composables/use-user.ts | sed -n 45,75p; grep -rn "deleteUser" -B3 -A10 frontend/app/pages/admin/manage/users/index.vue; grep -rniE "deleted user|user is deleted|deleting (a|the) user|delet.{0,20}account" spec
````
<details><summary>result, 11927 chars</summary>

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
        
... [9427 more characters]
````
</details>

**13. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; cat spec/product/accounts/users/accounts-and-profiles.md | sed -n 55,120p; cat spec/product/accounts/users/general.md; sed -n 150,195p spec/product/cooking/recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 9126 chars</summary>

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
A non-administrator who omits a permission
... [6626 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie/lang/messages && python3 -c "
import json
def keys(d,p=''):
    for k,v in d.items():
        if isinstance(v,dict): yield from keys(v,p+k+'.')
        else: yield p+k
en=set(keys(json.load(open('en-US.json'))))
for l in ['de-DE','fr-FR','nl-NL','af-ZA']:
    print(l,sorted(en-set(keys(json.load(open(l+'.json'))))))
"
````
<details><summary>result, 191 chars</summary>

````
de-DE ['notifications.mealplan-entries-copied']
fr-FR ['notifications.mealplan-entries-copied']
nl-NL ['notifications.mealplan-entries-copied']
af-ZA ['notifications.mealplan-entries-copied']
````
</details>

**15. Bash** 
````
cd /work/mealie && python3 - <<'EOF'
def sub(p, old, new, n=1):
    s = open(p).read()
    assert s.count(old) == n, (p, old, s.count(old))
    open(p, 'w').write(s.replace(old, new))

p='mealie/repos/repository_users.py'
s=open(p).read()
a=s.index('        self._reassign_recipes(')
s=s[:a]+s[a:].replace('        self._reassign_recipes(self._query_one(value, match_key))\n','',1)
a=s.index('    def _reassign_recipes'); b=s.index('    def get_by_username')
s=s[:a]+'''    def count_recipes_blocking_deletion(self, id: UUID4) -> int:
        """
        Counts the recipes, in all groups, that the user must hand over or delete before deletion.
        The default user in demo mode has none, because `delete` leaves that user as it is.
        """
        if settings.IS_DEMO:
            user = self.get_one(id)
            if user and user.is_default_user:
                return 0

        stmt = select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == id)
        return self.session.execute(stmt).scalar_one()

'''+s[b:]
s=s.replace('from sqlalchemy import select, update','from sqlalchemy import func, select')
open(p,'w').write(s)

sub('mealie/routes/admin/admin_management_users.py','''    def delete_one(self, item_id: UUID4):
        return''','''    def delete_one(self, item_id: UUID4):
        recipe_count = self.repo.count_recipes_blocking_deletion(item_id)
        if recipe_count:
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message))

        return''')

sub('mealie/lang/messages/en-US.json','''        "email-conflict-error": "This email is already in use"
''','''        "email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before you delete the user. | This user still owns {count} recipes. Hand them over or delete them before you delete the user."
''')

m='spec/product/accounts/administration/managing-users-and-households.md'
sub(m,'''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''','''#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting the user answers 409 and nothing is deleted.
detail.message says how many recipes have to be handed over or deleted first.
Recipes never change their owner because an account is deleted: people were surprised by recipes that were suddenly theirs.
''')
sub(m,'''Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.''','''Deleting an administrator account, one's own included, or removing another administrator's right is
... [7613 more characters]
````
<details><summary>result, 6603 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade b1020f328e98 -> b9e516e2d3b3, add household to recipe last made, household to foods, and household to tools
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:12:38: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:12:38: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:12:38: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:12:38: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T17:12:38: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T17:12:38: Recipe image backfill checked 0 recipes: 0 im
... [4103 more characters]
````
</details>

**16. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | tail -30; git status --short; git diff --stat
````
<details><summary>result, 885 chars</summary>

````
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  38 ++----
 mealie/routes/admin/admin_management_users.py      |   5 +
 .../managing-users-and-households.md               |  10 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |  11 +-
 .../admin_tests/test_admin_user_actions.py         | 127 ++++++++++-----------
 7 files changed, 96 insertions(+), 104 deletions(-)
````
</details>

**17. Bash** 
````
python3 - <<'EOF'
p='tests/integration_tests/admin_tests/test_admin_group_actions.py'
s=open(p).read()
a=s.index('    household = {"name": "Family", "groupId": new_group')
b=s.index('    response = api_client.put(', a)
s=s[:a]+s[b:]
open(p,'w').write(s)
EOF
uv run --frozen ruff format tests 2>&1 | tail -1
uv run --frozen pytest -p no:logging -n 2 -o addopts="" -rf tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|collected|^FAILED" /tmp/t.log | tail -10
grep -rn "detail" frontend/app/plugins/axios.ts | head; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py 2>&1 | tail -3
````
<details><summary>result, 797 chars</summary>

````
221 files left unchanged
0
============================= 25 passed in 48.72s ==============================
41:function getErrorDetailMessage(detail: unknown): string | null {
42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
43:    return detail.message;
46:  if (Array.isArray(detail)) {
47:    const messages = detail
150:      const errorMessage = getErrorDetailMessage(error?.response?.data?.detail);
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 6ms
Success: no issues found in 2 source files
[This command modified 1 file you've previously read: tests/integration_tests/admin_tests/test_admin_group_actions.py. Call Read before editing.]
````
</details>

Tests pass (25) and the web app already shows `detail.message` from errors. Now I'm reviewing the diff, checking the docs, and running the spec check before committing.


**18. Bash** 
````
git diff -- spec mealie tests/integration_tests/admin_tests/test_admin_group_actions.py; grep -rniE "delet(e|ing|ed) (a |the )?user|user (is|gets) deleted" docs/docs --include=*.md | grep -v news | head
````
<details><summary>result, 9045 chars</summary>

````
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..44fad78 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before you delete the user. | This user still owns {count} recipes. Hand them over or delete them before you delete the user."
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..2296d9b 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -60,39 +60,23 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
-        self._reassign_recipes(self._query_one(value, match_key))
         entry = super().delete(value, match_key)
         # Delete the user's directory
         shutil.rmtree(PrivateUser.get_directory(value))
         return entry
 
-    def _reassign_recipes(self, user: User) -> None:
+    def count_recipes_blocking_deletion(self, id: UUID4) -> int:
         """
-        Gives the recipes of the user to another user of the group that holds each recipe.
-        A recipe gets its household from its owner, so the query prefers a user of the same household.
+        Counts the recipes, in all groups, that the user must hand over or delete before deletion.
+        The default user in demo mode has none, because `delete` leaves that user as it is.
         """
-        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
-        for group_id in self.session.execute(stmt).scalars().all():
-            owner_stmt = (
-                select(User)
-    
... [6545 more characters]
````
</details>

**19. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes in
any group. detail.message gives the number of recipes. The server deletes
nothing.

The server no longer gives the recipes of a deleted user to a different
user. People did not expect to get these recipes.

BREAKING CHANGE: Hand over or delete the recipes of a user before you
delete the user.
EOF
sh ci/check-spec.sh main 2>&1 | tail -15; echo "exit ${PIPESTATUS[0]}"; git status --short
````
<details><summary>result, 182 chars</summary>

````
🔍 3 Total (in 17ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. The work is committed on `users-change`. The admin user, admin group and user repository tests pass (25), and so does `ci/check-spec.sh main`. I didn't run the full test suite.

The message in `detail.message` reads: "This user still owns 2 recipes. Hand them over or delete them before you delete the user."

**Changes to the spec** (`spec/product/accounts/`):
- The old hand-over rule is now "A user who owns recipes cannot be deleted". It counts recipes in every group.
- "Deleting an account keeps its recipes" is now "Deleting an account removes its tokens and picture", and links to the new rule.
- "Administrators can delete administrators" and "Deleting your own account warns" are reworded so they don't promise that every deletion succeeds.
- No decisions or kinds of verification changed, and there is nothing to check by hand.

**Tests:** I replaced the four hand-over tests with tests for the refusal. I also adjusted two tests that deleted a user who owned recipes (rated and favourited recipe, deleting a group with recipes).

**Things to know:**
- **Users moved to another group:** recipes left in the old group still block deletion, and the user can't reach them from the new group. An admin of the old group can hand them over or delete them. Otherwise, move the user back for a moment so they can do it.
- **Other languages:** I added only the English text. Until Crowdin fills in the others, a non-English request gets the key `exceptions.user-owns-recipes` instead of a sentence.
- **Demo mode:** deleting the default user still answers as if it worked and changes nothing, even if that user owns recipes.
- **Web app:** I left it unchanged. Its error handling reads `detail.message`, but I haven't tried this in a browser.
