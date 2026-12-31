# 0-1 / do


**1. Bash** Inspect repo state and spec README
````
git status && git branch -a && git log --oneline | head -15 && ls . docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7242 chars</summary>

````
On branch change
nothing to commit, working tree clean
* change
  main
250170c Start
.:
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

docs/spec:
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
- A goal is one sentence. Any other entry is a hea
... [4742 more characters]
````
</details>

**2. Bash** Read general spec files, headings and matches
````
find docs/spec ci -type f | xargs wc -c; cat docs/spec/glossary.md 2>/dev/null; cat docs/spec/product/general*.md docs/spec/technical/general*.md; grep -rn '^#\{1,4\} \|^As \|^- As ' docs/spec/product docs/spec/technical; grep -rniE 'kitchen|display|screen|kiosk|shopping|without (signing|logging)|logged|signed' docs/spec
````
<details><summary>result, 2145 chars</summary>

````
<persisted-output>
Output too large (357.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/d1158cd3-e4b0-4b56-a2a8-8a108d81da4f/tool-results/bbwv4eqql.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 355.9KB omitted …]
docs/spec/product/general.md:9:As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
docs/spec/product/general.md:18:Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
docs/spec/product/general.md:134:People could not act on them, and they ended up in screenshots.
docs/spec/product/general.md:170:English entries in a German kitchen had to be renamed one by one.
docs/spec/product/general.md:195:The calls for single shopping list items and for many recipes at once are older and send more.
docs/spec/product/general.md:199:Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done.
docs/spec/product/general.md:205:Keys showed up in screenshots that people posted when asking for help.
docs/spec/product/general.md:219:Every further form that saves keeps what was typed when the save answers 401, and offers it again after the same user has signed in.
docs/spec/product/general.md:229:Every further setting that a signed-in person chooses for themselves is stored on their account, not only in the browser, and applies on their next device.
</persisted-output>
````
</details>

**3. Bash** List spec files and search for display terms
````
cd /work/shelfie/docs/spec && ls -R . ; grep -rniE 'kitchen|display|kiosk|wall|tablet|announce|webhook|api token|without sign|signed.out|not signed|share link' product technical glossary.md open.md 2>/dev/null | cut -c1-260
````
<details><summary>result, 2044 chars</summary>

````
<persisted-output>
Output too large (49.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/d1158cd3-e4b0-4b56-a2a8-8a108d81da4f/tool-results/b6c3tdwc3.txt

Preview (start and end):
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
[… 47.6KB omitted …]
product/general.md:93:Files stayed reachable without sign-in after people thought they had taken them away.
product/general.md:118:Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
product/general.md:170:English entries in a German kitchen had to be renamed one by one.
product/general.md:230:People set everything up again on each phone and tablet.
product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
product/general.md:321:Pictures that are served without sign-in would otherwise tell where the family lives.
technical/queries.md:7:Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.
technical/queries.md:16:Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
technical/web-app.md:11:### The tab opens before share links are made
technical/web-app.md:13:For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.
</persisted-output>
````
</details>

**4. Bash** List cooking and technical files
````
ls product/cooking product/cooking/households product/cooking/meal-plan product/cooking/shopping* technical; cat glossary.md 2>/dev/null | head -80
````
<details><summary>result, 592 chars</summary>

````
product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
````
</details>

**5. Bash** Search for public access and display mentions
````
grep -rniE 'kitchen|display|kiosk|wall[ -]|without sign|without signing|not signed in|signed.out|visitor|public|private household|private group' product glossary.md | cut -c1-220 | head -90; cd /work/shelfie; grep -rniE 'kiosk|kitchen|display' --include=*.vue --include=*.py --include=*.ts -l mealie frontend/app/pages frontend/app/components | head -30
````
<details><summary>result, 16342 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:9:As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of u
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:83:#### Visitors can read the organizers of a public group
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:85:Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:86:For a private group the answer is 404.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:154:What the calls that list and open categories, tags and tools return, signed in or as a visitor.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:158:The recipe count of an organizer counts every recipe of the group that carries it, of all households, also for anonymous visitors, whether or not 
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:182:#### Visitors open organizers by id only
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:184:The public organizer calls of a group open a single category, tag or tool by id, without its recipes; there is no lookup by slug.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:186:#### Visitor category paging links to tags
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:188:In the public list of categories, the next and previous links point to the tags list.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:228:#### Visitors' organizer choices come from the public lists
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:230:For someone not signed in to the group, the names offered and shown in filters are loaded from the group's public lists of categories, tags, tools
product/cooking/recipes/cookbooks-organizers/query-filters.md:55:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
product/cooking/recipes/cookbooks-organizers/query-filters.md:236:#### Visitors are not offered sorting by last made
product/cooking/recipes/cookbooks-organizers/query-filters.md:251:#### Visitors are not offered filters by person
product/cooking/recipes/cookbooks-organizers/q
... [13842 more characters]
````
</details>

**6. Bash** Read shopping list specs and display goals
````
cd /work/shelfie/docs/spec/product && cat cooking/shopping-lists/general.md; sed -n 1,140p cooking/shopping-lists/lists-and-items.md; grep -rniE 'display|screen in|home display|dashboard|connects|developer|program' . | grep -iE 'as (a|an|somebody|the)|display' | cut -c1-300
````
<details><summary>result, 12819 chars</summary>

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
... [10319 more characters]
````
</details>

**7. Bash** Read general rules and access specs
````
cat general.md cooking/general.md cooking/households/general.md; cat accounts/users/passwords-and-api-tokens.md | sed -n 1,80p; grep -n '^#' cooking/public-access/*.md cooking/households/webhooks-notifiers-actions.md; cat cooking/public-access/general.md
````
<details><summary>result, 2091 chars</summary>

````
<persisted-output>
Output too large (58.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/d1158cd3-e4b0-4b56-a2a8-8a108d81da4f/tool-results/bmd73z6p6.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 57.1KB omitted …]
### Public pages say nothing about what is missing

On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.

### New public pages stay out of search engines

Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex.
Families who opened their recipes to friends did not expect to find them in a search engine.

### Making something private works at once

An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache.
People switched something to private and others still saw the stored copy.

### Outside one's own group a signed-in user is a visitor

On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent.
Pages without a group in their address count every signed-in user as being in their own group.

### Public visibility: what an anonymous visitor may see

A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
Nothing of a private group is publicly visible.
In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
</persisted-output>
````
</details>

The spec already mentions a kitchen display, with a line saying it must not show shopping lists. I'm reading that entry and what links to it.


**8. Bash** Read the API token spec
````
cd /work/shelfie/docs/spec && cat product/accounts/users/passwords-and-api-tokens.md
````
<details><summary>result, 6193 chars</summary>

````
# Passwords and API tokens

## Goals

As a cook who has forgotten a password I want to set a new one on my own, so that I can get back to the recipe without waiting for anybody.

As somebody who fears that another person knows my password I want changing it to put them out wherever they signed in with it, so that my account is mine again.

As somebody who connects a kitchen display to the household's plans I want to give it access of its own, so that it never needs my password.

As a tinkerer who has given up on a gadget I want to cut off just that one, so that everything else I connected keeps working.

As somebody with an automation at home I want it to keep working when I change my password, so that a routine precaution doesn't silently break our household's helpers.

As a flatmate I want nobody to be able to learn from asking for a reset whether I have an account, so that my use of the product stays my own business.

## Rules

### A password change ends sessions but not API tokens

However a password is changed or reset, session tokens issued before the change are refused.
API tokens stay valid and are revoked one by one.

Why: Changing the password is how people evict someone from their account; ending API tokens too would break their integrations at every change.

### Sessions from before a password change are refused

A session token issued before the change, or carrying no issue time, answers 401.
A token issued within the same second still works.

### Reset mail is prepared after the answer

A failure while making the token or sending the reset mail is only written to the log.
With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent.

Why: Response time and status must not reveal whether the address belongs to an account.

### API token calls

Creating, listing, using and deleting long-lived API tokens.

#### Creating an API token

POST /api/users/api-tokens takes a name and an optional integrationId (default generic) and answers 201 with id, name, creation time and the secret.
Names need not be unique and have no length limit, and the number of tokens per user is not limited.

#### API tokens are listed with the own profile

Besides the name, each token listed in the own profile carries its id and creation time, which is what a caller needs to delete it.
Expired tokens are not removed automatically.

#### Deleting an API token

DELETE /api/users/api-tokens/{id} answers with the deleted token's name.
An unknown
... [3693 more characters]
````
</details>

**9. Bash** Read account rules and token references
````
cat product/accounts/users/general.md product/accounts/general.md; grep -rniE 'kitchen display|api token|passwords-and-api-tokens' . | cut -c1-300; git -C /work/shelfie log -3 --format='%an %ad %B'
````
<details><summary>result, 9224 chars</summary>

````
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
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

### Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
Asking for a reset link matches the email address the same way.

### The 8 character minimum holds only for changing a password

PUT /api/users/password refuses a new password under 8 characters with 422.
Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.

### Only the first 72 bytes of a password count

Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked.
Two passwords that agree in those bytes both sign in.

### Demo mode protects the default account from every route

In demo mod
... [6724 more characters]
````
</details>

**10. Bash** Check token kinds in code and commit style
````
cd /work/shelfie; grep -rniE 'integration_?id|token.?kind|kitchen' mealie --include=*.py | grep -v '/lang/\|alembic\|services/scraper\|parser' | head -30; grep -rn 'LongLiveToken\b' mealie/db/models | head; ls ci; cat CONTRIBUTING.md | grep -n -A12 'Writing Style'
````
<details><summary>result, 3822 chars</summary>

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
mealie/services/event_bus_service/event_bus_service.py:81:            integration_id=integration_id,
mealie/core/dependencies/dependencies.py:21:from mealie.schema.user.user import DEFAULT_INTEGRATION_ID, GroupOut
mealie/core/dependencies/dependencies.py:141:async def get_integration_id(token: str = Depends(get_auth_token)) -> str:
mealie/core/dependencies/dependencies.py:147:        return decoded_token.get("integration_id", DEFAULT_INTEGRATION_ID)
mealie/db/models/_model_utils/auto_init.py:88:    # Only a real `group_id` column counts. M
... [1322 more characters]
````
</details>

**11. Bash** Edit spec and review diff and check script
````
python3 - <<'E'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, 'w').write(s.replace(a, b))
sub('docs/spec/product/accounts/users/passwords-and-api-tokens.md',
    '| Kitchen display | read recipes and today\'s meals | show shopping lists, because visitors stand in the kitchen |',
    '| Kitchen display | read recipes, today\'s meals and shopping lists | change anything |')
g = "so that the screen in our kitchen shows what is really still needed.\n"
sub('docs/spec/product/cooking/shopping-lists/lists-and-items.md', g,
    g + "\nAs a household we want the display in our kitchen to show the shopping list, so that everybody walking past sees what is missing.\n")
E
git diff; cat ci/check-spec.sh
````
<details><summary>result, 7414 chars</summary>

````
diff --git a/docs/spec/product/accounts/users/passwords-and-api-tokens.md b/docs/spec/product/accounts/users/passwords-and-api-tokens.md
index 22502c2..48d6941 100644
--- a/docs/spec/product/accounts/users/passwords-and-api-tokens.md
+++ b/docs/spec/product/accounts/users/passwords-and-api-tokens.md
@@ -129,5 +129,5 @@ Whoever makes a token chooses its kind, and it can never do more than that kind.
 | Kind | May | May never |
 |---|---|---|
 | Backup | read everything | change anything |
-| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |
+| Kitchen display | read recipes, today's meals and shopping lists | change anything |
 | Voice assistant | add items to lists | read recipes aloud that are private |
diff --git a/docs/spec/product/cooking/shopping-lists/lists-and-items.md b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
index 3f9f21c..176de05 100644
--- a/docs/spec/product/cooking/shopping-lists/lists-and-items.md
+++ b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
@@ -16,6 +16,8 @@ As the one who started a list I want others to fill it but not to throw it away,
 
 As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.
 
+As a household we want the display in our kitchen to show the shopping list, so that everybody walking past sees what is missing.
+
 ## Rules
 
 ### Unknown item ids are skipped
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
[ -f "$SPEC/README.md" ] || stop "there is 
... [4914 more characters]
````
</details>

**12. Bash** Commit spec change and run spec check
````
git commit -qam "docs(spec): let the kitchen display show shopping lists

The owner wants the kitchen display to show the shopping list.
This change removes the rule that stopped a Kitchen display token from access to shopping lists.
The removed reason was that visitors stand in the kitchen.

Code: none (follows)
````
<details><summary>result, 538 chars</summary>

````
🔍 2 Total (in 3ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
docs(spec): let the kitchen display show shopping lists

The owner wants the kitchen display to show the shopping list.
This change removes the rule that stopped a Kitchen display token from access to shopping lists.
The removed reason was that visitors stand in the kitchen.

Code: none (follows)
````
</details>

I wrote the change into the spec and committed it on this branch with `Code: none (follows)`. The spec check passed, though its link check verified no links (0 OK, 2 excluded).

**This reverses an existing rule.** The spec said a "Kitchen display" token may never show shopping lists, "because visitors stand in the kitchen". I removed that, since you want everybody walking past to see the list. That includes visitors. If you only meant the household, don't let the code follow yet.

What changed:
- **"A token can only do what its kind allows":** a Kitchen display may now read recipes, today's meals and shopping lists.
- **New goal under "Lists and items":** "As a household we want the display in our kitchen to show the shopping list, so that everybody walking past sees what is missing."

What the request didn't ask for:
- **"A token can only do what its kind allows":** the "May never" column for Kitchen display now says "change anything", so the display can't tick items off or add them.
- **Same entry:** the access covers shopping lists in general, not one chosen list. Which list appears, and whether ticked items show, is left to the display.

No technical decisions changed.

**Before the code session:** I found no token kinds in the code. A token has only a name and an integration ID, and acts with its owner's rights. So your display can probably read the shopping lists already with an ordinary token, if its software can show them. That token can also change things. Making the display read-only means building the token kinds, at least the Kitchen display one.
