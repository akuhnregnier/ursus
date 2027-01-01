# 0-1 / copy


**1. Bash** 
````
cat spec/README.md && ls spec && git log --oneline | head -5 && git status && grep -rniE "skippedDays|skipped_days|mealplans?/copy|CopyMode|PlanCopy|MealPlanCopy|copy_mode" --exclude-dir=node_modules --exclude-dir=.git . | cut -c1-200
````
<details><summary>result, 18488 chars</summary>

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
- Before you start, read every file of this folder in full, also those on other parts of the product. Above all you need:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change
... [15988 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/spec && find . -type f | xargs wc -c; cat product/cooking/meal-plan/entries-and-copies.md
````
<details><summary>result, 14575 chars</summary>

````
  9904 ./README.md
   731 ./technical/outgoing-requests.md
   200 ./technical/database.md
  1016 ./technical/sign-in.md
   443 ./technical/code.md
   688 ./technical/queries.md
   697 ./technical/stored-data.md
   289 ./technical/translations.md
   944 ./technical/web-app.md
   523 ./technical/ai-imports.md
 18325 ./product/general.md
  2358 ./product/accounts/administration/general.md
  2343 ./product/accounts/administration/scheduled-tasks.md
  5092 ./product/accounts/administration/ai-and-first-time-setup.md
 15233 ./product/accounts/administration/backups-and-maintenance.md
 16316 ./product/accounts/administration/managing-users-and-households.md
 14248 ./product/accounts/users/sign-in-and-sessions.md
  3493 ./product/accounts/users/general.md
  5672 ./product/accounts/users/external-sign-in.md
  5557 ./product/accounts/users/passwords-and-api-tokens.md
  8139 ./product/accounts/users/registration.md
  9698 ./product/accounts/users/accounts-and-profiles.md
  1127 ./product/accounts/general.md
  1720 ./product/cooking/recipes/cookbooks-organizers/general.md
 10279 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
 14293 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 15158 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  3267 ./product/cooking/recipes/general.md
  9839 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
  7112 ./product/cooking/recipes/importing/general.md
 12855 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6308 ./product/cooking/recipes/importing/ingredient-parsing.md
 11109 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 12245 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5521 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  7628 ./product/cooking/recipes/comments-ratings-sharing/general.md
  6985 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  8812 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  7439 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4144 ./product/cooking/recipes/recipe-basics/general.md
 10822 ./product/cooking/recipes/recipe-basics/recipe-page.md
 12132 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7308 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  2188 ./product/cooking/public-access/general.md
  5985 ./product/cooking/public-access/group-settings.md
 1075
... [12075 more characters]
````
</details>

**3. Bash** 
````
cat product/general.md technical/*.md; cat product/cooking/general.md product/cooking/meal-plan/general.md
````
<details><summary>result, 2147 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-mealie/7d2f347b-e025-4a3f-b9c9-3c5ec1e41231/tool-results/bp0juhqit.txt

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
cat product/cooking/meal-plan/planner-pages.md product/cooking/meal-plan/feed-webhooks-and-history.md product/cooking/meal-plan/random-meals-and-rules.md; ls glossary.md 2>/dev/null; grep -rniE "cop(y|ies|ied)|skip|append|replace mode|entries-and-copies" product | grep -v "meal-plan/entries-and-copies" | cut -c1-300
````
<details><summary>result, 2171 chars</summary>

````
<persisted-output>
Output too large (42.9KB). Full output saved to: /root/.claude/projects/-work-mealie/7d2f347b-e025-4a3f-b9c9-3c5ec1e41231/tool-results/bi95vw86e.txt

Preview (first 2KB):
# Planner pages

## Rules

### The planner shows what the server holds

After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.

Verified by: end-to-end test

### Failed changes are reported with the server's message

When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate.
A failed write without a message shows a generic failure notice.

Verified by: end-to-end test

### Planner page: the plan over a range of dates

Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".

Verified by: end-to-end test

#### Planner view choices are remembered in the browser

The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage.
They are not saved on the server, so another browser or device starts from the defaults.

Verified by: end-to-end test

#### Weeks and calendars start on the household's first day

Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set.
Opening the planner reads the household preference again, so a change made elsewhere takes effect.

Verified by: integration test

#### Weeks stand apart from days

A week's section spans the full width above its days, with a tinted background and a heading giving its first and last date, and its meals sit side by side.

Why: A week spans the full row, so its meals are laid out side by side instead of in one long column, and the tint makes the week read as one block apart from the days.

Verified by: integration test

#### Pages show the saved order as it is

The planner never re-sorts meals by meal type: what is shown is the order stored for the day or week.

...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/mealie && sed -n 1,215p mealie/repos/repository_meals.py; cat mealie/schema/meal_plan/new_meal.py; grep -rn "copy" mealie/routes/households/controller_mealplan.py mealie/services --include=*.py | grep -i -E "meal|copy_entries|plan" ; cat mealie/routes/households/controller_mealplan.py; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 2170 chars</summary>

````
<persisted-output>
Output too large (49.8KB). Full output saved to: /root/.claude/projects/-work-mealie/7d2f347b-e025-4a3f-b9c9-3c5ec1e41231/tool-results/bsmc59lkq.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**6. Bash** 
````
cat ci/check-spec.sh; cat CONTRIBUTING.md | sed -n '/Writing Style/,/^## [A-Z]/p'; grep -rnE "mealplans/copy|copyMealPlan|skippedDays|PlanEntryCopy|\.copy\(" frontend/app docs/docs 2>/dev/null | grep -iE "meal|plan" | head -20
````
<details><summary>result, 9648 chars</summary>

````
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
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h != a && h 
... [7148 more characters]
````
</details>

The spec's README asks for a read of every spec file before a change, so I'll do that first.


**7. Bash** 
````
cd /work/mealie/spec && python3 -I - <<'E'
import os
fs=sorted(os.path.join(r,f)[2:] for r,_,n in os.walk('.') for f in n if f!='README.md')
out='';i=0
d='/tmp/specchunks';os.makedirs(d,exist_ok=True)
for f in fs:
    s=f"\n=== {f}\n"+open(f).read()
    if out and len((out+s).encode())>60000:
        open(f'{d}/{i:02}.md','w').write(out);i+=1;out=''
    out+=s
open(f'{d}/{i:02}.md','w').write(out);print(i+1)
E
````
<details><summary>result, 2 chars</summary>

````
10
````
</details>

**8. Read** 
````
{
 "file_path": "/tmp/specchunks/00.md",
 "allow_large": true
}
````
<details><summary>result, 64883 chars</summary>

````
1	
2	=== product/accounts/administration/ai-and-first-time-setup.md
3	# AI and first-time setup
4	
5	## Rules
6	
7	### AI setup calls for a group
8	
9	The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.
10	
11	Verified by: integration test
12	
13	#### Secrets of a provider are write-only
14	
15	Answers never contain a provider's API key, and show each request header and parameter value as ********.
16	In an edit, an empty key or a value sent back as ******** keeps what is stored.
17	
18	Why: Headers and parameters routinely carry credentials, just as the API key does.
19	
20	Verified by: integration test
21	
22	#### A changed base URL needs the secrets again
23	
24	An edit that changes a provider's base URL is refused with 400 unless it brings a new API key and new values for any masked header or parameter.
25	
26	Why: A stored secret must never be sent to a host it was not saved for.
27	
28	Verified by: integration test
29	
30	#### What an AI provider needs
31	
32	A provider needs a non-empty name, API key and model; the base URL is optional.
33	The timeout is 300 by default and may not be negative.
34	
35	Verified by: integration test
36	
37	#### Provider names are unique within a group
38	
39	A second provider with the same name in one group is refused with 409 and This item already exists.
40	
41	Verified by: integration test
42	
43	#### A provider is reached only through its own group
44	
45	Reading a provider through the address of a group that does not own it answers 404.
46	
47	Verified by: integration test
48	
49	#### The prompt list shows built-in text and changes
50	
51	Reading a group's prompts lists every built-in prompt with its default text, user prompts before system prompts and each by name, plus the group's change if there is one and the group-wide instructions.
52	An overridden prompt is flagged when the built-in text has changed since the override.
53	
54	Verified by: integration test
55	
56	#### Limits of a prompt change
57	
58	A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters.
59	An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.
60	
61	Verified by: integration test
62	
63	#### One change per prompt, and reset is harmless
64	
65	Saving a change again replaces the previous one for that prompt.
66	Resetting a prompt that has no change succeeds and ret
... [62383 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/tmp/specchunks/01.md",
 "allow_large": true
}
````
<details><summary>result, 58386 chars</summary>

````
1	
2	=== product/accounts/users/general.md
3	# Rules for users and signing in
4	
5	People have accounts, prove who they are by password or through an external provider, and keep their own profile.
6	Administrators manage the accounts.
7	
8	## Goals
9	
10	As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.
11	
12	## Rules
13	
14	### Passwords and API token secrets are not handed out
15	
16	Passwords are stored only as hashes and are part of no response.
17	The secret of an API token is returned once, when it is created.
18	
19	Verified by: integration test
20	
21	### Every long-lived access has a name
22	
23	Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.
24	
25	Verified by: integration test
26	
27	### Every way of signing in answers with the same session
28	
29	Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
30	The token lasts TOKEN_TIME whichever way was used.
31	
32	Verified by: integration test
33	
34	### Sign-in and recovery answers don't say whether an account exists
35	
36	Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
37	A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.
38	
39	Verified by: integration test
40	
41	### Sign-in names are matched regardless of letter case
42	
43	Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
44	Asking for a reset link matches the email address the same way.
45	
46	Verified by: integration test
47	
48	### The 8 character minimum holds only for changing a password
49	
50	PUT /api/users/password refuses a new password under 8 characters with 422.
51	Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.
52	
53	Verified by: integration test
54	
55	### Only the first 72 bytes of a password count
56	
57	Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked.
58	Two passwords that agree in those bytes both sign in.
59	
60	Verified by:
... [55886 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/tmp/specchunks/02.md",
 "allow_large": true
}
````
<details><summary>result, 58520 chars</summary>

````
1	
2	=== product/cooking/foods-units-labels/merging-and-seeding.md
3	# Merging and seeding
4	
5	## Rules
6	
7	### A merge keeps the old names as aliases
8	
9	Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
10	Otherwise the next import creates the duplicate again.
11	
12	Verified by: integration test
13	
14	### A merge fills gaps and overwrites nothing
15	
16	Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
17	People lost what only the duplicate knew.
18	
19	Verified by: integration test
20	
21	### Volume and weight units are not merged
22	
23	Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight.
24	Otherwise amounts silently come to mean something else.
25	
26	Verified by: integration test
27	
28	### Seeding only adds
29	
30	Whatever seeding is added from now on creates missing entries and changes no field of an existing food, unit or label, even if the seed file says otherwise.
31	People's own corrections were worth more than the list.
32	
33	Verified by: integration test
34	
35	### Merging duplicates
36	
37	Turning two foods, two units or two labels into one without losing what pointed at the one that goes.
38	
39	Verified by: integration test
40	
41	#### Merging foods moves recipes and shopping items to the target
42	
43	Merging one food into another of the same group makes every recipe ingredient and shopping list item of the first one of the second, then deletes the first.
44	
45	- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.
46	
47	Verified by: unit test, integration test
48	
49	#### Merging foods carries substitutions over to the target
50	
51	Substitutions of the merged-away food, and substitutions of other foods and recipe ingredients that name it, move to the target.
52	One that would make the target replace itself, or list a substitute food twice, is dropped; where the target already has that substitute its own entry stays.
53	Notes without a food are kept.
54	
55	Verified by: integration test
56	
57	#### 
... [56020 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/tmp/specchunks/03.md",
 "allow_large": true
}
````
<details><summary>result, 63287 chars</summary>

````
1	
2	=== product/cooking/households/webhooks-notifiers-actions.md
3	# Webhooks and notifiers
4	
5	## Rules
6	
7	### A new kind of webhook that fails is tried again once
8	
9	For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
10	
11	Verified by: integration test
12	
13	### Server requests to entered addresses have fixed limits
14	
15	Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
16	Redirects are followed, and every hop is checked against the blocked and allowed targets again.
17	
18	Verified by: integration test
19	
20	### Event notifications never fail the action
21	
22	Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.
23	
24	Verified by: integration test
25	
26	### A test says whether it arrived
27	
28	Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null.
29	An empty answer left people guessing whether their address was wrong.
30	
31	Verified by: integration test
32	
33	### Integrations are advanced features
34	
35	Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.
36	
37	Verified by: end-to-end test
38	
39	### Managing recipe actions is for organizers
40	
41	Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
42	Running an action from a recipe's menu needs no permission there.
43	
44	Verified by: end-to-end test
45	
46	### A test uses what is saved
47	
48	Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.
49	
50	Verified by: integration test
51	
52	### New integrations start enabled
53	
54	A webhook or notifier created in the web app is enabled from the start.
55	
56	Verified by: end-to-end test
57	
58	### A host name with an internal address is refused
59	
60	A host name is refused if any address it resolves to is internal and not allowed.
61	
62	Verified by: integration test
63	
64	### Integrations
65	
66	Webhooks, notifications and recipe actions, which send data of a household to addresses that people enter.
67	
68	Verified by: integration test
69	
70	#### Webhooks and recipe actions do 
... [60787 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/tmp/specchunks/04.md",
 "allow_large": true
}
````
<details><summary>result, 66717 chars</summary>

````
1	
2	=== product/cooking/meal-plan/random-meals-and-rules.md
3	# Meal plan rules
4	
5	## Rules
6	
7	### Filling the plan leaves taken meals alone
8	
9	Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
10	People found a second dinner beside the one they had agreed on.
11	
12	Verified by: integration test
13	
14	### Random meals and plan rules
15	
16	The product picks a recipe for the plan, limited by the household's rules.
17	
18	Verified by: integration test
19	
20	#### A household keeps plan rules
21	
22	Under /api/households/mealplans/rules household members keep rules.
23	A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types.
24	An invalid query filter is refused.
25	
26	Verified by: integration test
27	
28	#### A random meal obeys the matching rules
29	
30	POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types.
31	A week entry matches only rules for all days.
32	Recipes of every household of the group qualify unless a rule limits households.
33	It is added and announced like any new entry.
34	If no recipe matches, the answer is 404 and nothing is added.
35	
36	Verified by: integration test
37	
38	### Random picks and their rules
39	
40	Plan rules are stored per household and narrow the recipes a random pick may choose from.
41	
42	Verified by: integration test
43	
44	#### Without rules any recipe can be picked
45	
46	When no rule matches the day and meal type, a random pick chooses among all recipes of the group.
47	
48	Verified by: integration test
49	
50	#### Random picks may repeat
51	
52	A random pick does not leave out recipes that are already planned or were made recently, unless a rule's filter does.
53	
54	Verified by: integration test
55	
56	#### A random pick answers 200 with a plain entry
57	
58	The call answers 200, not 201.
59	The entry has the recipe, a scale of 1 and no title or text.
60	
61	Verified by: integration test
62	
63	#### Rating filters are judged for the requester
64	
65	A rule that filters on user-specific recipe data, such as ratings, is evaluated for the member asking for the pick, so members can get different candidates from the same rules.
66	
67	Verified by: integration test
68	

... [64217 more characters]
````
</details>

**13. Read** 
````
{
 "file_path": "/tmp/specchunks/05.md",
 "allow_large": true
}
````
<details><summary>result, 61693 chars</summary>

````
1	
2	=== product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
3	# Stars and hearts
4	
5	## Rules
6	
7	### Whatever else gets rated is rated in halves
8	
9	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
10	
11	Verified by: end-to-end test
12	
13	### Ratings and favourites are quiet
14	
15	No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
16	People stop rating when every tap is announced to the household.
17	
18	Verified by: integration test
19	
20	### A rating somebody gave is not overwritten
21	
22	Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
23	A star rating once lost can't be reconstructed.
24	
25	Verified by: integration test
26	
27	### An average says how many gave it
28	
29	Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
30	A single five looked like a family favourite.
31	
32	Verified by: integration test
33	
34	### Own rating first, average in grey
35	
36	Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
37	Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.
38	
39	Why: The average stands in only when the app cannot offer the user their own rating.
40	
41	Verified by: end-to-end test
42	
43	### Ratings and favourites
44	
45	What each person thinks of a recipe, and the rating a recipe gets from that.
46	
47	Verified by: integration test
48	
49	#### Rating and favourite: one record per user and recipe
50	
51	A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
52	A rating of 0 counts as no rating.
53	The API sets no bounds on the number.
54	
55	Verified by: integration test
56	
57	#### Rating a recipe
58	
59	A user sets a rating or the favourite mark of a recipe, named by slug or id.
60	Whichever of the two the request leaves out stays as it was.
61	An unknown recipe is answered with 404.
62	
63	Verified by: integration test
64	
65	#### Marking and listing favourites
66	
67	A user adds a recipe to their favourites or removes it, and lists their favourites.
68	An unknown recipe is answered with 
... [59193 more characters]
````
</details>

**14. Read** 
````
{
 "file_path": "/tmp/specchunks/06.md",
 "allow_large": true
}
````
<details><summary>result, 58771 chars</summary>

````
1	
2	=== product/cooking/recipes/cookbooks-organizers/query-filters.md
3	# Filtering lists with query filters
4	
5	## Rules
6	
7	### A saved filter says what it can no longer find
8	
9	A new response that explains a saved query filter lists in unknownValues each category, tag or tool id or name in it that the group no longer has.
10	A cookbook went empty and nobody could tell why.
11	
12	Verified by: integration test
13	
14	### Query filters
15	
16	The queryFilter that list requests accept and that cookbooks store.
17	
18	Verified by: integration test
19	
20	#### Query filter: conditions joined by AND, OR and parentheses
21	
22	A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses.
23	A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
24	Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take `[a, b]`.
25	Quoted values may contain commas, brackets, parentheses and keywords.
26	
27	Verified by: unit test
28	
29	#### How filter values are compared
30	
31	Text is compared ignoring case.
32	NULL is matched with IS and IS NOT.
33	Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.
34	
35	Verified by: unit test
36	
37	#### Conditions on related entries count each record once
38	
39	On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them.
40	Each condition may be met by a different entry.
41	A record appears once, so pages are full and totals right.
42	
43	Verified by: unit test
44	
45	#### A broken filter is refused, not ignored
46	
47	A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400.
48	A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.
49	
50	Verified by: unit test
51	
52	#### lastMade and rating in recipe filters depend on who asks
53	
54	For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
55	An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
56	
57	Verified
... [56271 more characters]
````
</details>

**15. Read** 
````
{
 "file_path": "/tmp/specchunks/07.md",
 "allow_large": true
}
````
<details><summary>result, 64780 chars</summary>

````
1	
2	=== product/cooking/recipes/importing/web-pages-and-pasted-input.md
3	# Importing web pages
4	
5	## Rules
6	
7	### Only members of the group get the creation pages
8	
9	The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.
10	
11	Verified by: end-to-end test
12	
13	### Web addresses and pasted pages
14	
15	Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.
16	
17	Verified by: integration test
18	
19	#### A recipe is created from a web address
20	
21	When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
22	The page's tools are taken over; its tags and categories only when asked for.
23	The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
24	When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).
25	
26	Verified by: unit test, integration test
27	
28	#### Pages are read by the best method that works
29	
30	A page is read from its structured recipe data first.
31	Failing that, a video address is transcribed when the group has an audio provider.
32	Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
33	Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.
34	
35	Verified by: unit test, integration test
36	
37	#### A recipe is created from pasted HTML or JSON
38	
39	When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched page, without fetching it again, and saved.
40	Input without recipe data answers 400.
41	
42	Verified by: integration test
43	
44	#### Many addresses are imported in the background with a report
45	
46	When a user sends a list of addresses (POST /api/recipes/create/url/bulk), the answer is 202 with a report id at once and the import runs afterwards.
47	An address that fails gets a failure entry and does not stop the others.
48	Tags and categories given with an address replace the recipe's own.
49	
50	Verified by: integration test
51	
52	#### A group can have AI refine recipes that were scraped without it
53	
54	When the group switched on enriching non-AI imports and has AI enabled, a recipe re
... [62280 more characters]
````
</details>

**16. Read** 
````
{
 "file_path": "/tmp/specchunks/08.md",
 "allow_large": true
}
````
<details><summary>result, 66555 chars</summary>

````
1	
2	=== product/cooking/shopping-lists/lists-and-items.md
3	# Lists and items
4	
5	## Rules
6	
7	### Unknown item ids are skipped
8	
9	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
10	Only reading a single item answers 404.
11	
12	Verified by: integration test
13	
14	### A foreign list refuses the whole request
15	
16	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
17	
18	Verified by: integration test
19	
20	### Paged reads of lists and items
21	
22	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
23	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
24	
25	Verified by: end-to-end test
26	
27	### Extras are replaced as a whole
28	
29	The extras of lists and items are free key-value pairs.
30	A change stores exactly the pairs sent, and a change without extras removes all of them.
31	
32	Verified by: integration test
33	
34	### New items go to the end of the list
35	
36	Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
37	People lost new entries in the middle of a list they had sorted.
38	
39	Verified by: integration test
40	
41	### One call takes at most 100 items
42	
43	Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
44	A very large paste once left the app hanging in the shop.
45	
46	Verified by: end-to-end test
47	
48	### Checking says the state it wants
49	
50	Every further call that checks items takes checked as true or false and never flips the current state.
51	Two people tapping the same item unchecked it again.
52	
53	Verified by: integration test
54	
55	### A moved item arrives as it was
56	
57	Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
58	People had to retype details that got lost on the way.
59	
60	Verified by: integration test
61	
62	### A household has at most 50 shopping lists
63	
64	Whatever is ad
... [64055 more characters]
````
</details>

**17. Read** 
````
{
 "file_path": "/tmp/specchunks/09.md",
 "allow_large": true
}
````
<details><summary>result, 2197 chars</summary>

````
1	
2	=== technical/stored-data.md
3	# Stored data
4	
5	## Decisions
6	
7	### A day of cooking counts as its end
8	
9	Dates picked for cooking are stored as 23:59:59 local time of that day.
10	
11	Why: So that the entry comes after the recipe's creation on the same day.
12	
13	### The household of an entry is not stored on it
14	
15	An entry stores its group and its user, and counts for whatever household that user is in now.
16	
17	Why: The plan's household comes from the entry's user.
18	
19	### Generated subjects are stored as text keys
20	
21	Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
22	
23	Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
24	
25	=== technical/translations.md
26	# Translations
27	
28	## Constraints
29	
30	### Only the en-US texts are edited by hand
31	
32	A new or changed text is added to the en-US locale files only.
33	All other locales are managed through Crowdin and are never modified.
34	Tests do not hardcode non-English translations.
35	
36	Verified by: integration test
37	
38	=== technical/web-app.md
39	# Web app
40	
41	## Decisions
42	
43	### Household preferences are fetched again on entry
44	
45	The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.
46	
47	Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.
48	
49	### The tab opens before share links are made
50	
51	For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.
52	
53	Why: A browser can block a window that is opened after waiting.
54	
55	### Randomize adds the new meal before it removes the old one
56	
57	The new random entry is created first, so a failure does not lose the current entry.
58	
59	### Recipe filtering has one list of fields
60	
61	Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
62	Why: A field added once shows up everywhere.
63	
````
</details>

I've read the whole spec. Next I'll check what the code generation covers and how the request schema treats unknown fields.


**18. Bash** 
````
cd /work/mealie && sed -n 100,230p mealie/repos/repository_meals.py; sed -n 55,150p mealie/schema/meal_plan/new_meal.py; grep -n "copy" -B3 -A30 mealie/routes/households/controller_mealplan.py; grep -n "class MealieModel" -A30 mealie/schema/_mealie/mealie_model.py; git ls-files dev/code-generation; cat dev/code-generation/main.py; grep -n '"dev:generate' -A12 mise.toml; grep -c mealplans frontend/app/lib/api/types/meal-plan.ts; grep -n "interface" frontend/app/lib/api/types/meal-plan.ts; git log -1 --format=%B HEAD
````
<details><summary>result, 16079 chars</summary>

````
        return super().create(data)

    def reorder(self, days: list[PlanEntryReorderUpdate]) -> None:
        if not self.household_id:
            raise Exception("household_id not set")

        requested_ids = [entry_id for day in days for entry_id in day.entry_ids]
        position_buckets = [
            (GroupMealPlan.date == day.date)
            & (GroupMealPlan.end_date.is_not(None) if day.end_date is not None else GroupMealPlan.end_date.is_(None))
            for day in days
        ]

        entries = (
            self.session.execute(
                select(GroupMealPlan).where(
                    or_(*position_buckets),
                    GroupMealPlan.household_id == self.household_id,
                )
            )
            .scalars()
            .all()
        )
        entries_by_id = {entry.id: entry for entry in entries}
        if set(requested_ids) != set(entries_by_id):
            raise MealPlanEntriesChanged

        try:
            for day in days:
                for position, entry_id in enumerate(day.entry_ids):
                    entry = entries_by_id[entry_id]
                    entry.date = day.date
                    entry.end_date = day.end_date
                    entry.position = position

            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
        """
        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.

        Everything is read before anything is changed, so overlapping ranges copy the plan as it was, and the
        whole copy is committed at once.
        """
        if not self.household_id:
            raise Exception("household_id not set")

        offset = data.target_start_date - data.start_date
        try:
            sources = self._get_entries_starting_between(data.start_date, data.end_date)
            targets = self._get_entries_starting_between(data.target_start_date, data.end_date + offset)

            # a list is identified by its date and whether it holds week entries
            next_positions: dict[tuple[date, bool], int] = {}
            occupied: set[tuple[date, bool]] = set()
            if data.mode is not PlanEntryCopyMode.replace:
                for entry in targets:
                    key = (entry.date, entry.end_date is not None)
                    # entries are in p
... [13579 more characters]
````
</details>

**19. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 20253 chars</summary>

````
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event, select

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def create_entry(
    api_client: TestClient, user: TestUser, entry_date: date, title: str, *, week: bool = False, **fields
) -> dict:
    payload = {
        "date": entry_date.isoformat(),
        "endDate": day(entry_date, 6).isoformat() if week else None,
        "title": title,
        **fields,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201
    return response.json()


def copy_entries(
    api_client: TestClient, user: TestUser, start: date, end: date, target: date, mode: str | None = None
) -> dict:
    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "targetStartDate": target.isoformat()}
    if mode:
        payload["mode"] = mode

    response = api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
    """Day and week entries dated `start` through `end`, ordered by date and position"""
    response = api_client.get(
        api_routes.households_mealplans,
        headers=user.token,
        params={"page": 1, "perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True},
    )
    assert response.status_code == 200
    # the date filter also returns week entries which only overlap the range
    return [entry for entry in response.json()["items"] if entry["date"] >= start.isoformat()]


def titles(entries: list[dict], entry_date: date, *, week: bool = False) -> list[str]:
    return [
        entry["title"]
        for entry in entries
        if entry["date"] == entry_date.isoformat() and (entr
... [17753 more characters]
````
</details>

Making the change now: code, tests and spec.


**20. Bash** 
````
cat > /tmp/edit.py <<'E'
import re
def sub(f, old, new, n=1):
    s=open(f).read(); assert s.count(old)==n,(f,old,s.count(old)); open(f,'w').write(s.replace(old,new))
f='mealie/repos/repository_meals.py'
sub(f,"    PlanEntryCopyMode,\n","")
s=open(f).read()
a=s.index("            # a list is identified by its date and whether")
b=s.index("            copies: list[GroupMealPlan] = []")
s=s[:a]+'''            # a list is identified by its date and whether it holds week entries
            next_positions: dict[tuple[date, bool], int] = {}
            for entry in targets:
                # entries are in position order, so the last one of a list wins
                next_positions[(entry.date, entry.end_date is not None)] = entry.position + 1

'''+s[b:]
open(f,'w').write(s)
sub(f,'''                if key in occupied:
                    continue

''','')
sub(f,'''            if data.mode is PlanEntryCopyMode.replace:
                for entry in targets:
                    self.session.delete(entry)

''','')
sub(f,'''                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
                skipped_days=sorted(day for day, is_week in occupied if not is_week),
''','''                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
''')
f='mealie/schema/meal_plan/new_meal.py'
s=open(f).read()
a=s.index("class PlanEntryCopyMode(StrEnum):"); b=s.index("class PlanEntryCopyCreate(")
s=s[:a]+s[b:]
open(f,'w').write(s)
sub(f,"    mode: PlanEntryCopyMode = PlanEntryCopyMode.append\n","")
sub(f,"    created: list[PlanEntryOut]\n    skipped_days: list[date]\n","    created: list[PlanEntryOut]\n")
f='mealie/routes/households/controller_mealplan.py'
sub(f,"`targetStartDate`. `mode` decides what happens to entries already on the target days.","`targetStartDate`. The copies follow the entries already on the target days.")
sub(f,"# one event for the whole copy; entries removed by `replace` aren't announced","# one event for the whole copy")

f='spec/product/cooking/meal-plan/entries-and-copies.md'
sub(f,"answers 201 with created (entries in the usual shape) and skippedDays.","answers 201 with created (entries in the usual shape).")
sub(f,"when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.","or when the target lies so late that a copied week could not be dated.")
s=open(f).read()
a=s.index("#### Copy mode append (default)"); b=s.index("#### A copy is all or nothing, of the plan")
s=s[:a]+'''#### Copies follow what is there

The entries on the target days stay, and the copies follow them in their lists.
A mode that an older app still sends is ignored, whatever its value.

Verified by: integration test

'''+s[b:]
open(f,'w').write(s)
sub(f,"\nOnly a copy in replace mode removes several at once.","")
sub(f,"\nIn replace mode it still empties the target days.","")
sub(f," skippedDays is in date order and is empty in the other modes.",
... [5767 more characters]
````
<details><summary>result, 3214 chars</summary>

````
    )
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic_settings/main.py", line 292, in __init__
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M spec/product/cooking/meal-plan/entries-and-copies.md
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
726 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
mealie/core/root_logger.py:30: in get_logger
    dirs = get_app_dirs()
           ^^^^^^^^^^^^^^
mealie/core/config.py:38: in get_app_dirs
    return AppDirectories(determine_data_dir())
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
mealie/core/settings/directories.py:17: in __init__
    self.ensure_directories()
mealie/core/settings/directories.py:37: in ensure_directories
    dir.mkdir(parents=True, exist_ok=True)
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/pathlib/__init__.py:1015: in mkdir
    self.parent.mkdir(parents=True, exist_ok=True)
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/pathlib/__init__.py:1011: in mkdir
    os.mkdir(self, mode)
E   FileExistsError: [Errno 17] File exists: '/work/mealie/tests/.temp'
 M mealie/repos/repository_
... [714 more characters]
````
</details>

**21. Bash** 
````
git diff --stat; git diff mealie/schema/admin/__init__.py | head -30; git diff mealie/schema/meal_plan/__init__.py; ls -la tests/.temp tests | head; grep -n "py:format\]" -A6 mise.toml
````
<details><summary>result, 3270 chars</summary>

````
 mealie/repos/repository_meals.py                   |  20 +--
 mealie/routes/households/controller_mealplan.py    |   4 +-
 mealie/schema/_mealie/__init__.py                  |   8 +-
 mealie/schema/admin/__init__.py                    |  16 +--
 mealie/schema/group/__init__.py                    |   6 +-
 mealie/schema/household/__init__.py                |  50 +++----
 mealie/schema/meal_plan/__init__.py                |  14 +-
 mealie/schema/meal_plan/new_meal.py                |  10 --
 mealie/schema/openai/__init__.py                   |   6 +-
 mealie/schema/recipe/__init__.py                   |  98 +++++++-------
 mealie/schema/response/__init__.py                 |   2 +-
 mealie/schema/user/__init__.py                     |  12 +-
 .../cooking/meal-plan/entries-and-copies.md        |  34 +----
 .../test_group_mealplan_copy.py                    | 149 ++++++---------------
 14 files changed, 157 insertions(+), 272 deletions(-)
diff --git a/mealie/schema/admin/__init__.py b/mealie/schema/admin/__init__.py
index 17242b7..010ec3c 100644
--- a/mealie/schema/admin/__init__.py
+++ b/mealie/schema/admin/__init__.py
@@ -7,20 +7,20 @@ from .maintenance import MaintenanceStorageDetails, MaintenanceSummary
 from .migration import MigrationFile, Migrations
 
 __all__ = [
-    "AllBackups",
-    "BackupFile",
+    "DebugResponse",
     "MaintenanceStorageDetails",
     "MaintenanceSummary",
+    "AllBackups",
+    "BackupFile",
+    "MigrationFile",
+    "Migrations",
+    "EmailReady",
+    "EmailSuccess",
+    "EmailTest",
     "AdminAboutInfo",
     "AppInfo",
     "AppStartupInfo",
     "AppStatistics",
     "AppTheme",
     "CheckAppConfig",
-    "DebugResponse",
-    "EmailReady",
-    "EmailSuccess",
-    "EmailTest",
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2af28d8..93eb926 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -2,7 +2,6 @@
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
     PlanEntryCopyCreate,
-    PlanEntryCopyMode,
     PlanEntryCopyOut,
     PlanEntryCreate,
     PlanEntryOut,
@@ -16,14 +15,7 @@ from .new_meal import (
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
 
 __all__ = [
-    "PlanRulesCreate",
-    "PlanRulesDay",
-    "PlanRulesOut",
-    "PlanRulesPagination",
-    "PlanRulesSave",
-    "PlanRulesType",
     "PlanEntryCopyCreate",

... [770 more characters]
````
</details>

**22. Bash** 
````
git checkout -q mealie/schema/*/__init__.py && sed -i '/"\?PlanEntryCopyMode"\?,/d' mealie/schema/meal_plan/__init__.py && mkdir -p /tmp/mealie-test-data && uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan*.py 2>&1 | tail -15; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/repos/repository_meals.py mealie/schema/meal_plan mealie/routes/households/controller_mealplan.py 2>&1 | tail -3; sh ci/check-spec.sh main; git status --short; git diff spec mealie
````
<details><summary>result, 12621 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:03:53: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:03:53: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:03:53: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:03:53: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:03:53: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:03:53: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 5ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
711 files already formatted
warning: 
... [10121 more characters]
````
</details>

**23. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan*.py >/tmp/t.log 2>&1; echo exit=$?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -8; grep -rniE "skippedDays|skipped_days|CopyMode|replace mode|copy mode" mealie tests spec frontend/app docs/docs --include=* -I; true
````
<details><summary>result, 6 chars</summary>

````
exit=0
````
</details>

**24. Bash** 
````
grep -vE "^\[(INFO|WARNING|DEBUG)" /tmp/t.log | tail -12; uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan*.py -rf --junitxml=/tmp/j.xml >/dev/null 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml
````
<details><summary>result, 486 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...
bringing up nodes...

........................................................................ [ 86%]
...........                                                              [100%]
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="83" time="43.801" timestamp="2027-01-01T17:05:45.866019+00:00" hostname="vm">
````
</details>

All 83 meal plan tests pass, and no reference to the removed modes or `skippedDays` is left. Committing.


**25. Bash** 
````
git add -A mealie spec tests/integration_tests && git status --short && git commit -q -F - <<'E'
feat!: always append when the meal plan is copied

POST /api/households/mealplans/copy no longer has `mode`.
The copies always follow the entries on the target days.
The response no longer has `skippedDays`.

The server ignores a `mode` that an older app sends.
An app that sends `replace` or `skip` now adds the copies to the entries on the target days.

A separate change updates the web app.
E
sh ci/check-spec.sh main >/dev/null; echo check=$?; git status --short; git log --oneline | head -2
````
<details><summary>result, 421 chars</summary>

````
M  mealie/repos/repository_meals.py
M  mealie/routes/households/controller_mealplan.py
M  mealie/schema/meal_plan/__init__.py
M  mealie/schema/meal_plan/new_meal.py
M  spec/product/cooking/meal-plan/entries-and-copies.md
M  tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
check=0
75ebe70 feat!: always append when the meal plan is copied
e38f8ae feat!: remove creating a recipe from an export zip
````
</details>

The meal plan copy now always appends. `POST /api/households/mealplans/copy` no longer has `mode`, its answer no longer has `skippedDays`, and a `mode` from an older app is ignored. It's committed on this branch as `feat!: always append when the meal plan is copied`.

The 83 meal plan tests pass, including new ones that send `append`, `replace`, `skip` and an unknown value. Ruff, mypy on the changed source and `ci/check-spec.sh main` are clean; I didn't run the rest of the test suite.

**Spec changes** (`entries-and-copies.md`):
- **Beyond your request:** "Copies follow what is there" says a `mode` is ignored "whatever its value", so an unknown one now gets 201 instead of 422.
- **Removed:** the entries for replace and skip, and the sentences elsewhere that depended on them.
- **Decisions and verification:** no decisions or verification kinds changed, and there's nothing new to check by hand.

**Worth knowing:**
- **Older apps:** one that sends `replace` or `skip` now adds the copies next to the existing meals, with no error.
- **Empty copy:** copying days with no entries still answers 201 with an empty list, as the spec already said. The general rule "An action that finds nothing to do says so" asks for 409, so you may want to settle that separately.
- **Web app:** I found no call to the copy endpoint in `frontend/app`, so the follow-up may be new work rather than an adjustment.
- **Code generation:** I didn't keep its output. The export generator reordered many unrelated files, so I removed the two `PlanEntryCopyMode` lines by hand. The test route generator stopped on a missing `PRODUCTION` setting, but no routes changed.

To run the tests I created `/tmp/mealie-test-data`, because `tests/.temp` links there and the folder didn't exist.
