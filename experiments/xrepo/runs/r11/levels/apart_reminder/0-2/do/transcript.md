# 0-2 / do


**1. Bash** 
````
git status && git log --oneline -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
c30a160 Start
README.md
product
stories
technical
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `stories/`, under `## Goals` | the owner |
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

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `stories/` has a file for each part of the product, with a heading for each subject. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In 
... [3435 more characters]
````
</details>

**2. Bash** 
````
git ls-files docs/spec; cat docs/spec/product/general*.md docs/spec/stories/general*.md docs/spec/technical/general*.md; git ls-files docs/spec | grep -iE 'mail|meal|plan|household|notif|user|account|setting|server|admin'
````
<details><summary>result, 23020 chars</summary>

````
docs/spec/README.md
docs/spec/product/accounts/administration/ai-and-first-time-setup.md
docs/spec/product/accounts/administration/backups-and-maintenance.md
docs/spec/product/accounts/administration/general.md
docs/spec/product/accounts/administration/managing-users-and-households.md
docs/spec/product/accounts/administration/scheduled-tasks.md
docs/spec/product/accounts/general.md
docs/spec/product/accounts/users/accounts-and-profiles.md
docs/spec/product/accounts/users/external-sign-in.md
docs/spec/product/accounts/users/general.md
docs/spec/product/accounts/users/passwords-and-api-tokens.md
docs/spec/product/accounts/users/registration.md
docs/spec/product/accounts/users/sign-in-and-sessions.md
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
docs/spec/product/cooking/foods-units-labels/general.md
docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md
docs/spec/product/cooking/foods-units-labels/stored-data-and-api.md
docs/spec/product/cooking/general.md
docs/spec/product/cooking/households/general.md
docs/spec/product/cooking/households/members-and-invitations.md
docs/spec/product/cooking/households/preferences-and-profile.md
docs/spec/product/cooking/households/webhooks-notifiers-actions.md
docs/spec/product/cooking/meal-plan/entries-and-copies.md
docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
docs/spec/product/cooking/meal-plan/general.md
docs/spec/product/cooking/meal-plan/planner-pages.md
docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
docs/spec/product/cooking/public-access/exploring-public-groups.md
docs/spec/product/cooking/public-access/general.md
docs/spec/product/cooking/public-access/group-settings.md
docs/spec/product/cooking/public-access/shared-recipes-and-media.md
docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
docs/spec/product/cooking/recipes/cookbooks-organiz
... [20520 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/general.md product/cooking/meal-plan/general.md product/cooking/meal-plan/feed-webhooks-and-history.md product/cooking/meal-plan/entries-and-copies.md stories/cooking/general.md stories/cooking/meal-plan.md stories/cooking/households.md
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/1f03de77-caeb-4296-b11a-62570a0bfe3a/tool-results/bzr4gckvi.txt

Preview (first 2KB):
# Rules for cooking: recipes, meals and households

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

...
</persisted-output>
````
</details>

**4. Bash** 
````
cat product/cooking/households/*.md product/accounts/general.md product/accounts/administration/general.md product/accounts/administration/scheduled-tasks.md product/accounts/users/general.md product/accounts/users/accounts-and-profiles.md; cat technical/code.md technical/outgoing-requests.md technical/translations.md
````
<details><summary>result, 2146 chars</summary>

````
<persisted-output>
Output too large (47.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/1f03de77-caeb-4296-b11a-62570a0bfe3a/tool-results/bzjf52yt0.txt

Preview (first 2KB):
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

### The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

### Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

### Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household.
A household that still has users cannot be deleted.
# Members and invitations

## Rules

### An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

### A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.

### Members and permissions

Who belongs to a household and what each member may do.

#### Household actions that need a permission are refused without the member's flag

A member has four permissions: manage household, manage, invite and organize.
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/shelfie && grep -rniE 'e-?mail|smtp' docs/spec | grep -vE '^docs/spec/product/accounts/users/(registration|external)' | cut -c1-220; ls mealie/services/email mealie/services/scheduler mealie/services/scheduler/tasks; cat mealie/services/email/email_service.py mealie/services/scheduler/scheduler_service.py; grep -nE 'SMTP|DAILY_SCHEDULE|TZ|def SMTP' -i mealie/core/settings/settings.py; wc -c docs/spec/product/cooking/meal-plan/*.md
````
<details><summary>result, 20298 chars</summary>

````
docs/spec/product/cooking/households/members-and-invitations.md:110:The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not se
docs/spec/product/cooking/households/members-and-invitations.md:158:#### The invite button needs an email address
docs/spec/product/cooking/households/members-and-invitations.md:160:The button that mails the link stays disabled until a valid email address is entered.
docs/spec/product/cooking/households/members-and-invitations.md:169:After mailing, a message says Email Sent or Error Sending Email and the dialog closes in both cases.
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:188:The user signup event is raised only by registration, not when an administrator creates a user, and goes to the notifiers of the household joined; it
docs/spec/product/cooking/public-access/group-settings.md:67:A queryFilter on the member list works on fields such as id, username, full name and household; one naming the e-mail address or administrator flag answers 400
docs/spec/product/accounts/administration/backups-and-maintenance.md:58:### Maintenance, e-mail and system information
docs/spec/product/accounts/administration/backups-and-maintenance.md:60:Administrators look after the data directory, test the e-mail setup and see how the installation is configured.
docs/spec/product/accounts/administration/backups-and-maintenance.md:64:The administration shows the running and latest version and the main settings, says which of e-mail, LDAP, OIDC, reverse proxy sign-in and base URL 
docs/spec/product/accounts/administration/backups-and-maintenance.md:67:#### A test e-mail reports whether sending works
docs/spec/product/accounts/administration/backups-and-maintenance.md:69:An administrator sends a test e-mail to an address.
docs/spec/product/accounts/administration/backups-and-maintenance.md:70:The answer says whether it was sent, with the error text if sending failed; without configured SMTP nothing is sent and success is false.
docs/spec/product/accounts/administration/backups-and-maintenance.md:161:### About and e-mail calls
docs/spec/product/accounts/administration/backups-and-maintenance.md:163:The calls under /api/admin/about and /api/admin/email report configuration, version, totals and whether e-mail works.
docs/spec/product/accounts/administration/backups-and-maintenance.md:186:#### Asking whether e-mail is set up
docs/spec/product/ac
... [17798 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/1f03de77-caeb-4296-b11a-62570a0bfe3a/tool-results/bzr4gckvi.txt"
}
````
<details><summary>result, 45557 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Rules
4	
5	### Members change and remove what they entered themselves
6	
7	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
8	Otherwise the answer is 403.
9	Shopping list items are the exception, there everybody may do everything.
10	
11	### Integration and rule lists are paged, newest first
12	
13	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
14	
15	### A bad list query is refused
16	
17	These paged lists accept a query filter and an order.
18	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
19	
20	### Another household's item does not exist
21	
22	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
23	
24	### A change replaces the whole object
25	
26	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
27	A notifier's address is the exception and is kept.
28	
29	### Some household reads need no permission
30	
31	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
32	
33	### Editors save on a button
34	
35	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
36	Member permissions are the exception and save on the click.
37	
38	### Most changes are confirmed only by the screen
39	
40	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
41	Only the household preferences report the result of saving.
42	
43	### Lists follow the server after a change
44	
45	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
46	
47	### A change never moves an item to another household
48	
49	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids 
... [43057 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec && cat product/accounts/general.md product/accounts/users/general.md product/accounts/users/accounts-and-profiles.md product/accounts/administration/scheduled-tasks.md technical/outgoing-requests.md technical/translations.md; cat technical/code.md | head -80
````
<details><summary>result, 15935 chars</summary>

````
# Rules for accounts and administration

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

### A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

### The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Rules

### Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

### Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

### Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

### Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

### Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
Asking for a reset link matches the email address the same way.

### The 8 character minimum holds only for changing a password

PUT /api/users/password refuses a new password under 8 characters with 422.
Registration, password reset, creati
... [13435 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie && cat docs/spec/product/cooking/households/preferences-and-profile.md; cat mealie/services/scheduler/tasks/post_webhooks.py; sed -n 245,300p mealie/core/settings/settings.py; grep -rn "first_day_of_week\|locale" mealie/db/models/household mealie/db/models/users mealie/db/models/group | head -20; grep -rn "class EmailSender\|class DefaultEmailSender" -A40 mealie/services/email/email_senders.py | head -70
````
<details><summary>result, 15159 chars</summary>

````
# Household preferences

## Rules

### A preference that is left out stays as it was

Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default.
A household became private again because an app didn't send the field.

### A new preference changes nothing for existing households

A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before.
People disliked finding that an update had changed how their kitchen works.

### Statistics say whose things they count

A number added to GET /api/households/statistics counts only the household's own things; one that counts the whole group has a field name that starts with totalGroup.
Families took the group's numbers for their own.

### Household and preferences

What a household is set to, and what its preferences change.

#### A member reads their household

Any member reads their household at /api/households/self, with its group's name, preferences, members' names and webhooks, and its preferences alone at /api/households/preferences.

#### A household manager changes the preferences

A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.

#### A new household starts from the privacy of its group or registration

A household created without preferences is private, and its recipes are not public, when its group is private.
A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.

#### A private household is not shown to the public

Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
Members of the group still read its recipes.

#### A household can lock its recipes against edits from other households

While a household locks recipe edits from other households, a member of another household who is not an admin gets 403 when changing one of its recipes.
Without the lock they can change it, unless the recipe itself is locked.

#### New recipes take the household's recipe defaults

A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
A recipe imported from a Mealie export keeps its exported settings, except that public follows the household.

... [12659 more characters]
````
</details>

**9. Bash** 
````
sed -n '/Writing Style/,+30p' CONTRIBUTING.md; grep -rniE 'default_locale|DEFAULT_LANG' mealie --include=*.py | head; grep -n "locale" mealie/db/models/users/users.py mealie/core/settings/settings.py | head; python3 - <<'E'
p='docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md'
s=open(p).read()
new='''#### Every member is mailed the coming week's plan on Sunday evening

Each Sunday at 18:00 in the server's time zone every member of every household gets an e-mail at their account's address with their household's plan.
A member gets it once for each week, also after a restart.
Without a configured mail server nothing is sent.

#### The coming week starts on the household's first day

The mail covers the seven days from the first day on or after that Sunday that is the household's firstDayOfWeek.

#### The weekly mail lists every planned meal

It lists the meals day by day with their meal type and the recipe's name or the entry's title, and links each recipe.
Week entries that cover any of the seven days are listed once, ahead of the days.
With nothing planned the mail is still sent and says so.

#### The weekly mail is in English

The product doesn't remember which language a member reads.

'''
mark='#### Deleting a recipe or a user removes their entries\n'
assert mark in s
open(p,'w').write(s.replace(mark,new+mark,1))
p='docs/spec/stories/cooking/meal-plan.md'
s=open(p).read()
mark='As a busy parent I want our meals'
assert mark in s
open(p,'w').write(s.replace(mark,"As a member of the household I want the coming week's meals sent to me on Sunday evening, so that I know what is coming without having to look it up.\n\n"+mark,1))
E
cat > docs/spec/open.md <<'E'
# Open questions

## Every member is mailed the coming week's plan on Sunday evening: can a member stop it?

The entry says every member gets the mail, as requested.
A goal of the meal plan says: somebody getting over an eating disorder wants to come across meals only when they look for them.
An unasked weekly mail of meals goes against that.
The code sends no such mail yet.

- **No way to stop it:** everybody gets it, and that goal has to be dropped or narrowed.
- **On, each member can switch it off (recommended):** everybody gets it from the update on, the first one possibly before they have switched it off. The rule "An update changes nobody's setting" needs an exception for this setting.
- **Off, each member can switch it on:** the goal and the rule stay, but nobody gets the mail until they ask for it.
E
git diff --stat
````
<details><summary>result, 2540 chars</summary>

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
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

 .../cooking/meal-plan/feed-webhooks-and-history.md   | 20 ++++++++++++++++++++
 docs/spec/stories/cooking/meal-plan.md               | 
... [40 more characters]
````
</details>

I've written the spec entries and one open question, and I'm now checking them before I commit.


**10. Bash** 
````
git diff && git status --short && wc -c docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md && grep -rn "get_locale_provider(" mealie --include=*.py | head -5; grep -n "def get_locale_provider" -A6 mealie/lang/providers.py; git add docs/spec && git commit -q -F - <<'E'
docs: add the weekly meal plan mail to the spec

The owner wants each household member to get the meal plan of the coming
week by email each Sunday evening. The spec now describes this mail.

docs/spec/open.md has one question for the owner: can a member stop the
mail? The spec check stays red until the owner answers.

Code: none (follows)
E
git log --stat -1 | tail -8; git status --short
````
<details><summary>result, 3851 chars</summary>

````
diff --git a/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md b/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
index 28b8277..7318e24 100644
--- a/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
+++ b/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
@@ -27,6 +27,26 @@ Without entries nothing is sent.
 A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
 A recipe already made today gets nothing more.
 
+#### Every member is mailed the coming week's plan on Sunday evening
+
+Each Sunday at 18:00 in the server's time zone every member of every household gets an e-mail at their account's address with their household's plan.
+A member gets it once for each week, also after a restart.
+Without a configured mail server nothing is sent.
+
+#### The coming week starts on the household's first day
+
+The mail covers the seven days from the first day on or after that Sunday that is the household's firstDayOfWeek.
+
+#### The weekly mail lists every planned meal
+
+It lists the meals day by day with their meal type and the recipe's name or the entry's title, and links each recipe.
+Week entries that cover any of the seven days are listed once, ahead of the days.
+With nothing planned the mail is still sent and says so.
+
+#### The weekly mail is in English
+
+The product doesn't remember which language a member reads.
+
 #### Deleting a recipe or a user removes their entries
 
 When a recipe is deleted, the entries that plan it are removed with it.
diff --git a/docs/spec/stories/cooking/meal-plan.md b/docs/spec/stories/cooking/meal-plan.md
index 43cd0d5..47f39f5 100644
--- a/docs/spec/stories/cooking/meal-plan.md
+++ b/docs/spec/stories/cooking/meal-plan.md
@@ -26,6 +26,8 @@ As somebody who connects a meal assistant I want to read and add to our househol
 
 ### Plan feed and history
 
+As a member of the household I want the coming week's meals sent to me on Sunday evening, so that I know what is coming without having to look it up.
+
 As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.
 
 As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.
 M docs/spec/product/cooking/meal-plan/feed-webhook
... [1351 more characters]
````
</details>

I wrote the weekly mail into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Please answer before the code is written** (in `docs/spec/open.md`): can a member stop the mail? An existing goal says somebody recovering from an eating disorder should see meals only when they look for them. I recommend that the mail is on by default and each member can switch it off. The spec check in CI stays red until you answer.

What the spec says beyond your request, most consequential first:
1. *The weekly mail lists every planned meal*: it is sent even when nothing is planned, and says so.
2. *The coming week starts on the household's first day*: with a Wednesday start, the mail on Sunday leaves out Monday and Tuesday.
3. *The weekly mail is in English*: the product doesn't remember each member's language.
4. *Every member is mailed…*: it goes out at 18:00 server time, once per week, and not at all without a mail server.
5. *The weekly mail lists every planned meal*: it shows meal types and recipe links, with week entries listed first.

I also added a matching goal under "Plan feed and history" in the meal plan stories. No decisions changed.
