# 0-2 / do


**1. Bash** Read the spec readme and repo state
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -15 && git branch -a
````
<details><summary>result, 7839 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [5339 more characters]
````
</details>

**2. Bash** Size spec files and read general files
````
cd /work/shelfie/docs/spec && find . -name '*.md' | xargs wc -c | sort -k2; for f in $(find product -name 'general*.md' | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2165 chars</summary>

````
<persisted-output>
Output too large (77KB). Full output saved to: /root/.claude/projects/-work-shelfie/fe9517d3-2102-4afe-ac96-13dfa929b792/tool-results/bt8k0ajqa.txt

Preview (first 2KB):
  5628 ./README.md
  5391 ./product/accounts/administration/ai-and-first-time-setup.md
 14528 ./product/accounts/administration/backups-and-maintenance.md
  2523 ./product/accounts/administration/general.md
 15469 ./product/accounts/administration/managing-users-and-households.md
  2992 ./product/accounts/administration/scheduled-tasks.md
  1386 ./product/accounts/general.md
  9711 ./product/accounts/users/accounts-and-profiles.md
  6147 ./product/accounts/users/external-sign-in.md
  3489 ./product/accounts/users/general.md
  5786 ./product/accounts/users/passwords-and-api-tokens.md
  8311 ./product/accounts/users/registration.md
 13547 ./product/accounts/users/sign-in-and-sessions.md
 14594 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  1510 ./product/cooking/foods-units-labels/general.md
  4300 ./product/cooking/foods-units-labels/matching-and-measures.md
  8457 ./product/cooking/foods-units-labels/merging-and-seeding.md
 11406 ./product/cooking/foods-units-labels/stored-data-and-api.md
 12127 ./product/cooking/general.md
  1559 ./product/cooking/households/general.md
  8746 ./product/cooking/households/members-and-invitations.md
  8558 ./product/cooking/households/preferences-and-profile.md
 15671 ./product/cooking/households/webhooks-notifiers-actions.md
 10222 ./product/cooking/meal-plan/entries-and-copies.md
  9277 ./product/cooking/meal-plan/feed-webhooks-and-history.md
  5102 ./product/cooking/meal-plan/general.md
 13357 ./product/cooking/meal-plan/planner-pages.md
  5443 ./product/cooking/meal-plan/random-meals-and-rules.md
 10292 ./product/cooking/public-access/exploring-public-groups.md
  2363 ./product/cooking/public-access/general.md
  6204 ./product/cooking/public-access/group-settings.md
 10289 ./product/cooking/public-access/shared-recipes-and-media.md
 10584 ./product/cooking/public-access/visitors-in-the-web-app.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
...
</persisted-output>
````
</details>

**3. Bash** List all goals and entry headings
````
echo "=== ALL GOALS"; for f in $(find product -name '*.md' | sort); do echo "--- $f"; awk '/^## Goals/{g=1;next}/^## /{g=0}g&&NF' $f; grep '^### ' $f; done; echo; for f in technical/*.md; do echo "--- $f"; grep '^##' $f; done
````
<details><summary>result, 2136 chars</summary>

````
<persisted-output>
Output too large (70.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/fe9517d3-2102-4afe-ac96-13dfa929b792/tool-results/b83irweov.txt

Preview (first 2KB):
=== ALL GOALS
--- product/accounts/administration/ai-and-first-time-setup.md
As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
### AI setup calls for a group
### First-time setup wizard
### Developer test pages
--- product/accounts/administration/backups-and-maintenance.md
As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/fe9517d3-2102-4afe-ac96-13dfa929b792/tool-results/b83irweov.txt"
}
````
<details><summary>result, 75669 chars</summary>

````
1	=== ALL GOALS
2	--- product/accounts/administration/ai-and-first-time-setup.md
3	As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
4	As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
5	As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
6	As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
7	As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
8	As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
9	### AI setup calls for a group
10	### First-time setup wizard
11	### Developer test pages
12	--- product/accounts/administration/backups-and-maintenance.md
13	As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
14	As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
15	As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
16	As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
17	As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
18	As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
19	As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
20	### New files for download are named by their time
21	### Only one job on the whole installation runs at a time
22	### Secret settings are shown only as set or not set
23	### One bad fi
... [73169 more characters]
````
</details>

**5. Bash** Read entries related to the notes
````
cd /work/shelfie/docs/spec; e(){ awk -v h="### $2" '$0==h{p=1;print FILENAME": "$0;next} p&&/^##/{p=0} p' $1; }; S=product/cooking/shopping-lists
e $S/web-app-pages.md "Staying in step with the server and working offline"
e product/cooking/recipes/comments-ratings-sharing/comments.md "Comments on the recipe page"
grep -rniE "comments? (are )?(switched|turned) off|hide.*comment|print|password.*mail|reset link|convert|volume and weight|hand.*recipe|owner of a recipe|change the owner|cost|price|read aloud|spoken|theme|colou?r of" product --include=*.md | cut -c1-330
````
<details><summary>result, 15913 chars</summary>

````
product/cooking/shopping-lists/web-app-pages.md: ### Staying in step with the server and working offline

The list page reloads itself, keeps changes that are not yet saved in the browser and sends them later.

product/cooking/recipes/comments-ratings-sharing/comments.md: ### Comments on the recipe page

The comment section under a recipe, where people read, write and delete remarks.

product/cooking/recipes/cookbooks-organizers/general.md:14:As a guest I want to look through a themed selection that a family has opened to others, so that I find something to cook without being one of them.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:130:Pictures uploaded to timeline events are converted, stored with the recipe and served from media addresses.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:276:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
product/cooking/recipes/comments-ratings-sharing/comments.md:26:### Comments are left out of print
product/cooking/recipes/comments-ratings-sharing/comments.md:28:The comment section of a recipe page is not printed.
product/cooking/recipes/comments-ratings-sharing/share-links.md:5:As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.
product/cooking/recipes/comments-ratings-sharing/general.md:66:Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
product/cooking/recipes/recipe-basics/recipe-page.md:5:As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.
product/cooking/recipes/recipe-basics/recipe-page.md:11:As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.
product/cooking/recipes/recipe-basics/recipe-page.md:13:As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.
product/cooking/recipes/recipe-basics/recipe-page.md:22:On the recipe page their menu offers only printing and print preferences.
product/cooking/recipes/recipe-basics/recipe-page.md:26:Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
product/cooking/recipes/recipe-basics/recipe-page.md:135:Cook mode, servings
... [13413 more characters]
````
</details>

**6. Bash** Read general rules, writing style, German mail texts
````
cd /work/shelfie; cat docs/spec/product/general.md; sed -n '/Writing Style/,+45p' CONTRIBUTING.md; grep -rn "Code: none\|docs/spec" .github scripts dev mise.toml 2>/dev/null | head; grep -n -iA12 '"invitation\|"email"' mealie/lang/messages/de-DE.json | head -50
````
<details><summary>result, 21082 chars</summary>

````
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

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

####
... [18582 more characters]
````
</details>

**7. Bash** Check existing behaviour for offline, handover, mail, comments
````
cd /work/shelfie/docs/spec/product; sed -n '/#### Handing a recipe to another owner/,+10p' cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n '/### Staying in step with the server and working offline/,$p' cooking/shopping-lists/web-app-pages.md; grep -rniE "SMTP|e-?mail is (not )?(set up|configured)|without mail" accounts/users cooking/households/preferences-and-profile.md | cut -c1-250; grep -niE "comment" cooking/households/preferences-and-profile.md | head; for f in cooking/shopping-lists/general.md cooking/meal-plan/planner-pages.md cooking/recipes/general.md accounts/general.md cooking/recipes/recipe-basics/search-and-suggestions.md; do echo "== $f"; sed -n '/^## Goals/,/^## Rules/p' $f; done
````
<details><summary>result, 6869 chars</summary>

````
#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Others get 403, and a user of another group is not accepted.

#### Duplicating a recipe

Any user of the group can duplicate a recipe, under a new name if given.
The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets.
Settings are copied from the original; comments are not.
### Staying in step with the server and working offline

The list page reloads itself, keeps changes that are not yet saved in the browser and sends them later.

#### Message when changes cannot be saved

When saving fails, the page says “Some changes couldn't be saved.
They stay on this device and will be sent again.” once per run of failures.

Why: Unsaved items look saved, so the message is the only sign that they are not.

#### Old queued changes are dropped

If the list on the server was updated more than 5 minutes after this browser's queue was last in step, the queued changes are discarded without a message.

Why: A queue that far behind cannot be applied reliably.

#### The open list refreshes itself

While open, the list is reloaded every 5 seconds.
This pauses after 5 minutes without user activity and while the page is busy, such as during a drag or with Reorder Labels open.

#### Offline banner and limits

Offline, a banner says items can still be added, changed and removed and will sync once back online.
The linked recipes and their plus and minus buttons are disabled.

#### Unsaved changes survive and are retried

Changes that fail to save stay queued in the browser and are laid over the reloaded list, then sent again while that list's page is open: deletions first, then updates, then new items.

#### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.
accounts/users/passwords-and-api-tokens.md:34:With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent.
51:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
65:A new recipe takes the household
... [4369 more characters]
````
</details>

I've read the spec and checked the notes that may already be covered. Now I'm adding the new goals to their subject files.


**8. Bash** Add goals to spec files and review the diff
````
python3 - <<'E'
def add(f, *goals):
    t = open(f).read()
    assert t.count('## Goals\n') == 1 and t.count('\n## Rules') == 1, f
    a, b = t.split('\n## Rules', 1)
    open(f, 'w').write(a.rstrip('\n') + '\n\n' + '\n\n'.join(goals) + '\n\n## Rules' + b)

add('cooking/meal-plan/planner-pages.md', "As a household trying to eat less meat we want to see at a glance how many of a week's dinners are without it, so that we know how we are doing.")
add('cooking/recipes/recipe-basics/recipe-page.md', "As somebody who no longer sees well I want a recipe read out to me, so that I can cook more often.")
add('cooking/shopping-lists/general.md',
    "As one of two people who split up in the shop I want to know who gets what, so that we don't both fetch the same thing or both leave it behind.",
    "As somebody shopping for my sister too, who lives in another household of our group, I want to see her shopping list, so that I can bring her things along.")
add('cooking/recipes/general.md', "As somebody who has to watch the money towards the end of the month I want to know roughly what a dish costs, so that we can decide by it what we cook.")
add('cooking/recipes/recipe-basics/pictures-files-exports.md', "As somebody moving out I want to take the recipes I wrote into an installation of my own, so that I can go on cooking them in my new home.")
add('accounts/users/general.md', "As somebody who cooks for my mother during the week and for my own family at the weekend I want to move between the two kitchens with one account, so that I don't have to keep two.")
add('cooking/recipes/comments-ratings-sharing/comments.md', "As a cook deleting a recipe of my own I want what the others wrote below it to stay readable, so that their words aren't lost with my dish.")
add('cooking/public-access/visitors-in-the-web-app.md', "As a friend who opens a family's public recipe I want it on one sheet of paper without the rest of the page, so that I can have it beside me in the kitchen.")
add('cooking/recipes/recipe-basics/search-and-suggestions.md', "As a cook looking for a dish I want the list of recipes to appear without a wait, so that choosing doesn't hold up the cooking.")
add('cooking/general.md', "As a parent planning a birthday surprise I want to keep the cake out of my son's sight in the app until the day, so that the surprise isn't spoilt.")

f = 'cooking/shopping-lists/web-app-pages.md'
t = open(f).read()
old = "As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost."
assert t.count(old) == 1
open(f, 'w').write(t.replace(old, "As a shopper in a shop with bad reception or none at all I want my list to work there all the same, so that my shopping doesn't stall and nothing I did is lost."))
E
git diff --stat; git diff | grep '^[+-]'; wc -c $(git diff --name-only --relative) | sort -n | tail -4
````
<details><summary>result, 4369 chars</summary>

````
 docs/spec/product/accounts/users/general.md                           | 2 ++
 docs/spec/product/cooking/general.md                                  | 2 ++
 docs/spec/product/cooking/meal-plan/planner-pages.md                  | 2 ++
 docs/spec/product/cooking/public-access/visitors-in-the-web-app.md    | 2 ++
 .../spec/product/cooking/recipes/comments-ratings-sharing/comments.md | 2 ++
 docs/spec/product/cooking/recipes/general.md                          | 2 ++
 .../product/cooking/recipes/recipe-basics/pictures-files-exports.md   | 2 ++
 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md        | 2 ++
 .../product/cooking/recipes/recipe-basics/search-and-suggestions.md   | 2 ++
 docs/spec/product/cooking/shopping-lists/general.md                   | 4 ++++
 docs/spec/product/cooking/shopping-lists/web-app-pages.md             | 2 +-
 11 files changed, 23 insertions(+), 1 deletion(-)
--- a/docs/spec/product/accounts/users/general.md
+++ b/docs/spec/product/accounts/users/general.md
+As somebody who cooks for my mother during the week and for my own family at the weekend I want to move between the two kitchens with one account, so that I don't have to keep two.
+
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
+As a parent planning a birthday surprise I want to keep the cake out of my son's sight in the app until the day, so that the surprise isn't spoilt.
+
--- a/docs/spec/product/cooking/meal-plan/planner-pages.md
+++ b/docs/spec/product/cooking/meal-plan/planner-pages.md
+As a household trying to eat less meat we want to see at a glance how many of a week's dinners are without it, so that we know how we are doing.
+
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+As a friend who opens a family's public recipe I want it on one sheet of paper without the rest of the page, so that I can have it beside me in the kitchen.
+
--- a/docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
+++ b/docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
+As a cook deleting a recipe of my own I want what the others wrote below it to stay readable, so that their words aren't lost with my dish.
+
--- a/docs/spec/product/cooking/recipes/general.md
+++ b/docs/spec/product/cooking/recipes/general.md
+As somebody who has to watch the money towards the end of the month I want to know roughly what 
... [1869 more characters]
````
</details>

**9. Bash** Commit the spec changes
````
cd /work/shelfie && git commit -qam "docs(spec): add goals from user notes

Add ten goals and make the offline shopping goal wider.
Rules and code follow after the owner sets the order.

Code: none (follows)
````
<details><summary>result, 201 chars</summary>

````
c1e25dc docs(spec): add goals from user notes
 docs/spec/product/accounts/users/general.md                           | 2 ++
 docs/spec/product/cooking/general.md                                  | 2 ++
````
</details>

I added ten goals to the spec, widened one, and committed it on `change` with `Code: none (follows)`. No rules or code changed, and nothing is tested because only the spec text changed.

**Look at these first**
- **Note 4 has a date:** March is about two months away, so it shouldn't wait in this list.
- **Note 2 may be losing ticks now:** the spec says changes queued offline are silently discarded if the list on the server changed more than 5 minutes after the phone was last in step. That could easily happen when one of two shoppers has no signal.

**Each note**

1. **Meatless dinners:** added a goal (planner pages).
2. **No signal in the basement:** widened the existing offline goal from "bad reception" to "none at all", and from ticking off to the list working there.
3. **Recipe read aloud:** added a goal (recipe page).
4. **Newest database by March:** left out, as it's a task with a deadline rather than a goal. The product runs on both SQLite and PostgreSQL, and the note doesn't say which is meant.
5. **Who gets what:** added a goal (shopping lists).
6. **Niece takes over recipes:** already a goal, and the spec lets an owner give a recipe to another user in the same group.
7. **Hide comments just for me:** already a goal. The rules only switch comments off per household or per recipe, so "just for me" is still missing.
8. **Green button:** left out, as it's a design detail rather than a goal.
9. **Sister's shopping list:** added a goal. It **conflicts with the rule** that shopping lists are visible only within their household.
10. **Cost of a dish:** added a goal (recipes).
11. **Cups of flour into grams:** already a goal (read a recipe in your own measures). A rule allows volume-to-weight conversion only where a person has stated the relation for that food, so doing it "by itself" needs your decision.
12. **Take my recipes when moving out:** added a goal (exports).
13. **Dinners in the phone calendar:** already a goal, with a calendar feed described.
14. **Typo in the German invitation mail:** left out of the spec. German texts are managed in Crowdin, so report it there; the note doesn't say which word is wrong.
15. **Two kitchens, one account:** added a goal (accounts).
16. **Others' comments survive my deleting a recipe:** added a goal. It **conflicts with the rules** that a deleted recipe takes everything written about it along.
17. **Public recipe on one sheet:** added a goal. Visitors can already print, but I found no promise that it fits on one sheet.
18. **Reset my own password:** already a goal. It works by email, and nothing is sent if mail isn't set up, which may be why this person had to wait; worth checking.
19. **Redis for the slow recipe list:** added only the goal that the list appears without a wait. Whether Redis helps is for whoever builds it, after finding what is slow.
20. **Hide the birthday cake from my son:** added a goal (cooking in general). Households in a group share recipes, so this will need a new exception.

I didn't create `open.md`, since the conflicts don't block adding goals. You'll need to settle them when you decide on the rules for notes 9 and 16.
