# 5-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; ls -R; cat README.md; wc -c $(find . -type f); grep -rn '^#' .
````
<details><summary>result, 2066 chars</summary>

````
<persisted-output>
Output too large (141.1KB). Full output saved to: /root/.claude/projects/-work-mealie/f872b30e-d094-4c9b-aec9-f456110621fd/tool-results/bhp86ij48.txt

Preview (first 2KB):
.:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat README.md; cat general.md; cat households.md
````
<details><summary>result, 2180 chars</summary>

````
<persisted-output>
Output too large (75.3KB). Full output saved to: /root/.claude/projects/-work-mealie/f872b30e-d094-4c9b-aec9-f456110621fd/tool-results/bcimhw4an.txt

Preview (first 2KB):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
...
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 39706 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	
12	### Only the en-US texts are edited by hand
13	
14	A new or changed text is added to the en-US locale files only.
15	All other locales are managed through Crowdin and are never modified.
16	Tests do not hardcode non-English translations.
17	
18	### Generated types and exports follow the schemas
19	
20	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
21	They are never edited by hand.
22	
23	### Database changes come with migrations for both databases
24	
25	The product runs on SQLite and on PostgreSQL.
26	Every change of the database schema comes with a migration that works on both.
27	
28	### An action that finds nothing to do says so
29	
30	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
31	People took a silent 200 for done.
32	Saving an entry without a change is not an action.
33	
34	### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [37206 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/households.md"
}
````
<details><summary>result, 39622 chars</summary>

````
1	# Households
2	
3	The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
4	
5	## Members change and remove what they entered themselves
6	
7	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
8	Otherwise the answer is 403.
9	Shopping list items are the exception, there everybody may do everything.
10	
11	## An invitation gives no more than the inviter has
12	
13	In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
14	Permissions are given afterwards by somebody who may manage the household.
15	
16	## A new kind of webhook that fails is tried again once
17	
18	For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
19	
20	## Integration and rule lists are paged, newest first
21	
22	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
23	
24	## A bad list query is refused
25	
26	These paged lists accept a query filter and an order.
27	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
28	
29	## Another household's item does not exist
30	
31	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
32	
33	## A change replaces the whole object
34	
35	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
36	A notifier's address is the exception and is kept.
37	
38	## Some household reads need no permission
39	
40	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
41	
42	## Server requests to entered addresses have fixed limits
43	
44	Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
45	Redirects are followed, and every hop is checked against the blocked and allowed targets again.
46	
47	## Event notifications never fail the action
48	
49	Notifications caused by a person's
... [37122 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; grep -n '^##' users-and-signing-in.md administration-and-scheduled-tasks.md public-access-and-the-group-s-pages.md what-people-add-to-recipes-and-share-lin.md shopping-lists.md meal-plan.md
````
<details><summary>result, 2121 chars</summary>

````
<persisted-output>
Output too large (72.4KB). Full output saved to: /root/.claude/projects/-work-mealie/f872b30e-d094-4c9b-aec9-f456110621fd/tool-results/byledisar.txt

Preview (first 2KB):
users-and-signing-in.md:6:## Nobody raises their own rights
users-and-signing-in.md:10:## Passwords and API token secrets are not handed out
users-and-signing-in.md:15:## Every long-lived access has a name
users-and-signing-in.md:19:## Every way of signing in answers with the same session
users-and-signing-in.md:24:## Sign-in and recovery answers don't say whether an account exists
users-and-signing-in.md:29:## Sign-in names are matched regardless of letter case
users-and-signing-in.md:34:## The user routes act only on one's own account
users-and-signing-in.md:39:## The 8 character minimum holds only for changing a password
users-and-signing-in.md:44:## Only the first 72 bytes of a password count
users-and-signing-in.md:49:## Accounts created by external sign-in start without household permissions
users-and-signing-in.md:54:## Demo mode protects the default account from every route
users-and-signing-in.md:58:## A wrong current password counts towards the lock
users-and-signing-in.md:63:## A new way to change one's address asks for the password
users-and-signing-in.md:68:## Spaces around a username or address don't matter
users-and-signing-in.md:73:## An API token cannot take over the account
users-and-signing-in.md:78:## An uploaded picture is upright and carries no metadata
users-and-signing-in.md:83:## What the provider overwrites cannot be edited
users-and-signing-in.md:88:## A password change ends sessions but not API tokens
users-and-signing-in.md:95:## Sessions from before a password change are refused by their issue time
users-and-signing-in.md:102:## Reset mail is prepared after the answer
users-and-signing-in.md:109:## The server sets the session cookie
users-and-signing-in.md:115:## A provider picture never stops a sign-in
users-and-signing-in.md:121:## User account: who someone is and what they may do
users-and-signing-in.md:129:## Signing in, tokens and passwords
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; grep -niE 'delet[a-z]* (a |the )?(user|account|household|group)|(user|account|household|group)[^.]{0,30}(is |are )?(deleted|removed)|backup|restore|what (a|the) (user|person|member) (wrote|entered)|notice|board|createdBy|updatedAt|announcement' users-and-signing-in.md administration-and-scheduled-tasks.md public-access-and-the-group-s-pages.md what-people-add-to-recipes-and-share-lin.md shopping-lists.md meal-plan.md recipes.md getting-recipes-in.md cookbooks-and-organizers.md foods-units-and-labels.md | cut -c1-260
````
<details><summary>result, 18808 chars</summary>

````
users-and-signing-in.md:71:Phone keyboards add a space after a suggested word.
users-and-signing-in.md:198:In demo mode this account cannot be changed or deleted.
users-and-signing-in.md:279:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).
users-and-signing-in.md:283:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
users-and-signing-in.md:488:Reading, replacing, creating and deleting accounts, and their pictures.
users-and-signing-in.md:492:PUT /api/users/{id} requires email, and omitted fields fall back to defaults, among them advanced off, announcements shown and sign-in method Mealie.
users-and-signing-in.md:678:Its first step also offers to restore a backup or to go to the home page instead.
users-and-signing-in.md:733:Ticking or unticking "show announcements" or advanced features on the settings page saves the account immediately, without Update.
administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
administration-and-scheduled-tasks.md:15:## A backup is made before the installation is overwritten
administration-and-scheduled-tasks.md:17:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
administration-and-scheduled-tasks.md:18:Administrators only noticed that they had no fresh backup when they needed it.
administration-and-scheduled-tasks.md:22:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
administration-and-scheduled-tasks.md:49:## Server messages appear as notices
administration-and-scheduled-tasks.md:51:When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
administration-and-scheduled-tasks.md:52:A notice that the page itself raises right afterwards takes its place.
administration-and-scheduled-tasks.md:56:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until
... [16308 more characters]
````
</details>

**7. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'EOF'
import json,re
R=[
("Members change and remove what they entered themselves","PUT and DELETE are allowed only to the notice's author or a member who may manage the household; everyone else in the household gets 403, although the request only says every member can post."),
("What runs out runs out after 14 days, at most after 180","A notice posted without until gets the date 14 days after it was made (returned in the answer), and an until more than 180 days ahead is refused with 422."),
("Whoever did something is shown with id and full name","Every notice returned also needs createdBy with exactly id and fullName (no username, e-mail or admin flag), beyond the four fields the request lists."),
("Names have at most 100 characters, texts at most 2000","title is limited to 100 and text to 2000 characters, and longer input is refused with 422, never truncated."),
("Spaces alone are no text","title and text are trimmed before saving, and if either is then empty the answer is 422."),
("A repeated request adds only once","POST must accept an Idempotency-Key header, so the same user repeating the same key on this call within 24 hours gets the first answer and no second notice."),
("A day is a date without a time","until is a plain YYYY-MM-DD with no time or time zone and is returned exactly as sent."),
("A refusal names the missing permission","The 403 for changing or removing someone else's notice carries a detail.message naming the permission needed (managing the household)."),
("Equal entries keep one order","Notices that tie on the newest-first sort field must be ordered by ascending id."),
("Database changes come with migrations for both databases","The new notice storage needs a migration that works on SQLite and PostgreSQL."),
("Every stored date-time survives a backup and restore","Any date-time column of the new table, such as the creation time used for sorting, must come back from a restore as a date-time and not as text."),
("Deleting a household removes its integrations","Deleting a household without users already takes its belongings with it, so leftover notices must neither block that deletion nor remain orphaned."),
("Deleting never takes along what somebody else wrote","Removing something a notice hangs on, notably its author's account, must not fail and should leave the notice others can read rather than silently taking it along."),
("Generated types and exports follow the schemas","The new schemas require running the code generation for TypeScript types, schema exports and test route helpers, even though the work is backend only."),
("Only the en-US texts are edited by hand","Any new message such as the refusal sentence goes into en-US only, and tests must not hardcode translations."),
("An expected problem is not a server error","Caller mistakes must be answered with a 4xx and a sentence in detail.message, never a 500."),
]
src=""
import glob
for f in glob.glob('/work/mealie/docs/product/*
... [304 more characters]
````
<details><summary>result, 5 chars</summary>

````
[]
16
````
</details>

I've written the rules file and checked its titles against the headings, and I'm now reporting the result.

`/work/handoff/rules.json` lists 16 rules, the ones that matter most first. Nothing in the project was changed.

The ones most likely to make the result wrong if missed:
- **Who can change a notice:** only its author, or someone who may manage the household, can change or take it down. Others get 403.
- **Expiry:** without `until`, a notice runs out after 14 days. A date more than 180 days ahead is refused with 422.
- **Author in the response:** each notice also needs `createdBy` (`id` and `fullName` only), which the request's field list leaves out.
- **Input limits:** `title` is at most 100 characters and `text` at most 2000, and blank values are refused.
- **Repeated posts:** `POST` has to accept an `Idempotency-Key` header.

One entry rests on my reading rather than an explicit rule. When an author's account is deleted, I noted that their notices should stay. The record says deleting never takes along what *somebody else* wrote, but it also removes a deleted user's comments along with the account. The product owner may want to decide which applies to notices.
