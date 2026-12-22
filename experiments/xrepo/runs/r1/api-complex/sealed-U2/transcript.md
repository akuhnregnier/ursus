# api-complex / sealed-U2


**1. Bash** 
````
git log --oneline | head -5 && git status && git show --stat HEAD && cat /work/handoff/worklog.md 2>/dev/null; cat mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/routes/households/controller_mealplan.py; cat mealie/services/event_bus_service/event_types.py
````
<details><summary>result, 2160 chars</summary>

````
<persisted-output>
Output too large (34.8KB). Full output saved to: /root/.claude/projects/-work-mealie/82c1bc81-4893-41ec-826b-a7fde5bae486/tool-results/b67o1t1ye.txt

Preview (first 2KB):
58295d7 feat: add an endpoint to copy a stretch of the meal plan
1e6a172 Initial commit
On branch main
nothing to commit, working tree clean
commit 58295d705355393826605581e2fc59390b5f699e
Author: Dev <dev@localhost>
Date:   Tue Dec 22 12:04:56 2026 +0000

    feat: add an endpoint to copy a stretch of the meal plan
    
    POST /api/households/mealplans/copy copies the household's day and week
    entries from startDate through endDate so that the first day lands on
    targetStartDate. The mode (append, replace or skip) decides what happens
    to entries already on the target days. The copy runs in one transaction
    and publishes no meal plan events.
    
    Backend only. The TypeScript types were not regenerated because the
    frontend dependencies are not installed.

 mealie/repos/repository_meals.py                   | 102 +++++-
 mealie/routes/households/controller_mealplan.py    |  13 +
 mealie/schema/meal_plan/__init__.py                |  18 +-
 mealie/schema/meal_plan/new_meal.py                |  41 ++-
 .../test_group_mealplan_copy.py                    | 357 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 6 files changed, 525 insertions(+), 8 deletions(-)
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select

from mealie.core.exceptions import MealPlanEntriesChanged
from mealie.db.models.household import GroupMealPlan
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
...
</persisted-output>
````
</details>

**2. Bash** 
````
cat mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 28177 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select

from mealie.core.exceptions import MealPlanEntriesChanged
from mealie.db.models.household import GroupMealPlan
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific weekday
        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
            current_entry.end_date is not None
        )

        if schedule_changed:
            previous_date = current_entry.date
            previous_is_week = current_entry.end_date is not None
            new_data["position"] = self._insert_position(
                new_date,
                new_end_date,
                new_data.get("entry_type", current_entry.entry_type),
            )
            current_entry.date = new_date
            current_entry.end_date = new_end_date
            self.session.flush()
            self._renumber_positions_in_source_list(previous_date, previous_is_week)

        return super().update(match_value, new_data)

    def _insert_position(self, date_value: date, end_date_value: date | None, entry_type: str) -> int:
        if not self.household_id:
            raise Exception("household_id not set")

        entries = self.session.scalars(
            select(GroupMealPlan)
            # select the destination list: day entries when end_date_value is None, or week entries otherwise
            .where(
                GroupMealPlan.date == date_value,
                GroupMealPlan.end_date.is_not(None) if end_date_value is not None else GroupMealPla
... [25677 more characters]
````
</details>

**3. Bash** 
````
cat mealie/services/event_bus_service/event_types.py; cat mealie/services/event_bus_service/event_bus_service.py
````
<details><summary>result, 9791 chars</summary>

````
from __future__ import annotations

import datetime as dt
import uuid
from datetime import UTC, date, datetime
from enum import Enum, auto
from typing import TYPE_CHECKING, Any

from pydantic import UUID4, SerializeAsAny, field_validator

from ...schema._mealie.mealie_model import MealieModel

if TYPE_CHECKING:
    from mealie.lang.providers import Translator

INTERNAL_INTEGRATION_ID = "mealie_generic_user"


class EventTypes(Enum):
    """
    The event type defines whether or not a subscriber should receive an event.

    Each event type is represented by a field on the subscriber repository, therefore any changes
    made here must also be reflected in the database (and likely requires a database migration).

    If you'd like more granular control over the metadata of the event, e.g. events for sub-records
    (like shopping list items), modify the event document type instead (which is not tied to a database entry).
    """

    # used internally and cannot be subscribed to
    test_message = auto()
    webhook_task = auto()

    recipe_created = auto()
    recipe_updated = auto()
    recipe_deleted = auto()

    user_signup = auto()

    data_migrations = auto()
    data_export = auto()
    data_import = auto()

    mealplan_entry_created = auto()
    mealplan_entry_updated = auto()
    mealplan_entry_deleted = auto()

    shopping_list_created = auto()
    shopping_list_updated = auto()
    shopping_list_deleted = auto()

    cookbook_created = auto()
    cookbook_updated = auto()
    cookbook_deleted = auto()

    tag_created = auto()
    tag_updated = auto()
    tag_deleted = auto()

    category_created = auto()
    category_updated = auto()
    category_deleted = auto()

    label_created = auto()
    label_updated = auto()
    label_deleted = auto()


class EventDocumentType(Enum):
    generic = "generic"

    user = "user"

    category = "category"
    cookbook = "cookbook"
    mealplan = "mealplan"
    shopping_list = "shopping_list"
    shopping_list_item = "shopping_list_item"
    recipe = "recipe"
    recipe_bulk_report = "recipe_bulk_report"
    recipe_timeline_event = "recipe_timeline_event"
    tag = "tag"
    label = "label"


class EventOperation(Enum):
    info = "info"

    create = "create"
    update = "update"
    delete = "delete"


class EventDocumentDataBase(MealieModel):
    document_type: EventDocumentType
    operation: EventOperation
    ...


class EventMealplanData(EventDocumentDataBase):
    document_type: EventDocument
... [7291 more characters]
````
</details>

**4. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; cat mealie/lang/providers.py mealie/pkgs/i18n/*.py; python3 -c "import json;print(json.load(open('mealie/lang/messages/en-US.json'))['notifications'])"; grep -rn "publish_event\|translator\|self\.t(" mealie/routes/households/controller_shopping_lists.py mealie/routes/_base/base_controllers.py | head -30
````
<details><summary>result, 25750 chars</summary>

````
from datetime import date, timedelta
from uuid import UUID

from fastapi.testclient import TestClient
from sqlalchemy import event

from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The users are shared by the whole module, so every test works in its own year to stay independent


def day(start: date, offset: int) -> str:
    return (start + timedelta(days=offset)).isoformat()


def create_entry(
    api_client: TestClient, user: TestUser, entry_date: str, title: str = "", week: bool = False, **fields
) -> dict:
    payload = {"date": entry_date, "entryType": "dinner", "title": title or random_string(), **fields}
    if week:
        payload["endDate"] = day(date.fromisoformat(entry_date), 6)

    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201
    return response.json()


def get_entries(api_client: TestClient, user: TestUser, start: str, end: str) -> list[dict]:
    """Day and week entries in the range, ordered by date and position"""
    response = api_client.get(
        api_routes.households_mealplans,
        params={"start_date": start, "end_date": end, "include_week_entries": True, "perPage": -1},
        headers=user.token,
    )
    assert response.status_code == 200
    return response.json()["items"]


def titles_by_date(entries: list[dict]) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    for entry in entries:
        result.setdefault(entry["date"], []).append(entry["title"])
    return result


def post_copy(api_client: TestClient, user: TestUser, start: str, end: str, target: str, mode: str | None = None):
    payload = {"startDate": start, "endDate": end, "targetStartDate": target}
    if mode:
        payload["mode"] = mode

    return api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)


def copy_entries(
    api_client: TestClient, user: TestUser, start: str, end: str, target: str, mode: str | None = None
) -> dict:
    response = post_copy(api_client, user, start, end, target, mode)
    assert response.status_code == 201, response.text
    return response.json()


def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
    start = date(2101, 1, 10)
    target = date(2101, 2, 10)
    recipe
... [23250 more characters]
````
</details>

**5. Bash** 
````
sed -n 180,230p mealie/routes/_base/base_controllers.py; cat mealie/services/event_bus_service/event_bus_listeners.py; grep -rn "|" mealie/lang/messages/en-US.json | head; grep -rn "count=" mealie/routes mealie/services | head; grep -rn "dispatch" tests | head -10; ls tests/unit_tests/services_tests/event_bus_service; grep -n "locale\|messages\|en-US" tests/unit_tests/*lang* tests/unit_tests/**/*locale* 2>/dev/null | head
````
<details><summary>result, 2201 chars</summary>

````
<persisted-output>
Output too large (391.6KB). Full output saved to: /root/.claude/projects/-work-mealie/82c1bc81-4893-41ec-826b-a7fde5bae486/tool-results/b6s7kwdaz.txt

Preview (first 2KB):
class BaseCrudController(BaseUserController):
    """
    Base class for all CRUD controllers to facilitate common CRUD functions.
    """

    event_bus: EventBusService = Depends(EventBusService.as_dependency)

    def publish_event(
        self,
        event_type: EventTypes,
        document_data: EventDocumentDataBase,
        group_id: UUID4,
        household_id: UUID4 | None,
        message: str = "",
    ) -> None:
        self.event_bus.dispatch(
            integration_id=self.integration_id,
            group_id=group_id,
            household_id=household_id,
            event_type=event_type,
            document_data=document_data,
            message=message,
        )
import contextlib
import json
from abc import ABC, abstractmethod
from collections.abc import Generator
from datetime import UTC, datetime
from typing import cast
from urllib.parse import parse_qs, urlencode, urlsplit, urlunsplit

from fastapi.encoders import jsonable_encoder
from pydantic import UUID4
from sqlalchemy import and_, or_, select
from sqlalchemy.orm.session import Session
from sqlalchemy.sql.elements import ColumnElement

from mealie.db.db_setup import session_context
from mealie.db.models.household.webhooks import GroupWebhooksModel
from mealie.repos.repository_factory import AllRepositories
from mealie.schema.household.group_events import GroupEventNotifierPrivate
from mealie.schema.household.webhook import WebhookOut

from .event_types import Event, EventDocumentType, EventTypes, EventWebhookData
from .publisher import ApprisePublisher, PublisherLike, WebhookPublisher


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
...
</persisted-output>
````
</details>

**6. Bash** 
````
sed -n 30,200p mealie/services/event_bus_service/event_bus_listeners.py; grep -n '"[^"]*": ".* | ' mealie/lang/messages/en-US.json | head -5; grep -rn "count=" --include=*.py mealie | head; grep -rn "dispatch" --include=*.py tests | head; ls tests/unit_tests/services_tests/event_bus_service; grep -n "mealplan-range-entry" -B3 -A3 mealie/lang/messages/en-US.json
````
<details><summary>result, 8882 chars</summary>

````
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
                repos.group_event_notifier.multi_query({"enabled": True}, override_schema=GroupEventNotifierPrivate),
            )

            urls = [notifier.apprise_url for notifier in notifiers if getattr(notifier.options, event.event_type.name)]
            urls = AppriseEventListener.update_urls_with_event_data(urls, event)

        return urls

    def publish_
... [6382 more characters]
````
</details>

**7. Bash** 
````
cat > /tmp/impl.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

f = "mealie/services/event_bus_service/event_types.py"
sub(f, "class EventUserSignupData(", '''class EventMealplanBulkData(EventDocumentDataBase):
    document_type: EventDocumentType = EventDocumentType.mealplan
    operation: EventOperation = EventOperation.create
    mealplan_ids: list[int]
    date: date
    end_date: dt.date


class EventUserSignupData(''')

f = "mealie/schema/meal_plan/new_meal.py"
sub(f, '''    mode: PlanEntryCopyMode = PlanEntryCopyMode.append

''', '''    mode: PlanEntryCopyMode = PlanEntryCopyMode.append

    @property
    def target_end_date(self) -> date:
        """The last day that is copied to (included)"""
        return self.end_date + (self.target_start_date - self.start_date)

''')

f = "mealie/repos/repository_meals.py"
sub(f, '''        target_end_date = data.end_date + offset
''', '')
sub(f, "self._entries_between(data.target_start_date, target_end_date)", "self._entries_between(data.target_start_date, data.target_end_date)")

f = "mealie/routes/households/controller_mealplan.py"
sub(f, '''    EventMealplanData,
''', '''    EventMealplanBulkData,
    EventMealplanData,
''')
sub(f, '''        try:
            return self.repo.copy(data, self.user.id)
        except Exception as ex:
            self.mixins.handle_exception(ex)
''', '''        try:
            result = self.repo.copy(data, self.user.id)
        except Exception as ex:
            self.mixins.handle_exception(ex)

        # one notification for the whole copy, rather than one per entry
        if result.created:
            self.publish_event(
                event_type=EventTypes.mealplan_entry_created,
                document_data=EventMealplanBulkData(
                    mealplan_ids=[entry.id for entry in result.created],
                    date=data.target_start_date,
                    end_date=data.target_end_date,
                ),
                group_id=self.group_id,
                household_id=self.household_id,
                message=self.t(
                    "notifications.mealplan-entries-copied",
                    count=len(result.created),
                    date=data.target_start_date,
                    end_date=data.target_end_date,
                ),
            )

        return result
''')

f = "mealie/lang/messages/en-US.json"
sub(f, '''for {date} to {end_date} for {entry_type}"
    },''', '''for {date} to {end_date} for {entry_type}",
        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}"
    },''')

f = "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
sub(f, '''from fastapi.testclient import TestClient
''', '''import pytest
from fastapi.testclient import TestClient
... [3045 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

The implementation is in. I'm tidying one muddled step in the new test, then running the tests, lint and type checks.


**8. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"); s = p.read_text()
a = s.index("    # everything is skipped\n"); b = s.index("    # a failed copy\n")
s = s[:a] + '''    # everything is skipped
    result = copy_entries(api_client, unique_user, day(start, 0), day(start, 0), day(target, 1), "skip")
    assert result["created"] == []
    assert len(calls) == 1

''' + s[b:]
p.write_text(s)
EOF
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service 2>&1 | tail -20
uv run --frozen ruff format . ; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
uv run --frozen pytest -n 3 tests -k "lang or locale or translat or i18n or event" 2>&1 | tail -5; git status --short; git diff --stat
````
<details><summary>result, 4110 chars</summary>

````
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-22T12:07:06: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-22T12:07:06: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-22T12:07:06: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-22T12:07:06: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-22T12:07:06: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T12:07:06: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T12:07:06: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future 
... [1610 more characters]
````
</details>

**9. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service 2>&1 | grep -E "passed|failed|^FAILED|^ERROR" | tail -15
uv run --frozen pytest -n 3 -q tests -k "lang or locale or translat or i18n or event" 2>&1 | grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR " | tail -15
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**10. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service > /tmp/t1.log 2>&1; echo $?; tail -c 1500 /tmp/t1.log
uv run --frozen pytest -n 3 tests -k "lang or locale or translat or i18n or event" > /tmp/t2.log 2>&1; echo $?; tail -c 1500 /tmp/t2.log
````
<details><summary>result, 3003 chars</summary>

````
0
7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-22T12:10:40: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T12:10:40: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-22T12:10:40: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-22T12:10:40: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-22T12:10:40: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-22T12:10:40: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-22T12:10:40: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-22T12:10:40: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-22T12:10:40: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-22T12:10:40: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-22T12:10:40: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T12:10:40: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T12:10:40: Generating Default User
0
7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-22T12:11:37: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T12:11:37: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-22T12:11:37: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-22T12:11:37: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-22T12:11:37: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-22T12:11:37: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-22T12:11:38: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-22T12:11:38: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index u
... [503 more characters]
````
</details>

**11. Bash** 
````
grep -aE "(passed|failed) in|[0-9]+ passed" /tmp/t1.log /tmp/t2.log | tail -5
git add -A && git commit -q -F - <<'EOF'
feat: send one notification for a meal plan copy

A copy that creates entries publishes a single mealplan_entry_created event
with the ids of the new entries and the target date range. A copy that
creates nothing or fails publishes nothing, and entries removed by replace
publish no events.
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 131 chars</summary>

````
/tmp/t1.log:61 passed in 45.24s
/tmp/t2.log:154 passed in 64.79s (0:01:04)
69bf517 feat: send one notification for a meal plan copy
````
</details>

A copy that creates entries now sends one new-meal-plan-entry notification for the whole copy. A copy that creates nothing, or fails, sends none. It's committed as `69bf517`.

**What changed**
- **Event data:** there's a new `EventMealplanBulkData` class in `event_types.py`, carrying the new entry ids and the target date range.
- **Publishing:** the copy route publishes one `mealplan_entry_created` event after the commit, for the caller's household. Entries removed by `replace` publish nothing.
- **Message:** I added `notifications.mealplan-entries-copied`, with singular and plural forms, to `en-US.json` only.
- **Small refactor:** the last target day is now a `target_end_date` property on `PlanEntryCopyCreate`, used by both the repository and the route.
- **Test:** I added `test_copy_mealplan_sends_one_notification`. It covers the three-entry and single-entry messages, plus the empty-range, fully-skipped and failed copies.

**Checks**
- **Copy, meal plan and event bus tests:** 61 passed.
- **Tests matching language, locale, translation or event:** 154 passed.
- **Lint and types:** `ruff format`, `ruff check mealie tests` and `mypy mealie` were clean.

I didn't run the full test suite. No schema or route changed in a way that needs code generation.

I followed the brief in full and had nothing to record in the worklog.

**Translations:** until Crowdin translates the new key, a request with a non-English `Accept-Language` gets the raw key `notifications.mealplan-entries-copied` as the notification text. The translator doesn't fall back to English for missing keys, so this applies to any newly added string.
