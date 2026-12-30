# 1-1 / 5b


**1. Bash** 
````
cd /work/mealie; git status; git log --oneline | head -5; ls docs/product; cat docs/product/README.md; mkdir -p /work/handoff 2>/dev/null; ls /work/handoff
````
<details><summary>result, 3961 chars</summary>

````
On branch main
nothing to commit, working tree clean
12f1a77 fix: answer a refused clean-up request with a sentence and correct its record
66a5c39 feat: clean up the foods that are not in use
f1be738 test: cover the cookbook limit between save attempts and correct the numbering rule
e8dfeb3 feat: number names without brackets and allow 50 cookbooks
62383ff test: cover what a change of size leaves alone and correct its record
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
- A commit that rightly touches only one side says so in its messa
... [1461 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; ls -R; cat general.md; for f in accounts/* cooking/*; do echo "=== $f"; cat $f; done
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
.:
README.md
accounts
cooking
general.md

./accounts:
administration
general.md
users

./accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./cooking/households:
general.md
members-and-invitations.md
notices.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

./cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

./cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
trips.md
web-app-pages.md
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists, notices and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
There are two exceptions: whoever holds the household's secret feed address can read the meal plan's calendar feed, and changing the size of a recipe for good also adjusts the planned meals of that recipe in the other households of the group, without showing them.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales ar
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; sed -n '/^### What the pr/,$p' general.md
````
<details><summary>result, 17039 chars</summary>

````
### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

### A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
Days stored as moments slipped to the day before for some people.

### Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422.
People lost the Sunday of their week.

### A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it.
Older apps wiped what they didn't know about.

### A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it.
Half-done changes had to be found and repaired by hand.

### Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for.
Entries with equal names or dates showed up twice while others never appeared.

### Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
Phone pictures lay sideways and could reveal where a family lives.

### A removed file is really gone

When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
Files stayed reachable without sign-in after people thought they had taken them away.

### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place.
If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The on
... [14539 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product/cooking; cat general.md
````
<details><summary>result, 17839 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.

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

Why: An update must not be able to move a stored item out of the scope of the household that is changing it
... [15339 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product/cooking; cat households/general.md households/notices.md households/members-and-invitations.md recipes/comments-ratings-sharing/share-links.md
````
<details><summary>result, 17800 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations, statistics and notices, under /api/households.

## Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

## The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

## Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

## Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household.
A household that still has users cannot be deleted.
# Notices

## A household has a notice board

Every member can post a notice: a title, a text and optionally until, the last day on which it is shown.
It shows who posted it, with the name they had then.
The web app has no page for it; the board is reached under /api/households/notices.

## A notice is shown up to its last day

The board shows the notices of one's own household up to and including their day until, the newest posted first, all at once.
Without a day it is shown for 14 days after posting, and at most 180 days ahead can be chosen.
A day in the past is accepted and the notice is not shown.
Days change at midnight UTC.

## Changing a notice keeps its day and its place

A change sets title and text anew; without until the day stays as it was.
The notice keeps who posted it and its place in the order.
A notice that is no longer shown can still be changed, also to show it again, and taken down.

## Only the author or a manager changes a notice

The member who posted it and whoever may manage the household can change it and take it down; other members get 403.
Another household's notice does not exist: 404.

## The board goes with its household

When a household, which then has no members, is deleted, its notices are deleted too, whoever posted them.

## Notices tell nobody

Posting, changing and taking down a notice sends no notification and no webhook.
# Members and invitations

## An invitation gives no more than the inviter has
... [15300 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; grep -rniE "notice|expir|timedelta\(days|days=1[48]0?|\b14\b|\b180\b" mealie --include=*.py -i | grep -v "alembic/versions\|lang/messages" | head -60; grep -rniE "notice|expire|14 days|180" docs/product | grep -v "cooking/general.md\|notices.md"
````
<details><summary>result, 15539 chars</summary>

````
mealie/routes/recipe/shared_routes.py:28:    if token_summary and token_summary.is_expired:
mealie/routes/recipe/shared_routes.py:33:            logger.exception(f"Failed to delete expired token {token_id}")
mealie/routes/households/controller_notices.py:13:from mealie.schema.household.notice import HouseholdNoticeCollection, HouseholdNoticeCreate, HouseholdNoticeOut
mealie/routes/households/controller_notices.py:16:_FIELD_MESSAGE_KEYS = {"title": "notice.invalid-title", "text": "notice.invalid-text", "until": "notice.invalid-until"}
mealie/routes/households/controller_notices.py:19:class NoticeRoute(APIRoute):
mealie/routes/households/controller_notices.py:31:                message = translator.t(_FIELD_MESSAGE_KEYS.get(field, "notice.invalid-request"))
mealie/routes/households/controller_notices.py:39:router = APIRouter(prefix="/households/notices", tags=["Households: Notices"], route_class=NoticeRoute)
mealie/routes/households/controller_notices.py:43:class HouseholdNoticeController(BaseUserController):
mealie/routes/households/controller_notices.py:46:        return self.repos.household_notices
mealie/routes/households/controller_notices.py:48:    @router.get("", response_model=HouseholdNoticeCollection)
mealie/routes/households/controller_notices.py:50:        return HouseholdNoticeCollection(items=self.repo.get_shown())
mealie/routes/households/controller_notices.py:52:    @router.post("", response_model=HouseholdNoticeOut, status_code=201)
mealie/routes/households/controller_notices.py:53:    def create_one(self, data: HouseholdNoticeCreate, idempotency_key: str | None = Header(None)):
mealie/routes/households/controller_notices.py:56:    @router.put("/{item_id}", response_model=HouseholdNoticeOut)
mealie/routes/households/controller_notices.py:57:    def update_one(self, item_id: str, data: HouseholdNoticeCreate):
mealie/routes/households/controller_notices.py:58:        notice = self._get_changeable(item_id)
mealie/routes/households/controller_notices.py:59:        return self.repo.change(notice.id, data)
mealie/routes/households/controller_notices.py:61:    @router.delete("/{item_id}", response_model=HouseholdNoticeOut)
mealie/routes/households/controller_notices.py:63:        notice = self._get_changeable(item_id)
mealie/routes/households/controller_notices.py:64:        self.repo.delete(notice.id)
mealie/routes/households/controller_notices.py:65:        return notice
mealie/routes/households/controller_notices.py:67:    def _get_changeable(se
... [13039 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; cat mealie/schema/household/notice.py mealie/routes/households/controller_notices.py mealie/repos/repository_household_notices.py mealie/db/models/household/notice.py 2>/dev/null; ls mealie/repos mealie/db/models/household; grep -n -B2 -A10 '"notice"' mealie/lang/messages/en-US.json; ls tests/integration_tests/user_household_tests/ tests/unit_tests; grep -rln notice tests; git log -3 --stat; git log --all --oneline -S"at most after 180" 
````
<details><summary>result, 17961 chars</summary>

````
import datetime
import re
from typing import Annotated

from pydantic import UUID4, ConfigDict, StringConstraints, field_validator

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel

NOTICE_DEFAULT_DAYS = 14
NOTICE_MAX_DAYS = 180
_DAY_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}")


class HouseholdNoticeCreate(MealieModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
    until: datetime.date | None = None
    """The last day on which the notice is shown"""

    @field_validator("until", mode="before")
    @classmethod
    def validate_is_day(cls, value):
        # pydantic would also take timestamps and date-times for a date
        if value is None or type(value) is datetime.date:
            return value
        if isinstance(value, str) and _DAY_PATTERN.fullmatch(value):
            return value
        raise ValueError("must be a date as YYYY-MM-DD")

    @field_validator("until")
    @classmethod
    def validate_not_too_far_ahead(cls, value: datetime.date | None) -> datetime.date | None:
        if value and value > get_utc_now().date() + datetime.timedelta(days=NOTICE_MAX_DAYS):
            raise ValueError(f"must be at most {NOTICE_MAX_DAYS} days ahead")
        return value


class HouseholdNoticeCreatedBy(MealieOutModel):
    id: UUID4
    full_name: str | None = None
    model_config = ConfigDict(from_attributes=True)


class HouseholdNoticeOut(MealieOutModel):
    id: UUID4
    title: str
    text: str
    until: datetime.date
    created_by: HouseholdNoticeCreatedBy
    model_config = ConfigDict(from_attributes=True)


class HouseholdNoticeCollection(MealieOutModel):
    items: list[HouseholdNoticeOut]
from collections.abc import Callable
from functools import cached_property
from uuid import UUID

from fastapi import APIRouter, Header, HTTPException, Request, Response, status
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute

from mealie.lang.providers import get_locale_provider
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.household.notice import HouseholdNoticeCollection, Househo
... [15461 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_household_notices.py; grep -rn "14\|180" mealie/alembic/versions/*notice* | head; grep -rniE "14 days|180 days|NOTICE_|notice" frontend/app --include=*.ts --include=*.vue --include=en-US.json | grep -iE "notice_|household.?notice|180" | head; grep -n "NOTICE\|until" -i docs -r --include=*.md | grep -v docs/product | head
````
<details><summary>result, 20269 chars</summary>

````
from collections.abc import Generator
from datetime import UTC, date, datetime, time, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.db_setup import generate_session
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household.notice import HouseholdNotice, HouseholdNoticeKey
from mealie.lang.providers import get_locale_provider
from mealie.repos import repository_household_notices
from mealie.repos.all_repositories import get_repositories
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def today() -> date:
    return get_utc_now().date()


def post(api_client: TestClient, user: TestUser, **data) -> dict:
    data = {"title": random_string(), "text": random_string()} | data
    response = api_client.post(api_routes.households_notices, json=data, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def shown(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.households_notices, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def set_stored(user: TestUser, notice_id: str, **values) -> None:
    session = user.repos.session
    model = session.query(HouseholdNotice).filter(HouseholdNotice.id == notice_id).one()
    for key, value in values.items():
        setattr(model, key, value)
    session.commit()


@pytest.fixture(autouse=True)
def clean_up(unique_user: TestUser) -> Generator[None]:
    yield
    session = unique_user.repos.session
    session.rollback()
    session.query(HouseholdNotice).delete()
    session.query(HouseholdNoticeKey).delete()
    session.commit()


def test_post_notice(api_client: TestClient, unique_user: TestUser):
    until = (today() + timedelta(days=3)).isoformat()
    data = {"title": "  Cake  ", "text": "  Don't touch the cake in the fridge\n", "until": until}

    notice = post(api_client, unique_user, **data)

    me = api_client.get(api_routes.users_self, headers=unique_user.token).json()
    assert notice == {
        "id": notice["id"],
        "title": "Cake",
        "text": "Don't touch the cake in the fridge",
        "until": until,
        "createdBy":
... [17769 more characters]
````
</details>

I'm reading the notice code and rules, and next checking translations, permission tests and API token expiry before editing.


**9. Bash** 
````
cd /work/mealie; grep -l '"invalid-until"\|change-permission-denied": "Only the member who posted' mealie/lang/messages/*.json; grep -A8 '"notice": {' mealie/lang/messages/de-DE.json; cat mealie/lang/providers.py | head -60; cat mealie/pkgs/i18n/json_provider.py; grep -n -i notice tests/integration_tests/test_route_permissions.py; grep -n -i "expir" -B3 -A3 docs/product/accounts/users/passwords-and-api-tokens.md | head -60
````
<details><summary>result, 4374 chars</summary>

````
mealie/lang/messages/en-US.json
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
            return value
        elif len(values) == 2:
            return values[0] if count == 1 else values[1]
        elif len(values) == 3:
            if count == 0:
                r
... [1874 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/product; wc -c general.md cooking/general.md cooking/households/notices.md
````
<details><summary>result, 89 chars</summary>

````
19967 general.md
17841 cooking/general.md
 1385 cooking/households/notices.md
39193 total
````
</details>

The decisions are settled, so I'm editing now. One catch: a member who can change anyone's notice could also set its last day to yesterday, which amounts to taking it down, so I'm blocking that.


**11. Bash** 
````
cd /work/mealie && cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

s = "mealie/schema/household/notice.py"
sub(s, "NOTICE_DEFAULT_DAYS = 14\nNOTICE_MAX_DAYS = 180", "NOTICE_DEFAULT_DAYS = 30\nNOTICE_MAX_DAYS = 365")

c = "mealie/routes/households/controller_notices.py"
sub(c, """        notice = self._get_changeable(item_id)
        return self.repo.change(notice.id, data)
""", """        notice = self._get_one(item_id)
        # an earlier last day takes the notice off the board sooner, which is taking it down
        if data.until and data.until < notice.until:
            self._check_may_take_down(notice)
        return self.repo.change(notice.id, data)
""")
sub(c, """        notice = self._get_changeable(item_id)
        self.repo.delete""", """        notice = self._get_one(item_id)
        self._check_may_take_down(notice)
        self.repo.delete""")
sub(c, "def _get_changeable(", "def _get_one(")
sub(c, """            raise not_found(self.t("exceptions.no-entry-found"))
        if notice.created_by.id""", """            raise not_found(self.t("exceptions.no-entry-found"))
        return notice

    def _check_may_take_down(self, notice: HouseholdNoticeOut) -> None:
        if notice.created_by.id""")
sub(c, """            raise forbidden(self.t("notice.change-permission-denied"))
        return notice
""", """            raise forbidden(self.t("notice.change-permission-denied"))
""")

l = "mealie/lang/messages/en-US.json"
sub(l, "can change or remove it\"", "can take it down or bring its last day forward\"")
sub(l, "at most 180 days ahead", "at most 365 days ahead")

g = "docs/product/cooking/general.md"
sub(g, "Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.",
"""Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.
Notices are one too: every member may change any of them, but not take another's down.""")
sub(g, """## What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer.
A date more than 180 days ahead is refused with 422.
Share links of recipes are older and keep their 30 days.
""", """## What runs out runs out after 30 days, at most after 365

Whatever ends by itself at a date ends 30 days after it was made if nobody says otherwise, and that date is in the answer.
A date more than 365 days ahead is refused with 422.
Share links of recipes keep their own time.
""")

r = "docs/product/general.md"
sub(r, "The one exception is a recipe: it goes with all that was written about it.",
"The exceptions are a recipe, which goes with all that was written about it, and a notice, which goes with what others added to it.")

n = "docs/pr
... [4451 more characters]
````
<details><summary>result, 2770 chars</summary>

````
20023 docs/product/general.md
17915 docs/product/cooking/general.md
37938 total
[INFO|migration|L611] 2026-12-30T02:30:34: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-30T02:30:34: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-30T02:30:34: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-30T02:30:34: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T02:30:34: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-30T02:30:34: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-30T02:30:34: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T02:30:34: Running upgrade a136609cde0f -> c4e7a1b9d2f6, add shopping trips
[INFO|migration|L611] 2026-12-30T02:30:34: Running upgrade c4e7a1b9d2f6 -> 8b2d5f0c7a41, add answers to recipe comments
[INFO|migration|L611] 2026-12-30T02:30:35: Running upgrade 8b2d5f0c7a41 -> 5e9a3c1b7d24, add idempotency keys of cookbook copies
[INFO|migration|L611] 2026-12-30T02:30:35: Running upgrade 5e9a3c1b7d24 -> 2f7b9d4e6a18, add household notices
[INFO|migration|L611] 2026-12-30T02:30:35: Running upgrade 2f7b9d4e6a18 -> 7c1e4a9d3b52, add recipe scale keys
[INFO|init_db|L134] 2026-12-30T02:30:35: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T02:30:35: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T02:30:35: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
738 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 507 source files
 docs/product/cooking/general.md                    |  9 ++---
 docs/product/cooking/households/notices.md         | 11 +++---
 docs/product/general.md                            |  2 +-
 mealie/lang/messages/en-US.json                 
... [270 more characters]
````
</details>

**12. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_household_notices.py tests/integration_tests/test_route_permissions.py -n 3 -q -p no:logging 2>&1 | grep -E "passed|failed|FAIL|Error" | tail -8; git status --short; git diff docs mealie
````
<details><summary>result, 7932 chars</summary>

````
 M docs/product/cooking/general.md
 M docs/product/cooking/households/notices.md
 M docs/product/general.md
 M mealie/lang/messages/en-US.json
 M mealie/routes/households/controller_notices.py
 M mealie/schema/household/notice.py
 M tests/integration_tests/user_household_tests/test_household_notices.py
diff --git a/docs/product/cooking/general.md b/docs/product/cooking/general.md
index 2df4475..8780c53 100644
--- a/docs/product/cooking/general.md
+++ b/docs/product/cooking/general.md
@@ -5,6 +5,7 @@
 In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
 Otherwise the answer is 403.
 Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.
+Notices are one too: every member may change any of them, but not take another's down.
 
 ## Integration and rule lists are paged, newest first
 
@@ -98,11 +99,11 @@ People disliked going through hundreds of recipes after an update.
 
 Holds in: [Writing and deleting recipes](recipes/recipe-basics/writing-and-deleting.md), [Household preferences](households/preferences-and-profile.md).
 
-## What runs out runs out after 14 days, at most after 180
+## What runs out runs out after 30 days, at most after 365
 
-Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer.
-A date more than 180 days ahead is refused with 422.
-Share links of recipes are older and keep their 30 days.
+Whatever ends by itself at a date ends 30 days after it was made if nobody says otherwise, and that date is in the answer.
+A date more than 365 days ahead is refused with 422.
+Share links of recipes keep their own time.
 
 Holds in: [Share links](recipes/comments-ratings-sharing/share-links.md), [Members and invitations](households/members-and-invitations.md), [Notices](households/notices.md).
 
diff --git a/docs/product/cooking/households/notices.md b/docs/product/cooking/households/notices.md
index 8b01a1e..0f6184c 100644
--- a/docs/product/cooking/households/notices.md
+++ b/docs/product/cooking/households/notices.md
@@ -9,19 +9,22 @@ The web app has no page for it; the board is reached under /api/households/notic
 ## A notice is shown up to its last day
 
 The board shows the notices of one's own household up to and including their day until, the newest posted first, all at once.
-Without a day it is shown for 14 days a
... [5432 more characters]
````
</details>

The test summary didn't show up in the output, so I'm rerunning the tests to read the actual result.


**13. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_household_notices.py tests/integration_tests/test_route_permissions.py -n 3 -q > /tmp/t.log 2>&1; echo exit=$?; grep -nE "[0-9]+ (passed|failed)|^FAILED|^ERROR|no tests" /tmp/t.log | tail; wc -l /tmp/t.log
````
<details><summary>result, 21 chars</summary>

````
exit=0
104 /tmp/t.log
````
</details>

**14. Bash** 
````
grep -v "^\[" /tmp/t.log | head -30; grep -n -A8 "pytest.ini_options" pyproject.toml; uv run --frozen pytest tests/integration_tests/user_household_tests/test_household_notices.py tests/integration_tests/test_route_permissions.py -n 3 -rA --junitxml=/tmp/j.xml > /tmp/t2.log 2>&1; echo exit=$?; grep -o 'testsuite name="pytest" [^>]*' /tmp/j.xml
````
<details><summary>result, 836 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...
bringing up nodes...

........................................................................ [ 42%]
........................................................................ [ 85%]
........................                                                 [100%]
107:[tool.pytest.ini_options]
108-addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
114-testpaths = ["tests"]
115-filterwarnings = [
exit=0
testsuite name="pytest" errors="0" failures="0" skipped="0" tests="168" time="8.159" timestamp="2026-12-30T02:31:25.562932+00:00" hostname="vm"
````
</details>

All 168 tests pass. Next I'm writing the work log and committing.


**15. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- (minor, guess) "Every member may change any notice" would let a member set `until` to a past day, which takes the notice down. Wanted: the request to say whether the day is included. Did: an earlier `until` stays with the author and household managers.
- (minor, guess) "Deleting never takes along what somebody else wrote" (docs/product/general.md) clashes with an author taking down a notice others added to. Wanted: an owner decision. Did: recorded notices as a second exception.
- (minor, guess) "Whatever else ends by itself from now on" could mean the whole product; the recorded rule binds cooking only. Did: changed it where it stands. docs/product/general.md is also at about 20 KB, so moving the rule there would first need a split in its own commit.
- (minor, tool) `pytest -q` adds to `-q` in addopts, so no "N passed" line was printed. Wanted: the counts. Did: reran with --junitxml.
EOF
git add -A && git commit -q -F - <<'EOF'
feat: keep notices longer and let every member change them

A notice is now shown for 30 days unless a day is chosen, and at most 365 days
ahead can be chosen. Every member of the household can change any notice. Taking
down somebody else's notice still takes the author or the permission to manage
the household, and so does bringing its last day forward.
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 66 chars</summary>

````
afa6143 feat: keep notices longer and let every member change them
````
</details>

Notices now stay up for 30 days unless a day is chosen, up to 365, and every household member can change any notice. It's committed as one commit (`afa6143`), backend only.

**Decisions you didn't ask for** (please confirm or overrule):
1. **Only the author or a manager takes a notice down:** other members also can't move the last day earlier, because that takes it off the board sooner. They can move it later.
2. **Deleting never takes along what somebody else wrote:** I made notices an exception, so taking one down also removes what others added. Is that acceptable?
3. **Changing a notice keeps its day and its place:** it still shows only who posted it, not who changed it. Should it show that too?
4. Same entry: a change replaces the whole text, so if two people add at once, the later save silently wins.
5. **What runs out runs out after 30 days, at most after 365:** this still covers only cooking (recipes, meals, households). Should it cover accounts too, such as API tokens added later?

Notices already posted keep the last day they have.

**Checks:**
- **Tests:** the notice and route permission tests passed, 168 in total with no failures. I didn't run the full suite.
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy mealie` passed.
- **Code generation:** not run, since the shape of the API data didn't change.

The work log is at `/work/handoff/worklog.md`.
