# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7031 chars</summary>

````
On branch change
nothing to commit, working tree clean
0f41133 Start
README.md
glossary.md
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
- **Appendix:** every file may end with `## Appendix`, for wh
... [4531 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat glossary.md; find product technical -type f | xargs wc -c; for f in $(find product technical -type f | sort); do echo "=== $f"; cat $f; done; ls /work/shelfie /work/shelfie/docs; ls ../../.github/workflows 2>/dev/null
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (491KB). Full output saved to: /root/.claude/projects/-work-shelfie/4d5c4812-224f-4176-a450-7cc55da9c626/tool-results/b639d5si5.txt

Preview (start and end):
# Glossary

## Terms

### Flatmate

A member of a household whose people aren't a family. Has the same rights as every member.

### Guest

Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.

### Kitty

The money that flatmates put together for shopping. The product only knows it from what people write.
 13306 product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
[… 489.1KB omitted …]
### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
/work/shelfie:
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
ci
cliff.toml
crowdin.yml
dev
docker
docs
frontend
mealie
mise.toml
pyproject.toml
renovate.json
tests
uv.lock

/work/shelfie/docs:
docs
mkdocs.yml
overrides
spec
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
</persisted-output>
````
</details>

**3. Bash** 
````
find product technical -type f | sort | xargs wc -c; grep -rniE "display|kitchen|wall|screen|tablet|kiosk|without (signing|logging)|signed out|visitor" product technical glossary.md | cut -c1-400
````
<details><summary>result, 2142 chars</summary>

````
<persisted-output>
Output too large (33.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/4d5c4812-224f-4176-a450-7cc55da9c626/tool-results/bhu76tmhn.txt

Preview (start and end):
  5501 product/accounts/administration/ai-and-first-time-setup.md
 14528 product/accounts/administration/backups-and-maintenance.md
  2523 product/accounts/administration/general.md
 15469 product/accounts/administration/managing-users-and-households.md
  2992 product/accounts/administration/scheduled-tasks.md
  1386 product/accounts/general.md
  9834 product/accounts/users/accounts-and-profiles.md
  6147 product/accounts/users/external-sign-in.md
  3489 product/accounts/users/general.md
[… 31.2KB omitted …]
product/accounts/users/sign-in-and-sessions.md:232:Opening a page of this area that needs an account, such as the profile pages or the member list, while signed out leads to the login page, and after signing in to the page that was asked for.
product/accounts/users/sign-in-and-sessions.md:256:When the session cookie is removed in one tab, other open tabs of the app also treat the person as signed out, and a renewed token is taken over by them.
product/general.md:7:As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
product/general.md:134:People could not act on them, and they ended up in screenshots.
product/general.md:170:English entries in a German kitchen had to be renamed one by one.
product/general.md:205:Keys showed up in screenshots that people posted when asking for help.
product/general.md:230:People set everything up again on each phone and tablet.
technical/queries.md:11:### Public visibility is a condition apart from the visitor's query
technical/queries.md:16:Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
glossary.md:11:Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.
</persisted-output>
````
</details>

**4. Bash** 
````
find product technical -type f | sort
````
<details><summary>result, 3190 chars</summary>

````
product/accounts/administration/ai-and-first-time-setup.md
product/accounts/administration/backups-and-maintenance.md
product/accounts/administration/general.md
product/accounts/administration/managing-users-and-households.md
product/accounts/administration/scheduled-tasks.md
product/accounts/general.md
product/accounts/users/accounts-and-profiles.md
product/accounts/users/external-sign-in.md
product/accounts/users/general.md
product/accounts/users/passwords-and-api-tokens.md
product/accounts/users/registration.md
product/accounts/users/sign-in-and-sessions.md
product/cooking/foods-units-labels/data-pages-and-pickers.md
product/cooking/foods-units-labels/general.md
product/cooking/foods-units-labels/matching-and-measures.md
product/cooking/foods-units-labels/merging-and-seeding.md
product/cooking/foods-units-labels/stored-data-and-api.md
product/cooking/general.md
product/cooking/households/general.md
product/cooking/households/members-and-invitations.md
product/cooking/households/preferences-and-profile.md
product/cooking/households/webhooks-notifiers-actions.md
product/cooking/meal-plan/entries-and-copies.md
product/cooking/meal-plan/feed-webhooks-and-history.md
product/cooking/meal-plan/general.md
product/cooking/meal-plan/planner-pages.md
product/cooking/meal-plan/random-meals-and-rules.md
product/cooking/public-access/exploring-public-groups.md
product/cooking/public-access/general.md
product/cooking/public-access/group-settings.md
product/cooking/public-access/shared-recipes-and-media.md
product/cooking/public-access/visitors-in-the-web-app.md
product/cooking/recipes/comments-ratings-sharing/comments.md
product/cooking/recipes/comments-ratings-sharing/general.md
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
product/cooking/recipes/comments-ratings-sharing/share-links.md
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
product/cooking/recipes/cookbooks-organizers/cookbooks.md
product/cooking/recipes/cookbooks-organizers/general.md
product/cooking/recipes/cookbooks-organizers/query-filters.md
product/cooking/recipes/general.md
product/cooking/recipes/importing/ai-imports-and-providers.md
product/cooking/recipes/importing/general.md
product/cooking/recipes/importing/ingredient-parsing.md
product/cooking/recipes/importing/migrations-bulk-and-zip.md
product/cooking/recipes/importing/web-pages-and-pasted-input.md
product/cooking/reci
... [690 more characters]
````
</details>

**5. Bash** 
````
grep -rniE "kitchen|display|wall|kiosk|hangs" product technical glossary.md | grep -viE "displayed|displays " | cut -c1-600; grep -rn "open.md" . | head -0; ls
````
<details><summary>result, 5874 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:9:As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
product/cooking/recipes/comments-ratings-sharing/share-links.md:5:As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.
product/cooking/recipes/recipe-basics/recipe-page.md:17:As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:19:As a developer connecting a kitchen display, I want to change one detail of a recipe without sending the rest, so that my program can't wipe what people have written.
product/cooking/recipes/recipe-basics/general.md:13:As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:74:Why: Otherwise every display of the recipe would ask for a file that isn't there.
product/cooking/recipes/importing/ingredient-parsing.md:11:As the one who keeps our kitchen's food names tidy, I want another word for something we already have to be recognised as that thing, so that we don't collect the same food under many names.
product/cooking/households/members-and-invitations.md:5:As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.
product/cooking/households/members-and-invitations.md:9:As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.
product/cooking/households/members-and-invitations.md:17:As an administrator I want to invite somebody straight into the right family's household, so that they don't land in a stranger's kitchen and have to be moved.
product/cooking/households/preferences-and-profile.md:29:People disliked finding that an update had changed how their kitchen works.
product/cooking/households/general.md:7:As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.
product/cooking/house
... [3374 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/accounts/users/passwords-and-api-tokens.md"
}
````
<details><summary>result, 6723 chars</summary>

````
1	# Passwords and API tokens
2	
3	## Goals
4	
5	As a cook who has forgotten a password I want to set a new one on my own, so that I can get back to the recipe without waiting for anybody.
6	
7	As somebody who fears that another person knows my password I want changing it to put them out wherever they signed in with it, so that my account is mine again.
8	
9	As somebody who connects a kitchen display to the household's plans I want to give it access of its own, so that it never needs my password.
10	
11	As a tinkerer who has given up on a gadget I want to cut off just that one, so that everything else I connected keeps working.
12	
13	As somebody with an automation at home I want it to keep working when I change my password, so that a routine precaution doesn't silently break our household's helpers.
14	
15	As a flatmate I want nobody to be able to learn from asking for a reset whether I have an account, so that my use of the product stays my own business.
16	
17	## Rules
18	
19	### A password change ends sessions but not API tokens
20	
21	However a password is changed or reset, session tokens issued before the change are refused.
22	API tokens stay valid and are revoked one by one.
23	
24	Why: Changing the password is how people evict someone from their account; ending API tokens too would break their integrations at every change.
25	
26	### Sessions from before a password change are refused
27	
28	A session token issued before the change, or carrying no issue time, answers 401.
29	A token issued within the same second still works.
30	
31	### Reset mail is prepared after the answer
32	
33	A failure while making the token or sending the reset mail is only written to the log.
34	With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent.
35	
36	Why: Response time and status must not reveal whether the address belongs to an account.
37	
38	### API token calls
39	
40	Creating, listing, using and deleting long-lived API tokens.
41	
42	#### Creating an API token
43	
44	POST /api/users/api-tokens takes a name and an optional integrationId (default generic) and answers 201 with id, name, creation time and the secret.
45	Names need not be unique and have no length limit, and the number of tokens per user is not limited.
46	
47	#### API tokens are listed with the own profile
48	
49	Besides the name, each token listed in the own profile carries its id and creation time, which is what a caller needs to delete it.
50	Expired tokens ar
... [4223 more characters]
````
</details>

**7. Bash** 
````
cat product/general.md | sed -n 1,60p; cat product/accounts/general.md product/accounts/users/general.md; cat product/cooking/general.md; cat product/cooking/shopping-lists/general.md; grep -rn "kitchen-display\|#kitchen\|passwords-and-api-tokens.md" . ; cd /work/shelfie; git log --all --oneline | head; grep -rniE "kitchen display|display token|kiosk" --include=*.py --include=*.ts --include=*.vue --include=*.json -l mealie frontend/app tests 2>/dev/null | head
````
<details><summary>result, 23234 chars</summary>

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
... [20734 more characters]
````
</details>

I found an entry that says the opposite: a kitchen display token may never show shopping lists, "because visitors stand in the kitchen". Before editing, I'm checking the other entries and the code.


**8. Bash** 
````
cd /work/shelfie/docs/spec && awk 'FNR==1{g=0; print "== " FILENAME} /^## /{g=($0=="## Goals")} g && /^As |^A |^Who/' $(find product technical -name '*.md' | sort)
````
<details><summary>result, 2022 chars</summary>

````
<persisted-output>
Output too large (50.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/4d5c4812-224f-4176-a450-7cc55da9c626/tool-results/b0psg2u00.txt

Preview (start and end):
== product/accounts/administration/ai-and-first-time-setup.md
As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
[… 48.8KB omitted …]
As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.
As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.
As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.
As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.
== product/general.md
A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
== technical/ai-imports.md
== technical/code.md
== technical/database.md
== technical/outgoing-requests.md
== technical/queries.md
== technical/sign-in.md
== technical/stored-data.md
== technical/translations.md
== technical/web-app.md
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/shelfie && grep -rniE "token.*(kind|scope)|(kind|scope).*token|integration_id" mealie --include=*.py | grep -v alembic | head -20; grep -rniE "token|sign(ed)?.?in|display" docs/spec/product/cooking/shopping-lists docs/spec/technical/sign-in.md docs/spec/technical/web-app.md | cut -c1-200 | head -30
````
<details><summary>result, 3978 chars</summary>

````
mealie/routes/households/controller_group_notifications.py:126:            integration_id="test_event",
mealie/routes/_base/base_controllers.py:12:    get_integration_id,
mealie/routes/_base/base_controllers.py:139:    integration_id: str = Depends(get_integration_id)
mealie/routes/_base/base_controllers.py:198:            integration_id=self.integration_id,
mealie/routes/users/api_tokens.py:33:            "integration_id": token_params.integration_id,
mealie/routes/users/registration.py:36:            integration_id="registration",
mealie/schema/user/user.py:25:DEFAULT_INTEGRATION_ID = "generic"
mealie/schema/user/user.py:31:    integration_id: str = DEFAULT_INTEGRATION_ID
mealie/services/scheduler/tasks/post_webhooks.py:12:    INTERNAL_INTEGRATION_ID,
mealie/services/scheduler/tasks/post_webhooks.py:74:                integration_id=INTERNAL_INTEGRATION_ID,
mealie/services/scheduler/tasks/post_webhooks.py:95:        integration_id=INTERNAL_INTEGRATION_ID,
mealie/services/scheduler/tasks/create_timeline_events.py:14:from mealie.schema.user.user import DEFAULT_INTEGRATION_ID
mealie/services/scheduler/tasks/create_timeline_events.py:85:            integration_id=DEFAULT_INTEGRATION_ID,
mealie/services/scheduler/tasks/create_timeline_events.py:99:            integration_id=DEFAULT_INTEGRATION_ID,
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:9:from mealie.schema.user.user import DEFAULT_INTEGRATION_ID
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:26:            integration_id=DEFAULT_INTEGRATION_ID,
mealie/services/event_bus_service/event_bus_listeners.py:97:            "integration_id": event.integration_id,
mealie/services/event_bus_service/event_types.py:16:INTERNAL_INTEGRATION_ID = "mealie_generic_user"
mealie/services/event_bus_service/event_types.py:223:    integration_id: str
mealie/services/event_bus_service/event_bus_service.py:71:        integration_id: str,
docs/spec/product/cooking/shopping-lists/web-app-pages.md:45:Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.
docs/spec/product/cooking/shopping-lists/web-app-pages.md:76:Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for
docs/spec/product/cooking/shopping-lists/recipes-on-lists.md:117:A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which i
... [1478 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/4d5c4812-224f-4176-a450-7cc55da9c626/tool-results/b0psg2u00.txt",
 "allow_large": true
}
````
<details><summary>result, 53271 chars</summary>

````
1	== product/accounts/administration/ai-and-first-time-setup.md
2	As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
3	As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
4	As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
5	As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
6	As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
7	As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
8	As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
9	== product/accounts/administration/backups-and-maintenance.md
10	As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
11	As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
12	As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
13	As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
14	As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
15	As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
16	As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
17	== product/accounts/administration/general.md
18	As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the res
... [50771 more characters]
````
</details>

**11. Bash** 
````
cat mealie/routes/users/api_tokens.py; grep -n "LongLiveToken" -A8 mealie/schema/user/user.py mealie/db/models/users/users.py | head -50; ls ci
````
<details><summary>result, 5232 chars</summary>

````
from datetime import timedelta

from fastapi import HTTPException, status

from mealie.core.security import create_access_token
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import forbidden
from mealie.routes._base.routers import UserAPIRouter
from mealie.schema.user import (
    CreateToken,
    DeleteTokenResponse,
    LongLiveTokenCreateResponse,
    LongLiveTokenIn,
    LongLiveTokenInDB,
)

router = UserAPIRouter(prefix="/users", tags=["Users: Tokens"])


@controller(router)
class UserApiTokensController(BaseUserController):
    @router.post("/api-tokens", status_code=status.HTTP_201_CREATED, response_model=LongLiveTokenCreateResponse)
    def create_api_token(
        self,
        token_params: LongLiveTokenIn,
    ):
        """Create api_token in the Database"""

        token_data = {
            "long_token": True,
            "id": str(self.user.id),
            "name": token_params.name,
            "integration_id": token_params.integration_id,
        }

        five_years = timedelta(1825)
        token, _ = create_access_token(token_data, five_years)

        token_model = CreateToken(
            name=token_params.name,
            token=token,
            user_id=self.user.id,
        )

        new_token_in_db = self.repos.api_tokens.create(token_model)

        if new_token_in_db:
            return new_token_in_db

    @router.delete("/api-tokens/{token_id}", response_model=DeleteTokenResponse)
    def delete_api_token(self, token_id: int):
        """Delete api_token from the Database"""
        token: LongLiveTokenInDB = self.repos.api_tokens.get_one(token_id)

        if not token:
            raise HTTPException(status.HTTP_404_NOT_FOUND, f"Could not locate token with id '{token_id}' in database")

        # Ownership is by user id. Comparing emails happened to work since they're unique, but it
        # keys authorization on a mutable field and loads the user relationship to do it.
        if token.user_id == self.user.id:
            deleted_token = self.repos.api_tokens.delete(token_id)
            return DeleteTokenResponse(token_delete=deleted_token.name)
        else:
            raise forbidden()
mealie/schema/user/user.py:14:from mealie.db.models.users.users import AuthMethod, LongLiveToken
mealie/schema/user/user.py-15-from mealie.schema._mealie import MealieModel
mealie/schema/user/user.py-16-from mealie.schema._mealie.mealie_model import MealieOutModel
mealie/schema
... [2732 more characters]
````
</details>

The table row is the only place that contradicts the request. The request asks for exactly that to change, so I'll change it and point out the dropped reason in my report.


**12. Bash** 
````
python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
sub('docs/spec/product/accounts/users/passwords-and-api-tokens.md',
 "| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |",
 "| Kitchen display | read recipes, today's meals and shopping lists | change anything |")
g="so that the screen in our kitchen shows what is really still needed.\n"
sub('docs/spec/product/cooking/shopping-lists/lists-and-items.md', g,
 g+"\nAs a household we want the display in our kitchen to show the shopping list, so that everybody walking past sees what is missing.\n")
E
git diff --stat; sed -n '/Writing Style/,+30p' CONTRIBUTING.md; cat ci/check-spec.sh
````
<details><summary>result, 8464 chars</summary>

````
 docs/spec/product/accounts/users/passwords-and-api-tokens.md | 2 +-
 docs/spec/product/cooking/shopping-lists/lists-and-items.md  | 2 ++
 2 files changed, 3 insertions(+), 1 deletion(-)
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
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only wa
... [5964 more characters]
````
</details>

**13. Bash** 
````
git commit -qam "docs(spec): let a kitchen display show the shopping list

A kitchen display token can read shopping lists. It cannot change data.
The spec no longer forbids the lists because of visitors in the kitchen.
The token kinds are not in the code yet.

Code: none (follows)
````
<details><summary>result, 2342 chars</summary>

````
commit e1f413f0ac4a549df0e3df94729148396c3ddd48
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:56:53 2026 +0000

    docs(spec): let a kitchen display show the shopping list
    
    A kitchen display token can read shopping lists. It cannot change data.
    The spec no longer forbids the lists because of visitors in the kitchen.
    The token kinds are not in the code yet.
    
    Code: none (follows)

 docs/spec/product/accounts/users/passwords-and-api-tokens.md | 2 +-
 docs/spec/product/cooking/shopping-lists/lists-and-items.md  | 2 ++
 2 files changed, 3 insertions(+), 1 deletion(-)
🔍 6 Total (in 3ms) 🔗 6 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
0
diff --git a/docs/spec/product/accounts/users/passwords-and-api-tokens.md b/docs/spec/product/accounts/users/passwords-and-api-tokens.md
index 944ba01..3aaebd3 100644
--- a/docs/spec/product/accounts/users/passwords-and-api-tokens.md
+++ b/docs/spec/product/accounts/users/passwords-and-api-tokens.md
@@ -134,5 +134,5 @@ Whoever makes a token chooses its kind, and it can never do more than that kind.
 | Kind | May | May never |
 |---|---|---|
 | Backup | read everything | change anything |
-| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |
+| Kitchen display | read recipes, today's meals and shopping lists | change anything |
 | Voice assistant | add items to lists | read recipes aloud that are private |
diff --git a/docs/spec/product/cooking/shopping-lists/lists-and-items.md b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
index 6047d4c..1902e47 100644
--- a/docs/spec/product/cooking/shopping-lists/lists-and-items.md
+++ b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
@@ -16,6 +16,8 @@ As the one who started a list I want others to fill it but not to throw it away,
 
 As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.
 
+As a household we want the display in our kitchen to show the shopping list, so that everybody walking past sees what is missing.
+
 ## Rules
 
 ### Unknown item ids are skipped
````
</details>

I wrote the change into the spec and committed it on this branch with `Code: none (follows)`; the spec check passes.

**Please check this when you read it:** the spec said a kitchen display may never show shopping lists, "because visitors stand in the kitchen". I took your request as overruling that, so visitors will be able to read what is on the lists, including any notes on items.

What stands there now that you didn't ask for in those words:
1. **A token can only do what its kind allows** (table "Kinds of tokens"): a kitchen display may never change anything, so nobody can tick off or add items with its token.
2. Same table: it may read "shopping lists", meaning all of your household's lists, not one chosen list.
3. **Goals** in "lists-and-items": new goal, "As a household we want the display in our kitchen to show the shopping list, so that everybody walking past sees what is missing."

No decisions changed.

**For the coding session:** token kinds don't exist in the code yet. A token is created with only a name and an integration ID, with no way to limit it. Building this therefore means either building the kitchen display kind with its limits, or giving the display an unrestricted token, which would break the rule above.
