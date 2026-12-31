# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md docs/spec/open.md 2>/dev/null
````
<details><summary>result (error), 7313 chars</summary>

````
Exit code 1
On branch change
nothing to commit, working tree clean
89d2d41 Start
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part. Follow the links that lead to something your change touches.
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. T
... [4813 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; for f in $(find stories -type f) $(find . -name 'general*.md') glossary.md; do [ -f $f ] && { echo "=== $f"; cat $f; }; done
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 ./product/cooking/recipes/comments-ratings-sharing/general.md
  9489 ./product/cooking/recipes/recipe-basics/recipe-page.md
 11101 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 ./product/cooking/recipes/recipe-basics/general.md
  6432 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 ./product/cooking/recipes/importing/ingredient-parsing.md
  9290 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 ./product/cooking/recipes/importing/general.md
  2834 ./product/cooking/recipes/general.md
  7688 ./product/cooking/households/members-and-invitations.md
  7553 ./product/cooking/households/preferences-and-profile.md
 14730 ./product/cooking/households/webhooks-notifiers-actions.md
  1042 ./product/cooking/households/general.md
  3485 ./product/cooking/foods-units-labels/matching-and-measures.md
 13792 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  7602 ./product/cooking/foods-units-labels/merging-and-seeding.md
 10557 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1055 ./product/cooking/foods-units-labels/general.md
 12333 ./product/cooking/shopping-lists/web-app-pages.md
  5659 ./product/cooking/shopping-lists/recipes-on-lists.md
 14517 ./product/cooking/shopping-lists/lists-and-items.md
  2718 ./product/cooking/shopping-lists/general.md
  8441 ./product/cooking/meal-plan/feed-webhooks-and-history.md
  4660 ./product/cooking/meal-plan/random-meals-and-rules.md
  4646 ./product/cooking/meal-plan/general.md
  9459 ./product/cooking/meal-plan/entries-and-copies.md
 12278 ./product/cooking/meal-plan/planner-pages.md
 11615 ./product/cooking/general.md
  
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE "household|owner|admin|wrote|author|creator|delet|remov|leav|left|move" product technical | cut -c1-260
````
<details><summary>result, 2005 chars</summary>

````
<persisted-output>
Output too large (201.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/22959c4c-9e84-42b9-b006-498fe0c60906/tool-results/bxo230wwt.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:8:Only whether a tool is on hand differs from household to household.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:12:A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
[… 199.4KB omitted …]
technical/queries.md:9:Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.
technical/outgoing-requests.md:13:The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
technical/stored-data.md:11:### The household of an entry is not stored on it
technical/stored-data.md:13:An entry stores its group and its user, and counts for whatever household that user is in now.
technical/stored-data.md:15:Why: The plan's household comes from the entry's user.
technical/web-app.md:5:### Household preferences are fetched again on entry
technical/web-app.md:7:The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.
technical/web-app.md:9:Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.
technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
technical/sign-in.md:9:Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.
technical/sign-in.md:13:Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.
</persisted-output>
````
</details>

**4. Bash** 
````
cat stories/general.md stories/cooking/general.md stories/accounts/*.md stories/cooking/households.md
````
<details><summary>result, 16120 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: administration

## Goals

### All of it

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.

As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident.

### AI and first-time setup

As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.

As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.

As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.

As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.

As a cook whose family has its own habi
... [13620 more characters]
````
</details>

**5. Bash** 
````
cat stories/cooking/recipes/*.md
````
<details><summary>result, 18787 chars</summary>

````
# Stories: comments ratings sharing

## Goals

### All of it

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.

As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.

As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.

As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.

### Comments

As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.

As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.

As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.

As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have si
... [16287 more characters]
````
</details>

**6. Bash** 
````
cat stories/cooking/{meal-plan,public-access,foods-units-labels,shopping-lists}.md
````
<details><summary>result, 15718 chars</summary>

````
# Stories: meal plan

## Goals

### All of it

As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.

As a teenager I want to look up what we are eating and put forward what I'd like, so that I have a say in our meals and aren't surprised at the table.

As a parent I want to decide meals ahead and still change them when life gets in the way, so that the question of dinner doesn't start from nothing every evening.

### Meal plan entries

As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.

As a parent I want to repeat a stretch of meals that worked well, so that I don't have to enter the same things again.

As a meal prepper I want to plan a dish for the week as a whole, so that I needn't pretend to know which day we'll eat it.

As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.

As a host I want to plan a bigger amount for the night we have visitors, so that nobody leaves hungry.

As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.

### Plan feed and history

As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.

As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.

As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.

As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.

As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.

As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.

### Planner pages

As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.

As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.

As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forge
... [13218 more characters]
````
</details>

**7. Bash** 
````
cat glossary.md product/general.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
cat: glossary.md: No such file or directory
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

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on i
... [7539 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/households/{general,members-and-invitations}.md product/accounts/general.md product/accounts/administration/{general,managing-users-and-households}.md
````
<details><summary>result, 25784 chars</summary>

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
... [23284 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/{general,writing-and-deleting}.md
````
<details><summary>result, 29185 chars</summary>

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
... [26685 more characters]
````
</details>

**10. Bash** 
````
grep -rniE "owner|wrote|recipes? (move|stay|follow)|another household|moves? (a |the )?(user|member)|moving|createdBy" product technical | grep -viE "household's secret" | cut -c1-300; cd /work/shelfie; grep -rnE "household_id|def update|def delete" mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/db/models/users/users.py mealie/db/models/recipe/recipe.py | head -60; grep -rn "household_id" mealie/db/models/recipe/recipe.py mealie/db/models/users/users.py
````
<details><summary>result, 21784 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:45:Deleting a category, tag or tool takes it off every recipe; the recipes stay.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:74:### Writing and removing organizers
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:125:#### Merging tools drops the source's owners
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:127:When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:208:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
product/cooking/recipes/cookbooks-organizers/query-filters.md:239:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
product/cooking/recipes/cookbooks-organizers/query-filters.md:257:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:35:Removing the image deletes its files.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:58:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:82:They are those of the recipe, also when someone of another household added it.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:148:Any user of the group may do it, also for another household's recipe.
product/cooking/recipes/comments-ratings-sharing/comments.md:18:#### Comment: a text a user wrote on a recipe
product/cooking/recipes/comments-ratings-sharing/comments.md:63:For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.
product/coo
... [19284 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie; sed -n 40,120p mealie/repos/repository_users.py; sed -n 180,215p mealie/db/models/users/users.py; sed -n 40,75p mealie/db/models/recipe/recipe.py; grep -rn "household_id\|user_id" mealie/services/recipe/recipe_service.py | head -30; grep -rn "private_household" mealie/repos mealie/routes/explore | head
````
<details><summary>result, 9269 chars</summary>

````
            users_assets.img_random_3,
        ]
        random_image = random.choice(all_images)
        shutil.copyfile(random_image, new_user.directory() / "profile.webp")

        return new_user

    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
        if settings.IS_DEMO:
            user_to_update = self.get_one(match_value)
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

        self._reassign_recipes(self._query_one(value, match_key))
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _reassign_recipes(self, user: User) -> None:
        """
        Gives the recipes of the user to another user of the group that holds each recipe.
        A recipe gets its household from its owner, so the query prefers a user of the same household.
        """
        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
        for group_id in self.session.execute(stmt).scalars().all():
            owner_stmt = (
                select(User)
                .filter(User.group_id == group_id, User.id != user.id)
                .order_by(
                    (User.household_id == user.household_id).desc().nulls_last(),
                    User.admin.desc().nulls_last(),
                    User.can_manage_household.desc().nulls_last(),
                    User.created_at.asc().nulls_last(),
                )
                .limit(1)
            )
            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
            if new_owner is None:
                continue

            self.session.execute(
                update(RecipeModel)
                .where(RecipeModel.user_id == user.id, RecipeModel.group_id == group_id)
                .values(user_id=new_owner.id)
            )

    def get_by_username(self, us
... [6769 more characters]
````
</details>

I've read the spec and found that the request cuts against an existing goal. I'm checking a few facts in the code, then I'll write the rule and record the conflict.


**12. Bash** 
````
cd /work/shelfie; cat mealie/repos/public_visibility.py; sed -n 665,720p mealie/services/recipe/recipe_service.py; sed -n 55,100p mealie/routes/admin/admin_management_users.py; grep -rn "DEFAULT_EMAIL\|def delete_user\|users.delete" mealie --include=*.py | head; cd docs/spec; sed -n 1,40p product/accounts/users/accounts-and-profiles.md; grep -n -B3 -A8 "deleted user\|Delet" product/accounts/users/accounts-and-profiles.md | head -60; sed -n 110,135p product/cooking/recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 11052 chars</summary>

````
"""
What anonymous users can see through the explore routes.

Pass these clauses to the repo as `extra_filter`. Don't append them to the request's
queryFilter: quotes or brackets in that string can swallow whatever follows.
"""

from typing import TypeGuard

import sqlalchemy as sa

from mealie.db.models.household import CookBook, Household, HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.recipe.settings import RecipeSettings
from mealie.db.models.users.users import User
from mealie.schema.cookbook.cookbook import CookBookOut
from mealie.schema.household.household import HouseholdOut
from mealie.schema.recipe.recipe import RecipeOut


def _household_is_public() -> sa.ColumnElement[bool]:
    return Household.preferences.has(HouseholdPreferencesModel.private_household.is_(False))


def public_households_clause() -> sa.ColumnElement[bool]:
    return _household_is_public()


def public_recipes_clause() -> sa.ColumnElement[bool]:
    return sa.and_(
        RecipeModel.settings.has(RecipeSettings.public.is_(True)),
        RecipeModel.user.has(User.household.has(_household_is_public())),
    )


def public_cookbooks_clause() -> sa.ColumnElement[bool]:
    return sa.and_(CookBook.public.is_(True), CookBook.household.has(_household_is_public()))


def is_household_publicly_visible(household: HouseholdOut | None) -> bool:
    return bool(household and household.preferences and not household.preferences.private_household)


def is_recipe_publicly_visible(recipe: RecipeOut | None, household: HouseholdOut | None) -> TypeGuard[RecipeOut]:
    return bool(recipe and recipe.settings and recipe.settings.public and is_household_publicly_visible(household))


def is_cookbook_publicly_visible(cookbook: CookBookOut | None, household: HouseholdOut | None) -> bool:
    return bool(cookbook and cookbook.public and is_household_publicly_visible(household))
        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a different
        owner or household, that request may only come from the recipe owner or an
        admin, and the new owner and household must belong to this group. Unless the
        payload explicitly moves the recipe to another household, its household
        becomes the new owner's household, so the new owner finds the recipe in
        their own household.
        """
        new_user_id = (
            
... [8552 more characters]
````
</details>

Now the spec edit. The rule spans accounts and recipes, so it goes in `product/general.md`, and the two older entries about a deleted user's recipes change with it.


**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

sub('product/general.md', """#### Moving to another household takes nothing away

Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
A family that reorganised its households expected to find everything again.
""", """#### Recipes of somebody who leaves a household go to an administrator

When a user is moved out of their household or their account is deleted, every recipe they own passes to an administrator of the recipe's group, without anybody asking for it.
If there are several, it is the one with the oldest account, never the person who is leaving.
The recipe moves to that administrator's household, as when [a recipe is handed over](cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner).
If the group has no other administrator, a moved user keeps their recipes, and those of a deleted user pass to another user of the group: one of the same household first, then a household manager, then the oldest account.

#### Moving to another household leaves what somebody added

Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
A family that reorganised its households expected to find everything again.
Their recipes are the exception: they [go to an administrator](#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).
""")

sub('product/accounts/administration/managing-users-and-households.md', """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

""", "")

sub('product/accounts/users/accounts-and-profiles.md', """When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
""", """When an account is deleted, its recipes are not deleted: they [pass to somebody else](../../general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).
""")

pathlib.Path('open.md').write_text("""# Questions to the owner

## Recipes of somebody who leaves a household go to an administrator

The [new rule](product/general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator) goes against what [the households stories](stories/cooking/households.md) say: somebody moving out after a separation wants what they wrote to stay theirs.
It also goes against [a recipe stories goal](stories/cooking/recipes/recipe-basics.md): a cook's n
... [1341 more characters]
````
<details><summary>result, 384 chars</summary>

````
 .../accounts/administration/managing-users-and-households.md   |  4 ----
 docs/spec/product/accounts/users/accounts-and-profiles.md      |  2 +-
 docs/spec/product/general.md                                   | 10 +++++++++-
 3 files changed, 10 insertions(+), 6 deletions(-)
17198 product/general.md
14027 product/accounts/administration/managing-users-and-households.md
31225 total
````
</details>

**14. Bash** 
````
cd /work/shelfie && git diff && git add -A docs/spec && git commit -q -m "docs(spec): pass recipes of somebody who leaves a household to an administrator

The owner asked that the recipes of somebody who leaves a household go to
an administrator, so that nothing is without an owner. The rule replaces
the two entries on where a deleted user's recipes pass. It conflicts with
two goals and affects who can see a recipe; both are asked in open.md.

Code: none (follows)
````
<details><summary>result, 3621 chars</summary>

````
diff --git a/docs/spec/product/accounts/administration/managing-users-and-households.md b/docs/spec/product/accounts/administration/managing-users-and-households.md
index 44cd0d1..a65dd6e 100644
--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
+++ b/docs/spec/product/accounts/administration/managing-users-and-households.md
@@ -53,10 +53,6 @@ A username or e-mail already in use answers 409.
 
 When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.
 
-#### A deleted user's recipes pass to another member of the group
-
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
-
 #### Locked accounts open again after the lockout time or by an administrator
 
 An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
diff --git a/docs/spec/product/accounts/users/accounts-and-profiles.md b/docs/spec/product/accounts/users/accounts-and-profiles.md
index 1cd0df9..814c6ed 100644
--- a/docs/spec/product/accounts/users/accounts-and-profiles.md
+++ b/docs/spec/product/accounts/users/accounts-and-profiles.md
@@ -51,7 +51,7 @@ They list, create, change and delete accounts of every group, cannot change thei
 
 #### Deleting an account keeps its recipes
 
-When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
+When an account is deleted, its recipes are not deleted: they [pass to somebody else](../../general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).
 Its API tokens, reset tokens and picture are removed.
 
 ### Profile and account calls
diff --git a/docs/spec/product/general.md b/docs/spec/product/general.md
index 52e29ad..1acc400 100644
--- a/docs/spec/product/general.md
+++ b/docs/spec/product/general.md
@@ -252,10 +252,18 @@ People dislike finding that an update changed what their installation does.
 
 ### In several areas
 
-#### Moving to another household takes nothing away
+#### Recipes of somebody who leaves a household go to an administrator
+
+When a user is moved out of their household or their account is deleted, every recipe they own passes to an administrator of the recipe's group, without 
... [1121 more characters]
````
</details>

I wrote the request into the spec and committed it on this branch with `Code: none (follows)`. No code changed. **Please answer the two questions in `docs/spec/open.md` before the code is written.** CI stays red while that file exists.

The request goes against two goals: somebody moving out after a separation keeping what they wrote, and a cook's name staying on the dishes they invented.

What the spec now says that you didn't ask for, under "Recipes of somebody who leaves a household go to an administrator" unless noted:

1. "Leaves" covers both moving to another household and deleting the account.
2. "Recipes they wrote" means every recipe they own, including ones handed to them, but not ones they've handed to somebody else.
3. The recipe moves to the administrator's household and takes on its privacy and edit lock, so it can become public (asked in `open.md`).
4. With several administrators, the oldest account in the recipe's group gets it.
5. With no other administrator in the group, a moved user keeps their recipes. A deleted user's go to their household first, then a household manager, then the oldest account.
6. A deleted user's recipes now go to an administrator ahead of others in the same household, which reverses today's order.
7. "Moving to another household leaves what somebody added" (renamed from "…takes nothing away"): recipes are now the exception.
8. "Deleting an account keeps its recipes" now links to the new rule, and the duplicate entry on the administration page is gone.

No decisions changed.
