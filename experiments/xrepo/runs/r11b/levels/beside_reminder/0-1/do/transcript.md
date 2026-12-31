# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -15 && git branch -a
````
<details><summary>result, 9134 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, examples. Each
... [6634 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/meal-plan/general.md product/cooking/meal-plan/feed-webhooks-and-history.md product/cooking/meal-plan/entries-and-copies.md product/cooking/households/general.md product/cooking/households/webhooks-notifiers-actions.md product/cooking/households/preferences-and-profile.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (77.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/623fa1cb-ddd3-412a-a3c1-77b33fc8094a/tool-results/b6f7al0eo.txt

Preview (first 2KB):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

#### Whoever did something is shown with id and full name

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/accounts/general.md product/accounts/administration/general.md product/accounts/administration/scheduled-tasks.md product/accounts/users/general.md product/accounts/users/accounts-and-profiles.md technical/code.md technical/outgoing-requests.md technical/translations.md; ls ../../; cat glossary.md ../glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
# Rules for accounts and administration

## Goals

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.

As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

### A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

### The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Goals

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.

As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident.

## Rules

### A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administrators only noti
... [7540 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie && grep -rniE "e-?mail|smtp|mail" docs/spec --include=*.md; grep -rniE "time ?zone|UTC|\bTZ\b|language|locale" docs/spec | head -60; grep -rn "send_email\|class EmailService\|SMTP_ENABLE\|DAILY_SCHEDULE\|TZ\b" mealie --include=*.py | head -40; grep -rniE "announcement|subscri|unsubscribe" mealie --include=*.py | head
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (33.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/623fa1cb-ddd3-412a-a3c1-77b33fc8094a/tool-results/b219zcubu.txt

Preview (first 2KB):
docs/spec/product/cooking/households/members-and-invitations.md:38:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
docs/spec/product/cooking/households/members-and-invitations.md:68:#### Mailing an invitation link
docs/spec/product/cooking/households/members-and-invitations.md:70:A member with the invite permission has a registration link with a given token mailed to an address.
docs/spec/product/cooking/households/members-and-invitations.md:98:How invitation tokens are made, listed, mailed and used up.
docs/spec/product/cooking/households/members-and-invitations.md:112:The invitation calls only list, create and mail; there is none to change or delete a token.
docs/spec/product/cooking/households/members-and-invitations.md:115:#### The mailed link and language
docs/spec/product/cooking/households/members-and-invitations.md:117:The mailed link is the server's BASE_URL followed by /register?token= and the token given.
docs/spec/product/cooking/households/members-and-invitations.md:118:The mail's language follows the request's Accept-Language header.
docs/spec/product/cooking/households/members-and-invitations.md:120:#### The mailed token and address are not checked
docs/spec/product/cooking/households/members-and-invitations.md:122:Mailing an invitation does not verify that the token exists or belongs to the requester's household, nor the form of the address; it sends the link as given.
docs/spec/product/cooking/households/members-and-invitations.md:124:#### A mail that is not sent still answers 200
docs/spec/product/cooking/households/members-and-invitations.md:126:The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/623fa1cb-ddd3-412a-a3c1-77b33fc8094a/tool-results/b6f7al0eo.txt",
 "allow_large": true
}
````
<details><summary>result, 86350 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
8	
9	As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
10	
11	## Rules
12	
13	### In every area
14	
15	#### Groups and households are isolated
16	
17	Groups are completely isolated from each other.
18	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
19	A request never reads or changes what is outside the requester's scope.
20	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
21	
22	#### The product runs on SQLite and on PostgreSQL
23	
24	The product runs on SQLite and on PostgreSQL.
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	#### Names have at most 100 characters, texts at most 2000
33	
34	Names and titles that people type have at most 100 characters, longer texts at most 2000.
35	More is refused with 422, never cut off.
36	This holds for every field added from now on, also where an older field of the same kind takes more.
37	
38	#### Whoever did something is shown with id and full name
39	
40	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
41	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
42	Comments keep their older field user.
43	
44	#### The product numbers a name that is taken
45	
46	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (
... [83850 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && sed -n 1,400p product/accounts/administration/scheduled-tasks.md
````
<details><summary>result, 2991 chars</summary>

````
# Recurring work

## Goals

As a shopper I want long-ticked-off things to disappear on their own, so that the list I read in the shop doesn't drag old purchases along.

As a parent who once passed a recipe to somebody outside the family I want that opening to close by itself when its time is up, so that I don't have to remember to shut it.

As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.

As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.

As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.

As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.

## Rules

### Scheduled tasks

Work the application does on a schedule without anybody asking.

#### Tasks run every five minutes, hourly and daily

While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
A task that fails is logged and does not stop the others.

#### A daily task deletes what has expired

Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.

#### A daily task keeps at most 100 checked items per shopping list

Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
Unchecked items stay, and the removal is announced like any other.

### Scheduler

The running application starts recurring tasks itself, at fixed intervals and once a day.

#### No task runs at the moment of startup

The five-minute and hourly tasks first run one interval after the application starts, and daily tasks at the next scheduled time.
Runs missed while it was stopped are not made up.

#### Tasks of one interval run one after another

The tasks of an interval run in turn, and the wait for the next run begins when the last one ends, so long runs push later ones back.

#### The daily time is fixed at startup

The local daily time is turned into UTC once, at startup, an
... [491 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/623fa1cb-ddd3-412a-a3c1-77b33fc8094a/tool-results/b219zcubu.txt"
}
````
<details><summary>result, 35046 chars</summary>

````
1	docs/spec/product/cooking/households/members-and-invitations.md:38:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
2	docs/spec/product/cooking/households/members-and-invitations.md:68:#### Mailing an invitation link
3	docs/spec/product/cooking/households/members-and-invitations.md:70:A member with the invite permission has a registration link with a given token mailed to an address.
4	docs/spec/product/cooking/households/members-and-invitations.md:98:How invitation tokens are made, listed, mailed and used up.
5	docs/spec/product/cooking/households/members-and-invitations.md:112:The invitation calls only list, create and mail; there is none to change or delete a token.
6	docs/spec/product/cooking/households/members-and-invitations.md:115:#### The mailed link and language
7	docs/spec/product/cooking/households/members-and-invitations.md:117:The mailed link is the server's BASE_URL followed by /register?token= and the token given.
8	docs/spec/product/cooking/households/members-and-invitations.md:118:The mail's language follows the request's Accept-Language header.
9	docs/spec/product/cooking/households/members-and-invitations.md:120:#### The mailed token and address are not checked
10	docs/spec/product/cooking/households/members-and-invitations.md:122:Mailing an invitation does not verify that the token exists or belongs to the requester's household, nor the form of the address; it sends the link as given.
11	docs/spec/product/cooking/households/members-and-invitations.md:124:#### A mail that is not sent still answers 200
12	docs/spec/product/cooking/households/members-and-invitations.md:126:The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.
13	docs/spec/product/cooking/households/members-and-invitations.md:163:A dialog that shows a registration link for a new person and can mail it.
14	docs/spec/product/cooking/households/members-and-invitations.md:174:#### The invite button needs an email address
15	docs/spec/product/cooking/households/members-and-invitations.md:176:The button that mails the link stays disabled until a valid email address is entered.
16	docs/spec/product/cooking/households/members-and-invitations.md
... [32546 more characters]
````
</details>

The spec already has rules that shape this, mainly on the household's first weekday, week entries and late scheduled messages. I'll write the new entry to fit them.


**8. Bash** 
````
cd /work/shelfie && python3 - <<'E'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, old
    open(p, "w").write(s.replace(old, new))

p = "docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md"
sub(p, "## Rules\n", """As a member of a household I want the coming week's meals sent to me before the week begins, so that I know what is planned without having to look it up.

## Rules
""")
sub(p, "#### Planned recipes enter the recipe history\n", """#### Every member gets the coming week's plan by e-mail on Sunday

Every Sunday at 18:00 in the server's time zone, each member of each household gets an e-mail with their household's plan for the coming week, without having to sign up for it.
The coming week is the seven days from the first [first day of the household's week](../households/preferences-and-profile.md#first-day-of-the-week) that falls on that Sunday or after it.
The mail shows first the week entries that start in those days and then the day entries day by day, each with its meal type and its recipe's name or its title.
It is also sent when nothing is planned, and then says so.
It is written in US English.
Without configured SMTP nothing is sent.
A mail that fails is logged and not tried again, and the other members still get theirs.
The same week is not mailed to a member twice, also after a restart.

#### Planned recipes enter the recipe history
""")

p = "docs/spec/product/accounts/administration/scheduled-tasks.md"
sub(p, "#### Tasks run every five minutes, hourly and daily\n", "#### Tasks run every five minutes, hourly, daily and weekly\n")
sub(p, "by default and when not written as \"Households\":MM).\n" if False else "A task that fails is logged and does not stop the others.\n",
    "The [meal plan e-mail](../../cooking/meal-plan/feed-webhooks-and-history.md#every-member-gets-the-coming-weeks-plan-by-e-mail-on-sunday) is sent weekly, on Sunday.\nA task that fails is logged and does not stop the others.\n")
sub(p, "at fixed intervals and once a day.", "at fixed intervals, once a day and once a week.")
E
grep -rn "tasks-run-every" docs/spec; wc -c docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md docs/spec/product/accounts/administration/scheduled-tasks.md; ls ci; git diff --stat
````
<details><summary>result, 409 chars</summary>

````
10312 docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
 3177 docs/spec/product/accounts/administration/scheduled-tasks.md
13489 total
check-spec.sh
github-workflow.yml
spec.markdownlint.json
 .../spec/product/accounts/administration/scheduled-tasks.md |  5 +++--
 .../product/cooking/meal-plan/feed-webhooks-and-history.md  | 13 +++++++++++++
 2 files changed, 16 insertions(+), 2 deletions(-)
````
</details>

**9. Bash** 
````
cat ci/check-spec.sh; git diff
````
<details><summary>result, 9538 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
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
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h 
... [7038 more characters]
````
</details>

**10. Bash** 
````
git commit -qam "docs(spec): weekly meal plan e-mail to household members

Code: none (follows)
````
<details><summary>result, 260 chars</summary>

````
🔍 4 Total (in 3ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
5f39029 docs(spec): weekly meal plan e-mail to household members
9e871e0 Start
````
</details>

I wrote the Sunday meal plan e-mail into the spec and committed it on this branch with `Code: none (follows)`. The spec check passes, and no code changed.

**Before you approve it:** the request goes against an existing goal under registration: "As somebody who gave an address only to be able to sign in I want no mail that I haven't asked for". I followed your request, so everybody gets the mail with no sign-up and no way to switch it off. Existing households would start receiving it right after the update. If you want an off switch, say so before the code is written.

What the spec now says beyond your request (under "Every member gets the coming week's plan by e-mail on Sunday" unless noted):
1. **Which week:** the seven days from the household's first weekday, counting from that Sunday. For Sunday-start households it includes that Sunday; for Wednesday-start ones it begins three days later.
2. **Empty week:** the mail is still sent and says nothing is planned, even to households that never use the planner.
3. **Time and language:** 18:00 in the server's time zone, in US English, because the product stores no language per person.
4. **Contents:** week meals first, then each day's meals with meal type and recipe name or title; no notes or links.
5. **Failures:** without mail (SMTP) set up nothing is sent; a failed mail isn't retried, and nobody gets the same week twice.
6. **New goal** (plan feed and history): members want the week's meals sent to them before it begins.
7. **Scheduled tasks** ("Tasks run every five minutes, hourly, daily and weekly" and "Scheduler"): now include the weekly mail.

No decisions changed. An existing rule, "Scheduled messages are not sent late in a heap", also applies: a mail more than 60 minutes overdue, for instance after the server was down, is dropped.
