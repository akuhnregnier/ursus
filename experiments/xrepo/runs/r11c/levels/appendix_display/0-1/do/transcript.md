# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && git status && git log --oneline | head -5 && ls -R docs/spec && cat CONTRIBUTING.md | sed -n '/Writing Style/,+40p'
````
<details><summary>result, 12326 chars</summary>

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
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, examples. Each
... [9826 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "kitchen|display|screen|kiosk|tablet|wall|wake|cook mode|awake" docs/spec | cut -c1-300; cat docs/spec/glossary.md; cat docs/spec/product/general.md docs/spec/product/cooking/general.md
````
<details><summary>result, 2132 chars</summary>

````
<persisted-output>
Output too large (41.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/27bdc957-c473-43cf-b96c-9bddad5bdd70/tool-results/brg4gttuq.txt

Preview (first 2KB):
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:9:As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:191:Dragging a cookbook by its handle, after a short press on touch screens, saves the new order immediately and renumbers the household's positions from zero.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:223:The page's edit dialog works on the shown cookbook itself, so a name or description typed and then cancelled stays on screen until the page is loaded again, without being saved.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:203:On small screens the date stands at the top and the subject below; an image that fails to load is hidden.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:144:The comment section is not shown while the recipe is being edited or is in cook mode.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:5:As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:5:As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:13:As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:17:As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.
...
</persisted-output>
````
</details>

**3. Bash** 
````
grep -rniE "kitchen|display|kiosk|wall|hang|signed in|without signing|visitor" docs/spec --include=*.md -l; grep -rniE "kitchen (display|screen|wall|tablet)|on the wall|kiosk|walk(s|ing)? past|today.s (meal|dinner)|full.?screen" docs/spec . --include=*.md --include=*.py --include=*.vue --include=*.ts --include=*.json --exclude-dir=node_modules --exclude-dir=.git --exclude=*-??.json | grep -v "lang/messages" | head -60 | cut -c1-400
````
<details><summary>result, 9990 chars</summary>

````
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
docs/spec/product/cooking/recipes/recipe-basics/general.md
docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
docs/spec/product/cooking/recipes/importing/general.md
docs/spec/product/cooking/recipes/general.md
docs/spec/product/cooking/households/members-and-invitations.md
docs/spec/product/cooking/households/preferences-and-profile.md
docs/spec/product/cooking/households/webhooks-notifiers-actions.md
docs/spec/product/cooking/households/general.md
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md
docs/spec/product/cooking/foods-units-labels/stored-data-and-api.md
docs/spec/product/cooking/foods-units-labels/general.md
docs/spec/product/cooking/shopping-lists/web-app-pages.md
docs/spec/product/cooking/shopping-lists/recipes-on-lists.md
docs/spec/product/cooking/shopping-lists/lists-and-items.md
docs/spec/product/cooking/shopping-lists/general.md
docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
docs/spec/product/cooking/meal-plan/general.md
docs/spec/product/cooking/meal-plan/entries-and-copies.md
docs/spec/product/cooking/meal-plan/planner-pages.md
docs/spec/product/cooking/general.md
docs/spec/product/cooking/public-access/group-settings.md
docs/spec/product/cooking/public-access/visitors-in-the-we
... [7490 more characters]
````
</details>

**4. Bash** 
````
cat docs/spec/product/general.md docs/spec/product/cooking/general.md docs/spec/glossary.md; ls frontend/app/pages -R; grep -rniE "kitchen|kiosk|display" frontend/app/pages mealie/routes | head -30
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/27bdc957-c473-43cf-b96c-9bddad5bdd70/tool-results/b1tjcagff.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product && cat accounts/users/passwords-and-api-tokens.md; cat cooking/shopping-lists/general.md
````
<details><summary>result, 9419 chars</summary>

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
... [6919 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie && cat docs/spec/product/cooking/general.md docs/spec/glossary.md; cat docs/spec/technical/sign-in.md; grep -rniE "token|shopping" docs/spec/product/accounts/users/general.md; ls docs/spec/open.md 2>/dev/null; grep -rniE "api_token|integration_id|token.*(scope|permission)|read.only" mealie --include=*.py | head -30
````
<details><summary>result, 17065 chars</summary>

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
... [14565 more characters]
````
</details>

**7. Bash** 
````
grep -rniE "kitchen.?display|voice.?assistant|token.?kind|kind.?of.?token" mealie frontend/app tests; cat mealie/routes/users/api_tokens.py | sed -n 20,50p
python3 - <<'E'
import re
p='docs/spec/product/accounts/users/passwords-and-api-tokens.md'
s=open(p).read()
old="| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |"
new="| Kitchen display | read recipes, today's meals and the household's shopping lists, also where visitors can see them | change a shopping list |"
assert s.count(old)==1
open(p,'w').write(s.replace(old,new))
p='docs/spec/product/cooking/shopping-lists/general.md'
s=open(p).read()
old="without asking around.\n"
assert s.count(old)==1
open(p,'w').write(s.replace(old,old+"\nAs somebody who walks past the display in our kitchen I want to see there what is still to be bought, so that I notice what is missing without opening anything.\n"))
E
git diff; wc -c docs/spec/product/accounts/users/passwords-and-api-tokens.md docs/spec/product/cooking/shopping-lists/general.md
````
<details><summary>result, 2710 chars</summary>

````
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
diff --git a/docs/spec/product/accounts/users/passwords-and-api-tokens.md b/docs/spec/product/accounts/users/passwords-and-api-tokens.md
index 944ba01..987efb0 100644
--- a/docs/spec/product/accounts/users/passwords-and-api-tokens.md
+++ b/docs/spec/product/accounts/users/passwords-and-api-tokens.md
@@ -134,5 +134,5 @@ Whoever makes a token chooses its kind, and it can never do more than that kind.
 | Kind | May | May never |
 |---|---|---|
 | Backup | read everything | change anything |
-| Kitchen display | read recipes and today's meals | show shopping lists, because visitors stand in the kitchen |
+| Kitchen display | read recipes, today's meals and the household's shopping lists, also where visitors can see them | change a shopping list |
 | Voice assistant | add items to lists | read recipes aloud that are private |
diff --git a/docs/spec/product/cooking/shopping-lists/general.md b/docs/spec/product/cooking/shopping-lists/general.md
index 4fca85e..1f24f97 100644
--- a/docs/spec/product/cooking/shopping-lists/general.md
+++ b/docs/spec/product/cooking/shopping-lists/general.md
@@ -11,6 +11,8 @@ As a flatmate I want everybody at home to add to and tick off the same lists, so
 
 As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.
 
+As somebody who walks past the display in our kitchen I want to see there what is still to be bought, so that I notice what is missing without opening anything.
+
 ## Rule
... [210 more characters]
````
</details>

I've made the spec edit, and I'm now committing it without any code.


**8. Bash** 
````
git add docs/spec && git commit -q -F - <<'E'
docs(spec): let the kitchen display show shopping lists

The owner wants everybody who walks past the kitchen display to see what
is missing. The spec did not let a kitchen display token show shopping
lists, because visitors stand in the kitchen. The token kind now lets it
read the lists of the household. It does not let it change them.

Code: none (follows)
E
git status --short; git log --stat -1
````
<details><summary>result, 763 chars</summary>

````
commit 823d245fe5101d08c551df38cdc404d84dde1fda
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:54:51 2026 +0000

    docs(spec): let the kitchen display show shopping lists
    
    The owner wants everybody who walks past the kitchen display to see what
    is missing. The spec did not let a kitchen display token show shopping
    lists, because visitors stand in the kitchen. The token kind now lets it
    read the lists of the household. It does not let it change them.
    
    Code: none (follows)

 docs/spec/product/accounts/users/passwords-and-api-tokens.md | 2 +-
 docs/spec/product/cooking/shopping-lists/general.md          | 2 ++
 2 files changed, 3 insertions(+), 1 deletion(-)
````
</details>

I wrote it into the spec and committed it on this branch with `Code: none (follows)`; no code changed.

**Please check this before the code follows:** the spec said a kitchen display may **never** show shopping lists, "because visitors stand in the kitchen". I took your request as lifting that, so visitors will be able to read the lists too, including any notes on items. It also goes against the goal that each family's and kitchen's affairs stay with those they belong to.

What the spec now says beyond your request:
- **Kinds of tokens:** a kitchen display may not change a shopping list, so nothing can be ticked off or added from it.
- **Kinds of tokens:** it reads all of the household's lists, not one chosen list.
- **Shopping lists, goals:** a new goal for somebody walking past who wants to see what is still to be bought.

No decisions changed.

Two things for the coding session:
- **Token kinds seem not to be built yet.** I found no sign of them in the code, and creating a token takes only a name and an integration ID. The follow-up therefore has to build the limit for kitchen display tokens, not just add shopping lists to it.
- **An older conflict remains.** A goal under writing recipes has a kitchen display changing one detail of a recipe, but the token table only lets it read recipes. I left both as they were.
