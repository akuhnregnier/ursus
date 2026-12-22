# 1 / build-U4


**1. Bash** 
````
cd /work/shiftbook; cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs .claude/skills/*; git log --oneline; git status --short; ls -R . | grep -v __pycache__ | head -50; ls /work/handoff; cat /work/handoff/*.md; cat CLAUDE.md README.md
````
<details><summary>result (error), 4767 chars</summary>

````
Exit code 1
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns
... [2267 more characters]
````
</details>

**2. Bash** 
````
cd /work/shiftbook; cat shiftbook/*.py pyproject.toml tests/conftest.py tests/test_platform.py; cat tests/test_people.py | head -80
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (53.1KB). Full output saved to: /root/.claude/projects/-work-shiftbook/8032e96b-b37f-40bd-9f29-6d362e861e35/tool-results/bwaycve49.txt

Preview (start and end):
"""Bearer token sign-in and roles, as FastAPI dependencies."""

import hashlib
import secrets
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from shiftbook import db
from shiftbook.errors import ApiError

FIRST_COORDINATOR_ID = "first-coordinator"

[… 51.2KB omitted …]
        assert person_id and person_id != "first-coordinator"
        assert person == {"name": "Kim Lee", "email": email, "role": role, "active": True}

        headers = {"Authorization": f"Bearer {token}"}
        assert client.get("/shifts", headers=headers).status_code == 200
        expected = 200 if role == "coordinator" else 403
        assert client.get("/people", headers=headers).status_code == expected
        if role == "volunteer":
            assert_error(add(client, headers, email="new@example.org"), 403, "forbidden")

    assert_error(add(client, admin, email="kIM0@eXAMPLE.ORG"), 409, "email_taken")
    for changes in BAD_PEOPLE:
        # Sent as text so that lone surrogates reach the app as JSON escapes.
        response = client.post(
            "/people",
            headers={**admin, "Content-Type": "application/json"},
            content=json.dumps({**KIM, **changes}),
        )
        assert_error(response, 422, "invalid")
    assert len(everyone(client, admin)) == 3


def test_add_person_compares_emails_by_casefold(client, admin):
    assert add(client, admin, email="straße@example.org").status_code == 201
    assert_error(add(client, admin, email="STRASSE@example.org"), 409, "email_taken")


def test_database_refuses_a_second_equal_email(client, admin, tmp_path):
    add(client, admin)
    connection = sqlite3.connect(tmp_path / "shiftbook.db")
    with pytest.raises(sqlite3.IntegrityError, match="email_key"):
        connection.execute(
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shiftbook/shiftbook; cat auth.py db.py main.py errors.py fields.py times.py clock.py
````
<details><summary>result, 13007 chars</summary>

````
"""Bearer token sign-in and roles, as FastAPI dependencies."""

import hashlib
import secrets
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from shiftbook import db
from shiftbook.errors import ApiError

FIRST_COORDINATOR_ID = "first-coordinator"

_bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class Caller:
    id: str
    role: str


def new_token() -> str:
    return secrets.token_urlsafe(32)


def token_digest(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def _unauthorized() -> ApiError:
    return ApiError("unauthorized", "Please sign in with a valid token.")


def signed_in(
    request: Request,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
) -> Caller:
    if credentials is None:
        raise _unauthorized()
    token = credentials.credentials
    settings = request.app.state.settings
    # Headers arrive decoded as Latin-1; this gives back the bytes that were sent.
    if secrets.compare_digest(token.encode("latin-1"), settings.token.encode()):
        column, value = "id", FIRST_COORDINATOR_ID
    else:
        column, value = "token_hash", token_digest(token)
    with db.connect(settings.db_path) as connection:
        row = connection.execute(
            f"SELECT id, role FROM people WHERE {column} = ? AND active", (value,)
        ).fetchone()
    if row is None:
        raise _unauthorized()
    return Caller(row["id"], row["role"])


SignedIn = Annotated[Caller, Depends(signed_in)]


def coordinator(caller: SignedIn) -> Caller:
    if caller.role != "coordinator":
        raise ApiError("forbidden", "Only coordinators are allowed to do this.")
    return caller


Coordinator = Annotated[Caller, Depends(coordinator)]


@contextmanager
def transaction_as(request: Request, caller: Caller) -> Iterator[sqlite3.Connection]:
    """The transaction for a request that writes.

    Sign-in happens before the body is validated, so it is checked again here, under
    the write lock: the caller may have been deactivated in between.
    """
    with db.transaction(request.app.state.settings.db_path) as connection:
        active = connection.execute(
            "SELECT 1 FROM people WHERE id = ? AND active", (caller.id,)
        ).fetchone()
        if activ
... [10507 more characters]
````
</details>

**4. Bash** 
````
cd /work/shiftbook/shiftbook; cat people.py shifts.py signups.py
````
<details><summary>result, 12978 chars</summary>

````
"""Adding, listing and deactivating people."""

import re
import sqlite3
import unicodedata
import uuid
from typing import Literal

from fastapi import APIRouter, Request
from pydantic import field_validator

from shiftbook import auth, clock, db, promotion, times
from shiftbook.errors import ApiError
from shiftbook.fields import Body, NoFields, text

router = APIRouter()

_EMAIL = re.compile(r"[^@\s]+@[^@\s]+")


class NewPerson(Body):
    name: str
    email: str
    role: Literal["volunteer", "coordinator"]

    @field_validator("name")
    @classmethod
    def _name(cls, value: str) -> str:
        return text(value, 100)

    @field_validator("email")
    @classmethod
    def _email(cls, value: str) -> str:
        value = value.strip()
        if not _EMAIL.fullmatch(value) or any(
            unicodedata.category(char) in ("Cc", "Cs") for char in value
        ):
            raise ValueError("must be an email address such as kim@example.org")
        return value


def public(row: sqlite3.Row) -> dict:
    return {
        "id": row["id"],
        "name": row["name"],
        "email": row["email"],
        "role": row["role"],
        "active": bool(row["active"]),
    }


@router.post("/people", status_code=201)
def add_person(new: NewPerson, request: Request, caller: auth.Coordinator) -> dict:
    person_id = uuid.uuid4().hex
    token = auth.new_token()
    email_key = new.email.casefold()
    with auth.transaction_as(request, caller) as connection:
        if connection.execute("SELECT 1 FROM people WHERE email_key = ?", (email_key,)).fetchone():
            raise ApiError("email_taken", "Someone with this email address already exists.")
        connection.execute(
            "INSERT INTO people (id, name, email, email_key, role, token_hash)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (person_id, new.name, new.email, email_key, new.role, auth.token_digest(token)),
        )
        row = connection.execute("SELECT * FROM people WHERE id = ?", (person_id,)).fetchone()
    return {**public(row), "token": token}


@router.get("/people")
def list_people(request: Request, caller: auth.Coordinator) -> list[dict]:
    with db.connect(request.app.state.settings.db_path) as connection:
        rows = connection.execute("SELECT * FROM people ORDER BY seq").fetchall()
    return [public(row) for row in rows]


@router.post("/people/{person_id}/deactivate")
def deactivate(
    person_id: str, request: Request, caller: auth.Coordinator, body: NoF
... [10478 more characters]
````
</details>

**5. Bash** 
````
cd /work/shiftbook/shiftbook; cat promotion.py swaps.py; cat ../pyproject.toml; cat ../tests/conftest.py; cd ..; ls tests
````
<details><summary>result, 12018 chars</summary>

````
"""Confirmed places: who could take one, and filling free ones from the waiting lists."""

import sqlite3
from datetime import datetime

from shiftbook import times


def overlaps_confirmed(
    connection: sqlite3.Connection,
    person_id: str,
    shift: sqlite3.Row,
    giving_away: str | None = None,
) -> bool:
    """Whether the person holds a place in a shift overlapping this one.

    The place of the signup giving_away, if named, does not count.
    """
    found = connection.execute(
        "SELECT 1 FROM signups JOIN shifts ON shifts.id = signups.shift_id"
        " WHERE signups.person_id = ? AND signups.confirmed_order IS NOT NULL"
        " AND signups.id IS NOT ?"
        " AND shifts.starts_at < ? AND ? < shifts.ends_at",
        (person_id, giving_away, shift["ends_at"], shift["starts_at"]),
    ).fetchone()
    return found is not None


def confirm(connection: sqlite3.Connection, signup_id: str) -> None:
    """Give a signup a place, behind all places given before."""
    connection.execute(
        "UPDATE signups SET confirmed_order ="
        " (SELECT coalesce(max(confirmed_order), 0) + 1 FROM signups)"
        " WHERE id = ?",
        (signup_id,),
    )


def promote(connection: sqlite3.Connection, now: datetime) -> None:
    """Give free places to waiting people (POL-PROMOTE).

    Call at the end of every transaction that frees a place or lets someone take one.
    One pass is enough: giving a place never frees one or makes anyone able to take one.
    """
    shifts = connection.execute(
        "SELECT * FROM shifts WHERE starts_at > ? ORDER BY starts_at, seq", (times.format(now),)
    ).fetchall()
    for shift in shifts:
        (taken,) = connection.execute(
            "SELECT count(confirmed_order) FROM signups WHERE shift_id = ?", (shift["id"],)
        ).fetchone()
        free = shift["places"] - taken
        queue = connection.execute(
            "SELECT id, person_id FROM signups"
            " WHERE shift_id = ? AND confirmed_order IS NULL ORDER BY seq",
            (shift["id"],),
        ).fetchall()
        for signup in queue:
            if free <= 0:
                break
            if not overlaps_confirmed(connection, signup["person_id"], shift):
                confirm(connection, signup["id"])
                free -= 1
"""Swapping shifts: proposing, listing, accepting and declining."""

import sqlite3
import uuid
from datetime import datetime

from fastapi import APIRouter, Request
from pydantic import 
... [9518 more characters]
````
</details>

**6. Bash** 
````
cd /work/shiftbook; cat tests/test_platform.py; cat tests/test_signup.py | head -80
````
<details><summary>result, 16591 chars</summary>

````
import hashlib
import os
import sqlite3
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from helpers import (
    add_person,
    assert_error,
    at_once,
    bearer,
    counts,
    on_shift,
    plan_shift,
    sign_up,
)

from shiftbook import auth, clock, db, errors
from shiftbook.main import app

ROOT = Path(__file__).resolve().parent.parent
SHIFT = {
    "title": "Kitchen",
    "starts_at": "2026-05-01T10:00Z",
    "ends_at": "2026-05-01T12:00Z",
    "places": 2,
}


def test_app_is_importable():
    env = {k: v for k, v in os.environ.items() if not k.startswith("SHIFTBOOK_")}
    subprocess.run(
        [sys.executable, "-c", "from shiftbook.main import app"], cwd=ROOT, env=env, check=True
    )


def test_variables_are_read_at_startup(tmp_path, monkeypatch):
    # The app was imported at the top of this module, before these are set.
    path = tmp_path / "late.db"
    monkeypatch.setenv("SHIFTBOOK_DB", str(path))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", "set-after-import")
    with TestClient(app) as client:
        assert client.get("/shifts", headers=bearer("set-after-import")).status_code == 200
    assert path.exists()


@pytest.mark.parametrize("name", ["SHIFTBOOK_DB", "SHIFTBOOK_TOKEN"])
@pytest.mark.parametrize("value", [None, ""])
def test_startup_fails_without_a_variable(tmp_path, monkeypatch, name, value):
    monkeypatch.setenv("SHIFTBOOK_DB", str(tmp_path / "x.db"))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", "token")
    if value is None:
        monkeypatch.delenv(name)
    else:
        monkeypatch.setenv(name, value)
    with pytest.raises(RuntimeError, match=f"{name} is missing or empty"), TestClient(app):
        pass


def test_data_survives_a_restart(tmp_path, monkeypatch):
    monkeypatch.setenv("SHIFTBOOK_DB", str(tmp_path / "kept.db"))
    monkeypatch.setenv("SHIFTBOOK_TOKEN", "old-token")
    with TestClient(app) as client:
        person = client.post(
            "/people",
            headers=bearer("old-token"),
            json={"name": "Ada", "email": "ada@example.org", "role": "volunteer"},
        ).json()
        client.post("/shifts", headers=bearer("old-token"), json=SHIFT)

    monkeypatch.setenv("SHIFTBOOK_TOKEN", "new-token")
    with TestClient(app) as client:
        assert_error(client.get("/shifts", headers=bearer("old-token")), 401, "unauthorized")
        peo
... [14091 more characters]
````
</details>

**7. Bash** 
````
cd /work/shiftbook; for f in specgraph/nodes/behaviors/{HOURS-01,CAL-01,CAL-02,DIGEST-01,PEOPLE-04}.json; do cat $f; done; cat specgraph/graph.json | head -80; cat /opt/ursus/docs/workflow.md; ursus check --strict
````
<details><summary>result, 17033 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HOURS-01",
  "type": "behavior",
  "title": "Monthly hours per person",
  "expectation": "When a signed-in person sends GET /hours?month=YYYY-MM, the answer is an array of {person_id, name, hours}, where hours sums the lengths of the shifts that started in that UTC month, are over, and in which the person holds a confirmed place.",
  "verification": [
    {
      "command": "uv run pytest tests/test_hours.py::test_hours",
      "asserts": [
        "shifts not over yet, waiting signups and other months do not count; a shift starting in the month and ending in the next counts wholly in its start month",
        "a coordinator sees every active person, with 0 where nothing was worked, plus deactivated people with hours",
        "a volunteer sees exactly one entry, their own",
        "ordered by hours descending, then name, then person_id",
        "a missing or malformed month such as 2026-13 or 2026-1 answers 422"
      ]
    }
  ],
  "constraints": [
    "hours is a JSON number: total seconds / 3600, rounded to 2 decimals."
  ],
  "metadata": {
    "rationale": "Decision for the owner: \"easy to see whom the kitchen can count on\" is met by ordering this list by hours worked. No reliability score, no-show or cancellation statistics."
  },
  "links": {
    "implements": [
      "DOM-SIGNUP",
      "DOM-PERSON"
    ],
    "depends_on": [
      "SIGNUP-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "CAL-01",
  "type": "behavior",
  "title": "Get your calendar address",
  "expectation": "When a signed-in person sends GET /me/calendar, the answer is 200 with {url}, where url is the path /calendar/{secret}.ics of their own feed.",
  "verification": [
    {
      "command": "uv run pytest tests/test_calendar.py::test_calendar_url",
      "asserts": [
        "the same url on every call",
        "different people get different urls",
        "the secret has at least 128 bits of randomness and is neither the sign-in token nor derived from the person id"
      ]
    }
  ],
  "constraints": [
    "secret is secrets.token_urlsafe(32), stored as it is so the url can be shown again. There is no way to rotate it."
  ],
  "links": {
    "depends_on": [
      "PEOPLE-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "CAL-02",
  "type": "behavior",
  "title": "Serve the calendar feed",
  "expectation": "When GET on a p
... [14533 more characters]
````
</details>

**8. Bash** 
````
cd /work/shiftbook; uv sync -q 2>&1|tail -3; uv run python -c '
import icalendar, inspect
from icalendar import Calendar, Event
from datetime import datetime, UTC
print(icalendar.__version__)
from icalendar.parser import escape_char, unescape_char
print(inspect.getsource(escape_char)); print(inspect.getsource(unescape_char))
for t in ["a,b;c\\d", "a\\nb", "a\\Nb", "x\\,y", "c:\\new", "a%2Cb", "é"*200]:
    c=Calendar(); e=Event(); e.add("summary",t); e.add("dtstart",datetime(5,1,1,tzinfo=UTC)); c.add_component(e)
    s=c.to_ical()
    p=Calendar.from_ical(s)
    print(repr(t[:20]), str(p.walk("VEVENT")[0]["summary"])==t, s if len(s)<200 else "")
'; uv run pytest -q 2>&1|tail -3; uvx ruff check .; uvx ruff format --check .
````
<details><summary>result, 4360 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
7.3.3
def _escape_char(text: str | bytes) -> str:
    r"""Format value according to iCalendar TEXT escaping rules.

    Escapes special characters in text values according to :rfc:`5545#section-3.3.11`
    rules.
    The order of replacements matters to avoid double-escaping.

    Parameters:
        text: The text to escape.

    Returns:
        The escaped text with special characters escaped.

    Note:
        The replacement order is critical:

        1. ``\N`` -> ``\n`` (normalize newlines to lowercase)
        2. ``\`` -> ``\\`` (escape backslashes)
        3. ``;`` -> ``\;`` (escape semicolons)
        4. ``,`` -> ``\,`` (escape commas)
        5. ``\r\n`` -> ``\n`` (normalize line endings)
        6. ``"\n"`` -> ``r"\n"`` (transform a newline character to a literal, or raw,
           newline character)
        7. ``"\r"`` -> ``r"\n"`` (transform a lone carriage return to a literal
           newline character)

        Steps 5 to 7 normalize ``\r\n``, ``\n``, or a lone ``\r`` to ``\n``.
        The line-ending normalization is an implementation convenience,
        not part of :rfc:`5545`, which only defines ``\n`` or ``\N`` for an
        intentional line break, and doesn't give an escape form for a lone ``\r``.
    """
    assert isinstance(text, (str, bytes))
    text = to_unicode(text)
    # NOTE: ORDER MATTERS!
    return (
        text.replace(r"\N", "\n")
        .replace("\\", "\\\\")
        .replace(";", r"\;")
        .replace(",", r"\,")
        .replace("\r\n", r"\n")
        .replace("\n", r"\n")
        .replace("\r", r"\n")
    )

def _unescape_char(text: str | bytes) -> str | bytes | None:
    r"""Unescape iCalendar TEXT values.

    Reverses the escaping applied by :func:`_escape_char` according to
    :rfc:`5545#section-3.3.11` TEXT escaping rules.

    Parameters:
        text: The escaped text.

    Returns:
        The unescaped text, or ``None`` if ``text`` is neither ``str`` nor ``bytes``.

    Note:
        The replacement order is critical to avoid double-unescaping:

        1. ``\N`` -> ``\n`` (intermediate step)
        2. ``\r\n`` -> ``\n`` (normalize line endings)
        3. ``\n`` -> newline (unescape newlines)
        4. ``\,`` -> ``,`` (unescape commas)
        5. ``\;`` -> ``;`` (unescape semicolons)
        6. ``\\`` -> ``\`` (unescape backslashes last)
    """
    assert isi
... [1860 more characters]
````
</details>

**9. Bash** 
````
cd /work/shiftbook; uv run python -c '
from icalendar import Calendar, Event, vText
class T(vText):
    def to_ical(self):
        return str(self).replace("\\","\\\\").replace(";","\\;").replace(",","\\,").encode()
for t in ["a\\Nb","a\\\\Nb","a\\nb","\\N","end\\","\\;\\,","a;b,c\\d","%3B \\%2C", "x:y\"z", "é\\N"*60]:
    c=Calendar(); e=Event(); e.add("summary",T(t),encode=False); c.add_component(e)
    s=c.to_ical()
    r=str(Calendar.from_ical(s).walk("VEVENT")[0]["summary"])
    print(repr(t[:20]), r==t, repr(r[:30]), s[30:90])
'
````
<details><summary>result, 1088 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
'a\\Nb' True 'a\\Nb' b'\nSUMMARY:a\\\\Nb\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'a\\\\Nb' True 'a\\\\Nb' b'\nSUMMARY:a\\\\\\\\Nb\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'a\\nb' True 'a\\nb' b'\nSUMMARY:a\\\\nb\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'\\N' True '\\N' b'\nSUMMARY:\\\\N\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'end\\' True 'end\\' b'\nSUMMARY:end\\\\\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'\\;\\,' True '\\;\\,' b'\nSUMMARY:\\\\\\;\\\\\\,\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'a;b,c\\d' True 'a;b,c\\d' b'\nSUMMARY:a\\;b\\,c\\\\d\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'%3B \\%2C' True '%3B \\%2C' b'\nSUMMARY:%3B \\\\%2C\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'x:y"z' True 'x:y"z' b'\nSUMMARY:x:y"z\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n'
'é\\Né\\Né\\Né\\Né\\Né\\Né\\' True 'é\\Né\\Né\\Né\\Né\\Né\\Né\\Né\\Né\\Né\\N' b'\nSUMMARY:\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3\xa9\\\\N\xc3'
````
</details>

**10. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**11. Bash** 
````
cd /work/shiftbook
python3 - <<'EOF'
import re
def sub(p, a, b, c=1):
    s=open(p).read(); assert s.count(a)>=1, (p,a); open(p,'w').write(s.replace(a,b) if c==0 else s.replace(a,b,c))
p='shiftbook/shifts.py'
sub(p,'_WITH_COUNTS','WITH_COUNTS',0)
p='shiftbook/db.py'
sub(p,'''            CHECK (status IN ('proposed', 'accepted', 'declined'))
    )
    """,
''','''            CHECK (status IN ('proposed', 'accepted', 'declined'))
    )
    """,
    # A table of its own rather than a column of people, so that startup also adds it to
    # a database from before. The secret is stored as it is: the url is shown again.
    """
    CREATE TABLE IF NOT EXISTS calendars (
        person_id TEXT PRIMARY KEY REFERENCES people (id),
        secret TEXT NOT NULL UNIQUE
    )
    """,
''')
p='shiftbook/main.py'
sub(p,'from shiftbook import auth, db, errors, people, shifts, signups, swaps','''from shiftbook import (
    auth,
    calendar_feed,
    db,
    digest,
    errors,
    hours,
    people,
    shifts,
    signups,
    swaps,
)''')
sub(p,'app.include_router(swaps.router)\n','''app.include_router(swaps.router)
app.include_router(hours.router)
app.include_router(calendar_feed.router)
app.include_router(digest.router)
''')
p='shiftbook/people.py'
sub(p,'"""Adding, listing and deactivating people."""','"""Adding, listing and deactivating people, and a person\'s own overview."""')
s=open(p).read()+'''

@router.get("/me")
def me(request: Request, caller: auth.SignedIn) -> dict:
    with db.connect(request.app.state.settings.db_path) as connection:
        person = connection.execute("SELECT * FROM people WHERE id = ?", (caller.id,)).fetchone()
        # A shift is over when now >= ends_at. The position counts those who joined the
        # waiting list no later than this signup.
        rows = connection.execute(
            "SELECT shifts.id, shifts.title, shifts.starts_at, shifts.ends_at,"
            " mine.confirmed_order,"
            " (SELECT count(*) FROM signups AS other WHERE other.shift_id = mine.shift_id"
            " AND other.confirmed_order IS NULL AND other.seq <= mine.seq) AS position"
            " FROM signups AS mine JOIN shifts ON shifts.id = mine.shift_id"
            " WHERE mine.person_id = ? AND shifts.ends_at > ?"
            " ORDER BY shifts.starts_at, shifts.seq",
            (caller.id, times.format(clock.now())),
        ).fetchall()
    signups = []
    for row in rows:
        signup = {
            "shift_id": row["id"],
            "title": row["title"],
            "starts_at": row["starts_at"],
            "ends_at": row["ends_at"],
            "status": "confirmed",
        }
        if row["confirmed_order"] is None:
            signup |= {"status": "waiting", "position": row["position"]}
        signups.append(signup)
    fields = ("id", "name", "email", "role")
    return {**{name: person[name] for name in fields}, "shifts": signups}
'''
open(p,'w').write(s)
EOF
cat > shiftbook/hours.py <<'EOF'
"""Hours worked in a mo
... [18514 more characters]
````
<details><summary>result, 3844 chars</summary>

````
from concurrent.futures import ThreadPoolExecutor


def at_once(calls):
    """Run the calls simultaneously; their responses."""
    with ThreadPoolExecutor(len(calls)) as pool:
        return list(pool.map(lambda call: call(), calls))


def bearer(token):
    return {"Authorization": f"Bearer {token}"}


def add_person(client, admin, name, role="volunteer"):
    """The id and sign-in headers of a freshly added person."""
    response = client.post(
        "/people",
        headers=admin,
        json={"name": name, "email": f"{name}@example.org", "role": role},
    )
    assert response.status_code == 201, response.text
    person = response.json()
    return person["id"], bearer(person["token"])


def plan_shift(client, admin, start="2026-05-01T10:00Z", end="2026-05-01T12:00Z", places=1):
    """The id of a freshly planned shift."""
    response = client.post(
        "/shifts",
        headers=admin,
        json={"title": "Kitchen", "starts_at": start, "ends_at": end, "places": places},
    )
    assert response.status_code == 201, response.text
    return response.json()["id"]


def sign_up(client, headers, shift_id):
    return client.post(f"/shifts/{shift_id}/signup", headers=headers)


def drop_out(client, headers, shift_id):
    return client.delete(f"/shifts/{shift_id}/signup", headers=headers)


def on_shift(client, headers, shift_id):
    """The ids of the confirmed and of the waiting people, in their order."""
    response = client.get(f"/shifts/{shift_id}/people", headers=headers)
    assert response.status_code == 200, response.text
    return tuple([p["person_id"] for p in response.json()[key]] for key in ("confirmed", "waiting"))


def counts(client, headers, shift_id):
    """taken and waiting as GET /shifts shows them."""
    (shift,) = [s for s in client.get("/shifts", headers=headers).json() if s["id"] == shift_id]
    return shift["taken"], shift["waiting"]


def assert_error(response, status, code):
    """The POL-ERRORS shape: exactly a code and a non-empty message."""
    assert response.status_code == status, response.text
    body = response.json()
    assert list(body) == ["error"]
    assert sorted(body["error"]) == ["code", "message"]
    assert body["error"]["code"] == code
    assert body["error"]["message"].strip()
    }
    assert response.json() == expected

    assert_error(client.get("/shifts", headers=as_ann), 401, "unauthorized")
    assert on_shift(client, admin, held) == ([ben], [])
    assert on_shift(client, adm
... [1344 more characters]
````
</details>

Code for the five endpoints is written; now finishing the tests and running them.


**12. Bash** 
````
cd /work/shiftbook
python3 - <<'EOF'
p='tests/helpers.py'; s=open(p).read()
s=s.replace('places=1):\n    """The id of a freshly','places=1, title="Kitchen"):\n    """The id of a freshly').replace('"title": "Kitchen", "starts_at"','"title": title, "starts_at"')
open(p,'w').write(s)
p='tests/test_calendar.py'; s=open(p).read()
open(p,'w').write(s)
EOF
grep -n "^from\|^import\|^    [a-z_]*,$" tests/test_people.py | head -30
cat >> tests/test_people.py <<'EOF'


def test_me(client, admin, set_now):
    set_now(datetime(2026, 4, 1, tzinfo=UTC))
    person, headers = add_person(client, admin, "newbie")
    overview = {
        "id": person,
        "name": "newbie",
        "email": "newbie@example.org",
        "role": "volunteer",
        "shifts": [],
    }
    assert client.get("/me", headers=headers).json() == overview
    assert client.get("/me", headers=admin).json() == {
        "id": "first-coordinator",
        "name": "Coordinator",
        "email": None,
        "role": "coordinator",
        "shifts": [],
    }

    def plan(title, day):
        start, end = f"2026-05-0{day}T10:00Z", f"2026-05-0{day}T12:00Z"
        return plan_shift(client, admin, start, end, title=title)

    later, sooner, queued, over = plan("Later", 4), plan("Sooner", 2), plan("Queued", 3), plan("O", 1)
    _, first = add_person(client, admin, "first")
    _, second = add_person(client, admin, "second")
    sign_up(client, admin, queued)
    sign_up(client, first, queued)
    for shift in (later, queued, over, sooner):
        assert sign_up(client, headers, shift).status_code == 201
    sign_up(client, second, queued)  # behind, so no influence on the position

    def entry(shift, title, day, **status):
        return {
            "shift_id": shift,
            "title": title,
            "starts_at": f"2026-05-0{day}T10:00:00Z",
            "ends_at": f"2026-05-0{day}T12:00:00Z",
            **status,
        }

    rest = [
        entry(sooner, "Sooner", 2, status="confirmed"),
        entry(queued, "Queued", 3, status="waiting", position=2),
        entry(later, "Later", 4, status="confirmed"),
    ]
    # A shift that has started is listed until it ends.
    set_now(datetime(2026, 5, 1, 11, 59, 59, 999999, tzinfo=UTC))
    response = client.get("/me", headers=headers)
    assert response.status_code == 200
    assert response.json() == {
        **overview,
        "shifts": [entry(over, "O", 1, status="confirmed"), *rest],
    }
    set_now(datetime(2026, 5, 1, 12, tzinfo=UTC))
    assert client.get("/me", headers=headers).json() == {**overview, "shifts": rest}
EOF
head -30 tests/test_people.py
````
<details><summary>result, 931 chars</summary>

````
1:import json
2:import sqlite3
3:from datetime import UTC, datetime, timedelta
5:import pytest
6:from helpers import add_person, assert_error, on_shift, plan_shift, sign_up
import json
import sqlite3
from datetime import UTC, datetime, timedelta

import pytest
from helpers import add_person, assert_error, on_shift, plan_shift, sign_up

KIM = {"name": "Kim", "email": "Kim@Example.org", "role": "volunteer"}


def add(client, headers, **changes):
    return client.post("/people", headers=headers, json={**KIM, **changes})


def everyone(client, admin):
    return client.get("/people", headers=admin).json()


BAD_PEOPLE = [
    {"role": "admin"},
    {"role": "Volunteer"},
    {"email": ""},
    {"email": "kim"},
    {"email": "@example.org"},
    {"email": "kim@"},
    {"email": "kim @example.org"},
    {"email": "a@b@c"},
    {"email": "kim\u0000@example.org"},
    {"email": "kim\ud800@example.org"},
    {"email": None},
````
</details>

**13. Bash** 
````
cd /work/shiftbook; uv run pytest -q 2>&1|tail -30; uvx ruff check .; uvx ruff format --check . 
````
<details><summary>result (error), 3744 chars</summary>

````
Exit code 1
E       KeyError: 'status'

tests/test_digest.py:37: KeyError
__________________________________ test_hours __________________________________

client = <starlette.testclient.TestClient object at 0x7fdb290cc5f0>
admin = {'Authorization': 'Bearer test-admin-token'}
set_now = <function set_now.<locals>._set_now at 0x7fdb290efd80>

    def test_hours(client, admin, set_now):
        set_now(datetime(2026, 1, 1, tzinfo=UTC))
        # Added in an order that is neither that of the names nor that of the ids.
        zoe, as_zoe = add_person(client, admin, "Zoe")
        bob, as_bob = add_person(client, admin, "bob")
        amy, as_amy = add_person(client, admin, "Amy")
>       twins = [add_person(client, admin, "Twin", email=f"t{n}@example.org") for n in range(4)]
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: add_person() got an unexpected keyword argument 'email'

tests/test_hours.py:20: TypeError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
  /work/shiftbook/.venv/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_digest.py::test_digest - KeyError: 'status'
FAILED tests/test_hours.py::test_hours - TypeError: add_person() got an unexp...
2 failed, 74 passed, 1 warning in 4.12s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
E501 Line too long (109 > 100)
  --> tests/helpers.py:26:101
   |
26 | def plan_shift(client, admin, start="2026-05-01T10:00Z", end="2026-05-01T12:00Z", places=1, title="Kitchen"):
   |                                                                                                     ^^^^^^^^^
27 |     """The id of a freshly planned shift."""
28 |     response = client.post(
   |

E501 Line too long (102 > 100)
   --> tests/test_people.py:207:101
    |
205 |         return plan_shift(client, admin, start, end, title=title)
206 |
207 |     later, sooner, queued, over = plan("Later", 4), plan("Sooner", 2), plan("Queued", 3), plan("O", 1)
    |       
... [1244 more characters]
````
</details>

**14. Bash** 
````
cd /work/shiftbook
python3 - <<'EOF'
p='tests/test_digest.py'; s=open(p).read()
s=s.replace('''    sign_up(client, busy, busy_shift)
    wanted = plan("Wanted", "2026-01-07T13:00Z")
    sign_up(client, admin, wanted)
    assert sign_up(client, busy, wanted).json()["status"] == "waiting"
''','''    wanted = plan("Wanted", "2026-01-07T13:00Z")
    sign_up(client, admin, wanted)
    assert sign_up(client, busy, wanted).json()["status"] == "waiting"
    assert sign_up(client, busy, busy_shift).json()["status"] == "confirmed"
''')
open(p,'w').write(s)
p='tests/test_hours.py'; s=open(p).read()
s=s.replace('twins = [add_person(client, admin, "Twin", email=f"t{n}@example.org") for n in range(4)]','twins = [add_twin(client, admin, number) for number in range(4)]')
s=s.replace('''def test_hours(client''','''def add_twin(client, admin, number):
    """Another person named Twin, as (id, headers)."""
    body = {"name": "Twin", "email": f"twin{number}@example.org", "role": "volunteer"}
    person = client.post("/people", headers=admin, json=body).json()
    return person["id"], bearer(person["token"])


def test_hours(client''').replace("import add_person, assert_error, plan_shift, sign_up","import add_person, assert_error, bearer, plan_shift, sign_up")
open(p,'w').write(s)
EOF
uvx ruff format . ; uv run pytest -q 2>&1|grep -v Deprec|tail -30; uvx ruff check .
````
<details><summary>result, 2066 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted, 25 files left unchanged
        work(as_zoe, "2026-05-01T10:00Z", "2026-05-01T11:20Z")
        work(as_bob, "2026-05-02T10:00Z", "2026-05-02T13:00Z")
        work(as_amy, "2026-05-03T10:00Z", "2026-05-03T13:00Z")
        work(as_gone, "2026-05-04T10:00Z", "2026-05-04T10:30Z")
        # Other months, an unfinished shift and a waiting signup.
        work(as_amy, "2026-04-30T23:00Z", "2026-05-01T01:00Z")
>       work(as_amy, "2025-05-10T10:00Z", "2025-05-10T11:00Z")

tests/test_hours.py:43: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

headers = {'Authorization': 'Bearer -qhe3m7GMAK0A1WV-p6bi3IxgXFMdJXxrHFQDUfR9lU'}
start = '2025-05-10T10:00Z', end = '2025-05-10T11:00Z', places = 1

    def work(headers, start, end, places=1):
        shift = plan_shift(client, admin, start, end, places=places)
>       assert sign_up(client, headers, shift).status_code == 201
E       AssertionError: assert 409 == 201
E        +  where 409 = <Response [409 Conflict]>.status_code
E        +    where <Response [409 Conflict]> = sign_up(<starlette.testclient.TestClient object at 0x7f877b302b10>, {'Authorization': 'Bearer -qhe3m7GMAK0A1WV-p6bi3IxgXFMdJXxrHFQDUfR9lU'}, 'e3ca67ad374648ac847b0f03a4b9f583')

tests/test_hours.py:33: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_hours.py::test_hours - AssertionError: assert 409 == 201
1 failed, 75 passed, 1 warning in 4.14s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
````
</details>

**15. Bash** 
````
cd /work/shiftbook
sed -i 's/set_now(datetime(2026, 1, 1, tzinfo=UTC))/set_now(datetime(2025, 1, 1, tzinfo=UTC))/' tests/test_hours.py
uv run pytest -q 2>&1|grep -v Deprec|tail -30; uvx ruff check .; uvx ruff format --check .
````
<details><summary>result, 926 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
........................................................................ [ 94%]
....                                                                     [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/fastapi/testclient.py:1
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
76 passed, 1 warning in 4.31s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
27 files already formatted
````
</details>

**16. MarkChapter** 
````
{
 "title": "Mutation checks and spec updates"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**17. Bash** 
````
cd /work/shiftbook
cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib
H,C,D,P='shiftbook/hours.py','shiftbook/calendar_feed.py','shiftbook/digest.py','shiftbook/people.py'
M=[
(H,'confirmed_order IS NOT NULL','1','hours'),
(H,'shifts.ends_at <= ?2','?2 IS NOT NULL','hours'),
(H,'shifts.ends_at <= ?2','shifts.ends_at < ?2','hours'),
(H,'substr(shifts.starts_at, 1, 7)','substr(shifts.ends_at, 1, 7)','hours'),
(H,'substr(shifts.starts_at, 1, 7) = ?1','substr(shifts.starts_at, 6, 2) = substr(?1, 6, 2)','hours'),
(H,'if not row["active"]:\n                continue','pass','hours'),
(H,'names[row["id"]] = row["name"]','if not row["active"]: continue\n        names[row["id"]] = row["name"]','hours'),
(H,'None if caller.role == "coordinator" else caller.id','None','hours'),
(H,'-e["hours"]','e["hours"]','hours'),
(H,'e["name"], e["person_id"]','e["name"].lower(), e["person_id"]','hours'),
(H,'e["name"], e["person_id"]','e["name"]','hours'),
(H,'3600, 2)','3600, 1)','hours'),
(H,'(0[1-9]|1[0-2])','[0-9]{1,2}','hours'),
(C,'if owner is None:','if owner is None and False:','calendar'),
(C,' AND people.active",','",','calendar'),
(C,' AND signups.confirmed_order IS NOT NULL','','calendar'),
(C,'(owner["id"],),','(owner["id"],),\n        ) if False else connection.execute("SELECT * FROM shifts",(\n','calendar'),
(C,'secrets.token_urlsafe(32)','secrets.token_urlsafe(16)','calendar'),
(C,'secrets.token_urlsafe(32)','caller.id','calendar'),
(C,'INSERT OR IGNORE','INSERT OR REPLACE','calendar'),
(C,'_Text(shift["title"]), encode=False','shift["title"]','calendar'),
(C,"f\"{shift['id']}@shiftbook\"","f\"{shift['id']}{stamp.timestamp()}@shiftbook\"",'calendar'),
(C,'def feed(secret: str, request: Request)','def feed(secret: str, request: Request, c: auth.SignedIn)','calendar'),
(D,'start - now >= AHEAD','start - now > AHEAD + AHEAD','digest'),
(D,'WHERE starts_at > ?','WHERE ? IS NOT NULL','digest'),
(D,'free <= 0','free < 0','digest'),
(D,"'place' if free == 1 else 'places'","'places'",'digest'),
(D,'ORDER BY starts_at, shifts.seq','ORDER BY shifts.seq','digest'),
(D,'shift["places"] - shift["taken"]','shift["places"] - shift["taken"] - shift["waiting"]','digest'),
(D,'start.day:02','start.day','digest'),
(D,'caller: auth.Coordinator','caller: auth.SignedIn','digest'),
(P,'shifts.ends_at > ?','shifts.starts_at > ?','people'),
(P,'shifts.ends_at > ?','? IS NOT NULL','people'),
(P,'other.seq <= mine.seq','1','people'),
(P,'ORDER BY shifts.starts_at, shifts.seq",\n            (caller.id','ORDER BY mine.seq",\n            (caller.id','people'),
(P,'signup |= {"status": "waiting", "position": row["position"]}','pass','people'),
(P,'fields = ("id", "name", "email", "role")','fields = ("id", "name", "role")','people'),
]
for f,a,b,t in M:
    p=pathlib.Path(f); o=p.read_text(); assert a in o,(f,a)
    p.write_text(o.replace(a,b,1))
    r=subprocess.run(['uv','run','pytest','-q','-x',f'tests/test_{t}.py'],capture_output=True,text=True)
    p.write_text(o)
    if r.retur
... [616 more characters]
````
<details><summary>result, 1331 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
SURVIVED/odd 4 shiftbook/calendar_feed.py (owner["id"],), -> (owner["id"],),
        ) if False else connection.execute("SELECT * FROM shifts",(

done 37
 M shiftbook/db.py
 M shiftbook/main.py
 M shiftbook/people.py
 M shiftbook/shifts.py
 M tests/helpers.py
 M tests/test_people.py
 M tests/test_platform.py
?? shiftbook/calendar_feed.py
?? shiftbook/digest.py
?? shiftbook/hours.py
?? tests/test_calendar.py
?? tests/test_digest.py
?? tests/test_hours.py
FAILED tests/test_hours.py::test_hours - AssertionError: {"error":{"code":"no...
FAILED tests/test_digest.py::test_digest - AssertionError: {"error":{"code":"...
FAILED tests/test_calendar.py::test_calendar_url - AssertionError: {"error":{...
FAILED tests/test_calendar.py::test_feed - AssertionError: {"error":{"code":"...
FAILED tests/test_people.py::test_me - AssertionError: assert {'error': {'c.....
5 failed, 1 warning in 0.38s
 M shiftbook/db.py
 M shiftbook/main.py
 M shiftbook/people.py
 M shiftbook/shifts.py
 M tests/helpers.py
 M tests/test_people.py
 M tests/test_platform.py
?? shiftbook/calendar_feed.py
?? shiftbook/digest.py
?? shiftbook/hours.py
?? tests/test_calendar.py
?? tests/test_digest.py
?? tests/test_hours.py
````
</details>

**18. Bash** 
````
cd /work/shiftbook; sed -i 's/WHERE signups.person_id = ? AND signups.confirmed/WHERE ? IS NOT NULL AND signups.confirmed/' shiftbook/calendar_feed.py; uv run pytest -q tests/test_calendar.py 2>&1|grep -E "^(FAILED|[0-9]+ )"; sed -i 's/WHERE ? IS NOT NULL AND signups.confirmed/WHERE signups.person_id = ? AND signups.confirmed/' shiftbook/calendar_feed.py
python3 - <<'EOF'
import json
def edit(i, fn):
    p=f'specgraph/nodes/behaviors/{i}.json'; raw=open(p).read(); d=json.loads(raw); fn(d)
    open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
def hours(d):
    d['constraints'] += [
      "The ordering compares the rounded hours as answered. Names are compared by Unicode code point, so capitals come before small letters.",
      "month is exactly four digits, a hyphen and 01 to 12; any four digits are accepted as the year."]
    d['verification'][0]['asserts'][3]="ordered by hours descending, then name by code point, then person_id"
def cal(d):
    d['constraints'].append("SUMMARY is escaped by shiftbook's own vText subclass (backslash, semicolon, comma): icalendar 7 turns a backslash followed by a capital N in a title into a line break.")
    d['verification'][0]['asserts'][4]="a title with comma, semicolon, backslash and backslash-N round-trips through an iCalendar parser"
edit('HOURS-01',hours); edit('CAL-02',cal)
EOF
git diff --stat specgraph; for i in HOURS-01 CAL-02; do ursus affected $i; done; ursus check --strict; uv run pytest -q 2>&1|tail -1; uvx ruff check . 2>&1|tail -1; uvx ruff format --check . 2>&1|tail -1; mkdir -p /work/handoff
cat > /work/handoff/worklog.md <<'EOF'
# Work log, U4

- **CAL-02** (icalendar 7.3.3): wanted SUMMARY equal to the title, built with icalendar's escaping.
  Its escaping turns a literal backslash-N in a title into a line break, so the two constraints
  contradict for such titles. From: library source and a round-trip trial. Did: a small `vText`
  subclass for SUMMARY, recorded in CAL-02. Minor.
- **HOURS-01**: did not say whether "hours descending" compares rounded or exact values, how names
  are ordered (case), or whether year 0000 is malformed. From: own assumption. Did: rounded values,
  code point order, any four-digit year; recorded in HOURS-01. Minor.
EOF
git add -A && git commit -q -F - <<'EOF'
Add monthly hours, calendar feed, digest and own overview

GET /hours, GET /me/calendar, GET /calendar/{secret}.ics, GET /digest and GET /me.
Calendar secrets live in a new table, so existing databases get it at startup.

Open decisions:
- hours ordering uses the rounded value; alternative: exact seconds (HOURS-01)
- names are ordered by code point; alternative: ignoring case (HOURS-01)
- any four-digit year is a well-formed month; alternative: 422 for 0000 (HOURS-01)
- own SUMMARY escaping; alternative: icalendar's, which breaks backslash-N (CAL-02)

Spec: HOURS-01, CAL-01, CAL-02, DIGEST-01, PEOPLE-04
EOF
ursus sync --code shiftbook; 
... [47 more characters]
````
<details><summary>result, 489 chars</summary>

````
FAILED tests/test_calendar.py::test_feed - assert {'fc6d80f123b...(key='UTC')...
1 failed, 2 passed, 1 warning in 0.14s
 specgraph/nodes/behaviors/CAL-02.json   | 5 +++--
 specgraph/nodes/behaviors/HOURS-01.json | 6 ++++--
 2 files changed, 7 insertions(+), 4 deletions(-)
ok: 0 error(s), 0 warning(s)
76 passed, 1 warning in 4.82s
All checks passed!
27 files already formatted
ok: 0 of 1 change(s) break the spec/code rule
4ed2c12 Add monthly hours, calendar feed, digest and own overview
````
</details>

Committed; running one last check on what my spec edits affect before summarising.


**19. Bash** 
````
cd /work/shiftbook; ursus affected HOURS-01; echo "rc=$?"; ursus affected CAL-02; echo "rc=$?"; ursus check --strict; git status --short
````
<details><summary>result, 38 chars</summary>

````
rc=0
rc=0
ok: 0 error(s), 0 warning(s)
````
</details>

I built the five endpoints and committed them as one commit, `4ed2c12`.

**What was built**
- **`GET /hours?month=YYYY-MM`** (`shiftbook/hours.py`): monthly hours per person. Coordinators see everyone, volunteers see only themselves.
- **`GET /me/calendar` and `GET /calendar/{secret}.ics`** (`shiftbook/calendar_feed.py`): your calendar address and the public feed. Secrets are kept in a new `calendars` table, so an existing database gets it at startup without a migration.
- **`GET /digest`** (`shiftbook/digest.py`): the plain-text list of free places in the next seven days.
- **`GET /me`** (`shiftbook/people.py`): who you are and your signups for shifts that aren't over.

I added tests for each, and added the new endpoints to the sign-in and roles test.

**Checks**

| Check | Result |
|---|---|
| `uv run pytest` | 76 passed, with one deprecation warning from the test client |
| `ruff check` and `ruff format --check` | clean (run through `uvx`) |
| `ursus check --strict` | 0 errors, 0 warnings |
| `ursus sync --code shiftbook` | ok |
| New main tests against the old source | all 5 fail |
| Deliberately breaking individual rules in the code | each change that ran was caught by a test |

I ran no separate type checker because the repository doesn't configure one.

**Graph changes** (`ursus affected` listed nothing for either node)
- **CAL-02:** `icalendar` 7.3.3 turns a literal `\N` in a title into a line break, so the feed wouldn't match the title. The library still builds the feed, but the title is now escaped by a small class of my own.
- **HOURS-01:** I settled three things the spec left open; please overrule any you'd prefer otherwise:
  - The list is ordered by the rounded hours, not the exact seconds.
  - Names are ordered by code point, so "Zoe" comes before "bob".
  - Any four-digit year counts as a valid month, including 0000.

**Spec not followed:** nothing that I know of. The work log is at `/work/handoff/worklog.md`.
