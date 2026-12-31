# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && git branch -a && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7035 chars</summary>

````
On branch change
nothing to commit, working tree clean
12e6ae5 Start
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, fo
... [4535 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && ls -R . && wc -c $(find . -type f -name '*.md') && for f in $(find product technical -type f -name '*.md'); do echo "=== $f"; cat $f; done; cat glossary.md open.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
.:
README.md
product
technical

./product:
accounts
cooking
general.md

./product/accounts:
administration
general.md
users

./product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

./product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

./product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

./technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 ./product/cooking/recipes/comments-ratings-sharing/sha
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && ls; cat product/general.md product/cooking/general.md
````
<details><summary>result, 29060 chars</summary>

````
README.md
product
technical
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
A name that a person g
... [26560 more characters]
````
</details>

**4. Bash** 
````
cat product/cooking/households/general.md product/cooking/households/members-and-invitations.md product/accounts/general.md product/accounts/users/general.md
````
<details><summary>result, 15292 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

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

## Goals

As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.

As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.

As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.

As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.

As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.

As somebody movin
... [12792 more characters]
````
</details>

**5. Bash** 
````
grep -rniE "permission|may (manage|invite|organi[sz]e)|can ?(manage|invite|organi[sz]e)|manag(e|er|es) (the |their |a )?(household|group)|allowed to|lock(ed|s)?\b|advanced (feature|option)" product technical glossary.md 2>/dev/null | cut -c1-220
````
<details><summary>result, 2033 chars</summary>

````
<persisted-output>
Output too large (33.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/7e1f8c12-3a01-4c64-8c76-6ab9b1eb084b/tool-results/b4yxsx4f3.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:33:#### Managing organizers needs the organize permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group d
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:37:Cookbooks do not need this permission.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:212:#### Edit and delete are offered without checking permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:Each entry has a menu with Delete and Edit, and the page has a Create button, also for members without the permission to organize group data, whos
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:267:The Data Management pages and their sidebar entry are for users with the permission to organize group data; others who open one are sent to the st
product/cooking/recipes/cookbooks-organizers/query-filters.md:215:#### Parentheses are an advanced option
product/cooking/recipes/recipe-basics/recipe-page.md:48:The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household al
product/cooking/recipes/recipe-basics/recipe-page.md:90:#### Only the owner can switch the lock
product/cooking/recipes/recipe-basics/recipe-page.md:92:In the recipe settings the Locked switch is disabled for everyone but the owner.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:17:As somebody clearing out dishes we never liked, I want a removal to take only what I am allowed to remove, so that nobody else's recipes vanish by my mista
...
</persisted-output>
````
</details>

**6. Bash** 
````
cat /root/.claude/projects/-work-shelfie/7e1f8c12-3a01-4c64-8c76-6ab9b1eb084b/tool-results/b4yxsx4f3.txt | head -c 29000
````
<details><summary>result, 29000 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:33:#### Managing organizers needs the organize permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group d
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:37:Cookbooks do not need this permission.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:212:#### Edit and delete are offered without checking permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:Each entry has a menu with Delete and Edit, and the page has a Create button, also for members without the permission to organize group data, whos
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:267:The Data Management pages and their sidebar entry are for users with the permission to organize group data; others who open one are sent to the st
product/cooking/recipes/cookbooks-organizers/query-filters.md:215:#### Parentheses are an advanced option
product/cooking/recipes/recipe-basics/recipe-page.md:48:The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household al
product/cooking/recipes/recipe-basics/recipe-page.md:90:#### Only the owner can switch the lock
product/cooking/recipes/recipe-basics/recipe-page.md:92:In the recipe settings the Locked switch is disabled for everyone but the owner.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:17:As somebody clearing out dishes we never liked, I want a removal to take only what I am allowed to remove, so that nobody else's recipes vanish by my mista
product/cooking/recipes/recipe-basics/writing-and-deleting.md:106:Tags and categories are added to those present; new settings replace the old ones except for the lock, which each recipe keeps.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:187:A PUT without settings, and a PATCH or PUT with only some of them, sets each missing one to its default: public, nutrition, assets and landscape view on, 
product/cooking/recipes/recipe-basics/general.md:20:Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its
product/cooking/recipes/recipe-basics/general
... [26500 more characters]
````
</details>

**7. Bash** 
````
cat glossary.md open.md 2>/dev/null; grep -nE "^#{2,4} " product/cooking/recipes/general.md product/cooking/recipes/*/general.md product/cooking/meal-plan/general.md product/cooking/shopping-lists/general.md product/cooking/public-access/general.md product/cooking/foods-units-labels/general.md product/accounts/administration/general.md
````
<details><summary>result, 12597 chars</summary>

````
product/cooking/recipes/general.md:3:## Goals
product/cooking/recipes/general.md:13:## Rules
product/cooking/recipes/general.md:15:### Where comments are switched off, nobody writes
product/cooking/recipes/general.md:21:### An import says that the recipe is already there
product/cooking/recipes/general.md:26:### What narrows recipes can be saved as a cookbook
product/cooking/recipes/general.md:31:### A recipe that is changed outside the editor shows it in its timeline
product/cooking/recipes/general.md:36:### A recipe made from another brings no links and no history
product/cooking/recipes/general.md:41:### Folders of another app become tags
product/cooking/recipes/general.md:46:### Remarks from the source become notes, not comments
product/cooking/recipes/general.md:51:### Section headings stay headings
product/cooking/recipes/general.md:56:### Organizers put on many recipes are added
product/cooking/recipes/general.md:61:### Imports keep the group's spelling
product/cooking/recipes/comments-ratings-sharing/general.md:5:## Goals
product/cooking/recipes/comments-ratings-sharing/general.md:19:## Rules
product/cooking/recipes/comments-ratings-sharing/general.md:21:### Comments and timeline events are changed only by their author or an admin
product/cooking/recipes/comments-ratings-sharing/general.md:26:### Only share links and media work without signing in
product/cooking/recipes/comments-ratings-sharing/general.md:31:### The author is taken from the sign-in
product/cooking/recipes/comments-ratings-sharing/general.md:36:### Comments, ratings and share links notify nobody
product/cooking/recipes/comments-ratings-sharing/general.md:41:### No length limit on texts
product/cooking/recipes/comments-ratings-sharing/general.md:45:### Paged lists of comments and events
product/cooking/recipes/comments-ratings-sharing/general.md:50:### Lists can be filtered and reordered
product/cooking/recipes/comments-ratings-sharing/general.md:55:### Admin rights end at the group
product/cooking/recipes/comments-ratings-sharing/general.md:60:### Another group's things look missing
product/cooking/recipes/comments-ratings-sharing/general.md:64:### Times are stored as UTC
product/cooking/recipes/comments-ratings-sharing/general.md:68:### Recipes are named by id when something is added
product/cooking/recipes/comments-ratings-sharing/general.md:73:### Personal and per-recipe lists are not paged
product/cooking/recipes/comments-ratings-sharing/general.md:77:### A changed text says tha
... [10097 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product && grep -rnE "\b([Aa]ny|[Ee]very|[Ee]ach|[Aa]ll) (other |signed-in )?(member|user|one)s?\b|\bAnyone\b|\banyone\b|\b[Ee]verybody\b|[Ww]hoever|no permission|without (any |a )?permission|[Aa]ny signed-in|[Ss]igned-in (user|person|member)s? (can|may)|\b[Mm]embers? (can|may)\b|who may|[Oo]nly the (owner|author)|owner or|admins? (can|may)" . | grep -v "^./general.md" | cut -c1-260
````
<details><summary>result, 23521 chars</summary>

````
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:11:As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:85:Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:196:The Cookbooks page and the category, tag and tool pages open only for a signed-in member of the group in the address; anyone else is sent to the start page.
./cooking/recipes/cookbooks-organizers/cookbooks.md:38:Every member of the group can list and open the cookbooks of all its households and see their recipes.
./cooking/recipes/cookbooks-organizers/cookbooks.md:72:Under /api/explore/groups/{group} anyone sees a cookbook only if the group is not private, its household is not private and the cookbook is public; otherwise it is 404 or not listed.
./cooking/recipes/cookbooks-organizers/cookbooks.md:169:The button is offered to every member.
./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:79:Any user may choose any of the three types.
./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:164:Any user of the group may do it, also for another household's recipe.
./cooking/recipes/comments-ratings-sharing/comments.md:7:As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.
./cooking/recipes/comments-ratings-sharing/comments.md:23:Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
./cooking/recipes/comments-ratings-sharing/share-links.md:29:Why: A recipe anyone can already open needs no expiring link.
./cooking/recipes/comments-ratings-sharing/share-links.md:39:Links that show one recipe to whoever holds them.
./cooking/recipes/comments-ratings-sharing/share-links.md:41:#### A share link opens its recipe to anyone, whatever the privacy settings
./cooking/recipes/comments-ratings-sharing/share-links.md:43:Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
./cooking/recipes/comments-ratings-sharing/share-links.md:56:Any user of the group makes a share link for a recipe of any of 
... [21021 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/shopping-lists/general.md product/cooking/recipes/recipe-basics/general.md; sed -n 1,95p product/cooking/meal-plan/general.md; sed -n 1,60p product/cooking/public-access/general.md; cat technical/code.md technical/database.md | head -80
````
<details><summary>result, 15464 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.

As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.

## Rules

### A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

### Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

### Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

### Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many
... [12964 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 20,180p accounts/users/accounts-and-profiles.md; sed -n 150,240p accounts/administration/managing-users-and-households.md; sed -n 25,50p accounts/users/registration.md
````
<details><summary>result, 13364 chars</summary>

````
As somebody who is hard of hearing I want to be told nothing by sound alone, so that I don't miss what the others notice.

## Rules

### Nobody raises their own rights

No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.

### The user routes act only on one's own account

Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
Administrators change other accounts through /api/admin/users.

### A new way to change one's address asks for the password

Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
People lost accounts through a tablet left signed in in the kitchen.

### An uploaded picture is upright and carries no metadata

Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
Portraits lay on their side, and phone photos told where the family lives.

### User account: who someone is and what they may do

An account belongs to one group and one household of that group.
Its username and its email address are unique in the installation.
It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie.
Its permissions are: administrator, manage household, manage group, invite, organize.
An administrator always has all of them.

### Profiles and account management

A user's own profile and picture, and what administrators do with all accounts.

#### Users read and edit their own profile

/api/users/self returns the signed-in user with the names of their API tokens.
PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.

#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

#### Administrators manage the accounts of all groups

Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their ow
... [10864 more characters]
````
</details>

I've read the rules on rights. The four roles touch recipes, the meal plan, shopping lists, members and sharing, so I'm now going through the entries in each that would become wrong.


**11. Bash** 
````
wc -c general.md; cat accounts/users/external-sign-in.md | grep -niE -B2 -A2 "permission|admin group|manage|invite|organi"; sed -n 36,175p cooking/households/preferences-and-profile.md; sed -n 35,48p cooking/households/webhooks-notifiers-actions.md; sed -n 105,116p cooking/households/webhooks-notifiers-actions.md
````
<details><summary>result, 9423 chars</summary>

````
16908 general.md
11-As a parent I want nobody to get into my account by merely claiming my address elsewhere, so that our plans stay with our family.
12-
13:As an administrator I want to decide in the one place where I manage people who may come in and who is in charge, so that I don't have to keep two lists in step.
14-
15-As a grandparent using the family's phone app I want to sign in there the same way as on the computer, so that I don't have to learn a second way.
--
17-## Rules
18-
19:### Accounts created by external sign-in start without household permissions
20-
21:An account created at a first LDAP, OIDC or reverse proxy sign-in lands in the default group and household without the invite, manage or organize permissions.
22:Only an LDAP admin filter or an OIDC admin group makes it an administrator, which brings all permissions.
23-
24-### What the provider overwrites cannot be edited
--
56-Name, email and the user claim (default email) are required, taken from the ID token or else from the userinfo endpoint.
57-The user claim is matched against username or email.
58:Where a user or admin group is configured, only members of one of them get in, and the admin group, if set, grants or removes administrator.
59-An unknown person gets an account in the default group and household unless OIDC_SIGNUP_ENABLED is off.
60-A refusal answers 401.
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

#### A household can lock its recipes against edits from other househo
... [6923 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && sed -n 19,35p recipes/comments-ratings-sharing/general.md; sed -n 80,90p recipes/comments-ratings-sharing/general.md; sed -n 19,75p recipes/comments-ratings-sharing/share-links.md; sed -n 150,175p recipes/comments-ratings-sharing/share-links.md; sed -n 70,110p recipes/comments-ratings-sharing/timeline-and-last-made.md; cat recipes/comments-ratings-sharing/comments.md | sed -n 14,60p; sed -n 80,100p recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 9136 chars</summary>

````
## Rules

### Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin.
Everybody else in the group may read it.

### Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user.
Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.

### The author is taken from the sign-in

A new comment or timeline event is stored under the signed-in user.
A user named in the request is ignored, also when an admin sends it.

Answers otherwise seem to reply to words that were never there.

### Personal and social controls are for members of the group

The app offers the heart, clickable stars, the timeline button, last made and the card menu with its share item only to a signed-in user looking at their own group.
Visitors and members of other groups don't get these controls.

### View choices are remembered in the browser

The timeline's order and event types, and the sort choice of recipe lists, are kept in the browser's local storage.
They come back on the next visit in that browser and are not stored with the account.
### Reading through a share link writes nothing on the recipe

Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
Link previews open links by themselves, so people were told about visits nobody made.

### Fully public recipes are shared by their normal address

Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
Otherwise it opens the share dialog.

Why: A recipe anyone can already open needs no expiring link.

### Sharing waits for what decides visibility

Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.

Why: A share link must not be chosen only because something had not loaded yet.

### Share links

Links that show one recipe to whoever holds them.

#### A share link opens its recipe to anyone, whatever the privacy settings

Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
The link opens that one recipe and nothing else, until it expires
... [6636 more characters]
````
</details>

**13. Bash** 
````
sed -n 20,45p meal-plan/feed-webhooks-and-history.md; sed -n 170,200p meal-plan/feed-webhooks-and-history.md; sed -n 90,100p meal-plan/random-meals-and-rules.md; grep -n "^#" meal-plan/entries-and-copies.md meal-plan/planner-pages.md | head -60; grep -niE "today|all lists|check" meal-plan/planner-pages.md | head; sed -n 38,60p public-access/group-settings.md; grep -niE "comment|timeline" recipes/recipe-basics/recipe-page.md recipes/recipe-basics/pictures-files-exports.md public-access/visitors-in-the-web-app.md | cut -c1-220
````
<details><summary>result, 11404 chars</summary>

````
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

A dialog in the planner's overflow menu turns the calendar link on and off and builds the address to subscribe to.

#### The link carries only what differs from the defaults

The address always names the app language and adds the other choices only when they differ from the defaults; blank templates count as default, and the browser's time zone is added only when a start time is set.
It updates as the choices change.

Why: The feed applies the same defaults itself, and blank templates fall back to them.

#### Turning the link on and off

While the link is off, members who can manage the household see Turn On; others are told to ask such a member.
When it is on, only managers see Turn Off and Reset; a hint says that both stop existing subscriptions.

#### Choosing what the calendar shows

Anyone who opens the dialog can choose meal types (all at first), whether notes are included (yes at first), a start time per chosen type, the length in minutes (60, shown once a time is set, 1 to 1440) and templates for event title and description.

#### Feed 
... [8904 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie/docs/spec/product && grep -rnE "[Pp]ermission|may manage|can manage|household manager|group manager|[Mm]anagers\b|with(out)? (the )?(manage|invite|organi[sz]e)\b|canManage|canInvite|canOrganize|organize data|for organizers|who may organi|(manage|invite|organi[sz]e) (flag|permission|switch)|[Ll]ock(s)? (switch|or unlock)" . | cut -c1-230 | grep -vE "^./cooking/households/members-and-invitations.md"
````
<details><summary>result, 15291 chars</summary>

````
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:33:#### Managing organizers needs the organize permission
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it 
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:37:Cookbooks do not need this permission.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:212:#### Edit and delete are offered without checking permission
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:Each entry has a menu with Delete and Edit, and the page has a Create button, also for members without the permission to organize group data, whose changes the se
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:265:#### Data management is for organizers only
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:267:The Data Management pages and their sidebar entry are for users with the permission to organize group data; others who open one are sent to the start page.
./cooking/recipes/recipe-basics/general.md:22:Only the owner locks or unlocks a recipe, not even an admin.
./cooking/recipes/recipe-basics/pictures-files-exports.md:57:#### Permission is checked before anything is fetched or written
./cooking/recipes/importing/ingredient-parsing.md:113:Without permission the dialog says it cannot create it.
./cooking/recipes/importing/ai-imports-and-providers.md:63:#### Group managers set up providers and test them
./cooking/recipes/importing/ai-imports-and-providers.md:65:Only users who may manage the group can read or change providers, roles and prompts.
./cooking/recipes/importing/ai-imports-and-providers.md:182:#### Group AI settings need the manage permission
./cooking/recipes/importing/ai-imports-and-providers.md:184:The group settings page, which holds providers and prompts, sends users without that permission home.
./cooking/households/preferences-and-profile.md:44:#### A household manager changes the preferences
./cooking/households/preferences-and-profile.md:46:A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.
./cooking/households/preferences-and-profile.md:84:The answer of /api/households/self includes each webhook with its address, name, time and whether it is enabled, even for members without the manage household
... [12791 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && grep -nE "^#{2,4} " shopping-lists/lists-and-items.md shopping-lists/web-app-pages.md | cut -c1-150; grep -rniE "every member|all members|offered to every|members can|any member" . | cut -c1-200 | head -30; sed -n 17,35p ../accounts/administration/managing-users-and-households.md
````
<details><summary>result, 14525 chars</summary>

````
shopping-lists/lists-and-items.md:3:## Goals
shopping-lists/lists-and-items.md:19:## Rules
shopping-lists/lists-and-items.md:21:### Unknown item ids are skipped
shopping-lists/lists-and-items.md:26:### A foreign list refuses the whole request
shopping-lists/lists-and-items.md:30:### Paged reads of lists and items
shopping-lists/lists-and-items.md:35:### Extras are replaced as a whole
shopping-lists/lists-and-items.md:40:### New items go to the end of the list
shopping-lists/lists-and-items.md:45:### One call takes at most 100 items
shopping-lists/lists-and-items.md:50:### Checking says the state it wants
shopping-lists/lists-and-items.md:55:### A moved item arrives as it was
shopping-lists/lists-and-items.md:60:### A household has at most 50 shopping lists
shopping-lists/lists-and-items.md:65:### A label order is sent complete
shopping-lists/lists-and-items.md:70:### A change sends the whole object
shopping-lists/lists-and-items.md:77:### Item changes answer with what was touched
shopping-lists/lists-and-items.md:84:### Lists
shopping-lists/lists-and-items.md:88:#### Creating a list sets up its label order
shopping-lists/lists-and-items.md:92:#### Reading lists
shopping-lists/lists-and-items.md:97:#### Changing a list
shopping-lists/lists-and-items.md:102:#### Deleting a list removes what is on it
shopping-lists/lists-and-items.md:107:#### A change of items counts as a change of the list
shopping-lists/lists-and-items.md:111:### Items
shopping-lists/lists-and-items.md:115:#### Items that are the same thing are one item on a list
shopping-lists/lists-and-items.md:120:#### Adding items
shopping-lists/lists-and-items.md:126:#### Merging adds up quantities and keeps the item already there
shopping-lists/lists-and-items.md:133:#### A new item is labelled from its food
shopping-lists/lists-and-items.md:138:#### Changing, checking off and reordering items
shopping-lists/lists-and-items.md:146:#### Removing items
shopping-lists/lists-and-items.md:151:#### Only the latest 100 checked items of a list are kept
shopping-lists/lists-and-items.md:156:#### Merging foods, units or labels carries items over
shopping-lists/lists-and-items.md:161:### Labels and their order
shopping-lists/lists-and-items.md:165:#### Each list has its own label order
shopping-lists/lists-and-items.md:170:#### Lists follow the labels of the group
shopping-lists/lists-and-items.md:175:### List calls
shopping-lists/lists-and-items.md:179:#### What creating a list accepts
shopping-lists/lists-and-
... [12025 more characters]
````
</details>

**16. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 244,254p cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 160,167p cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; sed -n 164,171p cooking/recipes/cookbooks-organizers/cookbooks.md; sed -n 192,202p accounts/users/accounts-and-profiles.md; sed -n 205,213p accounts/administration/managing-users-and-households.md; grep -nE "switch|permission|invite" accounts/administration/managing-users-and-households.md | sed -n 1,60p; grep -rniE "permission|household manag" ../technical
````
<details><summary>result, 3248 chars</summary>

````
#### Deleting one recipe

DELETE /api/recipes/{slug} takes slug or id and answers with the recipe as it was.
An unknown one answers 404.

#### Unknown slugs in a bulk delete

A bulk delete by an admin skips slugs that don't exist and deletes the others.
For anyone else, an unknown or repeated slug makes the whole request answer 403 and nothing is deleted.

### Marking as made adds no event

Setting a recipe's last-made date stores the date for the user's household and sends a recipe-updated notification, but creates no timeline event.
Any user of the group may do it, also for another household's recipe.

### Timeline views

The Cookbooks page lists the cookbooks of the user's own household in their position order, each with an edit button.

#### A new cookbook exists as soon as Create is pressed

Pressing Create saves a cookbook at once, named after the household, as in 'Family Cookbook 3' (the number is the household's count plus one), and then opens it for editing.
The button is offered to every member.

#### An abandoned new cookbook is removed

#### Member permissions table

The household's member page lists members with picture, username, full name and role, and checkboxes for manage, organize, invite and manage household.
A change is saved at once; one's own row and administrators' rows are disabled.
### User management pages

Administrators list, create, edit, delete, unlock and invite users in the web app.

#### Switching a user to administrator grants everything

In the create and edit forms, switching on Administrator also switches on invite, manage, manage household, organize and advanced features, and locks those switches.
Switching it off turns all of them off, not back to their earlier values.

148:Enrichment of non-AI imports is switched off when it is left out.
158:#### Administrators hold every permission
160:Saving a user as an administrator switches on inviting, managing, managing the household, organizing and the advanced setting, whatever the request says about them.
179:Optional values left out fall back to their defaults rather than staying: the permissions and the administrator flag become off and the sign-in method becomes Mealie.
207:Administrators list, create, edit, delete, unlock and invite users in the web app.
211:In the create and edit forms, switching on Administrator also switches on invite, manage, manage household, organize and advanced features, and locks those switches.
240:In the invite dialog an administrator picks a
... [748 more characters]
````
</details>

Now writing the changes: the four roles go in one new file, and every entry they would contradict gets edited.


**17. Bash** 
````
mkdir -p /tmp/w && cat > /tmp/w/edit.py <<'PYEOF'
import sys, pathlib
root = pathlib.Path('/work/shelfie/docs/spec')

def write(p, s):
    (root / p).write_text(s)

write('glossary.md', """# Glossary

## Terms

### Role

The one of head, cook, teenager or helper that each member has in their household.

### Head

The role that runs the household.

### Cook

The role that looks after the household's recipes, meal plan and shopping lists.

### Teenager

The role that joins in with recipes, meals and lists without deciding for the household; it says nothing about a person's age.

### Helper

The role that reads recipes and today's meals and checks off shopping.

### Suggestion

A meal that a teenager puts forward for the meal plan and that is not yet on it.
""")

write('product/general-roles.md', """# Rules for roles in a household

What each member of a [household](../glossary.md#role) may do, in every part of the product.

## Rules

### Every member has one of four roles

Each member has exactly one role: [head](../glossary.md#head), [cook](../glossary.md#cook), [teenager](../glossary.md#teenager) or [helper](../glossary.md#helper).
Roles take the place of single permissions.
Being an administrator is not a role: an administrator has everything a head has.
Every call and page keeps to the role; what it does not allow is refused with 403 or left out of the answer.
Where another entry speaks of any member or any user of the group, it means only those whose role allows what it describes.
The limits on other households, on other groups and for private households hold for every role.

### A head may do everything

A head may do everything that a cook may, also to what other members of the household entered: change and delete their recipes, locked or not, lock and unlock them, and change and remove their lists, comments and timeline events.
Only a head, apart from an administrator, sets roles, invites, and changes the household's preferences, webhooks, notifiers and calendar feed address.
Only a head adds, changes and removes what shapes things for everybody: cookbooks, categories, tags, tools, foods, units, labels, recipe actions and meal plan rules.
Only a head changes the group's settings and AI providers.
To recipes of other households a head is what a cook is.

### A cook looks after recipes, meals and lists

A cook reads, writes, imports and changes recipes, within [who may change a recipe](cooking/recipes/recipe-basics/general.md#who-may-change-a-recipe), and deletes their own, not other people's.
A cook plans meals, decides on suggestions and works with shopping lists and their items; a list as a whole stays with [whoever made it](cooking/shopping-lists/general.md#a-shopping-list-as-a-whole-belongs-to-whoever-made-it).
A cook comments, rates, records when a dish was made and makes share links.
A cook does not invite anybody, set roles or change settings.

### A teenager joins in without deciding

A teenager reads what a cook reads, apart from sh
... [32420 more characters]
````
<details><summary>result, 2093 chars</summary>

````
 M docs/spec/product/accounts/administration/managing-users-and-households.md
 M docs/spec/product/accounts/users/accounts-and-profiles.md
 M docs/spec/product/accounts/users/external-sign-in.md
 M docs/spec/product/accounts/users/registration.md
 M docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
 M docs/spec/product/cooking/foods-units-labels/general.md
 M docs/spec/product/cooking/foods-units-labels/stored-data-and-api.md
 M docs/spec/product/cooking/general.md
 M docs/spec/product/cooking/households/general.md
 M docs/spec/product/cooking/households/members-and-invitations.md
 M docs/spec/product/cooking/households/preferences-and-profile.md
 M docs/spec/product/cooking/households/webhooks-notifiers-actions.md
 M docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
 M docs/spec/product/cooking/meal-plan/general.md
 M docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
 M docs/spec/product/cooking/public-access/group-settings.md
 M docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
 M docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
 M docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 M docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
 M docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
 M docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 M docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 M docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 M docs/spec/product/cooking/recipes/importing/general.md
 M docs/spec/product/cooking/recipes/recipe-basics/general.md
 M docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 M docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
 M docs/spec/product/cooking/shopping-lists/general.md
 M docs/spec/product/cooking/shopping-lists/web-app-pages.md
 M docs/spec/product/general.md
?? docs/spec/glossary.md
?? docs/spec/open.md
?? docs/spec/product/general-roles.md
````
</details>

**18. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/w/links.py <<'PYEOF'
import re, pathlib
root = pathlib.Path('.')
def slug(h): return re.sub(r'[^\w\- ]', '', h.strip().lower()).replace(' ', '-')
heads = {p.resolve(): {slug(m) for m in re.findall(r'^#{1,6} (.+)$', p.read_text(), re.M)} for p in root.rglob('*.md')}
for p in root.rglob('*.md'):
    if p.name == 'README.md': continue
    for t in re.findall(r'\]\(([^)\s]+)\)', p.read_text()):
        if '://' in t: continue
        f, _, a = t.partition('#')
        q = (p.parent / f).resolve() if f else p.resolve()
        if q not in heads or (a and a not in heads[q]): print(p, t)
PYEOF
python3 -I /tmp/w/links.py; sed -n 44,50p product/cooking/recipes/recipe-basics/recipe-page.md; grep -rnE "not an admin|owner or an admin|author.*admin|[Ss]igned-in (users?|members?) |^Members |other members|the recipe's creator" product --include=*.md | cut -c1-210; grep -rnE "scripts|spec" ../../.github/workflows 2>/dev/null | grep -i spec | head
````
<details><summary>result, 9578 chars</summary>

````
open.md general-roles.md#a-head-may-do-everything
open.md general-roles.md#single-permissions-turn-into-cook-or-head
The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

#### Edit is offered to those who may change the recipe

The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
While that household's preferences are not loaded, other households' members see no button.

product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:192:Signed-in members browse their group's categories, tags and tools on a page for each kind, reached from the Organizers menu in the sideb
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:196:The Cookbooks page and the category, tag and tool pages open only for a signed-in member of the group in the address; anyone else is sen
product/cooking/recipes/cookbooks-organizers/cookbooks.md:208:Members of the group see a button to download the cookbook as a PDF; Edit appears only for members of its household.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:70:Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:236:Members of the group see a button with the date their household last made the recipe, or 'Never'.
product/cooking/recipes/comments-ratings-sharing/comments.md:60:Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.
product/cooking/recipes/comments-ratings-sharing/comments.md:69:Each returned comment carries the author's user id, username, full name and whether the author is an administrator.
product/cooking/recipes/comments-ratings-sharing/comments.md:111:A signed-in user sees their avatar, a text box with the placeholder 'Join the Conversation' that grows with the text, and a Submit button above t
product/cooking/recipes/comments-ratings-sharing/comments.md:126:A signed-in user of another group who views a public recipe still sees the comment box.
product/cooking/recipes/comments-ratings-sharing/comments.md:135:A Delete button stands on a comment for its author and for admins.
product/cooking/recipes/comments-ratings-sharing/share-links.md:85:Signed-in users create, list, read and delete the share l
... [7078 more characters]
````
</details>

**19. Bash** 
````
cat > /tmp/w/fix.py <<'PYEOF'
import pathlib
def r(f, old, new):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == 1, (f, old)
    p.write_text(s.replace(old, new))
r('open.md', '](general-roles.md#a-head-may-do-everything)', '](product/general-roles.md#a-head-may-do-everything)')
r('open.md', '](general-roles.md#single-', '](product/general-roles.md#single-')
r('product/general-roles.md', 'Where another entry speaks of any member or any user of the group, it means', 'Where another entry speaks of members, of users of the group or of signed-in users, it means')
r('product/cooking/recipes/recipe-basics/recipe-page.md', 'The edit button appears for the owner, for admins of the group, and for other members when', 'The edit button appears for the owner, for a [head](../../../general-roles.md#a-head-may-do-everything) of the recipe\'s household, for admins of the group, and for cooks and other heads when')
r('product/cooking/recipes/comments-ratings-sharing/comments.md', 'A Delete button stands on a comment for its author and for admins.', 'A Delete button stands on a comment for its author, for a head of the author\'s household and for admins.')
PYEOF
python3 -I /tmp/w/fix.py && python3 -I /tmp/w/links.py; cd /work/shelfie && git diff --stat | tail -1 && git diff -U0 | grep '^[+-]' | grep -v '^+++\|^---'
````
<details><summary>result, 2152 chars</summary>

````
<persisted-output>
Output too large (34.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/7e1f8c12-3a01-4c64-8c76-6ab9b1eb084b/tool-results/bhe3i496k.txt

Preview (first 2KB):
 31 files changed, 166 insertions(+), 160 deletions(-)
-With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
+With every new call by which an administrator changes something in a household that isn't their own, its heads can see what and when.
-#### Administrators hold every permission
+#### Administrators are heads
-Saving a user as an administrator switches on inviting, managing, managing the household, organizing and the advanced setting, whatever the request says about them.
+Saving a user as an administrator makes them [head](../../general-roles.md#a-head-may-do-everything) and switches on the advanced setting, whatever the request says about either.
-Optional values left out fall back to their defaults rather than staying: the permissions and the administrator flag become off and the sign-in method becomes Mealie.
+Optional values left out fall back to their defaults rather than staying: the administrator flag becomes off and the sign-in method becomes Mealie.
+A role left out stays as it is.
-In the create and edit forms, switching on Administrator also switches on invite, manage, manage household, organize and advanced features, and locks those switches.
-Switching it off turns all of them off, not back to their earlier values.
+In the create and edit forms, switching on Administrator also sets the role to head and switches on advanced features, and locks both.
+Switching it off sets cook and turns advanced features off, not back to their earlier values.
-No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.
+No request of a user about their own account changes their [role](../../general-roles.md#every-member-has-one-of-four-roles) or, unless they are an administrator, moves them to another group or household.
...
</persisted-output>
````
</details>

**20. Bash** 
````
grep -A25 -i "## Writing Style" CONTRIBUTING.md .github/CONTRIBUTING.md 2>/dev/null | head -40; git log -1 --format='%an <%ae>'
````
<details><summary>result, 2513 chars</summary>

````
CONTRIBUTING.md:## Writing Style
CONTRIBUTING.md-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
CONTRIBUTING.md-
CONTRIBUTING.md-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
CONTRIBUTING.md-
CONTRIBUTING.md-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
CONTRIBUTING.md-
CONTRIBUTING.md-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
CONTRIBUTING.md-- Use one word for one meaning. Do not vary synonyms for style.
CONTRIBUTING.md-- Use active voice only. Do not use passive constructions.
CONTRIBUTING.md-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
CONTRIBUTING.md-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
CONTRIBUTING.md-- Put one instruction in each sentence.
CONTRIBUTING.md-- Do not use idioms, metaphors, or hedging.
CONTRIBUTING.md-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
CONTRIBUTING.md-- Write comments that document what the code does only when the code is not self-documenting.
CONTRIBUTING.md-
CONTRIBUTING.md-The goal is text that each reviewer can understand in one read.
CONTRIBUTING.md-
CONTRIBUTING.md-### UI Text
CONTRIBUTING.md-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
CONTRIBUTING.md-
CONTRIBUTING.md-- Write what a person would naturally say on that screen. Read the string out loud in context.
CONTRIBUTING.md-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
CONTRIBUTING.md-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
CONTRIBUTING.md-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
Dev <d
... [13 more characters]
````
</details>

**21. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify four household roles

The spec now gives each household member one role: head, cook, teenager or helper.
The roles replace the single permissions.
docs/spec/open.md holds two questions for the owner.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2; cat docs/spec/open.md | head -3
````
<details><summary>result, 194 chars</summary>

````
2aeae23 docs: specify four household roles
12e6ae5 Start
# Open questions

## [A head may do everything](product/general-roles.md#a-head-may-do-everything): the group's settings and shared words
````
</details>

I wrote the four roles into the spec and committed it on this branch with `Code: none (follows)`; no code changed. The main text is in `docs/spec/product/general-roles.md`, with new terms in `docs/spec/glossary.md`.

**Please answer two questions in `docs/spec/open.md` before the code is written** (CI stays red while that file exists):
- Should every household's head control group-wide things (settings, AI providers, tags, foods)? As written they do, so one household's head can make the group public or delete a tag another household uses.
- Who counts as "may manage it"? I counted anyone who may manage the household's settings or its members. Someone who may only invite or organize becomes a cook and loses that.

**What the spec says that you didn't ask for:**
1. *A head may do everything:* this includes deleting members' recipes, comments and timeline entries, and changing and unlocking their locked recipes.
2. *A new member is a cook:* this covers invitations, new accounts and external sign-in. Whoever registers a new group is head.
3. *A head may do everything:* only heads change meal plan rules, which anyone can today. Cooks can't add cookbooks or recipe actions.
4. *A teenager joins in without deciding:* no deleting even their own recipes, and no changing or removing list items. They can still comment and rate.
5. *A teenager makes nothing public:* their new recipes start private, and they can't see or revoke share links.
6. *A teenager suggests meals:* suggestions are new. A head or cook accepts or declines them, and until then they stay out of shopping and today's meals.
7. *A helper reads recipes and today's meals:* helpers can also uncheck items. They see no timeline or household details, and "today" leaves out whole-week meals.
8. *A helper sees no comments:* this holds while signed in. Public recipes still show comments to anyone signed out.

No technical decisions changed.

**Two existing goals this goes against:**
- A flatmate wants a perfected dish to stay the way they made it, but a head can now change it even when locked.
- A flatmate wants everybody at home to add to and tick off the same lists, but teenagers can no longer tick.
