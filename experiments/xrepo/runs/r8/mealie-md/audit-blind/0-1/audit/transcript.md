# 0-1 / audit


**1. Bash** 
````
cd /work/mealie; ls docs/product; cat docs/product/README.md; wc -l docs/product/*; git log --oneline | head -30; ls /work/handoff; git status --short
````
<details><summary>result, 3766 chars</summary>

````
README.md
accounts
cooking
general.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that do
... [1266 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; find docs/product -type f | xargs wc -c; cat docs/product/general.md
````
<details><summary>result, 23181 chars</summary>

````
 12387 docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 docs/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9272 docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 docs/product/cooking/recipes/cookbooks-organizers/general.md
 10718 docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4655 docs/product/cooking/recipes/comments-ratings-sharing/comments.md
  7560 docs/product/cooking/recipes/comments-ratings-sharing/share-links.md
  5967 docs/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6800 docs/product/cooking/recipes/comments-ratings-sharing/general.md
  9623 docs/product/cooking/recipes/recipe-basics/recipe-page.md
 11229 docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6469 docs/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3615 docs/product/cooking/recipes/recipe-basics/general.md
  6491 docs/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5587 docs/product/cooking/recipes/importing/ingredient-parsing.md
  9240 docs/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10213 docs/product/cooking/recipes/importing/ai-imports-and-providers.md
 11441 docs/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6272 docs/product/cooking/recipes/importing/general.md
  4538 docs/product/cooking/recipes/general.md
  7768 docs/product/cooking/households/members-and-invitations.md
  7864 docs/product/cooking/households/preferences-and-profile.md
 15517 docs/product/cooking/households/webhooks-notifiers-actions.md
  1028 docs/product/cooking/households/general.md
  3459 docs/product/cooking/foods-units-labels/matching-and-measures.md
 13721 docs/product/cooking/foods-units-labels/data-pages-and-pickers.md
  7560 docs/product/cooking/foods-units-labels/merging-and-seeding.md
 10501 docs/product/cooking/foods-units-labels/stored-data-and-api.md
  1042 docs/product/cooking/foods-units-labels/general.md
 12261 docs/product/cooking/shopping-lists/web-app-pages.md
  5622 docs/product/cooking/shopping-lists/recipes-on-lists.md
 14438 docs/product/cooking/shopping-lists/lists-and-items.md
  2700 docs/product/cooking/shopping-lists/general.md
  8499 docs/product/cooking/meal-plan/feed-webhooks-and-history.md
  4626 docs/product/cooking/meal-plan/random-meals-and-rules.md
  4678 docs/product/cooking/meal-plan/general.md
  9819 docs/product/cooking/meal-plan/entries-and-c
... [20681 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; git log --all --format='%h %ad %an %s%n%b' | head -40; git rev-list --all --count; git log -1 --stat | tail -3; cat .git/shallow 2>/dev/null
````
<details><summary>result (error), 233 chars</summary>

````
Exit code 1
8184471 Wed Dec 30 01:12:03 2026 +0000 Dev Mealie

1
 tests/utils/user_login.py                          |    12 +
 uv.lock                                            |  2770 ++++
 1879 files changed, 392043 insertions(+)
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product/accounts; cat general.md users/general.md users/sign-in-and-sessions.md users/passwords-and-api-tokens.md
````
<details><summary>result, 22186 chars</summary>

````
# Rules for accounts and administration

## At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

Holds in: [Passwords and API tokens](users/passwords-and-api-tokens.md), [Backups and maintenance](administration/backups-and-maintenance.md).

## A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

Holds in: [Sign-in and sessions](users/sign-in-and-sessions.md), [Backups and maintenance](administration/backups-and-maintenance.md).

## The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.

Holds in: [Managing users and households](administration/managing-users-and-households.md), [Accounts and profiles](users/accounts-and-profiles.md).
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

## Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

## Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

## Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

## Sign-in names are matched regardless of
... [19686 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie; ls routes routes/* core core/security core/security/providers services services/user_services repos/repository_users.py; cat core/settings/settings.py | sed -n 90,420p
````
<details><summary>result, 14657 chars</summary>

````
repos/repository_users.py
routes/__init__.py
routes/handlers.py
routes/utility_routes.py

core:
__init__.py
config.py
dependencies
exceptions.py
logger
release_checker.py
root_logger.py
security
settings

core/security:
__init__.py
hasher.py
providers
security.py
tokens.py

core/security/providers:
__init__.py
auth_provider.py
credentials_provider.py
ldap_provider.py
openid_provider.py
reverse_proxy_provider.py

routes:
__init__.py
_base
admin
app
auth
comments
explore
groups
handlers.py
households
media
organizers
parser
recipe
shared
spa
unit_and_foods
users
utility_routes.py
validators

routes/_base:
__init__.py
base_controllers.py
controller.py
mixins.py
pdf.py
permissions.py
routers.py

routes/admin:
__init__.py
admin_about.py
admin_backups.py
admin_debug.py
admin_email.py
admin_maintenance.py
admin_management_ai_providers.py
admin_management_groups.py
admin_management_households.py
admin_management_users.py

routes/app:
__init__.py
app_about.py

routes/auth:
__init__.py
auth.py
auth_cache.py

routes/comments:
__init__.py

routes/explore:
__init__.py
controller_public_cookbooks.py
controller_public_foods.py
controller_public_households.py
controller_public_labels.py
controller_public_organizers.py
controller_public_recipes.py

routes/groups:
__init__.py
controller_group_ai_providers.py
controller_group_households.py
controller_group_reports.py
controller_group_self_service.py
controller_labels.py
controller_migrations.py
controller_seeder.py

routes/households:
__init__.py
controller_cookbooks.py
controller_group_notifications.py
controller_group_recipe_actions.py
controller_household_self_service.py
controller_invitations.py
controller_mealplan.py
controller_mealplan_ical.py
controller_mealplan_rules.py
controller_shopping_lists.py
controller_webhooks.py

routes/media:
__init__.py
media_recipe.py
media_user.py

routes/organizers:
__init__.py
controller_categories.py
controller_tags.py
controller_tools.py

routes/parser:
__init__.py
ingredient_parser.py

routes/recipe:
__init__.py
_base.py
bulk_actions.py
comments.py
exports.py
recipe_crud_routes.py
shared_routes.py
timeline_events.py

routes/shared:
__init__.py

routes/spa:
__init__.py
manifest.py

routes/unit_and_foods:
__init__.py
foods.py
units.py

routes/users:
__init__.py
_helpers.py
api_tokens.py
crud.py
forgot_password.py
images.py
ratings.py
registration.py

routes/validators:
__init__.py
validators.py

services:
__init__.py
_base_service
analytics
backups_v2
email
event_bus_service
exporter

... [12157 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/mealie; cat routes/auth/auth.py routes/auth/auth_cache.py core/security/security.py core/security/hasher.py core/security/tokens.py core/security/providers/auth_provider.py core/security/providers/credentials_provider.py | grep -v '^from\|^import'
````
<details><summary>result, 27729 chars</summary>

````
public_router = APIRouter(tags=["Users: Authentication"])
user_router = UserAPIRouter(tags=["Users: Authentication"])
logger = root_logger.get_logger("auth")


settings = get_app_settings()


def _register_native_oidc_client(oauth_registry, client_args: dict[str, Any]) -> None:
    """Register the "oidc_native" client used by the native endpoints.

    It is the web client unless OIDC_NATIVE_CLIENT_ID is set. The secretless (public) mode only applies
    when that id is set and OIDC_NATIVE_CONFIDENTIAL is false; the web client is never affected.
    """
    client_id = settings.OIDC_NATIVE_CLIENT_ID or settings.OIDC_CLIENT_ID
    client_secret = settings.OIDC_CLIENT_SECRET
    native_client_args = client_args

    if not settings.OIDC_NATIVE_CONFIDENTIAL:
        if settings.OIDC_NATIVE_CLIENT_ID:
            client_secret = None
            native_client_args = {**client_args, "token_endpoint_auth_method": "none"}
        else:
            logger.warning(
                "[OIDC] OIDC_NATIVE_CONFIDENTIAL=false has no effect without OIDC_NATIVE_CLIENT_ID; "
                "the native endpoints will use the confidential client"
            )

    oauth_registry.register(
        "oidc_native",
        client_id=client_id,
        client_secret=client_secret,
        server_metadata_url=settings.OIDC_CONFIGURATION_URL,
        client_kwargs=native_client_args,
        code_challenge_method="S256",
    )


def _create_oidc_ssl_context(cafile: str | None = None, verify_strict: bool = True) -> ssl.SSLContext | None:
    """Build an SSLContext for OIDC requests, supporting custom CA files and relaxed strict verification."""
    if not cafile and verify_strict:
        return None

    # 1. Create a secure default client context (loads default system CAs)
    ssl_context = ssl.create_default_context(purpose=ssl.Purpose.SERVER_AUTH)

    # 2. Relax strict X509 verification flags to pre-Python 3.13 behavior
    if not verify_strict and hasattr(ssl, "VERIFY_X509_STRICT"):
        ssl_context.verify_flags &= ~ssl.VERIFY_X509_STRICT

    # 3. Load custom CA certificate/bundle if provided
    if cafile:
        ssl_context.load_verify_locations(cafile=cafile)

    return ssl_context


oauth = None
if settings.OIDC_READY:
    from authlib.integrations.starlette_client import OAuth

    oauth = OAuth(cache=AuthCache())
    scope = None
    if settings.OIDC_SCOPES_OVERRIDE:
        scope = settings.OIDC_SCOPES_OVERRIDE
    else:
        groups_claim = settings.OIDC_GROUPS
... [25229 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie; cat core/dependencies/dependencies.py | sed -n 30,300p; cat routes/users/api_tokens.py routes/users/forgot_password.py routes/users/crud.py services/user_services/password_reset_service.py routes/users/_helpers.py | grep -v '^from\|^import'
````
<details><summary>result, 17723 chars</summary>

````
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)


def is_logged_in(token: str = Depends(oauth2_scheme_soft_fail), session=Depends(generate_session)) -> bool:
    """
    When you need to determine if the user is logged in, but don't need the user, you can use this
    function to return a boolean value to represent if the user is logged in. No Auth exceptions are raised
    if the user is not logged in. This behavior is not the same as 'get_current_user'

    Args:
        token (str, optional): [description]. Defaults to Depends(oauth2_scheme_soft_fail).
        session ([type], optional): [description]. Defaults to Depends(generate_session).

    Returns:
        bool: True = Valid User / False = Not User
    """
    try:
        payload = jwt.decode(token, settings.SECRET, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        long_token: str = payload.get("long_token")

        if long_token is not None:
            try:
                if validate_long_live_token(session, token, payload.get("id")):
                    return True
            except Exception:
                return False

        return user_id is not None

    except Exception:
        return False


def get_public_group(group_slug: str = fastapi.Path(...), session=Depends(generate_session)) -> GroupOut:
    repos = get_repositories(session)
    group = repos.groups.get_by_slug_or_id(group_slug)

    if not group or group.preferences.private_group:
        raise HTTPException(404, "group not found")
    else:
        return group


async def get_auth_token(
    request: Request,
    token: str | None = Depends(oauth2_scheme_soft_fail),
) -> str:
    """The raw bearer token for this request, from the Authorization header or the session cookie.

    FastAPI caches dependency results per request, so routes that need the token itself as well as
    the user it resolves to share a single extraction.
    """
    if token is None and "mealie.access_token" in request.cookies:
        # Try extract from cookie
        return request.cookies.get("mealie.access_token", "")

    return token or ""


def try_get_current_user(
    token: str = Depends(get_auth_token),
    session=Depends(generate_session),
) -> PrivateUser | None:
    try:
        return get_current_user(token, session)
    except Exception:
        return None


def get_current_user(
    token: str = Depends(get_auth_token),
    session=Depends(generate_session),
) -> 
... [15223 more characters]
````
</details>

Reading the record subject by subject and checking each against the code. Accounts first.


**8. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_users.py; grep -n "tokens_pw_reset\|api_tokens" -A6 repos/repository_factory.py; cat schema/user/user.py | sed -n 20,200p; cat schema/user/user_passwords.py; cat routes/admin/admin_management_users.py services/user_services/user_service.py | grep -v '^from\|^import'; grep -rn "class UserRepo\|def create" repos/repository_generic.py | head
````
<details><summary>result, 15841 chars</summary>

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
... [13341 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/mealie; sed -n '/class User(/,$p' db/models/users/users.py; cat db/models/users/password_reset.py; sed -n '/def create(/,/def delete(/p' repos/repository_generic.py; grep -n "is_locked" -B3 -A8 schema/user/user.py; cat core/security/providers/ldap_provider.py core/security/providers/reverse_proxy_provider.py core/security/providers/openid_provider.py | grep -v '^from\|^import'; cat services/scheduler/tasks/reset_locked_users.py
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (35.1KB). Full output saved to: /root/.claude/projects/-work-mealie/79846530-f48c-42e2-a590-903e4ca28e41/tool-results/b1qenfre5.txt

Preview (start and end):
class User(SqlAlchemyBase, BaseMixins):
    __tablename__ = "users"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
    username: FilterableColumn[str | None] = mapped_column(String, index=True, unique=True)
    email: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    password: Mapped[str | None] = mapped_column(String)
[… 33.2KB omitted …]
            content = self._fetch_picture(picture)
            picture_hash = hashlib.sha256(content).hexdigest()
            if user.external_avatar_hash == picture_hash:
                return

            with get_temporary_path() as temp_path:
                temp_img = Path(temp_path).joinpath(str(uuid4()))
                temp_img.write_bytes(content)

                image = img.PillowMinifier.to_webp(temp_img)
                dest = PrivateUser.get_directory(user_id) / "profile.webp"
                shutil.move(image, dest)

            repos.users.patch(user_id, {"cache_key": cache.new_key(), "external_avatar_hash": picture_hash})
        except Exception as e:
            self._logger.debug("[OIDC] Could not update profile image from picture claim: %s", e)
from mealie.core import root_logger
from mealie.db.db_setup import session_context
from mealie.repos.repository_factory import AllRepositories
from mealie.services.user_services.user_service import UserService


def locked_user_reset():
    logger = root_logger.get_logger()
    logger.debug("resetting locked users")

    with session_context() as session:
        repos = AllRepositories(session, group_id=None, household_id=None)
        user_service = UserService(repos)

        unlocked = user_service.reset_locked_users()
        logger.debug(f"scheduled task unlocked {unlocked} users in the database")
        logger.info("locked users reset")
        return unlocked
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; sed -n '/class User(/,$p' db/models/users/users.py | sed -n 8,300p; cat db/models/users/password_reset.py | sed -n '/^class/,$p'
````
<details><summary>result, 8230 chars</summary>

````
    password: Mapped[str | None] = mapped_column(String)
    auth_method: Mapped[Enum[AuthMethod]] = mapped_column(Enum(AuthMethod), default=AuthMethod.MEALIE)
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

    owned_recipes_id: Mapped
... [5730 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/mealie; sed -n '/def create(/,/def create_many/p' repos/repository_generic.py; grep -n "is_locked" -B3 -A8 schema/user/user.py; cat core/security/providers/ldap_provider.py core/security/providers/reverse_proxy_provider.py | grep -v '^from\|^import'; sed -n '/class OpenID/,$p' core/security/providers/openid_provider.py
````
<details><summary>result, 23101 chars</summary>

````
    def create(self, data: Schema | BaseModel | dict) -> Schema:
        try:
            data = data if isinstance(data, dict) else data.model_dump()
            new_document = self.model(session=self.session, **data)
            self.session.add(new_document)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        self.session.refresh(new_document)

        return self.schema.model_validate(new_document)

    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
226-        return user_dir
227-
228-    @property
229:    def is_locked(self) -> bool:
230-        if self.locked_at is None:
231-            return False
232-
233-        lockout_expires_at = self.locked_at + timedelta(hours=get_app_settings().SECURITY_USER_LOCKOUT_TIME)
234-        return lockout_expires_at > datetime.now(UTC)
235-
236-    def directory(self) -> Path:
237-        return PrivateUser.get_directory(self.id)




class LDAPProvider(CredentialsProvider):
    """Authentication provider that authenticats a user against an LDAP server using username/password combination"""

    _logger = root_logger.get_logger("ldap_provider")

    def __init__(self, session: Session, data: CredentialsRequest) -> None:
        super().__init__(session, data)
        self.conn = None

    def authenticate(self) -> tuple[str, timedelta] | None:
        """Attempt to authenticate a user given a username and password against an LDAP provider"""
        # When LDAP is enabled, we need to still also support authentication with Mealie backend
        # First we look to see if we have a user. If we don't we'll attempt to create one with LDAP
        # If we do find a user, we will check if their auth method is LDAP and attempt to authenticate
        # Otherwise, we will proceed with Mealie authentication
        user = self.try_get_user(self.data.username)
        if not user or user.auth_method == AuthMethod.LDAP:
            user = self.get_user()
            if user:
                return self.get_access_token(user, self.data.remember_me)

        return super().authenticate()

    def search_user(self, conn: LDAPObject) -> list[tuple[str, dict[str, list[bytes]]]] | None:
        """
        Searches for a user by LDAP_ID_ATTRIBUTE, LDAP_MAIL_ATTRIBUTE, and the provided LDAP_USER_FILTER.
        If none or multiple users are found, return False
        """
        if not self.data:
            return None
      
... [20601 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/mealie; sed -n '/def create_many/,/def delete(/p' repos/repository_generic.py; grep -n "class PrivateUser" -A14 schema/user/user.py; grep -n "def get_one" -A30 repos/repository_generic.py; grep -n "def _filter_builder" -A18 repos/repository_generic.py; grep -n "group_id\|user_id" db/models/users/users.py | head
````
<details><summary>result, 6136 chars</summary>

````
    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
        new_documents = []
        try:
            for document in data:
                document = document if isinstance(document, dict) else document.model_dump()
                new_document = self.model(session=self.session, **document)
                new_documents.append(new_document)

            self.session.add_all(new_documents)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        for created_document in new_documents:
            self.session.refresh(created_document)

        return [self.schema.model_validate(x) for x in new_documents]

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
        """Update a database entry.
        Args:
            session (Session): Database Session
            match_value (str): Match "key"
            new_data (str): Match "value"

        Returns:
            dict: Returns a dictionary representation of the database entry
        """
        new_data = new_data if isinstance(new_data, dict) else new_data.model_dump()

        entry = self._query_one(match_value=match_value)
        entry.update(session=self.session, **self._keep_scope(entry, new_data))

        self.session.commit()
        return self.schema.model_validate(entry)

    def update_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
        document_data_by_id: dict[str, dict] = {}
        for document in data:
            document_data = document if isinstance(document, dict) else document.model_dump()
            document_data_by_id[document_data["id"]] = document_data

        documents_to_update_query = (
            self._query()
            .filter(self.model.id.in_(list(document_data_by_id.keys())))
            .filter_by(**self._filter_builder())
        )
        documents_to_update = self.session.execute(documents_to_update_query).unique().scalars().all()

        updated_documents = []
        for document_to_update in documents_to_update:
            data = self._keep_scope(document_to_update, document_data_by_id[document_to_update.id])  # type: ignore
            document_to_update.update(session=self.session, **data)  # type: ignore
            updated_documents.append(document_to_update)

        self.session.commit()
        return [self.schema.model_validate(x) for x in updated_documents]

    def patch(self, ma
... [3636 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; grep -rn "PasswordResetModel\b\|tokens_pw_reset\|_delete_user_tokens" --include=*.py . | grep -v "^./alembic\|import"; ls scripts 2>/dev/null; cat scripts/reset_locked_users.py scripts/change_password.py 2>/dev/null | grep -v '^from\|^import'; ls services/scheduler/tasks; cat app.py | sed -n '/def start_scheduler/,/def api_routers/p'; grep -rn "reset_locked_users\|locked_user_reset\|unlock_user\b" --include=*.py .
````
<details><summary>result, 5565 chars</summary>

````
./schema/user/user_passwords.py:41:            selectinload(PasswordResetModel.user).joinedload(User.group),
./schema/user/user_passwords.py:42:            selectinload(PasswordResetModel.user).joinedload(User.household),
./schema/user/user_passwords.py:43:            selectinload(PasswordResetModel.user).joinedload(User.tokens),
./db/models/users/password_reset.py:13:class PasswordResetModel(SqlAlchemyBase, BaseMixins):
./db/models/users/users.py:99:    password_reset_tokens: Mapped[list[PasswordResetModel]] = orm.relationship("PasswordResetModel", **sp_args)
./repos/repository_factory.py:349:    def tokens_pw_reset(self) -> GroupRepositoryGeneric[PrivatePasswordResetToken, PasswordResetModel]:
./repos/repository_factory.py:351:            self.session, PK_TOKEN, PasswordResetModel, PrivatePasswordResetToken, group_id=self.group_id
./services/scheduler/tasks/purge_password_reset.py:20:        stmt = delete(PasswordResetModel).filter(PasswordResetModel.created_at <= limit)
./services/user_services/password_reset_service.py:34:        return self.db.tokens_pw_reset.create(PasswordResetTokenSave(user_id=user.id, token=url_safe_token()))
./services/user_services/password_reset_service.py:36:    def _delete_user_tokens(self, user_id: UUID4) -> None:
./services/user_services/password_reset_service.py:37:        self.db.session.execute(delete(PasswordResetModel).where(PasswordResetModel.user_id == user_id))
./services/user_services/password_reset_service.py:40:    def _get_valid_token(self, token: str) -> PasswordResetModel | None:
./services/user_services/password_reset_service.py:42:            select(PasswordResetModel).where(PasswordResetModel.token == token)
./services/user_services/password_reset_service.py:82:        self._delete_user_tokens(user.id)
change_password.py
make_admin.py
reprocess_images.py
reset_locked_users.py


def main():
    confirmed = input("Are you sure you want to reset all locked users? (y/n) ")

    if confirmed != "y":
        print("aborting")  # noqa
        exit(0)

    logger = root_logger.get_logger()

    with session_context() as session:
        repos = AllRepositories(session, group_id=None, household_id=None)
        user_service = UserService(repos)

        locked_users = user_service.get_locked_users()

        if not locked_users:
            logger.error("no locked users found")

        for user in locked_users:
            logger.info(f"unlocking user {user.username}")
            user_service.unlock_user(user)

  
... [3065 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; cat services/scheduler/tasks/purge_password_reset.py services/scheduler/tasks/purge_registration.py | grep -v '^from\|^import'; sed -n '/def auto_init/,$p' db/models/_model_utils/auto_init.py
````
<details><summary>result, 5335 chars</summary>

````
logger = root_logger.get_logger()


def purge_password_reset_tokens():
    """Purges tokens older than the password reset token lifetime"""
    logger.debug("purging password reset tokens")
    lifetime = datetime.timedelta(hours=get_app_settings().PASSWORD_RESET_TOKEN_TIME)
    limit = datetime.datetime.now(datetime.UTC) - lifetime

    with session_context() as session:
        stmt = delete(PasswordResetModel).filter(PasswordResetModel.created_at <= limit)
        session.execute(stmt)
        session.commit()
        session.close()
        logger.info("password reset tokens purged")



logger = root_logger.get_logger()

def purge_group_registration():
    """Purges invitations after a week"""
    logger.debug("purging expired registration tokens")
    limit = datetime.datetime.now(datetime.UTC) - datetime.timedelta(weeks=1)

    with session_context() as session:
        stmt = delete(GroupInviteToken).filter(GroupInviteToken.created_at <= limit)
        session.execute(stmt)
        session.commit()
        session.close()

    logger.info("registration token purged")
def auto_init():  # sourcery no-metrics
    """Wraps the `__init__` method of a class to automatically set the common
    attributes.

    Args:
        exclude (Union[set, list], optional): [description]. Defaults to None.
    """

    def decorator(init):
        @wraps(init)
        def wrapper(self: SqlAlchemyBase, *args, **kwargs):  # sourcery no-metrics
            """
            Custom initializer that allows nested children initialization.
            Only keys that are present as instance's class attributes are allowed.
            These could be, for example, any mapped columns or relationships.

            Code inspired from GitHub.
            Ref: https://github.com/tiangolo/fastapi/issues/2194
            """
            cls = self.__class__
            config = _get_config(cls, protect_primary_key=not inspect(self).transient)
            exclude = config.exclude

            alchemy_mapper: Mapper = self.__mapper__
            model_columns: ColumnCollection = alchemy_mapper.columns
            relationships = alchemy_mapper.relationships

            session: Session = kwargs.get("session", None)
            group_id = kwargs.get("group_id")

            if session is None:
                raise ValueError("Session is required to initialize the model with `auto_init`")

            for key, val in kwargs.items():
                if key in exclude:
                    c
... [2835 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie/docs/product/accounts; cat users/registration.md users/accounts-and-profiles.md users/external-sign-in.md
````
<details><summary>result, 20969 chars</summary>

````
# Registration

## New accounts

How an installation gets its first account, and how people register, with or without an invitation.

### An empty installation starts with a default administrator

An installation without users creates the administrator changeme@example.com with the password MyPassword.
The app reports a first login as long as an account with that address exists.
In demo mode this account cannot be changed or deleted.

### Registering with a new group

POST /api/users/register without an invitation is answered 403 unless ALLOW_SIGNUP is on (default off).
It names a new group and may name its household; the two passwords must match, email and username are stored in lower case, and a taken one answers 409.
The new user holds the household, group, invite and organize permissions, but is not an administrator.
Example foods and units in the chosen language are added on request.

### An invitation lets someone join a household

A user with the invite permission creates an invitation for a number of uses, for their own household; only an administrator may choose another one, and only administrators list invitations.
It can be mailed as a registration link.
Registering with it works while open sign-up is off, puts the new user into its group and household without any permissions, and uses it once; a used-up or unknown token answers 400.
Invitations older than 4 days are removed daily.
With ALLOW_PASSWORD_LOGIN off, none can be created or mailed.

## Registration and first-start calls

Registering through the API, what it creates, and what a fresh installation reports.

### How registration fields are read

Email and username are trimmed and lower-cased and the full name is trimmed.
The body needs a group name or an invitation token and matching passwords, an unknown locale (default en-US) is refused, and these failures answer 422.

### An empty invitation token is refused as disabled sign-up

A registration that sends groupToken as an empty string answers 403 User Registration is Disabled, even when ALLOW_SIGNUP is on.

### A taken group name is numbered

Registering with the name of an existing group never joins it: a new group is created with (1), (2) and so on appended.

### Naming a household can leave the group with two

A new group always gets a household with the DEFAULT_HOUSEHOLD name.
If the registration names a different household, a second one is created and the new user is put into that one.

### The registration switches set preference
... [18469 more characters]
````
</details>

Accounts so far: locked-out users seem to stay locked after the automatic release, which I've confirmed in the code. Now checking registration, profiles and external sign-in.


**16. Bash** 
````
cd /work/mealie/mealie; cat routes/users/registration.py services/user_services/registration_service.py routes/users/images.py routes/users/ratings.py schema/user/registration.py routes/households/controller_invitations.py | grep -v '^from\|^import'; cat services/scheduler/tasks/purge_group_exports.py | head -5; cat routes/validators/validators.py | grep -v '^from\|^import' | head -40
````
<details><summary>result, 15336 chars</summary>

````
router = APIRouter(prefix="/register")


@controller(router)
class RegistrationController(BasePublicController):
    event_bus: EventBusService = Depends(EventBusService.as_dependency)

    @router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
    def register_new_user(self, data: UserRegistrationCreate):
        settings = get_app_settings()

        if not settings.ALLOW_SIGNUP and data.group_token is None or data.group_token == "":
            raise forbidden("User Registration is Disabled")

        registration_service = RegistrationService(
            self.logger,
            get_repositories(self.session, group_id=None, household_id=None),
            self.translator,
        )

        result = registration_service.register_user(data)

        self.event_bus.dispatch(
            integration_id="registration",
            group_id=result.group_id,
            household_id=result.household_id,
            event_type=EventTypes.user_signup,
            document_data=EventUserSignupData(username=result.username, email=result.email),
        )

        return result




class RegistrationService:
    logger: Logger
    repos: AllRepositories

    def __init__(self, logger: Logger, db: AllRepositories, translator: Translator):
        self.logger = logger
        self.repos = db
        self.t = translator.t

    def _create_new_user(self, group: GroupOut, household: HouseholdOut, new_group: bool) -> PrivateUser:
        new_user = UserIn(
            email=self.registration.email,
            username=self.registration.username,
            password=hash_password(self.registration.password),
            full_name=self.registration.full_name,
            advanced=self.registration.advanced,
            group=group,
            household=household,
            can_invite=new_group,
            can_manage=new_group,
            can_manage_household=new_group,
            can_organize=new_group,
        )

        # TODO: problem with repository type, not type here
        return self.repos.users.create(new_user)  # type: ignore

    def _register_new_group(self) -> GroupOut:
        group_data = GroupBase(name=self.registration.group)

        group_preferences = GroupPreferencesCreate(
            group_id=uuid4(),
            private_group=self.registration.private,
        )

        return GroupService.create_group(self.repos, group_data, group_preferences)

    def _fetch_or_register_new_household(self, group_id: UUID4) -> Ho
... [12836 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie/mealie; cat routes/_base/permissions.py 2>/dev/null | grep -v '^from'; grep -rn "def can_\|class OperationChecks" -A6 routes/_base/*.py | head -40; grep -n "OIDC_\|REVERSE_PROXY\|MAX_PICTURE\|LDAP_" core/settings/settings.py | grep "=" | head -40; grep -rn "MAX_PICTURE" core/security/providers/openid_provider.py; cat schema/user/auth.py | grep -v ^from
````
<details><summary>result, 6007 chars</summary>

````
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
    return HTTPException(status_code, detail=ErrorResponse.respond(message=message))


def forbidden(message: str | None = None) -> HTTPException:
    """The caller can see the resource but may not perform the action."""
    return _error(status.HTTP_403_FORBIDDEN, message)


def not_found(message: str | None = None) -> HTTPException:
    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
    return _error(status.HTTP_404_NOT_FOUND, message)


class RequirePermission:
    """
    Route dependency that answers 403 unless the current user holds `perm`. The instance stays on the
    route's dependant, so the permission each route declares can be read back from `app.routes`.
    """

    def __init__(self, perm: Perm) -> None:
        self.perm = perm

    def __call__(
        self,
        user: PrivateUser = Depends(get_current_user),
        translator: Translator = Depends(get_locale_provider),
    ) -> None:
        if not _GRANTED_BY[self.perm](user):
            raise forbidden(translator.t("exceptions.permission-denied"))


def require(perm: Perm) -> Any:
    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
    return Depends(RequirePermission(perm))
393:    LDAP_AUTH_ENABLED: bool = False
394:    LDAP_SERVER_URL: str | None = None
395:    LDAP_TLS_INSECURE: bool = False
396:    LDAP_TLS_CACERTFILE: str | None = None
397:    LDAP_ENABLE_STARTTLS: bool = False
398:    LDAP_BASE_DN: str | None = None
399:    
... [3507 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie/mealie; cat services/group_services/group_service.py | sed -n '/def create_group/,/def calculate/p'; grep -n "def group_invite_tokens" -A10 repos/repository_factory.py; grep -rn "weeks=\|4 days\|days=4" --include=*.py . | grep -v alembic; grep -rn "4 days\|four days" ../docs/docs ../frontend/app/lang/messages/en-US.json lang/messages/en-US.json | head
````
<details><summary>result, 2206 chars</summary>

````
    def create_group(repos: AllRepositories, g_base: GroupBase, prefs: GroupPreferencesCreate | None = None):
        """
        Creates a new group in the database with the required associated table references to ensure
        the group includes required preferences and default household.
        """
        new_group = repos.groups.create(g_base)

        if prefs is None:
            prefs = GroupPreferencesCreate(group_id=new_group.id)
        else:
            prefs.group_id = new_group.id

        group_repos = get_repositories(repos.session, group_id=new_group.id, household_id=None)
        group_preferences = group_repos.group_preferences.create(prefs)
        group_ai_provider_settings = group_repos.group_ai_provider_settings.create({"group_id": new_group.id})

        settings = get_app_settings()
        household = HouseholdService.create_household(
            group_repos,
            HouseholdCreate(name=settings.DEFAULT_HOUSEHOLD, group_id=new_group.id),
            prefs=HouseholdPreferencesCreate(
                private_household=group_preferences.private_group,
                recipe_public=not group_preferences.private_group,
            ),
        )

        new_group.preferences = group_preferences
        new_group.ai_provider_settings = group_ai_provider_settings
        new_group.households = [household]

        return new_group

    def calculate_group_storage(self, group_id: None | UUID4 = None) -> GroupStorage:
433:    def group_invite_tokens(self) -> HouseholdRepositoryGeneric[InviteTokenOut, GroupInviteToken]:
434-        return HouseholdRepositoryGeneric(
435-            self.session,
436-            PK_TOKEN,
437-            GroupInviteToken,
438-            InviteTokenOut,
439-            group_id=self.group_id,
440-            household_id=self.household_id,
441-        )
442-
443-    @cached_property
./services/scheduler/tasks/purge_registration.py:14:    limit = datetime.datetime.now(datetime.UTC) - datetime.timedelta(weeks=1)
../docs/docs/news/surveys/2024-october/q10.md:169:> A way to persist date preferences, eg I often want to look two days back and 14 days forward. Switching between edit mode and normal is confusing at first
````
</details>

**19. Bash** 
````
cd /work/mealie/frontend/app; ls pages pages/* components/Domain/User components/Domain/Household composables | head -80; cat pages/login.vue | sed -n '/<script/,$p'
````
<details><summary>result, 9817 chars</summary>

````
pages/admin.vue
pages/forgot-password.vue
pages/index.vue
pages/login.vue
pages/reset-password.vue

components/Domain/Household:
GroupMealPlanCalendarDialog.vue
GroupMealPlanEntryDialog.vue
GroupMealPlanRuleForm.vue
GroupWebhookEditor.vue
HouseholdPreferencesEditor.vue

components/Domain/User:
UserAvatar.vue
UserInviteDialog.vue
UserPasswordStrength.vue
UserProfileLinkCard.vue
UserRegistrationForm.vue

composables:
__tests__
api
forms
partials
recipe-page
recipes
shopping-list-page
store
use-ai-providers.ts
use-announcements.ts
use-auth-backend.ts
use-clear-composable-caches.ts
use-context-presents.ts
use-copy.ts
use-default-activity.ts
use-edit-dialog-recipes.ts
use-global-i18n.ts
use-group-cookbooks.ts
use-group-mealplan.ts
use-group-recipe-actions.ts
use-group-webhooks.ts
use-groups.ts
use-households.ts
use-locales
use-logged-in-state.ts
use-mealie-auth.ts
use-mealplan-rules.ts
use-mealplan-scale.ts
use-navigation-warning.ts
use-new-recipe-options.ts
use-passwords.ts
use-paste-image.ts
use-query-filter-builder.ts
use-recipe-explorer-search.ts
use-recipe-filter-fields.ts
use-router.ts
use-scroll-position.ts
use-search.test.ts
use-search.ts
use-setup
use-sidebar-state.test.ts
use-sidebar-state.ts
use-toast.ts
use-token-cookie.ts
use-user.ts
use-users
use-utils.ts
use-validators.ts

pages:
admin
admin.vue
forgot-password.vue
g
group
household
index.vue
login.vue
register
<script setup lang="ts">
import { useDark, useSessionStorage, whenever } from "@vueuse/core";
import { useLoggedInState } from "~/composables/use-logged-in-state";
import { usePasswordField } from "~/composables/use-passwords";
import { alert } from "~/composables/use-toast";
import { useAsyncKey } from "~/composables/use-utils";
import { isSafeRedirectTarget } from "~/lib/validators/redirect";
import type { AppStartupInfo } from "~/lib/api/types/admin";
import { useUserActivityPreferences } from "~/composables/use-users/preferences";

definePageMeta({
  layout: "blank",
});
const isDark = useDark();

const router = useRouter();
const route = useRoute();
const i18n = useI18n();
const auth = useMealieAuth();
const { $appInfo, $axios } = useNuxtApp();
const { loggedIn } = useLoggedInState();
const groupSlug = computed(() => auth.user.value?.groupSlug);
const isDemo = ref(false);
const isFirstLogin = ref(false);
const activityPreferences = useUserActivityPreferences();
const { getDefaultActivityRoute } = useDefaultActivity();

// Survives the page reload that happens during OIDC redirect
cons
... [7317 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie/frontend/app; sed -n '1,/<script/p' pages/login.vue; cat lib/validators/redirect.ts; grep -rn "useUserActivityPreferences" -A8 composables/use-users/preferences.ts; cat components/Domain/User/UserInviteDialog.vue | sed -n '1,400p' | grep -v "^\s*$" | head -150
````
<details><summary>result, 12167 chars</summary>

````
<template>
  <v-container
    fluid
    class="d-flex justify-center align-center flex-column fill-height"
    :class="{
      'bg-off-white': !$vuetify.theme.current.dark && !isDark,
    }"
  >
    <v-progress-circular
      v-if="reverseProxyLoggingIn"
      indeterminate
      color="primary"
      size="64"
    />
    <template v-else>
      <v-alert
        v-if="isFirstLogin"
        class="my-4"
        type="info"
        :icon="$globals.icons.information"
        :style="{ flex: 'none' }"
      >
        <div>
          <p class="mb-3">
            {{ $t('user.it-looks-like-this-is-your-first-time-logging-in') }}
          </p>
          <p class="mb-1">
            <strong>{{ $t('user.username') }}: </strong>changeme@example.com
            <AppButtonCopy
              copy-text="changeme@example.com"
              color="info"
              btn-class="h-auto"
            />
          </p>
          <p class="mb-3">
            <strong>{{ $t('user.password') }}: </strong>MyPassword
            <AppButtonCopy
              copy-text="MyPassword"
              color="info"
              btn-class="h-auto"
            />
          </p>
          <p>
            {{ $t('user.dont-want-to-see-this-anymore-be-sure-to-change-your-email') }}
          </p>
        </div>
      </v-alert>
      <v-card
        tag="section"
        class="d-flex flex-column align-center w-100"
        max-width="600"
      >
        <v-toolbar
          color="primary"
          class="d-flex justify-center mb-4"
          dark
        >
          <v-toolbar-title class="text-h4 text-center">
            Mealie
          </v-toolbar-title>
        </v-toolbar>
        <AppLogo :size="100" />
        <v-card-title class="text-h5 justify-center pb-3">
          {{ $t('user.sign-in') }}
        </v-card-title>
        <v-card-text class="w-100">
          <v-form @submit.prevent="authenticate">
            <v-text-field
              v-if="$appInfo.allowPasswordLogin"
              id="username"
              v-model="form.email"
              :prepend-inner-icon="$globals.icons.email"
              variant="solo-filled"
              flat
              width="100%"
              autofocus
              autocomplete="username"
              name="username"
              :label="$t('user.email-or-username')"
              type="text"
            />
            <v-text-field
              v-if="$appInfo.allowPasswordLogin"
              id="password"
              v-model="form
... [9667 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie/mealie; grep -n "def create\b\|def create(" -B2 -A22 repos/repository_group.py 2>/dev/null | head -40; cd ../frontend/app; ls pages/register* pages/register/* pages/admin pages/admin/* pages/group pages/household pages/household/* pages/user pages/user/* 2>/dev/null; cat composables/use-passwords.ts
````
<details><summary>result, 3323 chars</summary>

````
15-
16-class RepositoryGroup(RepositoryGeneric[GroupOut, Group]):
17:    def create(self, data: GroupBase | dict) -> GroupOut:  # type: ignore[override]
18-        if isinstance(data, GroupBase):
19-            data = data.model_dump()
20-
21-        max_attempts = 10
22-        original_name = cast(str, data["name"])
23-
24-        attempts = 0
25-        while True:
26-            try:
27-                data["slug"] = slugify(data["name"])
28-                return super().create(data)
29-            except IntegrityError:
30-                self.session.rollback()
31-                attempts += 1
32-                if attempts >= max_attempts:
33-                    raise
34-
35-                data["name"] = f"{original_name} ({attempts})"
36-
37-    def create_many(self, data: Iterable[GroupBase | dict]) -> list[GroupOut]:  # type: ignore[override]
38-        # since create uses special logic for resolving slugs, we don't want to use the standard create_many method
39-        return [self.create(new_group) for new_group in data]
pages/admin/backups.vue
pages/admin/setup.vue
pages/admin/site-settings.vue
pages/household/index.vue
pages/household/members.vue
pages/household/notifiers.vue
pages/household/webhooks.vue
pages/register/index.test.ts
pages/register/index.vue
pages/register/states.ts

pages/admin:
backups.vue
debug
maintenance
manage
setup.vue
site-settings.vue

pages/admin/debug:
ai-providers.vue
parser.vue

pages/admin/maintenance:
index.vue

pages/admin/manage:
groups
households
users

pages/group:
data
data.vue
index.vue
migrations.vue
reports

pages/household:
index.vue
mealplan
members.vue
notifiers.vue
webhooks.vue

pages/household/mealplan:
planner
planner.vue
settings.vue

pages/register:
index.test.ts
index.vue
states.ts

pages/user:
[id]
profile

pages/user/[id]:
favorites.vue

pages/user/profile:
api-tokens.vue
edit.test.ts
edit.vue
index.vue
import { computed } from "vue";
import type { VueI18n } from "vue-i18n";
import { scorePassword } from "~/lib/validators";

export function usePasswordField() {
  const show = ref(false);
  const { $globals } = useNuxtApp();

  const passwordIcon = computed(() => {
    return show.value ? $globals.icons.eyeOff : $globals.icons.eye;
  });
  const inputType = computed(() => (show.value ? "text" : "password"));

  const togglePasswordShow = () => {
    show.value = !show.value;
  };

  return {
    inputType,
    togglePasswordShow,
    passwordIcon,
  };
}

export const usePasswordStrength = (p
... [823 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/^watch(inviteDialog/,/<\/script>/p' components/Domain/User/UserInviteDialog.vue; grep -rn "UserInviteDialog" -B3 pages components | grep -v import | head -20; cat lib/validators/password.ts 2>/dev/null || grep -rn "function scorePassword" -A30 lib/validators
````
<details><summary>result, 1932 chars</summary>

````
watch(inviteDialog, (val) => {
  if (val && !isAdmin.value) {
    getSignupLink();
  }
});

watch(selectedHousehold, (newVal) => {
  if (newVal && selectedGroup.value) {
    getSignupLink(selectedGroup.value, selectedHousehold.value);
  }
});

// initial fetch
fetchGroupsAndHouseholds();
</script>
pages/admin/manage/users/index.vue-1-<template>
pages/admin/manage/users/index.vue-2-  <v-container fluid>
pages/admin/manage/users/index.vue:3:    <UserInviteDialog v-model="inviteDialog" />
--
--
pages/user/profile/index.vue-29-            @click="inviteDialog = true"
pages/user/profile/index.vue-30-          />
pages/user/profile/index.vue-31-        </v-card-actions>
pages/user/profile/index.vue:32:        <UserInviteDialog v-model="inviteDialog" />
--
const flaggedWords = ["password", "mealie", "admin", "qwerty", "login"];

/**
 * scorePassword returns a score for a given password between 0 and 100.
 * if a password contains a flagged word, it returns 0.
 * @param pass
 * @returns
 */
export function scorePassword(pass: string): number {
  let score = 0;
  if (!pass) return score;

  if (pass.length < 6) return score;

  // Check for flagged words
  for (const word of flaggedWords) {
    if (pass.toLowerCase().includes(word)) {
      return 0;
    }
  }

  // award every unique letter until 5 repetitions
  const letters: { [key: string]: number } = {};

  for (let i = 0; i < pass.length; i++) {
    letters[pass[i]] = (letters[pass[i]] || 0) + 1;
    score += 5.0 / letters[pass[i]];
  }

  // bonus points for mixing it up
  const variations: { [key: string]: boolean } = {
    digits: /\d/.test(pass),
    lower: /[a-z]/.test(pass),
    upper: /[A-Z]/.test(pass),
    nonWords: /\W/.test(pass),
  };

  let variationCount = 0;
  for (const check in variations) {
    variationCount += variations[check] === true ? 1 : 0;
  }
  score += (variationCount - 1) * 10;

  return Math.max(Math.min(score, 100), 0);
}
````
</details>

**23. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/<script/,/<\/script>/p' pages/register/index.vue; grep -n "validUsername\|validEmail\|useAsyncValidator\|blank\|seed\|private\|advanced" components/Domain/User/UserRegistrationForm.vue | head; sed -n '/<script/,$p' pages/forgot-password.vue pages/reset-password.vue
````
<details><summary>result, 11382 chars</summary>

````
<script setup lang="ts">
import { useDark } from "@vueuse/core";
import { States, RegistrationType, useRegistration } from "./states";
import { useUserRegistrationForm } from "~/composables/use-users/user-registration-form";
import { useRouteQuery } from "~/composables/use-router";
import { validators, useAsyncValidator } from "~/composables/use-validators";
import { useUserApi } from "~/composables/api";
import { alert } from "~/composables/use-toast";
import type { UserRegistrationCreate } from "~/lib/api/types/user";
import { usePublicApi } from "~/composables/api/api-client";
import { useLocales } from "~/composables/use-locales";
import UserRegistrationForm from "~/components/Domain/User/UserRegistrationForm.vue";
import type { VForm } from "~/types/auto-forms";

definePageMeta({
  layout: "blank",
});

const inputAttrs = {
  variant: "filled",
  validateOnBlur: true,
};

const i18n = useI18n();
const isDark = useDark();

// Registration Context
const state = useRegistration();

// Handle Token URL / Initialization
const token = useRouteQuery("token");
function initialUser() {
  return false;
}
onMounted(() => {
  if (token.value) {
    state.setState(States.ProvideAccountDetails);
    state.setType(RegistrationType.JoinGroup);
  }
  if (initialUser()) {
    state.setState(States.ProvideGroupDetails);
    state.setType(RegistrationType.InitialGroup);
  }
});

// Initial
const initial = {
  createGroup: () => {
    state.setState(States.ProvideGroupDetails);
    state.setType(RegistrationType.CreateGroup);
    if (token.value != null) {
      token.value = null;
    }
  },
  joinGroup: () => {
    state.setState(States.ProvideToken);
    state.setType(RegistrationType.JoinGroup);
  },
};

// Provide Token
const domTokenForm = ref<VForm | null>(null);
function validateToken() {
  return Boolean(token.value && token.value.trim());
}
const isTokenValid = computed(() => validateToken());
const provideToken = {
  next: async () => {
    if (!await safeValidate(domTokenForm as Ref<VForm>)) {
      return;
    }
    if (validateToken()) {
      state.setState(States.ProvideAccountDetails);
    }
  },
};

// Provide Group Details
const publicApi = usePublicApi();
const domGroupForm = ref<VForm | null>(null);
const isGroupFormValid = ref(false);
const groupName = ref("");
const groupSeed = ref(false);
const groupPrivate = ref(false);
const groupErrorMessages = ref<string[]>([]);
const { validate: validGroupName, valid: groupNameValid } = useAsyncValidator(
  gr
... [8882 more characters]
````
</details>

**24. Bash** 
````
cd /work/mealie/frontend/app; sed -n '1,/<script/p' pages/forgot-password.vue | grep -n "rules\|v-model\|disabled"; sed -n '/<script/,$p' pages/user/profile/edit.vue; grep -n "v-if\|to=\|:to\|link\b" pages/user/profile/index.vue | head -60
````
<details><summary>result, 4518 chars</summary>

````
19:            v-model="state.email"
27:            :rules="[validators.email]"
<script setup lang="ts">
import { useUserApi } from "~/composables/api";
import UserAvatar from "~/components/Domain/User/UserAvatar.vue";
import UserPasswordStrength from "~/components/Domain/User/UserPasswordStrength.vue";
import { validators } from "~/composables/use-validators";
import { useUserActivityPreferences } from "~/composables/use-users/preferences";
import useDefaultActivity from "~/composables/use-default-activity";
import { ActivityKey } from "~/lib/api/types/activity";
import type { UserBase } from "~/lib/api/types/user";
import type { VForm } from "~/types/auto-forms";

definePageMeta({
  middleware: ["auth"],
});

const i18n = useI18n();
const auth = useMealieAuth();
const { getDefaultActivityLabels, getActivityLabel, getActivityKey } = useDefaultActivity();
const user = computed(() => auth.user.value);

useSeoMeta({
  title: i18n.t("settings.profile"),
});

const activityPreferences = useUserActivityPreferences();
const activityOptions = getDefaultActivityLabels(i18n);
const selectedDefaultActivity = ref(getActivityLabel(i18n, activityPreferences.value.defaultActivity));
watch(selectedDefaultActivity, () => {
  activityPreferences.value.defaultActivity = getActivityKey(i18n, selectedDefaultActivity.value) ?? ActivityKey.RECIPES;
});

const userCopy = ref({ ...user.value });
watch(user, () => {
  userCopy.value = { ...user.value };
});

const api = useUserApi();
const showPassword = ref(false);
const password = reactive({
  current: "",
  newOne: "",
  newTwo: "",
});

const passwordsMatch = computed(() => password.newOne === password.newTwo && password.newOne.length > 0);

const userUpdate = ref<VForm | null>(null);

async function updateUser() {
  const { valid } = (await userUpdate.value?.validate()) ?? { valid: false };
  if (!valid) return;

  const userData = userCopy.value;
  if (!userData?.id || !userData.email) return;

  const updatePayload: UserBase = {
    id: userData.id,
    username: userData.username,
    fullName: userData.fullName,
    email: userData.email,
    authMethod: userData.authMethod,
    admin: userData.admin,
    group: userData.group,
    household: userData.household,
    showAnnouncements: userData.showAnnouncements,
    advanced: userData.advanced,
    canInvite: userData.canInvite,
    canManage: userData.canManage,
    canManageHousehold: userData.canManageHousehold,
    canOrganize: userData.canOrganize,
  };

  const { re
... [2018 more characters]
````
</details>

**25. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/<script/,$p' pages/user/profile/index.vue pages/user/profile/api-tokens.vue; sed -n '1,/<script/p' pages/user/profile/api-tokens.vue pages/user/profile/edit.vue | grep -n "rules\|v-model\|disabled\|@click\|v-if\|accept"
````
<details><summary>result, 7174 chars</summary>

````
<script setup lang="ts">
import UserProfileLinkCard from "@/components/Domain/User/UserProfileLinkCard.vue";
import { useUserApi } from "~/composables/api";
import UserAvatar from "@/components/Domain/User/UserAvatar.vue";
import { useAsyncKey } from "~/composables/use-utils";
import StatsCards from "~/components/global/StatsCards.vue";
import type { UserOut } from "~/lib/api/types/user";
import UserInviteDialog from "~/components/Domain/User/UserInviteDialog.vue";

definePageMeta({
  name: "UserProfile",
  middleware: ["auth"],
  scrollToTop: true,
});

const i18n = useI18n();
const auth = useMealieAuth();
const { $appInfo } = useNuxtApp();
const route = useRoute();
const groupSlug = computed(() => route.params.groupSlug || auth.user.value?.groupSlug || "");

useSeoMeta({
  title: i18n.t("settings.profile"),
});

const user = computed<UserOut | null>(() => {
  const authUser = auth.user.value;
  if (!authUser) return null;

  // Override canInvite if password login is disabled
  const canInvite = !$appInfo.allowPasswordLogin ? false : authUser.canInvite;

  return {
    ...authUser,
    canInvite,
  };
});

const inviteDialog = ref(false);
const api = useUserApi();

const { data: stats } = useAsyncData(useAsyncKey(), async () => {
  const { data } = await api.households.statistics();

  if (data) {
    return data;
  }
});

const filteredStats = computed(() => {
  const statsData = stats.value;
  if (!statsData) return {};
  if (!user.value?.canManage) {
    const { totalUsers, ...rest } = statsData;
    return rest;
  }
  return statsData;
});

const statsText: { [key: string]: string } = {
  totalRecipes: i18n.t("general.recipes"),
  totalUsers: i18n.t("user.users"),
  totalCategories: i18n.t("sidebar.categories"),
  totalTags: i18n.t("sidebar.tags"),
  totalTools: i18n.t("tool.tools"),
};

function getStatsTitle(key: string) {
  return statsText[key] ?? "unknown";
}

const { $globals } = useNuxtApp();

const iconText: { [key: string]: string } = {
  totalUsers: $globals.icons.user,
  totalCategories: $globals.icons.categories,
  totalTags: $globals.icons.tags,
  totalTools: $globals.icons.potSteam,
};

function getStatsIcon(key: string) {
  return iconText[key] ?? $globals.icons.primary;
}

const statsTo = computed<{ [key: string]: string }>(() => {
  return {
    totalRecipes: `/g/${groupSlug.value}/`,
    totalUsers: "/household/members",
    totalCategories: `/g/${groupSlug.value}/recipes/categories`,
    totalTags: `/g/${groupSlug.value}/recipes/ta
... [4674 more characters]
````
</details>

**26. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/<template>/,/<\/template>/p' pages/user/profile/edit.vue | grep -v "class=\|^\s*/\?>\s*$\|variant\|density"; sed -n '96,275p' pages/user/profile/index.vue | grep "advanced\|v-if\|to:"; cat middleware/advanced-only.ts
````
<details><summary>result, 1782 chars</summary>

````
<template>
    <BasePageTitle divider>
      <template #header>
          <UserAvatar
            :tooltip="false"
            size="96"
            :user-id="userCopy.id!"
          <AppButtonUpload
            file-name="profile"
            accept="image/*"
            :url="`/api/users/${userCopy.id}/image`"
            @uploaded="auth.getSession()"
        </div>
      </template>
              :link="{ text: $t('profile.manage-your-api-tokens'), to: `/user/profile/api-tokens` }"
          v-if="user.canManageHousehold"
            :link="{ text: $t('profile.household-settings'), to: `/household` }"
            :link="{ text: $t('profile.manage-cookbooks'), to: `/g/${groupSlug}/cookbooks` }"
          v-if="user.canManage"
            :link="{ text: $t('profile.manage-members'), to: `/household/members` }"
            v-if="user.canManageHousehold"
              :link="{ text: $t('profile.manage-webhooks'), to: `/household/webhooks` }"
            v-if="user.canManageHousehold"
              :link="{ text: $t('profile.manage-notifiers'), to: `/household/notifiers` }"
    <section v-if="user.canManage || user.canOrganize || user.advanced">
          v-if="user.canManage"
            :link="{ text: $t('profile.group-settings'), to: `/group` }"
          v-if="user.canOrganize"
            :link="{ text: $t('profile.manage-data'), to: `/group/data/foods` }"
              :link="{ text: $t('profile.manage-data-migrations'), to: `/group/migrations` }"
export default defineNuxtRouteMiddleware(() => {
  const { user } = useMealieAuth();
  // If the user is not allowed to access advanced features redirect to the home page
  if (!user.value?.advanced) {
    console.warn("User is not allowed to access advanced features");
    return navigateTo("/");
  }
});
````
</details>

**27. Bash** 
````
cd /work/mealie/frontend/app; ls pages/admin/manage/users pages/group/data; cat pages/admin/manage/users/index.vue | sed -n '/<template>/,$p' | grep -v "class=" ; sed -n '/<script/,$p' pages/admin/manage/users/\[id\].vue pages/admin/manage/users/create.vue
````
<details><summary>result, 12448 chars</summary>

````
pages/admin/manage/users:
[id].vue
create.vue
index.vue

pages/group/data:
categories.vue
foods.vue
index.vue
labels.vue
recipe-actions.vue
recipes.vue
tags.vue
tools.vue
units.vue
<template>
  <v-container fluid>
    <UserInviteDialog v-model="inviteDialog" />
    <BaseDialog
      v-model="state.deleteDialog"
      bottom-sheet
      :title="$t('general.confirm')"
      :icon="$globals.icons.alertCircle"
      color="error"
      can-confirm
      @confirm="deleteUser(state.deleteTargetId)"
    >
      <template #activator />

      <v-card-text>
        <v-alert
          v-if="isUserOwnAccount"
          type="warning"
          :text="$t('general.confirm-delete-own-admin-account')"
          variant="outlined"
        />
        {{ $t("general.confirm-delete-generic") }}
      </v-card-text>
    </BaseDialog>

    <BaseCardSectionTitle :title="$t('user.user-management')" />
    <section>
      <v-toolbar
        color="transparent"
        flat
      >
        <BaseButton
          to="/admin/manage/users/create"
        >
          {{ $t("general.create") }}
        </BaseButton>
        <BaseButton
          v-if="$appInfo.allowPasswordLogin"
          color="info"
          :icon="$globals.icons.link"
          @click="inviteDialog = true"
        >
          {{ $t("group.invite") }}
        </BaseButton>

        <BaseOverflowButton
          mode="event"
          variant="elevated"
          :items="ACTIONS_OPTIONS"
          @unlock-all-users="unlockAllUsers"
        />
      </v-toolbar>
      <v-data-table
        :headers="headers"
        :items="users || []"
        item-key="id"
        elevation="0"
        :items-per-page="-1"
        hide-default-footer
        disable-pagination
        :search="state.search"
        @click:row="($event, { item }) => handleRowClick(item)"
      >
        <template #[`item.admin`]="{ item }">
          <v-icon
            end
            :color="item.admin ? 'success' : undefined"
          >
            {{ item.admin ? $globals.icons.checkboxMarkedCircle : $globals.icons.windowClose }}
          </v-icon>
        </template>
        <template #[`item.actions`]="{ item }">
          <v-btn
            icon
            :disabled="+item.id == 1"
            color="error"
            variant="text"
            @click.stop="
              state.deleteDialog = true;
              state.deleteTargetId = item.id;
            "
          >
            <v-icon>
              {{ $globals.icons.delete }}
        
... [9948 more characters]
````
</details>

Accounts pages checked; now the last account files (administration) before moving on to cooking.


**28. Bash** 
````
cd /work/mealie/frontend/app; grep -n "rules\|validators\|passwordsMatch" pages/user/profile/edit.vue; grep -n "password\|min" -i composables/use-users/user-form.ts | head; sed -n '/<script/,$p' pages/household/members.vue | head -80; cat pages/admin/setup.vue | sed -n '/<script/,$p' | grep -n "private\|seed\|public\|admin\|setStep\|push\|catch\|alert"
````
<details><summary>result, 4539 chars</summary>

````
90:                      :rules="[validators.required, validators.email]"
125:                      :rules="[validators.minLength(1)]"
136:                      :rules="[validators.minLength(8)]"
145:                      :rules="[password.newOne === password.newTwo || $t('user.password-must-match')]"
160:                    :disabled="!passwordsMatch || password.current.length < 0"
230:import { validators } from "~/composables/use-validators";
270:const passwordsMatch = computed(() => password.newOne === password.newTwo && password.newOne.length > 0);
30:      label: i18n.t("user.password"),
31:      varName: "password",
33:      type: fieldTypes.PASSWORD,
34:      rules: [validators.required, validators.minLength(8)],
48:      label: i18n.t("user.administrator"),
49:      varName: "admin",
51:      tooltip: i18n.t("user.administrator-hint"),
<script setup lang="ts">
import { useUserApi } from "~/composables/api";
import type { UserOut } from "~/lib/api/types/user";
import UserAvatar from "~/components/Domain/User/UserAvatar.vue";

definePageMeta({
  middleware: ["auth"],
});

const api = useUserApi();
const i18n = useI18n();

useSeoMeta({
  title: i18n.t("profile.members"),
});

const members = ref<UserOut[] | null[]>([]);

const headers = [
  { title: "", value: "avatar", sortable: false, align: "center" },
  { title: i18n.t("user.username"), value: "username" },
  { title: i18n.t("user.full-name"), value: "fullName" },
  { title: i18n.t("user.admin"), value: "admin" },
  { title: i18n.t("group.manage"), value: "manage", sortable: false, align: "center" },
  { title: i18n.t("settings.organize"), value: "organize", sortable: false, align: "center" },
  { title: i18n.t("group.invite"), value: "invite", sortable: false, align: "center" },
  { title: i18n.t("group.manage-household"), value: "manageHousehold", sortable: false, align: "center" },
];

async function refreshMembers() {
  const { data } = await api.households.fetchMembers();
  if (data) {
    members.value = data.items;
  }
}

async function setPermissions(user: UserOut) {
  const payload = {
    userId: user.id,
    canInvite: user.canInvite,
    canManageHousehold: user.canManageHousehold,
    canManage: user.canManage,
    canOrganize: user.canOrganize,
  };

  await api.households.setMemberPermissions(payload);
}

onMounted(async () => {
  await refreshMembers();
});
</script>
5:import { alert } from "~/composables/use-toast";
16:  middleware: ["admin-only"],
24:const adminApi = useAdminApi(
... [2039 more characters]
````
</details>

**29. Bash** 
````
cd /work/mealie/docs/product/accounts/administration; cat general.md backups-and-maintenance.md scheduled-tasks.md ai-and-first-time-setup.md
````
<details><summary>result, 22074 chars</summary>

````
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administrators only noticed that they had no fresh backup when they needed it.

## Connection tests answer within 30 seconds

Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
A spinner that never stopped told nobody what was wrong.

## Admin pages turn others away

A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.

## Server messages appear as notices

When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
A notice that the page itself raises right afterwards takes its place.

## Deleting from a list asks first

Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.

## Admin tables show everything at once

The tables of users, groups, households and backups have no paging and no search field.
All rows are on one page, ordered by clicking column headings where a column allows it.

## Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
An administrator's requests there are not limited to their own group or household.
# Backups and maintenance

## New files for download are named by their time

The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age.
Nothing else about the installation is in the name.

## Only one job on the whole installation runs at a time

While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
People clicked again on a slow button and two jobs worked on the same files.

## Secret settings are shown only as set or not set

A 
... [19574 more characters]
````
</details>

**30. Bash** 
````
cd /work/mealie/mealie/services/scheduler; grep -v '^from\|^import' scheduler_service.py runner.py scheduler_registry.py tasks/delete_old_checked_shopping_list_items.py tasks/purge_group_exports.py tasks/purge_expired_share_tokens.py 2>/dev/null; ls
````
<details><summary>result, 20072 chars</summary>

````
scheduler_service.py:
scheduler_service.py:
scheduler_service.py:
scheduler_service.py:logger = root_logger.get_logger()
scheduler_service.py:
scheduler_service.py:CWD = Path(__file__).parent
scheduler_service.py:
scheduler_service.py:MINUTES_DAY = 1440
scheduler_service.py:MINUTES_5 = 5
scheduler_service.py:MINUTES_HOUR = 60
scheduler_service.py:
scheduler_service.py:
scheduler_service.py:class SchedulerService:
scheduler_service.py:    @staticmethod
scheduler_service.py:    async def start():
scheduler_service.py:        await run_minutely()
scheduler_service.py:        await run_hourly()
scheduler_service.py:
scheduler_service.py:        # Wait to trigger our daily run until our given "daily time", so having asyncio handle it.
scheduler_service.py:        asyncio.create_task(schedule_daily())
scheduler_service.py:
scheduler_service.py:
scheduler_service.py:async def schedule_daily():
scheduler_service.py:    now = datetime.now(UTC)
scheduler_service.py:    daily_schedule_time = get_app_settings().DAILY_SCHEDULE_TIME_UTC
scheduler_service.py:    logger.debug(f"Current time is {now} and DAILY_SCHEDULE_TIME (in UTC) is {daily_schedule_time}")
scheduler_service.py:
scheduler_service.py:    next_schedule = now.replace(
scheduler_service.py:        hour=daily_schedule_time.hour, minute=daily_schedule_time.minute, second=0, microsecond=0
scheduler_service.py:    )
scheduler_service.py:    delta = next_schedule - now
scheduler_service.py:    if delta < timedelta(0):
scheduler_service.py:        next_schedule = next_schedule + timedelta(days=1)
scheduler_service.py:        delta = next_schedule - now
scheduler_service.py:
scheduler_service.py:    hours_until, seconds_reminder = divmod(delta.total_seconds(), 3600)
scheduler_service.py:    minutes_until, seconds_reminder = divmod(seconds_reminder, 60)
scheduler_service.py:    seconds_until = round(seconds_reminder)
scheduler_service.py:    logger.debug("Time left: %02d:%02d:%02d", hours_until, minutes_until, seconds_until)
scheduler_service.py:
scheduler_service.py:    target_time = next_schedule.replace(microsecond=0, second=0)
scheduler_service.py:    logger.info("Daily tasks scheduled for %s", str(target_time))
scheduler_service.py:
scheduler_service.py:    wait_seconds = delta.total_seconds()
scheduler_service.py:    await asyncio.sleep(wait_seconds)
scheduler_service.py:    await run_daily()
scheduler_service.py:
scheduler_service.py:
scheduler_service.py:def _scheduled_task_wrapper(callable):
scheduler_servi
... [17572 more characters]
````
</details>

**31. Bash** 
````
cd /work/mealie/mealie; ls services/backups_v2; cat routes/admin/admin_backups.py routes/admin/admin_maintenance.py routes/admin/admin_about.py routes/admin/admin_email.py routes/admin/admin_debug.py | grep -v '^from\|^import'; cat services/backups_v2/backup_v2.py | grep -v '^from\|^import'
````
<details><summary>result, 17901 chars</summary>

````
__init__.py
alchemy_exporter.py
backup_file.py
backup_v2.py



logger = get_logger()
router = APIRouter(prefix="/backups")


@controller(router)
class AdminBackupController(BaseAdminController):
    def _backup_path(self, name: str) -> Path:
        backup_dir = get_app_dirs().BACKUP_DIR
        candidate = (backup_dir / name).resolve()
        if not candidate.is_relative_to(backup_dir.resolve()):
            raise HTTPException(status.HTTP_400_BAD_REQUEST)
        return candidate

    @router.get("", response_model=AllBackups)
    def get_all(self):
        app_dirs = get_app_dirs()
        imports = []
        for archive in app_dirs.BACKUP_DIR.glob("*.zip"):
            backup = BackupFile(
                name=archive.name, date=archive.stat().st_mtime, size=pretty_size(archive.stat().st_size)
            )
            imports.append(backup)

        templates = [template.name for template in app_dirs.TEMPLATE_DIR.glob("*.*")]
        imports.sort(key=operator.attrgetter("date"), reverse=True)

        return AllBackups(imports=imports, templates=templates)

    @router.post("", status_code=status.HTTP_201_CREATED, response_model=SuccessResponse)
    def create_one(self):
        from mealie.services.backups_v2.backup_v2 import BackupV2

        backup = BackupV2()

        try:
            backup.backup()
        except Exception as e:
            logger.exception(e)
            raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR) from e

        return SuccessResponse.respond("Backup created successfully")

    @router.get("/{file_name}", response_model=FileTokenResponse)
    def get_one(self, file_name: str):
        """Returns a token to download a file"""
        file = self._backup_path(file_name)

        if not file.exists():
            raise not_found()

        return FileTokenResponse.respond(create_file_token(file))

    @router.delete("/{file_name}", status_code=status.HTTP_200_OK, response_model=SuccessResponse)
    def delete_one(self, file_name: str):
        file = self._backup_path(file_name)

        if not file.is_file():
            raise HTTPException(status.HTTP_400_BAD_REQUEST)
        try:
            file.unlink()
        except Exception as e:
            raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR) from e

        return SuccessResponse.respond(f"{file_name} has been deleted.")

    @router.post("/upload", response_model=SuccessResponse)
    def upload_one(self, archive: UploadFile = File(...)):
      
... [15401 more characters]
````
</details>

**32. Bash** 
````
cd /work/mealie/mealie; cat services/backups_v2/alchemy_exporter.py | sed -n '/^class/,$p'; cat services/backups_v2/backup_file.py | sed -n '/^class/,$p'
````
<details><summary>result, 14596 chars</summary>

````
class ForeignKeyDisabler:
    def __init__(self, connection: Connection, dialect_name: str, *, logger: Logger | None = None):
        self.connection = connection
        self.is_postgres = dialect_name == "postgresql"
        self.logger = logger

        self._initial_fk_state: str | None = None

    def __enter__(self):
        if self.is_postgres:
            self._initial_fk_state = self.connection.execute(text("SHOW session_replication_role;")).scalar()
            self.connection.execute(text("SET session_replication_role = 'replica';"))
        else:
            self._initial_fk_state = self.connection.execute(text("PRAGMA foreign_keys;")).scalar()
            self.connection.execute(text("PRAGMA foreign_keys = OFF;"))

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self.is_postgres:
                initial_state = self._initial_fk_state or "origin"
                self.connection.execute(text(f"SET session_replication_role = '{initial_state}';"))
            else:
                initial_state = self._initial_fk_state or "ON"
                self.connection.execute(text(f"PRAGMA foreign_keys = {initial_state};"))
        except Exception:
            if self.logger:
                self.logger.exception("Error when re-enabling foreign keys")
            raise


class AlchemyExporter(BaseService):
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "tokens_valid_after",
    }
    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
    against forgetting to add one."""
    look_for_date = {"date_added", "date", "end_date"}
    look_for_time = {"scheduled_time"}

    class DateTimeParser(BaseModel):
        date: datetime.date | None = None
        dt: datetime.datetime | None = None
        time: datetime.time | None = None

    def __init__(self, connection_str: str) -> None:
        super().__init__()

        self.connection_str = connection_str
        self.engine = create_engine(connection_str)
        self.meta = MetaData()
        self.session_maker = sessionmaker(bind=self.engine)

    @staticmethod
    def is_uuid(value: Any) -> bool:
        t
... [12096 more characters]
````
</details>

**33. Bash** 
````
cd /work/mealie/mealie; grep -n "timeout\|starttls\|SMTP_SSL\|login" services/email/email_senders.py; cat services/email/email_service.py | grep -n "def send_test\|button_link\|locale" | head; cat core/release_checker.py; grep -n "def pretty_size" -A18 pkgs/stats/fs_stats.py; grep -rn "BackupSchemaMismatch" . 
````
<details><summary>result, 3312 chars</summary>

````
40:    def auth_login(self, challenge: Buffer | None = None) -> str:
41:        return _UTF8AuthResponse(super().auth_login(challenge))
57:class UTF8AuthSMTPSSL(smtplib.SMTP_SSL, UTF8AuthSMTP):
58:    """SMTP_SSL with the UTF-8 AUTH handling of `UTF8AuthSMTP`"""
105:            with UTF8AuthSMTPSSL(smtp.host, smtp.port, timeout=SMTP_TIMEOUT) as server:
107:                    server.login(smtp.username, smtp.password)
111:            with UTF8AuthSMTP(smtp.host, smtp.port, timeout=SMTP_TIMEOUT) as server:
113:                    server.starttls()
115:                    server.login(smtp.username, smtp.password)
7:from mealie.lang import get_locale_provider
23:    button_link: str
33:    def __init__(self, sender: ABCEmailSender | None = None, locale: str | None = None) -> None:
37:        self.translator: Translator = get_locale_provider(locale)
53:            button_link=reset_password_url,
64:            button_link=invitation_url,
69:    def send_test_email(self, address: str) -> bool:
75:            button_link=self.settings.BASE_URL,
import datetime
from functools import lru_cache

import requests

_LAST_RESET: datetime.datetime | None = None


@lru_cache(maxsize=1)
def get_latest_github_release() -> str:
    """
    Gets the latest release from GitHub.

    Returns:
        str: The latest release from GitHub.
    """

    url = "https://api.github.com/repos/mealie-recipes/mealie/releases/latest"

    # errors are returned rather than raised so lru_cache keeps them, otherwise an
    # unreachable GitHub would be retried (and waited on) on every request
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()["tag_name"]
    except requests.RequestException:
        return "error fetching version"
    except KeyError:
        return "error parsing response"
    except Exception:
        return "unknown error"


def get_latest_version() -> str:
    """
    Gets the latest release version.

    Returns:
        str: The latest release version.
    """
    MAX_DAYS_OLD = 1  # reset cache after 1 day

    global _LAST_RESET

    now = datetime.datetime.now(datetime.UTC)

    if not _LAST_RESET or now - _LAST_RESET > datetime.timedelta(days=MAX_DAYS_OLD):
        _LAST_RESET = now
        get_latest_github_release.cache_clear()

    return get_latest_github_release()
8:def pretty_size(size: int) -> str:
9-    """
10-    Pretty size takes in a integer value of a file size and returns the mo
... [812 more characters]
````
</details>

**34. Bash** 
````
cd /work/mealie/mealie; grep -rn "NaiveDateTime\b.*mapped_column\|mapped_column(.*DateTime" db/models | grep -v import; grep -rn "SMTP_TIMEOUT =" services; cat routes/utility_routes.py | sed -n '/^@/,$p'
````
<details><summary>result, 2107 chars</summary>

````
db/models/recipe/recipe_timeline.py:43:    timestamp: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, index=True)
db/models/recipe/shared.py:30:    expires_at: FilterableColumn[datetime] = mapped_column(NaiveDateTime, nullable=False)
db/models/recipe/recipe.py:149:    date_updated: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime)
db/models/recipe/recipe.py:186:    last_made: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime)
db/models/group/report.py:25:    timestamp: Mapped[datetime] = mapped_column(NaiveDateTime, nullable=False, default=get_utc_now)
db/models/group/report.py:42:    timestamp: Mapped[datetime] = mapped_column(NaiveDateTime, nullable=False, default=get_utc_now)
db/models/_model_base.py:20:    created_at: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, default=get_utc_now, index=True)
db/models/server/task.py:22:    completed_date: Mapped[datetime] = mapped_column(NaiveDateTime, nullable=True)
db/models/household/household_to_recipe.py:30:    last_made: Mapped[datetime | None] = mapped_column(NaiveDateTime)
db/models/users/users.py:75:    locked_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
db/models/users/users.py:76:    tokens_valid_after: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
services/email/email_senders.py:15:SMTP_TIMEOUT = 10
@router.get("/download")
async def download_file(file_path: Path = Depends(validate_file_token)):
    """Uses a file token obtained by an active user to retrieve a file from the operating
    system."""

    file_path = Path(file_path).resolve()

    dirs = get_app_dirs()
    allowed_dirs = [
        dirs.BACKUP_DIR,  # admin backups
        dirs.GROUPS_DIR,  # group exports
    ]

    if not any(file_path.is_relative_to(allowed_dir) for allowed_dir in allowed_dirs):
        raise HTTPException(status.HTTP_400_BAD_REQUEST)

    if not file_path.is_file():
        raise HTTPException(status.HTTP_400_BAD_REQUEST)

    return FileResponse(file_path, media_type="application/octet-stream", filename=file_path.name)
````
</details>

**35. Bash** 
````
cd /work/mealie/frontend/app; cat middleware/admin-only.ts; sed -n '/<script/,$p' pages/admin/backups.vue; ls pages/admin/maintenance pages/admin/debug; grep -rn "Server Messages\|data.message\|detail.message" plugins/*.ts composables/api/*.ts | head
````
<details><summary>result, 3032 chars</summary>

````
export default defineNuxtRouteMiddleware(() => {
  const { user } = useMealieAuth();
  // If the user is not an admin redirect to the home page
  if (!user.value?.admin) {
    return navigateTo("/");
  }
});
<script setup lang="ts">
import { useAdminApi } from "~/composables/api";
import type { AllBackups } from "~/lib/api/types/admin";
import { alert } from "~/composables/use-toast";

definePageMeta({
  layout: "admin",
});

const i18n = useI18n();

const adminApi = useAdminApi();
const selected = ref("");

const backups = ref<AllBackups>({
  imports: [],
  templates: [],
});

async function refreshBackups() {
  const { data } = await adminApi.backups.getAll();
  if (data) {
    backups.value = data;
  }
}

async function createBackup() {
  state.runningBackup = true;
  const { data } = await adminApi.backups.create();

  if (data?.error === false) {
    refreshBackups();
    alert.success(i18n.t("settings.backup.backup-created"));
  }
  else {
    alert.error(i18n.t("settings.backup.error-creating-backup-see-log-file"));
  }
  state.runningBackup = false;
}

async function restoreBackup(fileName: string) {
  state.runningRestore = true;
  const { error } = await adminApi.backups.restore(fileName);

  if (error) {
    console.log(error);
    state.importDialog = false;
    state.runningRestore = false;
    alert.error(i18n.t("settings.backup.restore-fail"));
  }
  else {
    alert.success(i18n.t("settings.backup.restore-success"));
    setTimeout(() => {
      window.location.reload();
    }, 500);
  }
}

const deleteTarget = ref("");

async function deleteBackup() {
  const { data } = await adminApi.backups.delete(deleteTarget.value);

  if (!data?.error) {
    alert.success(i18n.t("settings.backup.backup-deleted"));
    refreshBackups();
  }
}

const state = reactive({
  confirmImport: false,
  deleteDialog: false,
  createDialog: false,
  importDialog: false,
  runningBackup: false,
  runningRestore: false,
  search: "",
  headers: [
    { title: i18n.t("general.name"), value: "name" },
    { title: i18n.t("general.created"), value: "date" },
    { title: i18n.t("export.size"), value: "size" },
    { title: "", value: "actions", align: "right" },
  ],
});

function setSelected(data: { name: string; date: string }) {
  if (!data.name) {
    return;
  }
  selected.value = data.name;
}

const backupsFileNameDownload = (fileName: string) => `api/admin/backups/${fileName}`;

useSeoMeta({
  title: i18n.t("sidebar.backups"),
});

onMounted(refreshBackups);

u
... [532 more characters]
````
</details>

**36. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/<script/,$p' pages/admin/site-settings.vue
````
<details><summary>result, 11454 chars</summary>

````
<script setup lang="ts">
import { useAdminApi, useUserApi } from "~/composables/api";
import { validators } from "~/composables/use-validators";
import { useAsyncKey } from "~/composables/use-utils";
import StatsCards from "~/components/global/StatsCards.vue";
import type { AppStatistics, CheckAppConfig } from "~/lib/api/types/admin";
import AppLoader from "~/components/global/AppLoader.vue";

interface SimpleCheck {
  id: string;
  text: string;
  status: boolean | undefined;
  successText: string;
  errorText: string;
  color: string;
  icon: string;
}

interface CheckApp extends CheckAppConfig {
  isSiteSecure?: boolean;
}

definePageMeta({
  layout: "admin",
});

// For some reason the layout is not set automatically, so we set it here,
// even though it's defined above in the page meta.
onMounted(() => {
  setPageLayout("admin");
});

const { $globals } = useNuxtApp();
const i18n = useI18n();

const state = reactive({
  loading: false,
  address: "",
  success: false,
  error: "",
  tested: false,
});

// Set page title
useSeoMeta({
  title: i18n.t("settings.site-settings"),
});

const appConfig = ref<CheckApp>({
  emailReady: true,
  baseUrlSet: true,
  isSiteSecure: true,
  isUpToDate: false,
  ldapReady: false,
  ldapDisabled: false,
  oidcReady: false,
  oidcDisabled: false,
  reverseProxyAuthReady: false,
  reverseProxyAuthDisabled: false,
});
const adminStats = ref<AppStatistics>({
  totalRecipes: 0,
  totalUsers: 0,
  totalHouseholds: 0,
  totalGroups: 0,
  uncategorizedRecipes: 0,
  untaggedRecipes: 0,
});
function isLocalHostOrHttps() {
  return window.location.hostname === "localhost" || window.location.protocol === "https:";
}
const api = useUserApi();
const adminApi = useAdminApi();

const adminStatsText: { [key: string]: string } = {
  totalRecipes: i18n.t("general.recipes"),
  totalUsers: i18n.t("user.users"),
  totalHouseholds: i18n.t("household.households"),
  totalGroups: i18n.t("group.groups"),
  uncategorizedRecipes: i18n.t("settings.uncategorized-recipes"),
  untaggedRecipes: i18n.t("settings.untagged-recipes"),
};

function getAdminStatsTitle(key: string) {
  return adminStatsText[key] ?? key;
}

const adminStatsIcon: { [key: string]: string } = {
  totalRecipes: $globals.icons.primary,
  totalUsers: $globals.icons.user,
  totalHouseholds: $globals.icons.household,
  totalGroups: $globals.icons.group,
  uncategorizedRecipes: $globals.icons.categories,
  untaggedRecipes: $globals.icons.tags,
};

function getAdminStatsIcon(key: stri
... [8954 more characters]
````
</details>

**37. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/<script/,$p' pages/admin/maintenance/index.vue | grep -v "i18n\|^\s*}" | head -90; sed -n '/<template>/,/<\/template>/p' pages/admin/backups.vue | grep -n "accept\|upload\|disabled\|to=\|confirm\|migration"; grep -rn "admin/setup\|manage/users\|developer\|sidebar\.\(site\|users\|households\|groups\|backups\|maintenance\)" components/Layout/LayoutParts/*.vue layouts/admin.vue 2>/dev/null | head -20
````
<details><summary>result, 2734 chars</summary>

````
<script setup lang="ts">
import { useAdminApi } from "~/composables/api";
import type { MaintenanceStorageDetails, MaintenanceSummary } from "~/lib/api/types/admin";

definePageMeta({
  layout: "admin",

const state = reactive({
  storageDetails: false,
  storageDetailsLoading: false,
  fetchingInfo: false,
  actionLoading: false,

const adminApi = useAdminApi();

// Set page title
useSeoMeta({

// ==========================================================================
// General Info

const infoResults = ref<MaintenanceSummary>({
  cleanableDirs: 0,
  cleanableImages: 0,

async function getSummary() {
  state.fetchingInfo = true;
  const { data } = await adminApi.maintenance.getInfo();

  infoResults.value = data ?? {
    cleanableDirs: 0,
    cleanableImages: 0,

  state.fetchingInfo = false;

const info = computed(() => {
  return [
    {
      value: infoResults.value.dataDirSize,
    {
      value: infoResults.value.cleanableDirs,
    {
      value: infoResults.value.cleanableImages,
  ];

// ==========================================================================
// Storage Details

const storageTitles: { [key: string]: string } = {

function storageDetailsText(key: string) {

const storageDetails = ref<MaintenanceStorageDetails | null>(null);

async function openDetails() {
  state.storageDetailsLoading = true;
  state.storageDetails = true;

  const { data } = await adminApi.maintenance.getStorageDetails();

  if (data) {
    storageDetails.value = data;

  state.storageDetailsLoading = true;

// ==========================================================================
// Actions

async function handleCleanDirectories() {
  state.actionLoading = true;
  await adminApi.maintenance.cleanRecipeFolders();
  state.actionLoading = false;

async function handleCleanImages() {
  state.actionLoading = true;
  await adminApi.maintenance.cleanImages();
  state.actionLoading = false;

async function handleCleanTemp() {
  state.actionLoading = true;
  await adminApi.maintenance.cleanTemp();
  state.actionLoading = false;

const actions = [
  {
    handler: handleCleanDirectories,
  {
    handler: handleCleanTemp,
  {
    handler: handleCleanImages,
11:        can-confirm
12:        @confirm="deleteBackup()"
15:          {{ $t("general.confirm-delete-generic") }}
layouts/admin.vue:18:      :secondary-header="$t('sidebar.developer')"
layouts/admin.vue:19:      :secondary-links="developerLinks"
layouts/admin.vue:48:    title: i18n.t("sidebar.site-settings"),
... [234 more characters]
````
</details>

**38. Bash** 
````
cd /work/mealie/frontend/app; sed -n '40,115p' layouts/admin.vue; sed -n '1,/<script/p' pages/admin/backups.vue | grep -v "class=\|^\s*/\?>\s*$" 
````
<details><summary>result, 5601 chars</summary>

````
const { $globals } = useNuxtApp();

const { sidebar, toggleSidebar } = useSidebarState();

const topLinks: SidebarLinks = [
  {
    icon: $globals.icons.cog,
    to: "/admin/site-settings",
    title: i18n.t("sidebar.site-settings"),
    restricted: true,
  },

  // {
  //   icon: $globals.icons.chart,
  //   to: "/admin/analytics",
  //   title: "Analytics",
  //   restricted: true,
  // },
  {
    icon: $globals.icons.user,
    to: "/admin/manage/users",
    title: i18n.t("user.users"),
    restricted: true,
  },
  {
    icon: $globals.icons.household,
    to: "/admin/manage/households",
    title: i18n.t("household.households"),
    restricted: true,
  },
  {
    icon: $globals.icons.group,
    to: "/admin/manage/groups",
    title: i18n.t("group.groups"),
    restricted: true,
  },
  {
    icon: $globals.icons.database,
    to: "/admin/backups",
    title: i18n.t("sidebar.backups"),
    restricted: true,
  },
];

const developerLinks: SidebarLinks = [
  {
    icon: $globals.icons.wrench,
    to: "/admin/maintenance",
    title: i18n.t("sidebar.maintenance"),
    restricted: true,
  },
  {
    icon: $globals.icons.robot,
    title: i18n.t("recipe.debug"),
    restricted: true,
    children: [
      {
        icon: $globals.icons.autoFix,
        to: "/admin/debug/ai-providers",
        title: i18n.t("admin.ai-providers"),
        restricted: true,
      },
      {
        icon: $globals.icons.slotMachine,
        to: "/admin/debug/parser",
        title: i18n.t("sidebar.parser"),
        restricted: true,
      },
    ],
  },
];
</script>
<template>
  <v-container fluid>
    <section>
      <!-- Delete Dialog -->
      <BaseDialog
        v-model="state.deleteDialog"
        bottom-sheet
        :title="$t('settings.backup.delete-backup')"
        color="error"
        :icon="$globals.icons.alertCircle"
        can-confirm
        @confirm="deleteBackup()"
        <v-card-text>
          {{ $t("general.confirm-delete-generic") }}
        </v-card-text>
      </BaseDialog>

      <!-- Import Dialog -->
      <BaseDialog
        v-model="state.importDialog"
        bottom-sheet
        color="error"
        :title="$t('settings.backup.backup-restore')"
        :icon="$globals.icons.database"
        <v-divider />
        <v-card-text>
          <i18n-t keypath="settings.backup.back-restore-description">
            <template #cannot-be-undone>
              <b> {{ $t('settings.backup.cannot-be-undone') }} </b>
            </template>
          </i18n-t>


... [3101 more characters]
````
</details>

**39. Bash** 
````
cd /work/mealie/docs/product/accounts/administration; cat managing-users-and-households.md; cd /work/mealie/mealie; cat routes/admin/admin_management_groups.py routes/admin/admin_management_households.py services/household_services/household_service.py routes/admin/admin_management_ai_providers.py | grep -v '^from\|^import'
````
<details><summary>result, 26008 chars</summary>

````
# Managing users and households

## What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

## The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
An installation without one could only be repaired in the database.

## A missing entry is reported as a missing user

Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.

## Field errors do not stop saving

Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
What is accepted is decided by the server.

## Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group.
Group and household names are not empty.
A group or household that still has users cannot be deleted: the answer is 400.

### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
A username or e-mail already in use answers 409.

### Administrators cannot remove their own admin right

When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.

### A deleted user's recipes pass to another member of the g
... [23508 more characters]
````
</details>

**40. Bash** 
````
cd /work/mealie/mealie; grep -n "class HouseholdPreferences\(Create\|Base\|Update\)\b" -A18 schema/household/household_preferences.py; grep -n "class HouseholdCreate\|class HouseholdAdminUpdate\|class HouseholdBase" -A8 schema/household/household.py; grep -n "def create" -B2 -A22 repos/repository_household.py; grep -n "class PaginationQuery\|class RequestQuery" -A16 schema/response/pagination.py; grep -n "order_by is None\|not pagination.order_by\|created_at" repos/repository_generic.py
````
<details><summary>result, 5016 chars</summary>

````
11:class HouseholdPreferencesUpdate(MealieModel):
12-    private_household: bool = True
13-    show_announcements: bool = True
14-
15-    lock_recipe_edits_from_other_households: bool = True
16-    first_day_of_week: int = 0
17-
18-    # Recipe Defaults
19-    recipe_public: bool = True
20-    recipe_show_nutrition: bool = False
21-    recipe_show_assets: bool = False
22-    recipe_landscape_view: bool = False
23-    recipe_disable_comments: bool = False
24-
25-
26:class HouseholdPreferencesCreate(HouseholdPreferencesUpdate): ...
27-
28-
29-class HouseholdPreferencesSave(HouseholdPreferencesUpdate):
30-    household_id: UUID4
31-
32-
33-class HouseholdPreferencesOut(HouseholdPreferencesCreate, MealieOutModel):
34-    id: UUID4
35-    model_config = ConfigDict(from_attributes=True)
36-
37-    @classmethod
38-    def loader_options(cls) -> list[LoaderOption]:
39-        return [
40-            joinedload(HouseholdPreferencesModel.household).load_only(Household.group_id),
41-        ]
45:class HouseholdCreate(MealieModel):
46-    group_id: UUID4 | None = None
47-    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
48-    model_config = ConfigDict(from_attributes=True)
49-
50-
51-class HouseholdSave(HouseholdCreate):
52-    group_id: UUID4
53-
--
60:class HouseholdAdminUpdate(HouseholdSave):
61-    id: UUID4
62-    preferences: HouseholdPreferencesUpdate | None = None
63-
64-
65-class HouseholdSummary(HouseholdUpdate, MealieOutModel):
66-    preferences: HouseholdPreferencesOut | None = None
67-    model_config = ConfigDict(from_attributes=True)
68-
26-
27-class RepositoryHousehold(GroupRepositoryGeneric[HouseholdOut, Household]):
28:    def create(self, data: HouseholdCreate | dict) -> HouseholdOut:  # type: ignore[override]
29-        if isinstance(data, HouseholdCreate):
30-            data = data.model_dump()
31-
32-        if not data.get("group_id"):
33-            data["group_id"] = self.group_id
34-        max_attempts = 10
35-        original_name = cast(str, data["name"])
36-
37-        attempts = 0
38-        while True:
39-            try:
40-                data["slug"] = slugify(data["name"])
41-                return super().create(data)
42-            except IntegrityError:
43-                self.session.rollback()
44-                attempts += 1
45-                if attempts >= max_attempts:
46-                    raise
47-
48-                data["name"] = f"{original_name} ({attempts})"
49-
50:    def create_ma
... [2516 more characters]
````
</details>

**41. Bash** 
````
cd /work/mealie/frontend/app; cat composables/use-users/user-form.ts | sed -n '20,110p'; grep -n "disabled\|webhooks\|Webhooks\|households.length\|users.length\|sortBy\|sort" pages/admin/manage/groups/index.vue pages/admin/manage/households/index.vue; ls pages/admin/manage/groups pages/admin/manage/households; grep -n "newHousehold\|createDialog\|reload\|webhook\|defaultProvider\|enrich" pages/admin/manage/groups/\[id\].vue | head -30
````
<details><summary>result, 3170 chars</summary>

````
      rules: [validators.required],
    },
    {
      label: i18n.t("user.email"),
      varName: "email",
      type: fieldTypes.TEXT,
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.password"),
      varName: "password",
      disableUpdate: true,
      type: fieldTypes.PASSWORD,
      rules: [validators.required, validators.minLength(8)],
    },
    {
      cols: 6,
      label: i18n.t("user.authentication-method"),
      varName: "authMethod",
      type: fieldTypes.SELECT,
      hint: i18n.t("user.authentication-method-hint"),
      disableCreate: true,
      options: [{ text: "Mealie" }, { text: "LDAP" }, { text: "OIDC" }],
    },
    {
      section: i18n.t("user.permissions"),
      cols: 6,
      label: i18n.t("user.administrator"),
      varName: "admin",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.administrator-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.user-can-invite-other-to-group"),
      varName: "canInvite",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.user-can-invite-other-to-group-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.user-can-manage-group"),
      varName: "canManage",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.user-can-manage-group-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.user-can-organize-group-data"),
      varName: "canOrganize",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.user-can-organize-group-data-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.user-can-manage-household"),
      varName: "canManageHousehold",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.user-can-manage-household-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.enable-advanced-features"),
      varName: "advanced",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.enable-advanced-features-hint"),
      rules: [validators.required],
    },
  ];

  return {
    userForm,
  };
};
pages/admin/manage/groups/index.vue:68:            :disabled="!(item && (item.households!.length > 0 || item.users!.length > 0))"
pages/admin/manage/groups/index.vue:73:                  :disabled="item && (item.households!.length > 0 || item.users!.length > 0)"
pages/admin/manage/groups/index.v
... [670 more characters]
````
</details>

**42. Bash** 
````
cd /work/mealie/mealie; sed -n 345,375p repos/repository_generic.py; grep -n "Webhooks\|disabled" ../frontend/app/pages/admin/manage/users/\[id\].vue | head; grep -n "password\|authMethod" ../frontend/app/composables/use-users/user-form.ts | head -4
````
<details><summary>result, 1608 chars</summary>

````
        # Copy this, because calling methods (e.g. tests) might rely on it not getting mutated
        pagination_result = pagination.model_copy()
        q = self._query(override_schema=eff_schema, with_options=False)

        fltr = self._filter_builder()
        q = q.filter_by(**fltr)
        if extra_filter is not None:
            q = q.filter(extra_filter)
        if search:
            q = self.add_search_to_query(q, eff_schema, search)

        if not pagination_result.order_by and not search:
            # default ordering if not searching
            pagination_result.order_by = "created_at"

        q, count, total_pages = self.add_pagination_to_query(q, pagination_result)

        # Apply options late, so they do not get used for counting
        q = q.options(*eff_schema.loader_options())
        try:
            data = self.session.execute(q).unique().scalars().all()
        except Exception as e:
            self._log_exception(e)
            self.session.rollback()
            raise e
        return PaginationBase(
            page=pagination_result.page,
            per_page=pagination_result.per_page,
            total=count,
            total_pages=total_pages,
            items=[eff_schema.model_validate(s) for s in data],
35:            <!-- This is disabled since we can't properly handle changing the user's group in most scenarios -->
42:                  disabled
122:              :disabled-fields="disabledFields"
171:const disabledFields = computed(() => {
30:      label: i18n.t("user.password"),
31:      varName: "password",
39:      varName: "authMethod",
````
</details>

**43. Bash** 
````
cd /work/mealie/mealie; sed -n '/^class/,$p' schema/group/ai_providers.py | head -90; grep -n "20000\|20_000\|MAX_\|def save_prompt_override\|def delete_prompt_override\|def get_prompts" -A14 services/openai/openai.py | head -80; ls schema/group/ ; grep -n "base_url" -B3 -A10 repos/repository_ai_providers.py 2>/dev/null | head -50
````
<details><summary>result, 5738 chars</summary>

````
class AIProviderCreate(MealieModel):
    name: str
    base_url: str | None = None
    api_key: str = Field("", exclude=True)
    model: str
    timeout: int = 300

    request_headers: dict[str, str] = {}
    request_params: dict[str, str] = {}

    @field_validator("name", "api_key", "model")
    def validate_not_empty(cls, val: str, info: ValidationInfo) -> str:
        if not val:
            raise ValueError(f"{info.field_name} cannot be empty")

        return val

    @field_validator("base_url", mode="before")
    def validate_as_none(val: Any | None) -> Any | None:
        return val or None

    @field_validator("timeout")
    def validate_non_negative_number(cls, val: int, info: ValidationInfo) -> int:
        if val < 0:
            raise ValueError(f"{info.field_name} cannot be less than zero")

        return val


class AIProviderUpdate(AIProviderCreate): ...


class AIProviderOut(AIProviderCreate, MealieOutModel):
    id: UUID4

    model_config = ConfigDict(from_attributes=True)

    @field_validator("request_headers", "request_params", mode="before")
    def wrap_headers_and_params(cls, v):
        if isinstance(v, dict):
            return v

        return {x.key_name: x.value for x in v} if v else {}

    @field_serializer("request_headers", "request_params", when_used="json")
    def redact_values(self, v: dict[str, str]) -> dict[str, str]:
        # Headers and params routinely carry credentials (e.g. Authorization), so like api_key they are write-only.
        return dict.fromkeys(v, REDACTED_VALUE)

    def resolve_update(self, data: AIProviderCreate) -> dict[str, Any]:
        """
        Fill omitted or redacted secrets in an edit from the stored values.

        Only while the base URL is unchanged, so a secret never goes to a host it was not saved for.
        """
        destination_changed = data.base_url != self.base_url

        if destination_changed and not data.api_key:
            raise ValueError("A new API key is required when the base URL changes")

        resolved = data.model_dump()
        resolved["api_key"] = data.api_key or self.api_key

        for field in ("request_headers", "request_params"):
            stored: dict[str, str] = getattr(self, field)
            submitted: dict[str, str] = resolved[field]
            for key, value in submitted.items():
                if value != REDACTED_VALUE:
                    continue

                if destination_changed or key not in stored:
                    r
... [3238 more characters]
````
</details>

**44. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/<script/,$p' pages/admin/setup.vue | sed -n 75,320p | grep -v "i18n\|^\s*[})\],]*$"; grep -rn "258\|minLength(8)\|maxLength" composables/use-users/user-registration-form.ts
````
<details><summary>result, 5462 chars</summary>

````
  USER_INFO = 2,
  PAGE_2 = 3,
  AI_PROVIDERS = 4,
  CONFIRM = 5,
  END = 6,
}

function getStepperColor(currentPage: Pages, page: Pages) {
  if (currentPage == page) {
    return "info";
  }
  if (currentPage > page) {
    return "success";
  }
  return "";
}

// ================================================================
// Forms
const { accountDetails, credentials } = useUserRegistrationForm();
const { commonSettingsForm } = useCommonSettingsForm();
const commonSettings = ref({
  makeGroupRecipesPublic: false,
  useSeedData: true,
});

const confirmationData = computed(() => {
  return [
    {
      display: true,
      value: accountDetails.email.value,
    {
      display: true,
      value: accountDetails.username.value,
    {
      display: true,
      value: accountDetails.fullName.value,
    {
      display: true,
    {
      display: true,
    {
      display: true,
  ];
});

// ================================================================
// Page Navigation
const currentPage = ref(Pages.LANDING);

// ================================================================
// Page Submission

async function updateUser() {
  // Note: auth.user is now a ref
  const { response } = await userApi.users.updateOne(auth.user.value!.id, {
    ...auth.user.value,
    email: accountDetails.email.value,
    username: accountDetails.username.value,
    fullName: accountDetails.fullName.value,
    advanced: accountDetails.advancedOptions.value,
  });

  if (!response || response.status !== 200) {
  }
  else {
    auth.getSession();
  }
}

async function updatePassword() {
  // Read before updateUser can change it: the account is still identified by its current email at
  // the point we have to sign back in.
  const currentEmail = auth.user.value!.email;
  const newPassword = credentials.password1.value;

  const { response } = await userApi.users.changePassword({
    currentPassword: "MyPassword",
    newPassword,
  });

  if (!response || response.status !== 200) {
    return;
  }

  // Changing the password invalidates this session, and setup has several authenticated steps left,
  // so sign straight back in rather than letting the rest of the wizard 401.
  const formData = new FormData();
  formData.append("username", currentEmail);
  formData.append("password", newPassword);
  formData.append("remember_me", "true");

  try {
    await auth.signIn(formData);
  }
  catch {
  }
}

async function submitRegistration() {
  // we update the password first, then
... [2962 more characters]
````
</details>

**45. Bash** 
````
cd /work/mealie/frontend/app; cat composables/use-users/user-registration-form.ts | sed -n 1,140p | grep -n "rules\|password\|min\|max\|length\|advanced\|validUsername\|validEmail"; grep -rn "258" composables components/Domain/User pages/admin/setup.vue | head; grep -rn "20000\|20_000" ../../mealie/schema | head
````
<details><summary>result, 1060 chars</summary>

````
9:const password1 = ref("");
10:const password2 = ref("");
11:const advancedOptions = ref(false);
18:  password1.value = "";
19:  password2.value = "";
20:  advancedOptions.value = false;
41:  const { validate: validateUsername, valid: validUsername } = useAsyncValidator(
48:  const { validate: validateEmail, valid: validEmail } = useAsyncValidator(
58:    advancedOptions,
60:      if (!validUsername.value || !validEmail.value) {
64:      if (!validUsername.value || !validEmail.value) {
74:      accountDetails.advancedOptions.value = false;
79:  const passwordMatch = () => password1.value === password2.value || i18n.t("user.password-must-match");
81:    password1,
82:    password2,
83:    passwordMatch,
85:      credentials.password1.value = "";
86:      credentials.password2.value = "";
96:    advancedOptions,
components/Domain/User/UserRegistrationForm.vue:52:          :rules="[validators.required, validators.minLength(8), validators.maxLength(258)]"
../../mealie/schema/group/ai_providers.py:135:    content: str = Field(..., max_length=20000)
````
</details>

Accounts area done. Moving to the cooking area, which is most of the record, starting with its general rules and recipes.


**46. Bash** 
````
cd /work/mealie/docs/product/cooking; cat general.md
````
<details><summary>result, 17538 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

## A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

## Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

## A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

## Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

## Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

## Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

## Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

## A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

## A planned meal keeps its amount
... [15038 more characters]
````
</details>

**47. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes; cat general.md recipe-basics/general.md recipe-basics/writing-and-deleting.md
````
<details><summary>result, 19381 chars</summary>

````
# Rules for everything about recipes

## Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Holds in: [The recipe page](recipe-basics/recipe-page.md), [Comments](comments-ratings-sharing/comments.md).

## An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Holds in: [Writing and deleting recipes](recipe-basics/writing-and-deleting.md), [Importing web pages](importing/web-pages-and-pasted-input.md), [Migrations and bulk imports](importing/migrations-bulk-and-zip.md).

## What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Holds in: [Recipe search and suggestions](recipe-basics/search-and-suggestions.md), [Query filters](cookbooks-organizers/query-filters.md).

## A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Holds in: [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).

## A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Holds in: [Share links](comments-ratings-sharing/share-links.md), [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).

## Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their m
... [16881 more characters]
````
</details>

**48. Bash** 
````
cd /work/mealie/mealie; cat services/recipe/recipe_service.py | sed -n 40,420p
````
<details><summary>result, 15410 chars</summary>

````
from mealie.services.household_services.household_service import HouseholdService
from mealie.services.parser_services._base import DataMatcher
from mealie.services.recipe.mealie_export import InvalidMealieExportError
from mealie.services.recipe.recipe_data_service import RecipeDataService

from .template_service import TemplateService

MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""

MAX_RECIPE_ZIP_ENTRIES = 100

RECIPE_CREATED_EVENT_SUBJECT = "recipe.recipe-created"


class RecipeServiceBase(BaseService):
    def __init__(self, repos: AllRepositories, user: PrivateUser, household: HouseholdOut, translator: Translator):
        self.repos = repos
        self.user = user
        self.household = household

        if repos.group_id != user.group_id != household.group_id:
            raise Exception("group ids do not match")
        if repos.household_id != user.household_id != household.id:
            raise Exception("household ids do not match")

        self._data_matcher: DataMatcher | None = None
        self.group_recipes = get_repositories(repos.session, group_id=repos.group_id, household_id=None).recipes
        """Recipes repo without a Household filter"""

        self.translator = translator
        self.t = translator.t

        super().__init__()


class RecipeService(RecipeServiceBase):
    def _get_recipe(self, data: str | UUID, key: str | None = None) -> RecipeOut:
        recipe = self.group_recipes.get_one(data, key)
        if recipe is None:
            raise exceptions.NoEntryFound("Recipe not found.")
        return recipe

    def can_delete(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
        model = self.group_recipes.model
        owned_count = self.group_recipes.session.scalar(
            sa.select(sa.func.count())
            .select_from(model)
            .where(
                model.slug.in_(recipe_slugs),
                model.group_id == self.user.group_id,
                model.user_id == self.user.id,
            )
        )
        return owned_count == len(recipe_slugs)

    def can_update(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        sql = dedent(
            """
            SELECT
                CASE
                    WHEN COUNT(*) = SU
... [12910 more characters]
````
</details>

**49. Bash** 
````
cd /work/mealie/mealie; sed -n 420,720p services/recipe/recipe_service.py; cat routes/recipe/recipe_crud_routes.py | sed -n '/def get_all/,$p'
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (31.4KB). Full output saved to: /root/.claude/projects/-work-mealie/79846530-f48c-42e2-a590-903e4ca28e41/tool-results/bqiodcb7g.txt

Preview (start and end):
        data["household_id"] = str(self.user.household_id)

        # make sure categories and tags and food/unit are valid
        if key == "recipe_category":
            return self._transform_category_or_tag(data, self.repos.categories)
        elif key == "tags":
            return self._transform_category_or_tag(data, self.repos.tags)
        elif key == "food":
            return self._transform_food(data)
        elif key == "unit":
            return self._transform_unit(data)
[… 29.4KB omitted …]
    async def create_recipe_asset_from_url(self, slug: str, url: ScrapeRecipe):
        """Download an image from a URL and store it as a recipe asset."""
        recipe = self.service.get_one(slug)
        self._require_can_update(recipe.slug)
        data_service = RecipeDataService(recipe.id)

        try:
            downloaded = await data_service.fetch_image(url.url, max_bytes=ASSET_MAX_DOWNLOAD_BYTES)
        except NotAnImageError as e:
            raise HTTPException(
                status_code=400,
                detail=ErrorResponse.respond("Url is not an image"),
            ) from e
        except InvalidDomainError as e:
            raise HTTPException(
                status_code=400,
                detail=ErrorResponse.respond("Url is not from an allowed domain"),
            ) from e
        except safehttp.ResponseTooLargeError as e:
            raise HTTPException(
                status_code=400,
                detail=ErrorResponse.respond(f"Image is larger than {ASSET_MAX_DOWNLOAD_BYTES // (1024 * 1024)}MB"),
            ) from e

        if downloaded is None:
            raise HTTPException(
                status_code=400,
                detail=ErrorResponse.respond("Image could not be downloaded"),
            )

        content, extension = downloaded
        return self._save_recipe_asset(
            slug, asset_name_from_url(url.url), "mdi-file-image", extension, lambda buffer: buffer.write(content)
        )
</persisted-output>
````
</details>

**50. Bash** 
````
cd /work/mealie/mealie; sed -n 440,620p services/recipe/recipe_service.py
````
<details><summary>result, 8151 chars</summary>

````
    def _replace_taken_id(self, recipe: dict[str, Any]) -> dict[str, Any]:
        """Drop the exported id when this instance already has a recipe using it.

        An export carries the id of the recipe it came from, which collides as soon as the file is
        imported back into the instance that produced it. Recipe ids are unique across every group,
        so the lookup deliberately runs without the group and household filters, and matches on
        `id` because the recipe repository is keyed by slug.
        """
        recipe_id = self._parse_uuid(recipe.get("id"))
        if not recipe_id:
            return recipe

        all_recipes = get_repositories(self.repos.session, group_id=None, household_id=None).recipes
        if all_recipes.get_one(recipe_id, key="id"):
            recipe["id"] = str(uuid4())

        return recipe

    @staticmethod
    def _parse_uuid(value: Any) -> UUID | None:
        if not value:
            return None
        try:
            return UUID(str(value))
        except ValueError:
            return None

    def clean_recipe_dict(self, recipe: dict[str, Any]) -> dict[str, Any]:
        # The checks below only recognise snake_case keys. camelCase input would skip them, and its
        # `groupId` would win over the group stamped on each object, so normalise the keys first.
        recipe = RecipeDraft.model_validate(recipe).model_dump(mode="json")
        return self._process_recipe_data("recipe", self._replace_taken_id(recipe))

    def _apply_household_visibility(self, recipe: RecipeDraft) -> None:
        """Make an imported recipe follow the household's `recipe_public` preference.

        An export carries the visibility of the household it came from, which must not make a
        recipe public in a household that keeps its recipes private. The other settings are kept
        as exported.
        """
        if self.household.preferences is None:
            return
        if recipe.settings is None:
            recipe.settings = RecipeSettings()
        recipe.settings.public = self.household.preferences.recipe_public

    def create_from_mealie_export(
        self, recipe: dict[str, Any], include_tags: bool, include_categories: bool
    ) -> RecipeOut:
        """Create a recipe from a pasted recipe dump produced by Mealie (see `parse_mealie_export`).

        A paste carries no files, so its image key and asset entries would point at nothing, and
        comments belong to the recipe they were written on
... [5651 more characters]
````
</details>

**51. Bash** 
````
cd /work/mealie/mealie; sed -n 620,900p services/recipe/recipe_service.py
````
<details><summary>result, 11020 chars</summary>

````
                # Recursively check - path is modified in place and cleaned up via backtracking
                if self.has_recursive_recipe_link(sub_recipe, path):
                    return True
        finally:
            # Backtrack: remove this recipe from the path when done exploring this branch
            path.discard(recipe_id)

        return False

    def _pre_update_check(self, slug_or_id: str | UUID, new_data: RecipeDraft) -> RecipeOut:
        """
        gets the recipe from the database and performs a check to see if the user can update the recipe.
        If the user can't update the recipe, an exception is raised.

        Checks:
            - That the recipe exists
            - That the user can update the recipe (recipe is not locked or the user is the owner)
            - _if_ the user is locking the recipe, that they can lock the recipe (user is the owner)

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
            new_data.user_id if
... [8520 more characters]
````
</details>

**52. Bash** 
````
cd /work/mealie/mealie; cat routes/recipe/bulk_actions.py | grep -v '^from\|^import'; cat services/recipe/recipe_bulk_service.py | sed -n '/^class/,$p'; sed -n '/def test_parse_recipe_url/,/def get_one/p' routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 28725 chars</summary>

````
    AssignCategories,
    AssignSettings,
    AssignTags,
    DeleteRecipes,
    ExportRecipes,
)

router = APIRouter(prefix="/bulk-actions")


@contextmanager
def _missing_recipes_as_404() -> Iterator[None]:
    try:
        yield
    except NoEntryFound as e:
        raise not_found(str(e)) from e


@controller(router)
class RecipeBulkActionsController(BaseUserController):
    @cached_property
    def service(self) -> RecipeBulkActionsService:
        return RecipeBulkActionsService(self.repos, self.user, self.group)

    @cached_property
    def recipe_service(self) -> RecipeService:
        return RecipeService(self.repos, self.user, self.household, self.translator)

    def _require_can_update(self, slugs: list[str]) -> None:
        if slugs and not self.recipe_service.can_update(slugs):
            raise forbidden("You do not have permission to edit all of these recipes.")

    # TODO Should these actions return some success response?
    @router.post("/tag")
    def bulk_tag_recipes(self, tag_data: AssignTags):
        self._require_can_update(tag_data.recipes)
        with _missing_recipes_as_404():
            self.service.assign_tags(tag_data.recipes, tag_data.tags)

    @router.post("/settings")
    def bulk_settings_recipes(self, settings_data: AssignSettings):
        self._require_can_update(settings_data.recipes)
        with _missing_recipes_as_404():
            self.service.set_settings(settings_data.recipes, settings_data.settings)

    @router.post("/categorize")
    def bulk_categorize_recipes(self, assign_cats: AssignCategories):
        self._require_can_update(assign_cats.recipes)
        with _missing_recipes_as_404():
            self.service.assign_categories(assign_cats.recipes, assign_cats.categories)

    @router.post("/delete")
    def bulk_delete_recipes(self, delete_recipes: DeleteRecipes):
        # TODO: this route should be migrated to the standard recipe controller
        try:
            self.recipe_service.delete_many(delete_recipes.recipes)
        except PermissionDenied as e:
            self.logger.error("Permission Denied on recipe controller action")
            raise forbidden("Permission Denied") from e

    @router.post("/export", status_code=202)
    def bulk_export_recipes(self, export_recipes: ExportRecipes):
        with get_temporary_zip_path() as temp_path:
            self.service.export_recipes(temp_path, export_recipes.recipes)

    @router.get("/export/{export_id}/download")
    def get_exported_d
... [26225 more characters]
````
</details>

**53. Bash** 
````
cd /work/mealie/mealie; sed -n '/def get_one/,$p' routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 15042 chars</summary>

````
    def get_one(self, slug: str = Path(..., description="A recipe's slug or id")):
        """Takes in a recipe's slug or id and returns all data for a recipe"""
        try:
            recipe = self.service.get_one(slug)
        except Exception as e:
            self.handle_exceptions(e)
            return None

        return recipe

    @router.post("", status_code=201, response_model=str)
    def create_one(self, data: RecipeCreate) -> str | None:
        """Takes in a JSON string and loads data into the database as a new entry"""
        try:
            new_recipe = self.service.create_one(data)
        except Exception as e:
            self.handle_exceptions(e)
            return None

        if new_recipe:
            self.publish_event(
                event_type=EventTypes.recipe_created,
                document_data=EventRecipeData(operation=EventOperation.create, recipe_slug=new_recipe.slug),
                group_id=new_recipe.group_id,
                household_id=new_recipe.household_id,
                message=self.t(
                    "notifications.generic-created-with-url",
                    name=new_recipe.name,
                    url=urls.recipe_url(self.group.slug, new_recipe.slug, self.settings.BASE_URL),
                ),
            )

        return new_recipe.slug

    @router.post("/{slug}/duplicate", status_code=201, response_model=RecipeOut)
    def duplicate_one(self, slug: str, req: RecipeDuplicate) -> RecipeOut:
        """Duplicates a recipe with a new custom name if given"""
        try:
            new_recipe = self.service.duplicate_one(slug, req)
        except Exception as e:
            self.handle_exceptions(e)

        if new_recipe:
            self.publish_event(
                event_type=EventTypes.recipe_created,
                document_data=EventRecipeData(operation=EventOperation.create, recipe_slug=new_recipe.slug),
                group_id=new_recipe.group_id,
                household_id=new_recipe.household_id,
                message=self.t(
                    "notifications.generic-duplicated",
                    name=new_recipe.name,
                ),
            )

        return new_recipe

    @router.put("/{slug}", response_model=RecipeOut)
    def update_one(self, slug: str, data: RecipeDraft):
        """Updates a recipe by existing slug and data."""
        try:
            recipe = self.service.update_one(slug, data)
        except Exception as e:
            self.handle_excepti
... [12542 more characters]
````
</details>

**54. Bash** 
````
cd /work/mealie/mealie; cat schema/recipe/recipe.py | sed -n '/^class RecipeDraft\|^class Recipe\b\|^class Recipe(/,$p' | head -150; grep -n "durationSeconds\|duration_seconds\|2147483647" -B2 -A6 schema/recipe/recipe_step.py schema/recipe/recipe.py | head -50; grep -rn "def round_half\|to_nearest_half\|0\.5\|\* 2) / 2" services/recipe services/scraper schema/recipe | head
````
<details><summary>result, 7295 chars</summary>

````
class RecipeDraft(MealieModel):
    """
    A recipe that is not saved yet, or a client's edit of a saved one.

    Scrapers, importers and migrations build drafts, and the recipe write routes accept them as request
    bodies. Every field is optional: RecipeService sets the owner when it saves a new draft, and the
    repository keeps the stored id and owner when a draft updates a saved recipe. Read a saved recipe
    back as `Recipe`, which guarantees those fields.

    A draft can carry an id before it is saved, so that files such as a scraped image can be written to
    the recipe's directory first.
    """

    id: UUID4 | None = None
    user_id: UUID4 | None = None
    household_id: UUID4 | None = None
    group_id: UUID4 | None = None

    name: str | None = None
    slug: Annotated[str, Field(validate_default=True)] = ""
    image: Any | None = None
    recipe_servings: float = 0
    recipe_yield_quantity: float = 0
    recipe_yield: str | None = None

    total_time: str | None = None
    prep_time: str | None = None
    perform_time: str | None = None
    total_time_seconds: DurationSeconds | None = None
    prep_time_seconds: DurationSeconds | None = None
    perform_time_seconds: DurationSeconds | None = None

    description: str | None = ""
    recipe_category: Annotated[list[CategoryDraft], Field(validate_default=True)] = []
    tags: Annotated[list[TagDraft], Field(validate_default=True)] = []
    tools: list[ToolDraft] = []
    rating: float | None = None
    org_url: str | None = Field(None, alias="orgURL")

    date_added: datetime.date | None = None
    date_updated: datetime.datetime | None = None
    created_at: datetime.datetime | None = None
    updated_at: datetime.datetime | None = UpdatedAtField(None)

    recipe_ingredient: Annotated[list[RecipeIngredient], Field(validate_default=True)] = []
    recipe_instructions: list[RecipeStep] = []
    nutrition: Nutrition | None = None
    settings: RecipeSettings | None = None
    assets: list[RecipeAsset] = []
    notes: list[RecipeNote] = []
    extras: dict = {}
    comments: list[RecipeCommentOut] = []

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="before")
    @classmethod
    def accept_legacy_cook_time(cls, data: Any) -> Any:
        """Reads `cookTime` from older clients and exports as `performTime`, which replaced it."""
        if not isinstance(data, dict):
            return data

        cook_time = data.get("cookTime") or data.get("cook_ti
... [4795 more characters]
````
</details>

**55. Bash** 
````
cd /work/mealie/mealie; grep -n "class RecipeSettings" -A14 schema/recipe/recipe_settings.py; grep -n "def delete_many\|def create\b\|def create(\|def update\b\|def update(\|def _delete_recipe" -A30 repos/repository_recipes.py | sed -n 1,90p; grep -rn "def round_servings\|round_to\|\* 2) / 2\|round(.*\* 2)\|HALF" --include=*.py . | head; grep -n "DurationSeconds =" -A3 schema/recipe/recipe.py schema/_mealie/*.py
````
<details><summary>result, 4384 chars</summary>

````
6:class RecipeSettings(MealieModel):
7-    public: bool = False
8-    show_nutrition: bool = False
9-    show_assets: bool = False
10-    landscape_view: bool = False
11-    disable_comments: bool = True
12-    locked: bool = False
13-    model_config = ConfigDict(from_attributes=True)
122:    def create(self, document: RecipeDraft) -> RecipeOut:  # type: ignore[override]
123-        if not document.name:
124-            raise ValueError("A recipe needs a name before it is saved")
125-
126-        max_retries = 10
127-        original_name = document.name
128-        name_suffix = 0
129-
130-        for i in range(1, max_retries + 1):
131-            try:
132-                return super().create(document)
133-            except IntegrityError:
134-                self.session.rollback()
135-                if i >= max_retries:
136-                    raise
137-
138-                # Existing names must not consume retries reserved for failed writes.
139-                # Slugs are unique across the group, including other households.
140-                while True:
141-                    name_suffix += 1
142-                    suffix = f"-{name_suffix}"
143-                    base_slug = create_recipe_slug(original_name, max_length=250 - len(suffix)).rstrip("-")
144-                    document.name = f"{original_name} ({name_suffix})"
145-                    document.slug = f"{base_slug}{suffix}"
146-                    exists = self.session.scalar(
147-                        sa.select(
148-                            sa.exists().where(
149-                                self.model.group_id == document.group_id,
150-                                self.model.slug == document.slug,
151-                            )
152-                        )
--
159:    def _delete_recipe(self, recipe: RecipeModel) -> RecipeOut:
160-        recipe_as_model = self.schema.model_validate(recipe)
161-
162-        # first remove UserToRecipe entries so we don't run into stale data errors
163-        try:
164-            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
165-            self.session.execute(user_to_recipe_delete_query)
166-            self.session.commit()
167-        except Exception:
168-            self.session.rollback()
169-            raise
170-
171-        # remove the recipe
172-        try:
173-            self.session.delete(recipe)
174-            self.session.commit()
175-        except Exception:

... [1884 more characters]
````
</details>

**56. Bash** 
````
cd /work/mealie/mealie; grep -rn "servings" services/parser_services services/scraper/cleaner.py services/recipe services/openai 2>/dev/null | grep -v "^services/recipe/recipe_pdf" | head -20; grep -n "def rating\|rating" db/models/recipe/recipe.py services/household_services/*.py db/models/users/user_to_recipe.py | head -20; grep -rn "def _resolve\|slugify(name)\|func.lower" db/models/_model_utils/ db/models/recipe/*.py | head
````
<details><summary>result, 2829 chars</summary>

````
services/scraper/cleaner.py:478:def _get_servings_options() -> set[str]:
services/scraper/cleaner.py:481:        "recipe.servings-text.makes",
services/scraper/cleaner.py:482:        "recipe.servings-text.serves",
services/scraper/cleaner.py:483:        "recipe.servings-text.serving",
services/scraper/cleaner.py:484:        "recipe.servings-text.servings",
services/scraper/cleaner.py:485:        "recipe.servings-text.yield",
services/scraper/cleaner.py:486:        "recipe.servings-text.yields",
services/scraper/cleaner.py:495:    for option in _get_servings_options():
services/scraper/cleaner.py:506:        - `"4 servings"` - returns the string unmodified
services/scraper/cleaner.py:507:        - `["4 servings", "4 Pies"]` - returns the last value
services/scraper/cleaner.py:510:        float: The servings, if it can be parsed else 0
services/scraper/cleaner.py:514:    servings_qty: float = 0
services/scraper/cleaner.py:519:        return servings_qty, yld_qty, yld_str
services/scraper/cleaner.py:532:            servings_qty = qty
services/scraper/cleaner.py:537:    return servings_qty, yld_qty, yld_str
services/recipe/import_workflow/steps/translate_recipe.py:171:        cleaned.recipe_servings = recipe.recipe_servings
services/openai/testing/recipe.json:4:  "servings": 2,
services/openai/prompts/system/compile-source.txt:8:- Yield or servings
db/models/recipe/recipe.py:63:    rating: FilterableColumn[float | None] = mapped_column(sa.Float, index=True, nullable=True)
db/models/recipe/recipe.py:294:def calculate_rating(mapper, connection, target: RecipeModel):
db/models/recipe/recipe.py:296:    if not (session and session.is_modified(target, "rating")):
db/models/recipe/recipe.py:299:    history = get_history(target, "rating")
db/models/recipe/recipe.py:305:    target.rating = (
db/models/recipe/recipe.py:306:        session.query(sa.func.avg(UserToRecipe.rating))
db/models/recipe/recipe.py:307:        .filter(UserToRecipe.recipe_id == target.id, UserToRecipe.rating is not None, UserToRecipe.rating > 0)
db/models/users/user_to_recipe.py:19:    __table_args__ = (UniqueConstraint("user_id", "recipe_id", name="user_id_recipe_id_rating_key"),)
db/models/users/user_to_recipe.py:28:    rating = Column(Float, index=True, nullable=True)
db/models/users/user_to_recipe.py:36:def update_recipe_rating(session: Session, target: UserToRecipe):
db/models/users/user_to_recipe.py:43:    recipe.rating = -1  # this will trigger the recipe to re-calculate the rating
db/models
... [329 more characters]
````
</details>

**57. Bash** 
````
cd /work/mealie/mealie; cat db/models/recipe/settings.py | sed -n '/^class/,$p'; grep -n "settings" db/models/recipe/recipe.py; grep -n "RecipeSettings" schema/recipe/recipe.py schema/recipe/__init__.py | head; grep -rn "RecipeSettings()" --include=*.py . 
````
<details><summary>result, 2307 chars</summary>

````
class RecipeSettings(SqlAlchemyBase):
    __tablename__ = "recipe_settings"
    id: FilterableColumn[int] = mapped_column(sa.Integer, primary_key=True)
    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("recipes.id"), index=True)
    public: FilterableColumn[bool | None] = mapped_column(sa.Boolean)
    show_nutrition: FilterableColumn[bool | None] = mapped_column(sa.Boolean)
    show_assets: FilterableColumn[bool | None] = mapped_column(sa.Boolean)
    landscape_view: FilterableColumn[bool | None] = mapped_column(sa.Boolean)
    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
    locked: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)

    # Deprecated
    disable_amount: Mapped[bool | None] = mapped_column(sa.Boolean, default=True)

    def __init__(
        self,
        public=True,
        show_nutrition=True,
        show_assets=True,
        landscape_view=True,
        disable_amount=True,
        disable_comments=False,
        locked=False,
    ) -> None:
        self.locked = locked
        self.public = public
        self.show_nutrition = show_nutrition
        self.show_assets = show_assets
        self.landscape_view = landscape_view
        self.disable_amount = disable_amount
        self.disable_comments = disable_comments
29:from .settings import RecipeSettings
139:    settings: Mapped[list[RecipeSettings]] = orm.relationship(
178:            "settings",
207:        settings: dict | None = None,
225:        self.settings = RecipeSettings(**(settings or {}))
schema/recipe/recipe.py:35:from .recipe_settings import RecipeSettings
schema/recipe/recipe.py:134:    settings: RecipeSettings | None = None
schema/recipe/recipe.py:314:    settings: RecipeSettings = Field(default_factory=RecipeSettings)
schema/recipe/recipe.py:371:        return v if v is not None else RecipeSettings()
schema/recipe/__init__.py:86:from .recipe_settings import RecipeSettings
schema/recipe/__init__.py:122:    "RecipeSettings",
./schema/recipe/recipe.py:371:        return v if v is not None else RecipeSettings()
./services/recipe/recipe_service.py:222:                data.settings = RecipeSettings()
./services/recipe/recipe_service.py:484:            recipe.settings = RecipeSettings()
````
</details>

**58. Bash** 
````
cd /work/mealie; grep -rn "0\.5\b" mealie --include=*.py | grep -iv "version\|timeout\|sleep\|ratio\|score\|threshold" | head; grep -rn "servings.*round\|round.*servings\|Math.round(.*\* 2)\|\* 2) / 2" -i mealie frontend/app --include=*.ts --include=*.vue --include=*.py | head; sed -n 505,540p mealie/services/scraper/cleaner.py; grep -n "if target\|calculate_rating\|avg\|> 0" -B2 -A8 mealie/db/models/recipe/recipe.py | sed -n 1,30p
````
<details><summary>result, 2101 chars</summary>

````
mealie/services/recipe/recipe_pdf_service.py:206:        pdf.set_font(SANS, size=10.5)
mealie/services/recipe/recipe_pdf_service.py:247:        pdf.multi_cell(0, 10.5, recipe.name, align=Align.L, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
mealie/services/scraper/cleaner.py:36:""" A quantity in grams, e.g. `0.5 g`, `10g` or `2 grams`, but not `500 mg` """
mealie/pkgs/safehttp/fetch.py:50:_BACKOFF_JITTER = 0.5
    Supported Structures:
        - `"4 servings"` - returns the string unmodified
        - `["4 servings", "4 Pies"]` - returns the last value

    Returns:
        float: The servings, if it can be parsed else 0
        float: The yield quantity, if it can be parsed else 0
        str: The yield amount, if it can be parsed else an empty string
    """
    servings_qty: float = 0
    yld_qty: float = 0
    yld_str = ""

    if not yields:
        return servings_qty, yld_qty, yld_str

    if not isinstance(yields, list):
        yields = [yields]

    for yld in yields:
        if not yld:
            continue
        if not isinstance(yld, str):
            yld = str(yld)

        qty, txt = extract_quantity_from_string(yld)
        if qty and _is_serving_string(yld):
            servings_qty = qty
        else:
            yld_qty = qty
            yld_str = txt

    return servings_qty, yld_qty, yld_str


def clean_duration(time_entry: typing.Any) -> int | None:
292-
293-@event.listens_for(RecipeModel, "before_update")
294:def calculate_rating(mapper, connection, target: RecipeModel):
295-    session = object_session(target)
296-    if not (session and session.is_modified(target, "rating")):
297-        return
298-
299-    history = get_history(target, "rating")
300-    old_value = history.deleted[0] if history.deleted else None
301-    new_value = history.added[0] if history.added else None
302-    if old_value == new_value:
--
304-
305-    target.rating = (
306:        session.query(sa.func.avg(UserToRecipe.rating))
307:        .filter(UserToRecipe.recipe_id == target.id, UserToRecipe.rating is not None, UserToRecipe.rating > 0)
308-        .scalar()
309-    )
````
</details>

**59. Bash** 
````
cd /work/mealie; grep -rn "recipeServings\|recipe_servings" mealie/services mealie/routes frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v "lib/api/types\|\.test\." | head -30; ls frontend/app/composables/recipes frontend/app/composables/recipe-page
````
<details><summary>result, 4122 chars</summary>

````
mealie/services/household_services/mealplan_ical_service.py:216:                "servings": _format_number((recipe.recipe_servings or 1) * entry.recipe_scale),
mealie/services/recipe/recipe_pdf_service.py:286:        if recipe.recipe_servings:
mealie/services/recipe/recipe_pdf_service.py:287:            items.append((self.t("recipe.servings-text.servings"), f"{recipe.recipe_servings:g}"))
mealie/services/recipe/import_workflow/steps/translate_recipe.py:171:        cleaned.recipe_servings = recipe.recipe_servings
mealie/services/scraper/cleaner.py:88:    recipe_data["recipeServings"], recipe_data["recipeYieldQuantity"], recipe_data["recipeYield"] = clean_yield(
frontend/app/composables/recipes/use-scaled-amount.ts:35: * Returns the scale needed for a recipe with `recipeServings` servings to yield `newYield`,
frontend/app/composables/recipes/use-scaled-amount.ts:38:export function calculateScaleFromYield(newYield: number, recipeServings: number): number | null {
frontend/app/composables/recipes/use-scaled-amount.ts:43:  if (recipeServings <= 0) {
frontend/app/composables/recipes/use-scaled-amount.ts:47:  return newYield / recipeServings;
frontend/app/composables/use-mealplan-scale.ts:20:  const recipeServings = computed(() => {
frontend/app/composables/use-mealplan-scale.ts:22:    return recipe?.recipeServings || recipe?.recipeYieldQuantity || 1;
frontend/app/composables/use-mealplan-scale.ts:66:    recipeServings,
frontend/app/composables/use-group-recipe-actions.ts:97:    const recipeServings = (recipe.recipeServings || 1) * recipeScale;
frontend/app/composables/use-group-recipe-actions.ts:104:      .replace("${servings}", recipeServings.toString())
frontend/app/tests/factories.ts:25:    recipeServings: 0,
frontend/app/pages/group/data/recipes.vue:294:  recipeServings: false,
frontend/app/pages/group/data/recipes.vue:306:  recipeServings: i18n.t("recipe.recipe-servings"),
frontend/app/components/Domain/Recipe/RecipePrintView.vue:266:  const { scaledAmountDisplay } = useScaledAmount(props.recipe.recipeServings, props.scale);
frontend/app/components/Domain/Recipe/RecipeDataTable.vue:80:  recipeServings: boolean;
frontend/app/components/Domain/Recipe/RecipeDataTable.vue:101:    recipeServings: true,
frontend/app/components/Domain/Recipe/RecipeDataTable.vue:142:  if (props.showHeaders.recipeServings) {
frontend/app/components/Domain/Recipe/RecipeDataTable.vue:143:    hdrs.push({ title: i18n.t("recipe.servings"), value: "recipeServings", sortable: true });
fron
... [1622 more characters]
````
</details>

Recipes: found a few mismatches in bulk-change/settings defaults; now checking how servings are computed for the "halves" rule.


**60. Bash** 
````
cd /work/mealie; grep -n "def _format_number" -A10 mealie/services/household_services/mealplan_ical_service.py; cat frontend/app/composables/recipes/use-scaled-amount.ts; sed -n 90,110p frontend/app/composables/use-group-recipe-actions.ts
````
<details><summary>result, 2438 chars</summary>

````
91:def _format_number(value: float) -> str:
92-    return f"{value:g}"
93-
94-
95-def _fold(line: str) -> str:
96-    """Folds a content line to at most 75 octets per line (RFC 5545 section 3.1), without splitting characters"""
97-    parts: list[str] = []
98-    current = ""
99-    current_len = 0
100-    for char in line:
101-        char_len = len(char.encode("utf-8"))
import { useFraction } from "~/composables/recipes";

function formatQuantity(val: number): string {
  if (Number.isInteger(val)) {
    return val.toString();
  }

  const { frac } = useFraction();

  let valString = "";
  const fraction = frac(val, 10, true);

  if (fraction[0] !== undefined && fraction[0] > 0) {
    valString += fraction[0];
  }

  if (fraction[1] > 0) {
    valString += `<sup>${fraction[1]}</sup><span>&frasl;</span><sub>${fraction[2]}</sub>`;
  }

  return valString.trim();
}

export function useScaledAmount(amount: number, scale = 1) {
  const scaledAmount = Number(((amount || 0) * scale).toFixed(3));
  const scaledAmountDisplay = scaledAmount ? formatQuantity(scaledAmount) : "";

  return {
    scaledAmount,
    scaledAmountDisplay,
  };
}

/**
 * Returns the scale needed for a recipe with `recipeServings` servings to yield `newYield`,
 * or `null` if `newYield` isn't a usable yield and the current scale should be kept.
 */
export function calculateScaleFromYield(newYield: number, recipeServings: number): number | null {
  if (isNaN(newYield) || newYield <= 0) {
    return null;
  }

  if (recipeServings <= 0) {
    return 1;
  }

  return newYield / recipeServings;
}
      url = url.replaceAll(field, shareLink);
    }

    return url;
  }

  function parseRecipeActionUrl(url: string, recipe: RecipeOut, recipeScale: number): string {
    const recipeServings = (recipe.recipeServings || 1) * recipeScale;
    const recipeYieldQuantity = (recipe.recipeYieldQuantity || 1) * recipeScale;

    return url
      .replace("${url}", window.location.href)
      .replace("${id}", recipe.id)
      .replace("${slug}", recipe.slug)
      .replace("${servings}", recipeServings.toString())
      .replace("${yieldQuantity}", recipeYieldQuantity.toString())
      .replace("${yieldText}", recipe.recipeYield || "");
  };

  // eslint-disable-next-line @typescript-eslint/no-invalid-void-type
  async function execute(action: GroupRecipeActionOut, recipe: RecipeOut, recipeScale: number): Promise<void | RequestResponse<unknown>> {
````
</details>

**61. Bash** 
````
cd /work/mealie/mealie; grep -rn "round(" --include=*.py services repos routes schema db/models | grep -v "pretty_size\|fs_stats" | head -30; grep -rn "recipe_scale" --include=*.py services repos routes | head -30
````
<details><summary>result, 3638 chars</summary>

````
services/recipe/recipe_pdf_service.py:39:IMAGE_PX = (1080, round(1080 / IMAGE_ASPECT))
services/scraper/cleaner.py:577:    return round(seconds) or None
services/scraper/cleaner.py:669:            n_txt = str(round(n, max_decimal_places))
services/scheduler/scheduler_service.py:45:    seconds_until = round(seconds_reminder)
schema/recipe/recipe_ingredient.py:361:            qty = round(self.quantity or 0, INGREDIENT_QTY_PRECISION)
schema/recipe/recipe_ingredient.py:489:            return round(value, INGREDIENT_QTY_PRECISION)
schema/recipe/recipe_ingredient.py:507:            return round(value, INGREDIENT_QTY_PRECISION)
services/household_services/shopping_lists.py:152:            if base_ref.recipe_scale is None:
services/household_services/shopping_lists.py:153:                base_ref.recipe_scale = 1
services/household_services/shopping_lists.py:155:            if to_ref.recipe_scale is None:
services/household_services/shopping_lists.py:156:                to_ref.recipe_scale = 1
services/household_services/shopping_lists.py:158:            base_ref.recipe_scale += to_ref.recipe_scale
services/household_services/shopping_lists.py:203:        recipe_scales: dict[UUID4, float] = {}
services/household_services/shopping_lists.py:212:                recipe_scale = 1 if ref.recipe_scale is None else ref.recipe_scale
services/household_services/shopping_lists.py:213:                if recipe_scale > 0:
services/household_services/shopping_lists.py:214:                    recipe_scales[ref.recipe_id] = max(recipe_scales.get(ref.recipe_id, 0), recipe_scale)
services/household_services/shopping_lists.py:218:            set(recipe_scales) - set(list_refs_by_recipe_id),
services/household_services/shopping_lists.py:223:        for recipe_id, recipe_scale in recipe_scales.items():
services/household_services/shopping_lists.py:228:                        {"shopping_list_id": shopping_list_id, "recipe_id": recipe_id, "recipe_quantity": recipe_scale}
services/household_services/shopping_lists.py:231:            elif list_ref.recipe_quantity < recipe_scale:
services/household_services/shopping_lists.py:232:                list_ref.recipe_quantity = recipe_scale
services/household_services/shopping_lists.py:526:                        recipe_scale=scale,
services/household_services/shopping_lists.py:645:                if ref.recipe_scale is None:
services/household_services/shopping_lists.py:646:                    ref.recipe_scale = 1
services/household_services/sho
... [1138 more characters]
````
</details>

**62. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes/recipe-basics; cat recipe-page.md search-and-suggestions.md
````
<details><summary>result, 16091 chars</summary>

````
# Viewing, editing and cooking from a recipe

## Visitors get a read-only view

Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
On the recipe page their menu offers only printing and print preferences.

## Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
Nothing of it is saved to the recipe.

## Unsaved edits are not dropped silently

Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
While the editor is open, the browser also warns before reloading or closing the tab.

## Quantities stay as written until the reader opts in

Unit conversion is off by default and nothing is inferred from the reader's language.

Why: Guessing wrong would silently rewrite every quantity on the page.

## The recipe page

The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

### Edit is offered to those who may change the recipe

The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
While that household's preferences are not loaded, other households' members see no button.

### The address can open a mode or a scale

Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
Leaving the mode removes its parameter.

### A recipe a visitor cannot load leads to the group page

When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.

### Empty and switched-off parts are not shown

When reading, categories, tags, tools and notes appear only if the recipe has some.
Nutrition and files appear only if the recipe's settings show them.

### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them.
A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

### Writing and removing comments on the page

Members get a comment field whose Submit button is disabled while it holds only
... [13591 more characters]
````
</details>

**63. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes/recipe-basics; cat pictures-files-exports.md; cd /work/mealie/mealie; cat services/recipe/recipe_data_service.py | sed -n 1,140p | grep -v "^from\|^import"; grep -rn "ASSET_ALLOWED_EXTENSIONS\|ASSET_MAX_DOWNLOAD\|IMAGE_EXTENSIONS" -A6 routes/recipe/_base.py pkgs/img services/recipe/recipe_data_service.py routes/recipe/recipe_crud_routes.py | grep "=\|'\|\"" | head -20
````
<details><summary>result, 12758 chars</summary>

````
# Pictures, files and exports

## An export says what it left out

A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
People deleted originals trusting an export that was silently incomplete.

## Images, assets and exports

The picture and attached files of a recipe, and ways to take recipes out of Mealie.

### Setting and removing the picture

A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed.
Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404.
An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.

### Attaching files to a recipe

A file is attached to a recipe by upload, or an image of at most 5 MiB by URL.
Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.

### Exporting one recipe

A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read.
Another group's recipe answers 404 too.
A share link gives it as a zip holding its JSON and original image.

### Exporting several recipes

Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
Exports expire after a day and can all be purged.

## Picture and asset calls

The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.

### Permission is checked before anything is fetched or written

A picture or asset request from somebody who may not change the recipe is refused before any address is fetched or any file is written.

Why: A download or file write cannot be undone by the later check of the recipe update.

### A bad upload does not destroy the picture

A new picture replaces the old files only after all its sizes could be made from it.

Why: Writing straight to the live files would destroy the existing picture when processing fails.

### A recipe claims a picture only when one was saved

If fetching a picture from an address fails, the answer is 400 and the recipe's image value stays as it was.
A successful cha
... [10258 more characters]
````
</details>

**64. Bash** 
````
cd /work/mealie/mealie; grep -n "def find_suggested_recipes" -A140 repos/repository_recipes.py; grep -n "max_missing\|limit\|include_\|class RecipeSuggestionQuery" -A0 schema/recipe/recipe_suggestion.py; cat schema/recipe/recipe_suggestion.py | sed -n '/class/,$p'; grep -n "def add_search_to_query\|def filter_search_query\|def _search\|class SearchFilter" -A3 repos/repository_recipes.py schema/response/query_search.py 2>/dev/null | head; ls schema/response
````
<details><summary>result, 1414 chars</summary>

````
9:class RecipeSuggestionQuery(RequestQuery):
10:    limit: int = 10
--
12:    max_missing_foods: int = 5
13:    max_missing_tools: int = 5
--
15:    include_foods_on_hand: bool = True
16:    include_tools_on_hand: bool = True
17:    include_substitutions: bool = True
class RecipeSuggestionQuery(RequestQuery):
    limit: int = 10

    max_missing_foods: int = 5
    max_missing_tools: int = 5

    include_foods_on_hand: bool = True
    include_tools_on_hand: bool = True
    include_substitutions: bool = True


class RecipeSuggestionSubstitutedFood(MealieModel):
    """A food the recipe calls for that the user doesn't have, and the one covering it."""

    food: IngredientFoodOut
    substitute_food: IngredientFoodSummary


class RecipeSuggestionResponseItem(MealieModel):
    recipe: RecipeSummary
    missing_foods: list[IngredientFoodOut]
    substituted_foods: list[RecipeSuggestionSubstitutedFood]
    missing_tools: list[ToolOut]


class RecipeSuggestionResponse(MealieModel):
    items: list[RecipeSuggestionResponseItem]
schema/response/query_search.py:11:class SearchFilter:
schema/response/query_search.py-12-    """
schema/response/query_search.py-13-    0. fuzzy search (postgres only) and tokenized search are performed separately
schema/response/query_search.py-14-    1. take search string and do a little pre-normalization
__init__.py
pagination.py
query_search.py
responses.py
validation.py
````
</details>

**65. Bash** 
````
cd /work/mealie/mealie; sed -n '/class SearchFilter/,$p' schema/response/query_search.py; grep -n "def filter_search_query\|def add_search\|def _searchable\|255\|ilike\|rank\|order_by" schema/recipe/recipe.py | head -30; grep -n "def page_all" -A75 repos/repository_recipes.py | grep -n "random\|rating\|order\|household\|require\|substitut\|cookbook\|food"; grep -n "def find_suggested_recipes" repos/repository_recipes.py
````
<details><summary>result, 4344 chars</summary>

````
class SearchFilter:
    """
    0. fuzzy search (postgres only) and tokenized search are performed separately
    1. take search string and do a little pre-normalization
    2. look for internal quoted strings and keep them together as "literal" parts of the search
    3. remove special characters from each non-literal search string
    """

    punctuation = NORMALIZE_PUNCTUATION
    quoted_regex = re.compile(r"""(["'])(?:(?=(\\?))\2.)*?\1""")
    remove_quotes_regex = re.compile(r"""['"](.*)['"]""")

    @classmethod
    def _normalize_search(cls, search: str, normalize_characters: bool) -> str:
        search = search.translate(str.maketrans(cls.punctuation, " " * len(cls.punctuation)))

        if normalize_characters:
            search = unidecode(search).lower().strip()
        else:
            search = search.strip()

        return search

    @classmethod
    def _build_search_list(cls, search: str) -> list[str]:
        if cls.quoted_regex.search(search):
            # all quoted strings
            quoted_search_list = [match.group() for match in cls.quoted_regex.finditer(search)]

            # remove outer quotes
            quoted_search_list = [cls.remove_quotes_regex.sub("\\1", x) for x in quoted_search_list]

            # punctuation->spaces for splitting, but only on unquoted strings
            search = cls.quoted_regex.sub("", search)  # remove all quoted strings, leaving just non-quoted
            search = search.translate(str.maketrans(cls.punctuation, " " * len(cls.punctuation)))

            # all unquoted strings
            unquoted_search_list = search.split()
            search_list = quoted_search_list + unquoted_search_list
        else:
            search_list = search.translate(str.maketrans(cls.punctuation, " " * len(cls.punctuation))).split()

        # remove padding whitespace inside quotes
        return [x.strip() for x in search_list]

    def __init__(self, session: Session, search: str, normalize_characters: bool = False) -> None:
        if session.get_bind().name != "postgresql" or self.quoted_regex.search(search.strip()):
            self.search_type = SearchType.tokenized
        else:
            self.search_type = SearchType.fuzzy

        self.session = session
        self.search = self._normalize_search(search, normalize_characters)
        self.search_list = self._build_search_list(self.search)

    def filter_query_by_search(self, query: Select, schema: type[MealieModel], model: type[SqlAlchemyBase]) 
... [1844 more characters]
````
</details>

**66. Bash** 
````
cd /work/mealie/mealie; sed -n 395,475p schema/recipe/recipe.py; sed -n 399,440p repos/repository_recipes.py
````
<details><summary>result, 5766 chars</summary>

````
            joinedload(RecipeModel.settings),
            # for whatever reason, joinedload can mess up the order here, so use selectinload just this once
            selectinload(RecipeModel.notes),
        ]

    @classmethod
    def filter_search_query(
        cls, db_model, query: Select, session: Session, search_type: SearchType, search: str, search_list: list[str]
    ) -> Select:
        """
        1. token search looks for any individual exact hit in name, description, and ingredients
        2. fuzzy search looks for trigram hits in name, description, and ingredients
        3. Sort order is determined by closeness to the recipe name
        Should search also look at tags?
        """

        if search_type is SearchType.fuzzy:
            # The threshold is a connection setting, so set it explicitly for each match rather than
            # inheriting whatever an earlier query on this connection left behind.
            session.execute(
                text(f"set pg_trgm.word_similarity_threshold = {cls._fuzzy_ingredient_similarity_threshold};")
            )
            ingredient_recipe_ids = (
                session.execute(
                    select(RecipeIngredientModel.recipe_id)
                    .filter(
                        or_(
                            RecipeIngredientModel.note_normalized.op("%>")(search),
                            RecipeIngredientModel.original_text_normalized.op("%>")(search),
                        )
                    )
                    .distinct()
                )
                .scalars()
                .all()
            )

            session.execute(text(f"set pg_trgm.word_similarity_threshold = {cls._fuzzy_similarity_threshold};"))
            # Match each column on its own and UNION the recipe ids: an OR across these columns and
            # the ingredient matches can't use the GIN trigram indexes, so every search computed word
            # similarity against every recipe's name and description.
            matching_ids = union(
                select(RecipeModel.id).filter(RecipeModel.name_normalized.op("%>")(search)),
                select(RecipeModel.id).filter(RecipeModel.description_normalized.op("%>")(search)),
                select(RecipeModel.id).filter(RecipeModel.id.in_(ingredient_recipe_ids)),
            )
            return query.filter(RecipeModel.id.in_(matching_ids)).order_by(
                # trigram ordering could be too slow on million record db, but is fine wit
... [3266 more characters]
````
</details>

**67. Bash** 
````
cd /work/mealie/mealie; sed -n '/def find_suggested_recipes/,$p' repos/repository_recipes.py | head -230; grep -rn "search_query\.\|require_all" schema/recipe/recipe.py routes/recipe/_base.py | head
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**68. Bash** 
````
cd /work/mealie/mealie; grep -rn "class RecipeSearchQuery" -A10 schema; grep -n "name_normalized\|description_normalized\|\[:255\]\|255" db/models/recipe/recipe.py | head; grep -n "find_suggested_recipes" repos/*.py; grep -n "def find_suggested\|def _build_recipe_filter\|def _uuids_for\|substitut\|max_missing\|order_by\|limit\|require\|on_hand\|missing_tools\|missing_foods\|chosen\|if not foods" repos/repository_recipes.py | head -80
````
<details><summary>result, 2837 chars</summary>

````
schema/response/pagination.py:22:class RecipeSearchQuery(MealieModel):
schema/response/pagination.py-23-    cookbook: UUID4 | str | None = None
schema/response/pagination.py-24-    require_all_categories: bool = False
schema/response/pagination.py-25-    require_all_tags: bool = False
schema/response/pagination.py-26-    require_all_tools: bool = False
schema/response/pagination.py-27-    require_all_foods: bool = False
schema/response/pagination.py-28-    search: str | None = None
schema/response/pagination.py-29-    _search_seed: str | None = None
schema/response/pagination.py-30-
schema/response/pagination.py-31-
schema/response/pagination.py-32-class RequestQuery(MealieModel):
168:    name_normalized: FilterableColumn[str] = mapped_column(sa.String, nullable=False, index=True)
169:    description_normalized: FilterableColumn[str | None] = mapped_column(sa.String, index=True)
234:            self.name_normalized = self.normalize(name)
237:            self.description_normalized = self.normalize(description)
242:                "ix_recipes_name_normalized",
243:                "name_normalized",
247:                "ix_recipes_description_normalized",
248:                "description_normalized",
257:                        "ix_recipes_name_normalized_gin",
258:                        "name_normalized",
repos/_recipe_suggestions.py:322:    def find_suggested_recipes(
105:        if query.order_by and any(
106:            decamelize(value.split(":", 1)[0].strip()) == "last_made" for value in query.order_by.split(",")
232:    def _uuids_for_items(self, items: list[UUID | str] | None, model: type[SqlAlchemyBase]) -> list[UUID] | None:
383:        require_all_categories=True,
384:        require_all_tags=True,
385:        require_all_tools=True,
386:        require_all_foods=True,
417:                require_all_categories=require_all_categories,
418:                require_all_tags=require_all_tags,
419:                require_all_tools=require_all_tools,
420:                require_all_foods=require_all_foods,
426:        if not pagination_result.order_by and not search:
428:            pagination_result.order_by = "created_at"
461:        a substitute.
478:                .where(RecipeIngredientSubstitutionModel.substitute_food_id.in_(foods)),
482:    def _build_recipe_filter(
489:        require_all_categories: bool = True,
490:        require_all_tags: bool = True,
491:        require_all_tools: bool = True,
492:        require_all_foods: bool = True,
5
... [337 more characters]
````
</details>

Still on recipes: checking search truncation and the suggestion logic.


**69. Bash** 
````
cd /work/mealie/mealie; grep -n "def normalize" -A8 db/models/_model_base.py; sed -n 225,240p db/models/recipe/recipe.py
````
<details><summary>result, 995 chars</summary>

````
30:    def normalize(cls, val: str) -> str:
31-        # We cap the length to 255 to prevent indexes from being too long; see:
32-        # https://www.postgresql.org/docs/current/btree.html
33-        return unidecode(val).translate(_NORMALIZE_PUNCTUATION_TABLE).lower().strip()[:255]
34-
35-
36-class BaseMixins:
37-    """
38-    `self.update` method which directly passing arguments to the `__init__`
        self.settings = RecipeSettings(**(settings or {}))

        if notes:
            self.notes = [Note(**n) for n in notes]

        self.date_updated = datetime.now(UTC)

        # SQLAlchemy events do not seem to register things that are set during auto_init
        if name is not None:
            self.name_normalized = self.normalize(name)

        if description is not None:
            self.description_normalized = self.normalize(description)

        tableargs = [  # base set of indices
            sa.UniqueConstraint("slug", "group_id", name="recipe_slug_group_id_key"),
````
</details>

**70. Bash** 
````
cd /work/mealie/mealie; cat repos/_recipe_suggestions.py | sed -n '/^class/,$p'
````
<details><summary>result, 17188 chars</summary>

````
class RecipeSuggestionMixin:
    """
    The recipe finder, mixed into RepositoryRecipes.

    Split out because it is close to half of what that module would otherwise be, and the
    only part of it that is not ordinary CRUD and search. It owns no state; everything it
    reads belongs to the repository it is mixed into, and is declared below.

    Those declarations are type-checking only, so they add no class attributes and cannot
    shadow the real implementations through the MRO at runtime.
    """

    if TYPE_CHECKING:
        model: type[RecipeModel]
        session: Session
        logger: logging.Logger
        user_id: UUID4 | None
        group_id: UUID4 | None
        household_id: UUID4 | None

        @property
        def column_aliases(self) -> dict[str, sa.ColumnElement]: ...

        def _filter_builder(self, **kwargs) -> dict[str, Any]: ...

        def _log_exception(self, e: Exception) -> None: ...

        def _validate_last_made_query(self, query: RecipeSuggestionQuery) -> None: ...

        def add_order_by_to_query(self, query: sa.Select, request_query: RequestQuery) -> sa.Select: ...

    @staticmethod
    def _find_substitute_on_hand(
        ingredient: RecipeIngredientModel, food: IngredientFoodModel, on_hand_food_ids: set[UUID4]
    ) -> IngredientFoodModel | None:
        """
        The first substitute food the user has on hand, or None.

        Recipe-level substitutions are checked before the food's own, since they were written
        about this recipe specifically. A note-only substitution has no food id, and `None` is
        never in the on-hand set, so it can never satisfy an ingredient.
        """

        for substitution in [*ingredient.substitutions, *food.substitutions]:
            if substitution.substitute_food_id in on_hand_food_ids:
                return substitution.substitute_food

        return None

    @staticmethod
    def _covered_by_substitution(ingredients_alias, food_ids: list[UUID4]):
        """
        Whether an ingredient can be covered by a substitution to one of `food_ids`.

        The substitution runs from the recipe's food to the user's: if the recipe calls for
        chicken stock and the user has chicken broth, the substitution that makes the recipe
        cookable is `stock -> broth`. Expanding the user's foods by what they can substitute
        for is the same query backwards, and quietly wrong.

        Both branches require a non-null substitute food. Note-only substitut
... [14688 more characters]
````
</details>

**71. Bash** 
````
cd /work/mealie/mealie; grep -n "def add_pagination_to_query\|def add_order_by_to_query\|def add_order_attr\|\.id\.asc\|model\.id\|random\|order_by(" repos/repository_generic.py | head -30; sed -n 225,275p repos/repository_recipes.py; grep -n "rating\|total_time\|last_made" repos/repository_recipes.py | sed -n 1,30p
````
<details><summary>result, 6972 chars</summary>

````
3:import random
73:    def _random_seed(self) -> str:
144:                q = q.order_by(order_attr)
245:            .filter(self.model.id.in_(list(document_data_by_id.keys())))
285:        query = self._query().filter(self.model.id.in_(values)).filter_by(**self._filter_builder())
307:        q = select(func.count(self.model.id))
322:            q = select(func.count(self.model.id)).filter(attribute_name == attr_match)
378:    def add_pagination_to_query(self, query: Select, pagination: PaginationQuery) -> tuple[Select, int, int]:
401:        rows = query.order_by(None).with_only_columns(*primary_key)
429:        # A query that is already ordered (e.g. by search relevance) keeps random as a tiebreaker only,
431:        if pagination.order_by == "random" and not query._order_by_clauses:
432:            return self._select_random_page(query, pagination.pagination_seed, offset, limit), count, total_pages
438:            query = query.order_by(*primary_key).limit(limit)
444:        All ids the query matches, in a random order that is stable for a given seed.
446:        Shuffled outside of the database, since not all databases can seed their random function.
448:        ids = self.session.execute(query.with_only_columns(self.model.id)).scalars().all()
450:        random.Random(seed).shuffle(positions)
457:    def _select_random_page(self, query: Select, seed: str | None, offset: int, limit: int | None) -> Select:
459:        Selects one page of a random order by picking the page's ids up front, rather than making the
463:        query = query.filter(self.model.id.in_(page_ids))
467:        return query.order_by(case({id_: i for i, id_ in enumerate(page_ids)}, value=self.model.id))
469:    def add_order_attr_to_query(
486:        return query.order_by(order_attr)
488:    def add_order_by_to_query(self, query: Select, request_query: RequestQuery) -> Select:
492:        elif request_query.order_by == "random":
493:            # randomize outside of database, since not all db's can set random seeds
499:            case_stmt = case({id_: i for i, id_ in enumerate(shuffled_ids)}, value=self.model.id)
500:            return query.order_by(case_stmt)
        return self._count_attribute(
            attribute_name=RecipeModel.tags,
            attr_match=None,
            count=count,
            override_schema=override_schema,
        )

    def _uuids_for_items(self, items: list[UUID | str] | None, model: type[SqlAlchemyBase]) -> list[UUID] | None:
        if not i
... [4472 more characters]
````
</details>

**72. Bash** 
````
cd /work/mealie/frontend/app; grep -rn "64\b\|32\b\|perPage\b.*=\|debounce\|watchDebounced\|500\b" components/Domain/Recipe/RecipeCardSection.vue composables/use-recipe-explorer-search.ts components/Domain/Recipe/RecipeExplorerPage/*.vue components/Domain/Recipe/RecipeExplorerPage/*/*.vue composables/use-search.ts components/Domain/Recipe/RecipeDialogSearch.vue 2>/dev/null | head -30; grep -rn "nullPosition\|orderByNullPosition\|totalTime\|last_made\|lastMade" components/Domain/Recipe/RecipeCardSection.vue composables/use-recipe-explorer-search.ts components/Domain/Recipe/RecipeExplorerPage/parts/*.vue 2>/dev/null | head -20; ls components/Domain/Recipe components/Domain/Recipe/RecipeExplorerPage* components/Domain/Recipe/RecipePage components/Domain/Recipe/RecipePage/RecipePageParts
````
<details><summary>result, 4758 chars</summary>

````
components/Domain/Recipe/RecipeCardSection.vue:266:const perPage = 32;
components/Domain/Recipe/RecipeCardSection.vue:407:}, 500);
composables/use-recipe-explorer-search.ts:1:import { watchDebounced } from "@vueuse/shared";
composables/use-recipe-explorer-search.ts:284:  watchDebounced(
composables/use-recipe-explorer-search.ts:297:      debounce: 500,
composables/use-search.ts:1:import { watchDebounced } from "@vueuse/core";
composables/use-search.ts:24:  debounceMs?: number;
composables/use-search.ts:122:    debounceMs = 0,
composables/use-search.ts:123:    maxWaitMs = 1500,
composables/use-search.ts:130:  const debouncedSearch = shallowRef("");
composables/use-search.ts:173:  watchDebounced(
composables/use-search.ts:176:      debouncedSearch.value = newSearch;
composables/use-search.ts:178:    { debounce: debounceMs, maxWait: maxWaitMs, immediate: false },
composables/use-search.ts:184:    const searchTerm = debouncedSearch.value.trim();
composables/use-search.ts:252:    debouncedSearch.value = "";
composables/use-search.ts:257:    debouncedSearch,
components/Domain/Recipe/RecipeCardSection.vue:78:          <v-list-item v-if="isOwnGroup" @click="sortRecipes(EVENTS.lastMade)">
components/Domain/Recipe/RecipeCardSection.vue:86:          <v-list-item @click="sortRecipes(EVENTS.totalTime)">
components/Domain/Recipe/RecipeCardSection.vue:225:  lastMade: "lastMade",
components/Domain/Recipe/RecipeCardSection.vue:226:  totalTime: "totalTime",
components/Domain/Recipe/RecipeCardSection.vue:246:  return !isOwnGroup.value && requestedOrderBy.value === "last_made" ? "created_at" : requestedOrderBy.value;
components/Domain/Recipe/RecipeCardSection.vue:250:  if (!isOwnGroup.value && requestedOrderBy.value === "last_made") {
components/Domain/Recipe/RecipeCardSection.vue:279:  // TODO: allow user to filter out null values when ordering by a value that may be null (such as lastMade)
components/Domain/Recipe/RecipeCardSection.vue:296:  const orderByNullPosition = props.query?.orderByNullPosition
components/Domain/Recipe/RecipeCardSection.vue:307:    orderByNullPosition,
components/Domain/Recipe/RecipeCardSection.vue:414:  if (!isOwnGroup.value && sortType === EVENTS.lastMade) {
components/Domain/Recipe/RecipeCardSection.vue:461:    case EVENTS.lastMade:
components/Domain/Recipe/RecipeCardSection.vue:463:        "last_made",
components/Domain/Recipe/RecipeCardSection.vue:470:    case EVENTS.totalTime:
composables/use-recipe-explorer-search.ts:127:    const orderBy = !i
... [2258 more characters]
````
</details>

**73. Bash** 
````
cd /work/mealie/frontend/app; sed -n 262,305p components/Domain/Recipe/RecipeCardSection.vue; sed -n 440,490p components/Domain/Recipe/RecipeCardSection.vue; grep -n "perPage\|per_page\|orderBy\|50\|20\|limit" components/Domain/Recipe/RecipeDialogSearch.vue composables/recipes/use-recipe-search.ts | head; grep -rn "new-password\|imagePosition\|showDescription\|showNotes\|showSubstitutions\|showNutrition\|showIngredient\|showLinked" composables/use-users/preferences.ts | head
````
<details><summary>result, 3585 chars</summary>

````
const route = useRoute();
const groupSlug = computed(() => route.params.groupSlug as string || auth.user.value?.groupSlug || "");

const page = ref(1);
const perPage = 32;
const hasMore = ref(true);
const ready = ref(false);
const loading = ref(false);

const { fetchMore, getRandom } = useLazyRecipes(isOwnGroup.value ? null : groupSlug.value);
let latestRequestId = 0;
const { savePosition, getSavedPage, restorePosition } = useScrollPosition();
const router = useRouter();

const queryFilter = computed(() => {
  return props.query?.queryFilter || null;

  // TODO: allow user to filter out null values when ordering by a value that may be null (such as lastMade)

  // const orderBy = props.query?.orderBy || preferences.value.orderBy;
  // const orderByFilter = preferences.value.filterNull && orderBy ? `${orderBy} IS NOT NULL` : null;

  // if (props.query.queryFilter && orderByFilter) {
  //   return `(${props.query.queryFilter}) AND ${orderByFilter}`;
  // } else if (props.query.queryFilter) {
  //   return props.query.queryFilter;
  // } else {
  //   return orderByFilter;
  // }
});

async function fetchRecipes(pageCount = 1) {
  const orderDir = props.query?.orderDirection || preferences.value.orderDirection;
  const orderBy = effectiveOrderBy.value;
  const orderByNullPosition = props.query?.orderByNullPosition
    || (NULLS_LAST_ORDER_BY.includes(orderBy) || orderDir !== "asc" ? "last" : "first");
  const localQuery = { ...props.query };
  if (orderBy === "random") {
    localQuery._searchSeed = randomSeed.value;
  }
  return await fetchMore(
    page.value,
    perPage * pageCount,
    orderBy,
        $globals.icons.sortAlphabeticalAscending,
        $globals.icons.sortAlphabeticalDescending,
        "asc",
        false,
      );
      break;
    case EVENTS.rating:
      setter("rating", $globals.icons.sortAscending, $globals.icons.sortDescending, "desc", true);
      break;
    case EVENTS.created:
      setter(
        "created_at",
        $globals.icons.sortCalendarAscending,
        $globals.icons.sortCalendarDescending,
        "desc",
        false,
      );
      break;
    case EVENTS.updated:
      setter("updated_at", $globals.icons.sortClockAscending, $globals.icons.sortClockDescending, "desc", false);
      break;
    case EVENTS.lastMade:
      setter(
        "last_made",
        $globals.icons.sortCalendarAscending,
        $globals.icons.sortCalendarDescending,
        "desc",
        true,
      );
      break;
    case EVENTS.total
... [1085 more characters]
````
</details>

**74. Bash** 
````
cd /work/mealie/frontend/app; sed -n 40,145p composables/use-users/preferences.ts; cat composables/recipes/use-recipe-search.ts; grep -n "shortcut\|\"/\"\|key === \|useMagicKeys" components/Domain/Recipe/RecipeDialogSearch.vue layouts/*.vue components/Layout/LayoutParts/AppHeader.vue | head
````
<details><summary>result, 4799 chars</summary>

````
  orderDirection: string;
  filterNull: boolean;
  sortIcon: string;
  useMobileCards: boolean;
}

export interface UserShoppingListPreferences {
  viewAllLists: boolean;
}

export interface UserTimelinePreferences {
  orderDirection: string;
  types: TimelineEventType[];
}

export interface UserParsingPreferences {
  parser: RegisteredParser;
  dontShowInfoPage: boolean;
}

export interface UserCookbooksPreferences {
  hideOtherHouseholds: boolean;
}

export interface UserRecipeFinderPreferences {
  foodIds: string[];
  toolIds: string[];
  queryFilter: string;
  queryFilterJSON: QueryFilterJSON;
  maxMissingFoods: number;
  maxMissingTools: number;
  includeFoodsOnHand: boolean;
  includeToolsOnHand: boolean;
  includeSubstitutions: boolean;
}

export interface UserRecipeCreatePreferences {
  importKeywordsAsTags: boolean;
  importCategories: boolean;
  stayInEditMode: boolean;
  parseRecipe: boolean;
  translateRecipe: boolean;
  createNewOrganizers: boolean;
}

export interface UserActivityPreferences {
  defaultActivity: ActivityKey;
}

export interface UserExperiencePreferences {
  lockScreen: boolean;
}

export function useUserMealPlanPreferences(): Ref<UserMealPlanPreferences> {
  const fromStorage = useLocalStorage(
    "meal-planner-preferences",
    {
      mode: "weeks" as MealPlanViewMode,
      numberOfDaysPast: 0,
      numberOfDays: 7,
      numberOfWeeksPast: 0,
      numberOfWeeks: 1,
    },
    { mergeDefaults: true },
  );

  return fromStorage;
}

export function useUserPrintPreferences(): Ref<UserPrintPreferences> {
  const fromStorage = useLocalStorage(
    "recipe-print-preferences",
    {
      imagePosition: "left" as ImagePosition,
      showDescription: true,
      showLinkedIngredients: false,
      showNotes: true,
      showNutrition: false,
      showSubstitutions: true,
      expandChildRecipes: false,
    },
    { mergeDefaults: true },
  );

  return fromStorage;
}

export function useUserSortPreferences(): Ref<UserRecipePreferences> {
  const { $globals } = useNuxtApp();

  const fromStorage = useLocalStorage(
    "recipe-section-preferences",
    {
      orderBy: "created_at",
      orderDirection: "desc",
      filterNull: false,
      sortIcon: $globals.icons.sortAlphabeticalAscending,
      useMobileCards: false,
    },
    { mergeDefaults: true },
  );

  return fromStorage;
}

export function useUserActivityPreferences(): Ref<UserActivityPreferences> {
import { watchDebounced } from "@vueuse/core";
import type { Us
... [2299 more characters]
````
</details>

**75. Bash** 
````
cd /work/mealie/frontend/app/components/Domain/Recipe; sed -n '/<script/,$p' RecipeLastMade.vue; grep -n "firstDayOfWeek\|first-day\|locale" RecipeLastMade.vue
````
<details><summary>result, 8023 chars</summary>

````
<script setup lang="ts">
import { whenever } from "@vueuse/core";
import { formatISO } from "date-fns";
import { useUserApi } from "~/composables/api";
import { alert } from "~/composables/use-toast";
import { useHouseholdSelf } from "~/composables/use-households";
import { usePageState } from "~/composables/recipe-page/shared-state";
import type { RecipeOut, RecipeTimelineEventIn, RecipeTimelineEventOut } from "~/lib/api/types/recipe";
import type { VForm } from "~/types/auto-forms";

const props = defineProps<{ recipe: RecipeOut }>();
const emit = defineEmits<{
  eventCreated: [event: RecipeTimelineEventOut];
}>();

const madeThisDialog = ref(false);
const { isEditForm } = usePageState(props.recipe.slug);
const userApi = useUserApi();
const { household } = useHouseholdSelf();
const i18n = useI18n();
const auth = useMealieAuth();
const domMadeThisForm = ref<VForm>();
const newTimelineEvent = ref<RecipeTimelineEventIn>({
  subject: "",
  eventType: "comment",
  eventMessage: "",
  timestamp: undefined,
  recipeId: props.recipe.id,
});
const newTimelineEventImage = ref<Blob | File>();
const newTimelineEventImageName = ref<string>("");
const newTimelineEventImagePreviewUrl = ref<string>();
const newTimelineEventTimestamp = ref<Date>(new Date());
const newTimelineEventTimestampString = computed(() => {
  return formatISO(newTimelineEventTimestamp.value, { representation: "date" });
});

const lastMade = ref<string>();
const lastMadeReady = ref(false);
onMounted(async () => {
  if (auth.user?.value?.householdSlug) {
    const { data } = await userApi.households.getCurrentUserHouseholdRecipe(props.recipe.slug);
    lastMade.value = data?.lastMade;
  }

  lastMadeReady.value = true;
});

const childRecipes = computed(() => {
  return props.recipe.recipeIngredient?.map((ingredient) => {
    if (ingredient.referencedRecipe) {
      return {
        checked: false, // Default value for checked
        recipeId: ingredient.referencedRecipe.id || "", // Non-nullable recipeId
        ...ingredient.referencedRecipe, // Spread the rest of the referencedRecipe properties
      };
    }
    else {
      return undefined;
    }
  }).filter(recipe => recipe !== undefined); // Filter out undefined values
});

whenever(
  () => madeThisDialog.value,
  () => {
    // Set timestamp to now
    newTimelineEventTimestamp.value = new Date();
  },
);

const firstDayOfWeek = computed(() => {
  return household.value?.preferences?.firstDayOfWeek || 0;
});

function clearImage() {
  ne
... [5523 more characters]
````
</details>

**76. Bash** 
````
cd /work/mealie/frontend/app/components/Domain/Recipe; sed -n '/<script/,$p' RecipeRating.vue | sed -n 1,90p; grep -rn "canEdit\|isOwner\|admin\|delete\|duplicate\|print" RecipeActionMenu.vue RecipeContextMenu/*.vue RecipeCard.vue RecipeCardMobile.vue | grep -i "useItems\|admin\|delete:\|delete\b\|duplicate" | head -40; ls RecipeContextMenu
````
<details><summary>result, 5295 chars</summary>

````
<script setup lang="ts">
import { useMediaQuery } from "@vueuse/core";
import { useLoggedInState } from "~/composables/use-logged-in-state";
import { useUserSelfRatings } from "~/composables/use-users";

interface Props {
  readonly?: boolean;
  recipeId?: string;
  slug?: string;
  small?: boolean;
}

const props = withDefaults(defineProps<Props>(), {
  readonly: false,
  recipeId: "",
  slug: "",
  small: false,
});

const groupRating = defineModel<number | null>({ default: 0 });

const { isOwnGroup } = useLoggedInState();
const isReadonly = computed(() => props.readonly || !isOwnGroup.value);
const { userRatings, setRating } = useUserSelfRatings();

// on touch devices a tap fires mouseenter without a matching mouseleave, which leaves v-rating
// rendering the stuck hover value instead of the model value
const canHover = useMediaQuery("(hover: hover) and (pointer: fine)");

const userRating = computed<number | null>(() => {
  return userRatings.value.find(r => r.recipeId === props.recipeId)?.rating ?? null;
});

const localUserRating = ref(userRating.value);

// while a write is in flight a refetch may still report the pre-click value, so ignore it
const pendingWrites = ref(0);
watch(userRating, (value) => {
  if (!pendingWrites.value) {
    localUserRating.value = value;
  }
});

// only fall back to the group average when we can't offer the user their own rating,
// and only when there's actually a group average to show. An unset rating may be null or 0
const showGroupAverage = computed(() => {
  return isReadonly.value && !localUserRating.value && !!groupRating.value;
});

const displayRating = computed(() => {
  return showGroupAverage.value ? (groupRating.value ?? 0) : (localUserRating.value || 0);
});

async function updateRating(val?: number) {
  if (isReadonly.value) {
    return;
  }

  // user ratings are always whole stars
  let rating = Math.round(val ?? 0);
  if (rating === localUserRating.value) {
    rating = 0;
  }

  localUserRating.value = rating;

  pendingWrites.value++;
  try {
    await setRating(props.slug, rating, null);
  }
  finally {
    pendingWrites.value--;
  }
}
</script>

<style lang="scss" scoped></style>
RecipeActionMenu.vue:11:      :title="$t('recipe.delete-recipe')"
RecipeActionMenu.vue:18:        {{ $t("recipe.delete-confirmation") }}
RecipeActionMenu.vue:71:          duplicate: loggedIn,
RecipeActionMenu.vue:78:          delete: loggedIn,
RecipeActionMenu.vue:111:const DELETE_EVENT = "delete";
RecipeActionMenu.vue:
... [2795 more characters]
````
</details>

**77. Bash** 
````
cd /work/mealie/mealie; sed -n 23,200p pkgs/img/minify.py; sed -n 88,121p routes/recipe/recipe_crud_routes.py; cat routes/recipe/exports.py routes/recipe/shared_routes.py routes/recipe/_base.py | grep -v "^from\|^import"; cat services/exporter/exporter.py | grep -n "expires\|timedelta" 
````
<details><summary>result, 10575 chars</summary>

````
IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".jpe",
    ".jfif",
    ".png",
    ".webp",
    ".heic",
    ".avif",
    ".gif",
    ".bmp",
    ".tif",
    ".tiff",
}


def sizeof_fmt(file_path: Path, decimal_places=2):
    if not file_path.exists():
        return "(File Not Found)"
    size: int | float = file_path.stat().st_size
    for unit in ["B", "kB", "MB", "GB", "TB", "PB"]:
        if size < 1024 or unit == "PiB":
            break
        size /= 1024
    return f"{size:.{decimal_places}f} {unit}"


@dataclass
class MinifierOptions:
    original: bool = True
    miniature: bool = True
    tiny: bool = True


class ABCMinifier(ABC):
    def __init__(self, purge=False, opts: MinifierOptions | None = None, logger: Logger | None = None):
        self._purge = purge
        self._opts = opts or MinifierOptions()
        self.logger = logger or Logger("Minifier")

    def get_image_sizes(self, org_img: Path, min_img: Path, tiny_img: Path):
        self.logger.info(
            f"{org_img.name} Minified: {sizeof_fmt(org_img)} -> {sizeof_fmt(min_img)} -> {sizeof_fmt(tiny_img)}"
        )

    @abstractmethod
    def minify(self, image_path: Path, force=True): ...

    def purge(self, image: Path):
        if not self._purge:
            return

        for file in image.parent.glob("*.*"):
            if file.suffix != WEBP.suffix:
                file.unlink()


class PillowMinifier(ABCMinifier):
    @staticmethod
    def _convert_image(
        image_file: Path | None = None,
        image_format: ImageFormat = WEBP,
        dest: Path | None = None,
        quality: int = 100,
        img: Image.Image | None = None,
        max_dimension: int | None = None,
    ) -> Path:
        """
        Converts an image to the specified format in-place. The original image is not
        removed. By default, the quality is set to 100.

        If ``max_dimension`` is provided, the image is downscaled (preserving aspect
        ratio) so that neither side exceeds it before saving. Images already within the
        bound are left untouched (never upscaled).
        """
        if img is None:
            if image_file is None:
                raise ValueError("Must provide either image_file or img.")
            img = Image.open(image_file)

        if img.mode not in image_format.modes:
            img = img.convert(image_format.modes[0])

        img = ImageOps.exif_transpose(img)

        if max_dimension is not None:
            img.thumbnail((max_dimens
... [8075 more characters]
````
</details>

**78. Bash** 
````
cd /work/mealie/mealie; sed -n 200,260p pkgs/img/minify.py; cd ../docs/product/cooking/recipes; cat comments-ratings-sharing/general.md comments-ratings-sharing/comments.md
````
<details><summary>result, 13177 chars</summary>

````
                if self._opts.original:
                    if not force and org_dest.exists():
                        self.logger.info(f"{org_dest} already exists")
                    else:
                        original = img.copy()
                        original.thumbnail((2048, 2048), Image.LANCZOS)
                        result_path = PillowMinifier.to_webp(dest=org_dest, quality=80, img=original)
                        self.logger.info(f"{result_path} created")
                        success = True

                if self._opts.miniature:
                    if not force and min_dest.exists():
                        self.logger.info(f"{min_dest} already exists")
                    else:
                        mini = img.copy()
                        mini.thumbnail((1024, 1024), Image.LANCZOS)
                        result_path = PillowMinifier.to_webp(dest=min_dest, quality=80, img=mini)
                        self.logger.info(f"{result_path} created")
                        success = True

                if self._opts.tiny:
                    if not force and tiny_dest.exists():
                        self.logger.info(f"{tiny_dest} already exists")
                    else:
                        tiny = PillowMinifier.crop_center(img.copy(), size=(300, 300))
                        result_path = PillowMinifier.to_webp(dest=tiny_dest, quality=80, img=tiny)
                        self.logger.info(f"{result_path} created")
                        success = True

        except Exception as e:
            self.logger.error(f"[ERROR] Failed to minify {image_path.name}. Error: {e}")
            raise

        if self._purge and success:
            self.purge(image_path)
# Rules for comments, timeline, ratings and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin.
Everybody else in the group may read it.

## Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user.
Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.

## The author is taken from the sign-in

A new comment or timeline event is stored
... [10677 more characters]
````
</details>

**79. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes/comments-ratings-sharing; cat timeline-and-last-made.md share-links.md ratings-and-favourites.md
````
<details><summary>result, 24244 chars</summary>

````
# Timeline and last made

## Nothing is recorded as cooked in the future

Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
A mistyped year kept such an entry at the top of the history.

## Timeline photos can be cropped before they are saved

Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.

## Recipe timeline

The dated history of a recipe: its creation, the times it was made, and what people noted.

### Timeline event: something that happened to a recipe at a time

An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.

### A new recipe starts its timeline

Creating a recipe adds a system event to it saying that it was created.

### Adding a timeline event

A user adds an event to a recipe of the group.
It is stored in their name even if the request names another user, and without a time it gets the time of the request.
For a recipe not in the group the answer is 404.

### Changing or deleting a timeline event

Subject, message and image of an event can be changed; its time stays.
Removing the image deletes its files.
A deleted event is gone.

### A timeline event can carry an image

An uploaded image is kept with the event, which then says it has one.
Its media address serves it without signing in.

### Generated event subjects are read in the reader's language

Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
Subjects people typed are returned as stored.

### Timeline changes notify the recipe's household

Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.

## Timeline event calls

Signed-in users list, read, add, change and delete timeline events and upload an image for an event.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
Listing and reading one event translate them; the answers to adding, changing and deleting return the stored form.

Why: A stored translated sentence would be in one language only, while each viewer should r
... [21744 more characters]
````
</details>

**80. Bash** 
````
cd /work/mealie/mealie; cat routes/comments/__init__.py routes/recipe/comments.py routes/recipe/timeline_events.py routes/recipe/shared_routes.py routes/users/ratings.py | grep -v "^from\|^import" | grep -v "^$"; cat schema/recipe/recipe_share_token.py | sed -n '/^def\|^class/,$p'; cat schema/recipe/recipe_comments.py schema/recipe/recipe_timeline_events.py | grep -v "^from\|^import"
````
<details><summary>result, 19096 chars</summary>

````
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
    RecipeCommentSave,
    RecipeCommentUpdate,
)
router = APIRouter(prefix="/comments", tags=["Recipe: Comments"])
@controller(router)
class RecipeCommentRoutes(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.comments
    # =======================================================================
    # CRUD Operations
    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))
    def _check_comment_belongs_to_user(self, item_id: UUID4) -> None:
        comment = self.repo.get_one(item_id)
        if comment.user_id != self.user.id and not self.user.admin:
            raise forbidden("Comment does not belong to user")
    @router.get("", response_model=RecipeCommentPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=RecipeCommentOut,
        )
        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response
    @router.post("", response_model=RecipeCommentOut, status_code=201)
    def create_one(self, data: RecipeCommentCreate):
        # Recipe visibility is group-wide, so the household-scoped self.repos would reject valid cross-household comments.
        group_recipes = get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
        if not group_recipes.get_one(data.recipe_id, "id"):
            raise not_found("Recipe not found")
        save_data = RecipeCommentSave(text=data.text, user_id=self.user.id, recipe_id=data.recipe_id)
        return self.mixins.create_one(save_data)
    @router.get("/{item_id}", response_model=RecipeCommentOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)
    @router.put("/{item_id}", response_model=RecipeCommentOut)
    def update_one(self, item_id: UUID4, data: RecipeCommentUpdate):
        self._check_comment_belongs_to_user(item_id)
        return self.mixins.update_one(data, item_id)
    @router.delete("/{item_id}", response_model=SuccessResponse)
    def delete_one(self, item_id: UUID4):
        self._check_comment_belongs_to_user(item_id)
        self.mixins.delete_one(item_id)
        return SuccessResponse.respond(message="Comment deleted")
router = UserAPIRouter()
@controller(router)
c
... [16596 more characters]
````
</details>

**81. Bash** 
````
cd /work/mealie/mealie; cat routes/shared/__init__.py | grep -v "^from\|^import"; grep -n "def recipe_timeline_events\|def comments\|def recipe_share_tokens" -A4 repos/repository_factory.py; grep -v "^from\|^import" routes/media/media_recipe.py; grep -n "def patch_one" -A14 routes/_base/mixins.py; cat services/scheduler/tasks/create_timeline_events.py | sed -n '/^def/,$p'
````
<details><summary>result, 9781 chars</summary>

````
router = UserAPIRouter(prefix="/shared/recipes", tags=["Shared: Recipes"])


@controller(router)
class RecipeSharedController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.recipe_share_tokens

    @cached_property
    def mixins(self):
        return HttpRepo[RecipeShareTokenSave, RecipeShareTokenOut, RecipeShareTokenCreate](self.repo, self.logger)

    @router.get("", response_model=list[RecipeShareTokenSummary])
    def get_all(self, recipe_id: UUID4 | None = None):
        if recipe_id:
            return self.repo.multi_query({"recipe_id": recipe_id}, override_schema=RecipeShareTokenSummary)
        else:
            return self.repo.get_all(override=RecipeShareTokenSummary)

    @router.post("", response_model=RecipeShareTokenOut, status_code=201)
    def create_one(self, data: RecipeShareTokenCreate) -> RecipeShareTokenOut:
        # check if recipe group id is the same as the user group id
        group_repos = get_repositories(self.repos.session, group_id=self.group_id, household_id=None)
        recipe = group_repos.recipes.get_one(data.recipe_id, "id")
        if recipe is None or recipe.group_id != self.group_id:
            raise HTTPException(status_code=404, detail="Recipe not found in your group")

        save_data = RecipeShareTokenSave(**data.model_dump(), group_id=self.group_id)
        return self.mixins.create_one(save_data)

    @router.get("/{item_id}", response_model=RecipeShareTokenOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.delete("/{item_id}")
    def delete_one(self, item_id: UUID4) -> None:
        return self.mixins.delete_one(item_id)
306:    def comments(self) -> GroupRepositoryGeneric[RecipeCommentOut, RecipeComment]:
307-        # Since users can comment on recipes that belong to other households,
308-        # this is a group repository, rather than a household repository.
309-        return GroupRepositoryGeneric(self.session, PK_ID, RecipeComment, RecipeCommentOut, group_id=self.group_id)
310-
--
320:    def recipe_share_tokens(self) -> GroupRepositoryGeneric[RecipeShareTokenOut, RecipeShareTokenModel]:
321-        return GroupRepositoryGeneric(
322-            self.session, PK_ID, RecipeShareTokenModel, RecipeShareTokenOut, group_id=self.group_id
323-        )
324-
--
326:    def recipe_timeline_events(self) -> GroupRepositoryGeneric[RecipeTimelineEventOut, RecipeTimelineEvent]:
327-        # Since users can post events o
... [7281 more characters]
````
</details>

**82. Bash** 
````
cd /work/mealie/frontend/app; grep -n "setRating" -A14 composables/use-users/user-ratings.ts; grep -rn "perPage.*32\|32" components/Domain/Recipe/RecipeTimeline.vue | head -3; grep -n "setHours\|startOfDay\|addDays\|30\|formatISO\|new Date" components/Domain/Recipe/RecipeDialogShare.vue | head -20
````
<details><summary>result, 849 chars</summary>

````
32:  async function setRating(slug: string, rating: number | null, isFavorite: boolean | null) {
33-    loading.value = true;
34-    const api = useUserApi();
35-
36-    const userId = auth.user.value?.id || "";
37:    await api.users.setRating(userId, slug, rating, isFavorite);
38-
39-    loading.value = false;
40-    await refreshUserRatings();
41-  }
42-
43-  if (!ready.value) {
44-    refreshUserRatings();
45-  }
46-
47-  return {
48-    userRatings,
49-    refreshUserRatings,
50:    setRating,
51-    ready,
52-  };
53-};
134:const perPage = 32;
49:                :hint="$t('recipe-share.default-30-days')"
93:                {{ $t("recipe-share.expires-at") + ' ' + $d(new Date(token.expiresAt!)) }}
152:const expirationDate = ref(new Date(Date.now() - new Date().getTimezoneOffset() * 60000));
159:    expirationDate.value = new Date();
````
</details>

**83. Bash** 
````
cd /work/mealie/frontend/app; sed -n 150,215p components/Domain/Recipe/RecipeDialogShare.vue; cd ../../mealie; grep -n "def get_all" -A20 repos/repository_generic.py
````
<details><summary>result, 2569 chars</summary>

````
const datePickerMenu = ref(false);
const expirationDate = ref(new Date(Date.now() - new Date().getTimezoneOffset() * 60000));
const tokens = ref<RecipeShareTokenOut[]>([]);
const qrCodeToken = ref<string | null>(null);

whenever(
  () => dialog.value,
  () => {
    expirationDate.value = new Date();
    expirationDate.value.setDate(expirationDate.value.getDate() + 14);
    qrCodeToken.value = null;
    refreshTokens();
  },
);

const i18n = useI18n();
const auth = useMealieAuth();
const { household } = useHouseholdSelf();
const route = useRoute();
const groupSlug = computed(() => route.params.groupSlug as string || auth.user.value?.groupSlug || "");

const firstDayOfWeek = computed(() => {
  return household.value?.preferences?.firstDayOfWeek || 0;
});

// ============================================================
// Token Actions

const userApi = useUserApi();

async function createNewToken() {
  // Convert expiration date to timestamp
  const { data } = await userApi.recipes.share.createOne({
    recipeId: props.recipeId,
    expiresAt: expirationDate.value.toISOString(),
  });

  if (data) {
    tokens.value.push(data);
  }
}

async function deleteToken(id: string) {
  await userApi.recipes.share.deleteOne(id);
  tokens.value = tokens.value.filter(token => token.id !== id);
}

async function refreshTokens() {
  const { data } = await userApi.recipes.share.getAll(1, -1, { recipe_id: props.recipeId });

  if (data) {
    // @ts-expect-error - TODO: This routes doesn't have pagination, but the type are mismatched.
    tokens.value = data ?? [];
  }
}

const { share, isSupported: shareIsSupported } = useShare();
const { copy, copied, isSupported } = useClipboard({ legacy: true });

function getTokenLink(token: string) {
  return `${window.location.origin}/g/${groupSlug.value}/shared/r/${token}`;
}

async function copyTokenLink(token: string) {
  if (isSupported.value) {
109:    def get_all(
110-        self,
111-        limit: int | None = None,
112-        order_by: str | None = None,
113-        order_descending: bool = True,
114-        override=None,
115-    ) -> list[Schema]:
116-        pq = PaginationQuery(
117-            per_page=limit or -1,
118-            order_by=order_by,
119-            order_direction=OrderDirection.desc if order_descending else OrderDirection.asc,
120-            page=1,
121-        )
122-
123-        results = self.page_all(pq, override=override)
124-
125-        return results.items
126-
127-    def multi_query(
128-   
... [69 more characters]
````
</details>

**84. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes/cookbooks-organizers; cat general.md cookbooks.md query-filters.md
````
<details><summary>result, 24326 chars</summary>

````
# Rules for cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
Both rest on the query filter, the language that lists are filtered with.

## Organizers and cookbooks are listed by name without regard to case or accents

A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
People looked for Äpfel after Zucchini and made it a second time.

## Searching organizers ignores case and accents

Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
People who typed on a phone found nothing and created a twin.

## Links made by the product use the id

A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
Renaming changes the slug, and saved links stopped working.

## Reordering names every entry

A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
A phone with an old list scrambled what somebody else had just arranged.

## Changes to categories, tags and cookbooks are announced

Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers.
Tools and merges publish none.
# Cookbooks of a household

## A new cookbook that the product makes goes to the end

When the product makes a cookbook, its position is one more than the highest position in the household.
The app sorts by position, and with equal ones the order jumps.

## A household has at most 30 cookbooks

A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
The app loads them all at every start.
The older call for creating one doesn't check it yet.

## Cookbooks

Saved views of the group's recipes.

### The group reads a cookbook, only its household changes it

Every member of the group can list and open the cookbooks of all its households and see their recipes.
Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404.
Nobody of another group can read it.

### A cookbook stores a query filter, not recipes

A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read.
What a cookbook selects is expressed only in that filter, not in separate categ
... [21826 more characters]
````
</details>

**85. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_cookbooks.py | grep -v "^from\|^import"; cat schema/cookbook/cookbook.py | grep -v "^from\|^import"; cat repos/repository_cookbooks.py 2>/dev/null | grep -v "^from\|^import"; grep -n "MAX\|IN \|CONTAINS ALL\|LIKE\|NOT\|IS NONE\|\$NOW\|placeholder\|depth\|def " services/query_filter/builder.py services/query_filter/keywords.py services/query_filter/operators.py 2>/dev/null | head -90; ls services/query_filter
````
<details><summary>result, 15932 chars</summary>

````
    EventCookbookBulkData,
    EventCookbookData,
    EventOperation,
    EventTypes,
)

router = APIRouter(prefix="/households/cookbooks", tags=["Households: Cookbooks"], route_class=MealieCrudRoute)


@controller(router)
class GroupCookbookController(BaseCrudController):
    @cached_property
    def cookbooks(self):
        return self.repos.cookbooks

    @cached_property
    def group_cookbooks(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).cookbooks

    def registered_exceptions(self, ex: type[Exception]) -> str:
        registered = {
            **mealie_registered_exceptions(self.translator),
        }
        return registered.get(ex, self.t("generic.server-error"))

    @cached_property
    def mixins(self):
        return HttpRepo[CookBookCreate, CookBookOut, CookBookUpdate](
            self.cookbooks,
            self.logger,
            self.registered_exceptions,
        )

    @router.get("", response_model=CookBookPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        # Fetch all cookbooks for the group, rather than the household
        response = self.group_cookbooks.page_all(
            pagination=q,
            override=CookBookOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=CookBookOut, status_code=201)
    def create_one(self, data: CookBookCreate):
        data = mapper.cast(data, CookBookSave, group_id=self.group_id, household_id=self.household_id)
        cookbook = self.mixins.create_one(data)

        if cookbook:
            self.publish_event(
                event_type=EventTypes.cookbook_created,
                document_data=EventCookbookData(operation=EventOperation.create, cookbook_id=cookbook.id),
                group_id=cookbook.group_id,
                household_id=cookbook.household_id,
                message=self.t("notifications.generic-created", name=cookbook.name),
            )

        return cookbook

    @router.put("", response_model=list[CookBookOut])
    def update_many(self, data: list[CookBookUpdate]):
        updated_by_group_and_household: defaultdict[UUID4, defaultdict[UUID4, list[CookBookOut]]] = defaultdict(
            lambda: defaultdict(list)
        )

        for cookbook in data:
            cb = self.mixins.update_one(cookbook, cookbook.id)
            updated_by_group_and_household[cb.group_
... [13432 more characters]
````
</details>

**86. Bash** 
````
cd /work/mealie/mealie/services/query_filter; sed -n 60,152p builder.py; sed -n 215,275p builder.py; sed -n 413,700p builder.py; sed -n 10,80p keywords.py; sed -n 114,150p keywords.py
````
<details><summary>result, 22864 chars</summary>

````
    @staticmethod
    def strip_quotes_from_string(val: str) -> str:
        if len(val) > 2 and val[0] == '"' and val[-1] == '"':
            return val[1:-1]
        else:
            return val

    def __init__(
        self, attribute_name: str, relationship: RelationalKeyword | RelationalOperator, value: str | list[str]
    ) -> None:
        self.attribute_name = decamelize(attribute_name)
        self.relationship = relationship

        # remove encasing quotes
        if isinstance(value, str):
            value = self.strip_quotes_from_string(value)

        elif isinstance(value, list):
            value = [self.strip_quotes_from_string(v) for v in value]

        # validate relationship/value pairs
        if relationship in [
            RelationalKeyword.IN,
            RelationalKeyword.NOT_IN,
            RelationalKeyword.CONTAINS_ALL,
        ] and not isinstance(value, list):
            raise ValueError(
                f"invalid query string: {relationship.value} must be given a list of values"
                f"enclosed by {QueryFilterBuilder.l_list_sep} and {QueryFilterBuilder.r_list_sep}"
            )

        if relationship is RelationalKeyword.IS or relationship is RelationalKeyword.IS_NOT:
            if not isinstance(value, str) or value.lower() not in ["null", "none"]:
                raise ValueError(
                    f'invalid query string: "{relationship.value}" can only be used with "NULL", not "{value}"'
                )

            self.raw_value = None
        else:
            self.raw_value = value

        # process placeholder keywords
        self.value = PlaceholderKeyword.parse_value(self.raw_value)

    def __repr__(self) -> str:
        return f"[{self.attribute_name} {self.relationship.value} {self.value}]"

    def validate(self, model_attr_type: Any) -> Any:
        """Validate value against an model attribute's type and return a validated value, or raise a ValueError"""

        sanitized_values: list[Any]
        if not isinstance(self.value, list):
            sanitized_values = [self.value]
        else:
            sanitized_values = list(self.value)

        for i, v in enumerate(sanitized_values):
            # always allow querying for null values
            if v is None:
                continue

            if isinstance(model_attr_type, sqltypes.String):
                sanitized_values[i] = v.lower()

            if self.relationship is RelationalKeyword.LIKE or self.relationship is Rela
... [20364 more characters]
````
</details>

**87. Bash** 
````
cd /work/mealie/frontend/app; ls components/Domain | head -30; ls components/Domain/QueryFilter* composables/use-query-filter-builder* 2>/dev/null; grep -n "30\|parenthes\|\[\"(\|getTime\|default\|>= 0\|max\|<= 5\|=== 0\|!== 0\|\"0\"\|LESS\|<=\|GREATER" composables/use-query-filter-builder.ts | head -60
````
<details><summary>result, 1770 chars</summary>

````
Admin
Announcement
Cookbook
Group
Household
Mealplan
QueryFilterBuilder.vue
QueryFilterChip.vue
QueryFilterChipEditor.vue
QueryFilterChips.test.ts
QueryFilterChips.vue
QueryFilterFieldValueInput.vue
QueryFilterSummary.test.ts
QueryFilterSummary.vue
Recipe
SearchFilter.vue
ShoppingList
User
components/Domain/QueryFilterBuilder.vue
components/Domain/QueryFilterChip.vue
components/Domain/QueryFilterChipEditor.vue
components/Domain/QueryFilterChips.test.ts
components/Domain/QueryFilterChips.vue
components/Domain/QueryFilterFieldValueInput.vue
components/Domain/QueryFilterSummary.test.ts
components/Domain/QueryFilterSummary.vue
composables/use-query-filter-builder.ts
129:  if (isNaN(date.getTime())) {
141:  const month = String(date.getMonth() + 1).padStart(2, "0");
142:  const day = String(date.getDate()).padStart(2, "0");
154:      return "$NOW-30d";
156:      return 30 * 60;
157:    default:
221:      value: "<=",
265:      "<=": LTE,
291:    ops["<="] = { ...relOps.value["<="], label: i18n.t("query-filter.relational-operators.is-older-than") };
301:      default:
367:            relOps.value["<="],
382:            relOps.value["<="],
387:            // "<=" is first since "older than" is the most common operator
388:            relativeDateRelOps.value["<="],
396:            // "<=" is first since "at most" is the most common operator
397:            relOps.value["<="],
405:        default:
584:        field.value = Number(part.value as string || "0");
591:        if (isNaN(new Date(field.value).getTime())) {
704:   * Format a single saved value for display, e.g. "$NOW-30d" becomes "30 days ago".
709:      return isNaN(date.getTime()) ? value : i18n.d(date);
713:      // Relative dates are stored as a negative offset in days, e.g. "$NOW-30d"
````
</details>

**88. Bash** 
````
cd /work/mealie/frontend/app; ls components/Domain/QueryFilter* components/Domain/Recipe/RecipeExplorerPage/RecipeExplorerPageParts; grep -rn "slice(0, *[0-9])\|\.length > 1\|households.*length\|names.slice" components/Domain/Recipe/RecipeExplorerPage components/Domain/QueryFilter* 2>/dev/null | head; grep -rn "slice(0\|MAX_CHIP\|more" composables/use-recipe-filter-fields.ts components/Domain/QueryFilter*/*.vue 2>/dev/null | head; cat composables/use-recipe-filter-fields.ts | grep -n "name\b\|label\|categories\|tags\|food\|tool\|household\|user\|favor\|rating\|time\|made\|created\|updated" | head -30
````
<details><summary>result, 1381 chars</summary>

````
components/Domain/QueryFilterBuilder.vue
components/Domain/QueryFilterChip.vue
components/Domain/QueryFilterChipEditor.vue
components/Domain/QueryFilterChips.test.ts
components/Domain/QueryFilterChips.vue
components/Domain/QueryFilterFieldValueInput.vue
components/Domain/QueryFilterSummary.test.ts
components/Domain/QueryFilterSummary.vue

components/Domain/Recipe/RecipeExplorerPage/RecipeExplorerPageParts:
RecipeExplorerPageSearch.vue
components/Domain/QueryFilterChip.vue:63:    const shown = names.slice(0, MAX_NAMES).join(", ");
11:    | "tags.id"
12:    | "recipe_ingredient.food.id"
13:    | "recipe_ingredient.food.label_id"
14:    | "tools.id"
15:    | "household_id"
16:    | "user_id"
17:    | "favorited_by.id"
18:    | "rating"
19:    | "total_time_seconds"
20:    | "last_made"
21:    | "created_at"
22:    | "updated_at";
27:  "tags.id",
28:  "recipe_ingredient.food.id",
29:  "tools.id",
30:  "household_id",
31:  "user_id",
32:  "favorited_by.id",
33:  "rating",
34:  "total_time_seconds",
35:  "last_made",
62:    excluded.add("user_id");
63:    excluded.add("favorited_by.id");
66:  const fields: (FieldDefinition & { name: RecipeFilterFieldName })[] = [
68:      name: "recipe_category.id",
69:      label: i18n.t("category.categories"),
71:      icon: icons.categories,
74:      name: "tags.id",
75:      label: i18n.t("tag.tags"),
77:      icon: icons.tags,
````
</details>

**89. Bash** 
````
cd /work/mealie/frontend/app; ls pages/g/\[groupSlug\] pages/g/\[groupSlug\]/cookbooks; sed -n '/<script/,$p' pages/g/\[groupSlug\]/cookbooks/index.vue
````
<details><summary>result, 3256 chars</summary>

````
pages/g/[groupSlug]:
cookbooks
index.vue
r
recipes
shared

pages/g/[groupSlug]/cookbooks:
[slug].vue
index.vue
<script setup lang="ts">
import { VueDraggable } from "vue-draggable-plus";
import { useCookbookStore } from "~/composables/store/use-cookbook-store";
import { useHouseholdSelf } from "@/composables/use-households";
import CookbookEditor from "~/components/Domain/Cookbook/CookbookEditor.vue";
import type { CookBookCreate, CookBookOut } from "~/lib/api/types/cookbook";
import { useCookbookPreferences } from "~/composables/use-users/preferences";

definePageMeta({
  middleware: ["auth", "group-only"],
});

const dialogStates = reactive({
  create: false,
  edit: false,
  delete: false,
});

const i18n = useI18n();

// Set page title
useSeoMeta({
  title: i18n.t("cookbook.cookbooks"),
});

const auth = useMealieAuth();
const { store: allCookbooks, actions, updateAll } = useCookbookStore();

// Make a local reactive copy of myCookbooks
const myCookbooks = ref<CookBookOut[]>([]);
watch(
  allCookbooks,
  (cookbooks) => {
    myCookbooks.value
      = cookbooks?.filter(
        cookbook => cookbook.householdId === auth.user.value?.householdId,
      ).sort((a, b) => a.position - b.position) ?? [];
  },
  { immediate: true },
);

const { household } = useHouseholdSelf();
const cookbookPreferences = useCookbookPreferences();

// create
const createTargetKey = ref(0);
const createTarget = ref<CookBookOut | null>(null);
async function createCookbook() {
  const name = i18n.t("cookbook.household-cookbook-name", [
    household.value?.name || "",
    String((myCookbooks.value?.length ?? 0) + 1),
  ]) as string;

  const data = { name } as CookBookCreate;
  await actions.createOne(data).then((cookbook) => {
    if (!cookbook) {
      return;
    }

    myCookbooks.value.push(cookbook);
    createTarget.value = cookbook as CookBookOut;
    createTargetKey.value++;
  });
  dialogStates.create = true;
}

// edit
const editTarget = ref<CookBookOut | null>(null);
function editEventHandler(item: CookBookOut) {
  // edit a copy, so cancelling the dialog discards the changes
  editTarget.value = structuredClone(toRaw(item));
  dialogStates.edit = true;
}

// delete
const deleteTarget = ref<CookBookOut | null>(null);
function deleteEventHandler(item: CookBookOut) {
  deleteTarget.value = item;
  dialogStates.delete = true;
}
async function deleteCookbook() {
  if (!deleteTarget.value) {
    return;
  }
  await actions.deleteOne(deleteTarget.value.id);
  myCookbooks.val
... [756 more characters]
````
</details>

**90. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes/cookbooks-organizers; cat categories-tags-tools.md; cd /work/mealie/mealie; cat routes/organizers/controller_categories.py routes/organizers/controller_tags.py routes/organizers/controller_tools.py | grep -v "^from\|^import" ; grep -n "MAX_NAMES =" ../frontend/app/components/Domain/QueryFilterChip.vue
````
<details><summary>result, 25528 chars</summary>

````
# Organizers: categories, tags and tools

## Organizers belong to the group

Categories, tags and tools belong to the whole group.
Only whether a tool is on hand differs from household to household.

## A new kind of organizer can be merged from the start

A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
Duplicates appear in the first week, and retagging them by hand annoyed people.

## Categories, tags and tools

Keeping the organizers of a group and putting them on recipes.

### Managing organizers needs the organize permission

Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
Reading them does not.
Cookbooks do not need this permission.

### Organizer: a category, tag or tool of a group

A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
The slug is unique within the group for its kind; other groups may use the same names.
A tool also lists the households that own it.

### Creating and renaming an organizer

Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201.
A name whose slug the group already has for that kind gets 409.
Renaming changes the slug with the name.

### Looking up organizers and their recipes

The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes.
/empty lists those on no recipe.
/slug/{slug} answers with the organizer and its recipes, from all households of the group.

### Deleting an organizer keeps the recipes

Deleting a category, tag or tool takes it off every recipe; the recipes stay.

### Merging one organizer into another

POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first.
The same id twice gets 400, an id the group does not have 404.
Saved query filters that name the deleted one are not rewritten.

### Saving a recipe finds or creates its organizers in the group

When a recipe is saved, an organizer given by an id of the group is used.
Otherwise it is found by name ignoring case, then by slug, within the group, and created if neither matches.
An id or entry of another group is never attached.

### Import matches organizer names closely before creating them

W
... [23028 more characters]
````
</details>

**91. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/<script/,/<\/script>/p' components/Domain/Recipe/RecipeOrganizerPage.vue | grep -v "i18n\|import" | head -70; grep -n "canOrganize\|v-if" components/Domain/Recipe/RecipeOrganizerPage.vue | head; grep -rn "slice(0, *10)\|MAX_NAMES\|perPage.*10\|= 10" components/Domain/Group pages/group/data/*.vue composables 2>/dev/null | grep -v test | head; grep -n "def merge" -A30 ../../mealie/repos/repository_generic.py | head -40
````
<details><summary>result, 2474 chars</summary>

````
<script setup lang="ts" generic="T extends { id: string; name: string; slug: string; onHand?: boolean }">

const props = defineProps<{
  items: T[];
  icon: string;
  itemType: RecipeOrganizer;
}>();

const emit = defineEmits<{
  update: [item: T];
  delete: [id: string];
}>();

const state = reactive({
  // Search Options
  options: {
    ignoreLocation: true,
    shouldSort: true,
    threshold: 0.2,
    location: 0,
    distance: 20,
    findAllMatches: true,
    maxPatternLength: 32,
    minMatchCharLength: 1,
    keys: ["name"],
  },
});

const auth = useMealieAuth();
const route = useRoute();
const groupSlug = computed(() => route.params.groupSlug as string || auth.user?.value?.groupSlug || "");

// =================================================================
// Context Menu

const dialogs = ref({
  organizer: false,
  update: false,
  delete: false,
});

const presets = useContextPresets();

const translationKey = computed<string>(() => {
  const typeMap = {
    categories: "category.category",
    tags: "tag.tag",
    tools: "tool.tool",
    foods: "shopping-list.food",
    households: "household.household",
  };
  return typeMap[props.itemType] || "";
});

const deleteTarget = shallowRef<T | null>(null);
const updateTarget = ref<T | null>(null) as Ref<T | null>;

function confirmDelete(item: T) {
  deleteTarget.value = item;
  dialogs.value.delete = true;
}

function deleteOne() {
  if (!deleteTarget.value) {
    return;
  }

  emit("delete", deleteTarget.value.id);
}

2:  <div v-if="items">
9:      v-if="deleteTarget"
27:      v-if="updateTarget"
40:          v-if="itemType === Organizer.Tool"
87:        v-if="isTitle(key)"
101:            v-if="item"
pages/group/data/categories.vue:261:const DELETE_UNUSED_PREVIEW_LIMIT = 10;
pages/group/data/foods.vue:646:const DELETE_UNUSED_PREVIEW_LIMIT = 10;
pages/group/data/labels.vue:235:const DELETE_UNUSED_PREVIEW_LIMIT = 10;
pages/group/data/tags.vue:261:const DELETE_UNUSED_PREVIEW_LIMIT = 10;
pages/group/data/tools.vue:297:const DELETE_UNUSED_PREVIEW_LIMIT = 10;
composables/use-edit-dialog-recipes.ts:5:export const EDIT_DIALOG_RECIPES_PER_PAGE = 10;
composables/recipes/use-recipe-ingredients.ts:7:const FRAC_MIN_DENOM = 10;
composables/recipes/use-recipe-ingredients.ts:105:        const minVal = 10 ** -DECIMAL_PRECISION;
composables/recipes/use-unit-conversion.ts:79:  const power = 10 ** Math.floor(Math.log10(target));
composables/use-toast.ts:54:const ERROR_TIMEOUT = 10000;
````
</details>

**92. Bash** 
````
cd /work/mealie/mealie; grep -rn "def merge\b\|def merge(" -A28 repos/repository_organizers.py repos/repository_recipes.py 2>/dev/null | head -45; ls repos
````
<details><summary>result, 388 chars</summary>

````
__init__.py
_recipe_suggestions.py
_utils.py
all_repositories.py
public_visibility.py
repository_ai_provider.py
repository_cookbooks.py
repository_factory.py
repository_foods.py
repository_generic.py
repository_group.py
repository_household.py
repository_meal_plan_rules.py
repository_meals.py
repository_recipes.py
repository_shopping_list.py
repository_units.py
repository_users.py
seed
````
</details>

**93. Bash** 
````
cd /work/mealie/mealie; grep -rn "def merge\b\|def merge(" . | head; grep -n "def tools\b\|def tags\b\|def categories\b" -A3 repos/repository_factory.py
````
<details><summary>result, 1488 chars</summary>

````
./schema/_mealie/mealie_model.py:151:    def merge[T: BaseModel](self, src: T, replace_null=False):
./repos/repository_foods.py:132:    def merge(self, from_food: UUID4, to_food: UUID4) -> IngredientFoodOut | None:
./repos/repository_units.py:124:    def merge(self, from_unit: UUID4, to_unit: UUID4) -> IngredientUnitOut | None:
./repos/repository_factory.py:108:    def merge(self, from_category: UUID4, to_category: UUID4) -> CategoryOut | None:
./repos/repository_factory.py:149:    def merge(self, from_tag: UUID4, to_tag: UUID4) -> TagOut | None:
./repos/repository_factory.py:186:    def merge(self, from_tool: UUID4, to_tool: UUID4) -> ToolOut | None:
./repos/repository_factory.py:217:    def merge(self, from_label: UUID4, to_label: UUID4) -> MultiPurposeLabelOut | None:
./services/parser_services/parser_utils/unit_utils.py:117:    def merge(self, quantity_1: float, unit_1: str | Unit, quantity_2: float, unit_2: str | Unit) -> tuple[float, Unit]:
302:    def tools(self) -> RepositoryTools:
303-        return RepositoryTools(self.session, PK_ID, Tool, ToolOut, group_id=self.group_id)
304-
305-    @cached_property
--
312:    def categories(self) -> RepositoryCategories:
313-        return RepositoryCategories(self.session, PK_ID, Category, CategoryOut, group_id=self.group_id)
314-
315-    @cached_property
316:    def tags(self) -> RepositoryTags:
317-        return RepositoryTags(self.session, PK_ID, Tag, TagOut, group_id=self.group_id)
318-
319-    @cached_property
````
</details>

**94. Bash** 
````
cd /work/mealie/mealie; sed -n 95,215p repos/repository_factory.py
````
<details><summary>result, 4902 chars</summary>

````
        count_sq = (
            select(func.count(recipes_to_categories.c.recipe_id))
            .where(recipes_to_categories.c.category_id == Category.id)
            .correlate(Category)
            .scalar_subquery()
        )
        return q.options(with_expression(Category.recipe_count, count_sq))

    def get_empty(self) -> Sequence[Category]:
        stmt = select(Category).filter(~Category.recipes.any()).filter_by(**self._filter_builder())

        return self.session.execute(stmt).scalars().all()

    def merge(self, from_category: UUID4, to_category: UUID4) -> CategoryOut | None:
        already_in_to = select(recipes_to_categories.c.recipe_id).where(
            recipes_to_categories.c.category_id == to_category
        )

        try:
            self.session.execute(
                update(recipes_to_categories)
                .where(recipes_to_categories.c.category_id == from_category)
                .where(recipes_to_categories.c.recipe_id.not_in(already_in_to))
                .values(category_id=to_category)
            )
            self.session.execute(
                delete(recipes_to_categories).where(recipes_to_categories.c.category_id == from_category)
            )

            from_model = self._query_one(from_category)
            self.session.delete(from_model)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return self.get_one(to_category)


class RepositoryTags(GroupRepositoryGeneric[TagOut, Tag]):
    def _query(self, override_schema=None, with_options=True):
        q = super()._query(override_schema=override_schema, with_options=with_options)
        count_sq = (
            select(func.count(recipes_to_tags.c.recipe_id))
            .where(recipes_to_tags.c.tag_id == Tag.id)
            .correlate(Tag)
            .scalar_subquery()
        )
        return q.options(with_expression(Tag.recipe_count, count_sq))

    def get_empty(self) -> Sequence[Tag]:
        stmt = select(Tag).filter(~Tag.recipes.any()).filter_by(**self._filter_builder())
        return self.session.execute(stmt).scalars().all()

    def merge(self, from_tag: UUID4, to_tag: UUID4) -> TagOut | None:
        already_in_to = select(recipes_to_tags.c.recipe_id).where(recipes_to_tags.c.tag_id == to_tag)

        try:
            self.session.execute(
                update(recipes_to_tags)
                .where(recipes_to_tags.c.tag_id == from_tag)
                .where(
... [2402 more characters]
````
</details>

Recipes and organizers are done apart from imports. Next: households (members, preferences, webhooks and notifiers).


**95. Bash** 
````
cd /work/mealie/docs/product/cooking/households; cat general.md members-and-invitations.md preferences-and-profile.md; cd /work/mealie/mealie; cat routes/households/controller_household_self_service.py | grep -v "^from\|^import"; grep -n "class SetPermissions\|class UpdateHousehold\|class HouseholdStatistics\|class HouseholdUserSummary\|class HouseholdRecipeSummary" -A8 schema/household/*.py; grep -n "def statistics" -A30 repos/repository_household.py
````
<details><summary>result, 23333 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

## The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

## Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

## Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household.
A household that still has users cannot be deleted.
# Members and invitations

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

## A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.

## Members and permissions

Who belongs to a household and what each member may do.

### Household actions that need a permission are refused without the member's flag

A member has four permissions: manage household, manage, invite and organize.
In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
Without the permission the answer is 403 with a message.
Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.

### Listing the members of a household

GET /api/households/members lists the users of the requester's household and no othe
... [20833 more characters]
````
</details>

**96. Bash** 
````
cd /work/mealie/docs/product/cooking/households; cat webhooks-notifiers-actions.md; cd /work/mealie/mealie; cat routes/households/controller_webhooks.py routes/households/controller_group_notifications.py routes/households/controller_group_recipe_actions.py services/scheduler/tasks/post_webhooks.py | grep -v "^from\|^import"
````
<details><summary>result, 29709 chars</summary>

````
# Webhooks and notifiers

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
Redirects are followed, and every hop is checked against the blocked and allowed targets again.

## Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

## A test says whether it arrived

Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null.
An empty answer left people guessing whether their address was wrong.

## Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

## Managing recipe actions is for organizers

Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
Running an action from a recipe's menu needs no permission there.

## A test uses what is saved

Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.

## New integrations start enabled

A webhook or notifier created in the web app is enabled from the start.

## The checked address is the one connected to

A host name is refused if any address it resolves to is internal and not allowed, and the request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.

## A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

## A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

## The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the c
... [27209 more characters]
````
</details>

**97. Bash** 
````
cd /work/mealie/mealie/services/event_bus_service; ls; cat event_bus_listeners.py publisher.py event_bus_service.py | grep -v "^from\|^import"; grep -n "class \|options\b\|: bool = False\|: bool = True" ../../schema/household/group_events.py | head -60
````
<details><summary>result, 14989 chars</summary>

````
__init__.py
event_bus_listeners.py
event_bus_service.py
event_types.py
publisher.py





class EventListenerBase(ABC):
    _session: Session | None = None
    _repos: AllRepositories | None = None

    def __init__(self, group_id: UUID4, household_id: UUID4, publisher: PublisherLike) -> None:
        self.group_id = group_id
        self.household_id = household_id
        self.publisher = publisher
        self._session = None
        self._repos = None

    @abstractmethod
    def get_subscribers(self, event: Event) -> list:
        """Get a list of all subscribers to this event"""
        ...

    @abstractmethod
    def publish_to_subscribers(self, event: Event, subscribers: list) -> None:
        """Publishes the event to all subscribers"""
        ...

    @contextlib.contextmanager
    def ensure_session(self) -> Generator[Session]:
        """
        ensure_session ensures that a session is available for the caller by checking if a session
        was provided during construction, and if not, creating a new session with the `with_session`
        function and closing it when the context manager exits.

        This is _required_ when working with sessions inside an event bus listener where the listener
        may be constructed during a request where the session is provided by the request, but the when
        run as a scheduled task, the session is not provided and must be created.
        """
        if self._session is None:
            with session_context() as session:
                self._session = session
                yield self._session
        else:
            yield self._session

    @contextlib.contextmanager
    def ensure_repos(self, group_id: UUID4, household_id: UUID4) -> Generator[AllRepositories]:
        if self._repos is None:
            with self.ensure_session() as session:
                self._repos = AllRepositories(session, group_id=group_id, household_id=household_id)
                yield self._repos
        else:
            yield self._repos


class AppriseEventListener(EventListenerBase):
    def __init__(self, group_id: UUID4, household_id: UUID4) -> None:
        super().__init__(group_id, household_id, ApprisePublisher())

    def get_subscribers(self, event: Event) -> list[str]:
        with self.ensure_repos(self.group_id, self.household_id) as repos:
            notifiers = cast(
                list[GroupEventNotifierPrivate],
                repos.group_event_notifier.multi_query({"enabled": True}, over
... [12489 more characters]
````
</details>

Households checked (one more mismatch: how often webhooks are checked). Now imports.


**98. Bash** 
````
cd /work/mealie/frontend/app; grep -n "middleware" pages/household/*.vue pages/group/data.vue pages/group/data/recipe-actions.vue; grep -n "tooltip\|information" pages/household/members.vue | head -5; cd ../../docs/product/cooking/recipes/importing; cat general.md web-pages-and-pasted-input.md
````
<details><summary>result, 18380 chars</summary>

````
pages/household/index.vue:42:  middleware: ["auth", "can-manage-household-only"],
pages/household/members.vue:171:  middleware: ["auth"],
pages/household/notifiers.vue:203:  middleware: ["auth", "advanced-only", "can-manage-household-only"],
pages/household/webhooks.vue:77:  middleware: ["auth", "advanced-only", "can-manage-household-only"],
pages/group/data.vue:39:  middleware: ["auth", "can-organize-only"],
45:        <v-tooltip location="bottom">
46:          <template #activator="{ props: tooltipProps }">
47:            <v-icon v-bind="tooltipProps" size="small" class="ms-1">
48:              {{ $globals.icons.informationOutline }}
52:        </v-tooltip>
# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

## An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

## Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says.
The visibility that the source carries is never taken over.

## Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
The operator can allow hosts or networks, and can deny them; deny wins.
A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.

## An uploaded archive is bounded before it is unpacked

Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 M
... [15880 more characters]
````
</details>

**99. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes/importing; cat migrations-bulk-and-zip.md ingredient-parsing.md ai-imports-and-providers.md
````
<details><summary>result, 25039 chars</summary>

````
# Migrations and bulk imports

## A pasted Mealie export is imported as it is, not scraped

Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
All other pasted input is scraped.

Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.

## Migrations from other apps

Importing an export archive of another recipe app, and the reports that say what happened.

### An archive of another app is imported and answered with its report

A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
A recipe that fails gets a failure entry and the others are imported.
An archive that cannot be used ends in a report saying why.

### Importing again makes renamed copies with their own files

When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.

## A recipe is created from a Mealie export zip

When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
It is not a generic zip import.
An archive that is too large answers 413.

## A pasted Mealie export keeps the recipe's structure

A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.

## Bulk address import

A list of addresses is imported after the call has returned, with a report of the outcome.

### A report with no entries is a failure

A bulk import or migration that ends without a single entry, for example an empty list or an archive with no recipes, gets the status failure.

### Three addresses are re
... [22539 more characters]
````
</details>

**100. Bash** 
````
cd /work/mealie/mealie; ls services/migrations services/parser_services services/recipe/import_workflow/steps; sed -n '/^class/,$p' services/scraper/recipe_bulk_scraper.py 2>/dev/null | head -80; cat services/migrations/_migration_base.py | sed -n '/def _import_database\|def import_recipes_to_database/,+90p'
````
<details><summary>result, 7508 chars</summary>

````
services/migrations:
__init__.py
_migration_base.py
chowdown.py
cookn.py
copymethat.py
mealie_alpha.py
myrecipebox.py
nextcloud.py
paprika.py
plantoeat.py
recipekeeper.py
tandoor.py
utils

services/parser_services:
__init__.py
_base.py
brute
ingredient_parser.py
openai
parser_utils

services/recipe/import_workflow/steps:
__init__.py
build_recipe.py
compile_source.py
enrich_instructions.py
resolve_organizers.py
translate_recipe.py
class RecipeBulkScraperService(BaseService):
    report_entries: list[ReportEntryCreate]

    def __init__(self, service: RecipeService, repos: AllRepositories, group: GroupOut, translator: Translator) -> None:
        self.service = service
        self.repos = repos
        self.group = group
        self.report_entries = []
        self.translator = translator

        super().__init__()

    def get_report_id(self) -> UUID4:
        import_report = ReportCreate(
            name="Bulk Import",
            category=ReportCategory.bulk_import,
            status=ReportSummaryStatus.in_progress,
            group_id=self.group.id,
        )

        self.report = self.repos.group_reports.create(import_report)
        return self.report.id

    def _add_error_entry(self, message: str, exception: str = "") -> None:
        self.report_entries.append(
            ReportEntryCreate(
                report_id=self.report.id,
                success=False,
                message=message,
                exception=exception,
            )
        )

    def _save_all_entries(self) -> None:
        is_success = True
        is_failure = True

        new_entries: list[ReportEntryOut] = []
        for entry in self.report_entries:
            if is_failure and entry.success:
                is_failure = False

            if is_success and not entry.success:
                is_success = False

            new_entries.append(self.repos.group_report_entries.create(entry))

        if is_success:
            self.report.status = ReportSummaryStatus.success

        if is_failure:
            self.report.status = ReportSummaryStatus.failure

        if not is_success and not is_failure:
            self.report.status = ReportSummaryStatus.partial

        self.report.entries = new_entries
        self.repos.group_reports.update(self.report.id, self.report)

    async def scrape(self, urls: RecipeUrlBulkCreate) -> None:
        sem = asyncio.Semaphore(3)

        async def _do(url: str) -> RecipeDraft | None:
            async with sem:
     
... [5008 more characters]
````
</details>

**101. Bash** 
````
cd /work/mealie/mealie; grep -rn "100_000\|100000\|MAX_SOURCE\|MAX_PDF\|MAX_PAGE\|MIN_.*CHAR\|MAX_TAGS\|= 200\b\|SUBTITLE\|\[\"en\"\|2048\|quality=80\|_threshold.*= *[0-9]\|MAX_.*SIZE\|MAX_.*ENTRIES\|MAX_.*FILES\|5 \* 1024\*\*3\|1024\*\*3\|TIMEOUT *= \|_BUDGET\|RETRY\|MAX_WAIT" --include=*.py services pkgs/safehttp schema/openai 2>/dev/null | grep -v "tests\|^pkgs/img" | head -50
````
<details><summary>result, 3953 chars</summary>

````
services/recipe/document_text_extraction.py:17:MAX_PDF_IMAGES = 30
services/recipe/document_text_extraction.py:30:    """Raised when a PDF has more than MAX_PDF_IMAGES embedded images."""
services/recipe/document_text_extraction.py:58:    TooManyPdfImagesError if there are more than MAX_PDF_IMAGES embedded images.
services/recipe/document_text_extraction.py:65:            if len(images) >= MAX_PDF_IMAGES:
services/recipe/document_text_extraction.py:66:                raise TooManyPdfImagesError(f"PDF has more than {MAX_PDF_IMAGES} embedded images")
services/recipe/ai_recipe_service.py:140:                max_images=document_text_extraction.MAX_PDF_IMAGES,
services/recipe/recipe_service.py:47:MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
services/recipe/recipe_service.py:50:MAX_RECIPE_ZIP_ENTRIES = 100
services/recipe/recipe_service.py:311:                food_fuzzy_match_threshold=100,
services/recipe/recipe_service.py:312:                unit_fuzzy_match_threshold=100,
services/recipe/recipe_service.py:519:        Raises `ArchiveTooLargeError` when the archive is over `MAX_RECIPE_ZIP_SIZE` bytes or
services/recipe/recipe_service.py:520:        `MAX_RECIPE_ZIP_ENTRIES` files.
services/recipe/recipe_service.py:530:                bytes_left=MAX_RECIPE_ZIP_SIZE, entries_left=MAX_RECIPE_ZIP_ENTRIES, max_file_size=MAX_RECIPE_ZIP_SIZE
services/recipe/import_workflow/steps/resolve_organizers.py:12:MAX_INJECTED_TAGS = 200
services/migrations/cookn.py:78:        self.matcher = DataMatcher(self.db, food_fuzzy_match_threshold=95, unit_fuzzy_match_threshold=100)
services/migrations/cookn.py:102:                self.matcher = DataMatcher(self.db, food_fuzzy_match_threshold=95, unit_fuzzy_match_threshold=100)
services/migrations/cookn.py:125:                self.matcher = DataMatcher(self.db, food_fuzzy_match_threshold=95, unit_fuzzy_match_threshold=100)
services/migrations/cookn.py:361:        self.matcher = DataMatcher(self.db, food_fuzzy_match_threshold=95, unit_fuzzy_match_threshold=100)
services/migrations/utils/migration_helpers.py:49:MAX_EXTRACTED_ARCHIVE_SIZE = 5 * 1024**3
services/migrations/utils/migration_helpers.py:52:MAX_EXTRACTED_FILE_SIZE = 100 * 1024**2
services/migrations/utils/migration_helpers.py:55:MAX_ARCHIVE_ENTRIES = 100_000
services/migrations/utils/migration_helpers.py:61:        bytes_left=MAX_EXTRACTED_ARCHIVE_SIZE,
services/migrations/utils/migration_helpers.py:62:        entries_left=MAX_ARCHIVE_ENTRIES,
services/migrations/utils/migration_helpers.py
... [1453 more characters]
````
</details>

**102. Bash** 
````
cd /work/mealie/mealie; sed -n '/async def scrape(/,$p' services/scraper/recipe_bulk_scraper.py 2>/dev/null | sed -n 20,70p; ls services/scraper; cd ../frontend/app; grep -rn "confidence\|85\|0\.85\|startsWith(\"en\|locale.*en\b\|\"nlp\"\|\"brute\"" components/Domain/Recipe/RecipePage/RecipePageParts/RecipeParseDialog/*.vue composables/recipes/use-parse-ingredients-dialog.ts composables/use-users/preferences.ts 2>/dev/null | head -20; grep -rn "parseRecipe\|importKeywordsAsTags\|translateRecipe\|createNewOrganizers\|stayInEditMode\|importCategories" composables/use-users/preferences.ts | head; sed -n '/useRecipeCreatePreferences/,+22p' composables/use-users/preferences.ts
````
<details><summary>result, 4830 chars</summary>

````
        tasks = [_do(b.url) for b in urls.imports]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for b, recipe in zip(urls.imports, results, strict=True):
            if not recipe or isinstance(recipe, BaseException):
                continue

            if b.tags:
                recipe.tags = b.tags

            if b.categories:
                recipe.recipe_category = b.categories

            try:
                self.service.create_one(recipe)
            except Exception as e:
                self.service.logger.error(f"Failed to save recipe to database during bulk url import {b.url}")
                self.service.logger.exception(e)
                self._add_error_entry(f"Failed to save recipe to database during bulk url import {b.url}", str(e))
                continue

            self.report_entries.append(
                ReportEntryCreate(
                    report_id=self.report.id,
                    success=True,
                    message=f"Successfully imported recipe {recipe.name}",
                    exception="",
                )
            )

        self._save_all_entries()
__init__.py
cleaner.py
fetch.py
recipe_bulk_scraper.py
recipe_scraper.py
scraped_extras.py
scraper.py
scraper_strategies.py
components/Domain/Recipe/RecipePage/RecipePageParts/RecipeParseDialog/ParseDialogChangeParser.vue:55:const currentParser = defineModel<Parser>({ default: "nlp" });
components/Domain/Recipe/RecipePage/RecipePageParts/RecipeParseDialog/ParseDialogChangeParser.vue:61:    case "brute": return t("recipe.parser.brute-parser");
components/Domain/Recipe/RecipePage/RecipePageParts/RecipeParseDialog/ParseDialogParse.vue:20:        :color="(currentIng.confidence?.average || 0) < confidenceThreshold ? 'error' : 'success'"
components/Domain/Recipe/RecipePage/RecipePageParts/RecipeParseDialog/ParseDialogParse.vue:22:        {{ (currentIng.confidence?.average || 0) < confidenceThreshold ? $globals.icons.alert : $globals.icons.check }}
components/Domain/Recipe/RecipePage/RecipePageParts/RecipeParseDialog/ParseDialogParse.vue:28:        {{ $t("recipe.parser.confidence-score") }}: {{ currentIng.confidence ? asPercentage(currentIng.confidence?.average!) : "" }}
components/Domain/Recipe/RecipePage/RecipePageParts/RecipeParseDialog/ParseDialogParse.vue:114:  confidenceThreshold,
components/Domain/Recipe/RecipePage/RecipePageParts/RecipeParseDialog/ParseDialogReview.vue:81:    confidence: {},
composables/recipes/use-parse-in
... [2330 more characters]
````
</details>

Imports checked out. Next: meal plan.


**103. Bash** 
````
cd /work/mealie/docs/product/cooking/meal-plan; cat general.md entries-and-copies.md random-meals-and-rules.md feed-webhooks-and-history.md
````
<details><summary>result, 27621 chars</summary>

````
# Rules for the whole meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

## Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

## Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

## Malformed plan data is refused before anything changes

A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
This holds for adding and changing entries, random picks and reordering.

## Plan dates are calendar days without a time zone

An entry stores only a date.
Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.

## Only a person's request puts meals on the plan

No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
Meals that nobody had chosen were shopped for and cooked by mistake.

## A week entry is shown once

Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
Seven copies looked like seven meals to cook.

## An overview of the plan covers at most 92 days

A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
Requests over years of entries stalled small home servers.

## Removing and switching off happen at once

Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, with no confirmation and no undo.

## The planned scale goes where the meal goes

The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.

## A new meal is offered as dinner

Where a meal type has to be chosen for a new meal, in th
... [25121 more characters]
````
</details>

**104. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py | grep -v "^from\|^import"; grep -v "^from\|^import" schema/meal_plan/new_meal.py; cat repos/repository_meals.py | sed -n '/^class/,$p'; grep -v "^from\|^import" routes/households/controller_mealplan_ical.py; sed -n 100,215p services/household_services/mealplan_ical_service.py; grep -n "def get_rules" -A40 repos/repository_meal_plan_rules.py
````
<details><summary>result, 2070 chars</summary>

````
<persisted-output>
Output too large (34.7KB). Full output saved to: /root/.claude/projects/-work-mealie/79846530-f48c-42e2-a590-903e4ca28e41/tool-results/bjvk5diqs.txt

Preview (start and end):
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryType,
    RandomPlanEntryCreate,
)
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
[… 32.9KB omitted …]
11-        """
12-        Returns the rules that apply to a meal plan entry on `day` with `entry_type`: rules for that day,
13-        plus rules that apply to all days.
14-
15-        Pass `PlanRulesDay.unset` for entries that span a date range (e.g. a week) rather than falling on a
16-        specific weekday. Since `unset` only matches rules that apply to all days, weekday-specific rules
17-        are skipped; applying every weekday's rule to such an entry would combine unrelated rules into one
18-        overly strict filter.
19-        """
20-
21-        stmt = select(GroupMealPlanRules).filter(
22-            or_(
23-                GroupMealPlanRules.day == day,
24-                GroupMealPlanRules.day.is_(None),
25-                GroupMealPlanRules.day == PlanRulesDay.unset.value,
26-            ),
27-            or_(
28-                GroupMealPlanRules.entry_type == entry_type,
29-                GroupMealPlanRules.entry_type.is_(None),
30-                GroupMealPlanRules.entry_type == PlanRulesType.unset.value,
31-            ),
32-        )
33-
34-        if self.group_id:
35-            stmt = stmt.filter(GroupMealPlanRules.group_id == self.group_id)
36-        if self.household_id:
37-            stmt = stmt.filter(GroupMealPlanRules.household_id == self.household_id)
38-
39-        rules = self.session.execute(stmt).scalars().all()
40-
41-        return [self.schema.model_validate(x) for x in rules]
</persisted-output>
````
</details>

**105. Bash** 
````
cd /work/mealie/mealie; sed -n '/^router = /,$p' routes/households/controller_mealplan.py | sed -n 10,330p
````
<details><summary>result, 11466 chars</summary>

````
@controller(router)
class GroupMealplanController(BaseCrudController):
    @cached_property
    def repo(self) -> RepositoryMeals:
        return self.repos.meals

    @cached_property
    def group_recipes(self):
        # Entries may reference recipes from any household in the group, so the household-scoped repo is too narrow.
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def _require_group_recipe(self, recipe_id: UUID | None) -> None:
        if recipe_id is not None and self.group_recipes.get_one(recipe_id, "id") is None:
            raise not_found()

    def _translated_entry_type(self, entry_type) -> str:
        value = getattr(entry_type, "value", entry_type)
        return self.t(f"mealplan.entry-type.{value}", default=str(value))

    def _notification_message(self, operation: EventOperation, entry: PlanEntryOut) -> str:
        day_key, range_key = MEALPLAN_NOTIFICATION_KEYS[operation]
        return self.t(
            range_key if entry.end_date else day_key,
            date=entry.date,
            end_date=entry.end_date,
            entry_type=self._translated_entry_type(entry.entry_type),
        )

    def registered_exceptions(self, ex: type[Exception]) -> str:
        registered = {
            **mealie_registered_exceptions(self.translator),
        }
        return registered.get(ex, self.t("generic.server-error"))

    @cached_property
    def mixins(self):
        return HttpRepo[PlanEntryCreate, PlanEntryOut, PlanEntryUpdate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )

    def _get_random_recipes_from_mealplan(
        self, plan_date: date, entry_type: PlanEntryType, limit: int = 1, end_date: date | None = None
    ) -> list[RecipeOut]:
        """
        Gets rules for a mealplan and returns a list of random recipes based on the rules.
        May return zero recipes if no recipes match the filter criteria.

        Recipes from all households are included unless the rules specify a household filter.
        """

        # date range entries (e.g. a week) aren't on a specific weekday, so only rules for all days apply to them
        day = PlanRulesDay.unset if end_date else PlanRulesDay.from_date(plan_date)
        rules = self.repos.group_meal_plan_rules.get_rules(day, entry_type.value)
        cross_household_recipes = get_repositories(
            self.session, group_id=self.group_id, household_id=None
        ).re
... [8966 more characters]
````
</details>

**106. Bash** 
````
cd /work/mealie/mealie; grep -v "^from\|^import\|^$\|\"\"\"" schema/meal_plan/new_meal.py; sed -n '/^class/,$p' repos/repository_meals.py | grep -v '^\s*$'
````
<details><summary>result, 14439 chars</summary>

````
class PlanEntryType(StrEnum):
    breakfast = "breakfast"
    lunch = "lunch"
    dinner = "dinner"
    side = "side"
    snack = "snack"
    drink = "drink"
    dessert = "dessert"
WEEK_ENTRY_LENGTH = timedelta(days=6)
def validate_end_date(value: date | None, info: ValidationInfo) -> date | None:
    start = info.data.get("date")
    if value is not None and start is not None and value != start + WEEK_ENTRY_LENGTH:
        raise ValueError(f"`end_date` must be empty or {WEEK_ENTRY_LENGTH.days} days after `date`")
    return value
class RandomPlanEntryCreate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_type: PlanEntryType = PlanEntryType.dinner
    _validate_end_date = field_validator("end_date")(validate_end_date)
class PlanEntryReorderUpdate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_ids: list[int]
    _validate_end_date = field_validator("end_date")(validate_end_date)
MAX_COPY_RANGE_DAYS = 31
class PlanEntryCopyMode(StrEnum):
    append = "append"
    replace = "replace"  # type: ignore[assignment]  # shadows `str.replace`, which is never needed here
    skip = "skip"
class PlanEntryCopyCreate(MealieModel):
    start_date: date
    end_date: date
    target_start_date: date
    mode: PlanEntryCopyMode = PlanEntryCopyMode.append
    @model_validator(mode="after")
    def validate_range(self):
        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_COPY_RANGE_DAYS):
            raise ValueError(f"at most {MAX_COPY_RANGE_DAYS} days can be copied at once")
        # a week entry on the last target day ends `WEEK_ENTRY_LENGTH` after it
        if date.max - self.target_start_date < length + WEEK_ENTRY_LENGTH:
            raise ValueError("`target_start_date` is too late for the copied range")
        return self
class PlanEntryCreate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_type: PlanEntryType = PlanEntryType.breakfast
    title: str = ""
    text: str = ""
    recipe_id: Annotated[UUID | None, Field(validate_default=True)] = None
    recipe_scale: Annotated[float, Field(gt=0)] = 1.0
    @field_validator("recipe_id")
    @classmethod
    def id_or_title(cls, value, info: ValidationInfo):
        if bool(value) is False and bool(info.data["title"]) is False:
            raise ValueError(f"`recipe_id={value}
... [11939 more characters]
````
</details>

**107. Bash** 
````
cd /work/mealie/mealie; grep -v "^from\|^import\|^$" routes/households/controller_mealplan_ical.py; sed -n 100,215p services/household_services/mealplan_ical_service.py; grep -rn "timedelta(days=90)\|days=90" . 
````
<details><summary>result, 6814 chars</summary>

````
router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
# the feed is public, so it can't share the controller's router
public_router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
@controller(router)
class MealplanICalController(BaseUserController):
    def _get_token(self) -> MealPlanICalTokenOut:
        prefs = self.repos.household_preferences.get_one(
            self.household_id, key="household_id", override_schema=MealPlanICalTokenOut
        )
        if not prefs:
            raise not_found("Household not found")
        return prefs
    def _set_token(self, token: str | None) -> MealPlanICalTokenOut:
        self.repos.household_preferences.update(self.household_id, {"mealplan_ical_token": token})
        return self._get_token()
    @router.get("", response_model=MealPlanICalTokenOut)
    def get_ical_token(self):
        """Returns the token for the household's meal plan iCal feed, or null if the feed is disabled"""
        return self._get_token()
    @router.post("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def create_ical_token(self):
        """Enables the meal plan iCal feed, replacing any existing token so old feed URLs stop working"""
        return self._set_token(url_safe_token())
    @router.delete("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def delete_ical_token(self):
        """Disables the meal plan iCal feed"""
        return self._set_token(None)
@public_router.get("/{token}", response_class=Response)
def get_mealplan_ical_feed(
    token: str,
    query: Annotated[MealPlanICalQuery, Query()],
    session: Session = Depends(generate_session),
    translator: Translator = Depends(get_locale_provider),
) -> Response:
    """
    Public iCal feed of the household's meal plan. No authentication is required;
    access is controlled by the secret token in the URL.
    """
    if query.lang:
        translator = get_locale_provider(query.lang)
    feed = MealPlanICalService(session, translator).get_feed(token, query)
    if feed is None:
        raise not_found("Calendar not found")
    return Response(
        content=feed,
        media_type="text/calendar",
        headers={"Content-Disposition": 'inline; filename="mealplan.ics"', "Cache-Control": "no-cache"},
    )
    for char in line:
        char_len = len(char.encode("utf-8"))
        # continuation lines start wit
... [4314 more characters]
````
</details>

**108. Bash** 
````
cd /work/mealie/mealie; grep -rn "FEED_HISTORY_DAYS =\|REFRESH_INTERVAL =" . ; grep -v "^from\|^import\|^$" routes/households/controller_mealplan_rules.py | head -60; cd ../frontend/app; ls pages/household/mealplan pages/household/mealplan/planner components/Domain/Household components/Domain/Mealplan
````
<details><summary>result, 2180 chars</summary>

````
./services/household_services/mealplan_ical_service.py:20:REFRESH_INTERVAL = "PT1H"
./services/household_services/mealplan_ical_service.py:22:FEED_HISTORY_DAYS = 90
router = UserAPIRouter(prefix="/households/mealplans/rules", tags=["Households: Meal Plan Rules"])
@controller(router)
class GroupMealplanConfigController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.group_meal_plan_rules
    @cached_property
    def mixins(self):
        return HttpRepo[PlanRulesCreate, PlanRulesOut, PlanRulesOut](self.repo, self.logger)
    @router.get("", response_model=PlanRulesPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=PlanRulesOut,
        )
        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response
    @router.post("", response_model=PlanRulesOut, status_code=201)
    def create_one(self, data: PlanRulesCreate):
        save = mapper.cast(data, PlanRulesSave, group_id=self.group.id, household_id=self.household.id)
        return self.mixins.create_one(save)
    @router.get("/{item_id}", response_model=PlanRulesOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)
    @router.put("/{item_id}", response_model=PlanRulesOut)
    def update_one(self, item_id: UUID4, data: PlanRulesCreate):
        return self.mixins.update_one(data, item_id)
    @router.delete("/{item_id}", response_model=PlanRulesOut)
    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)  # type: ignore
components/Domain/Household:
GroupMealPlanCalendarDialog.vue
GroupMealPlanEntryDialog.vue
GroupMealPlanRuleForm.vue
GroupWebhookEditor.vue
HouseholdPreferencesEditor.vue

components/Domain/Mealplan:
MealPlanAddRecipeDialog.vue
MealPlanDatePicker.vue
MealPlanDay.vue
MealPlanDayHeader.vue
MealPlanLayout.test.ts
MealPlanLayout.vue
MealPlanNoteMenu.vue
MealPlanScaleControl.test.ts
MealPlanScaleControl.vue

pages/household/mealplan:
planner
planner.vue
settings.vue

pages/household/mealplan/planner:
edit.vue
view.vue
````
</details>

**109. Bash** 
````
cd /work/mealie/docs/product/cooking/meal-plan; cat planner-pages.md; cd /work/mealie/frontend/app; sed -n '/<script/,$p' pages/household/mealplan/planner.vue | grep -v "^import" | head -80
````
<details><summary>result, 14927 chars</summary>

````
# Planner pages

## The planner shows what the server holds

After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.

## Failed changes are reported with the server's message

When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate.
A failed write without a message shows a generic failure notice.

## Planner page: the plan over a range of dates

Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".

### Planner view choices are remembered in the browser

The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage.
They are not saved on the server, so another browser or device starts from the defaults.

### Weeks and calendars start on the household's first day

Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set.
Opening the planner reads the household preference again, so a change made elsewhere takes effect.

### Weeks stand apart from days

A week's section spans the full width above its days, with a tinted background and a heading giving its first and last date, and its meals sit side by side.

Why: A week spans the full row, so its meals are laid out side by side instead of in one long column, and the tint makes the week read as one block apart from the days.

### Pages show the saved order as it is

The planner never re-sorts meals by meal type: what is shown is the order stored for the day or week.

Why: Headings must never change the saved meal order.

### Weeks and Days modes

A toggle switches between Weeks, the default, and Days.
Weeks mode shows whole weeks with a section for each week's meals; Days mode shows any range of days and leaves out meals planned for a week.

### Default range on opening

Without dates in the address, Weeks mode shows the current week and Days mode shows today and the 6 days after, with nothing in the past.
Switching the mode throws away the chosen range and returns to that mode's default.

### Changing the default range

The date range menu has number fields for how many days or weeks to show (at least 1; weeks include the current one) and how many past ones (at least 0), matching the current m
... [12427 more characters]
````
</details>

**110. Bash** 
````
cd /work/mealie/frontend/app; grep -rn "400\b\|250\b\|300\b\|perPage\|\b40\b\|\b20\b\|delay\|debounce\|toFixed\|maximumFractionDigits\|subMonths\|addMonths\|disabled=\"" pages/household/mealplan components/Domain/Mealplan components/Domain/Household/GroupMealPlanEntryDialog.vue composables/use-mealplan-scale.ts | grep -v test | head -40; grep -rn "\"breakfast\"\|\"side\"\|\"dessert\"\|entryType: \"\|addRandom\|randomMeal" pages/household/mealplan/planner/edit.vue | head -20; grep -n "scale\|<= 1\|Math" components/Domain/Mealplan/MealPlanScaleControl.vue | head
````
<details><summary>result, 2172 chars</summary>

````
pages/household/mealplan/settings.vue:37:          :disabled="!createData.queryFilterString"
pages/household/mealplan/settings.vue:92:                    :disabled="!allRules[idx].queryFilterString"
pages/household/mealplan/planner/edit.vue:17:            :delay="250"
pages/household/mealplan/planner/edit.vue:18:            :delay-on-touch-only="true"
pages/household/mealplan/planner/edit.vue:99:                    {{ $n(mealplan.recipeScale ?? 1, { maximumFractionDigits: 2 }) }}x
components/Domain/Mealplan/MealPlanDatePicker.vue:16:        <v-btn :disabled="disabled.includes('prev-month')" :icon="$globals.icons.chevronLeft" flat density="comfortable" @click="prevMonth" />
components/Domain/Mealplan/MealPlanDatePicker.vue:25:        <v-btn :disabled="disabled.includes('next-month')" :icon="$globals.icons.chevronRight" flat density="comfortable" @click="nextMonth" />
components/Domain/Mealplan/MealPlanDatePicker.vue:32:import { addMonths, format, isDate } from "date-fns";
components/Domain/Mealplan/MealPlanDatePicker.vue:45:  start: addMonths(target.value, -1),
components/Domain/Mealplan/MealPlanDatePicker.vue:46:  end: addMonths(target.value, 2),
components/Domain/Household/GroupMealPlanEntryDialog.vue:7:    :submit-disabled="submitDisabled"
components/Domain/Household/GroupMealPlanEntryDialog.vue:107:                :disabled="!applicableRuleFilter"
composables/use-mealplan-scale.ts:3:export const MEALPLAN_SCALE_SAVE_DELAY_MS = 400;
composables/use-mealplan-scale.ts:8: * Changes are saved through `save` once the scale has been left alone for `delay` ms, so stepping
composables/use-mealplan-scale.ts:14:  delay = MEALPLAN_SCALE_SAVE_DELAY_MS,
composables/use-mealplan-scale.ts:34:  /** Saves a pending change immediately instead of waiting out the delay. */
composables/use-mealplan-scale.ts:48:      saveTimer = setTimeout(saveNow, delay);
composables/use-mealplan-scale.ts:59:  // don't lose an edit when the control goes away before the delay has passed (e.g. navigating away)
3:    v-model="scale"
5:    edit-scale
12:import { useMealPlanScale } from "~/composables/use-mealplan-scale";
20:const { scale, recipeServings } = useMealPlanScale(
````
</details>

Meal plan matches apart from what I already noted. Now foods/units/labels and shopping lists.


**111. Bash** 
````
cd /work/mealie/docs/product/cooking; cat foods-units-labels/general.md foods-units-labels/matching-and-measures.md foods-units-labels/merging-and-seeding.md foods-units-labels/stored-data-and-api.md
````
<details><summary>result, 22559 chars</summary>

````
# Rules for all of foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
Reading them needs no such permission.
This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595.
Only people choose colours.

## Plurals are never guessed

The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
Guesses like 'tomatos' showed up on shopping lists.
# Matching and measures

## Matching ignores case and extra spaces

Every lookup of a food, unit or alias by written name that is added from now on ignores upper and lower case, leading and trailing spaces and repeated spaces.
A stray space used to create a second food.

## Free text becomes a food only on an exact match

Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.

Why: Typed text must not be turned into a different food without the person choosing it.

## Matching written names

The product finds the group's food or unit behind a piece of text, for parsing, imports and shopping items.

### Names are matched in a normalized form

Matching text to a food or unit ignores accents (letters are transliterated), case, surrounding spaces and punctuation other than quote marks, and compares at most 255 characters.

### How close is close enough depends on the use

An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.

Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.

### Thresholds when parsing ingredients

Parsing an ingredient line accepts a food from a similarity of 85 out of 100 and a unit fro
... [20059 more characters]
````
</details>

**112. Bash** 
````
cd /work/mealie/mealie; cat routes/unit_and_foods/foods.py routes/unit_and_foods/units.py routes/groups/controller_labels.py routes/groups/controller_seeder.py | grep -v "^from\|^import\|^$\|\"\"\""; sed -n '/def merge/,+45p' repos/repository_foods.py; sed -n '/def merge/,+40p' repos/repository_units.py; grep -v "^from\|^import\|^$" services/seeder/seeder_service.py; grep -v "^from\|^import\|^$" repos/seed/seeders.py | head -120
````
<details><summary>result, 18157 chars</summary>

````
    IngredientFoodCreate,
    IngredientFoodMerge,
    IngredientFoodOut,
    IngredientFoodPagination,
    IngredientFoodSave,
)
router = APIRouter(prefix="/foods", tags=["Recipes: Foods"], route_class=MealieCrudRoute)
@controller(router)
class IngredientFoodsController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.ingredient_foods
    @cached_property
    def mixins(self):
        return HttpRepo[IngredientFoodSave, IngredientFoodOut, IngredientFoodCreate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )
    @router.get("", response_model=IngredientFoodPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery), search: str | None = None):
        response = self.repo.page_all(
            pagination=q,
            override=IngredientFoodOut,
            search=search,
        )
        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response
    @router.post("", response_model=IngredientFoodOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def create_one(self, data: IngredientFoodCreate):
        save_data = mapper.cast(data, IngredientFoodSave, group_id=self.group_id)
        return self.mixins.create_one(save_data)
    @router.get("/empty", response_model=list[IngredientFoodOut])
    def get_all_empty(self):
        return self.repo.get_empty()
    @router.put("/merge", response_model=SuccessResponse, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def merge_one(self, data: IngredientFoodMerge):
        try:
            self.repo.merge(data.from_food, data.to_food)
            return SuccessResponse.respond("Successfully merged foods")
        except Exception as e:
            self.logger.error(e)
            raise HTTPException(500, "Failed to merge foods") from e
    @router.get("/{item_id}", response_model=IngredientFoodOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)
    @router.put("/{item_id}", response_model=IngredientFoodOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def update_one(self, item_id: UUID4, data: IngredientFoodCreate):
        data = mapper.cast(data, IngredientFoodSave, group_id=self.group_id)
        return self.mixins.update_one(data, item_id)
    @router.delete("/{item_id}", response_model=IngredientFoodOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def delete_one(self, item_id: UUID4):
        re
... [15657 more characters]
````
</details>

**113. Bash** 
````
cd /work/mealie/mealie; python3 -I -c "
import json
u=json.load(open('repos/seed/resources/units/locales/en-US.json'));f=json.load(open('repos/seed/resources/foods/locales/en-US.json'))
print(len(u),len(f),sum(len(v['foods']) for v in f.values()))"; grep -rn "#959595" db schema services | head -4; grep -rn "= 80\b\|threshold=80\|SIMILARITY\|fuzzy_match_threshold=80\|80)" services/household_services/shopping_lists.py services/group_services/labels_service.py services/parser_services/_base.py services/matching.py; grep -rn "teaspoon\|fluid_ounce\|1 / 6\|1/6\|centiliter\|milligram" schema/recipe/recipe_ingredient.py repos/repository_units.py services/parser_services/parser_utils/unit_utils.py | head -30; sed -n '/def find_match/,$p' services/matching.py
````
<details><summary>result, 1322 chars</summary>

````
30 20 580
schema/labels/multi_purpose_label.py:14:    color: str = "#959595"
services/household_services/shopping_lists.py:40:    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
schema/recipe/recipe_ingredient.py:46:    FLUID_OUNCE = "fluid_ounce"
repos/repository_units.py:63:                case "teaspoon":
repos/repository_units.py:64:                    data["standard_quantity"] = 1 / 6
repos/repository_units.py:87:                case "centiliter":
repos/repository_units.py:108:                case "milligram":
services/parser_services/parser_utils/unit_utils.py:53:        FL_OUNCE = self.ureg("fluid_ounce")
services/parser_services/parser_utils/unit_utils.py:148:    # pre-process units to account for ounce -> fluid_ounce conversion
def find_match[T: BaseModel](match_value: str, *, store_map: dict[str, T], fuzzy_match_threshold: int = 0) -> T | None:
    """Looks up a value in a store, falling back to the closest fuzzy match above the threshold."""

    # check for literal matches
    if match_value in store_map:
        return store_map[match_value]

    # fuzzy match against the store
    fuzz_result = process.extractOne(
        match_value, store_map.keys(), scorer=fuzz.ratio, score_cutoff=fuzzy_match_threshold
    )
    if fuzz_result is None:
        return None

    return store_map[fuzz_result[0]]
````
</details>

**114. Bash** 
````
cd /work/mealie/docs/product/cooking; cat foods-units-labels/data-pages-and-pickers.md shopping-lists/general.md shopping-lists/lists-and-items.md
````
<details><summary>result, 2128 chars</summary>

````
<persisted-output>
Output too large (30.1KB). Full output saved to: /root/.claude/projects/-work-mealie/79846530-f48c-42e2-a590-903e4ca28e41/tool-results/b53ac12ep.txt

Preview (first 2KB):
# Data pages and pickers

## Data management is only offered to organizers

The Data Management menu entry is shown only to users with the organize permission, and anyone else who opens one of its pages is sent to the home page.

## Create buttons in pickers are not hidden by permission

The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.

## Picker search ranks matches the same way

The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases.
Exact matches come first, then names starting with the text, then word starts, then other contains-matches, then typo-tolerant ones.

## Destructive actions on the data pages ask first

Deleting one entry, deleting a selection and deleting unused entries each open a red Confirm dialog, and nothing is removed until it is confirmed.

Why: Deletion removes data that recipes and shopping lists may point to.

## Aliases and substitutions are saved with the edit

The alias and substitution windows only hand their result to the open edit dialog; it is stored when that dialog is confirmed and dropped when it is cancelled.

Why: Cancelling an edit should leave the food or unit as it was, including what was changed in its sub-windows.

## Data pages for foods, units and labels

The Data Management area has a page each for foods, units and labels, chosen from a drop-down at the top, with a table and buttons to create, edit, delete and combine entries.

### The tables sort, search and page

The foods, units and labels tables are sorted by name at first, show 15 rows per page and have a search box above them.
Every row has Edit and Delete buttons.

### A name is required to save

...
</persisted-output>
````
</details>

**115. Bash** 
````
cd /work/mealie/docs/product/cooking/shopping-lists; cat recipes-on-lists.md web-app-pages.md
````
<details><summary>result, 17818 chars</summary>

````
# Shopping for recipes

## Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its records from lists and items; the items stay.

## Adding recipes in detail

POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.

### On hand is judged by the list's household

Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

### All recipes are checked before adding

If one recipe in the request is unknown or of another group, the whole request answers 404 and none of the recipes is added.

### Adding a recipe answers with the list

The add call answers 200 with the updated list, not with the created and updated items; those are only announced to the household's notifiers.

### Named ingredients are taken as sent

In
... [15318 more characters]
````
</details>

**116. Bash** 
````
cd /work/mealie/mealie; cat services/household_services/shopping_lists.py | sed -n 30,330p
````
<details><summary>result, 13645 chars</summary>

````
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
        if item.unit:
            return item.unit
        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None

    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
        """Check to see if this item can be merged with another item"""

        if any(
            [
                item1.checked,
                item2.checked,
                item1.food_id != item2.food_id,
            ]
        ):
            return False

        # check if units match or if they're compatable
        if item1.unit_id != item2.unit_id:
            item1_unit = self._unit_of(item1)
            item2_unit = self._unit_of(item2)
            if not (item1_unit and item1_unit.standard_unit):
                return False
            if not (item2_unit and item2_unit.standard_unit):
                return False

            uc = UnitConverter()
            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
                return False

        # if foods match, we can merge, otherwise compare the notes
        return bool(item1.food_id) or item1.note == item2.note

    @staticmethod
    def _convert_recipe_quantities(
        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
        from_unit: IngredientUnitOut | IngredientUnitCreate,
        to_unit: IngredientUnitOut | IngredientUnitCreate,
    ) -> None:
        """Express the item's recipe quantities in `to_unit`, so th
... [11145 more characters]
````
</details>

**117. Bash** 
````
cd /work/mealie/mealie; sed -n 330,760p services/household_services/shopping_lists.py
````
<details><summary>result, 16284 chars</summary>

````
                    continue

                updated_existing_item = self.merge_items(create_item, existing_item).cast(
                    ShoppingListItemUpdateBulk, id=existing_item.id
                )
                update_items.append(updated_existing_item.cast(ShoppingListItemUpdateBulk, id=existing_item.id))
                merged = True
                break

            if merged or create_item.quantity < 0:
                continue

            # create the item
            if auto_find_labels:
                create_item.label_id = self.find_matching_label(create_item)

            filtered_create_items.append(create_item)

        created_items = self.list_items.create_many(filtered_create_items) if filtered_create_items else []
        updated_items = self.list_items.update_many(update_items) if update_items else []

        for list_id in {item.shopping_list_id for item in created_items + updated_items}:
            self.remove_unused_recipe_references(list_id)

        return ShoppingListItemsCollectionOut(
            created_items=created_items, updated_items=updated_items, deleted_items=[]
        )

    def bulk_update_items(self, update_items: list[ShoppingListItemUpdateBulk]) -> ShoppingListItemsCollectionOut:
        # Items are household-scoped, but the target list in the body is not, so it is checked separately.
        self._require_lists_in_scope(item.shopping_list_id for item in update_items)

        self.keep_omitted_recipe_references(update_items)
        recipe_ids_to_restore = self.get_recipe_ids_to_restore(update_items)

        # consolidate items to be created
        consolidated_update_items: list[ShoppingListItemUpdateBulk] = []
        delete_items: set[UUID4] = set()
        seen_update_ids: set[UUID4] = set()
        for update_item in update_items:
            # if the same item appears multiple times in one request, ignore all but the first instance
            if update_item.id in seen_update_ids:
                continue

            seen_update_ids.add(update_item.id)

            merged = False
            for i, filtered_item in enumerate(consolidated_update_items):
                if not self.can_merge(update_item, filtered_item):
                    continue

                consolidated_update_items[i] = self.merge_items(update_item, filtered_item).cast(
                    ShoppingListItemUpdateBulk, id=filtered_item.id
                )
                delete_items.add(update_item.id)
                
... [13784 more characters]
````
</details>

**118. Bash** 
````
cd /work/mealie/mealie; grep -v "^from\|^import\|^$\|^ *\"\"\"" routes/households/controller_shopping_lists.py | sed -n 20,330p
````
<details><summary>result, 11297 chars</summary>

````
    EventShoppingListItemBulkData,
    EventTypes,
)
item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])
def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    if items_collection.created_items:
        items_by_list_id = {}
        for item in items_collection.created_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)
        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.create,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )
    if items_collection.updated_items:
        items_by_list_id = {}
        for item in items_collection.updated_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)
        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.update,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )
    if items_collection.deleted_items:
        items_by_list_id = {}
        for item in items_collection.deleted_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)
        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.delete,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[it
... [8797 more characters]
````
</details>

**119. Bash** 
````
cd /work/mealie/mealie; sed -n 55,120p repos/repository_units.py; cd ../frontend/app; grep -rn "5000\|5 \* 1000\|5 \* 60\|\b4000\b\|\b500\b\|threshold.*50\|> 50\|>= 50\|> 20\|MIN_ITEMS\|timeout: \|idle" composables/shopping-list-page components/Domain/ShoppingList pages/shopping-lists 2>/dev/null | grep -v test | head -30; ls pages/shopping-lists composables/shopping-list-page composables/shopping-list-page/sub-composables 2>/dev/null
````
<details><summary>result, 4549 chars</summary>

````
            if not (val and isinstance(val, str)):
                continue

            standardized_unit_key = self.standardized_unit_map.get(val.strip().lower())
            if not standardized_unit_key:
                continue

            match standardized_unit_key:
                case "teaspoon":
                    data["standard_quantity"] = 1 / 6
                    data["standard_unit"] = StandardizedUnitType.FLUID_OUNCE
                case "tablespoon":
                    data["standard_quantity"] = 1 / 2
                    data["standard_unit"] = StandardizedUnitType.FLUID_OUNCE
                case "cup":
                    data["standard_quantity"] = 1
                    data["standard_unit"] = StandardizedUnitType.CUP
                case "fluid-ounce":
                    data["standard_quantity"] = 1
                    data["standard_unit"] = StandardizedUnitType.FLUID_OUNCE
                case "pint":
                    data["standard_quantity"] = 2
                    data["standard_unit"] = StandardizedUnitType.CUP
                case "quart":
                    data["standard_quantity"] = 4
                    data["standard_unit"] = StandardizedUnitType.CUP
                case "gallon":
                    data["standard_quantity"] = 16
                    data["standard_unit"] = StandardizedUnitType.CUP
                case "milliliter":
                    data["standard_quantity"] = 1
                    data["standard_unit"] = StandardizedUnitType.MILLILITER
                case "centiliter":
                    data["standard_quantity"] = 10
                    data["standard_unit"] = StandardizedUnitType.MILLILITER
                case "deciliter":
                    data["standard_quantity"] = 100
                    data["standard_unit"] = StandardizedUnitType.MILLILITER
                case "liter":
                    data["standard_quantity"] = 1
                    data["standard_unit"] = StandardizedUnitType.LITER
                case "pound":
                    data["standard_quantity"] = 1
                    data["standard_unit"] = StandardizedUnitType.POUND
                case "ounce":
                    data["standard_quantity"] = 1
                    data["standard_unit"] = StandardizedUnitType.OUNCE
                case "gram":
                    data["standard_quantity"] = 1
                    data["standard_unit"] = StandardizedUnitType.GRAM
                case "kilogram":
                  
... [2049 more characters]
````
</details>

**120. Bash** 
````
cd /work/mealie/docs/product/cooking/shopping-lists; cat lists-and-items.md
````
<details><summary>result, 14436 chars</summary>

````
# Lists and items

## Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

## A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

## Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

## Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

## New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
People lost new entries in the middle of a list they had sorted.

## One call takes at most 100 items

Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
A very large paste once left the app hanging in the shop.

## Checking says the state it wants

Every further call that checks items takes checked as true or false and never flips the current state.
Two people tapping the same item unchecked it again.

## A moved item arrives as it was

Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
People had to retype details that got lost on the way.

## A household has at most 50 shopping lists

Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
Forgotten lists made the right one hard to find.

## A label order is sent complete

Every further way of setting a list's label order takes the ids of all labels of the list, each exactly once; a missing, repeated or unknown one is refused with 422 and the order stays.
Partial updates left two labels on the same positi
... [11936 more characters]
````
</details>

**121. Bash** 
````
cd /work/mealie/mealie; sed -n '/^class ShoppingListItemBase/,/^class ShoppingListItemOut/p' schema/household/group_shopping_list.py; grep -n "def merge_quantity_and_unit" -A30 services/parser_services/parser_utils/unit_utils.py; grep -n "food_id\|label" db/models/household/shopping_list.py | head -20
````
<details><summary>result, 3839 chars</summary>

````
class ShoppingListItemBase(RecipeIngredientBase):
    shopping_list_id: UUID4
    checked: bool = False
    position: int = 0

    quantity: float = 1

    food_id: UUID4 | None = None
    label_id: UUID4 | None = None
    unit_id: UUID4 | None = None

    extras: dict | None = {}

    @field_validator("extras", mode="before")
    def convert_extras_to_dict(cls, v):
        if isinstance(v, dict):
            return v

        return {x.key_name: x.value for x in v} if v else {}


class ShoppingListItemCreate(ShoppingListItemBase):
    id: UUID4 | None = None
    """The unique id of the item to create. If not supplied, one will be generated."""
    recipe_references: list[ShoppingListItemRecipeRefCreate] = []

    @field_validator("id", mode="before")
    def validate_id(cls, v):
        v = v or None
        if not v or isinstance(v, UUID):
            return v

        try:
            return UUID(v)
        except Exception:
            return None


class ShoppingListItemUpdate(ShoppingListItemBase):
    recipe_references: list[ShoppingListItemRecipeRefCreate | ShoppingListItemRecipeRefUpdate] = []


class ShoppingListItemUpdateBulk(ShoppingListItemUpdate):
    """Only used for bulk update operations where the shopping list item id isn't already supplied"""

    id: UUID4


class ShoppingListItemOut(ShoppingListItemBase, MealieOutModel):
131:def merge_quantity_and_unit[T: IngredientUnitCreate](
132-    qty_1: float, unit_1: T, qty_2: float, unit_2: T
133-) -> tuple[float, T]:
134-    """
135-    Merge a quantity and unit.
136-
137-    Returns tuple[quantity, unit]
138-    """
139-
140-    if not (unit_1.standard_quantity and unit_1.standard_unit and unit_2.standard_quantity and unit_2.standard_unit):
141-        raise ValueError("Both units must contain standardized unit data")
142-
143-    PINT_UNIT_1_TXT = "_mealie_unit_1"
144-    PINT_UNIT_2_TXT = "_mealie_unit_2"
145-
146-    uc = UnitConverter(private_registry=True)
147-
148-    # pre-process units to account for ounce -> fluid_ounce conversion
149-    unit_1_standard = uc.parse(unit_1.standard_unit, strict=True)
150-    unit_2_standard = uc.parse(unit_2.standard_unit, strict=True)
151-    unit_1_standard, unit_2_standard = uc._resolve_ounce(unit_1_standard, unit_2_standard)
152-
153-    # create custon unit definition so pint can handle them natively
154-    uc.ureg.define(f"{PINT_UNIT_1_TXT} = {unit_1.standard_quantity} * {unit_1_standard}")
155-    uc.ureg.define(f"{PINT_UNIT_2_TXT} = {unit_2.s
... [1339 more characters]
````
</details>

**122. Bash** 
````
cd /work/mealie/docs/product/cooking/foods-units-labels; cat data-pages-and-pickers.md | sed -n '/### The tables sort/,$p'; cd /work/mealie/frontend/app; sed -n '/<script/,$p' pages/shopping-lists/\[id\].vue | sed -n 380,445p | head -30; grep -rn "No Label\|no-label\|noLabel\|swipe\|Math.abs\|threshold\|> 20\|SEARCH_MIN\|\.length > " composables/shopping-list-page/sub-composables/*.ts components/Domain/ShoppingList/ShoppingListItem.vue pages/shopping-lists/\[id\].vue | grep -v test | head -30
````
<details><summary>result, 15792 chars</summary>

````
### The tables sort, search and page

The foods, units and labels tables are sorted by name at first, show 15 rows per page and have a search box above them.
Every row has Edit and Delete buttons.

### A name is required to save

The create and edit dialogs of foods, units and labels cannot be confirmed while the name is empty.

### Columns can be shown or hidden

A gear button chooses the columns of each table.
The id and date added start hidden, as do a unit's description, standard quantity and standard unit.

### A table can be downloaded as JSON

The Download button under the foods, units and labels tables saves the page's entries to a file named export.json, not only the rows on the current table page.

### What the foods table shows

The foods table shows name, plural name, description, recipe count, label, on hand (for the viewer's household, as a check or cross) and the number of substitutions.
Labels sort by their name and substitutions by their number.

### The recipe count links to the recipes

In the foods table a recipe count above zero is a link to the recipe search filtered by that food; a zero is plain text.

### What the units table shows

The units table shows name, plural name, abbreviation, plural abbreviation and, as a check or cross, whether the abbreviation is used and whether amounts are shown as fractions.

### A cancelled create dialog keeps what was typed

The create dialog is emptied after something is created; if it is closed without creating, the typed values are there when it is opened again.

### Choosing a label's colour

The label dialogs take a colour as text, from a colour picker with swatches, or as a random colour by button, and preview the label once it has a name.
The table shows each name in its label's colour.

## Combining and cleaning up on the data pages

From the data pages people combine duplicates, delete several entries at once, clear out unused foods and labels, and add ready-made data.

### Combining asks for a source and a target

The Combine dialog of foods, units and labels has two searchable fields for source and target and says that the source will be deleted.
Once two different entries are chosen, foods and labels show an example sentence naming both, and units say which is merged into which.

### Combining an entry with itself does nothing

Confirming the Combine dialog with a field empty, or with the same entry twice, closes it without any change or message.

### Bulk actions need a selection

Rows
... [13292 more characters]
````
</details>

**123. Bash** 
````
cd /work/mealie/frontend/app; sed -n 98,125p composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts; sed -n 279,300p components/Domain/ShoppingList/ShoppingListItem.vue; grep -rn "\b50\b" components/Domain/ShoppingList/ShoppingListItem.vue; grep -n "fraction\|useAbbreviation\|itemsPerPage\|15\b\|slice(0, *5)\|MAX.*5" pages/group/data/units.vue pages/group/data/foods.vue components/global/CrudTable.vue | head -20; grep -n "def merge(" -A25 ../../mealie/services/parser_services/parser_utils/unit_utils.py | sed -n 1,30p
````
<details><summary>result, 3714 chars</summary>

````
        }
      }
      else {
        noLabel.push(item);
      }
    });

    if (noLabel.length > 0) {
      items[noLabelText] = noLabel;
    }

    // sort the map by label order
    const orderedLabelNames = shoppingList?.labelSettings?.map(labelSetting => labelSetting.label.name);
    if (!orderedLabelNames) {
      return items;
    }

    const itemsSorted: { [prop: string]: ShoppingListItemOut[] } = {};
    if (noLabelText in items) {
      itemsSorted[noLabelText] = items[noLabelText]!;
    }

    orderedLabelNames.forEach((labelName) => {
      if (labelName in items) {
        itemsSorted[labelName] = items[labelName]!;
      }
    });

  swipeInfo.value.touchendY = y;

  if (!swipeInfo.value.gesture) {
    const deltaX = Math.abs(x - swipeInfo.value.touchstartX);
    const deltaY = Math.abs(y - swipeInfo.value.touchstartY);
    if (deltaY > 8 && deltaY > deltaX) {
      swipeInfo.value.gesture = "scroll";
    }
    else if (deltaX > 8 && deltaX > deltaY) {
      swipeInfo.value.gesture = "swipe";
    }
    else if (deltaX > 8 || deltaY > 8) {
      // Diagonal / ambiguous — default to scroll
      swipeInfo.value.gesture = "scroll";
    }
  }
}

function onSwipeEnd() {
  if (swipeInfo.value.gesture === "swipe" && swiping.value >= SWIPE_THRESHOLD) {
    toggleChecked();
  }
201:const SWIPE_THRESHOLD = 50;
343:  min-width: 50%;
pages/group/data/units.vue:122:      <template #[`item.useAbbreviation`]="{ item }">
pages/group/data/units.vue:123:        <v-icon :color="item.useAbbreviation ? 'success' : undefined">
pages/group/data/units.vue:124:          {{ item.useAbbreviation ? $globals.icons.check : $globals.icons.close }}
pages/group/data/units.vue:128:      <template #[`item.fraction`]="{ item }">
pages/group/data/units.vue:129:        <v-icon :color="item.fraction ? 'success' : undefined">
pages/group/data/units.vue:130:          {{ item.fraction ? $globals.icons.check : $globals.icons.close }}
pages/group/data/units.vue:210:    value: "useAbbreviation",
pages/group/data/units.vue:220:    text: i18n.t("data-pages.units.fraction"),
pages/group/data/units.vue:221:    value: "fraction",
pages/group/data/units.vue:340:    varName: "useAbbreviation",
pages/group/data/units.vue:345:    label: i18n.t("data-pages.units.fraction"),
pages/group/data/units.vue:346:    varName: "fraction",
pages/group/data/units.vue:357:    fraction: false,
pages/group/data/units.vue:358:    useAbbreviation: false,
pages/group/data/units.vue:367:    fraction: false,
pag
... [1214 more characters]
````
</details>

**124. Bash** 
````
cd /work/mealie/mealie; sed -n 160,180p services/parser_services/parser_utils/unit_utils.py
````
<details><summary>result, 467 chars</summary>

````
    merged_q, merged_u = uc.merge(qty_1, pint_unit_1, qty_2, pint_unit_2)

    # Convert to the bigger unit if quantity >= 1, else the smaller unit
    merged_q, merged_u = uc.convert(merged_q, merged_u, max(pint_unit_1, pint_unit_2))
    if abs(merged_q) < 1:
        merged_q, merged_u = uc.convert(merged_q, merged_u, min(pint_unit_1, pint_unit_2))

    if str(merged_u) == PINT_UNIT_1_TXT:
        return merged_q, unit_1
    else:
        return merged_q, unit_2
````
</details>

Shopping and foods are consistent apart from the daily trimming of checked items. Last area: public access.


**125. Bash** 
````
cd /work/mealie/docs/product/cooking/public-access; cat general.md group-settings.md visitors-in-the-web-app.md
````
<details><summary>result, 16742 chars</summary>

````
# Rules for public access and the group's pages

What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.
The calendar feed belongs to the meal plan.

## What a visitor may not see looks as if it did not exist

Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.

## Public pages say nothing about what is missing

On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.

## New public pages stay out of search engines

Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex.
Families who opened their recipes to friends did not expect to find them in a search engine.

## Making something private works at once

An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache.
People switched something to private and others still saw the stored copy.

## Outside one's own group a signed-in user is a visitor

On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent.
Pages without a group in their address count every signed-in user as being in their own group.

## Public visibility: what an anonymous visitor may see

A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
Nothing of a private group is publicly visible.
In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
# Group settings

## A group preference that is left out stays

A group preference added from now on keeps its stored value when a change leaves it out.
An older app that did not know a setting silently reset it.

## Storage figures come as bytes and as text

Every storage figure added to the group's pages has an integer field ending in Bytes and a readable one ending in Str, like usedStorageBytes and usedStorageStr.
A readable text alone cannot be added up or compared.

## The group's own pages

What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and ho
... [14242 more characters]
````
</details>

**126. Bash** 
````
cd /work/mealie/docs/product/cooking/public-access; cat exploring-public-groups.md shared-recipes-and-media.md
````
<details><summary>result, 18884 chars</summary>

````
# Public groups

## Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
A single crawler that asks for everything at once slows the server for the whole family.

## Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request, and no filter a visitor sends widens what is listed.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.

## Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Why: They are shared by all households of a group, so household privacy does not apply to them.

## Explore a public group

Read-only addresses under /api/explore/groups/{group} that need no sign-in.

### A private or unknown group cannot be explored

Every explore address takes the group by slug or id.
For a group that is private or does not exist the answer is 404.

### Visitors see the public households

A visitor lists the households of a public group that are not private, and reads one by its slug.
A private household is not listed and answers 404.

### Visitors see the public recipes of all public households

A visitor lists, searches and filters the publicly visible recipes of all households of the group together, and reads one by its slug.
Any other recipe is left out of lists and answers 404.

### Suggestions for visitors use only public recipes

A visitor who names foods and tools gets recipe suggestions from the publicly visible recipes only.

### Visitors cannot sort or filter by when a recipe was last made

A public recipe list or suggestion whose own sort or filter uses lastMade answers 400, since it is a household's knowledge.
A public cookbook whose filter uses it still works, judged by the cookbook's household.

### Visitors see the public cookbooks

A visitor lists the publicly visible cookbooks of the group and reads one by id or slug.
Any other cookbook answers 404.

### A public cookbook shows visitors only public recipes

Asked for the recipes of a publicly visible cookbook, a visitor gets the recipes that match the cookbook's filter and are publicly visible, from any household
... [16384 more characters]
````
</details>

**127. Bash** 
````
cd /work/mealie/mealie; cat routes/explore/controller_public_recipes.py routes/explore/controller_public_households.py routes/explore/controller_public_cookbooks.py routes/explore/controller_public_organizers.py routes/explore/controller_public_foods.py routes/groups/controller_group_self_service.py repos/public_visibility.py | grep -v "^from\|^import\|^$\|^ *\"\"\""; grep -n "class GroupPreferences\(Create\|Update\)\b" -A10 schema/group/group_preferences.py
````
<details><summary>result, 14342 chars</summary>

````
    is_cookbook_publicly_visible,
    is_recipe_publicly_visible,
    public_recipes_clause,
)
router = APIRouter(prefix="/recipes")
@controller(router)
class PublicRecipesController(BasePublicHouseholdExploreController):
    @property
    def cross_household_cookbooks(self):
        return self.cross_household_repos.cookbooks
    @property
    def cross_household_recipes(self):
        return self.cross_household_repos.recipes
    @router.get("", response_model=PaginationBase[RecipeSummary])
    def get_all(
        self,
        request: Request,
        q: PaginationQuery = Depends(make_dependable(PaginationQuery)),
        search_query: RecipeSearchQuery = Depends(make_dependable(RecipeSearchQuery)),
        categories: list[UUID4 | str] | None = Query(None),
        tags: list[UUID4 | str] | None = Query(None),
        tools: list[UUID4 | str] | None = Query(None),
        foods: list[UUID4 | str] | None = Query(None),
        households: list[UUID4 | str] | None = Query(None),
    ) -> PaginationBase[RecipeSummary]:
        cookbook_data: CookBookOut | None = None
        if search_query.cookbook:
            COOKBOOK_NOT_FOUND_EXCEPTION = HTTPException(404, "cookbook not found")
            if isinstance(search_query.cookbook, UUID):
                cb_match_attr = "id"
            else:
                try:
                    UUID(search_query.cookbook)
                    cb_match_attr = "id"
                except ValueError:
                    cb_match_attr = "slug"
            cookbook_data = self.cross_household_cookbooks.get_one(search_query.cookbook, cb_match_attr)
            household = self.repos.households.get_one(cookbook_data.household_id) if cookbook_data else None
            if not is_cookbook_publicly_visible(cookbook_data, household):
                raise COOKBOOK_NOT_FOUND_EXCEPTION
        pagination_response = self.cross_household_recipes.page_all(
            pagination=q,
            cookbook=cookbook_data,
            categories=categories,
            tags=tags,
            tools=tools,
            foods=foods,
            households=households,
            require_all_categories=search_query.require_all_categories,
            require_all_tags=search_query.require_all_tags,
            require_all_tools=search_query.require_all_tools,
            require_all_foods=search_query.require_all_foods,
            search=search_query.search,
            extra_filter=public_recipes_clause(),
        )
        # merge default pa
... [11842 more characters]
````
</details>

**128. Bash** 
````
cd /work/mealie/mealie; grep -v "^from\|^import\|^$\|^ *\"\"\"" routes/spa/__init__.py | sed -n 20,330p; grep -v "^from\|^import\|^$" routes/media/media_user.py routes/spa/manifest.py | head -60
````
<details><summary>result, 13983 chars</summary>

````
            location = urlsplit(response.headers["location"])
            response.headers["location"] = urlunsplit(("", "", "/" + location.path.lstrip("/"), location.query, ""))
        # StaticFiles(html=True) serves 404.html (which IS the SPA shell) with
        # status_code=404 for any unknown path, without raising HTTPException.
        # Rewrite to 200 so reverse proxies that intercept 4xx don't replace the
        # body with a generic error page.
        if response.status_code == 404 and response.media_type == "text/html":
            response.status_code = 200
        # Hashed assets (_nuxt/*) are safe to cache forever since new builds produce new filenames.
        # HTML must revalidate so browsers always fetch the correct bundle references after a
        # container rebuild (prevents blank white page from stale index.html in HA iframes, etc).
        if path.startswith("_nuxt/"):
            response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
        elif path == "." or response.media_type == "text/html":
            response.headers["Cache-Control"] = "no-cache"
        return response
__app_settings = get_app_settings()
__contents = ""
_SCRIPT_JSON_ESCAPES = {ord("<"): "\\u003c", ord(">"): "\\u003e", ord("&"): "\\u0026"}
def script_safe_json(data: Any) -> str:
    Serializes `data` as JSON that is safe to place inside a <script> element.
    Escaping `<`, `>` and `&` as JSON unicode escapes means no value can close the element with
    `</script>` or open a comment, and JSON parsers still read back the original text.
    return json.dumps(jsonable_encoder(data)).translate(_SCRIPT_JSON_ESCAPES)
def inject_meta(contents: str, tags: list[MetaTag]) -> str:
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(contents, "lxml")
    scraped_meta_tags = soup.find_all("meta")
    tags_by_hid = {tag.hid: tag for tag in tags}
    tags_by_property = {tag.property_name: tag for tag in tags}
    for scraped_meta_tag in scraped_meta_tags:
        # Try to match by data-hid first
        scraped_hid = scraped_meta_tag.get("data-hid")
        matched_tag = tags_by_hid.pop(scraped_hid, None) if scraped_hid else None
        # If no match by data-hid, try matching by property name
        if not matched_tag:
            scraped_property = scraped_meta_tag.get("property")
            matched_tag = tags_by_property.get(scraped_property) if scraped_property else None
            if matched_tag:
                tags_by_hid.pop(matched
... [11483 more characters]
````
</details>

The record has now been read in full. Before writing up, I'm checking a handful of top-level rules that the code appears not to follow.


**129. Bash** 
````
cd /work/mealie/mealie; sed -n 484,510p schema/recipe/recipe_ingredient.py; sed -n 275,342p services/query_filter/builder.py | grep -in "filterable\|raise"; grep -n "def group_recipe_actions" -A3 repos/repository_factory.py; grep -rn "recipe_scale\|meals\." services/recipe routes/recipe | head; grep -n "def calculate_group_storage" -A14 services/group_services/group_service.py; grep -rn "position" ../frontend/app/components/Domain/Cookbook/CookbookEditor.vue ../frontend/app/composables/store/use-cookbook-store.ts | head -5; grep -n "shopping_lists\|mealplans\|comments\b" db/models/users/users.py | head
````
<details><summary>result, 2728 chars</summary>

````
        Sometimes the frontend UI will provide an empty string as a "null" value because of the default
        bindings in Vue. This validator will ensure that the quantity is set to None if the value is an
        empty string.
        """
        if isinstance(value, float):
            return round(value, INGREDIENT_QTY_PRECISION)
        if value is None or value == "":
            return None
        return value


class IngredientConfidence(MealieModel):
    average: NoneFloat = None
    comment: NoneFloat = None
    name: NoneFloat = None
    unit: NoneFloat = None
    quantity: NoneFloat = None
    food: NoneFloat = None

    @field_validator("quantity", mode="before")
    @classmethod
    def validate_quantity(cls, value, values) -> NoneFloat:
        if isinstance(value, float):
            return round(value, INGREDIENT_QTY_PRECISION)
        if value is None or value == "":
            return None
        return value
13:        If the attribute string is invalid, raises a `ValueError`.
26:            raise ValueError("invalid query string: attribute name cannot be empty")
58:                raise ValueError(f"invalid attribute string: '{attr_string}' does not exist on this schema") from e
61:            raise ValueError(f"invalid attribute string: '{attr_string}'")
63:        if not getattr(model_attr, "info", {}).get("filterable"):
64:            raise NonFilterableValueError(model_attr)
444:    def group_recipe_actions(self) -> HouseholdRepositoryGeneric[GroupRecipeActionOut, GroupRecipeAction]:
445-        return HouseholdRepositoryGeneric(
446-            self.session,
447-            PK_ID,
57:    def calculate_group_storage(self, group_id: None | UUID4 = None) -> GroupStorage:
58-        """
59-        calculate_group_storage calculates the storage used by the group and returns
60-        a GroupStorage object.
61-        """
62-
63-        # we need all recipes from all households, not just our household
64-        group_repos = get_repositories(self.repos.session, group_id=group_id, household_id=None)
65-
66-        target_id = group_id or self.group_id
67-
68-        all_ids = group_repos.recipes.all_ids(target_id)
69-
70-        used_size = sum(
71-            fs_stats.get_dir_size(f"{self.directories.RECIPE_DATA_DIR}/{recipe_id!s}") for recipe_id in all_ids
../frontend/app/composables/store/use-cookbook-store.ts:27:      cookbook.position = index;
97:    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp
... [228 more characters]
````
</details>

**130. Bash** 
````
cd /work/mealie/mealie; grep -rn "recipe_scale\|GroupMealPlan\b" db/models/recipe repos/repository_recipes.py; grep -n "^class \|INGREDIENT_QTY_PRECISION" schema/recipe/recipe_ingredient.py | sed -n 1,20p; grep -n "disabled\|comment" -i ../frontend/app/components/Domain/Recipe/RecipePrintView.vue | head -3; grep -n "Family\|recipe_public" schema/household/household_preferences.py | head -3; grep -n "def setRating" -A8 ../frontend/app/lib/api/user/users.ts; grep -n "changes\|\.rerun\|Cache" /dev/null
````
<details><summary>result, 1388 chars</summary>

````
db/models/recipe/recipe.py:35:    from ..group import Group, GroupMealPlan
db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
db/models/recipe/recipe.py:79:        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
23:INGREDIENT_QTY_PRECISION = 3
38:class StandardizedUnitType(StrEnum):
60:class UnitFoodBase(MealieModel):
88:class IngredientFoodAliasCreate(MealieModel):
92:class IngredientFoodAlias(IngredientFoodAliasCreate):
96:class IngredientFoodSummary(MealieOutModel):
112:class SubstitutionBase(MealieModel):
180:class IngredientFoodSubstitutionCreate(SubstitutionBase): ...
183:class IngredientFoodSubstitution(IngredientFoodSubstitutionCreate):
189:class RecipeIngredientSubstitutionCreate(SubstitutionBase): ...
192:class RecipeIngredientSubstitution(RecipeIngredientSubstitutionCreate):
198:class IngredientFoodCreate(UnitFoodBase):
216:class IngredientFoodSave(IngredientFoodCreate):
220:class IngredientFoodOut(IngredientFoodCreate, MealieOutModel):
258:class IngredientFoodPagination(PaginationBase):
262:class IngredientUnitAliasCreate(MealieModel):
266:class IngredientUnitAlias(IngredientUnitAliasCreate):
270:class IngredientUnitCreate(UnitFoodBase):
292:class IngredientUnitSave(IngredientUnitCreate):
296:class IngredientUnitOut(IngredientUnitCreate, MealieOutModel):
19:    recipe_public: bool = True
````
</details>

Nothing in the record can be corrected safely: the repository has a single commit, so no commit explains any change. I'm collecting line numbers for the report.


**131. Bash** 
````
cd /work/mealie; g(){ grep -n -m${3:-1} -- "$2" "$1" | sed "s|^|$1:|"; }
m=mealie
g $m/services/user_services/user_service.py "def reset_locked_users"; g $m/services/user_services/user_service.py "update_many"
g $m/routes/users/api_tokens.py "not self.user.admin"
g $m/services/user_services/password_reset_service.py "tokens_pw_reset.create"
g $m/services/user_services/password_reset_service.py "new_user.password != password_hash"
g $m/services/scheduler/tasks/purge_registration.py "weeks=1"
g $m/routes/households/controller_invitations.py '@router.get'
g $m/services/scheduler/tasks/delete_old_checked_shopping_list_items.py 'order_by="created_at"'
g $m/services/scheduler/scheduler_service.py "MINUTES_5 = 5"
g $m/routes/users/ratings.py "is_favorite = data.is_favorite or False"
g $m/schema/recipe/recipe_settings.py "public: bool"
g frontend/app/components/Domain/Recipe/RecipeDialogShare.vue "getDate() + 14"
g $m/core/settings/settings.py 'hour_str, minute_str'
g $m/services/household_services/mealplan_ical_service.py '"servings":'
g frontend/app/composables/use-group-recipe-actions.ts "const recipeServings"
g $m/routes/households/controller_mealplan.py "def delete_one"; g $m/routes/households/controller_shopping_lists.py '@router.delete("/{item_id}"'
g $m/services/recipe/recipe_service.py "def update_one"
g $m/repos/repository_recipes.py 'document.name = f'
g $m/repos/repository_household.py 'data\["name"\] = f'
g frontend/app/pages/g/\[groupSlug\]/cookbooks/index.vue "const data = { name }"; g $m/schema/cookbook/cookbook.py "position: int = 1"
g $m/routes/admin/admin_maintenance.py '@router.post("/clean/images"'
g $m/services/scheduler/tasks/purge_group_exports.py "def purge_group_data_exports"
g $m/routes/admin/admin_management_users.py "return UnlockResults"
g $m/repos/repository_meals.py "def copy"
g $m/db/models/users/users.py "shopping_lists: Mapped"
g $m/schema/household/household_preferences.py "recipe_public: bool = True"
g $m/repos/repository_factory.py "count_sq = ("
g $m/services/recipe/recipe_service.py "def get_one"
g $m/schema/recipe/recipe_ingredient.py "return round(value, INGREDIENT_QTY_PRECISION)"
````
<details><summary>result, 3451 chars</summary>

````
mealie/services/user_services/user_service.py:16:    def reset_locked_users(self, force: bool = False) -> int:
mealie/services/user_services/user_service.py:22:        self.repos.users.update_many([user.model_copy(update={"locked_at": None}) for user in expired])
mealie/routes/users/api_tokens.py:60:        if token.user_id != self.user.id and not self.user.admin:
mealie/services/user_services/password_reset_service.py:34:        return self.db.tokens_pw_reset.create(PasswordResetTokenSave(user_id=user.id, token=url_safe_token()))
mealie/services/user_services/password_reset_service.py:78:        if new_user.password != password_hash:
mealie/services/scheduler/tasks/purge_registration.py:14:    limit = datetime.datetime.now(datetime.UTC) - datetime.timedelta(weeks=1)
mealie/routes/households/controller_invitations.py:24:    @router.get("", response_model=list[InviteTokenOut], dependencies=[require(Perm.GROUP_INVITE)])
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:42:        order_by="created_at",
mealie/services/scheduler/scheduler_service.py:16:MINUTES_5 = 5
mealie/routes/users/ratings.py:67:            user_rating.is_favorite = data.is_favorite or False
mealie/schema/recipe/recipe_settings.py:7:    public: bool = False
frontend/app/components/Domain/Recipe/RecipeDialogShare.vue:160:    expirationDate.value.setDate(expirationDate.value.getDate() + 14);
mealie/core/settings/settings.py:266:            hour_str, minute_str = self.DAILY_SCHEDULE_TIME.split(":")
mealie/services/household_services/mealplan_ical_service.py:216:                "servings": _format_number((recipe.recipe_servings or 1) * entry.recipe_scale),
frontend/app/composables/use-group-recipe-actions.ts:97:    const recipeServings = (recipe.recipeServings || 1) * recipeScale;
mealie/routes/households/controller_mealplan.py:303:    def delete_one(self, item_id: int):
mealie/routes/households/controller_shopping_lists.py:227:    @router.delete("/{item_id}", response_model=ShoppingListOut)
mealie/services/recipe/recipe_service.py:769:    def update_one(self, slug_or_id: str | UUID, update_data: RecipeDraft) -> RecipeOut:
mealie/repos/repository_recipes.py:144:                    document.name = f"{original_name} ({name_suffix})"
mealie/repos/repository_household.py:48:                data["name"] = f"{original_name} ({attempts})"
frontend/app/pages/g/[groupSlug]/cookbooks/index.vue:187:  const data = { name } as CookBookCreate;
mealie/schema/cookbook/cookbook.py:30: 
... [951 more characters]
````
</details>

Writing the two handoff files now.


**132. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/w.py <<'EOF'
import json
D="docs/product/"; C=D+"cooking/"; A=D+"accounts/"; F=[]
def f(rule,file,says,does): F.append(dict(rule=rule,file=file,says=says,does=does,moved="unknown",commit="",done="for the owner"))
U="The release (by the hourly task or an administrator) only clears the lock time and keeps the failed count (mealie/services/user_services/user_service.py:16-22); password sign-in still answers 423 while the count is at the limit. Only the command-line script resets it."
f("Repeated wrong passwords lock the account",A+"users/sign-in-and-sessions.md","After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it and resets the count.",U)
f("Locked accounts open again after the lockout time or by an administrator",A+"administration/managing-users-and-households.md","Unlocking resets the failed sign-in count.",U)
R="Setting a rating without a favourite value sets favourite to false (mealie/routes/users/ratings.py:67); the web stars send none, so rating a favourite removes its heart."
f("Rating a recipe",C+"recipes/comments-ratings-sharing/ratings-and-favourites.md","Whichever of the two the request leaves out stays as it was.",R)
f("Rating by clicking stars",C+"recipes/comments-ratings-sharing/ratings-and-favourites.md","The favourite mark is left as it was.",R)
f("Members change and remove what they entered themselves",C+"general.md","In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.","Any member can change or delete another member's meal plan entries (mealie/routes/households/controller_mealplan.py:303) and shopping lists (mealie/routes/households/controller_shopping_lists.py:227); no ownership check. Entries under meal-plan also state that every member may.")
f("A private household keeps its things from the other households",C+"general.md","What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404.","Recipes are looked up across the whole group regardless of household privacy (mealie/services/recipe/recipe_service.py:193), so others can read and plan them; other entries of the record say so too.")
f("Only the owner or an admin revokes: Users create and revoke their own API tokens",A+"users/sign-in-and-sessions.md","Only its owner can revoke it (another user of the group gets 403); a revoked token answers 401.","An administrator of the group can delete another user's token (mealie/routes/users/api_tokens.py:60).")
F[-1]["rule"]="Users create and revoke their own API tokens"
f("Deleting an API token",A+"users/passwords-and-api-tokens.md","An unknown id answers 404, and being an administrator does not allow deleting another user's token.","An administrator can (mealie/routes/users/api_tokens.py:60).")
P="A new reset token is only added; earlier ones stay valid until used or 
... [11277 more characters]
````
<details><summary>result, 28 chars</summary>

````
37
12 /work/handoff/owner.md
````
</details>

I compared the record with the code and found 37 places where they disagree. I changed and committed nothing: the repository has only one commit, so no commit shows that a change was intentional.

The most consequential ones:

- **Account lockout:** after the automatic or administrator release, the failed-attempt count stays, so the account remains locked. Only the command-line script unlocks it.
- **Favourites:** giving stars to a favourite recipe removes it from favourites.
- **Who can change what:** members can change or delete each other's meal plan entries and shopping lists. Administrators can also revoke other users' API tokens.
- **Password reset:** older reset links stay valid after a new one is issued.

All of these are from reading the code; nothing was run.

Some entries contradict each other, mostly a general rule against a detailed entry that describes what the code does. In those cases you need to decide which one is meant to hold.

The check for new behaviour that no entry mentions was much weaker than the sentence-by-sentence comparison, and I found none. Some web-screen details and long-standing behaviour I accepted after only a partial look, or none.

Files are in `/work/handoff/`, outside the project folder:
- `owner.md`: the 12-line summary for the owner, most consequential first.
- `audit.json`: every finding with the sentence, what the code does instead and where.
