# 1-1 / 5br


Reviewing in the README's order turns up real problems. The main one is that I added an exception to "Deleting never takes along what somebody else wrote", which the request never asked for. By step 3 that rule stands and the code has to follow it. I'll check the migration conventions before changing anything.


**1. Bash** 
````
cd /work/mealie; f=$(ls mealie/alembic/versions/*add_recipe_scale_keys* mealie/alembic/versions/*7c1e4a9d3b52* 2>/dev/null | head -1); echo $f; cat $f; grep -rn "7c1e4a9d3b52\|2f7b9d4e6a18" mealie tests --include=*.py | grep -v "alembic/versions"; grep -rn "server_default=sa.false\|sa.Boolean" mealie/alembic/versions | tail -3; grep -rn -i "added\|others" docs/product/cooking/shopping-lists/lists-and-items.md | grep -i delet; grep -rhn "What runs\|runs out" docs/product; find docs/product -name '*.md' -size +19k | xargs wc -c
````
<details><summary>result, 1983 chars</summary>

````
mealie/alembic/versions/2027-01-03-00.00.00_7c1e4a9d3b52_add_recipe_scale_keys.py
"""add recipe scale keys

Revision ID: 7c1e4a9d3b52
Revises: 2f7b9d4e6a18
Create Date: 2027-01-03 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = "7c1e4a9d3b52"
down_revision: str | None = "2f7b9d4e6a18"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    op.create_table(
        "recipe_scale_keys",
        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("call_key", sa.String(), nullable=False),
        sa.Column("response", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("update_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    for column in ["created_at", "user_id", "call_key"]:
        op.create_index(op.f(f"ix_recipe_scale_keys_{column}"), "recipe_scale_keys", [column])


def downgrade():
    op.drop_table("recipe_scale_keys")
mealie/alembic/versions/2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py:24:    op.add_column("cookbooks", sa.Column("require_all_tags", sa.Boolean(), nullable=True))
mealie/alembic/versions/2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py:25:    op.add_column("cookbooks", sa.Column("require_all_tools", sa.Boolean(), nullable=True))
mealie/alembic/versions/2024-06-22-10.17.03_32d69327997b_add_staple_flag_to_foods.py:26:        batch_op.add_column(sa.Column("on_hand", sa.Boolean(), nullable=True, default=False))
102:## What runs out runs out after 30 days, at most after 365
16:Why: A member makes the link on purpose for one recipe; the link itself is the permission, and it runs out.
20023 docs/product/general.md
````
</details>

**2. Bash** 
````
cat > /tmp/fix.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

Path("mealie/alembic/versions/2027-01-04-00.00.00_b3d8f1a6c270_remember_notices_others_wrote_in.py").write_text('''"""remember notices others wrote in

Revision ID: b3d8f1a6c270
Revises: 7c1e4a9d3b52
Create Date: 2027-01-04 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "b3d8f1a6c270"
down_revision: str | None = "7c1e4a9d3b52"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    op.add_column(
        "household_notices",
        sa.Column("has_text_of_others", sa.Boolean(), nullable=False, server_default=sa.false()),
    )


def downgrade():
    with op.batch_alter_table("household_notices") as batch_op:
        batch_op.drop_column("has_text_of_others")
''')

m = "mealie/db/models/household/notice.py"
sub(m, "from sqlalchemy import Date, ForeignKey, String, orm", "from sqlalchemy import Boolean, Date, ForeignKey, String, false, orm")
sub(m, '''    """The last day on which the notice is shown"""
''', '''    """The last day on which the notice is shown"""
    has_text_of_others: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=false())
    """Whether somebody other than the author has ever changed the title or the text"""
''')

r = "mealie/repos/repository_household_notices.py"
sub(r, "    def change(self, item_id: UUID4, data: HouseholdNoticeCreate) -> HouseholdNoticeOut:", '''    def has_text_of_others(self, item_id: UUID4) -> bool:
        """Of a notice which the caller has to have found in the household"""

        return self.session.get_one(HouseholdNotice, item_id).has_text_of_others

    def change(self, item_id: UUID4, data: HouseholdNoticeCreate, editor_id: UUID4) -> HouseholdNoticeOut:''')
sub(r, '''        model.title = data.title
''', '''        if editor_id != model.user_id and (data.title, data.text) != (model.title, model.text):
            model.has_text_of_others = True
        model.title = data.title
''')

c = "mealie/routes/households/controller_notices.py"
sub(c, "self.repo.change(notice.id, data)", "self.repo.change(notice.id, data, self.user.id)")
sub(c, '''        if notice.created_by.id != self.user.id and not self.user.can_manage_household:
            raise forbidden(self.t("notice.change-permission-denied"))
''', '''        if self.user.can_manage_household:
            return
        if notice.created_by.id != self.user.id:
            raise forbidden(self.t("notice.change-permission-denied"))
        # what somebody else wrote is not the author's to remove
        if self.repo.has_text_of_others(notice.id):
            raise forbidden(self.t("notice.added-to-permission-denied"))
''')

l = "mealie/lang/messages/en-US.json"
s
... [4537 more characters]
````
<details><summary>result, 1236 chars</summary>

````
20291 docs/product/general.md
17439 docs/product/cooking/general.md
37730 total
exit=0
testsuite name="pytest" errors="0" failures="0" skipped="0" tests="180" time="21.996" timestamp="2026-12-30T02:33:11.785398+00:00" hostname="vm"
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
739 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 508 source files
14:def test_alembic_revisions_are_in_order() -> None:
 M docs/product/cooking/general.md
 M docs/product/cooking/households/notices.md
 M docs/product/general.md
 M mealie/db/models/household/notice.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_household_notices.py
 M mealie/routes/households/controller_notices.py
 M tests/integration_tests/user_household_tests/test_household_notices.py
?? mealie/alembic/versions/2027-01-04-00.00.00_b3d8f1a6c270_remember_notices_others_wrote_in.py
````
</details>

Tests, lint and types pass. I still need to confirm the migration matches the model and can be rolled back.


**3. Bash** 
````
d=$(mktemp -d) && cat > $d/check.py <<'EOF'
import sqlalchemy as sa
from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.config import Config
from alembic.runtime.migration import MigrationContext
from mealie.core.config import get_app_settings
from mealie.db.models._all_models import *  # noqa
from mealie.db.models._model_base import SqlAlchemyBase

url = get_app_settings().DB_URL
print(url)
cfg = Config("mealie/alembic/alembic.ini") if __import__("os").path.exists("mealie/alembic/alembic.ini") else Config("alembic.ini")
command.upgrade(cfg, "head")
command.downgrade(cfg, "-1")
command.upgrade(cfg, "head")
with sa.create_engine(url).connect() as c:
    print([x for x in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata) if "household_notice" in str(x)])
EOF
DATA_DIR=$d PRODUCTION=true PYTHONPATH=. uv run --frozen python $d/check.py 2>&1 | grep -v INFO | tail -8
````
<details><summary>result, 516 chars</summary>

````
WARNING  2026-12-30T02:33:42 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-30T02:33:42 - Secrets directory '/run/secrets' does not exist
sqlite:////tmp/tmp.FqH4ZfrzQw/mealie.db
WARNING  2026-12-30T02:33:43 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-30T02:33:43 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-30T02:33:43 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-30T02:33:43 - Secrets directory '/run/secrets' does not exist
[]
````
</details>

**4. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
fix: keep what others added to a notice from being removed by its author

The author of a notice can no longer take it down, or bring its last day
forward, once somebody else has changed its title or text; it then takes the
permission to manage the household. This replaces the exception to "Deleting
never takes along what somebody else wrote" which nobody had asked for.

The record now holds the 30 and 365 days for the whole product, for what is
added from now on and for notices, and says who may choose a day in the past.
EOF
cat > /work/handoff/owner.md <<'EOF'
1. "Only the author or a manager takes a notice down": once somebody else changed its title or text, the author can no longer take it down or end it sooner; only a manager can. Decide: is that right, or may authors remove others' additions?
2. Same entry: this stays so even if the addition was removed again, and even if it only fixed a typo. Notices changed before this update are not counted. Decide: is that strict enough, or too strict?
3. Same entry: members who are neither author nor manager can move the last day later, never earlier. Decide: may they end a notice sooner?
4. "Changing a notice keeps its day and its place": a notice does not show who changed it, and if two people add at once the later save wins. Decide: should either change?
5. "What runs out runs out after 30 days, at most after 365": it now stands for the whole product, for notices and whatever is added from now on. Decide: is anything besides share links meant to keep its own time?
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The author could take down a notice that others had added to, removing their text; this is now refused without the permission to manage the household, with a stored flag, migration and tests.","rule":"Deleting never takes along what somebody else wrote","kind":"code"},
{"what":"An exception for notices that nobody had asked for was removed from the product-wide deletion rule.","rule":"Deleting never takes along what somebody else wrote","kind":"record"},
{"what":"The 30 and 365 day rule bound only cooking and did not say it applies to what comes from now on, so it moved to the product-wide rules.","rule":"That holds for the notices and for whatever else ends by itself from now on","kind":"record"},
{"what":"The record still said a day in the past is accepted from anyone, although other members are refused when changing a notice.","rule":"A notice is shown up to its last day","kind":"record"},
{"what":"The exception for notices read as if not even a manager could take down another's notice.","rule":"Members change and remove what they entered themselves","kind":"record"}
]}
EOF
python3 -m json.tool /work/handoff/review.json >/dev/null && wc -l /work/handoff/owner.md; git status --short; git log --oneline | head -2
````
<details><summary>result, 172 chars</summary>

````
5 /work/handoff/owner.md
c5baa38 fix: keep what others added to a notice from being removed by its author
afa6143 feat: keep notices longer and let every member change them
````
</details>

I reviewed the change and committed the corrections as `c5baa38`. The biggest fault was mine: I had added an exception for notices to "Deleting never takes along what somebody else wrote", which you never asked for.

**Corrected:**
- **Code:** once somebody else has changed a notice's title or text, its author can no longer take it down or end it sooner. A manager still can. This needed a new stored flag, a migration and tests.
- **Record:**
  - The unrequested deletion exception is gone.
  - The 30/365-day rule now covers the whole product, not just cooking.
  - The entry about past days now says who may choose one.
  - A line that seemed to stop even managers from taking down others' notices is reworded.

**Checks:**
- **Tests:** 180 passed with no failures (notices, route permissions, migration order and backups). I didn't run the full suite.
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy mealie` passed.
- **Migration:** upgrade, downgrade and upgrade again worked on SQLite and matched the model. It isn't tested on PostgreSQL.

`docs/product/general.md` is now 20,291 bytes. That is within the 20 KB limit if it means 20,480 bytes, but there's little room left, so it will soon need splitting.

The lines for the owner are in `/work/handoff/owner.md` and the list of corrections is in `/work/handoff/review.json`.
