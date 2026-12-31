# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
825c156 Start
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
- **Appendix:** every file may end with `## Appendix`, for what would int
... [4519 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; grep -rn '^## \|^### ' . ; cat product/general*.md technical/general*.md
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
grep -rniE 'household|leav|owner|delet.*(user|member|account)|administrator|\badmin' docs/spec --include=*.md | cut -c1-300
````
<details><summary>result, 2139 chars</summary>

````
<persisted-output>
Output too large (165.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/2d130a35-3fce-4e9d-b591-5cba65101caf/tool-results/b5tyf9t5a.txt

Preview (first 2KB):
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:7:As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:22:Only whether a tool is on hand differs from household to household.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:43:A tool also lists the households that own it.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:55:/slug/{slug} answers with the organizer and its recipes, from all households of the group.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:78:#### A tool records which households own it
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:80:householdsWithTool of a tool holds the slugs of the group's households that own it.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:81:Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:90:What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:102:Deleting a category, tag or tool leaves cookbook filters as they are.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:139:#### Merging tools drops the source's owners
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md
````
<details><summary>result, 16906 chars</summary>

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
... [14406 more characters]
````
</details>

**5. Bash** 
````
cat product/accounts/general.md product/accounts/administration/general.md product/accounts/users/general.md product/cooking/general.md product/cooking/households/general.md
````
<details><summary>result, 21082 chars</summary>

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
Administrators only noticed that the
... [18582 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 23177 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.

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

A way of importing added from now on stores reviews and remarks that come with a recipe as its n
... [20677 more characters]
````
</details>

**7. Bash** 
````
grep -rniE 'who (created|added|wrote)|recipe.{0,20}(owner|creator|author)|(owner|creator|author).{0,30}recipe|locked recipe|recipe is locked|change household|moved? (to|between) (another )?household|another household|their recipes|without an? (owner|user)|goes? with (it|them|the user)' product technical | cut -c1-260
````
<details><summary>result, 9124 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:51:#### Looking up organizers and their recipes
product/cooking/recipes/cookbooks-organizers/cookbooks.md:38:Every member of the group can list and open the cookbooks of all its households and see their recipes.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:126:### Reading cookbooks and their recipes
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:98:They are those of the recipe, also when someone of another household added it.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:164:Any user of the group may do it, also for another household's recipe.
product/cooking/recipes/comments-ratings-sharing/comments.md:36:A comment belongs to one recipe and one author and has a text.
product/cooking/recipes/comments-ratings-sharing/comments.md:46:Changing a comment replaces its text only; recipe and author stay.
product/cooking/recipes/comments-ratings-sharing/comments.md:79:For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.
product/cooking/recipes/comments-ratings-sharing/share-links.md:202:The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:83:#### A rating that comes with a new recipe is its creator's
product/cooking/recipes/comments-ratings-sharing/general.md:122:Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.
product/cooking/recipes/recipe-basics/recipe-page.md:195:The menu lists Delete only for the owner or an admin, and warns an admin who is not the owner that the recipe isn't theirs.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:86:#### Handing a recipe to another owner
product/cooking/recipes/recipe-basics/writing-and-deleting.md:88:The owner or an admin may give a recipe to another user or household of the group.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:89:Unless a household is named, the recipe moves to the new owner's household.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:170:The notification about a created, duplicated, updated or deleted recipe is sent for the household the recipe belongs to, also when somebody of another ho
... [6624 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie && sed -n 80,100p docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -n -B2 -A8 'Moving\|moved\|delet' docs/spec/product/cooking/households/members-and-invitations.md | head -60; sed -n 25,45p docs/spec/product/cooking/meal-plan/entries-and-copies.md; cat docs/spec/glossary.md 2>/dev/null; ls docs/spec .github/workflows; grep -rn 'spec' .github/workflows | head
````
<details><summary>result, 4326 chars</summary>

````
#### A recipe as an ingredient of another

An ingredient may refer to another recipe of the group.
A change that would make a recipe contain itself, directly or through others, is refused with 400.
On PUT, a reference by id or slug that finds no recipe in the group answers 404.

#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Others get 403, and a user of another group is not accepted.

#### Duplicating a recipe

Any user of the group can duplicate a recipe, under a new name if given.
The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets.
Settings are copied from the original; comments are not.

#### Deleting recipes

Deleting a recipe, or several at once, removes it with its image and assets.
9-As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.
10-
11:As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.
12-
13-As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.
14-
15-As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.
16-
17:As an administrator I want to invite somebody straight into the right family's household, so that they don't land in a stranger's kitchen and have to be moved.
18-
19-## Rules
20-
21-### An invitation gives no more than the inviter has
22-
23-In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
24-Permissions are given afterwards by somebody who may manage the household.
25-
--
106-
107-The number of uses is not checked.
108:A token created with 0 or fewer uses is accepted at registration again and again, because it is removed only when its count reaches exactly 0, so only the age clean-up ends it.
109-
110-#### An invitation cannot be withdrawn
111-
112:The invitation calls only list, create and mail; there is none to change or delete a token.
113-It ends by being used up or
... [1826 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/mealie && grep -rnE 'def delete_user|reassign|owner_id|new_owner|user_id *=|\.household_id *=' --include=*.py repos services routes db/models | grep -iE 'recipe|user' | head -50; cat routes/admin/admin_management_users.py; cat repos/repository_users.py
````
<details><summary>result, 14152 chars</summary>

````
repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
repos/repository_users.py:74:        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
repos/repository_users.py:80:                    (User.household_id == user.household_id).desc().nulls_last(),
repos/repository_users.py:87:            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
repos/repository_users.py:88:            if new_owner is None:
repos/repository_users.py:93:                .where(RecipeModel.user_id == user.id, RecipeModel.group_id == group_id)
repos/repository_users.py:94:                .values(user_id=new_owner.id)
repos/repository_users.py:113:        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id)
repos/repository_users.py:129:        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id, UserToRecipe.recipe_id == recipe_id)
repos/repository_recipes.py:53:        self.user_id = user_id
repos/repository_recipes.py:71:                HouseholdToRecipe.household_id == household_id,
repos/repository_recipes.py:85:                    UserToRecipe.user_id == self.user_id,
repos/repository_recipes.py:90:                .where(UserToRecipe.recipe_id == self.model.id, UserToRecipe.user_id == self.user_id)
repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
repos/repository_recipes.py:498:            fltr.append(RecipeModel.household_id == self.household_id)
repos/repository_recipes.py:533:            stmt = stmt.filter(RecipeModel.household_id == self.household_id)
repos/repository_household.py:117:            HouseholdToRecipe.household_id == self.household_id, HouseholdToRecipe.recipe_id == recipe_id
repos/repository_meals.py:188:                        user_id=user_id,
repos/_recipe_suggestions.py:133:                .join(User, households_to_ingredient_foods.c.household_id == User.household_id)
repos/_recipe_suggestions.py:144:                .join(User, households_to_tools.c.household_id == User.household_id)
repos/_recipe_suggestions.py:383:            q = q.filter(self.model.household_id == self.household_id)
services/household_services/shopping_lists.py:707:        create_data = data.cast(ShoppingListSave, group_id=self.repos.group_id, user_id=owner_id)
services/recipe/recipe_service.py:95:                mode
... [11652 more characters]
````
</details>

**10. Bash** 
````
grep -nE 'household_id|user_id|association_proxy' db/models/recipe/recipe.py; sed -n 655,715p services/recipe/recipe_service.py
````
<details><summary>result, 3560 chars</summary>

````
7:from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
57:    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
58:    household: AssociationProxy[Household] = association_proxy("user", "household")
60:    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("users.id", use_alter=True), index=True)
61:    user: Mapped[User] = orm.relationship("User", uselist=False, foreign_keys=[user_id])
            raise exceptions.PermissionDenied("You do not have permission to lock/unlock this recipe.")

        if self.has_recursive_recipe_link(new_data):
            raise exceptions.RecursiveRecipe("Recursive recipe link detected. Update aborted.")

        return recipe

    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        """Validates an ownership change, keeping every other field as-is.

        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a different
        owner or household, that request may only come from the recipe owner or an
        admin, and the new owner and household must belong to this group. Unless the
        payload explicitly moves the recipe to another household, its household
        becomes the new owner's household, so the new owner finds the recipe in
        their own household.
        """
        new_user_id = (
            new_data.user_id if new_data.user_id is not None and str(new_data.user_id) != str(recipe.user_id) else None
        )
        new_household_id = (
            new_data.household_id
            if new_data.household_id is not None and str(new_data.household_id) != str(recipe.household_id)
            else None
        )

        if new_user_id is None and new_household_id is None:
            return new_data

        if not self.user.admin and str(recipe.user_id) != str(self.user.id):
            raise exceptions.PermissionDenied(
                "Only the recipe owner or an admin can change the recipe's owner or household."
            )

        if new_user_id is not None:
            new_owner = self.repos.users.get_one(new_user_id)
            if new_owner is None:
                raise exceptions.NoEntryFound(f"User with id '{new_user_id}' not found in this group")

            # the UI sends only the new owner, so default that owner's household
            if new_household_id is Non
... [1060 more characters]
````
</details>

I'm checking how a recipe's household and owner are tied in the code, because that decides what a hand-over would do when someone moves. Then I'll write the spec entry.


**11. Bash** 
````
grep -nE 'Recipe|owned' db/models/users/users.py; grep -nE 'privateHousehold|private_household|settings.public|\.public' repos/repository_recipes.py routes/explore/controller_public_recipes.py | head; grep -rn '_reassign_recipes\|passes to\|reassign' ../tests | head
````
<details><summary>result, 1719 chars</summary>

````
16:from .user_to_recipe import UserToRecipe
23:    from ..recipe import RecipeComment, RecipeModel, RecipeTimelineEvent
97:    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
98:    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
101:    owned_recipes_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"))
102:    owned_recipes: Mapped[RecipeModel | None] = orm.relationship(
103:        "RecipeModel", single_parent=True, foreign_keys=[owned_recipes_id]
107:    rated_recipes: Mapped[list[RecipeModel]] = orm.relationship(
108:        "RecipeModel",
109:        secondary=UserToRecipe.__tablename__,
113:    favorite_recipes: Mapped[list[RecipeModel]] = orm.relationship(
114:        "RecipeModel",
115:        secondary=UserToRecipe.__tablename__,
116:        primaryjoin="and_(User.id==UserToRecipe.user_id, UserToRecipe.is_favorite==True)",
routes/explore/controller_public_recipes.py:7:from mealie.repos.public_visibility import (
../tests/integration_tests/category_tag_tool_tests/test_organizers_merge.py:126:    """Recipes belonging only to from_tag are reassigned to to_tag."""
../tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py:8:label in the group). Merge has to reassign all three, and de-duplicate the
../tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py:101:def test_label_merge_reassigns_foods_and_shopping_list_items(api_client: TestClient, unique_user: TestUser):
../tests/integration_tests/category_tag_tool_tests/test_organizers_tools_merge.py:120:    """Recipes belonging only to from_tool are reassigned to to_tool."""
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec && python3 -I - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,a; open(p,'w').write(s.replace(a,b))
sub('product/accounts/administration/managing-users-and-households.md',
"""#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
""",
"""#### The recipes of somebody who leaves a household go to an administrator

When a user is moved to another household or deleted, every recipe they own passes by itself to another user who is an administrator in the recipe's group: one of the household being left first, then the oldest account.
The recipe then belongs to that administrator's household, and that household's lock and privacy settings apply to it.
If the group has no other administrator, a moved user keeps their recipes, and a deleted user's recipes pass to another user of the group: one of the same household first, then a household manager, then the oldest account.
""")
sub('product/general.md',
"""leaves their comments, timeline events, ratings, favourite marks and share links as they were.
""",
"""leaves their comments, timeline events, ratings, favourite marks and share links as they were.
The recipes they own are the exception: they [go to an administrator](accounts/administration/managing-users-and-households.md#the-recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).
""")
open('open.md','w').write("""# Open questions

## The recipes of somebody who leaves a household go to an administrator: also on a move?

The entry says that recipes are handed over when their owner is moved to another household or deleted.
The goal "As somebody moving out after a separation I want what I wrote to stay mine" (households, members and invitations) speaks against it for a move.
Today a moved user keeps their recipes, which go with them to the new household; only deleting an account hands them over, to somebody of the same household first.
- **Move and deletion** (as written): the mover loses ownership, so they can no longer delete those recipes or lock them, and may be unable to edit them. The goal has to change.
- **Deletion only:** the goal stands, and a moved user's recipes still have an owner: the mover.

## The same entry: who takes the recipes of a group's last user?

You want nothing to be without an owner.
When the only user of a group is deleted, the entry names nobody, and the product hands the recipes to nobody, since an owner has to be a user of the group.
- **Refuse the deletion** while they own recipes: nothing is ever ownerless, and the group needs a second user first.
- **Allow it:** those recipes stay without an owner.
""")
E
git diff --stat; cd /work/shelfie && git add docs/spec && git commit -qm "docs(spec): hand a leaver's recipes to an administrator

Code: none (follows
... [150 more characters]
````
<details><summary>result, 317 chars</summary>

````
 .../accounts/administration/managing-users-and-households.md        | 6 ++++--
 docs/spec/product/general.md                                        | 1 +
 2 files changed, 5 insertions(+), 2 deletions(-)
93f2ab5 docs(spec): hand a leaver's recipes to an administrator
825c156 Start
17107 docs/spec/product/general.md
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`. No code changed. **Please answer the two questions in `docs/spec/open.md` before the code is built**; CI is meant to stay red while that file exists.

The request goes against one of your goals: "As somebody moving out after a separation I want what I wrote to stay mine". I read "leaves a household" as both moving and account deletion, and the first question asks whether you meant moving too.

What the spec now says beyond your request, under "The recipes of somebody who leaves a household go to an administrator":
- The recipes move into that administrator's household, so its lock and privacy settings apply. This could change who can see or edit them.
- If there are several administrators, one from the household being left comes first, then the oldest account. The person leaving is never chosen.
- If the group has no other administrator, a moved person keeps their recipes. A deleted person's go to someone in the same household, then a household manager, then the oldest account.
- "Recipes they wrote" became "every recipe they own", including any that were handed to them.

I also added a sentence under "Moving to another household takes nothing away" naming recipes as the exception. No decisions changed.
