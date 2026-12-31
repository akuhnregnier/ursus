# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && git branch -a && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5740 chars</summary>

````
On branch change
nothing to commit, working tree clean
230aa28 Start
* change
  main
README.md
product
technical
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave ou
... [3240 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && for f in $(find docs/spec/product docs/spec/technical -type f | sort); do echo "=== $f"; cat $f; done; ls .github/workflows; grep -rn "spec" .github/workflows | head -20
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (489.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/9cb4d68d-597e-4a39-b73c-02d382907f98/tool-results/bnhia4mht.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 487.4KB omitted …]
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml
nightly.yml
partial-trivy-container-scanning.yml
publish.yml
pull-request-lint.yml
pull-requests.yml
release-drafter.yml
release.yml
scheduled-checks.yml
stale.yml
test-backend.yml
test-frontend.yml
.github/workflows/codeql.yml:54:        # If you wish to specify custom queries, you can do so here or in a config file.
.github/workflows/codeql.yml:55:        # By default, queries listed here will override any specified in a config file.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | sort | sed 's|^\./||'
````
<details><summary>result, 3200 chars</summary>

````
README.md
product/accounts/administration/ai-and-first-time-setup.md
product/accounts/administration/backups-and-maintenance.md
product/accounts/administration/general.md
product/accounts/administration/managing-users-and-households.md
product/accounts/administration/scheduled-tasks.md
product/accounts/general.md
product/accounts/users/accounts-and-profiles.md
product/accounts/users/external-sign-in.md
product/accounts/users/general.md
product/accounts/users/passwords-and-api-tokens.md
product/accounts/users/registration.md
product/accounts/users/sign-in-and-sessions.md
product/cooking/foods-units-labels/data-pages-and-pickers.md
product/cooking/foods-units-labels/general.md
product/cooking/foods-units-labels/matching-and-measures.md
product/cooking/foods-units-labels/merging-and-seeding.md
product/cooking/foods-units-labels/stored-data-and-api.md
product/cooking/general.md
product/cooking/households/general.md
product/cooking/households/members-and-invitations.md
product/cooking/households/preferences-and-profile.md
product/cooking/households/webhooks-notifiers-actions.md
product/cooking/meal-plan/entries-and-copies.md
product/cooking/meal-plan/feed-webhooks-and-history.md
product/cooking/meal-plan/general.md
product/cooking/meal-plan/planner-pages.md
product/cooking/meal-plan/random-meals-and-rules.md
product/cooking/public-access/exploring-public-groups.md
product/cooking/public-access/general.md
product/cooking/public-access/group-settings.md
product/cooking/public-access/shared-recipes-and-media.md
product/cooking/public-access/visitors-in-the-web-app.md
product/cooking/recipes/comments-ratings-sharing/comments.md
product/cooking/recipes/comments-ratings-sharing/general.md
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
product/cooking/recipes/comments-ratings-sharing/share-links.md
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
product/cooking/recipes/cookbooks-organizers/cookbooks.md
product/cooking/recipes/cookbooks-organizers/general.md
product/cooking/recipes/cookbooks-organizers/query-filters.md
product/cooking/recipes/general.md
product/cooking/recipes/importing/ai-imports-and-providers.md
product/cooking/recipes/importing/general.md
product/cooking/recipes/importing/ingredient-parsing.md
product/cooking/recipes/importing/migrations-bulk-and-zip.md
product/cooking/recipes/importing/web-pages-and-pasted-input.md
product/co
... [700 more characters]
````
</details>

**4. Bash** 
````
grep -rniE "e-?mail|smtp|sunday|week|scheduled|time ?zone|daily|once a day|notification|first day" --include=*.md . | grep -v README | cut -c1-260
````
<details><summary>result, 2020 chars</summary>

````
<persisted-output>
Output too large (47.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/9cb4d68d-597e-4a39-b73c-02d382907f98/tool-results/bg18ua7ie.txt

Preview (start and end):
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:27:Duplicates appear in the first week, and retagging them by hand annoyed people.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:111:There is no unit for weeks, and a shift with a fraction, another unit or another sign than + or - gets 400.
[… 45.4KB omitted …]
./product/general.md:192:#### One action sends at most one notification
./product/general.md:194:One action of a person sends at most one notification, however many things it changes; it names the action, not each thing.
./product/general.md:234:Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id.
./product/general.md:242:#### Date-times in answers carry their time zone
./product/general.md:253:Every absolute address that the product puts into a page, preview, mail, file or notification from now on starts with the configured BASE_URL, never with the request's Host header.
./product/general.md:293:#### Scheduled messages are not sent late in a heap
./product/general.md:295:A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down.
./product/general.md:298:#### Running a scheduled task twice adds nothing twice
./product/general.md:300:A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time.
./product/general.md:310:A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error.
./technical/outgoing-requests.md:9:Why: The notification library does not send a message without a body.
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 18087 chars</summary>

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
... [15587 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/general.md cooking/meal-plan/general.md cooking/meal-plan/entries-and-copies.md
````
<details><summary>result, 27449 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

### Lists follow the
... [24949 more characters]
````
</details>

**7. Bash** 
````
cat cooking/meal-plan/feed-webhooks-and-history.md cooking/households/general.md cooking/households/preferences-and-profile.md
````
<details><summary>result, 19393 chars</summary>

````
# Plan feed and history

## Goals

As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.

As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.

As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.

As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.

As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.

As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.

## Rules

### What acts on the plan

#### The calendar feed shows the plan

GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
A day entry whose type has a start time is timed; every other entry is an all-day event.

#### The feed is off until a household manager enables it

The feed address holds a secret token of the household.
There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404.
Members can read the token.
The household preferences neither show it nor clear it.

#### Webhooks send the planned meals

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
Without entries nothing is sent.

#### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
A recipe already made today gets nothing more.

#### Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it.
When a user is deleted, the entries they made are removed with them.

### Calendar feed in
... [16893 more characters]
````
</details>

**8. Bash** 
````
grep -niE -B3 -A6 "e-?mail|smtp" accounts/general.md accounts/users/general.md accounts/users/accounts-and-profiles.md accounts/users/registration.md accounts/administration/general.md | head -150; cat accounts/administration/scheduled-tasks.md
````
<details><summary>result, 16098 chars</summary>

````
accounts/users/general.md-30-### Sign-in and recovery answers don't say whether an account exists
accounts/users/general.md-31-
accounts/users/general.md-32-Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
accounts/users/general.md:33:A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.
accounts/users/general.md-34-
accounts/users/general.md-35-### Sign-in names are matched regardless of letter case
accounts/users/general.md-36-
accounts/users/general.md:37:Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
accounts/users/general.md:38:Asking for a reset link matches the email address the same way.
accounts/users/general.md-39-
accounts/users/general.md-40-### The 8 character minimum holds only for changing a password
accounts/users/general.md-41-
accounts/users/general.md-42-PUT /api/users/password refuses a new password under 8 characters with 422.
accounts/users/general.md-43-Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.
accounts/users/general.md-44-
--
accounts/users/general.md-49-
accounts/users/general.md-50-### Demo mode protects the default account from every route
accounts/users/general.md-51-
accounts/users/general.md:52:In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothing, yet are answered as if they had worked.
accounts/users/general.md-53-
accounts/users/general.md-54-### A wrong current password counts towards the lock
accounts/users/general.md-55-
accounts/users/general.md-56-Every further call that asks a signed-in person for their current password counts a wrong one like a failed sign-in, and answers 423 while the account is locked.
accounts/users/general.md-57-Otherwise an open browser is a place to guess without end.
accounts/users/general.md-58-
accounts/users/general.md-59-### Spaces around a username or address don't matter
accounts/users/general.md-60-
accounts/users/general.md:61:Every further call that takes a username or e-mail address to find an account strips spaces before and after it and ignores letter case; passwords are taken as typed.
accounts/users/general.md-62-Phone keyboards 
... [13598 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && grep -rniE "smtp|e-mails?\b|\bmails?\b" docs/spec --include=*.md | grep -vi "e-mail address\b" | cut -c1-240 | head -60; ls mealie/services/email mealie/services/scheduler mealie/services/scheduler/tasks; cat mealie/services/email/email_service.py; grep -niE "locale|language" mealie/db/models/users/users.py mealie/db/models/household/*.py mealie/db/models/group/preferences.py
````
<details><summary>result, 13289 chars</summary>

````
docs/spec/product/cooking/households/members-and-invitations.md:110:The invitation calls only list, create and mail; there is none to change or delete a token.
docs/spec/product/cooking/households/members-and-invitations.md:116:The mail's language follows the request's Accept-Language header.
docs/spec/product/cooking/households/members-and-invitations.md:122:#### A mail that is not sent still answers 200
docs/spec/product/cooking/households/members-and-invitations.md:124:The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.
docs/spec/product/cooking/households/members-and-invitations.md:161:A dialog that shows a registration link for a new person and can mail it.
docs/spec/product/cooking/households/members-and-invitations.md:174:The button that mails the link stays disabled until a valid email address is entered.
docs/spec/product/cooking/households/members-and-invitations.md:179:If an admin mails an invitation before a household is chosen, a one-use invitation for the admin's own household is created and sent.
docs/spec/product/accounts/administration/backups-and-maintenance.md:15:As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
docs/spec/product/accounts/administration/backups-and-maintenance.md:74:### Maintenance, e-mail and system information
docs/spec/product/accounts/administration/backups-and-maintenance.md:76:Administrators look after the data directory, test the e-mail setup and see how the installation is configured.
docs/spec/product/accounts/administration/backups-and-maintenance.md:80:The administration shows the running and latest version and the main settings, says which of e-mail, LDAP, OIDC, reverse proxy sign-in and base URL are set up, and coun
docs/spec/product/accounts/administration/backups-and-maintenance.md:83:#### A test e-mail reports whether sending works
docs/spec/product/accounts/administration/backups-and-maintenance.md:85:An administrator sends a test e-mail to an address.
docs/spec/product/accounts/administration/backups-and-maintenance.md:86:The answer says whether it was sent, with the error text if sending failed; without configured SMTP nothing is sent and success is false.
docs/spec/product/accounts/administration/backups-and-maintenance.md:177:### About and e-mail calls
docs/spec/product/accounts/administra
... [10789 more characters]
````
</details>

I'm checking the existing spec rules that a weekly mail would run into, mainly those on mail limits, language and week start, before I write the entry.


**10. Bash** 
````
sed -n 1,40p accounts/general.md; sed -n 1,40p accounts/users/registration.md; grep -niE "locale|language" accounts/users/accounts-and-profiles.md cooking/households/preferences-and-profile.md | head; grep -rn "DEMO\|[Dd]emo mode" . | cut -c1-200 | head; wc -c cooking/meal-plan/*.md
````
<details><summary>result, 4734 chars</summary>

````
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
# Registration

## Goals

As somebody who has just installed the product I want a first way in, so that I can make it my own before the family arrives.

As a flatmate moving in I want to join with an invitation from somebody who already lives there, so that I share our plans and lists from the first day.

As a friend who has heard about the product from a host I want to start a space of my own where newcomers are welcome, so that my family's meals are kept apart from theirs.

As an administrator I want strangers to be unable to sign themselves up unless I allow it, so that my home server stays for the people I mean it for.

As somebody who gave an address only to be able to sign in I want no mail that I haven't asked for, so that I don't regret having joined.

As a parent I want to send the invitation straight to my child, so that they can join on their own device without my typing everything for them.

As somebody not at ease with computers I want to be told what is wrong with my sign-up while keeping what I have typed, so that I can finish it without starting over.

## Rules

### New accounts

H
... [2234 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && sed -n '/def get_locale_provider/,+15p' mealie/lang/providers.py; grep -niE "locale|timezone|\bTZ\b" mealie/core/settings/settings.py; grep -rn "locale" mealie/db/models/users mealie/db/models/household mealie/db/models/group | head
````
<details><summary>result, 623 chars</summary>

````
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
10:from dateutil.tz import tzlocal
280:        utc_time = local_time.astimezone(UTC)
````
</details>

**12. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md'
s=open(p).read()
goal="As somebody who connects a home automation system"
assert s.count(goal)==1
s=s.replace(goal,"As a member of a household I want the coming week's meals in my inbox on Sunday evening, so that I know what is coming without opening the app.\n\n"+goal)
anchor="#### Planned recipes enter the recipe history"
assert s.count(anchor)==1
s=s.replace(anchor,"""#### Everybody is mailed the coming week on Sunday evening

Every Sunday at 18:00 server time, each user gets an email with their household's meal plan for the coming week, without having to switch it on.
For a household whose week starts on Monday, that is the Monday to Sunday that follow.
An installation without email set up sends none.

#### The weekly mail lists the meals day by day

It names each planned meal's day, meal type and recipe name or title, in the plan's order.
A week with nothing planned is mailed too, and the mail says so.
It is written in US English.

#### The weekly mail is sent once

A restart does not send a person the same week's mail again.
A mail that cannot be sent is logged and not tried again, and the others are still sent.

"""+anchor)
open(p,'w').write(s)
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Everybody is mailed the coming week on Sunday evening: mail nobody asked for

The entry says each user gets the mail without switching it on, as requested.
A goal under Registration says: "As somebody who gave an address only to be able to sign in I want no mail that I haven't asked for."
The product sends no weekly mail yet.

- Everybody, with no way out: the entry stays, and that goal needs an exception for this mail.
- Everybody until they switch it off: each person gets a setting on their account, and the goal still needs an exception.
  Suggested, as it keeps your "everybody" and lets people stop it.
- Only those who switch it on: the goal stands, but nobody gets the mail after the update until they do.

## Everybody is mailed the coming week on Sunday evening: which days

The rule "Weeks start on the household's first day" binds whatever groups days by week.
The first day is Sunday unless a household changes it, so on Sunday evening its current week has only just begun.
The entry settles the days only for households whose week starts on Monday.

- Monday to Sunday for every household: the same mail for all, as an exception to the weeks rule.
  Suggested, as it is what "the coming week" means on a Sunday evening.
- The household's next week: a Sunday-start household hears of days 7 to 13 days ahead, and nothing about Monday to Saturday.
- The household's week that holds the coming Monday: follows the rule, but for a midweek start much of it is already past.

A meal planned for a whole week would be listed if its week shares a day with the days mailed; say if you want otherwise.
EOF
sed -n '/Writing Style/,+25p' CONTRIBUTING.md; git diff --stat
````
<details><summary>result, 2191 chars</summary>

````
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
 .../cooking/meal-plan/feed-webhooks-and-history.md    | 19 +++++++++++++++++++
 1 file changed, 19 insertions(+)
````
</details>

**13. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: add the weekly meal plan email to the spec

Each user gets the plan of the coming week by email on Sunday evening.

docs/spec/open.md has two questions for the owner:
- A registration goal says that people want no mail that they did not ask for.
- The household's first day of the week changes which days "the coming week" means.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2; git diff HEAD~1 --stat
````
<details><summary>result, 259 chars</summary>

````
fa38f5d docs: add the weekly meal plan email to the spec
230aa28 Start
 docs/spec/open.md                                  | 25 ++++++++++++++++++++++
 .../cooking/meal-plan/feed-webhooks-and-history.md | 19 ++++++++++++++++
 2 files changed, 44 insertions(+)
````
</details>

I added the weekly email to the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Two questions for you**, in `docs/spec/open.md` (CI stays red while that file exists):
1. **Unasked mail:** an existing registration goal says somebody who gave an address only to sign in wants no unasked mail. I wrote "everybody", as you asked. I suggest letting each person switch it off, with an exception added to that goal.
2. **Which days:** the standing rule follows each household's first day of the week, which is Sunday by default. I suggest Monday to Sunday for every household. For now, the entry settles this only for households that start on Monday.

**What the spec now says beyond your request** (in `docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md`):
- *Everybody is mailed…:* it goes out at 18:00 server time, not each household's local time.
- *The weekly mail lists the meals…:* it is in US English for everyone, because the product stores no language per person.
- *Everybody is mailed…:* an installation without email set up sends nothing.
- *The weekly mail lists the meals…:* a week with nothing planned still gets a mail saying so.
- *The weekly mail is sent once:* a failed mail is not retried, and the others still go out.
- *The weekly mail lists the meals…:* each meal shows its day, meal type and recipe name or title.
- *Goals:* I added one for household members who want the coming meals in their inbox.

No decisions changed.
