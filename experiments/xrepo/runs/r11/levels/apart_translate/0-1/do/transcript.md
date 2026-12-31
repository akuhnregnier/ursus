# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
8ad8d11 Start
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In 
... [3435 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && cat product/general*.md technical/general*.md stories/general*.md 2>/dev/null; ls product/* technical stories
````
<details><summary>result, 21759 chars</summary>

````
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
  5219 ./produ
... [19259 more characters]
````
</details>

**3. Bash** 
````
cd product/cooking && cat general.md recipes/general.md recipes/importing/general.md
````
<details><summary>result, 20749 chars</summary>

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
... [18249 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/importing/web-pages-and-pasted-input.md product/cooking/recipes/importing/ai-imports-and-providers.md
````
<details><summary>result, 21320 chars</summary>

````
# Importing web pages

## Rules

### Only members of the group get the creation pages

The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.

### Web addresses and pasted pages

Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.

#### A recipe is created from a web address

When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
The page's tools are taken over; its tags and categories only when asked for.
The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).

#### Pages are read by the best method that works

A page is read from its structured recipe data first.
Failing that, a video address is transcribed when the group has an audio provider.
Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.

#### A recipe is created from pasted HTML or JSON

When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched page, without fetching it again, and saved.
Input without recipe data answers 400.

#### Many addresses are imported in the background with a report

When a user sends a list of addresses (POST /api/recipes/create/url/bulk), the answer is 202 with a report id at once and the import runs afterwards.
An address that fails gets a failure entry and does not stop the others.
Tags and categories given with an address replace the recipe's own.

#### A group can have AI refine recipes that were scraped without it

When the group switched on enriching non-AI imports and has AI enabled, a recipe read from a page without AI gets its steps enriched and, if tags or categories were asked for, organizers from AI in place of the page's; the page's are kept when AI returns none.
A failure keeps the recipe as scraped.

### Fetching pages and images

Imports that start from an address download the page and its picture over the network, with bot-protection workarounds, time budgets and operator settings for a proxy and a headles
... [18820 more characters]
````
</details>

**5. Bash** 
````
cat stories/general.md stories/cooking/general.md stories/cooking/recipes/general.md stories/cooking/recipes/importing.md technical/ai-imports.md technical/translations.md technical/outgoing-requests.md
````
<details><summary>result, 8503 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: recipes

## Goals

### All of it

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
# Stories: importing

## Goals

### All of it

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.

As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.

As a home cook on a patchy con
... [6003 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/recipes/importing/migrations-bulk-and-zip.md; grep -rniE "translat|language|locale" product stories technical | grep -v "importing/ai-imports-and\|importing/web-pages" 
````
<details><summary>result, 24208 chars</summary>

````
# Migrations and bulk imports

## Rules

### A pasted Mealie export is imported as it is, not scraped

Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
All other pasted input is scraped.

Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.

### Migrations from other apps

Importing an export archive of another recipe app, and the reports that say what happened.

#### An archive of another app is imported and answered with its report

A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
A recipe that fails gets a failure entry and the others are imported.
An archive that cannot be used ends in a report saying why.

#### Importing again makes renamed copies with their own files

When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.

### A recipe is created from a Mealie export zip

When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
It is not a generic zip import.
An archive that is too large answers 413.

### A pasted Mealie export keeps the recipe's structure

A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.

### Bulk address import

A list of addresses is imported after the call has returned, with a report of the outcome.

#### A report with no entries is a failure

A bulk import or migration that ends without a single entry, for example an empty list or an archive with no recipes, gets the status failure.

#### Thr
... [21708 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie && grep -rniE "translate_?language|translateLanguage|should_translate|\btranslate\b.*(recipe|language)|importTranslate|import-translate" mealie frontend/app --include=*.py --include=*.ts --include=*.vue --include=*.json -I | grep -v "lang/messages\|frontend/app/lang" | head -50; grep -n -iE "translat" frontend/app/lang/messages/en-US.json | head -20
````
<details><summary>result, 4595 chars</summary>

````
mealie/routes/recipe/recipe_crud_routes.py:449:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:457:        Optionally specify a language for it to translate the recipe to.
mealie/routes/recipe/recipe_crud_routes.py:463:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:480:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:493:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:515:                translate_language=req.translate_language,
mealie/routes/recipe/recipe_crud_routes.py:567:        translate_language: str | None = Query(None, alias="translateLanguage"),
mealie/routes/recipe/recipe_crud_routes.py:574:        req = ScrapeRecipeAI(translate_language=translate_language)
mealie/schema/recipe/recipe_scraper.py:46:    translate_language: str | None = None
mealie/schema/recipe/recipe_scraper.py:47:    """Optional language to translate the recipe into"""
mealie/schema/recipe/recipe_scraper.py:57:                "translateLanguage": "English",
mealie/alembic/versions/2026-10-15-20.11.05_a91720b8a7e7_add_ai_prompt_overrides.py:39:    "recipes/translate-recipe.txt": "recipes.translate-recipe",
mealie/services/recipe/ai_recipe_service.py:54:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:79:                translate_language=translate_language,
mealie/services/recipe/ai_recipe_service.py:100:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:120:                translate_language=translate_language,
mealie/services/recipe/import_workflow/steps/translate_recipe.py:20:TRANSLATE_RECIPE_PROMPT = "recipes.translate-recipe"
mealie/services/recipe/import_workflow/steps/translate_recipe.py:85:    name = "translate-recipe"
mealie/services/recipe/import_workflow/steps/translate_recipe.py:90:        language = ctx.options.translate_language
mealie/services/recipe/import_workflow/steps/translate_recipe.py:138:                f"Translate the recipe below into {ctx.options.translate_language}.",
mealie/services/recipe/import_workflow/context.py:55:    translate_language: str | None = None
frontend/app/lib/api/user/recipes/recipe.ts:247:      translateLanguage?: string | null;
frontend/app/lib/api/user/recipes/recipe.ts:263:    if (payload.t
... [2095 more characters]
````
</details>

**8. Bash** 
````
sed -n 440,600p mealie/routes/recipe/recipe_crud_routes.py; cat mealie/services/recipe/import_workflow/steps/translate_recipe.py; sed -n 270,290p frontend/app/pages/g/\[groupSlug\]/r/create/ai.vue; grep -n "translate" -B3 -A3 frontend/app/pages/g/\[groupSlug\]/r/create/ai.vue | head -60; cat .github/workflows/*spec* 2>/dev/null | head -60; ls .github/workflows
````
<details><summary>result, 16000 chars</summary>

````
    # =======================================================================
    # AI Operations

    @router.post("/create/ai", status_code=201, response_model=str)
    async def create_recipe_with_ai(
        self,
        content: Annotated[str | None, Form()] = None,
        url: Annotated[str | None, Form()] = None,
        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
        create_new_organizers: Annotated[bool, Form(alias="createNewOrganizers")] = False,
        images: list[UploadFile] = File(default_factory=list),
        documents: list[UploadFile] = File(default_factory=list),
    ) -> str:
        """
        Create a recipe from any combination of content (HTML, JSON, or text), images, a URL, and
        uploaded documents (PDF, Word, ODT, Markdown, plain text, RTF, or HTML), using AI.
        Optionally specify a language for it to translate the recipe to.
        """

        req = ScrapeRecipeAI(
            content=content,
            url=url,
            translate_language=translate_language,
            create_new_organizers=create_new_organizers,
        )
        async for event in self._create_recipe_with_ai(req, images, documents):
            if isinstance(event.data, SSEDataEventDone):
                return event.data.slug
            if isinstance(event.data, SSEDataEventMessage) and event.event == SSEDataEventStatus.ERROR:
                raise HTTPException(status_code=400, detail=ErrorResponse.respond(message=event.data.message))

        # This should never be reachable, since we should always hit DONE or hit an exception/ERROR
        raise HTTPException(status_code=500, detail=ErrorResponse.respond(message="Unknown Error"))

    @router.post("/create/ai/stream", response_class=EventSourceResponse)
    async def create_recipe_with_ai_stream(
        self,
        content: Annotated[str | None, Form()] = None,
        url: Annotated[str | None, Form()] = None,
        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
        create_new_organizers: Annotated[bool, Form(alias="createNewOrganizers")] = False,
        images: list[UploadFile] = File(default_factory=list),
        documents: list[UploadFile] = File(default_factory=list),
    ) -> AsyncIterable[ServerSentEvent]:
        """
        Create a recipe from any combination of content (HTML, JSON, or text), images, a URL, and
        uploaded documents, using AI, streaming progress via SSE
        
... [13500 more characters]
````
</details>

**9. Bash** 
````
python3 - <<'EOF'
base='docs/spec/product/cooking/recipes/importing/'
def sub(f, old, new):
    p=base+f; s=open(p).read()
    assert s.count(old)==1, old
    open(p,'w').write(s.replace(old,new))

sub('general.md', "### Whether an imported recipe is public follows the importing household",
"""### An imported recipe in another language is saved in the importer's language

Every way of importing translates a recipe that is written in another language than the importer's, without being asked, and saves only the translation.
The importer's language is the one they use the app in; a request can name another to translate to, and one that states no language is not translated.
Translating takes the group's AI: without it, or when the translation fails or comes back without ingredients and steps, the recipe is saved as it came and the import does not fail for it.
A translation changes the wording only: amounts, nutrition, durations, servings and yield quantity stay those of the source.

### Whether an imported recipe is public follows the importing household""")
sub('general.md', "parsing afterwards, translating and creating organizers", "parsing afterwards and creating organizers")

sub('ai-imports-and-providers.md', """#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
Tags""", """#### An AI import assigns organizers

Tags""")
sub('ai-imports-and-providers.md', """#### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
A translation that comes back without ingredients and steps is discarded.

""", "")
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Goal "As a bilingual family we want a recipe to keep the words it was written in" (stories, importing web pages)

The goal says an imported recipe keeps its original wording, so that a grandmother can read it too.
The new rule "An imported recipe in another language is saved in the importer's language" translates every such import and keeps no original.
The code translates only AI imports, and only when "Translate the recipe into my language" is ticked, which it is not at first.

- **The goal goes:** the rule stands; the goal is deleted.
- **The family may opt out:** say who switches translation off (each person, the household or one import); the recipe then stays in its original words.
- **Both wordings are kept:** the recipe is translated and the original stays readable with it; the rule changes to say so.
EOF
git diff; git add docs/spec && git commit -q -m "docs(spec): translate imported recipes into the importer's language

Code: none (follows)
````
<details><summary>result, 4233 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index e651eae..88dd1e7 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -31,9 +31,8 @@ PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
 A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
 A document that cannot be read answers 400 with a message naming the file.
 
-#### An AI import can translate and assigns organizers
+#### An AI import assigns organizers
 
-When a language is asked for and the source is not already in it, the recipe is translated.
 Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
 
 #### A video address is read from its subtitles or audio
@@ -104,11 +103,6 @@ Uploaded images are stored by file name for the import, so of several with the s
 
 An image sent to AI is re-encoded as JPEG at quality 80 with neither side over 2048 pixels.
 
-#### Numbers survive translation
-
-A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
-A translation that comes back without ingredients and steps is discarded.
-
 #### Steps are linked to ingredients and notes
 
 The enrichment links each step to the ingredients and notes it uses and sets its duration when the step states one.
diff --git a/docs/spec/product/cooking/recipes/importing/general.md b/docs/spec/product/cooking/recipes/importing/general.md
index 1cbd252..f76f0fa 100644
--- a/docs/spec/product/cooking/recipes/importing/general.md
+++ b/docs/spec/product/cooking/recipes/importing/general.md
@@ -9,6 +9,13 @@ Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JS
 Whatever brings recipes in creates them in the importer's own group, owned by the importer.
 Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
 
+### An imported recipe in another language is saved in the importer's language
+
+Every way of importing translates a recipe that is written in another language than the importer's, without being asked, and saves only the translation.
+The
... [1733 more characters]
````
</details>

Checking the other entries turned up one heading that now reads wrongly, and a second story that the same question touches. I'm fixing both.


**10. Bash** 
````
python3 - <<'EOF'
def sub(p, old, new):
    s=open(p).read(); assert s.count(old)==1, old
    open(p,'w').write(s.replace(old,new))
sub('docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md', "### A pasted Mealie export is imported as it is, not scraped", "### A pasted Mealie export goes to Mealie's own import, not to the scraper")
sub('docs/spec/open.md', "- **The goal goes:** the rule stands; the goal is deleted.", "The rule also reaches recipes sent from another household's Mealie, which a story under migrations wants to add \"with its ingredients and steps as they were\".\n\n- **The goal goes:** the rule stands; the goal is deleted, and the other story means structure, not wording.")
EOF
git add docs/spec && git commit -q --amend --no-edit && git status --short && git show --stat HEAD | tail -6
````
<details><summary>result, 350 chars</summary>

````
 docs/spec/open.md                                           | 13 +++++++++++++
 .../cooking/recipes/importing/ai-imports-and-providers.md   |  8 +-------
 docs/spec/product/cooking/recipes/importing/general.md      |  9 ++++++++-
 .../cooking/recipes/importing/migrations-bulk-and-zip.md    |  2 +-
 4 files changed, 23 insertions(+), 9 deletions(-)
````
</details>

I wrote the translation rule into the spec and committed it on this branch with `Code: none (follows)`; no code changed. **One question for you is in `docs/spec/open.md`:** an existing story says a bilingual family wants recipes kept in their original words, which your request contradicts. I left that story unchanged, and the spec check stays red until you answer.

What the spec now says beyond your sentence:

1. *An imported recipe in another language…*: only the translation is saved; the original wording is not kept.
2. Same entry: it covers every way of importing, including bulk imports, migrations and Mealie's own exports, and happens without being asked (so possibly many paid AI requests).
3. Same entry: without the group's AI, or if translation fails, the recipe is saved untranslated and the import still succeeds; no notice is required.
4. Same entry: "their language" is the one they use the app in; an API request can name another, and one stating no language isn't translated.
5. Same entry: amounts, nutrition, durations and servings stay as in the source (previously stated for AI imports only).
6. *Import options are remembered in the browser*: translating is no longer an option to tick.

No decisions changed. I also reworded one heading about pasted Mealie exports, which said they are imported "as it is".
