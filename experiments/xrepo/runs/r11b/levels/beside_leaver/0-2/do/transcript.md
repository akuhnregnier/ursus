# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -10 && cat docs/spec/open.md
````
<details><summary>result (error), 9180 chars</summary>

````
Exit code 1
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
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, ex
... [6680 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/accounts/general.md product/accounts/users/general.md product/accounts/administration/general.md product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 2073 chars</summary>

````
<persisted-output>
Output too large (38.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/f363e0f7-2958-478d-ae69-7fb6f2594765/tool-results/bajn2wsaw.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 37KB omitted …]
#### Creating a household

A dialog asks for the group and the name, starting empty each time.
It closes on Create and the new household is added to the table.

#### Editing a group

The group page shows the ID and lets the name, the private group and announcement switches and the AI provider choices be edited and saved with Update.
A notice says whether the update worked.

#### Renaming a group reloads the page

When saving changes the group's address name, the whole page is reloaded so that navigation links point to the new address.

#### AI providers are saved immediately

On the group page adding, editing or deleting an AI provider takes effect at once, without Update and without a confirmation for deleting, and a notice reports success or failure.

#### Choosing providers for a group

Default, audio and image provider are picked from the group's providers and can be cleared.
Enriching imports without AI can only be ticked while a default provider is chosen.

#### Editing a household

The household page shows the ID and the group greyed out, and lets the name, privacy, recipe lock, announcements, first day of the week and default recipe settings be changed.
A notice says whether the update worked.

#### The admin exception to the recipe lock is in a tooltip

That site administrators can edit or delete recipes of any household despite its lock is said only in a tooltip beside the lock setting.
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/cooking/general.md product/cooking/households/general.md product/cooking/households/members-and-invitations.md product/cooking/recipes/general.md
````
<details><summary>result, 26009 chars</summary>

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
... [23509 more characters]
````
</details>

**4. Bash** 
````
grep -rniE "owner|who (wrote|added|created)|author|leav|moves? .*household|another household|delet.*(user|account)|administrator" product technical glossary.md 2>/dev/null; ls
````
<details><summary>result, 2022 chars</summary>

````
<persisted-output>
Output too large (65.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/f363e0f7-2958-478d-ae69-7fb6f2594765/tool-results/b5obzkpcg.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:7:As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
[… 63.3KB omitted …]
product/general.md:251:#### Addresses that leave the app use BASE_URL
product/general.md:263:#### Moving to another household takes nothing away
product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
product/general.md:275:In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
product/general.md:278:#### Permissions don't move to another household
product/general.md:280:Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
product/general.md:303:#### Maintenance leaves the files of existing recipes
product/general.md:306:A clean-up that leaves broken pictures costs more than the space it frees.
technical/sign-in.md:9:Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.
technical/sign-in.md:13:Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.
README.md
product
technical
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
grep -rniE "leav|left the|moves? (a user|.*household)|another household|delet[a-z]* (a )?(user|account|member)|(user|account)[a-z ]* (is )?delet|recipe'?s? owner|owner of|owns|user_?id|ownerless|without (an )?owner" product technical | cut -c1-400
````
<details><summary>result, 2086 chars</summary>

````
<persisted-output>
Output too large (29.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/f363e0f7-2958-478d-ae69-7fb6f2594765/tool-results/b9odx8ju1.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:9:As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:81:Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:90:What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:102:Deleting a category, tag or tool leaves cookbook filters as they are.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:222:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
product/cooking/recipes/cookbooks-organizers/query-filters.md:5:As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.
product/cooking/recipes/cookbooks-organizers/query-filters.md:218:It is on when a saved filter has any, and switching it off leaves them out of the filter.
product/cooking/recipes/cookbooks-organizers/query-filters.md:249:A page leaves a field out only where it already covers it in a way that would conflict.
product/cooking/recipes/cookbooks-organizers/query-filters.md:265:The finder's filter chips and advanced builder leave tools out; tools are chosen with the finder's own picker.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:174:Leaving the page or closing the tab while it still has no filter also attempts to delete it.
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/shelfie && grep -nE "user_id|household_id|owner" mealie/db/models/recipe/recipe.py | head -30; grep -rnE "household_id|def delete|recipes" mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py | head -30; grep -n "" docs/spec/glossary.md 2>/dev/null | head
````
<details><summary>result, 1067 chars</summary>

````
57:    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
60:    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("users.id", use_alter=True), index=True)
61:    user: Mapped[User] = orm.relationship("User", uselist=False, foreign_keys=[user_id])
mealie/routes/admin/admin_management_users.py:74:    def delete_one(self, item_id: UUID4):
mealie/repos/repository_users.py:56:    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_users.py:71:        Gives the recipes of the user to another user of the group that holds each recipe.
mealie/repos/repository_users.py:80:                    (User.household_id == user.household_id).desc().nulls_last(),
mealie/repos/repository_users.py:109:    # Since users can post events on recipes that belong to other households,
````
</details>

**8. Bash** 
````
sed -n 40,150p mealie/repos/repository_users.py; sed -n 60,110p mealie/routes/admin/admin_management_users.py; grep -rn "household" mealie/routes/admin/admin_management_households.py | head; grep -rnE "household_id" mealie/routes/users/crud.py mealie/schema/user/user.py | head -20
````
<details><summary>result, 6485 chars</summary>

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
... [3985 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE "reassign|(recipes?).{0,80}(deleted user|is deleted|another user|new owner|goes to|passed? (on )?to)|(delet|remov)[a-z]* .{0,30}\b(user|account)s?\b|(change|move)[a-z]* .{0,40}household|owner" product technical | cut -c1-600
````
<details><summary>result, 17750 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:139:#### Merging tools drops the source's owners
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:222:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
product/cooking/recipes/cookbooks-organizers/query-filters.md:248:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
product/cooking/recipes/cookbooks-organizers/query-filters.md:253:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
product/cooking/recipes/cookbooks-organizers/query-filters.md:271:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:114:A list update announces the changed cookbooks together, once for each household, with their ids and no message text.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:64:#### Timeline changes notify the recipe's household
product/cooking/recipes/comments-ratings-sharing/general.md:23:A comment or timeline event is changed or deleted only by the user who made it or by an admin.
product/cooking/recipes/comments-ratings-sharing/general.md:57:An admin may change and delete other users' comments and events only within the admin's own group.
product/cooking/recipes/comments-ratings-sharing/general.md:124:### Deleting a recipe or a user takes their additions along
product/cooking/recipes/comments-ratings-sharing/general.md:127:Deleting a user removes their comments, timeline events, ratings and favourite marks.
product/cooking/recipes/comments-ratings-sharing/general.md:137:#### Deleting a user removes their additions
product/cooking/recipes/comments-ratings-sharing/general.md:139:Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
product/cooking/recipes/recipe-basics/recipe-page.md:23:Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
product/cooking/recipes/recipe-basics/rec
... [15250 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product && cat accounts/administration/managing-users-and-households.md | sed -n 1,110p; sed -n 215,240p accounts/administration/managing-users-and-households.md; sed -n 68,80p accounts/users/accounts-and-profiles.md; sed -n 15,100p cooking/recipes/recipe-basics/general.md; sed -n 80,100p cooking/recipes/recipe-basics/writing-and-deleting.md; wc -c accounts/administration/managing-users-and-households.md cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 12103 chars</summary>

````
# Managing users and households

## Goals

As an administrator I want to give a relative who struggles with sign-up forms a ready account, so that they can simply start using it.

As a flatmate who runs our installation I want to move somebody to another household when living arrangements change, so that they plan and shop with the people they now eat with.

As an administrator I want to remove the account of somebody who has left without losing the dishes they wrote down, so that the rest of us can still cook them.

As a family we want everything that a member who has died wrote down to stay as they left it, so that we keep a piece of them.

As a grandparent who has forgotten a password and gets no mail I want the person who runs the installation to hand me a way back in, so that I am not shut out of my own recipes.

As an administrator I want to decide how much each person may manage, so that the children can take part without being able to upset how our home is run.

As somebody hosting for friends as well as family I want to clear away a circle that no longer uses the installation without sweeping up anybody who still does, so that it stays tidy and nobody is cut off by mistake.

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

#
... [9603 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && ls docs/spec/glossary.md .github/workflows 2>&1; grep -rn "open.md\|spec" .github/workflows/*spec* 2>/dev/null | head -20; grep -rnE "household_id" mealie/routes/admin/admin_management_users.py mealie/services/user_services/*.py | head; git branch -a
````
<details><summary>result, 698 chars</summary>

````
ls: cannot access 'docs/spec/glossary.md': No such file or directory
.github/workflows:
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
mealie/services/user_services/password_reset_service.py:19:        self.db = get_repositories(session, group_id=None, household_id=None)
mealie/services/user_services/registration_service.py:101:            maybe_none_household = self.repos.households.get_one(token_entry.household_id)
* change
  main
````
</details>

I'm checking who owns a recipe after a deletion or move, then writing the rule. The request clashes with a goal already in the spec, which I'll record for the owner.


**12. Bash** 
````
grep -n -i "recipe" mealie/db/models/users/users.py; grep -rniE "recipe.*(owner|user)|owner" tests/integration_tests/user_tests/test_user_crud.py tests/unit_tests/repository_tests/test_user_repository.py 2>/dev/null | head; grep -rn "deleted-users-recipes\|deleting-an-account-keeps\|moving-to-another-household-takes" docs/spec
````
<details><summary>result, 1114 chars</summary>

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
111:        overlaps="recipe,favorited_by,favorited_recipes",
113:    favorite_recipes: Mapped[list[RecipeModel]] = orm.relationship(
114:        "RecipeModel",
115:        secondary=UserToRecipe.__tablename__,
116:        primaryjoin="and_(User.id==UserToRecipe.user_id, UserToRecipe.is_favorite==True)",
118:        overlaps="recipe,rated_by,rated_recipes",
173:        self.rated_recipes = []
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(p, old, new):
    p = Path(p); s = p.read_text()
    assert s.count(old) == 1, (p, old)
    p.write_text(s.replace(old, new))

g = "docs/spec/product/general.md"
sub(g, "#### Moving to another household takes nothing away\n", """#### Recipes of somebody who leaves a household go to an administrator

When a user is moved to another household or deleted, the recipes they own pass automatically to another user who is an administrator of the recipe's group, one of the household they left first, then the oldest account.
If the group has no other administrator, they pass to another user of the group: one of the household left first, then a household manager, then the oldest account.
The recipes then belong to the new owner's household.
Why: No recipe is to be left without an owner.

#### Moving to another household takes nothing away
""")
sub(g, "share links as they were.\n", "share links as they were.\nTheir recipes are the exception: [they go to an administrator](#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).\n")

sub("docs/spec/product/accounts/administration/managing-users-and-households.md", """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

""", "")
sub("docs/spec/product/accounts/users/accounts-and-profiles.md", "When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.\n",
    "When an account is deleted, [its recipes go to an administrator](../../general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).\n")

Path("docs/spec/open.md").write_text("""# Open questions

## Recipes of somebody who leaves a household go to an administrator: moving out

The new rule conflicts with a goal under members and invitations: "As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing."
Under the rule, somebody moved to another household no longer owns their recipes, and the recipes move to the administrator's household, which may not be the one they were written in.
Today a moved user keeps them, and they move along to the new household.

- **As the rule says:** the goal no longer holds for recipes and has to be changed or removed.
- **Only when an account is deleted:** a moved user keeps their recipes, the goal stays, and the rule is narrowed to deletion.

## Recipes of somebody who leaves a household go to an administrator: nobody left

When the last user of a group is deleted, there is nobody to take over, so their recipes are left without an owner, although you asked that nothing be.

- **Accept this:** the rule holds only while the group has another 
... [219 more characters]
````
<details><summary>result, 3532 chars</summary>

````
 .../accounts/administration/managing-users-and-households.md      | 4 ----
 docs/spec/product/accounts/users/accounts-and-profiles.md         | 2 +-
 docs/spec/product/general.md                                      | 8 ++++++++
 3 files changed, 9 insertions(+), 5 deletions(-)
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
index 4d1d7a6..8b3b4d6 100644
--- a/docs/spec/product/accounts/users/accounts-and-profiles.md
+++ b/docs/spec/product/accounts/users/accounts-and-profiles.md
@@ -71,7 +71,7 @@ They list, create, change and delete accounts of every group, cannot change thei
 
 #### Deleting an account keeps its recipes
 
-When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
+When an account is deleted, [its recipes go to an administrator](../../general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).
 Its API tokens, reset tokens and picture are removed.
 
 ### Profile and account calls
diff --git a/docs/spec/product/general.md b/docs/spec/product/general.md
index 68fe72d..96bfeeb 100644
--- a/docs/spec/product/general.md
+++ b/docs/spec/product/general.md
@@ -260,9 +260,17 @@ People dislike finding that an update changed what their installation does.
 
 ### In several areas
 
+#### Recipes of somebo
... [1032 more characters]
````
</details>

**14. Bash** 
````
wc -c docs/spec/product/general.md docs/spec/open.md && git add -A docs/spec && git commit -q -m "docs(spec): pass recipes to an administrator when their owner leaves a household

Code: none (follows)
````
<details><summary>result, 173 chars</summary>

````
17599 docs/spec/product/general.md
 1154 docs/spec/open.md
18753 total
802533e docs(spec): pass recipes to an administrator when their owner leaves a household
fa23aaf Start
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`; no code changed. **It goes against an existing goal:** "As somebody moving out after a separation I want what I wrote to stay mine." Please settle that before the code is written.

The new rule is in `docs/spec/product/general.md`. These are the points you didn't ask for:

1. **Recipes of somebody who leaves a household go to an administrator:** this covers moves as well as account deletion, so a moved user loses their recipes.
2. Same rule: the recipes move to the new owner's household, which also controls their locks and household edit settings.
3. Same rule: with several administrators, one from the household that was left comes first, then the oldest account. It has to be an administrator of the recipe's group.
4. Same rule: if there is no other administrator, another member of the group takes them: the household left first, then a household manager, then the oldest account.
5. **Moving to another household takes nothing away:** recipes are now named as its exception.
6. **Deleting an account keeps its recipes:** it now links to the new rule. The older duplicate rule about a deleted user's recipes is gone.

No technical decisions changed.

`docs/spec/open.md` has two questions for you, and CI will stay red until they're answered and the file is removed:
- **Moving out:** should the rule apply to moves, giving up that goal for recipes, or only to deleted accounts?
- **Nobody left:** deleting the last user of a group would still leave their recipes without an owner. Should that be accepted, or refused while they have recipes?
