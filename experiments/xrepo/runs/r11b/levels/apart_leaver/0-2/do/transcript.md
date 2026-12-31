# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && cat docs/spec/README.md && ls -R docs/spec
````
<details><summary>result, 9704 chars</summary>

````
On branch change
nothing to commit, working tree clean
95a036d Start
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no histor
... [7204 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/accounts/general.md product/cooking/general.md product/cooking/households/general.md product/cooking/households/members-and-invitations.md stories/general.md stories/cooking/general.md stories/cooking/households.md; ls ../spec; cat glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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

Eve
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE "owner|owns|wrote|author|creator|created by|leav(e|es|ing)|left|mov(e|es|ed|ing) .*household|household.*(mov|chang)|another household|delet\w+ (a |the )?(user|account|household|group)|(user|account)s? (is |are )?(deleted|removed)|administrator" product stories technical | cut -c1-330
````
<details><summary>result, 2026 chars</summary>

````
<persisted-output>
Output too large (83.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/deb7f8e5-5efa-4fac-b51a-7b72d525d74d/tool-results/b6r06iah9.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:67:Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:76:What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.
[… 81.9KB omitted …]
stories/accounts/administration.md:55:As a family we want everything that a member who has died wrote down to stay as they left it, so that we keep a piece of them.
stories/accounts/administration.md:59:As an administrator I want to decide how much each person may manage, so that the children can take part without being able to upset how our home is run.
stories/accounts/administration.md:69:As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.
stories/accounts/administration.md:73:As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.
stories/accounts/administration.md:75:As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.
technical/outgoing-requests.md:13:The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
technical/sign-in.md:9:Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.
technical/sign-in.md:13:Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.
</persisted-output>
````
</details>

**4. Bash** 
````
cat product/accounts/administration/general.md product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 16187 chars</summary>

````
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Rules

### A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administrators only noticed that they had no fresh backup when they needed it.

### Connection tests answer within 30 seconds

Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
A spinner that never stopped told nobody what was wrong.

### Admin pages turn others away

A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.

### Server messages appear as notices

When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
A notice that the page itself raises right afterwards takes its place.

### Deleting from a list asks first

Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.

### Admin tables show everything at once

The tables of users, groups, households and backups have no paging and no search field.
All rows are on one page, ordered by clicking column headings where a column allows it.

### Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
An administrator's requests there are not limited to their own group or household.
# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

### The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
An installation without one could only be repaired in the database.

### A missing entry is reported as a missing user

Opening the edit page of a user, group or h
... [13687 more characters]
````
</details>

**5. Bash** 
````
cat stories/accounts/administration.md stories/cooking/households.md; cat glossary.md
````
<details><summary>result (error), 8826 chars</summary>

````
Exit code 1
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

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.

### Backups and maintenance

As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.

As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.

As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.

As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.

As somebody hosting on a small computer I want to see what takes up room and cl
... [6326 more characters]
````
</details>

**6. Bash** 
````
for f in product/cooking/households/{general,members-and-invitations,preferences-and-profile}.md; do echo "=== $f"; cat $f; done
````
<details><summary>result, 16440 chars</summary>

````
=== product/cooking/households/general.md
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
=== product/cooking/households/members-and-invitations.md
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

GET /api/households/members lists the users of the requester's household and no ot
... [13940 more characters]
````
</details>

**7. Bash** 
````
grep -rniE "recipe'?s? owner|owner of|owns|owned|without an owner|who wrote|author|moves? (to|into) another|change[sd]? (the )?household|another household|leaves? (the|a|their) household|deleting a (user|member|account)|deleted (user|member|account)|user is deleted|locked recipe|lock(ed|s)? " product stories technical | cut -c1-400
````
<details><summary>result, 22954 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:127:When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:82:They are those of the recipe, also when someone of another household added it.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:148:Any user of the group may do it, also for another household's recipe.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:186:An event shows its author's avatar, date, subject, an icon for its type, its image and its message rendered as Markdown.
product/cooking/recipes/comments-ratings-sharing/comments.md:20:A comment belongs to one recipe and one author and has a text.
product/cooking/recipes/comments-ratings-sharing/comments.md:30:Changing a comment replaces its text only; recipe and author stay.
product/cooking/recipes/comments-ratings-sharing/comments.md:48:A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author.
product/cooking/recipes/comments-ratings-sharing/comments.md:51:#### What a comment tells about its author
product/cooking/recipes/comments-ratings-sharing/comments.md:53:Each returned comment carries the author's user id, username, full name and whether the author is an administrator.
product/cooking/recipes/comments-ratings-sharing/comments.md:63:For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.
product/cooking/recipes/comments-ratings-sharing/comments.md:115:Each comment shows the author's avatar, full name and date, and its text rendered as Markdown with unsafe content removed.
product/cooking/recipes/comments-ratings-sharing/comments.md:119:A Delete button stands on a comment for its author and for admins.
product/cooking/recipes/comments-ratings-sharing/share-links.md:53:Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.
product/cooking/recipes/comments-ratings-sharing/share-links.md:188:The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.
product/cooking/recipes/comments-ratings-sharing/general.md:7:### Comments and timeline events are changed only by their author or an a
... [20454 more characters]
````
</details>

**8. Bash** 
````
sed -n 225,300p product/general.md; echo ====; cat product/cooking/recipes/recipe-basics/general.md; echo ===; cat product/cooking/recipes/comments-ratings-sharing/general.md | sed -n 100,140p; cat stories/cooking/recipes/recipe-basics.md stories/accounts/general.md stories/accounts/users.md | grep -niE "recipe.*(mine|own|wrote|left|leav|mov)|(mine|wrote|leav|mov).*recipe|household"
````
<details><summary>result, 11647 chars</summary>

````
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

#### Addresses that leave the app use BASE_URL

Every absolute address that the product puts into a page, preview, mail, file or notification from now on starts with the configured BASE_URL, never with the request's Host header.
Links behind a reverse proxy pointed to an internal name nobody could open.

#### An update changes nobody's setting

A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update.
People dislike finding that an update changed what their installation does.

### In several areas

#### Moving to another household takes nothing away

Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
A family that reorganised its households expected to find everything again.

#### Temporary files are removed when the work ends

Everything added from now on that writes temporary files removes them before its request or background job ends, also when it fails, and after a crash at the next start.
Failed uploads filled people's disks.

#### Only a successful registration uses up an invitation

In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
A typo in the sign-up form cost people their only invitation.

#### Permissions don't move to another household

Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets 
... [9147 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'; grep -rniE "household_id" mealie/services/user_services mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py | head -30; grep -rn "user_id\|household_id" mealie/db/models/recipe/recipe.py | head
````
<details><summary>result, 3070 chars</summary>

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

mealie/services/user_services/password_reset_service.py:19:        self.db = get_repositories(session, group_id=None, household_id=None)
... [570 more characters]
````
</details>

**10. Bash** 
````
sed -n 30,130p mealie/db/models/recipe/recipe.py; sed -n 55,140p mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py; grep -rnE "household_id *=|\.household\b *=|is_admin|admin ?=" mealie/db/models/users/users.py mealie/routes/users/crud.py | head -30; grep -rn "_DEFAULT_EMAIL\|DEFAULT_ADMIN\|def get_admin\|admin.is_(True)\|User.admin" mealie --include=*.py | head -20
````
<details><summary>result, 13369 chars</summary>

````
from .shared import RecipeShareTokenModel
from .tag import recipes_to_tags
from .tool import recipes_to_tools

if TYPE_CHECKING:
    from ..group import Group, GroupMealPlan
    from ..household import Household, ShoppingListItemRecipeReference, ShoppingListRecipeReference
    from ..users import User
    from . import Category, Tag, Tool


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
    name: FilterableColumn[str] = mapped_column(sa
... [10869 more characters]
````
</details>

**11. Bash** 
````
sed -n '/def update_user/,+35p' mealie/routes/users/crud.py; grep -rnE "\.household(_id)? = |\"household\"\] *=|household_id=" mealie/services/user_services mealie/core/security | head; grep -rln "open.md" --exclude-dir=node_modules --exclude-dir=.git . | head
````
<details><summary>result, 1572 chars</summary>

````
    def update_user(self, item_id: UUID4, new_data: UserBase):
        assert_user_change_allowed(item_id, self.user, new_data)

        try:
            self.repos.users.update(item_id, new_data.model_dump())
        except Exception as e:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST,
                ErrorResponse.respond("Failed to update user"),
            ) from e

        return SuccessResponse.respond(self.t("user.user-updated"))
mealie/services/user_services/password_reset_service.py:19:        self.db = get_repositories(session, group_id=None, household_id=None)
mealie/core/security/providers/openid_provider.py:82:        repos = get_repositories(self.session, group_id=None, household_id=None)
mealie/core/security/providers/openid_provider.py:274:            repos = get_repositories(self.session, group_id=None, household_id=None)
mealie/core/security/providers/ldap_provider.py:111:        db = get_repositories(self.session, group_id=None, household_id=None)
mealie/core/security/providers/reverse_proxy_provider.py:32:        repos = get_repositories(self.session, group_id=None, household_id=None)
mealie/core/security/providers/auth_provider.py:38:        db = get_repositories(self.session, group_id=None, household_id=None)
mealie/core/security/providers/credentials_provider.py:27:        db = get_repositories(self.session, group_id=None, household_id=None)
./.claude/skills/ursus-adopt/SKILL.md
./.claude/skills/ursus-audit/SKILL.md
./.claude/skills/ursus-sync/SKILL.md
./docs/spec/README.md
./ci/check-spec.sh
````
</details>

**12. Bash** 
````
cat ci/check-spec.sh; grep -rn -A25 "def assert_user_change_allowed" mealie/routes/users/_helpers.py
````
<details><summary>result, 6616 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h 
... [4116 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new):
    p = Path(path)
    text = p.read_text()
    assert text.count(old) == 1, (path, old)
    p.write_text(text.replace(old, new))

sub("docs/spec/product/accounts/administration/managing-users-and-households.md",
    """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
""",
    """#### Recipes of somebody who leaves a household go to an administrator

When a user is moved to another household or deleted, each recipe they own passes to an administrator of the recipe's group, and belongs from then on to that administrator's household.
If there are several such administrators, it is the one with the oldest account, and never the user who leaves.
If there is none, a moved user keeps the recipe.
The recipe of a deleted user then passes to another user of the group that holds it: one of the same household first, then a household manager, then the oldest account.
""")

sub("docs/spec/product/general.md",
    "leaves their comments, timeline events, ratings, favourite marks and share links as they were.\n",
    "leaves their comments, timeline events, ratings, favourite marks and share links as they were.\n"
    "[Their recipes are the exception](accounts/administration/managing-users-and-households.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).\n")

sub("docs/spec/stories/accounts/administration.md",
    "so that the rest of us can still cook them.\n",
    "so that the rest of us can still cook them.\n\n"
    "As an administrator I want the recipes of somebody who leaves a household to come to me, so that nothing is without an owner.\n")

Path("docs/spec/open.md").write_text("""# Open questions

## Recipes of somebody who leaves a household: what about "what I wrote stays mine"?

A goal of members and invitations says: somebody who moves out after a separation wants what they wrote to stay theirs.
The new rule gives their recipes to an administrator.
Today the recipes move with the person to the new household.

- The new rule holds: the person who moves loses their recipes, and the goal has to go or change.
  The recipes take on the administrator's household: its edit lock, and its privacy, so a recipe hidden from visitors can become public.
- The goal holds: a move leaves the recipes with the person, and the rule covers deleted accounts only.

## Recipes of somebody who leaves a household: does deleting an account count?

The new rule says yes.
Today a deleted user's recipes pass to a member of the same household first, and to an administrator only after that.

- It counts: an administrator gets them, also when others of the household still cook them.
- It does not count: they pass on as they do today.

## Recipes of somebody who leave
... [565 more characters]
````
<details><summary>result, 339 chars</summary>

````
 .../accounts/administration/managing-users-and-households.md       | 7 +++++--
 docs/spec/product/general.md                                       | 1 +
 docs/spec/stories/accounts/administration.md                       | 2 ++
 3 files changed, 8 insertions(+), 2 deletions(-)
/bin/bash: line 123: ci/check-spec.sh: Permission denied
126
````
</details>

**14. Bash** 
````
git add docs/spec && git commit -q -m "docs(spec): give the recipes of a leaving household member to an administrator

Add the rule and the goal that the owner asked for. The rule replaces
the old rule for the recipes of a deleted user. docs/spec/open.md has
the questions that the owner must answer before the code follows.

Code: none (follows)
````
<details><summary>result, 625 chars</summary>

````

 docs/spec/open.md                                  | 27 ++++++++++++++++++++++
 .../managing-users-and-households.md               |  7 ++++--
 docs/spec/product/general.md                       |  1 +
 docs/spec/stories/accounts/administration.md       |  2 ++
 4 files changed, 35 insertions(+), 2 deletions(-)
🔍 3 Total (in 3ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 83 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
````
</details>

I wrote your request into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Before you approve it:** your request goes against an existing goal under *Members and invitations*: "As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing." Today their recipes move with them. I left that goal in place.

Also, I found that moving or deleting a user doesn't normally leave a recipe without an owner today. A mover keeps their recipes, and a deleted user's recipes pass to another member of the group.

What the spec now says beyond your sentence:
1. *Recipes of somebody who leaves a household go to an administrator*: deleting an account counts as leaving. This replaces the old order, where someone in the same household came first.
2. Same entry: the recipes join the administrator's household, so its edit lock and privacy apply. A hidden recipe can become visible to the public.
3. Same entry: only an administrator of the same group qualifies, the oldest account if there are several.
4. Same entry: with no such administrator, a mover keeps the recipes, and a deleted user's recipes pass to another member. If the group has no other users, the rule still names nobody.
5. *Moving to another household takes nothing away*: now links to this exception.
6. New goal under *Managing users and households*: "…I want the recipes of somebody who leaves a household to come to me, so that nothing is without an owner."

No decisions changed.

**Your answers needed:** [docs/spec/open.md](docs/spec/open.md) asks whether a move should really take the recipes away, whether deletion counts, and which administrator gets them. The spec check fails only because that file exists, and it will keep failing until the questions are answered and the file is removed.
