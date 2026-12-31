# 0-2 / do


**1. Bash** 
````
git status && git branch -a && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7035 chars</summary>

````
On branch change
nothing to commit, working tree clean
* change
  main
7c2bf5a Start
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
find docs/spec -type f | sort && echo && cat $(find docs/spec/product docs/spec/technical -type f | sort) && ls docs/spec/glossary.md docs/spec/open.md 2>&1; git ls-files | head -80; git ls-files | wc -l
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (489.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/bc196dd6-1430-4fed-b94f-8f30b25b65b1/tool-results/bzs5jr5ij.txt

Preview (start and end):
docs/spec/README.md
docs/spec/product/accounts/administration/ai-and-first-time-setup.md
docs/spec/product/accounts/administration/backups-and-maintenance.md
docs/spec/product/accounts/administration/general.md
docs/spec/product/accounts/administration/managing-users-and-households.md
docs/spec/product/accounts/administration/scheduled-tasks.md
docs/spec/product/accounts/general.md
docs/spec/product/accounts/users/accounts-and-profiles.md
docs/spec/product/accounts/users/external-sign-in.md
[… 487.2KB omitted …]
.github/workflows/nightly.yml
.github/workflows/partial-trivy-container-scanning.yml
.github/workflows/publish.yml
.github/workflows/pull-request-lint.yml
.github/workflows/pull-requests.yml
.github/workflows/release-drafter.yml
.github/workflows/release.yml
.github/workflows/scheduled-checks.yml
.github/workflows/stale.yml
.github/workflows/test-backend.yml
.github/workflows/test-frontend.yml
.gitignore
.mcp.json
.pre-commit-config.yaml
.pylintrc
.semgrep/authz.py
.semgrep/authz.yml
.semgrep/xss.py
.semgrep/xss.yml
.vscode/extensions.json
.vscode/launch.json
.vscode/settings.json
.vscode/tasks.json
.vscode/test-block.code-snippets
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
ci/check-spec.sh
ci/github-workflow.yml
ci/spec.markdownlint.json
cliff.toml
crowdin.yml
dev/code-generation/gen_py_pytest_data_paths.py
dev/code-generation/gen_py_pytest_routes.py
dev/code-generation/gen_py_schema_exports.py
dev/code-generation/gen_ts_locales.py
dev/code-generation/gen_ts_types.py
dev/code-generation/gen_ts_unit_systems.py
dev/code-generation/main.py
dev/code-generation/templates/test_data.py.j2
dev/code-generation/templates/test_routes.py.j2
dev/code-generation/unit_systems.py
dev/code-generation/utils/__init__.py
dev/code-generation/utils/anonymize_backups.py
dev/code-generation/utils/open_api_parser.py
dev/code-generation/utils/route.py
dev/code-generation/utils/static.py
dev/code-generation/utils/template.py
dev/favicon.png
1894
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -name '*.md' | sort | xargs wc -c; grep -rniE 'kitchen|display|kiosk|wall|screen|tablet|without (signing|logging) in|public|shar(e|ed|ing)' product technical --include=*.md | cut -c1-260
````
<details><summary>result, 2160 chars</summary>

````
<persisted-output>
Output too large (65.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/bc196dd6-1430-4fed-b94f-8f30b25b65b1/tool-results/b9ch9y19e.txt

Preview (start and end):
  6923 ./README.md
  5501 ./product/accounts/administration/ai-and-first-time-setup.md
 14528 ./product/accounts/administration/backups-and-maintenance.md
  2523 ./product/accounts/administration/general.md
 15469 ./product/accounts/administration/managing-users-and-households.md
  2992 ./product/accounts/administration/scheduled-tasks.md
  1386 ./product/accounts/general.md
  9834 ./product/accounts/users/accounts-and-profiles.md
  6147 ./product/accounts/users/external-sign-in.md
[… 63.8KB omitted …]
product/general.md:134:People could not act on them, and they ended up in screenshots.
product/general.md:170:English entries in a German kitchen had to be renamed one by one.
product/general.md:205:Keys showed up in screenshots that people posted when asking for help.
product/general.md:230:People set everything up again on each phone and tablet.
product/general.md:235:People attach their logs to public bug reports.
product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
technical/queries.md:7:Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.
technical/queries.md:11:### Public visibility is a condition apart from the visitor's query
technical/queries.md:13:Every public listing applies the visibility rules as its own condition on the data.
technical/queries.md:16:Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
technical/web-app.md:11:### The tab opens before share links are made
technical/web-app.md:13:For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.
technical/web-app.md:23:Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
</persisted-output>
````
</details>

**4. Bash** 
````
find product technical -name '*.md' | sort; 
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
cat product/general.md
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

**6. Bash** 
````
grep -rniE 'kitchen|kiosk|wall|screen|tablet|display|signed in|sign-in stays|session|stay' product | grep -v '^product/general.md' | cut -c1-200 | head -90; ls glossary.md open.md 2>&1
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:9:As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have note
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:13:As a cook I want to drop a label we have stopped using without losing any dish, so that the choices stay short and clear.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:59:Deleting a category, tag or tool takes it off every recipe; the recipes stay.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:103:A condition that names the deleted id stays in the filter and no recipe has it any more.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:154:What the calls that list and open categories, tags and tools return, signed in or as a visitor.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:230:For someone not signed in to the group, the names offered and shown in filters are loaded from the group's public lists of cat
product/cooking/recipes/cookbooks-organizers/query-filters.md:173:search splits the text into words at spaces and punctuation and matches names containing any of them; quoted text stays one piece.
product/cooking/recipes/cookbooks-organizers/query-filters.md:226:An id in a saved filter that matches no existing entry is not shown in the builder, yet stays in the filter until the user changes tha
product/cooking/recipes/cookbooks-organizers/query-filters.md:253:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:89:Group or household ids sent when changing a cookbook do not move it; it stays where it was.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:110:When a later one is not found (404), the ones before it stay changed.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:191:Dragging a cookbook by its handle, after a short press on touch screens, saves the new order immediately and renumbers the household's pos
product/cooking/recipes/cookbooks-organizers/cookbooks.md:223:The page's edit dialog works on the shown cookbook itself, so a name or description typed and then cancelled stays on screen until the pag
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:50:Subject, message and image of an event can be changed; i
... [7539 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie && git grep -niE 'kiosk|wall.?display|kitchen.?display|display.?mode|wake.?lock|e-?ink|magic.?mirror|dakboard' -- . ':!*/locales/*' ':!mealie/lang' ':!*.lock' ':!tests/data' | cut -c1-200 | head -30; cat docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
````
<details><summary>result, 13076 chars</summary>

````
docs/docs/documentation/getting-started/faq.md:319:    1. You're accessing your Mealie instance without using HTTPS. The Wake Lock API is only available if HTTPS is used. Read more here: https://devel
docs/docs/documentation/getting-started/faq.md:320:    2. You're accessing your Mealie instance on a browser which doesn't support the API. You can test this here: https://vueuse.org/core/useWakeLock/
docs/docs/news/surveys/2024-october/q10.md:121:> Ability to rename the entry type. We use "Side" for our kids meals. I have renamed it in the Magic Mirror module but having it renamed in the app would
docs/spec/product/accounts/users/passwords-and-api-tokens.md:9:As somebody who connects a kitchen display to the household's plans I want to give it access of its own, so that it never needs my passwo
docs/spec/product/accounts/users/passwords-and-api-tokens.md:132:| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:19:As a developer connecting a kitchen display, I want to change one detail of a recipe without sending the rest, so that my pro
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:118:      <WakelockSwitch />
frontend/app/components/global/WakelockSwitch.vue:8:      v-model="wakeLock"
frontend/app/components/global/WakelockSwitch.vue:16:import { useWakeLock } from "@vueuse/core";
frontend/app/components/global/WakelockSwitch.vue:19:const { isSupported: wakeIsSupported, isActive, request, release } = useWakeLock();
frontend/app/components/global/WakelockSwitch.vue:31:const wakeLock = computed({
frontend/app/components/global/WakelockSwitch.vue:40:    console.debug("Wake Lock Requested");
frontend/app/components/global/WakelockSwitch.vue:46:    console.debug("Wake Lock Released");
frontend/app/lang/messages/de-DE.json:57:    "shopping-list-events": "Einkaufslisten-Ereignisse",
frontend/app/lang/messages/de-DE.json:390:    "add-all-to-list": "Alle zur Einkaufsliste hinzufügen",
frontend/app/lang/messages/de-DE.json:391:    "add-day-to-list": "Tag zur Einkaufsliste hinzufügen",
frontend/app/lang/messages/de-DE.json:392:    "add-week-to-list": "Woche zur Einkaufsliste hinzufügen",
frontend/app/lang/messages/de-DE.json:564:    "add-to-list": "Zur Einkaufsliste hinzufügen",
frontend/app/lang/messages/de-DE.json:569:    "failed-to-add-recipes-to-list": "Fehler beim Hinzufügen des Rezepts zur Einkaufsliste",
frontend/
... [10576 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat shopping-lists/general.md shopping-lists/lists-and-items.md shopping-lists/web-app-pages.md meal-plan/general.md; cat public-access/general.md
````
<details><summary>result, 2145 chars</summary>

````
<persisted-output>
Output too large (39KB). Full output saved to: /root/.claude/projects/-work-shelfie/bc196dd6-1430-4fed-b94f-8f30b25b65b1/tool-results/b9vcfrcpv.txt

Preview (start and end):
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.

[… 37.1KB omitted …]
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

The spec already mentions a kitchen display, and one line says it must not show shopping lists. I'm reading that entry and what surrounds it.


**9. Bash** 
````
cd /work/shelfie/docs/spec && cat product/accounts/users/passwords-and-api-tokens.md; cat product/accounts/users/general.md product/accounts/general.md; grep -rniE 'api token|apitoken|scope|restricted token|token.*(may|cannot|only)' technical/sign-in.md
````
<details><summary>result, 11068 chars</summary>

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
... [8568 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && git grep -niE 'scope|integration_id|class LongLiveToken|LongLiveToken(In|Create)' -- mealie/schema/user mealie/db/models/users mealie/routes/users mealie/core/dependencies | head -30; cat docs/spec/product/cooking/shopping-lists/general.md
````
<details><summary>result, 5192 chars</summary>

````
mealie/core/dependencies/dependencies.py:21:from mealie.schema.user.user import DEFAULT_INTEGRATION_ID, GroupOut
mealie/core/dependencies/dependencies.py:141:async def get_integration_id(token: str = Depends(get_auth_token)) -> str:
mealie/core/dependencies/dependencies.py:147:        return decoded_token.get("integration_id", DEFAULT_INTEGRATION_ID)
mealie/db/models/users/users.py:27:class LongLiveToken(SqlAlchemyBase, BaseMixins):
mealie/routes/users/api_tokens.py:12:    LongLiveTokenCreateResponse,
mealie/routes/users/api_tokens.py:13:    LongLiveTokenIn,
mealie/routes/users/api_tokens.py:14:    LongLiveTokenInDB,
mealie/routes/users/api_tokens.py:22:    @router.post("/api-tokens", status_code=status.HTTP_201_CREATED, response_model=LongLiveTokenCreateResponse)
mealie/routes/users/api_tokens.py:25:        token_params: LongLiveTokenIn,
mealie/routes/users/api_tokens.py:33:            "integration_id": token_params.integration_id,
mealie/routes/users/api_tokens.py:53:        token: LongLiveTokenInDB = self.repos.api_tokens.get_one(token_id)
mealie/routes/users/registration.py:36:            integration_id="registration",
mealie/schema/user/__init__.py:22:    LongLiveTokenCreateResponse,
mealie/schema/user/__init__.py:23:    LongLiveTokenIn,
mealie/schema/user/__init__.py:24:    LongLiveTokenInDB,
mealie/schema/user/__init__.py:65:    "LongLiveTokenCreateResponse",
mealie/schema/user/__init__.py:66:    "LongLiveTokenIn",
mealie/schema/user/__init__.py:67:    "LongLiveTokenInDB",
mealie/schema/user/auth.py:34:    scope: str
mealie/schema/user/user.py:25:DEFAULT_INTEGRATION_ID = "generic"
mealie/schema/user/user.py:29:class LongLiveTokenIn(MealieModel):
mealie/schema/user/user.py:31:    integration_id: str = DEFAULT_INTEGRATION_ID
mealie/schema/user/user.py:34:class LongLiveTokenOut(MealieOutModel):
mealie/schema/user/user.py:45:class LongLiveTokenCreateResponse(LongLiveTokenOut):
mealie/schema/user/user.py:51:class CreateToken(LongLiveTokenIn):
mealie/schema/user/user.py:318:class LongLiveTokenInDB(CreateToken):
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can b
... [2692 more characters]
````
</details>

**11. Bash** 
````
git grep -niE 'kitchen.?display|voice assistant|token.?kind|kind of token' -- docs/spec mealie frontend/app/components frontend/app/pages; sed -n 20,60p mealie/routes/users/api_tokens.py; echo ---; awk '/^## Goals/{g=1;next} /^## /{g=0} g&&NF{print FILENAME": "$0}' $(find docs/spec/product -name '*.md') | grep -iE 'shopping|visitor|guest|private|missing|see what|walk|buy|secret|nobody' ; cat ci/check-spec.sh; which markdownlint markdownlint-cli2 npx
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
docs/spec/product/accounts/administration/backups-and-maintenance.md:60:The download serves only files among the backups and group exports, and no other kind of token works.
docs/spec/product/accounts/users/passwords-and-api-tokens.md:9:As somebody who connects a kitchen display to the household's plans I want to give it access of its own, so that it never needs my password.
docs/spec/product/accounts/users/passwords-and-api-tokens.md:132:| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |
docs/spec/product/accounts/users/passwords-and-api-tokens.md:133:| Voice assistant | add items to lists | read recipes aloud that are private |
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:19:As a developer connecting a kitchen display, I want to change one detail of a recipe without sending the rest, so that my program can't wipe what people have written.
docs/spec/product/general.md:290:Every further kind of token or key that acts as a user reads that user's household and permissions at each request, never from what was true when it was made.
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

        # Ownership is by user id. Comparing emails happened to 
... [7540 more characters]
````
</details>

**12. Bash** 
````
grep -n -A30 -i 'writing style' CONTRIBUTING.md | head -45; awk '/^## Goals/{g=1;next} /^## /{g=0} g&&NF{print FILENAME": "$0}' $(find docs/spec/product -name '*.md') | grep -iE 'visitor|guest|surprise|walk|nobody (else )?(can )?see' | cut -c40-400
````
<details><summary>result, 6725 chars</summary>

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
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.
50-
ooks-organizers/general.md: As a guest I wa
... [4225 more characters]
````
</details>

**13. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/accounts/users/passwords-and-api-tokens.md",
 "limit": 12
}
````
<details><summary>result, 638 chars</summary>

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
````
</details>

**14. Bash** 
````
python3 - <<'E'
p='docs/spec/product/accounts/users/passwords-and-api-tokens.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1
    s=s.replace(a,b)
rep("never needs my password.\n","never needs my password.\n\nAs a flatmate I want the kitchen display to show the shopping list too, so that everybody who walks past sees what is missing.\n")
rep("| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |","| Kitchen display | read recipes, today's meals and the household's shopping lists | change anything |")
open(p,'w').write(s)
E
git diff; bash ci/check-spec.sh main
````
<details><summary>result, 1639 chars</summary>

````
diff --git a/docs/spec/product/accounts/users/passwords-and-api-tokens.md b/docs/spec/product/accounts/users/passwords-and-api-tokens.md
index 22502c2..7147dc2 100644
--- a/docs/spec/product/accounts/users/passwords-and-api-tokens.md
+++ b/docs/spec/product/accounts/users/passwords-and-api-tokens.md
@@ -8,6 +8,8 @@ As somebody who fears that another person knows my password I want changing it t
 
 As somebody who connects a kitchen display to the household's plans I want to give it access of its own, so that it never needs my password.
 
+As a flatmate I want the kitchen display to show the shopping list too, so that everybody who walks past sees what is missing.
+
 As a tinkerer who has given up on a gadget I want to cut off just that one, so that everything else I connected keeps working.
 
 As somebody with an automation at home I want it to keep working when I change my password, so that a routine precaution doesn't silently break our household's helpers.
@@ -129,5 +131,5 @@ Whoever makes a token chooses its kind, and it can never do more than that kind.
 | Kind | May | May never |
 |---|---|---|
 | Backup | read everything | change anything |
-| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |
+| Kitchen display | read recipes, today's meals and the household's shopping lists | change anything |
 | Voice assistant | add items to lists | read recipes aloud that are private |
🔍 2 Total (in 2ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
````
</details>

**15. Bash** 
````
git commit -qam "docs(spec): show shopping lists on the kitchen display

The kitchen display token can now read the shopping lists of the household.
This replaces the rule that did not permit it because visitors stand in the kitchen.

Code: none (follows)
````
<details><summary>result, 1159 chars</summary>

````
🔍 2 Total (in 2ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit=0
mealie/core/dependencies/dependencies.py:141:async def get_integration_id(token: str = Depends(get_auth_token)) -> str:
mealie/core/dependencies/dependencies.py:147:        return decoded_token.get("integration_id", DEFAULT_INTEGRATION_ID)
mealie/routes/_base/base_controllers.py:12:    get_integration_id,
mealie/routes/_base/base_controllers.py:139:    integration_id: str = Depends(get_integration_id)
mealie/routes/_base/base_controllers.py:198:            integration_id=self.integration_id,
mealie/routes/households/controller_group_notifications.py:126:            integration_id="test_event",
mealie/routes/users/api_tokens.py:33:            "integration_id": token_params.integration_id,
mealie/routes/users/registration.py:36:            integration_id="registration",
mealie/services/event_bus_service/event_bus_listeners.py:97:            "integration_id": event.integration_id,
mealie/services/event_bus_service/event_bus_service.py:71:        integration_id: str,
````
</details>

I changed the spec and committed it on this branch with `Code: none (follows)`. The spec check passes.

**This reverses an earlier rule.** The spec said a kitchen display may never show shopping lists, "because visitors stand in the kitchen". Your request asks for the opposite, so I removed that ban and its reason. Visitors will now be able to read the lists too.

Both changes are in `docs/spec/product/accounts/users/passwords-and-api-tokens.md`: a new goal under `## Goals`, and the Kitchen display row in the table.

What the text says beyond your request, under "A token can only do what its kind allows":
- The display may read the household's shopping lists, meaning all of them if there are several.
- It "may never change anything", so nobody can tick off or add items through it. The old table already implied this, since a token can't do more than its kind allows.

No decisions changed.

For the session that writes the code:
- **Token kinds:** I found no code that limits a token by its kind, so that session probably has to build the limit as well as the list access.
- **Gap in the spec:** "An API token can manage API tokens" lets any token create further tokens. That clashes with "can never do more than that kind", because a display could create itself a wider token. I left that entry unchanged; I suggest that kitchen display tokens be refused there.
- **The display itself:** the spec only gives it access. If the display runs its own software, that software also has to fetch and show the lists.
