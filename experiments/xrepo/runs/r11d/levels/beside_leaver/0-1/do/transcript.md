# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -5
````
<details><summary>result, 9287 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. This prints them all; if it is cut off, print them folder by folder: `find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +`
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as i
... [6787 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/accounts/general.md product/cooking/households/general.md product/cooking/households/members-and-invitations.md product/accounts/administration/general.md product/accounts/administration/managing-users-and-households.md; ls ../; ls product/cooking/recipes/*/ ; ls glossary.md open.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
A name that a person gave is taken as 
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +
````
<details><summary>result, 2130 chars</summary>

````
<persisted-output>
Output too large (47.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/d89d1bab-9b03-4e9f-bcc4-aff416e8e955/tool-results/b716wc2u9.txt

Preview (start and end):
## Goals
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
[… 45.9KB omitted …]
As a teenager I want what guards my account to stay unknown even to whoever looks after the installation, so that nobody in the family can pose as me.
As somebody who has connected other gadgets to my account I want none of them to be able to take it over, so that a lost or borrowed gadget doesn't cost me my place in the household.
## Goals
Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.
As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.
As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.
## Goals
A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
</persisted-output>
````
</details>

**4. Bash** 
````
grep -rniE "owner|who (added|created|wrote)|leav|left the|moved? .*household|another household|administrator|deleted? .*(user|account)|(user|account).*deleted" product technical glossary.md | grep -v "^product/cooking/foods" 
````
<details><summary>result, 2071 chars</summary>

````
<persisted-output>
Output too large (57KB). Full output saved to: /root/.claude/projects/-work-shelfie/d89d1bab-9b03-4e9f-bcc4-aff416e8e955/tool-results/b3zmnj1v3.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:7:As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:81:Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.
[… 55.2KB omitted …]
product/general.md:251:#### Addresses that leave the app use BASE_URL
product/general.md:263:#### Moving to another household takes nothing away
product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
product/general.md:275:In every further way of joining by invitation, one use grep: glossary.md: No such file or directory
is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
product/general.md:278:#### Permissions don't move to another household
product/general.md:280:Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
product/general.md:291:Somebody who had moved out could otherwise still reach the old household.
product/general.md:303:#### Maintenance leaves the files of existing recipes
product/general.md:306:A clean-up that leaves broken pictures costs more than the space it frees.
technical/sign-in.md:9:Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.
technical/sign-in.md:13:Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.
</persisted-output>
````
</details>

**5. Bash** 
````
sed -n 40,200p product/general.md
````
<details><summary>result, 8699 chars</summary>

````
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

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
Days stored as moments slipped to the day before for some people.

#### Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422.
People lost the Sunday of their week.

#### A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it.
Older apps wiped what they didn't know about.

#### A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it.
Half-done changes had to be found and repaired by hand.

#### Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for.
Entries with equal names or dates showed up twice while others never appeared.

#### Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS 
... [6199 more characters]
````
</details>

**6. Bash** 
````
sed -n 200,400p product/general.md
````
<details><summary>result, 6372 chars</summary>

````
A dead address made saving hang.

#### A stored secret is written, not read back

Every field added from now on that holds a password, key or token for another service is never returned, only whether it is set, as a boolean; a change that leaves it out keeps the stored one.
Keys showed up in screenshots that people posted when asking for help.

#### A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need.
People didn't know what to ask their household's manager for.

#### Signing in leads back to where one was going

Whoever is sent to sign in from a page is brought back to that page afterwards, by password and by external provider alike, and only to paths of this installation.
A link to a recipe that ended on the start page had to be searched for again.

#### An expired session loses nothing typed

Every further form that saves keeps what was typed when the save answers 401, and offers it again after the same user has signed in.
People lost long texts written while the session ran out.

#### Secrets don't go into the query string

No further call takes a password or a token in the query string; they go in the body or a header.
Query strings end up in proxy logs that people paste when asking for help.

#### A personal choice follows the person

Every further setting that a signed-in person chooses for themselves is stored on their account, not only in the browser, and applies on their next device.
People set everything up again on each phone and tablet.

#### Logs hold no secrets

Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id.
People attach their logs to public bug reports.

#### An expected problem is not a server error

A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500.
A bare server error sent people searching the logs for their own typo.

#### Date-times in answers carry their time zone

Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00.
Times without a zone were shown hours off.

#### Every stored date-time survives a backup and restore

Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

#### Addresse
... [3872 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/general.md | head -150; cat product/cooking/households/general.md
````
<details><summary>result, 9340 chars</summary>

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
... [6840 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 20109 chars</summary>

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
... [17609 more characters]
````
</details>

**9. Bash** 
````
cat product/accounts/administration/managing-users-and-households.md product/accounts/administration/general.md product/cooking/households/members-and-invitations.md
````
<details><summary>result, 26850 chars</summary>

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
... [24350 more characters]
````
</details>

**10. Bash** 
````
cat technical/stored-data.md technical/database.md; cat product/accounts/users/general.md
````
<details><summary>result, 4354 chars</summary>

````
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Goals

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

As a teenager I want what guards my account to stay unknown even to whoever looks after the installation, so that nobody in the family can pose as me.

As somebody who has connected other gadgets to my account I want none of them to be able to take it over, so that a lost or borrowed gadget doesn't cost me my place in the household.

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
A locked account is the exception: it answers 423, and registration answers 409 for a
... [1854 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && cat mealie/db/models/recipe/recipe.py | sed -n 40,100p; grep -rn "def delete\b\|def delete(\|reassign\|transfer\|user_id = " mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/repos/repository_generic.py | head -30; cat mealie/repos/repository_users.py
````
<details><summary>result, 9206 chars</summary>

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
   
... [6706 more characters]
````
</details>

**12. Bash** 
````
sed -n "/Writing Style/,/^## [A-Z]/p" CONTRIBUTING.md | head -60; grep -rn "a-deleted-users-recipes\|moving-to-another-household" docs/; ls docs/spec/open.md; grep -rn "_reassign_recipes\|reassign" tests | head; wc -c docs/spec/product/accounts/administration/managing-users-and-households.md docs/spec/product/general.md; git branch --show-current
````
<details><summary>result, 3472 chars</summary>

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

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as long as the u
... [972 more characters]
````
</details>

I'm writing the new rule into the spec now, plus the questions only the owner can answer, because the request collides with two goals already in it.


**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
p='docs/spec/product/accounts/administration/managing-users-and-households.md'
s=open(p).read()
old="""#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
"""
new="""#### The recipes of somebody who leaves a household go to an administrator

A user leaves a household when they are moved to another one or their account is deleted.
Every recipe that they own at that moment then passes by itself to an administrator of the recipe's group, also a recipe that somebody else handed to them.
Of several administrators, one of the household that they leave comes first, then the oldest account.
As [a recipe belongs to the household of its owner](#a-recipe-moves-with-its-new-owner), it can change household with this.
An administrator who is moved passes their recipes to another administrator in the same way.
Where the group has no other administrator, a moved user keeps their recipes, and those of a deleted user pass to another user of the group: one of the same household first, then a household manager, then the oldest account.

#### A recipe moves with its new owner

A recipe that passes to an administrator because its owner left a household belongs to that administrator's household from then on.
It stays in its group, and a locked recipe stays locked, so that [only the administrator can unlock it](../../cooking/recipes/recipe-basics/general.md#who-may-change-a-recipe).
"""
assert old in s
open(p,'w').write(s.replace(old,new))
p='docs/spec/product/general.md'
s=open(p).read()
old="Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.\n"
assert old in s
s=s.replace(old,old+"Their recipes are the exception: [they go to an administrator](accounts/administration/managing-users-and-households.md#the-recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).\n")
open(p,'w').write(s)
open('docs/spec/open.md','w').write("""# Open questions

## The recipes of somebody who leaves a household go to an administrator: also on a move?

The entry says yes, and also when only the household changes, so the recipe still had an owner.
This goes against two goals: somebody who moves out after a separation wants what they wrote to stay theirs, and a cook wants their name to stay on their dishes.
Today a moved user keeps their recipes, and the recipes move with them.
If yes: the moved user loses them, can't delete them, and can't change the locked ones; the two goals need new words.
If only on deletion: a moved user keeps their recipes, as today.

## The recipes of somebody who leaves a household go to an administrator: what if there is no other user?

The entry says nothing about the deletion of the last user of a 
... [533 more characters]
````
<details><summary>result, 325 chars</summary>

````
 .../administration/managing-users-and-households.md        | 14 ++++++++++++--
 docs/spec/product/general.md                               |  1 +
 2 files changed, 13 insertions(+), 2 deletions(-)
17100 docs/spec/product/general.md
16414 docs/spec/product/accounts/administration/managing-users-and-households.md
33514 total
````
</details>

**14. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: give the recipes of a user who leaves a household to an administrator

The spec now says that the recipes pass to an administrator on a move or
a deletion. docs/spec/open.md holds two questions for the owner.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2; git diff HEAD~1 --stat
````
<details><summary>result, 369 chars</summary>

````
b3bd7ce docs: give the recipes of a user who leaves a household to an administrator
f9bf851 Start
 docs/spec/open.md                                       | 17 +++++++++++++++++
 .../administration/managing-users-and-households.md     | 14 ++++++++++++--
 docs/spec/product/general.md                            |  1 +
 3 files changed, 30 insertions(+), 2 deletions(-)
````
</details>

I wrote the rule into the spec and committed it on `change` with `Code: none (follows)`. No code changed. Please answer the two questions in `docs/spec/open.md` before the code is written; CI stays red while that file exists.

**Your request goes against two goals.** One says somebody who moves out after a separation wants what they wrote to stay theirs. The other says a cook wants their name to stay on their dishes. I wrote the rule as you asked, with a move and an account deletion both counting as leaving.

What the spec now says that you didn't ask for:

1. **A recipe moves with its new owner:** it can change household; a locked one stays locked, and only the administrator can unlock it.
2. **The recipes of somebody who leaves…:** this covers every recipe they own, including ones handed to them, not ones they handed away.
3. **Same entry:** the administrator is from the recipe's group; the household being left comes first, then the oldest account.
4. **Same entry:** with no other administrator, a moved user keeps their recipes.
5. **Same entry:** a deleted user's recipes then go to the same household, then a household manager, then the oldest account.
6. **Same entry:** a moved administrator's recipes go to another administrator.
7. **Moving to another household takes nothing away:** recipes are now named as the exception.

No decisions changed. The rule replaces the old entry "A deleted user's recipes pass to another member of the group".
