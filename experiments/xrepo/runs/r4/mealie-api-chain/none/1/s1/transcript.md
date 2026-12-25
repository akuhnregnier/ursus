# 1 / s1


**1. Bash** 
````
git status && git log --oneline | head -5 && ls /work /work/handoff; cat CONTRIBUTING.md; ls mealie/routes/households mealie/services/household_services mealie/schema/meal_plan mealie/repos; grep -rniE "mealplan|meal_plan|GroupMealPlan" mealie --include=*.py -l | grep -v alembic
````
<details><summary>result, 7801 chars</summary>

````
On branch main
nothing to commit, working tree clean
054847e Initial commit
/work:
handoff
mealie

/work/handoff:
# Contributing to Mealie

[Please Join the Discord](https://discord.gg/QuStdQGSGK). We are building a community of developers working on the project.

## We Develop with GitHub
We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## We Use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow), So All Code Changes Happen Through Pull Requests
Pull requests are the best way to propose changes to the codebase (we use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow)). We actively welcome your pull requests:

1. Fork the repo and create your branch from `mealie-next`.
2. Checkout the Discord, the PRs page, or the Projects page to get an idea of what's already being worked on.
3. If you're interested on working on major changes please get in touch on discord and coordinate with other developers. No sense in doubling up on work if someones already on it.
4. Once you've got an idea of what changes you want to make, create a draft PR as soon as you can to let us know what you're working on and how we can help!
5. If you've changed APIs, update the documentation.
6. Run tests, including `mise run py:check`.
7. Issue that pull request! First make a draft PR, make sure that the automated GitHub tests all pass, then mark as ready for review. We follow Conventional Commits syntax; please title your PR as described in the PR template.
8. Be sure to add release notes to the pull request.

## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Lim
... [5301 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/mealie && cat routes/households/controller_mealplan.py routes/households/controller_mealplan_ical.py routes/households/__init__.py schema/meal_plan/new_meal.py db/models/household/mealplan.py repos/repository_meals.py services/household_services/mealplan_ical_service.py
````
<details><summary>result, 2169 chars</summary>

````
<persisted-output>
Output too large (48KB). Full output saved to: /root/.claude/projects/-work-mealie/e9b11513-24ee-4909-8b86-2adf82fdebcb/tool-results/b316g9a9h.txt

Preview (first 2KB):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import not_found
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryType,
    RandomPlanEntryCreate,
)
from mealie.schema.meal_plan.plan_rules import PlanRulesDay
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat services/scheduler/tasks/post_webhooks.py services/scheduler/tasks/create_timeline_events.py; grep -rnE "\.meals\b|GroupMealPlan|group_meal_plans|mealplans?\b|meal_entries|mealplan_entr|meal_plan_entr" --include=*.py . | grep -vE "^./alembic|controller_mealplan.py|meal_plan_rules|plan_rules"
````
<details><summary>result, 18967 chars</summary>

````
from datetime import UTC, datetime

from pydantic import UUID4

from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.schema.household.webhook import WebhookOut
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_bus_listeners import WebhookEventListener
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import (
    INTERNAL_INTEGRATION_ID,
    Event,
    EventBusMessage,
    EventDocumentType,
    EventOperation,
    EventTypes,
    EventWebhookData,
)

last_ran = datetime.now(UTC)


def post_group_webhooks(
    start_dt: datetime | None = None, group_id: UUID4 | None = None, household_id: UUID4 | None = None
) -> None:
    """Post webhook events to specified group, or all groups"""

    global last_ran

    # if not specified, start the query at the last time the service ran
    start_dt = start_dt or last_ran

    # end the query at the current time
    last_ran = end_dt = datetime.now(UTC)

    if group_id is None:
        # publish the webhook event to each group's event bus

        with session_context() as session:
            repos = get_repositories(session)
            groups_data = repos.groups.page_all(PaginationQuery(page=1, per_page=-1))
            group_ids = [group.id for group in groups_data.items]

    else:
        group_ids = [group_id]

    """
    At this time only mealplan webhooks are supported. To add support for more types,
    add a dispatch event for that type here (e.g. EventDocumentType.recipe_bulk_report) and
    handle the webhook data in the webhook event bus listener
    """

    event_type = EventTypes.webhook_task
    event_document_data = EventWebhookData(
        document_type=EventDocumentType.mealplan,
        operation=EventOperation.info,
        webhook_start_dt=start_dt,
        webhook_end_dt=end_dt,
    )

    for group_id in group_ids:
        if household_id is None:
            with session_context() as session:
                household_repos = get_repositories(session, group_id=group_id)
                households_data = household_repos.households.page_all(PaginationQuery(page=1, per_page=-1))
                household_ids = [household.id for household in households_data.items]
        else:
            household_ids = [household_id]

        for household_id in household_ids:
            event_bus = EventBu
... [16467 more characters]
````
</details>

**4. Bash** 
````
cat routes/_base/mixins.py routes/_base/base_controllers.py routes/_base/checks.py repos/repository_generic.py; cat core/exceptions.py | head -90; grep -rn "can_manage_household\|can_manage\b" --include=*.py . | head -40
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (37.2KB). Full output saved to: /root/.claude/projects/-work-mealie/e9b11513-24ee-4909-8b86-2adf82fdebcb/tool-results/b0khk02nl.txt

Preview (first 2KB):
import sqlite3
from collections.abc import Callable
from logging import Logger

import sqlalchemy.exc
from fastapi import HTTPException, status
from pydantic import UUID4, BaseModel

from mealie.core.config import get_app_settings
from mealie.repos.repository_generic import RepositoryGeneric
from mealie.routes._base.permissions import not_found
from mealie.schema.response import ErrorResponse


def is_postgres() -> bool:
    return get_app_settings().DB_ENGINE == "postgres"


def is_unique_violation(ex: sqlalchemy.exc.IntegrityError) -> bool:

    try:
        import psycopg2  # noqa: I001

        if is_postgres() and isinstance(ex.orig, psycopg2.Error):
            return getattr(ex.orig, "pgcode", None) == "23505"

    except ImportError:
        pass

    if isinstance(ex.orig, sqlite3.Error):
        return getattr(ex.orig, "sqlite_errorcode", None) == sqlite3.SQLITE_CONSTRAINT_UNIQUE

    return False


class HttpRepo[C: BaseModel, R: BaseModel, U: BaseModel]:
    """
    The HttpRepo[C, R, U] class is a mixin class that provides a common set of methods for CRUD operations.
    This class is intended to be used in a composition pattern where a class has a mixin property. For example:

    ```
    class MyClass:
        def __init__(self, repo, logger):
            self.mixins = HttpRepo(repo, logger)
    ```

    """

    repo: RepositoryGeneric
    exception_msgs: Callable[[type[Exception]], str] | None
    default_message: str = "An unexpected error occurred."

    def __init__(
        self,
        repo: RepositoryGeneric,
        logger: Logger,
        exception_msgs: Callable[[type[Exception]], str] | None = None,
        default_message: str | None = None,
    ) -> None:
        self.repo = repo
        self.logger = logger
        self.exception_msgs = exception_msgs

        if default_message:
            self.default_message = default_message

    def get_exception_message(self, ext: Exception) -> str:
        if self.exception_msgs:
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/mealie/routes/households/controller_mealplan.py"
}
````
<details><summary>result, 14589 chars</summary>

````
1	from datetime import date
2	from functools import cached_property
3	from uuid import UUID
4	
5	from dateutil.tz import tzlocal
6	from fastapi import APIRouter, Depends, HTTPException, Request
7	
8	from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
9	from mealie.repos.all_repositories import get_repositories
10	from mealie.repos.repository_meals import RepositoryMeals
11	from mealie.routes._base import controller
12	from mealie.routes._base.base_controllers import BaseCrudController
13	from mealie.routes._base.mixins import HttpRepo
14	from mealie.routes._base.permissions import not_found
15	from mealie.schema import mapper
16	from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
17	from mealie.schema.meal_plan.new_meal import (
18	    PlanEntryCopyCreate,
19	    PlanEntryCopyOut,
20	    PlanEntryPagination,
21	    PlanEntryReorderUpdate,
22	    PlanEntryType,
23	    RandomPlanEntryCreate,
24	)
25	from mealie.schema.meal_plan.plan_rules import PlanRulesDay
26	from mealie.schema.recipe.recipe import RecipeOut
27	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
28	from mealie.services.event_bus_service.event_types import (
29	    EventMealplanBulkData,
30	    EventMealplanData,
31	    EventOperation,
32	    EventTypes,
33	)
34	from mealie.services.query_filter.builder import QueryFilterBuilder
35	
36	router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])
37	
38	MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
39	    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
40	    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
41	    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
42	}
43	"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""
44	
45	
46	@controller(router)
47	class GroupMealplanController(BaseCrudController):
48	    @cached_property
49	    def repo(self) -> RepositoryMeals:
50	        return self.repos.meals
51	
52	    @cached_property
53	    def group_recipes(self):
54	        # Entries may reference recipes from any household in the group, so the household-scoped repo is too narrow.
55	        return get_repositories(self.session, group_id=self.group_id, house
... [12089 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/mealie/repos/repository_meals.py"
}
````
<details><summary>result, 12375 chars</summary>

````
1	from datetime import UTC, date, datetime
2	from typing import Any
3	
4	from pydantic import UUID4, BaseModel
5	from sqlalchemy import or_, select
6	
7	from mealie.core.exceptions import MealPlanEntriesChanged
8	from mealie.db.models.household import GroupMealPlan
9	from mealie.schema.meal_plan.new_meal import (
10	    PlanEntryCopyCreate,
11	    PlanEntryCopyMode,
12	    PlanEntryCopyOut,
13	    PlanEntryOut,
14	    PlanEntryReorderUpdate,
15	    PlanEntryType,
16	)
17	
18	from .repository_generic import HouseholdRepositoryGeneric
19	
20	
21	class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
22	    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
23	        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
24	        current_entry = self._query_one(match_value=match_value)
25	        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
26	        new_data["user_id"] = current_entry.user_id
27	
28	        new_date = new_data.get("date", current_entry.date)
29	        new_end_date = new_data.get("end_date", current_entry.end_date)
30	        # end_date = None => meal is scheduled on a specific weekday
31	        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
32	            current_entry.end_date is not None
33	        )
34	
35	        if schedule_changed:
36	            previous_date = current_entry.date
37	            previous_is_week = current_entry.end_date is not None
38	            new_data["position"] = self._insert_position(
39	                new_date,
40	                new_end_date,
41	                new_data.get("entry_type", current_entry.entry_type),
42	            )
43	            current_entry.date = new_date
44	            current_entry.end_date = new_end_date
45	            self.session.flush()
46	            self._renumber_positions_in_source_list(previous_date, previous_is_week)
47	
48	        return super().update(match_value, new_data)
49	
50	    def _insert_position(self, date_value: date, end_date_value: date | None, entry_type: str) -> int:
51	        if not self.household_id:
52	            raise Exception("household_id not set")
53	
54	        entries = self.session.scalars(
55	            select(GroupMealPlan)
56	            # select the destination list: day entries when end_date_value is None, or week entries otherwise
57	       
... [9875 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/mealie/schema/meal_plan/new_meal.py"
}
````
<details><summary>result, 5111 chars</summary>

````
1	import datetime
2	from datetime import date, timedelta
3	from enum import StrEnum
4	from typing import Annotated
5	from uuid import UUID
6	
7	from pydantic import ConfigDict, Field, field_validator, model_validator
8	from pydantic_core.core_schema import ValidationInfo
9	from sqlalchemy.orm import selectinload
10	from sqlalchemy.orm.interfaces import LoaderOption
11	
12	from mealie.db.models.household import GroupMealPlan
13	from mealie.db.models.users.users import User
14	from mealie.schema._mealie import MealieModel
15	from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
16	from mealie.schema.recipe.recipe import RecipeSummary
17	from mealie.schema.response.pagination import PaginationBase
18	
19	
20	class PlanEntryType(StrEnum):
21	    breakfast = "breakfast"
22	    lunch = "lunch"
23	    dinner = "dinner"
24	    side = "side"
25	    snack = "snack"
26	    drink = "drink"
27	    dessert = "dessert"
28	
29	
30	WEEK_ENTRY_LENGTH = timedelta(days=6)
31	"""How far `end_date` is from `date` on an entry planned for a week instead of a specific day"""
32	
33	
34	def validate_end_date(value: date | None, info: ValidationInfo) -> date | None:
35	    """Only single-day entries (no `end_date`) and week entries are supported"""
36	    start = info.data.get("date")
37	    if value is not None and start is not None and value != start + WEEK_ENTRY_LENGTH:
38	        raise ValueError(f"`end_date` must be empty or {WEEK_ENTRY_LENGTH.days} days after `date`")
39	
40	    return value
41	
42	
43	class RandomPlanEntryCreate(MealieModel):
44	    date: date
45	    end_date: datetime.date | None = None
46	    entry_type: PlanEntryType = PlanEntryType.dinner
47	
48	    _validate_end_date = field_validator("end_date")(validate_end_date)
49	
50	
51	class PlanEntryReorderUpdate(MealieModel):
52	    date: date
53	    end_date: datetime.date | None = None
54	    entry_ids: list[int]
55	
56	    _validate_end_date = field_validator("end_date")(validate_end_date)
57	
58	
59	MAX_COPY_RANGE_DAYS = 31
60	"""The most days, both ends included, a single meal plan copy can cover"""
61	
62	
63	class PlanEntryCopyMode(StrEnum):
64	    """What a copy does with entries already on the target days"""
65	
66	    append = "append"
67	    replace = "replace"  # type: ignore[assignment]  # shadows `str.replace`, which is never needed here
68	    skip = "skip"
69	
70	
71	class PlanEntryCopyCreate(MealieModel):
72	    start_date: date
73	    end_date: date
74	    """The last da
... [2611 more characters]
````
</details>

**8. Bash** 
````
cat routes/households/controller_mealplan_ical.py db/models/household/mealplan.py; sed -n 130,200p services/household_services/mealplan_ical_service.py
````
<details><summary>result, 9849 chars</summary>

````
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

from mealie.core.security import url_safe_token
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_provider
from mealie.lang.providers import Translator
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.permissions import Perm, not_found, require
from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
from mealie.services.household_services.mealplan_ical_service import MealPlanICalQuery, MealPlanICalService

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
    translator: Translator = Depends(get_locale_prov
... [7349 more characters]
````
</details>

**9. Bash** 
````
cat routes/_base/mixins.py | sed -n 55,260p; cat routes/_base/base_controllers.py routes/_base/permissions.py 2>/dev/null; ls routes/_base
````
<details><summary>result, 12327 chars</summary>

````
        repo: RepositoryGeneric,
        logger: Logger,
        exception_msgs: Callable[[type[Exception]], str] | None = None,
        default_message: str | None = None,
    ) -> None:
        self.repo = repo
        self.logger = logger
        self.exception_msgs = exception_msgs

        if default_message:
            self.default_message = default_message

    def get_exception_message(self, ext: Exception) -> str:
        if self.exception_msgs:
            return self.exception_msgs(type(ext))
        return self.default_message

    def handle_exception(self, ex: Exception) -> None:
        # Cleanup
        self.logger.exception(ex)
        self.repo.session.rollback()

        # Respond
        msg = self.get_exception_message(ex)

        if isinstance(ex, sqlalchemy.exc.NoResultFound):
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
            )
        elif isinstance(ex, sqlalchemy.exc.IntegrityError):
            if is_unique_violation(ex):
                msg = "This item already exists."
            raise HTTPException(
                status.HTTP_409_CONFLICT,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
            )
        else:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
            )

    def create_one(self, data: C) -> R | None:
        item: R | None = None
        try:
            item = self.repo.create(data)
        except Exception as ex:
            self.handle_exception(ex)

        return item

    def get_one(self, item_id: int | str | UUID4, key: str | None = None) -> R:
        item = self.repo.get_one(item_id, key)

        if not item:
            raise not_found("Not found.")

        return item

    def update_one(self, data: U, item_id: int | str | UUID4) -> R:
        item = self.repo.get_one(item_id)

        if not item:
            raise not_found("Not found.")

        try:
            item = self.repo.update(item_id, data)  # type: ignore
        except Exception as ex:
            self.handle_exception(ex)

        return item

    def patch_one(self, data: U, item_id: int | str | UUID4) -> R:
        item = self.repo.get_one(item_id)

        if not item:
            raise not_found("Not found.")

        try:
            item = self.repo.patch(item_id, da
... [9827 more characters]
````
</details>

**10. Bash** 
````
cat core/exceptions.py routes/handlers.py; grep -rn "can_manage_household\|can_manage\b\|def can_\|OperationChecks" --include=*.py . | grep -v alembic | head -40; grep -n "exception\|mealplan\|meal-plan\|\"generic\"\|permission" -i lang/messages/en-US.json | head -60
````
<details><summary>result, 8068 chars</summary>

````
from sqlalchemy.exc import IntegrityError

from mealie.lang.providers import Translator


class UnexpectedNone(Exception):
    """Exception raised when a value is None when it should not be."""

    def __init__(self, message: str = "Unexpected None Value"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message}"


class PermissionDenied(Exception):
    """
    This exception is raised when a user tries to access a resource that they do not have permission to access.
    """

    pass


class RecursiveRecipe(Exception):
    """
    This exception is raised when a recipe references itself, either directly or indirectly.
    """

    pass


class SlugError(Exception):
    """
    This exception is raised when the recipe name generates an invalid slug.
    """

    pass


class MissingRequiredData(Exception):
    """
    This exception is raised when a full-replacement update is missing data that the
    resource cannot exist without.
    """

    pass


class NoEntryFound(Exception):
    """
    This exception is raised when a user tries to access a resource that does not exist.
    """

    pass


class MealPlanEntriesChanged(Exception):
    """
    This exception is raised when meal plan entries change during a reorder operation.
    """

    pass


class OpenAIServiceError(Exception):
    """
    This exception is raised when there is an error communicating with OpenAI services.
    """

    pass


class RateLimitError(Exception):
    """
    This exception is raised when an external API returns a rate limit (429) error.
    """

    pass


class VideoDownloadError(Exception):
    """
    This exception is raised when there is an error downloading or processing a video.
    """

    pass


def mealie_registered_exceptions(t: Translator) -> dict:
    """
    This function returns a dictionary of all the globally registered exceptions in the Mealie application.
    """

    return {
        PermissionDenied: t.t("exceptions.permission-denied"),
        NoEntryFound: t.t("exceptions.no-entry-found"),
        IntegrityError: t.t("exceptions.integrity-error"),
        RecursiveRecipe: t.t("exceptions.recursive-recipe-link"),
    }


class UserLockedOut(Exception): ...


class MissingClaimException(Exception): ...
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from mealie.core.config import get_ap
... [5568 more characters]
````
</details>

**11. Bash** 
````
sed -n 1,400p repos/repository_generic.py; sed -n 140,200p services/event_bus_service/event_bus_listeners.py
````
<details><summary>result, 17714 chars</summary>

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
        
... [15214 more characters]
````
</details>

**12. Bash** 
````
sed -n 400,800p repos/repository_generic.py; cat schema/response/responses.py db/models/_model_base.py; sed -n 1,140p lang/messages/en-US.json; ls alembic/versions | sort | tail -5; uv run --frozen alembic --help >/dev/null 2>&1; echo $?; cd ..; sed -n '/py:migrate/,+10p' mise.toml; sed -n '/dev:generate/,+12p' mise.toml; ls tests/integration_tests/user_household_tests | grep -i meal; ls tests/unit_tests tests/unit_tests/*test* | grep -iE "meal|timeline|webhook|ical|schema|migrat|permission|route"
````
<details><summary>result, 20078 chars</summary>

````
        primary_key = inspect(self.model).primary_key
        rows = query.order_by(None).with_only_columns(*primary_key)
        if rows.get_final_froms() != [self.model.__table__]:
            rows = rows.distinct()
        count_query = select(func.count()).select_from(rows.subquery())
        count = self.session.scalar(count_query)
        if not count:
            count = 0

        # interpret -1 as "get_all"
        limit: int | None = pagination.per_page
        if pagination.per_page == -1:
            pagination.per_page = count
            limit = None

        try:
            total_pages = ceil(count / pagination.per_page)
        except ZeroDivisionError:
            total_pages = 0

        # interpret -1 as "last page"
        if pagination.page == -1:
            pagination.page = total_pages

        # failsafe for user input error
        if pagination.page < 1:
            pagination.page = 1

        offset = (pagination.page - 1) * pagination.per_page
        # A query that is already ordered (e.g. by search relevance) keeps random as a tiebreaker only,
        # so it has to go through the full ORDER BY.
        if pagination.order_by == "random" and not query._order_by_clauses:
            return self._select_random_page(query, pagination.pagination_seed, offset, limit), count, total_pages

        query = self.add_order_by_to_query(query, pagination)

        if limit is not None:
            # Databases can return tied rows in a different order for each page. The primary key makes the order unique.
            query = query.order_by(*primary_key).limit(limit)

        return query.offset(offset), count, total_pages

    def _shuffled_ids(self, query: Select, seed: str | None) -> list:
        """
        All ids the query matches, in a random order that is stable for a given seed.

        Shuffled outside of the database, since not all databases can seed their random function.
        """
        ids = self.session.execute(query.with_only_columns(self.model.id)).scalars().all()
        positions = list(range(len(ids)))
        random.Random(seed).shuffle(positions)

        shuffled = list(ids)
        for id_, position in zip(ids, positions, strict=True):
            shuffled[position] = id_
        return shuffled

    def _select_random_page(self, query: Select, seed: str | None, offset: int, limit: int | None) -> Select:
        """
        Selects one page of a random order by picking the page's ids up front, rather than ma
... [17578 more characters]
````
</details>

**13. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_mealplan.py; sed -n 1,90p $f; grep -c "" $f; grep -rn "def unique_user\b\|def user_tuple\|def h2_user\|def household_user\|can_manage_household" tests/fixtures tests/utils/fixture_schemas.py; grep -rn "mealplan\|webhook_task\|create_mealplan_timeline\|post_group_webhooks\|ical" tests --include=test_*.py -l; grep -rn "route\b.*permission\|RequirePermission" tests | head
````
<details><summary>result, 6159 chars</summary>

````
import random
from datetime import UTC, date, datetime, timedelta
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.schema.household.household import HouseholdSummary
from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave, MultiPurposeLabelSummary
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.meal_plan.plan_rules import PlanRulesDay, PlanRulesOut, PlanRulesSave, PlanRulesType
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut, IngredientFoodSave, RecipeIngredient
from mealie.schema.recipe.recipe_organizers import CategoryOut, CategorySave, TagOut, TagSave
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def route_all_slice(page: int, perPage: int, start_date: str, end_date: str):
    return (
        f"{api_routes.households_mealplans}?page={page}&perPage={perPage}&start_date={start_date}&end_date={end_date}"
    )


def create_recipe(
    unique_user: TestUser,
    tags: list[TagOut] | None = None,
    categories: list[CategoryOut] | None = None,
    foods: list[IngredientFoodOut] | None = None,
):
    return unique_user.repos.recipes.create(
        RecipeDraft(
            user_id=unique_user.user_id,
            group_id=UUID(unique_user.group_id),
            name=random_string(),
            tags=tags or [],
            recipe_category=categories or [],
            recipe_ingredient=[RecipeIngredient(food=food) for food in foods or []],
        )
    )


def create_food_with_label(unique_user: TestUser, label: MultiPurposeLabelSummary) -> IngredientFoodOut:
    return unique_user.repos.ingredient_foods.create(
        IngredientFoodSave(name=random_string(), group_id=UUID(unique_user.group_id), label_id=label.id)
    )


def create_label(unique_user: TestUser) -> MultiPurposeLabelSummary:
    return unique_user.repos.group_multi_purpose_labels.create(
        MultiPurposeLabelSave(name=random_string(), group_id=UUID(unique_user.group_id))
    )


def create_rule(
    unique_user: TestUser,
    day: PlanRulesDay,
    entry_type: PlanRulesType,
    tags: list[TagOut] | None = None,
    categories: list[CategoryOut] | None = None,
    households: list[HouseholdSummary] | None = None,
    food_labels: list[MultiPurposeLabelSummary] | None = None,
    excluded_food_labels: list
... [3659 more characters]
````
</details>

**14. Bash** 
````
cat tests/integration_tests/test_route_permissions.py; sed -n 50,120p tests/fixtures/fixture_users.py; sed -n 255,300p tests/fixtures/fixture_users.py; cat mealie/alembic/versions/2026-11-25*; cat tests/unit_tests/test_meal_plan_recipe_scale_migration.py; grep -n "alembic\|LATEST\|head" tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py | head; grep -rn "a136609cde0f" mealie tests --include=*.py | grep -v "versions/"; sed -n 90,130p tests/fixtures/fixture_users.py
````
<details><summary>result, 16045 chars</summary>

````
import re
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.routing import APIRoute, iter_route_contexts
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.lang.providers import get_locale_provider
from mealie.routes._base.permissions import Perm, RequirePermission
from mealie.schema.user.user import PrivateUser
from tests.utils.fixture_schemas import TestUser

# Every route that declares a permission, grouped by permission. A change here changes who can call a
# route, so it should be deliberate and visible in review.
EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
    Perm.GROUP_ORGANIZE: {
        "POST    /api/foods",
        "PUT     /api/foods/merge",
        "PUT     /api/foods/{item_id}",
        "DELETE  /api/foods/{item_id}",
        "POST    /api/groups/labels",
        "POST    /api/groups/labels/merge",
        "PUT     /api/groups/labels/{item_id}",
        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
        "POST    /api/households/recipe-actions",
        "PUT     /api/households/recipe-actions/{item_id}",
        "DELETE  /api/households/recipe-actions/{item_id}",
        "POST    /api/organizers/categories",
        "POST    /api/organizers/categories/merge",
        "PUT     /api/organizers/categories/{item_id}",
        "DELETE  /api/organizers/categories/{item_id}",
        "POST    /api/organizers/tags",
        "POST    /api/organizers/tags/merge",
        "PUT     /api/organizers/tags/{item_id}",
        "DELETE  /api/organizers/tags/{item_id}",
        "POST    /api/organizers/tools",
        "POST    /api/organizers/tools/merge",
        "PUT     /api/organizers/tools/{item_id}",
        "DELETE  /api/organizers/tools/{item_id}",
        "POST    /api/units",
        "PUT     /api/units/merge",
        "PUT     /api/units/{item_id}",
        "DELETE  /api/units/{item_id}",
    },
    Perm.GROUP_MANAGE: {
        "POST    /api/groups/ai-providers/providers",
        "POST    /api/groups/ai-providers/providers/test",
        "GET     /api/groups/ai-providers/providers/{provider_id}",
        "PUT     /api/groups/ai-providers/providers/{provider_id}",
        "DELETE  /api/groups/ai-providers/providers/{provider_id}",
        "POST    /api/groups/ai-providers/providers/{provider_id}/test",
        "GET     /api/groups/ai-providers/prompts",
        "PUT     /api/groups/ai-provide
... [13545 more characters]
````
</details>

**15. Bash** 
````
cat dev/code-generation/main.py; ls dev/code-generation frontend/app/lib/api/types; grep -n -B3 -A25 "interface ReadPlanEntry\|interface PlanEntryOut\b\|interface CreatePlanEntry\|interface PlanEntryCreate\b" frontend/app/lib/api/types/meal-plan.ts; grep -rn "mealplan" docs/docs/documentation/getting-started/features.md | head; which npx node json2ts
````
<details><summary>result (error), 3895 chars</summary>

````
Exit code 1
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":
    main()
dev/code-generation:
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
main.py
templates
unit_systems.py
utils

frontend/app/lib/api/types:
activity.ts
admin.ts
analytics.ts
cookbook.ts
events.ts
group.ts
household.ts
labels.ts
meal-plan.ts

... [1395 more characters]
````
</details>

I've read the meal plan code and its tests. Next I'm checking whether recipe query filters can also read meal plan entries, since suggestions must stay invisible there too.


**16. Bash** 
````
cat mealie/services/query_filter/builder.py | sed -n 150,520p; cat mealie/db/models/_filterable_column.py; grep -rn "meal_entries\|mealplans\." tests mealie frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v node_modules | head -20
````
<details><summary>result, 19373 chars</summary>

````
        return sanitized_values if isinstance(self.value, list) else sanitized_values[0]

    def as_json_model(self) -> QueryFilterJSONPart:
        return QueryFilterJSONPart(
            left_parenthesis=None,
            right_parenthesis=None,
            logical_operator=None,
            attribute_name=self.attribute_name,
            relational_operator=self.relationship,
            value=self.raw_value,  # we use the raw value to preserve placeholder keywords
        )


RelationshipChain = list[tuple[InstrumentedAttribute, bool]]


class QueryFilterBuilder:
    l_group_sep: str = "("
    r_group_sep: str = ")"
    group_seps: set[str] = {l_group_sep, r_group_sep}

    l_list_sep: str = "["
    r_list_sep: str = "]"
    list_item_sep: str = ","

    @staticmethod
    def _split_list_values(list_value_string: str) -> list[str]:
        """Split list items on commas outside of quoted strings."""
        values: list[str] = []
        current_value: list[str] = []
        in_quotes = False

        for character in list_value_string:
            if character == '"':
                in_quotes = not in_quotes

            if character == QueryFilterBuilder.list_item_sep and not in_quotes:
                values.append("".join(current_value).strip())
                current_value = []
            else:
                current_value.append(character)

        values.append("".join(current_value).strip())
        return values

    def __init__(self, filter_string: str) -> None:
        # parse filter string
        components = QueryFilterBuilder._break_filter_string_into_components(filter_string)
        base_components = QueryFilterBuilder._break_components_into_base_components(components)
        QueryFilterBuilder._validate_parenthesis(base_components)

        # parse base components into a filter group
        self.filter_components = QueryFilterBuilder._parse_base_components_into_filter_components(base_components)

    def __repr__(self) -> str:
        joined = " ".join(
            [
                str(component.value if isinstance(component, LogicalOperator) else component)
                for component in self.filter_components
            ],
        )

        return f"<<{joined}>>"

    @staticmethod
    def _validate_parenthesis(base_components: list[str | list[str]]) -> None:
        """Validate that every group is opened before it's closed, and that all groups are closed."""

        VALUE_ERROR = ValueError("invalid query string: paren
... [16873 more characters]
````
</details>

Recipe query filters can reach the meal plan too (`meal_entries.date`, both for filtering and ordering), so suggestions have to be excluded there as well. Now implementing.


**17. Bash** 
````
cat > /tmp/e.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

sub("mealie/db/models/household/mealplan.py",
    "from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Table, UniqueConstraint, orm\n",
    """from sqlalchemy import (
    Boolean,
    Column,
    ColumnElement,
    Date,
    Float,
    ForeignKey,
    Integer,
    String,
    Table,
    UniqueConstraint,
    orm,
    sql,
)
""")
sub("mealie/db/models/household/mealplan.py",
    "    text: FilterableColumn[str] = mapped_column(String, nullable=False)\n",
    """    text: FilterableColumn[str] = mapped_column(String, nullable=False)
    suggested: FilterableColumn[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=sql.false())
    \"\"\"A wish that nobody has accepted yet. It isn't part of the plan.\"\"\"
""")
sub("mealie/db/models/household/mealplan.py",
    """    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(""", """    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(""")
p = Path("mealie/db/models/household/mealplan.py")
p.write_text(p.read_text().rstrip("\n") + """

    @classmethod
    def relationship_criteria(cls) -> ColumnElement[bool]:
        return cls.suggested.is_(False)
""")

sub("mealie/db/models/_model_base.py", "from sqlalchemy import Integer\n", "from sqlalchemy import ColumnElement, Integer\n")
sub("mealie/db/models/_model_base.py", """    @classmethod
    def normalize(""", """    @classmethod
    def relationship_criteria(cls) -> ColumnElement[bool] | None:
        \"\"\"Limits which rows a query filter or ordering sees when it reaches this model through a relationship\"\"\"
        return None

    @classmethod
    def normalize(""")

b = "mealie/services/query_filter/builder.py"
sub(b, """            join_conditions.append(relationship.primaryjoin)
""", """            join_conditions.append(relationship.primaryjoin)
            if (criteria := relationship.mapper.class_.relationship_criteria()) is not None:
                join_conditions.append(criteria)
""")
sub(b, """        for relationship_attr, uselist in reversed(relationships):
            element""", """        for relationship_attr, uselist in reversed(relationships):
            relationship = cast(RelationshipProperty, relationship_attr.property)
            if (criteria := relationship.mapper.class_.relationship_criteria()) is not None:
                element = sa.and_(element, criteria)

            element""")

sub("mealie/schema/meal_plan/new_meal.py", """    recipe_scale: Annotated[float, Field(gt=0)] = 1.0

    @field_validator""", """    recipe_scale: Annotated[float, Field(gt=0)] = 1.0
    suggested: bool = False
    \"\"\"Only read on create. Afterwards, accepting the suggestion is the only way to change it.\"\"\"


... [16296 more characters]
````
<details><summary>result, 1947 chars</summary>

````
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        check=True,
        ^^^^^^^^^^^
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
 M mealie/core/exceptions.py
 M mealie/db/models/_model_base.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/query_filter/builder.py
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-25-00.00.00_7d4b2e9c1f86_add_meal_plan_suggested.py
````
</details>

The code generator stopped at the TypeScript step because frontend dependencies aren't installed. Checking what it wrote and whether I can install them.


**18. Bash** 
````
uv run --frozen ruff check --fix mealie/schema >/dev/null; uv run --frozen ruff format mealie tests; git status --short; sed -n 200,265p dev/code-generation/gen_ts_types.py; which pnpm; grep -n '"packageManager"\|json-schema-to-typescript\|json2ts' frontend/package.json dev/code-generation/gen_ts_types.py pyproject.toml
````
<details><summary>result, 3790 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
713 files left unchanged
 M mealie/core/exceptions.py
 M mealie/db/models/_model_base.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/query_filter/builder.py
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-25-00.00.00_7d4b2e9c1f86_add_meal_plan_suggested.py
    ignore_dirs = ["__pycache__", "static", "_mealie"]

    skipped_files: list[Path] = []
    skipped_dirs: list[Path] = []
    failed_modules: list[Path] = []

    generator_inputs = []
    for module in schema_path.iterdir():
        if module.is_dir() and module.stem in ignore_dirs:
            skipped_dirs.append(module)
            continue

        if not module.is_dir() or not module.joinpath("__init__.py").is_file():
            skipped_files.append(module)
            continue

        ts_out_name = module.name.replace("_", "-") + ".ts"
        out_path = types_dir.joinpath(ts_out_name)

        try:
            path_as_module = path_to_module(module)
            models = extract_pydantic_models(import_module(path_as_module))
            generator_inputs.append((module, path_as_module, out_path, models))
        except Exception:
            failed_modules.append(module)
            log.exception(f"Module Error: {module}")

    out_paths: list[Path] = []
    models = {model for *_, module_models in generator_inputs for model in module_models}
    with forbid_extra_fields(models):
        for module, path_as_module, out_path, _ in generator_inputs:
            try:
                generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
                clean_output_file(out_path)
                out_paths.append(out_path)
            except Exception:
                failed_modules.append(mo
... [1290 more characters]
````
</details>

**19. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/household/__init__.py | head -30; (cd frontend && timeout 400 pnpm install --frozen-lockfile 2>&1 | tail -15); git status --short frontend
````
<details><summary>result, 1743 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/new_meal.py |  2 +
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 9 files changed, 100 insertions(+), 98 deletions(-)
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..3d4a230 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -69,24 +69,18 @@ from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenC
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
 __all__ = [
-    "HouseholdPreferencesCreate",
-    "HouseholdPreferencesOut",
-    "HouseholdPreferencesSave",
-    "HouseholdPreferencesUpdate",
+    "GroupRecipeActionCreate",
+    "GroupRecipeActionOut",
+    "GroupRecipeActionPagination",
+    "GroupRecipeActionPayload",
+    "GroupRecipeActionSave",
+    "GroupRecipeActionType",
+    "SetPermissions",
     "WebhookCreate",
     "WebhookOut",
     "WebhookPagination",
     "WebhookSave",
     "WebhookType",
-    "GroupEventNotifierCreate",
-    "GroupEventNotifierOptions",
-    "GroupEventNotifierOptionsOut",
-    "GroupEventNotifierOut",
-    "GroupEventNotifierPrivate",
-    "GroupEventNotifierSave",
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 349ms using pnpm v11.28.12
````
</details>

The `__init__.py` changes are only reordering noise from the generator, so I'll revert them.


**20. Bash** 
````
git checkout -q mealie/schema/*/__init__.py && ls frontend/node_modules | head; ls frontend/node_modules/.bin | grep -i json2ts; sed -n 100,140p dev/code-generation/gen_ts_types.py; ls ~/.npm ~/.local/share/pnpm 2>/dev/null | head; uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -3; git status --short
````
<details><summary>result, 2471 chars</summary>

````
@mdi
@nuxt
@nuxtjs
@stylistic
@types
@vite-pwa
@vitejs
@vitest
@vue
@vueuse
        return line.split(" ")[2]

    def extract_property_type_name(line: str) -> str:
        # Looking for " fieldName: FieldType;" or " fieldName: FieldType & string;"
        if not (line.startswith("  ") and ":" in line):
            return ""

        return line.split(":")[1].strip().split(";")[0]

    def extract_interface_name(line: str) -> str:
        # Looking for "export interface InterfaceName {"
        if not (line.startswith("export interface") and "{" in line):
            return ""

        return line.split(" ")[2]

    def is_comment_line(line: str) -> bool:
        s = line.strip()
        return s.startswith("/*") or s.startswith("*")

    def clean_output_file(file: Path) -> None:
        """
        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
        Our Python code (hopefully) doesn't have any duplicate enum names, or types with numbers in them,
        so we can safely remove the numbers.

        To do this, we read the output line-by-line and replace any type names that contain numbers with
        the same type name, but without the numbers.

        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
        otherwise we could just fix pydantic2ts.
        """

        # First pass: build a map of type names to their numberless counterparts and lines to skip
        replacement_map = {}
        lines_to_skip = set()
        wait_for_semicolon = False
        wait_for_close_bracket = False
        skip_comments = False
        with open(file) as f:
            for i, line in enumerate(f.readlines()):
/root/.local/share/pnpm:
store

/root/.npm:
_cacache
_logs
_update-notifier-last-checked
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/core/exceptions.py
 M mealie/db/models/_model_base.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/query_filter/builder.py
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-25-00.00.00_7d4b2e9c1f86_add_meal_plan_suggested.py
````
</details>

**21. Bash** 
````
sed -n '/^\[env\]/,/^\[tasks/p' mise.toml; ls package.json 2>/dev/null; grep -rn "json-schema-to-typescript\|json2ts" mise.toml frontend/package.json package.json docker 2>/dev/null; ls frontend/node_modules/.bin | wc -l; PRODUCTION=false uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -5; git status --short tests
````
<details><summary>result, 1333 chars</summary>

````
[env]
DEFAULT_GROUP = "Home"
DEFAULT_HOUSEHOLD = "Family"
PRODUCTION = "false"
# Install from the committed lockfile; never re-resolve. Required because the
# rolling `exclude-newer` cooling window (pyproject [tool.uv]) would otherwise
# make every `uv run`/`uv sync` re-resolve and fail on in-window pins.
UV_FROZEN = "1"
API_PORT = "9000"
API_DOCS = "True"
TOKEN_TIME = "256"
SMTP_HOST = "localhost"
SMTP_PORT = "1025"
SMTP_FROM_NAME = "MealieDev"
SMTP_FROM_EMAIL = "mealie@example.com"
SMTP_AUTH_STRATEGY = "NONE"
BASE_URL = "http://localhost:3000"
# Local overrides; listed after the defaults so they take precedence
_.file = [".dev.env", ".env"]

[settings]
# A mise.lock from a newer mise can't be read by the older mise in the dev container and CI
lockfile = false

[tasks.setup]
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
13
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
[12/25/26 11:52:43] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
````
</details>

`json2ts` is a tool pinned in `mise.toml`. I'll install that exact version into a temporary folder inside the repo and run the type generator with it.


**22. Bash** 
````
timeout 300 npm install --prefix .codegen-tools json-schema-to-typescript@16.0.0 2>&1 | tail -3; PATH=$PWD/.codegen-tools/node_modules/.bin:$PATH PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -8; git status --short; git diff --stat frontend
````
<details><summary>result, 1896 chars</summary>

````
8 packages are looking for funding
  run `npm fund` for details
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/_model_base.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/query_filter/builder.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? .codegen-tools/
?? mealie/alembic/versions/2026-12-25-00.00.00_7d4b2e9c1f86_add_meal_plan_suggested.py
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 31 +++++++++++++++++++++++--------
 2 files changed, 24 insertions(+), 9 deletions(-)
````
</details>

**23. Bash** 
````
git diff frontend; rm -rf .codegen-tools; grep -n '"lint"\|prettier\|eslint' frontend/package.json | head
````
<details><summary>result, 3240 chars</summary>

````
diff --git a/frontend/app/lib/api/types/analytics.ts b/frontend/app/lib/api/types/analytics.ts
index 43cb236..f0eb9d4 100644
--- a/frontend/app/lib/api/types/analytics.ts
+++ b/frontend/app/lib/api/types/analytics.ts
@@ -1,5 +1,5 @@
 /* tslint:disable */
-
+/* eslint-disable */
 /**
 /* This file was automatically generated from pydantic models by running pydantic2ts.
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..23dcdf6 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
@@ -16,14 +17,15 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryCreate {
-  date: string;
-  endDate?: string | null;
-  entryType?: PlanEntryType;
-  title?: string;
-  text?: string;
-  recipeId?: string | null;
-  recipeScale?: number;
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
+  targetStartDate: string;
+  mode?: PlanEntryCopyMode;
+}
+export interface PlanEntryCopyOut {
+  created: PlanEntryOut[];
+  skippedDays: string[];
 }
 export interface PlanEntryOut {
   date: string;
@@ -33,6 +35,7 @@ export interface PlanEntryOut {
   text: string;
   recipeId: string | null;
   recipeScale: number;
+  suggested: boolean;
   id: number;
   groupId: string;
   userId: string;
@@ -91,6 +94,16 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: string[];
 }
+export interface PlanEntryCreate {
+  date: string;
+  endDate?: string | null;
+  entryType?: PlanEntryType;
+  title?: string;
+  text?: string;
+  recipeId?: string | null;
+  recipeScale?: number;
+  suggested?: boolean;
+}
 export interface PlanEntryReorderUpdate {
   date: string;
   endDate?: string | null;
@@ -104,6 +117,7 @@ export interface PlanEntrySave {
   text?: string;
   r
... [740 more characters]
````
</details>

Generator output for `meal-plan.ts` is good; the header change in `analytics.ts` is only the missing lint step, so I'll revert that one. Now the tests.


**24. Bash** 
````
git checkout -q frontend/app/lib/api/types/analytics.ts && git diff tests/utils; grep -n "households_mealplans" -A2 tests/utils/api_routes/__init__.py; sed -n 1,80p tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py; grep -n "^def test\|dispatch\|publish\|event_bus\|monkeypatch" tests/integration_tests/user_household_tests/test_group_mealplan.py | head -60; cat tests/integration_tests/user_household_tests/test_group_mealplan_ical.py | sed -n 1,70p; grep -rn "get_all_translations" tests | head -3
````
<details><summary>result, 11346 chars</summary>

````
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..b910da2 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -439,6 +439,11 @@ def households_mealplans_item_id(item_id):
     return f"{prefix}/households/mealplans/{item_id}"
 
 
+def households_mealplans_item_id_accept(item_id):
+    """`/api/households/mealplans/{item_id}/accept`"""
+    return f"{prefix}/households/mealplans/{item_id}/accept"
+
+
 def households_mealplans_rules_item_id(item_id):
     """`/api/households/mealplans/rules/{item_id}`"""
     return f"{prefix}/households/mealplans/rules/{item_id}"
108:households_mealplans = "/api/households/mealplans"
109-"""`/api/households/mealplans`"""
110:households_mealplans_copy = "/api/households/mealplans/copy"
111-"""`/api/households/mealplans/copy`"""
112:households_mealplans_ical = "/api/households/mealplans/ical"
113-"""`/api/households/mealplans/ical`"""
114:households_mealplans_random = "/api/households/mealplans/random"
115-"""`/api/households/mealplans/random`"""
116:households_mealplans_reorder = "/api/households/mealplans/reorder"
117-"""`/api/households/mealplans/reorder`"""
118:households_mealplans_rules = "/api/households/mealplans/rules"
119-"""`/api/households/mealplans/rules`"""
120:households_mealplans_today = "/api/households/mealplans/today"
121-"""`/api/households/mealplans/today`"""
122-households_members = "/api/households/members"
--
432:def households_mealplans_ical_token(token):
433-    """`/api/households/mealplans/ical/{token}`"""
434-    return f"{prefix}/households/mealplans/ical/{token}"
--
437:def households_mealplans_item_id(item_id):
438-    """`/api/households/mealplans/{item_id}`"""
439-    return f"{prefix}/households/mealplans/{item_id}"
--
442:def households_mealplans_item_id_accept(item_id):
443-    """`/api/households/mealplans/{item_id}/accept`"""
444-    return f"{prefix}/households/mealplans/{item_id}/accept"
--
447:def households_mealplans_rules_item_id(item_id):
448-    """`/api/households/mealplans/rules/{item_id}`"""
449-    return f"{prefix}/households/mealplans/rules/{item_id}"
from datetime import UTC, datetime, timedelta
from uuid import UUID

from pydantic import UUID4

from mealie.schema.household.webhook import WebhookSave, WebhookType
from mealie.services.event_bus_service.event_bus_listeners import WebhookEventListener
from mealie.services.event_bus_service.event_types import (
    Event,
    EventBusMessag
... [8846 more characters]
````
</details>

**25. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py <<'EOF'
import random
from datetime import UTC, date, datetime, timedelta
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_bus_listeners import WebhookEventListener
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import (
    INTERNAL_INTEGRATION_ID,
    Event,
    EventBusMessage,
    EventDocumentType,
    EventOperation,
    EventTypes,
    EventWebhookData,
)
from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def t(key: str) -> str:
    return get_locale_provider().t(key)


def random_day() -> date:
    """A day no other test is likely to use, so lists only hold what the test put there"""
    return date(2100, 1, 1) + timedelta(days=random.randrange(100_000))


def create_entry(api_client: TestClient, user: TestUser, day: date, **kwargs) -> dict:
    data = {"date": day.isoformat(), "entryType": "dinner", "title": random_string(), **kwargs}
    response = api_client.post(api_routes.households_mealplans, json=data, headers=user.token)
    assert response.status_code == 201
    return response.json()


def list_entries(api_client: TestClient, user: TestUser, first: date, last: date | None = None, **params) -> list[dict]:
    params = {"start_date": first.isoformat(), "end_date": (last or first).isoformat(), "perPage": -1, **params}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def snapshot(api_client: TestClient, user: TestUser, first: date, last: date) -> list[dict]:
    return list_entries(api_client, user, first, last, include_suggestions=True, include_week_entries=True)


def reorder_day(day: date, *entries: dict) -> dict:
    return {"date": day.isoformat(), "entryIds": [entry["id"] for entry in entries]}


def assert_refused(response, status_code: int, key: str) -> None:
    assert response.status_code == status_code
    assert response.json()["detail"]["message"] == t(key)


@pytest.fixture()
def dispatched(monkeypatch: pytest.MonkeyPatch) -> list[EventTypes]:
    events: list[EventTypes] = []

    def dispatch(self, *args, **kwargs):
        events.append(kwargs["event_type"])

    monkeypatch.setattr(EventBusService, "dispatch", dispatch)
    return events


def test_anyone_can_suggest_and_nobody_is_notified(
    api_client: TestClient, unprivileged_user: TestUser, dispatched: list[EventTypes]

... [15983 more characters]
````
<details><summary>result, 3966 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 714 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T11:53:56: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T11:53:56: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T11:53:56: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T11:53:56: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T11:53:56: Secrets directory '/run/secrets' does not exist
[INFO
... [1466 more characters]
````
</details>

**26. Bash** 
````
export PRODUCTION=false; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/test_meal_plan_suggested_migration.py 2>&1 | grep -E "^(FAILED|ERROR|E )|passed|failed|^tests.*Error" | head -50
````
<details><summary>result, 308 chars</summary>

````
E       KeyError: 'lastMade'
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:141: KeyError
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py::test_suggestion_is_left_out_of_today_feed_webhooks_and_nightly_job
1 failed, 229 passed in 18.56s
````
</details>

One test used the wrong endpoint for `lastMade`. I'll also add a planned meal as a control, so the webhook, feed and nightly job assertions can't pass just because nothing ran.


**27. Bash** 
````
export PRODUCTION=false && python3 - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py"
s=open(p).read()
start=s.index("def test_suggestion_is_left_out_of_today")
end=s.index("def test_accept_plans_the_suggestion")
body=s[start:end]
body=body.replace('''    recipe = unique_user.repos.recipes.create(
        RecipeDraft(user_id=unique_user.user_id, group_id=UUID(unique_user.group_id), name=random_string())
    )
    today''','''    recipe, planned_recipe = (
        unique_user.repos.recipes.create(
            RecipeDraft(user_id=unique_user.user_id, group_id=UUID(unique_user.group_id), name=random_string())
        )
        for _ in range(2)
    )
    today''')
body=body.replace('''recipeId=str(recipe.id))
''','''recipeId=str(recipe.id))
    planned = create_entry(api_client, unique_user, today, recipeId=str(planned_recipe.id))
''')
body=body.replace('''    assert suggestion["id"] not in [e["id"] for e in response.json()]
''','''    today_ids = [e["id"] for e in response.json()]
    assert planned["id"] in today_ids
    assert suggestion["id"] not in today_ids
''')
body=body.replace('''    assert f"UID:mealplan-{suggestion['id']}-" not in feed.text
''','''    assert f"UID:mealplan-{planned['id']}-" in feed.text
    assert f"UID:mealplan-{suggestion['id']}-" not in feed.text
''')
body=body.replace('''    for sent in published:
        assert suggestion["id"] not in [e.id for e in sent.document_data.webhook_body]
''','''    sent_ids = [e.id for e in published[0].document_data.webhook_body]
    assert planned["id"] in sent_ids
    assert suggestion["id"] not in sent_ids
''')
start2=body.index("    create_mealplan_timeline_events()")
body=body[:start2]+'''    create_mealplan_timeline_events()

    def last_made(slug: str) -> str | None:
        url = api_routes.households_self_recipes_recipe_slug(slug)
        response = api_client.get(url, headers=unique_user.token)
        return response.json()["lastMade"] if response.json() else None

    assert last_made(planned_recipe.slug)
    assert last_made(recipe.slug) is None
    timeline = unique_user.repos.recipe_timeline_events.page_all(
        PaginationQuery(page=1, per_page=-1, query_filter=f'recipe_id="{recipe.id}"')
    )
    assert [e for e in timeline.items if e.subject.startswith("recipe.made-this")] == []


'''
s=s[:start]+body+s[end:]
open(p,'w').write(s)
EOF
uv run --frozen ruff format tests 2>&1|tail -1; uv run --frozen ruff check mealie tests 2>&1|tail -3
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py 2>&1 | grep -E "^(FAILED|ERROR|E )|passed|failed" | head -30
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests tests/unit_tests/services_tests tests/unit_tests/repository_tests tests/unit_tests/schema_tests tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/test_*migration.py tests/unit_tests/test_meal_plan_suggested_migra
... [193 more characters]
````
<details><summary>result, 4512 chars</summary>

````
224 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
99 passed in 27.78s
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_
... [2012 more characters]
````
</details>

25 failures are in recipe CRUD and the NLP parser. I'll check whether they happen without my change too, and run the repository's semgrep rules.


**28. Bash** 
````
export PRODUCTION=false; T="tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py"; uv run --frozen pytest -n 3 -p no:logging $T 2>&1 | tail -1; git stash -u -q && uv run --frozen pytest -n 3 -p no:logging $T 2>&1 | tail -1; git stash pop -q; git status --short; sed -n '/^\[tasks."py:semgrep"\]/,/^\[tasks."py:check/p' mise.toml; which semgrep
````
<details><summary>result (error), 1179 chars</summary>

````
Exit code 1
[INFO|init_users|L62] 2026-12-25T11:57:21: Generating Default User
[INFO|init_users|L62] 2026-12-25T11:58:12: Generating Default User
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/_model_base.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/query_filter/builder.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-00.00.00_7d4b2e9c1f86_add_meal_plan_suggested.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
?? tests/unit_tests/test_meal_plan_suggested_migration.py
[tasks."py:semgrep"]
description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
run = [
  "semgrep scan --test --metrics off --config .semgrep/authz.yml .semgrep/authz.py",
  "semgrep scan --test --metrics off --config .semgrep/xss.yml .semgrep/xss.py",
  "semgrep scan --error --metrics off --config .semgrep mealie",
]

[tasks."py:check"]
````
</details>

**29. Bash** 
````
export PRODUCTION=false; T="tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py"; git stash -u -q && uv run --frozen pytest -n 3 -p no:logging $T 2>&1 | grep -E "[0-9]+ (passed|failed)" | tail -2; git stash pop -q; git status --short | wc -l; uv run --frozen pytest -n 3 -p no:logging $T 2>&1 | grep -E "[0-9]+ (passed|failed)" | tail -2; uv run --frozen semgrep --version 2>&1 | tail -1
````
<details><summary>result, 116 chars</summary>

````
23 failed, 92 passed in 42.71s
14
24 failed, 91 passed in 41.47s
  Caused by: No such file or directory (os error 2)
````
</details>

The baseline fails too, but the counts differ (23 without my change, 24 with it), so I'll compare the failing test names.


**30. Bash** 
````
export PRODUCTION=false; T="tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py"; run(){ uv run --frozen pytest -n 3 -p no:logging $T 2>&1 | grep ^FAILED | sed 's/ - .*//' | sort; }; git stash -u -q && run > /tmp/base.txt; git stash pop -q; run > /tmp/new.txt; wc -l /tmp/base.txt /tmp/new.txt; diff /tmp/base.txt /tmp/new.txt; git status --short | wc -l; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py 2>&1 | grep -E "^E " | sort | uniq -c | sort -rn | head
````
<details><summary>result, 411 chars</summary>

````
  24 /tmp/base.txt
  24 /tmp/new.txt
  48 total
2c2
< FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
---
> FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
14
      4 E       assert 404 == 200
      4 E        +  where 404 = <Response [404 Not Found]>.status_code
      1 E       AssertionError: assert 'i6fvf21po2-1' != 'i6fvf21po2-1'
````
</details>

**31. Bash** 
````
export PRODUCTION=false; F=tests/integration_tests/user_recipe_tests/test_recipe_crud.py; for i in 1 2; do uv run --frozen pytest -p no:logging "$F::test_duplicate" "$F::test_read_update" 2>&1 | tail -1; done; git diff --stat; grep -n "suggest\|^## Meal Planner\|^### Meal\|## Meal" -i docs/docs/documentation/getting-started/features.md | head; sed -n 75,100p docs/docs/documentation/getting-started/features.md
````
<details><summary>result, 3198 chars</summary>

````
2 failed in 1.55s
2 failed in 1.60s
 frontend/app/lib/api/types/meal-plan.ts           |  31 ++++--
 mealie/core/exceptions.py                         |  16 +++
 mealie/db/models/_model_base.py                   |   7 +-
 mealie/db/models/household/mealplan.py            |  23 ++++-
 mealie/lang/messages/en-US.json                   |   5 +
 mealie/repos/repository_meals.py                  |  90 +++++++++++++++--
 mealie/routes/households/controller_mealplan.py   | 117 +++++++++++++++-------
 mealie/schema/meal_plan/new_meal.py               |   2 +
 mealie/services/query_filter/builder.py           |   6 ++
 tests/integration_tests/test_route_permissions.py |   1 +
 tests/utils/api_routes/__init__.py                |   5 +
 11 files changed, 248 insertions(+), 55 deletions(-)
81:## Meal Planning
- Pasta Sides: Recipes that have both the **Side** category and the **Pasta** tag
- Dessert Breads: Recipes that have both the **Bread** category and the **Dessert** tag
- Seafood: Recipes with an ingredient whose food carries the **Fish** label

[Cookbooks Demo](https://demo.mealie.io/g/home/cookbooks){ .md-button .md-button--primary }

## Meal Planning

Mealie uses a calendar like view to help you plan your meals. It shows you the previous day and the next 6 days by default. You can toggle through the calendar by clicking the arrows on the top of the page. In editor mode, you can use the random recipe buttons or manually add an entry.

In edit mode, drag entries to reorder them within a day or move them to another day. Your order is saved and also shown in the planner's view mode. Newly added entries are placed after the last entry of the same meal type, without rearranging existing entries.

Integrations can also [reorder meal plan entries through the API](api-usage.md#meal-plan-ordering).

!!! tip
    You can also add a "Note" type entry to your meal plan when you want to include something that might not have a specific recipes. This is great for leftovers, or for ordering out.

Each recipe on your meal plan has its own serving size, which you can adjust right from the planner without changing the recipe itself. When you add a day or the whole plan to a shopping list, the ingredient quantities follow the serving sizes you've planned, and opening a recipe from the planner shows it at that size too.

[Meal Planner Demo](https://demo.mealie.io/household/mealplan/planner/view){ .md-button .md-button--primary }

### Planner Rules

The meal planner has the concept 
... [698 more characters]
````
</details>

**32. Bash** 
````
export PRODUCTION=false; F=tests/integration_tests/user_recipe_tests/test_recipe_crud.py; git stash -u -q && uv run --frozen pytest -p no:logging "$F::test_duplicate" "$F::test_read_update" 2>&1 | tail -1; git stash pop -q
python3 - <<'EOF'
p="docs/docs/documentation/getting-started/features.md"
s=open(p).read()
old="Integrations can also [reorder meal plan entries through the API](api-usage.md#meal-plan-ordering).\n"
assert s.count(old)==1
s=s.replace(old, old+"""
The API also supports suggested meals. Everybody in a household can add a suggestion to the meal plan. A suggestion is not part of the plan until a user with permission to manage the household accepts it. Users without that permission can change, move, or remove only the meals that they added.
""")
open(p,'w').write(s)
EOF
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log: suggested meals

- **`mise run dev:generate` (minor).** `mise` is not available. I ran `dev/code-generation/main.py` directly. It needs `PRODUCTION=false` from `mise.toml`, or the route generator fails on settings validation.
- **TypeScript type generation (major).** `json2ts` was not installed. I installed `json-schema-to-typescript@16.0.0` (the version in `mise.toml`) into a temporary folder in the repo, then removed it.
- **Lint step of the type generator (minor).** `pnpm lint --fix` failed because the frontend dependencies are incomplete. The generated `meal-plan.ts` did not get an ESLint pass. I did not run frontend lint or tests.
- **Generator noise (minor).** The schema generator reordered `__all__` in many `mealie/schema/*/__init__.py` files, and the type generator changed a header in `analytics.ts`. I reverted both.
- **`py:semgrep` (minor).** `semgrep` is not installed. I did not run these rules.
- **Existing test failures (minor).** Tests in `test_recipe_crud.py` and `test_nlp_parser.py` fail without my change too (24 failures in each run). The exact names in `test_recipe_crud.py` differ between runs.
- **Guess: order within a day (minor).** A user without manage permission can change the order within one day, also around other people's meals. The request names changes, moves to another day, and removals.
- **Guess: recipe deletion (major).** To delete a recipe also removes its meal plan entries, including other people's. The request limits the work to meal plan paths, so I did not change this.
EOF
git add -A && git status --short && git commit -q -F - <<'EOF'
feat: add suggested meals to the meal plan

Household members can add a meal plan entry with `suggested`. A user with
the permission to manage the household accepts it with
`POST /households/mealplans/{item_id}/accept`.

A suggestion is not part of the plan. Only the list with
`include_suggestions=true` shows it. Recipe query filters and ordering do not
see it.

Users without that permission can change, move to another day, or remove only
their own entries.
EOF
git log
... [50 more characters]
````
<details><summary>result, 1121 chars</summary>

````
2 failed in 1.87s
M  docs/docs/documentation/getting-started/features.md
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-25-00.00.00_7d4b2e9c1f86_add_meal_plan_suggested.py
M  mealie/core/exceptions.py
M  mealie/db/models/_model_base.py
M  mealie/db/models/household/mealplan.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_meals.py
M  mealie/routes/households/controller_mealplan.py
M  mealie/schema/meal_plan/new_meal.py
M  mealie/services/query_filter/builder.py
M  tests/integration_tests/test_route_permissions.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
A  tests/unit_tests/test_meal_plan_suggested_migration.py
M  tests/utils/api_routes/__init__.py
 .../test_meal_plan_suggested_migration.py          |  34 ++
 tests/utils/api_routes/__init__.py                 |   5 +
 15 files changed, 676 insertions(+), 55 deletions(-)
[This command modified 3 files you've previously read: mealie/routes/households/controller_mealplan.py, mealie/repos/repository_meals.py, mealie/schema/meal_plan/new_meal.py. Call Read before editing.]
````
</details>

Suggested meals are built on the backend and committed as one commit. All 99 meal plan tests pass, but parts of the recipe and parser tests fail both with and without my change.

**What you get**
- Anyone in the household can suggest a meal with `suggested: true`, and nobody is notified. Editing or removing a suggestion is silent too.
- `POST /{id}/accept` needs household management permission. It plans the meal and sends the new meal notification.
- Suggestions are left out of the list (unless you pass `include_suggestions=true`), `/today`, the calendar feed, webhooks, the nightly job and copying.
- Without that permission, people can only change, move or remove their own meals, including through reorder and copy with `replace`. A refused request changes nothing.
- New refusals carry a sentence in `detail.message`.

**Decisions I made for you**
- **Recipe filters:** filtering or sorting recipes by meal plan date also ignores suggestions.
- **Single entry:** `GET /{id}` on a suggestion answers 404, because only the list shows suggestions. Editing and deleting it by ID still work.
- **Order within a day:** anyone can reorder a day, including around other people's meals. Moving someone else's meal to another day or week is refused.
- **Reordering suggestions:** reorder handles planned meals only; including a suggestion answers 409.
- **Accepted meals:** the meal still belongs to whoever suggested it, so they can edit or remove it afterwards.
- **Existing error answers:** I left them as they were, so a few still show nothing in the app, such as the stale-reorder 409.
- **Rolling back the database:** downgrading the migration deletes open suggestions, so they don't turn into planned meals.

**One gap for you to decide on:** deleting a recipe still removes its meal plan entries, including other people's. That happens outside the meal plan paths, so I didn't change it. If "whichever way they do it" should cover this, it needs a follow-up.

**Checks**

| Check | Result |
|---|---|
| Meal plan tests | 99 passed |
| Wider run (household, service, repository, schema, migration, route permission and recipe CRUD tests) | 1449 passed, 25 failed |
| Ruff format and lint | clean |
| mypy | no issues |
| semgrep | not run (not installed) |
| Frontend lint and tests | not run (dependencies incomplete) |

The 25 failures are all in `test_recipe_crud.py` and `test_nlp_parser.py`. Without my change those two files also fail (24 in a full comparison), and which recipe test fails varies between runs.

I regenerated the TypeScript types, but `meal-plan.ts` didn't get its ESLint pass. The work log is in `/work/handoff/worklog.md`.
