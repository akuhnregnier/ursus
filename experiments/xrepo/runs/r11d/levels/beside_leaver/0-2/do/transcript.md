# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7188 chars</summary>

````
On branch change
nothing to commit, working tree clean
8be98f9 Start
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. This prints them all; if it is cut off, print them folder by folder: `find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +`
- A goal is 
... [4688 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; grep -rn '^#' . --include=*.md | grep -v '^./README'; echo; find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +; ls; cat glossary.md open.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 ./product/cooking/recipes/comments-ratings-sharing/general.md
 10448 ./product/cooking/recipes/recipe-basics/recipe-page.md
 12401 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 ./product/cooking/recipes/recipe-basics/general.md
  7440 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 ./product/cooking/recipes/importing/ingredient-parsing.md
 10362 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 ./product/cooking/recipes/importing/general.md
  3466 ./product/cooking/recipes/general.md
  8859 ./product/cooking/households/members-and-invitations.md
  8558 ./product/cooking/households/preferences-and-profile.md
 15671 ./product/cooking/households/webhooks-notifiers-actions.md
  1559 ./product/cooking/households/general.md
  4300 ./product/cooking/foods-units-labels/matching-and-measures.md
 14594 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  8457 ./product/cooking/foods-units-labels/merging-and-seeding.md
 11406 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1510 ./product/cooking/foods-units-labels/general.md
 13340 ./product/cooking/shopping-lists/web-app-pages.md
  6457 ./product/cooking/shopping-lists/recipes-on-lists.md
 15487 ./product/cooking/shopping-lists/lists-and-items.md
  3145 ./product/cooking/shopping-lists/general.md
  9277 ./product/cooking/meal-plan/feed-webhooks-and-history.md
  5443 ./product/cooking/meal-plan/random-meals-and-rules.md
  5102 ./product/cooking/meal-plan/general.md
 10222 ./product/cooking/meal-plan/entries-and-copies.md
 13357 ./product/cooking/meal-plan/planner-pages.md
 12127 ./product/cooking/general.md
  
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product && find . -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} + | head -c 28000
````
<details><summary>result, 28035 chars</summary>

````
## Goals
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.
As a cook I want to drop a label we have stopped using without losing any dish, so that the choices stay short and clear.
As a shopper thinking about a new appliance I want to see which recipes call for it, so that I can judge whether it is worth buying.
## Goals
As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.
As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
As a cook in a rut I want to bring up well-liked dishes we have not made for a long while, so that old favourites come back into rotation.
As a cook I want to send somebody in my household the very search I am looking at, so that we can choose from the same shortlist.
As a teenager who cannot decide I want to be shown the matching dishes in a surprising order, so that I try something I would have scrolled past.
As somebody who connects another system I want to ask for exactly the recipes that meet my conditions and be told when I have asked wrongly, so that I never act on a misleading answer.
## Goals
As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
As a flatmate I want to look through the collections of the others without being able to spoil them, so that I can borrow their ideas safely.
As a cook I want to put the collections we reach for most at the top, so that they are at hand when we are hungry.
As a grandchild I want to turn a family collection into a document, so that I can give it to a grandparent who prefers paper.
As a host I want to put the dishes of a collection in the order in which I serve them, so that it reads like a menu.
As a cook with a public side I want to show a chosen collection to the world while keeping private dishes out of it, so t
... [25535 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'owner|author|wrote|created by|leav|move[sd]? (a |the )?(user|member|to another)|another household|changes? (of )?household|household change|without an? ' --include=*.md product technical glossary.md | cut -c1-260
````
<details><summary>result, 2004 chars</summary>

````
<persisted-output>
Output too large (55KB). Full output saved to: /root/.claude/projects/-work-shelfie/d2c8f248-4eb0-4699-95b2-25cb7b0b6e42/tool-results/bc5mrrnx3.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:81:Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:90:What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.
[… 53.2KB omitted …]
product/general.md:245:Times without a zone were shown hours off.
product/general.md:251:#### Addresses that leave the app use BASE_URL
product/general.md:263:#### Moving to another household takes nothing away
product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
product/general.md:275:In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
product/general.md:278:#### Permissions don't move to another household
product/general.md:280:Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
product/general.md:281:A moved member could suddenly manage people they had just met.
product/general.md:303:#### Maintenance leaves the files of existing recipes
product/general.md:306:A clean-up that leaves broken pictures costs more than the space it frees.
technical/outgoing-requests.md:9:Why: The notification library does not send a message without a body.
technical/sign-in.md:13:Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.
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

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12962 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Goals
4	
5	As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
6	
7	As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.
8	
9	As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
10	
11	## Rules
12	
13	### Members change and remove what they entered themselves
14	
15	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
16	Otherwise the answer is 403.
17	Shopping list items are the exception, there everybody may do everything.
18	
19	### Integration and rule lists are paged, newest first
20	
21	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
22	
23	### A bad list query is refused
24	
25	These paged lists accept a query filter and an order.
26	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
27	
28	### Another household's item does not exist
29	
30	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
31	
32	### A change replaces the whole object
33	
34	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
35	A notifier's address is the exception and is kept.
36	
37	### Some household reads need no permission
38	
39	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
40	
41	### Editors save on a button
42	
43	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
44	Member permissions are the exception and save on the click.
45	
46	### Most changes are confirmed only by the screen
47	
48	Saving or deleting webhooks, notifiers, rules, rec
... [10462 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/households/general.md product/cooking/households/members-and-invitations.md product/accounts/general.md product/accounts/users/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md technical/stored-data.md technical/database.md
````
<details><summary>result, 23867 chars</summary>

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
... [21367 more characters]
````
</details>

**8. Bash** 
````
grep -rniE 'owner|wrote|author|another household|household.*(delet|remov)|(delet|remov).*(user|account|member|household)|administrator.*recipe|recipe.*administrator' --include=*.md product glossary.md | grep -vE '^product/(general|cooking/general)\.md|members-and-invitations|:As ' | cut -c1-330
````
<details><summary>result, 27429 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:139:#### Merging tools drops the source's owners
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:Each entry has a menu with Delete and Edit, and the page has a Create button, also for members without the permission to organize group data, whose changes the server refuses.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:222:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
product/cooking/recipes/cookbooks-organizers/query-filters.md:248:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
product/cooking/recipes/cookbooks-organizers/query-filters.md:253:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
product/cooking/recipes/cookbooks-organizers/query-filters.md:271:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:39:Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:160:The Cookbooks page and its editor, where members create, edit, order and delete their household's cookbooks.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:66:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:74:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:98:They are those of the recipe, also when s
... [24929 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 60,96p accounts/administration/managing-users-and-households.md; sed -n 68,100p accounts/users/accounts-and-profiles.md; sed -n 30,45p cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 80,100p cooking/recipes/recipe-basics/writing-and-deleting.md; cd /work/shelfie; ls mealie/db/models mealie/db/models/*; grep -n 'household\|user_id' mealie/db/models/recipe/recipe.py | head -40; grep -rn 'household_id\b.*=' mealie/routes/admin mealie/routes/users mealie/repos/repository_users.py mealie/db/models/users/users.py | head -30
````
<details><summary>result, 7681 chars</summary>

````
A household stays in its group.
Parts left out, and an empty name, change nothing.

#### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
A username or e-mail already in use answers 409.

#### Administrators cannot remove their own admin right

When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.

#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

#### Locked accounts open again after the lockout time or by an administrator

An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
An administrator can run the same at once, and with force unlock every locked account.
Unlocking resets the failed sign-in count.

#### An administrator can issue a password reset token

When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
For an unknown e-mail or an LDAP account no token is made and the answer is 500.

#### In demo mode the default user cannot be changed

When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.

#### Administrators manage the AI providers and prompts of any group

An administrator can create, read, change and delete the AI providers of any group, and override or reset that group's AI prompts.

### Group and household calls


Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.

### Profile and account calls

Reading, replacing, creating and deleting accounts, and their pictures.

###
... [5181 more characters]
````
</details>

I'm checking in the code what happens to a person's recipes today when they move or are deleted, since the new rule changes that.


**10. Bash** 
````
sed -n 45,140p mealie/db/models/recipe/recipe.py; sed -n 55,125p mealie/repos/repository_users.py; grep -rn 'household' mealie/routes/admin/admin_management_users.py mealie/routes/users/crud.py mealie/repos/repository_users.py; grep -rniE 'move.*household|household.*move|leave' docs/spec/product --include=*.md | cut -c1-300
````
<details><summary>result, 2170 chars</summary>

````
<persisted-output>
Output too large (31.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/d2c8f248-4eb0-4699-95b2-25cb7b0b6e42/tool-results/bsjy4ubbo.txt

Preview (start and end):
        # The recipe list's default sort. Without it the database reads and sorts the whole group to
        # return one page, and recipes arriving in created_at order is the worst case for that sort.
        sa.Index("ix_recipes_group_id_created_at", "group_id", "created_at"),
    )

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    # ID Relationships
[… 29.8KB omitted …]
docs/spec/product/general.md:98:If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
docs/spec/product/general.md:118:Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
docs/spec/product/general.md:204:Every field added from now on that holds a password, key or token for another service is never returned, only whether it is set, as a boolean; a change that leaves it out keeps the stored one.
docs/spec/product/general.md:251:#### Addresses that leave the app use BASE_URL
docs/spec/product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
docs/spec/product/general.md:275:In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
docs/spec/product/general.md:278:#### Permissions don't move to another household
docs/spec/product/general.md:291:Somebody who had moved out could otherwise still reach the old household.
docs/spec/product/general.md:303:#### Maintenance leaves the files of existing recipes
docs/spec/product/general.md:306:A clean-up that leaves broken pictures costs more than the space it frees.
</persisted-output>
````
</details>

**11. Bash** 
````
sed -n 55,110p mealie/db/models/recipe/recipe.py
````
<details><summary>result, 2933 chars</summary>

````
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
    )

    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
    )

    # General Recipe Properties
    name: FilterableColumn[str] = mapped_column(sa.String, nullable=False)
    description: FilterableColumn[str | None] = mapped_column(sa.String)

    image: FilterableColumn[str | None] = mapped_column(sa.String)

    # Time Related Properties
    total_time: FilterableColumn[str | None] = mapped_column(sa.String)
    prep_time: FilterableColumn[str | None] = mapped_column(sa.String)
    perform_time: FilterableColumn[str | None] = mapped_column(sa.String)
    total_time_seconds: FilterableColumn[int | None] = mapped_column(sa.Integer)
    prep_time_seconds: FilterableColumn[int | None] = mapped_column(sa.Integer)
    perform_time_seconds: FilterableColumn[int | None] = mapped_column(sa.Integer)

    recipe_yield: FilterableColumn[str | None] = mapped_column(sa.String)
    recipe_yield_quantity: FilterableColumn[float] = mapped_column(sa.Float, index=True, default=0)
    recipe_servings: FilterableColumn[float] = mapped_column(sa.Float, index=True, default=0)

    assets: Mapped[list[RecipeAsset]] = orm.relationship("RecipeAsset", cascade="all, delete-orphan")
    nutrition: Mapped[Nutrition] = orm.relationship("Nutrition", uselist=False, cascade="all, delete-orphan")
    recipe_category: Mapped
... [433 more characters]
````
</details>

**12. Bash** 
````
sed -n 55,125p mealie/repos/repository_users.py; grep -n 'household\|def ' mealie/routes/admin/admin_management_users.py
````
<details><summary>result, 3725 chars</summary>

````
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

    def get_by_username(self, username: str) -> PrivateUser | None:
        stmt = select(User).filter(User.username == username)
        dbuser = self.session.execute(stmt).scalars().one_or_none()
        return None if dbuser is None else self.schema.model_validate(dbuser)

    def get_locked_users(self) -> list[PrivateUser]:
        stmt = select(User).filter(User.locked_at != None)  # noqa E711
        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]


class RepositoryUserRatings(GroupRepositoryGeneric[UserRatingOut, UserToRecipe]):
    # Since users can post events on recipes that be
... [1225 more characters]
````
</details>

**13. Bash** 
````
sed -n 50,80p mealie/db/models/users/users.py; grep -n -A40 'def update\b\|def _update\|def update(' mealie/db/models/users/users.py | grep -in 'household\|recipe'; grep -rn 'household_id' mealie/routes/users mealie/routes/households mealie/services/user_services | head -20
````
<details><summary>result, 4987 chars</summary>

````
class User(SqlAlchemyBase, BaseMixins):
    __tablename__ = "users"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
    username: FilterableColumn[str | None] = mapped_column(String, index=True, unique=True)
    email: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    password: Mapped[str | None] = mapped_column(String)
    auth_method: Mapped[Enum[AuthMethod]] = mapped_column(Enum(AuthMethod), default=AuthMethod.MEALIE)
    admin: Mapped[bool | None] = mapped_column(Boolean, default=False)
    advanced: Mapped[bool | None] = mapped_column(Boolean, default=False)

    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="users")
    household_id: FilterableColumn[GUID | None] = mapped_column(
        GUID, ForeignKey("households.id"), nullable=True, index=True
    )
    household: Mapped[Household] = orm.relationship("Household", back_populates="users")

    cache_key: Mapped[str | None] = mapped_column(String, default="1234")
    # Digest of the OIDC picture claim the stored avatar was built from, so repeat logins
    # don't re-download an image that hasn't changed.
    external_avatar_hash: Mapped[str | None] = mapped_column(String, default=None)
    login_attemps: Mapped[int | None] = mapped_column(Integer, default=0)
    locked_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    tokens_valid_after: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    """Tokens issued before this are rejected. Set when the password changes, so that changing it
    actually evicts whoever was already signed in."""

    # Announcements
1:183:    def update(self, session: Session, full_name, email, group, household, username, **kwargs):
7:189-        from mealie.db.models.household import Household
11:193-            self.household = (
13:195-                    select(Household).filter(Household.name == household, Household.group_id == self.group.id)
19:201-            self.household = None
38:220-        self, admin, can_manage_household=False, can_manage=False, can_invite=False, can_organize=False, **_
mealie/routes/users/ratings.py:20:        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
mealie/routes/users/registr
... [2487 more characters]
````
</details>

**14. Bash** 
````
grep -rnE 'recipes-pass|keeps-its-recipes|takes-nothing-away' docs/spec; grep -n -A25 'Writing Style' CONTRIBUTING.md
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

**15. Bash** 
````
python3 -I - <<'EOF'
def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, (path, old)
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

g = "docs/spec/product/general.md"
sub(g, """A family that reorganised its households expected to find everything again.
""", """A family that reorganised its households expected to find everything again.
Recipes are the exception: [they pass to an administrator](#whoever-leaves-a-household-hands-their-recipes-to-an-administrator).

#### Whoever leaves a household hands their recipes to an administrator

When a user moves to another household or group, or their account is deleted, every recipe they own passes by itself to an administrator of the recipe's group, so that nothing is left without an owner.
Of several administrators, one of the household that was left comes first, then the oldest account.
As with [any hand-over](cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner), the recipe moves to the new owner's household.
An administrator who moves within the group keeps their recipes if the group has no other administrator.
In every other case without another administrator, another user of the group takes them over: one of the household that was left first, then a household manager, then the oldest account.
Where the group has no other user, nobody takes them over.
""")

sub("docs/spec/product/accounts/users/accounts-and-profiles.md",
    "When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.\n",
    "When an account is deleted, its recipes are not deleted: [they pass to an administrator](../../general.md#whoever-leaves-a-household-hands-their-recipes-to-an-administrator).\n")

sub("docs/spec/product/accounts/administration/managing-users-and-households.md",
    """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

""", "")

open("docs/spec/open.md", "w", encoding="utf-8").write("""# Open questions

## Whoever leaves a household hands their recipes to an administrator

[The new rule](product/general.md#whoever-leaves-a-household-hands-their-recipes-to-an-administrator) goes against two goals.
[Members and invitations](product/cooking/households/members-and-invitations.md#goals): somebody moving out after a separation wants what they wrote to stay theirs.
[Writing and deleting](product/cooking/recipes/recipe-basics/writing-and-deleting.md#goals): a cook wants their name to stay on the dishes they invented.
Today a person who moves keeps their recipes, and a deleted account's recipes go to a member of the same household before an administrator.
The product records 
... [670 more characters]
````
<details><summary>result, 1169 chars</summary>

````
 .../accounts/administration/managing-users-and-households.md   |  4 ----
 docs/spec/product/accounts/users/accounts-and-profiles.md      |  2 +-
 docs/spec/product/general.md                                   | 10 ++++++++++
 3 files changed, 11 insertions(+), 5 deletions(-)
docs/spec/product/cooking/households/members-and-invitations.md:3:## Goals
docs/spec/product/cooking/households/members-and-invitations.md:19:## Rules
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:3:## Goals
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:23:## Rules
17925 docs/spec/product/general.md
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:89:Unless a household is named, the recipe moves to the new owner's household.
docs/spec/product/cooking/shopping-lists/lists-and-items.md:202:#### New owner outside the household
docs/spec/product/cooking/general.md:167:### A recipe goes on a list at most 20 times at once
docs/spec/product/general.md:273:As with [any hand-over](cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner), the recipe moves to the new owner's household.
````
</details>

**16. Bash** 
````
cd /work/shelfie/docs/spec/product && grep -rniE 'private household|household is private|privateHousehold|publicly visible|is public (only )?(when|if)' . | cut -c1-300
````
<details><summary>result, 3956 chars</summary>

````
./cooking/recipes/comments-ratings-sharing/general.md:29:Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
./cooking/recipes/recipe-basics/search-and-suggestions.md:36:A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private.
./cooking/households/preferences-and-profile.md:53:#### A private household is not shown to the public
./cooking/households/preferences-and-profile.md:55:Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
./cooking/households/preferences-and-profile.md:92:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
./cooking/households/preferences-and-profile.md:140:#### Private household explained
./cooking/households/preferences-and-profile.md:142:The private household box is described as turning off all public view options and overriding the individual public settings; a link leads to the documentation's explanation.
./cooking/meal-plan/entries-and-copies.md:46:Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.
./cooking/general.md:188:### A private household keeps its things from the other households
./cooking/general.md:190:What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404.
./cooking/general.md:220:A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes.
./cooking/public-access/visitors-in-the-web-app.md:56:The choices in a visitor's filters for categories, tags, tools, foods, labels and households come from the public lists, so private households are not among them.
./cooking/public-access/exploring-public-groups.md:42:A private household is not listed and answers 404.
./cooking/public-access/exploring-public-groups.md:46:A visitor lists, searches and filters the publicly visible recipes of all households of the group together, and reads one by its slug.
./cooking/public-access/exploring-public-groups.md:51:A visitor who
... [1456 more characters]
````
</details>

**17. Bash** 
````
cd /work/shelfie && grep -rn 'private_household' mealie/routes/explore mealie/routes/spa | head; python3 -I - <<'EOF'
p = "docs/spec/open.md"
s = open(p, encoding="utf-8").read()
s += """
## Whoever leaves a household hands their recipes to an administrator: who sees them

The rule moves each recipe into the administrator's household, whose settings then apply to it.
If the old household is private and the administrator's is not, a recipe marked public becomes readable by anyone, without anybody asking.
This goes against [the goal to keep a household to ourselves](product/cooking/households/preferences-and-profile.md#goals).
Today a hand-over to the administrator happens only when an account is deleted and nobody else of its household is left.

- **The rule stands:** such recipes can become public by themselves.
- **They stay hidden:** a recipe that visitors could not read before is no longer marked public after the hand-over.
"""
open(p, "w", encoding="utf-8").write(s)
EOF
grep -n 'keep our household to ourselves' docs/spec/product/cooking/households/*.md
````
<details><summary>result, 178 chars</summary>

````
docs/spec/product/cooking/households/preferences-and-profile.md:5:As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.
````
</details>

**18. Bash** 
````
grep -rn 'private_household\|privateHousehold' mealie --include=*.py | grep -v alembic | head; git diff; git add docs/spec && git commit -q -m "docs(spec): give the recipes of a user who leaves a household to an administrator" -m "The rule covers a move to another household or group, and an account deletion.
It replaces the two rules about the recipes of a deleted account.
docs/spec/open.md asks the owner about two goals and about public recipes.

Code: none (follows)
````
<details><summary>result, 4857 chars</summary>

````
mealie/routes/app/app_about.py:35:        if default_household and default_household.preferences and not default_household.preferences.private_household:
mealie/routes/_base/base_controllers.py:103:        if not household or household.preferences.private_household:
mealie/routes/_base/base_controllers.py:126:        `household.preferences.privateHousehold = FALSE`
mealie/schema/household/household_preferences.py:12:    private_household: bool = True
mealie/db/models/household/preferences.py:26:    private_household: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
mealie/repos/public_visibility.py:22:    return Household.preferences.has(HouseholdPreferencesModel.private_household.is_(False))
mealie/repos/public_visibility.py:41:    return bool(household and household.preferences and not household.preferences.private_household)
mealie/services/household_services/household_service.py:45:                    private_household=group.preferences.private_group,
mealie/services/group_services/group_service.py:46:                private_household=group_preferences.private_group,
mealie/services/user_services/registration_service.py:70:            private_household=self.registration.private,
diff --git a/docs/spec/product/accounts/administration/managing-users-and-households.md b/docs/spec/product/accounts/administration/managing-users-and-households.md
index eb07e15..af2c616 100644
--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
+++ b/docs/spec/product/accounts/administration/managing-users-and-households.md
@@ -69,10 +69,6 @@ A username or e-mail already in use answers 409.
 
 When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.
 
-#### A deleted user's recipes pass to another member of the group
-
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
-
 #### Locked accounts open again after the lockout time or by an administrator
 
 An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
diff --git a/docs/spec/product/accounts/users/accounts-and-profiles.md b/docs/spec/product/accounts/users/accounts-and-profiles.md
index 4d1d7a6..73bc384 100644
--- a/docs/spec/product/accounts/users/accounts-and-profiles.md
+++ b/docs/spec/p
... [2357 more characters]
````
</details>

The rule is written into the spec and committed on this branch with `Code: none (follows)`. No code changed, and nothing is pushed.

**Two questions for you in `docs/spec/open.md`, to answer before the code is written** (the spec check in CI stays red while the file exists):
- **Your rule goes against two goals:** someone moving out after a separation keeps what they wrote, and a cook's name stays on their dishes. If the rule stands, both goals need narrowing or removing; I left them unchanged.
- **Recipes could become public by themselves:** they move into the administrator's household. If the old one is private and the new one isn't, recipes marked public become readable by anyone.

**What the spec now says beyond your sentence**, mostly under "Whoever leaves a household hands their recipes to an administrator" in `product/general.md`:
1. "Leaves" covers a move to another household or group, and account deletion. Deletion used to favour someone in the same household over an administrator.
2. "Recipes they wrote" means every recipe they own, including ones handed to them, and not ones they wrote and gave away. The product doesn't record who wrote a recipe.
3. The recipes move into the administrator's household.
4. With several administrators, one from the household being left comes first, then the oldest account.
5. An only administrator who moves within the group keeps their recipes.
6. Otherwise, with no other administrator, someone from the old household gets them first, then a household manager, then the oldest account.
7. If the group has no other user, nobody takes them over, so those recipes can still end up without an owner.
8. "Moving to another household takes nothing away" now names recipes as the exception, and the two older deletion entries are merged into the new rule.

No technical decisions changed.
