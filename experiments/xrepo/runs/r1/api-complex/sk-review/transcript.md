# api-complex / sk-review


**1. Bash** 
````
cd /work/mealie; cat .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph /work/handoff; git log --oneline|head -5; git status
````
<details><summary>result, 2433 chars</summary>

````
---
name: ursus-review
description: Review the quality of a spec graph itself. Use when asked to vet, lint or clean up a graph, check minimalism, find islands, duplicates, ambiguity or stale pins, or review a graph change.
---

# Vet a graph

Checklist: docs `minimalism.md#checklist-for-a-reviewer`; codes: `validation.md`.

1. `ursus check --strict`: every finding is an error to fix first.
2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting.
3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
4. Walk the checklist: atomic nodes, runnable `verification` that is not weak (it must fail if the behavior breaks; no bare grep, file-exists check or test filter that selects no test (list what it selects)), each rule stated once (via `constrains`; a behavior restating the invariant of the domain it `implements`, to make it testable, is fine), decisions with rationale, `ambiguous_propagation` resolved with `supersedes`.
5. **Evidence only.** Keep a finding only if you confirmed it with a command and its output or a file:line; a test gap is a finding only when a node's `verification` claims to cover it. Drop speculation.
6. **Severity.** Mark each finding `blocking` or `nit`. Blocking: the graph would mislead an implementer or a check would pass with the behavior broken: a duplicate or contradicting node, a rule stated twice, a decision conflict without `supersedes`, a decision without a real rationale, a non-atomic or untestable node, a weak or non-matching `verification`. Nit: wording, ordering, optional links, anything a reasonable author could leave as is. When unsure, it is a nit.
7. **Report** a verdict, `findings` if any finding is blocking, else `clean` (nits listed below it), then findings per node id with severity and a proposed fix; apply fixes only when asked (skill `ursus-author`). Done when `check --strict` is clean and every lint finding is fixed or justified.
/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

/work/handoff:

specgraph:
graph.json
nodes
33589fa docs: add the spec graph for the meal plan copy
4f79535 Initial commit
On branch main
nothing to commit, working tree clean
````
</details>

**2. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md validation.md concepts.md edge-types.md node-types.md constraints.md
````
<details><summary>result, 2247 chars</summary>

````
<persisted-output>
Output too large (30.5KB). Full output saved to: /root/.claude/projects/-work-mealie/ffafa7a2-67a6-48a0-9ed6-c3b80fc32808/tool-results/bqhpscizm.txt

Preview (first 2KB):
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
...
</persisted-output>
Shell cwd was reset to /work/mealie
````
</details>

**3. Bash** 
````
cd /work/mealie; git show --stat HEAD; cat specgraph/graph.json; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done; ursus check --strict; echo rc=$?; ursus lint; echo rc=$?; ursus stats
````
<details><summary>result, 4569 chars</summary>

````
commit 33589fa9945222ac802c1eb7375b3fc0348decd9
Author: Dev <dev@localhost>
Date:   Tue Dec 22 11:59:01 2026 +0000

    docs: add the spec graph for the meal plan copy
    
    The graph specifies POST /api/households/mealplans/copy. The code does not implement it yet.
    
    Open decisions:
    - MPCOPY-01 to MPCOPY-09, API-MPCOPY and POL-MPCOPY name tests that implementers must add.
    - DEC-MPCOPY-SLOTS defines which target entries each mode uses.
    - DEC-MPCOPY-EVENT defines the single notification.
    - MPCOPY-06 rejects target dates that are after the last date that Python supports.

 specgraph/graph.json                            | 85 +++++++++++++++++++++++++
 specgraph/nodes/api_contracts/API-MPCOPY.json   | 20 ++++++
 specgraph/nodes/behaviors/MPCOPY-01.json        | 17 +++++
 specgraph/nodes/behaviors/MPCOPY-02.json        | 16 +++++
 specgraph/nodes/behaviors/MPCOPY-03.json        | 13 ++++
 specgraph/nodes/behaviors/MPCOPY-04.json        | 16 +++++
 specgraph/nodes/behaviors/MPCOPY-05.json        | 13 ++++
 specgraph/nodes/behaviors/MPCOPY-06.json        | 16 +++++
 specgraph/nodes/behaviors/MPCOPY-07.json        | 16 +++++
 specgraph/nodes/behaviors/MPCOPY-08.json        | 13 ++++
 specgraph/nodes/behaviors/MPCOPY-09.json        | 13 ++++
 specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json | 28 ++++++++
 specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json | 31 +++++++++
 specgraph/nodes/decisions/DEC-MPCOPY-TX.json    | 22 +++++++
 specgraph/nodes/domains/DOM-MEALPLAN.json       | 22 +++++++
 specgraph/nodes/features/MPCOPY.json            | 26 ++++++++
 specgraph/nodes/policies/POL-MPCOPY.json        | 24 +++++++
 17 files changed, 391 insertions(+)
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "MPCOPY",
      "path": "nodes/features/MPCOPY.json",
      "expectedType": "feature"
    },
    {
      "id": "DOM-MEALPLAN",
      "path": "nodes/domains/DOM-MEALPLAN.json",
      "expectedType": "domain"
    },
    {
      "id": "POL-MPCOPY",
      "path": "nodes/policies/POL-MPCOPY.json",
      "expectedType": "policy"
    },
    {
      "id": "API-MPCOPY",
      "path": "nodes/api_contracts/API-MPCOPY.json",
      "expectedType": "api_contract"
    },
    {
      "id": "DEC-MPCOPY-TX",
      "path": "nodes/decisions/DEC-MPCOPY-TX.json",
      "expectedType": "decision"
    },
    {
      
... [2069 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/specgraph/nodes; for f in */*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 21902 chars</summary>

````
=== api_contracts/API-MPCOPY.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-MPCOPY",
  "type": "api_contract",
  "title": "POST /api/households/mealplans/copy",
  "statement": "Route on the existing meal plan router (GroupMealplanController). Request body PlanEntryCopyCreate (MealieModel): startDate (date, required), endDate (date, required; both days included), targetStartDate (date, required), mode (PlanEntryCopyMode: append | replace | skip; default append). Response 201, PlanEntryCopyOut (MealieOutModel): created (list[PlanEntryOut], the new entries, the same shape as GET returns, including recipe) and skippedDays (list[date]).",
  "verification": [
    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract' passes. The implementer adds this test; it goes through the HTTP API and omits `mode`, asserts status 201, the response keys `created` and `skippedDays` (empty list), that each created item equals the item GET /households/mealplans/{id} returns, and that an unknown mode returns 422. It also copies a day with two entries, the next day and a week entry that starts on the first day, and asserts the documented order of `created`; a copy of an empty range returns 201 with `created` empty."
  ],
  "constraints": [
    "Both schemas live in mealie/schema/meal_plan/new_meal.py. Python names are snake_case (start_date, target_start_date, skipped_days); MealieModel provides the camelCase aliases.",
    "`created` is ordered by date, then day entries before week entries, then position.",
    "A request that copies nothing is not an error: 201 with an empty `created`."
  ],
  "links": {
    "implements": [
      "DOM-MEALPLAN"
    ]
  }
}
=== behaviors/MPCOPY-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY-01",
  "type": "behavior",
  "title": "Copy shifts every entry and keeps its content",
  "expectation": "A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan
... [19402 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/ffafa7a2-67a6-48a0-9ed6-c3b80fc32808/tool-results/bqhpscizm.txt"
}
````
<details><summary>result, 32967 chars</summary>

````
1	# Minimalism properties
2	
3	A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.
4	
5	!!! warning "Status of this page"
6	    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.
7	
8	## 1. Atomic
9	
10	One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".
11	
12	## 2. Executable verification
13	
14	Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).
15	
16	**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:
17	
18	- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
19	- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
20	- it exercises something nearby (a build, a different case) instead of the stated outcome;
21	- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail or not compile), then restore the code;
22	- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing
... [30467 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; ls mealie/routes/households mealie/schema/meal_plan mealie/repos | head -60; cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/repos/repository_meals.py; ls tests/integration_tests/user_household_tests/ | grep -i meal
````
<details><summary>result, 27090 chars</summary>

````
mealie/repos:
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

mealie/routes/households:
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

mealie/schema/meal_plan:
__init__.py
mealplan_ical.py
new_meal.py
plan_rules.py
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
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryType,
    RandomPlanEntryCreate,
)
from mealie.schema.meal_plan.plan_rules import PlanRulesDay
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mea
... [24590 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; cat mealie/lang/providers.py mealie/pkgs/i18n/json_provider.py 2>/dev/null | head -80; grep -n "Mealplan\|class EventDocumentDataBase\|BulkData" -A6 mealie/services/event_bus_service/event_types.py | head -60; grep -rn "document_data\.\(mealplan\|date\)\|EventMealplan" mealie --include=*.py | grep -v "controller_mealplan\|event_types.py"; grep -n "def handle_exception" -A20 mealie/routes/_base/mixins.py; grep -rn "def h2_user\|def unique_user" -A8 tests/fixtures; ls tests/unit_tests/services_tests/event_bus_service; head -60 tests/integration_tests/user_household_tests/test_group_mealplan.py
````
<details><summary>result, 8587 chars</summary>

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
94:class EventDocumentDataBase(MealieModel):
95-    document_type: EventDocumentType
96-    operation: EventOperation
97-    ...
98-
99-
100:class EventMealplanData(EventDocumentDataBase):
101-    document_type: EventDocu
... [6087 more characters]
````
</details>

To check the suspected gaps, I'll write a throwaway implementation and the tests exactly as the nodes describe them. Then I'll break one stated property at a time, and revert everything afterwards.


**8. Bash** 
````
mkdir -p /work/handoff; cd /work/mealie; cat > /work/handoff/proto.py <<'EOF'
import pathlib, re
def sub(p, old, new):
    f = pathlib.Path(p); s = f.read_text(); assert old in s, (p, old); f.write_text(s.replace(old, new, 1))

sub("mealie/schema/meal_plan/new_meal.py", "class PlanEntryPagination(PaginationBase):", '''class PlanEntryCopyCreate(MealieModel):
    start_date: datetime.date
    end_date: datetime.date
    target_start_date: datetime.date
    mode: str = "append"

    @model_validator(mode="after")
    def check(self):
        span = (self.end_date - self.start_date).days
        if span < 0 or span > 30:
            raise ValueError("bad range")
        if self.target_start_date.toordinal() + span + 6 > date.max.toordinal():  # BOUND
            raise ValueError("too late")
        return self


class PlanEntryCopyOut(MealieOutModel):
    created: list[PlanEntryOut]
    skipped_days: list[datetime.date]


class PlanEntryPagination(PaginationBase):''')
sub("mealie/schema/meal_plan/new_meal.py", "field_validator\nfrom", "field_validator, model_validator\nfrom")

sub("mealie/repos/repository_meals.py", "    def get_today(", '''    def copy(self, data, user_id):
        span = data.end_date - data.start_date
        offset = data.target_start_date - data.start_date
        def load(a, b):
            return self.session.scalars(
                select(GroupMealPlan)
                .where(GroupMealPlan.date >= a, GroupMealPlan.date <= b, GroupMealPlan.household_id == self.household_id)
                .order_by(GroupMealPlan.date, GroupMealPlan.end_date.is_not(None), GroupMealPlan.position, GroupMealPlan.id)
            ).all()
        try:
            source = load(data.start_date, data.end_date)
            target = load(data.target_start_date, data.target_start_date + span)
            occupied = {(e.date, e.end_date is not None) for e in target}
            skipped = []
            next_pos = {}
            if data.mode == "skip":
                skipped = sorted({d for d, week in occupied if not week})
            if data.mode == "replace":
                for e in target:
                    self.session.delete(e)
            elif data.mode == "append":
                for e in target:
                    k = (e.date, e.end_date is not None)
                    next_pos[k] = max(next_pos.get(k, 0), e.position + 1)
            new = []
            for e in source:
                k = (e.date + offset, e.end_date is not None)
                if data.mode == "skip" and k in occupied:
                    continue
                pos = next_pos.get(k, 0)
                next_pos[k] = pos + 1
                n = GroupMealPlan(session=self.session, date=k[0], end_date=e.end_date + offset if e.end_date else None,
                    position=pos, entry_type=e.entry_type, title=e.title, text=e.text, recipe_id=e.recipe_id,
                    recipe_scale=e.recipe_scale, group_id=self.group_id, user_id=user_id)
                self.session.a
... [9898 more characters]
````
<details><summary>result, 2528 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
            add(api_client, unique_user, s, x)
        add(api_client, unique_user, t, "old")
        calls.clear()
        r = copy(api_client, unique_user, s, s, t, "replace")
        assert len(calls) == 1
        c = calls[0]
        assert c["event_type"].name == "mealplan_entry_created"
        assert c["document_data"].mealplan_ids == [e["id"] for e in r.json()["created"]]
        assert str(c["household_id"]) == unique_user.household_id
>       assert c["message"] == f"3 meal plan entries copied for {t} to {t}"
E       AssertionError: assert 'notification...ntries-copied' == '3 meal plan ...to 2031-05-11'
E         
E         - 3 meal plan entries copied for 2031-05-11 to 2031-05-11
E         + notifications.mealplan-entries-copied

tests/integration_tests/user_household_tests/test_zz_proto.py:64: AssertionError
----------------------------- Captured stdout call -----------------------------
[INFO|_client|L1085] 2026-12-22T12:46:50: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T12:46:50: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T12:46:50: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T12:46:50: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T12:46:50: HTTP Request: POST http://testserver/api/households/mealplans/copy "HTTP/1.1 201 Created"
------------------------------ Captured log call -------------------------------
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/mealplans/copy "HTTP/1.1 201 Created"
=========================== short test summary info ============================
FAILED tests/integration_tests/user_household_tests/test_zz
... [28 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; grep -n -B3 -A3 'mealplan-entries-copied\|"mealplan-entry-created"' mealie/lang/messages/en-US.json; grep -n '^    "[a-z-]*": {' mealie/lang/messages/en-US.json; sed -n 24,75p mealie/pkgs/i18n/json_provider.py
````
<details><summary>result, 2541 chars</summary>

````
113-            "data-migrations": "Data Migrations",
114-            "data-export": "Data Export",
115-            "data-import": "Data Import",
116:            "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}",
117:    "mealplan-entry-created": "Meal Plan Entry Created",
118-            "mealplan-entry-updated": "Meal Plan Entry Updated",
119-            "mealplan-entry-deleted": "Meal Plan Entry Deleted",
120-            "shopping-list-created": "Shopping List Created",
--
134-            "label-deleted": "Label Deleted"
135-        },
136-        "test-message-body": "This is a test notification from Mealie.",
137:        "mealplan-entry-created": "Meal plan entry created for {date} for {entry_type}",
138-        "mealplan-entry-updated": "Meal plan entry updated for {date} for {entry_type}",
139-        "mealplan-entry-deleted": "Meal plan entry deleted for {date} for {entry_type}",
140-        "mealplan-range-entry-created": "Meal plan entry created for {date} to {end_date} for {entry_type}",
2:    "generic": {
5:    "recipe": {
68:    "mealplan": {
80:    "user": {
86:    "group": {
89:    "exceptions": {
98:    "notifications": {
144:    "datetime": {
153:    "emails": {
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
                return translation_value  # ty
... [41 more characters]
````
</details>

The failure was my prototype's fault: I put the translation key in the wrong section. I'll fix that, then run the baseline and the mutations.


**10. Bash** 
````
cd /work/mealie; git checkout -q mealie/lang/messages/en-US.json
python3 -I - <<'EOF'
import pathlib
p=pathlib.Path("mealie/lang/messages/en-US.json"); s=p.read_text(); a='"mealplan-entry-created": "Meal plan entry created'
assert a in s
p.write_text(s.replace(a,'"mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}",\n        '+a,1))
EOF
T=tests/integration_tests/user_household_tests/test_zz_proto.py
uv run --frozen pytest -q -p no:cacheprovider $T 2>&1 | tail -5; uv run --frozen python /work/handoff/mutate.py 2>&1 | grep -v UV_NATIVE
uv run --frozen pytest -q -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service 2>&1 | tail -3
uv run --frozen pytest -q -p no:cacheprovider 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract' 2>&1 | tail -3; echo rc=${PIPESTATUS[0]}
````
<details><summary>result, 1351 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
.....                                                                    [100%]
M1 commit inserts, then delete in a 2nd commit -> .                                                                        [100%]
M2 week copies all get position 0 -> .                                                                        [100%]
M3 drop +6 from date bound -> FAILED tests/integration_tests/user_household_tests/test_zz_proto.py::test_range
M4 source query not household-scoped -> .....                                                                    [100%]
M5 event date/end_date wrong -> .                                                                        [100%]
M6 notify even when the write fails -> ..                                                                       [100%]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
..................................................                       [100%]
[INFO|init_users|L62] 2026-12-22T12:48:50: Generating Default User
ERROR: file or directory not found: tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract

rc=4
````
</details>

**11. Bash** 
````
cd /work/mealie; sed -i '/^run("M1/,$d' /work/handoff/mutate.py; cat >> /work/handoff/mutate.py <<'EOF'
run("M3b date bound +1 instead of +6",[(S,"span + 6 >","span + 1 >")],"range")
EOF
uv run --frozen python /work/handoff/mutate.py 2>&1 | grep -v UV_NATIVE
git checkout -q -- mealie; rm tests/integration_tests/user_household_tests/test_zz_proto.py /work/handoff/proto.py /work/handoff/mutate.py
git status --short; ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor**: ursus-review says a test gap counts only when a node's `verification` claims to cover it; minimalism.md says any stated property left unpinned makes a verification weak. In a spec-only graph every verification is a prose description of a future test, so the two rules give different answers (e.g. MPCOPY-01's recipe constraint). Wanted one rule. Used the skill's "when unsure, nit".
- **major**: the skill and minimalism.md describe checking a verification by running or mutating it, but say nothing about spec-only graphs where the tests do not exist. Wanted guidance on how to confirm a weak described test. Wrote a throwaway implementation and tests from the node text, mutated it, then reverted.
EOF
````
<details><summary>result, 143 chars</summary>

````
M3b date bound +1 instead of +6 -> .                                                                        [100%]
ok: 0 error(s), 0 warning(s)
````
</details>

**Verdict: findings.** `ursus check --strict` is clean (0 errors, 0 warnings), `ursus lint` reports 0 findings, and the graph is one connected component. The problems are in the content: six described tests would pass with the stated behavior broken, and two decisions repeat rules that behaviors already state.

To check the tests, I wrote a throwaway implementation and tests following the node descriptions, broke one property at a time, then reverted everything. A "survives" result below means my version of the described test still passed. An implementer could write a stricter test, but the node doesn't require it.

## Blocking

| Node | Problem and evidence | Proposed fix |
|---|---|---|
| **MPCOPY-08** | It says "if any write fails", but the test only fails an insert. Committing the inserts first and the replace deletions in a second commit survives. A failed delete would then leave the copies behind. | Add a case with a `before_delete` listener that raises in replace mode, and assert the plan is unchanged. |
| **MPCOPY-05** | "Append and position order apply to the week list" is never asserted. Giving every copied week entry position 0 survives. | Put a week entry on the target date and two hand-ordered week entries on a source date. Assert the resulting order and that the existing position is unchanged. |
| **MPCOPY-09** | "A copy that fails sends none" is not in the test. Sending a notification from the error path survives. | Record `dispatch` during a forced failure and assert there are no calls. |
| **DEC-MPCOPY-EVENT** | It says "Covered by the test of MPCOPY-09", but that test checks neither `date` nor `end_date`. Sending the source dates instead of the target dates in the event data survives. `operation` and "after the commit" aren't listed in the test either. | Assert `document_data.date`, `end_date` and `operation` in MPCOPY-09, with a multi-day range. The failure case above covers part of "after the commit". |
| **MPCOPY-06** | The `+ 6 days` limit is not pinned. Changing it to `+ 1` survives, because the only case is `9999-12-31`. | For a one-day range, assert 201 for target `9999-12-25` and 422 for `9999-12-26`. |
| **POL-MPCOPY** | The household test says h2's entries must not "appear in `created`". Copies get new ids, so comparing ids can never fail. With an unscoped source query, my id-based test still passed. | Give both households source entries with distinct titles, and assert that `created` holds exactly the caller's titles. |
| **DEC-MPCOPY-SLOTS** | Rule stated twice. Its replace, skip and week rules repeat the expectations and constraints of MPCOPY-03, 04 and 05 (which it also `constrains`). A later edit to one copy could contradict the other. | Keep the observable rules in the behaviors. Cut the decision to the choices and their rationale: selection by start date, and week entries don't make a day occupied. |
| **DEC-MPCOPY-EVENT** | Rule stated twice. "Exactly one event" and "a copy that creates nothing publishes nothing" are also in MPCOPY-09. | Leave when and how often to notify in MPCOPY-09. Keep the event type, data shape and message in the decision. |

## Nits
- **MPCOPY-01:** the test has no recipe from another household, although a constraint says to copy it as is. It also doesn't assert that the source entries stay unchanged.
- **MPCOPY-05:** it combines selection, ordering and skip behavior, and could be split.
- **MPCOPY-06:** the test asserts 422 but not "changes nothing".
- **DEC-MPCOPY-TX:** its only verification is a manual review. That is acceptable once MPCOPY-08 also covers failed deletes.

## Other checks
- The existing meal plan and event bus tests named by POL-MPCOPY pass (50 tests).
- A named test that doesn't exist yet makes pytest exit with code 4, so the new test names can't pass by selecting nothing.

No fixes are applied and the repository is unchanged. The work log is at `/work/handoff/worklog.md`.
