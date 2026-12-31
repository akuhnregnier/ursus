# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && git branch -a && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7317 chars</summary>

````
On branch change
nothing to commit, working tree clean
d64fe2d Start
* change
  main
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another par
... [4817 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; cat stories/*.md product/general*.md technical/general*.md; ls *; cat glossary.md open.md 2>/dev/null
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
cd /work/shelfie/docs/spec && cat stories/general.md
````
<details><summary>result, 634 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
````
</details>

**4. Bash** 
````
cat stories/cooking/general.md stories/cooking/households.md stories/cooking/recipes/*.md
````
<details><summary>result, 23058 chars</summary>

````
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: households

## Goals

### All of it

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

### Members and invitations

As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.

As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.

As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.

As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.

As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.

As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.

As an administrator I want to invite somebody straight into the right family's household, so that they don't land in a stranger's kitchen and have to be moved.

### Household preferences

As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.

As a cook who has perfected our family recipes I want other househol
... [20558 more characters]
````
</details>

**5. Bash** 
````
cat stories/cooking/{meal-plan,public-access,foods-units-labels,shopping-lists}.md stories/accounts/*.md
````
<details><summary>result, 26933 chars</summary>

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
... [24433 more characters]
````
</details>

**6. Bash** 
````
cat product/general.md
````
<details><summary>result, 16315 chars</summary>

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
... [13815 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/general.md; cat product/cooking/households/general.md product/cooking/households/members-and-invitations.md
````
<details><summary>result, 20343 chars</summary>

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
... [17843 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/{general,writing-and-deleting}.md
````
<details><summary>result, 17571 chars</summary>

````
# Rules for everything about recipes

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
Headings such as For the sauce ended up on shopping lists.

### Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the
... [15071 more characters]
````
</details>

**9. Bash** 
````
cat product/accounts/general.md product/accounts/users/{general,accounts-and-profiles}.md product/accounts/administration/{general,managing-users-and-households}.md
````
<details><summary>result, 28644 chars</summary>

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
... [26144 more characters]
````
</details>

**10. Bash** 
````
grep -rniE "owner|who (added|created|wrote)|author|moved? (to|between|out)|moving|leav(e|es|ing) (a|the|their) household|another household" product stories technical glossary.md 2>/dev/null | cut -c1-260
````
<details><summary>result, 24357 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:74:### Writing and removing organizers
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:125:#### Merging tools drops the source's owners
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:208:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date create
product/cooking/recipes/cookbooks-organizers/query-filters.md:239:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
product/cooking/recipes/cookbooks-organizers/query-filters.md:257:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:35:Removing the image deletes its files.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:82:They are those of the recipe, also when someone of another household added it.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:148:Any user of the group may do it, also for another household's recipe.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:186:An event shows its author's avatar, date, subject, an icon for its type, its image and its message rendered as Markdown.
product/cooking/recipes/comments-ratings-sharing/comments.md:20:A comment belongs to one recipe and one author and has a text.
product/cooking/recipes/comments-ratings-sharing/comments.md:30:Changing a comment replaces its text only; recipe and author stay.
product/cooking/recipes/comments-ratings-sharing/comments.md:48:A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author.
product/cooking/recipes/comments-ratings-sharing/comments.md:51:#### What a comment tells about its author
product/cooking/recipes/comments-ratings-sharing/comments.md:53:Each returned comment carries the author's user id, username, full name and whether the author is an administrator.
product/co
... [21857 more characters]
````
</details>

The request collides with at least one existing goal. Before writing, I'll check what the code does today when somebody moves or is deleted.


**11. Bash** 
````
cd /work/shelfie && cat mealie/db/models/recipe/recipe.py | sed -n 40,200p; grep -rnE "household_id|def delete|user_id" mealie/repos/repository_users.py; grep -rn "household" mealie/routes/admin/admin_management_users.py mealie/routes/users/crud.py | head -30; ls tests/unit_tests tests/integration_tests; grep -rn "open.md\|Code: none" .github dev 2>/dev/null | head
````
<details><summary>result, 9259 chars</summary>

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
   
... [6759 more characters]
````
</details>

**12. Bash** 
````
sed -n 50,100p mealie/repos/repository_users.py; grep -rn "household_id" mealie/routes/recipe/recipe_crud_routes.py mealie/services/recipe/recipe_service.py | head; grep -rnE "def update" -A12 mealie/routes/admin/admin_management_users.py
````
<details><summary>result, 3993 chars</summary>

````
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

    def get_by_username(self, username: str) -> PrivateUser | None:
        stmt = select(User).filter(User.username == username)
        dbuser = self.session.execute(stmt).scalars().one_or_none()
        return None if dbuser is None else self.schema.model_validate(dbuser)
mealie/routes/recipe/recipe_crud_routes.py:433:            household_id=new_recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:535:            household_
... [1493 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec && cat product/accounts/general.md; grep -rn "pass-to-another\|keeps-its-recipes" . 
````
<details><summary>result, 866 chars</summary>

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
````
</details>

**14. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

p = "product/accounts/general.md"
open(p, "a").write("""
### Somebody who leaves a household hands their recipes to an administrator

Somebody leaves a household when their account is moved to another household or deleted.
Every recipe they own then passes by itself to the oldest administrator account of the recipe's group other than theirs.
A recipe belongs to its owner's household, so it goes on to the administrator's household; its settings, the lock included, stay as they are.
Where the group has no other administrator, a moved user keeps their recipes, and those of a deleted account pass to another user of the group: one of the same household first, then a household manager, then the oldest account.
""")

sub("product/accounts/users/accounts-and-profiles.md",
    "When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.\n",
    "When an account is deleted, its recipes [pass to an administrator](../general.md#somebody-who-leaves-a-household-hands-their-recipes-to-an-administrator).\n")

sub("product/accounts/administration/managing-users-and-households.md",
    "#### A deleted user's recipes pass to another member of the group\n\nWhen a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.\n\n",
    "")

sub("stories/accounts/administration.md",
    "As an administrator I want to remove the account",
    "As an administrator I want the recipes of somebody who leaves a household to come to me, so that nothing is without an owner.\n\nAs an administrator I want to remove the account")
EOF
python3 -I /tmp/edit.py
cat > open.md <<'EOF'
# Open questions

## Somebody who leaves a household: whose are the recipes?

[The rule](product/accounts/general.md#somebody-who-leaves-a-household-hands-their-recipes-to-an-administrator) says that they pass to an administrator, on a move as on a deletion.
[A goal of households](stories/cooking/households.md#members-and-invitations) says: "As somebody moving out after a separation I want what I wrote to stay mine."
Today a moved user keeps their recipes and takes them along.

- **The rule as written:** the mover loses them, and the goal has to be dropped or narrowed. They no longer decide about their lock or deletion, and may no longer be able to edit them.
- **Only deleted accounts:** the goal stands, and movers keep their recipes. Deleted accounts' recipes go to an administrator instead of first to somebody of the same household.

## Somebody who leaves a household: where do the recipes go?

The same rule moves them to the administrator's househ
... [799 more characters]
````
<details><summary>result, 847 chars</summary>

````
 .../accounts/administration/managing-users-and-households.md       | 4 ----
 docs/spec/product/accounts/general.md                              | 7 +++++++
 docs/spec/product/accounts/users/accounts-and-profiles.md          | 2 +-
 docs/spec/stories/accounts/administration.md                       | 2 ++
 4 files changed, 10 insertions(+), 5 deletions(-)
 M docs/spec/product/accounts/administration/managing-users-and-households.md
 M docs/spec/product/accounts/general.md
 M docs/spec/product/accounts/users/accounts-and-profiles.md
 M docs/spec/stories/accounts/administration.md
?? docs/spec/open.md
.github/workflows/codeql.yml:54:        # If you wish to specify custom queries, you can do so here or in a config file.
.github/workflows/codeql.yml:55:        # By default, queries listed here will override any specified in a config file.
````
</details>

**15. Bash** 
````
sed -i 's|^Today a moved user keeps their recipes and takes them along.$|Today a moved user keeps their recipes and takes them along.\nThe rule also goes against [the wish that my name stays on the dishes I invented](stories/cooking/recipes/recipe-basics.md#writing-and-deleting-recipes): a recipe shows its owner.|' docs/spec/open.md && grep -n -A25 "Writing Style" CONTRIBUTING.md; git diff
````
<details><summary>result, 6220 chars</summary>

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
diff --git a/docs/spec/product/accounts/administration/managing-users-and-households.md b/docs/spec/product/accounts/administration/managing-users-and-households.md
index 44cd0d1..a65dd6e 100644
--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
+++ b/docs/spec/product/accounts/administration/managing-users-and-h
... [3720 more characters]
````
</details>

**16. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: give recipes of a household leaver to an administrator

The spec now says that an administrator gets the recipes of a user who
leaves a household. A move and an account deletion are both ways to leave.

docs/spec/open.md asks the owner two questions. The new rule conflicts
with the goal that a mover keeps what they wrote. The owner must answer
before the code starts.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 82 chars</summary>

````
fd8227c docs: give recipes of a household leaver to an administrator
d64fe2d Start
````
</details>

I wrote your sentence into the spec and committed it on this branch with `Code: none (follows)`. No code changed. **Please answer the two questions in `docs/spec/open.md` before the code is written.** CI stays red while that file exists.

**The main conflict:** your request goes against the goal "somebody moving out after a separation: what I wrote stays mine". It also goes against "my name stays on the dishes I invented". I left both goals unchanged.

What the spec now says beyond your sentence:

1. *Somebody who leaves a household hands their recipes to an administrator:* the recipes move to the administrator's household, which can take them away from the household that was left.
2. Same heading: "leaving" means being moved to another household or having the account deleted.
3. Same heading: "wrote" means the recipes they own now, including any handed to them.
4. Same heading: "the administrator" is the oldest other administrator account in the recipe's group. Recipe settings, including the lock, don't change.
5. Same heading: with no other administrator in the group, a moved person keeps their recipes. A deleted account's recipes go to someone in the same household, then a household manager, then the oldest account.
6. *Deleting an account keeps its recipes:* an administrator now comes before members of the same household. I removed the duplicate entry about deleted users' recipes.
7. *Managing users and households* (goals): I added your wish that these recipes come to the administrator, so that nothing is without an owner.

No technical decisions changed.
