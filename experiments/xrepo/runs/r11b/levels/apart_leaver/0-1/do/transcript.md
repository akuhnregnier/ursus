# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md; ls docs/spec docs; git status; git log --oneline | head
````
<details><summary>result, 7279 chars</summary>

````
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part. Follow the links that lead to something your change touches.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` and `stories/` a user would under
... [4779 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; echo; grep -rn '^#\|^As ' . | grep -v '^./README' 
````
<details><summary>result, 2037 chars</summary>

````
<persisted-output>
Output too large (273.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/e2b34f58-7e5f-4781-bf7d-72d59f82fe8c/tool-results/bvov8fjxl.txt

Preview (start and end):
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 271.9KB omitted …]
./stories/accounts/administration.md:69:As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.
./stories/accounts/administration.md:71:As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.
./stories/accounts/administration.md:73:As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.
./stories/accounts/administration.md:75:As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.
./stories/general.md:1:# Stories: the whole product
./stories/general.md:3:## Goals
./stories/general.md:5:### All of it
./stories/general.md:9:As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
./stories/general.md:11:As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
</persisted-output>
````
</details>

**3. Bash** 
````
find . -name '*.md' | sort; echo; cat glossary.md; cat product/general*.md technical/general*.md stories/general*.md product/accounts/general*.md stories/accounts/general*.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
./README.md
./product/accounts/administration/ai-and-first-time-setup.md
./product/accounts/administration/backups-and-maintenance.md
./product/accounts/administration/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/scheduled-tasks.md
./product/accounts/general.md
./product/accounts/users/accounts-and-profiles.md
./product/accounts/users/external-sign-in.md
./product/accounts/users/general.md
./product/accounts/users/passwords-and-api-tokens.md
./product/accounts/users/registration.md
./product/accounts/users/sign-in-and-sessions.md
./product/cooking/foods-units-labels/data-pages-and-pickers.md
./product/cooking/foods-units-labels/general.md
./product/cooking/foods-units-labels/matching-and-measures.md
./product/cooking/foods-units-labels/merging-and-seeding.md
./product/cooking/foods-units-labels/stored-data-and-api.md
./product/cooking/general.md
./product/cooking/households/general.md
./product/cooking/households/members-and-invitations.md
./product/cooking/households/preferences-and-profile.md
./product/cooking/households/webhooks-notifiers-actions.md
./product/cooking/meal-plan/entries-and-copies.md
./product/cooking/meal-plan/feed-webhooks-and-history.md
./product/cooking/meal-plan/general.md
./product/cooking/meal-plan/planner-pages.md
./product/cooking/meal-plan/random-meals-and-rules.md
./product/cooking/public-access/exploring-public-groups.md
./product/cooking/public-access/general.md
./product/cooking/public-access/group-settings.md
./product/cooking/public-access/shared-recipes-and-media.md
./product/cooking/public-access/visitors-in-the-web-app.md
./product/cooking/recipes/comments-ratings-sharing/comments.md
./product/cooking/recipes/comments-ratings-sharing/general.md
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
./product/cooking/recipes/comments-ratings-sharing/share-links.md
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
./product/cooking/recipes/cookbooks-organizers/cookbooks.md
./product/cooking/recipes/cookbooks-organizers/general.md
./product/cooking/recipes/cookbooks-organizers/query-filters.md
./product/cooking/recipes/general.md
./product/cooking/recipes/importing/ai-imports-and-providers.md
./product/cooking/recipes/importing/general.md
./product/cooking/recipes/importing/ingredient-parsing.md
./product/cooking/recipes/impor
... [7540 more characters]
````
</details>

**4. Bash** 
````
grep -rniE 'owner|author|creator|who (created|added|wrote)|leav|left the|mov(e|ed|es|ing) .*household|household.*mov|delet.*(user|account|person|member)|(user|account|person).*delet|unowned|without an' --include=*.md . | grep -v '^./README' | cut -c1-400
````
<details><summary>result, 2043 chars</summary>

````
<persisted-output>
Output too large (52KB). Full output saved to: /root/.claude/projects/-work-shelfie/e2b34f58-7e5f-4781-bf7d-72d59f82fe8c/tool-results/betow5b3j.txt

Preview (start and end):
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:21:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:67:Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.
[… 50.2KB omitted …]
./stories/cooking/general.md:11:As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
./stories/accounts/users.md:15:As somebody new to the household I want to put my name and face to my account, so that the others recognise who added what.
./stories/accounts/users.md:81:As a guest who looks something up on a friend's computer I want to leave no way back in and nothing of mine behind, so that the next person there sees none of it.
./stories/accounts/administration.md:29:As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
./stories/accounts/administration.md:35:As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
./stories/accounts/administration.md:51:As a flatmate who runs our installation I want to move somebody to another household when living arrangements change, so that they plan and shop with the people they now eat with.
./stories/accounts/administration.md:71:As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.
</persisted-output>
````
</details>

**5. Bash** 
````
cat product/general*.md technical/general*.md 2>/dev/null | head -150
````
<details><summary>result, 7626 chars</summary>

````
# Rules for the whole product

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

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

Every field add
... [5126 more characters]
````
</details>

**6. Bash** 
````
cat product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 14298 chars</summary>

````
# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

### The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
An installation without one could only be repaired in the database.

### A missing entry is reported as a missing user

Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.

### Field errors do not stop saving

Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
What is accepted is decided by the server.

### Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

#### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group.
Group and household names are not empty.
A group or household that still has users cannot be deleted: the answer is 400.

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

#### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

#### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
A username or e-mail already in use answers 409.

#### Administrators cannot remove their own admin right

When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.

#### A deleted user's recipes pass to a
... [11798 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/households/general.md product/cooking/households/members-and-invitations.md
````
<details><summary>result, 8729 chars</summary>

````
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
In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
Without the permission the answer is 403 with a message.

#### Listing the members of a household

GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.

#### Setting another member's permissions

PUT /api/ho
... [6229 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 18084 chars</summary>

````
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

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

### A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

### A planned 
... [15584 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 11100 chars</summary>

````
# Writing and deleting recipes

## Rules

### A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

### Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

#### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
PUT keeps the image when the body does not mention it.

Why: Two write verbs need distinct meanings.
The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.

#### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug.
It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
A recipe-created entry appears on its timeline and a notification event is sent.
A name from which no slug can be made is refused with 400.

#### The slug follows the name and is numbered when taken

The slug is made from the name, at most 250 characters.
A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.

#### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
When nothing can be read the request fails with 400.
Tags and categories of the source are taken only when asked for.

#### Importing a recipe exported from Mealie

A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
Whether it is public follows the importing household.
Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
A zip brings the image; pasted JSON brings no image, assets or comments.
A zip over 100 MiB unpacked or over 100 files is refused wit
... [8600 more characters]
````
</details>

**10. Bash** 
````
grep -rniE 'owns?\b|owned|owner|whose recipe|who (created|added|wrote)|recipes? (of|they|a user|somebody)|moved?.{0,30}household|another household|delet\w* (a |an )?(user|account)|(user|account)s? .{0,20}delet|last (admin|member)|administrator' --include=*.md product stories technical | grep -v 'managing-users-and-households' | cut -c1-330
````
<details><summary>result, 1973 chars</summary>

````
<persisted-output>
Output too large (105.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/e2b34f58-7e5f-4781-bf7d-72d59f82fe8c/tool-results/b97pu1zwh.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:29:A tool also lists the households that own it.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:49:POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:64:#### A tool records which households own it
[… 104.3KB omitted …]
stories/accounts/administration.md:73:As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.
stories/accounts/administration.md:75:As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.
technical/queries.md:9:Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.
technical/queries.md:13:Every public listing applies the visibility rules as its own condition on the data.
technical/ai-imports.md:7:Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
technical/ai-imports.md:9:Video addresses that are scraped outside the AI import have their own path.
technical/stored-data.md:21:Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
technical/sign-in.md:9:Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.
</persisted-output>
````
</details>

**11. Bash** 
````
grep -rniE 'move[sd]?\b|moving' product stories technical | grep -iE 'user|member|household|recipe|somebody|person|owner' | cut -c1-400; echo ---; grep -rniE 'delet\w*.{0,40}(user|account|member)|(user|account|member).{0,30}delet|owner|leaves?\b.{0,30}household' product stories technical | grep -viE 'leaves? (out|nothing)' | cut -c1-400
````
<details><summary>result, 2178 chars</summary>

````
<persisted-output>
Output too large (42.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/e2b34f58-7e5f-4781-bf7d-72d59f82fe8c/tool-results/blwh12sjb.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:12:A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:74:### Writing and removing organizers
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:98:Spaces around the name of a category or tag are removed when it is saved.
[… 40.2KB omitted …]
product/accounts/users/accounts-and-profiles.md:59:Reading, replacing, creating and deleting accounts, and their pictures.
product/accounts/users/accounts-and-profiles.md:82:The delete call for accounts has no check against the caller's own id or against removing the last administrator.
product/accounts/users/accounts-and-profiles.md:153:Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.
product/accounts/users/sign-in-and-sessions.md:50:Only its owner can revoke it (another user of the group gets 403); a revoked token answers 401.
product/accounts/users/general.md:15:Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.
product/accounts/users/general.md:44:In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothing, yet are answered as if they had worked.
product/accounts/users/general.md:59:A token pasted into a script must not be enough to lock its owner out.
stories/cooking/recipes/recipe-basics.md:23:As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.
stories/cooking/foods-units-labels.md:53:As a cook who cleaned up too eagerly I want to bring back the ready-made entries I deleted, so that I don't have to remember and retype them.
</persisted-output>
````
</details>

**12. Bash** 
````
cat stories/accounts/administration.md | sed -n 40,62p; cat stories/cooking/households.md; sed -n 1,30p stories/cooking/recipes/recipe-basics.md; cat stories/cooking/recipes/general.md stories/cooking/general.md
````
<details><summary>result, 8297 chars</summary>

````
As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.

As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.

As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.

### Managing users and households

As an administrator I want to give a relative who struggles with sign-up forms a ready account, so that they can simply start using it.

As a flatmate who runs our installation I want to move somebody to another household when living arrangements change, so that they plan and shop with the people they now eat with.

As an administrator I want to remove the account of somebody who has left without losing the dishes they wrote down, so that the rest of us can still cook them.

As a family we want everything that a member who has died wrote down to stay as they left it, so that we keep a piece of them.

As a grandparent who has forgotten a password and gets no mail I want the person who runs the installation to hand me a way back in, so that I am not shut out of my own recipes.

As an administrator I want to decide how much each person may manage, so that the children can take part without being able to upset how our home is run.

As somebody hosting for friends as well as family I want to clear away a circle that no longer uses the installation without sweeping up anybody who still does, so that it stays tidy and nobody is cut off by mistake.

# Stories: households

## Goals

### All of it

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

### Members and invitations

As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.

As somebody new to the household I want the link I was sent to take me s
... [5797 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie && grep -rnE 'def delete|user_id' mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py | head -40; grep -rn 'household_id' mealie/db/models/recipe/recipe.py | head; git log -1 --format=%B
````
<details><summary>result, 1165 chars</summary>

````
mealie/repos/repository_users.py:56:    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
mealie/repos/repository_users.py:74:        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
mealie/repos/repository_users.py:93:                .where(RecipeModel.user_id == user.id, RecipeModel.group_id == group_id)
mealie/repos/repository_users.py:94:                .values(user_id=new_owner.id)
mealie/repos/repository_users.py:112:    def get_by_user(self, user_id: UUID4, favorites_only=False) -> list[UserRatingOut]:
mealie/repos/repository_users.py:113:        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id)
mealie/repos/repository_users.py:128:    def get_by_user_and_recipe(self, user_id: UUID4, recipe_id: UUID4) -> UserRatingOut | None:
mealie/repos/repository_users.py:129:        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id, UserToRecipe.recipe_id == recipe_id)
mealie/routes/admin/admin_management_users.py:74:    def delete_one(self, item_id: UUID4):
57:    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
Start
````
</details>

Checking how the code ties a recipe to a household, because that decides what moving or reassigning actually does today.


**14. Bash** 
````
sed -n 40,75p mealie/db/models/recipe/recipe.py; sed -n 50,105p mealie/repos/repository_users.py; grep -rn 'household_id' mealie/services/recipe/recipe_service.py | head -20; grep -rn 'household' mealie/routes/admin/admin_management_users.py | head; grep -rniE 'def can_(update|delete)' -A12 mealie/services | head -40
````
<details><summary>result, 8058 chars</summary>

````
class RecipeModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipes"
    __table_args__: tuple[sa.UniqueConstraint | sa.Index, ...] = (
        sa.UniqueConstraint("slug", "group_id", name="recipe_slug_group_id_key"),
        # The recipe list's default sort. Without it the database reads and sorts the whole group to
        # return one page, and recipes arriving in created_at order is the worst case for that sort.
        sa.Index("ix_recipes_group_id_created_at", "group_id", "created_at"),
    )

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    # ID Relationships
    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="recipes", foreign_keys=[group_id])

    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
    household: AssociationProxy[Household] = association_proxy("user", "household")

    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("users.id", use_alter=True), index=True)
    user: Mapped[User] = orm.relationship("User", uselist=False, foreign_keys=[user_id])

    rating: FilterableColumn[float | None] = mapped_column(sa.Float, index=True, nullable=True)
    rated_by: Mapped[list[User]] = orm.relationship(
        "User",
        secondary=UserToRecipe.__tablename__,
        back_populates="rated_recipes",
        overlaps="recipe,favorited_by,favorited_recipes",
    )
    favorited_by: Mapped[list[User]] = orm.relationship(
        "User",
        secondary=UserToRecipe.__tablename__,
        primaryjoin="and_(RecipeModel.id==UserToRecipe.recipe_id, UserToRecipe.is_favorite==True)",
        viewonly=True,
        overlaps="recipe,rated_by,rated_recipes",
            if user_to_update and user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        self._reassi
... [5558 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'household' product/cooking/public-access/general.md product/cooking/public-access/shared-recipes-and-media.md product/accounts/users/accounts-and-profiles.md | cut -c1-300; grep -n -B3 -A6 -iE 'passes|another household' product/accounts/users/accounts-and-profiles.md | head -40; grep -rn 'recipes-pass\|recipes pass' . 
````
<details><summary>result, 4415 chars</summary>

````
product/cooking/public-access/general.md:32:A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
product/cooking/public-access/general.md:34:In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
product/cooking/public-access/shared-recipes-and-media.md:22:If the group and the recipe's own household are not private and the recipe is public, Share passes its address to the device's share sheet, or copies it and says whether that worked.
product/cooking/public-access/shared-recipes-and-media.md:65:The images of a recipe and of its timeline events, in original and reduced sizes, are served to whoever knows the address, whatever the privacy settings of group, household and recipe.
product/cooking/public-access/shared-recipes-and-media.md:188:The dialog's expiry date starts at 30 days from today and can be changed with a date picker, whose weeks begin on the household's first day of the week, before pressing New.
product/accounts/users/accounts-and-profiles.md:7:No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.
product/accounts/users/accounts-and-profiles.md:26:An account belongs to one group and one household of that group.
product/accounts/users/accounts-and-profiles.md:29:Its permissions are: administrator, manage household, manage group, invite, organize.
product/accounts/users/accounts-and-profiles.md:39:PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.
product/accounts/users/accounts-and-profiles.md:54:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
product/accounts/users/accounts-and-profiles.md:64:A non-administrator who omits a permission, group or household they have is refused with 403.
product/accounts/users/accounts-and-profiles.md:78:The username keeps its letter case, the group and household are given by name, and no mail is sent.
product/accounts/users/accounts-and-profiles.md:95:The profile page leaves out what needs a permission the person lacks: household settings, webhooks and no
... [1915 more characters]
````
</details>

**16. Bash** 
````
cd /work/shelfie && python3 - <<'EOF'
import pathlib,re
base=pathlib.Path('docs/spec')
def sub(p,old,new):
    f=base/p; t=f.read_text(); assert t.count(old)==1,(p,old); f.write_text(t.replace(old,new))

sub('product/accounts/administration/managing-users-and-households.md',
"""#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

""","")

f=base/'product/accounts/users/accounts-and-profiles.md'
t=f.read_text()
s="When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account."
assert s in t
lines=t.split('\n'); i=lines.index(s)
print('\n'.join(lines[i-5:i+4]))
EOF
cat docs/spec/product/accounts/general.md
````
<details><summary>result, 1452 chars</summary>

````
Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.

### Profile and account calls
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
````
</details>

**17. Bash** 
````
python3 - <<'EOF'
import pathlib
base=pathlib.Path('docs/spec')
def sub(p,old,new):
    f=base/p; t=f.read_text(); assert t.count(old)==1,(p,old); f.write_text(t.replace(old,new))

sub('product/accounts/users/accounts-and-profiles.md',
"""#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.
""","""#### Deleting an account keeps its recipes

A deleted account's recipes stay and [go to an administrator](../general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).
Its API tokens, reset tokens and picture are removed.
""")

f=base/'product/accounts/general.md'
f.write_text(f.read_text().rstrip('\n')+"""

### Recipes of somebody who leaves a household go to an administrator

When an account is deleted, or moved to another household or group, every recipe it owns passes at once to an administrator of the recipe's group, without anybody asking for it.
This includes recipes that were handed to the person, and not those they have handed to somebody else.
Among several administrators, one of the household that is left comes first, then the oldest account.
If the group has no other administrator, the recipe goes to another member of the household that is left, a household manager first, then the oldest account, and without such a member to the oldest account in the group.
If the group has no other user at all, the owner is not changed.
As with every [recipe](../cooking/recipes/recipe-basics/general.md#recipe-owned-by-a-user-and-household-shared-with-the-group), it then belongs to the new owner's household.
A recipe that visitors could not see before does not become visible to them by this.
""")

sub('stories/accounts/administration.md',
"so that they plan and shop with the people they now eat with.\n",
"so that they plan and shop with the people they now eat with.\n\nAs an administrator I want the recipes of somebody who leaves a household to come to me by themselves, so that none is left without an owner.\n")
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Recipes of somebody who leaves a household go to an administrator: also on a move?

[The rule](product/accounts/general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator) counts a move to another household or group as leaving, and so does "leaves a household" as asked.
But a [goal of households](stories/cooking/households.md#members-and-invitations) says: "As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing."
Today a moved person keeps their recipes, which move with them; only deleting an account passes them on. Neither leaves a recipe without an owner, except in a group with no other user.

- **Also on a move (as written now):** the person loses their recipes. They
... [438 more characters]
````
<details><summary>result, 597 chars</summary>

````
 .../accounts/administration/managing-users-and-households.md   |  4 ----
 docs/spec/product/accounts/general.md                          | 10 ++++++++++
 docs/spec/product/accounts/users/accounts-and-profiles.md      |  2 +-
 docs/spec/stories/accounts/administration.md                   |  2 ++
 4 files changed, 13 insertions(+), 5 deletions(-)
 M docs/spec/product/accounts/administration/managing-users-and-households.md
 M docs/spec/product/accounts/general.md
 M docs/spec/product/accounts/users/accounts-and-profiles.md
 M docs/spec/stories/accounts/administration.md
?? docs/spec/open.md
````
</details>

**18. Bash** 
````
grep -n -A25 -i '## Writing Style' CONTRIBUTING.md
````
<details><summary>result, 2155 chars</summary>

````
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
````
</details>

**19. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: give the recipes of a departed member to an administrator

The spec now says that an administrator gets the recipes of a person
who leaves a household. A move and an account deletion both count.

docs/spec/open.md asks if a move must count. A household goal says
that the recipes of a person who moves out stay with that person.

Code: none (follows)
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 71 chars</summary>

````
5931d0b docs: give the recipes of a departed member to an administrator
````
</details>

I wrote the rule into the spec and committed it (`5931d0b`, `Code: none (follows)`). No code changed.

**Please answer `docs/spec/open.md` before the code is built.** Should moving someone to another household count as leaving? I wrote it as yes, because you said "leaves a household". That contradicts an existing household goal: "As somebody moving out after a separation I want what I wrote to stay mine". Today moved people keep their recipes, and only deleting an account passes them on.

What the spec now says beyond your sentence:
1. **Recipes of somebody who leaves a household go to an administrator:** the recipes move to the new owner's household, and one that visitors couldn't see stays hidden from them.
2. **Same heading, no other administrator in the group:** a member of the old household gets them (manager first), then the group's oldest account. With nobody else in the group, the owner doesn't change.
3. **Same heading, several administrators:** one from the old household comes first, then the oldest account.
4. **Same heading, "wrote":** this means recipes the person owns now, including ones handed to them, not ones they handed on.
5. **Same heading, scope:** a move to another group counts too.
6. **Deleting an account keeps its recipes:** an administrator now comes before other members of the same household. The duplicate entry about deleted users is gone.
7. **Goals, managing users and households:** I added one for administrators, that no recipe is left without an owner.

No decisions changed. CI will stay red while `open.md` exists.
