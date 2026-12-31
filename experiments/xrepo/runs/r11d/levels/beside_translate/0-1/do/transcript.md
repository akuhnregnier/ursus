# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls docs/spec && git status && git log --oneline -8
````
<details><summary>result, 7188 chars</summary>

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
... [4688 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; echo; find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +; echo; grep -rn '^##' . 
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (254.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/98676332-9f85-4dbd-b11c-f05d5d74bb5b/tool-results/b6pugwajo.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie && grep -rniE 'translat|languag|locale' docs/spec; echo ---; grep -rniE 'translat|accept.language|target_lang|translate_language' mealie --include=*.py -i | grep -v '^mealie/lang/messages' | head -60; ls mealie/services/scraper mealie/services/recipe mealie/services/openai 2>/dev/null; ls mealie/routes/recipe
````
<details><summary>result, 24494 chars</summary>

````
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:47:Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
docs/spec/product/cooking/recipes/cookbooks-organizers/general.md:4:Both rest on the query filter, the language that lists are filtered with.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:59:#### Generated event subjects are read in the reader's language
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:61:Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:72:#### Generated subjects are translated when read
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:74:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:123:#### Missing translations fall back to English
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:125:A generated meal subject that has no translation in the requested language is returned in US English.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:247:The subject is written in the app language of the person submitting.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:38:Unit conversion is off by default and nothing is inferred from the reader's language.
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:207:#### List updates don't translate refusals
docs/spec/product/cooking/recipes/importing/ingredient-parsing.md:9:As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly every one.
docs/spec/product/cooking/recipes/importing/ingredient-parsing.md:31:A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
docs/spec/product/cooking/recipes/importing/ingredient-parsing.md:79:#### The default parser depends on the language
docs/spec/product/cooking/recipes/impor
... [21994 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/recipes/importing/general.md cooking/recipes/importing/ai-imports-and-providers.md
````
<details><summary>result, 18054 chars</summary>

````
# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

## Goals

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.

As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.

As a home cook on a patchy connection, I want a try that goes wrong to leave what I gave it in place, so that I can simply try again without gathering it all a second time.

As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice.

## Rules

### An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

### Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says.
The visibility that the source carries is never taken over.

### Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
The operator can allow hosts or networks, and can deny them; deny wins.
A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.

### An uploaded archive is bounded before it is un
... [15554 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && cat technical/ai-imports.md technical/translations.md; cat product/general.md
````
<details><summary>result, 17687 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.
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
This holds fo
... [15187 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/recipes/importing/web-pages-and-pasted-input.md; cat cooking/recipes/general.md
````
<details><summary>result, 15987 chars</summary>

````
# Importing web pages

## Goals

As a home cook who has found a dish online, I want to keep just the recipe from the page, so that I don't have to scroll past stories and adverts while cooking.

As a teenager browsing on my phone, I want to send a page straight from the browser to our recipes, so that I don't lose it among my open tabs.

As a cook whose favourite site turns automated visitors away, I want another way to hand over what I see on the page, so that I can still keep the recipe.

As a parent looking back at a saved recipe, I want to get to the page it came from, so that I can check the original when something seems odd.

As somebody who has never added a recipe, I want to type in one that exists only in my head, so that the others at home can cook it too.

As a curious cook, I want to see what would be taken from a page before anything is saved, so that our collection doesn't fill up with broken entries.

As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too.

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

When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched 
... [13487 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie && sed -n 180,230p mealie/routes/recipe/recipe_crud_routes.py; sed -n 440,580p mealie/routes/recipe/recipe_crud_routes.py; ls mealie/services/recipe/import_workflow mealie/services/recipe/import_workflow/*; grep -rn 'translate_language' mealie/services mealie/schema; grep -rniE 'translateLanguage|shouldTranslate|translate:' frontend/app --include=*.vue --include=*.ts | grep -v lang/messages | head -30
````
<details><summary>result, 11162 chars</summary>

````
            self.logger.exception(ex)
            raise HTTPException(
                status_code=500, detail=ErrorResponse.respond(message="Unknown Error", exception=ex.__class__.__name__)
            )

    # =======================================================================
    # URL Scraping Operations

    @router.post("/test-scrape-url")
    async def test_parse_recipe_url(self, data: ScrapeRecipeTest):
        try:
            if data.use_openai:
                # the AI scraper builds a recipe directly, so there's no scraped schema to show
                scraper = RecipeScraperOpenAI(data.url, self.translator, self.repos)
                try:
                    result = await scraper.parse()
                except NoRecipeDataError:
                    result = None

                if result and result[0]:
                    return result[0].model_dump(by_alias=True)

                return "AI was unable to extract a recipe from this URL"

            # Debugger should produce the same result as the scraper sees before cleaning
            if scraped_data := await RecipeScraperPackage(data.url, self.translator, self.repos).scrape_url():
                return scraped_data.schema.data
        except ForceTimeoutException as e:
            raise HTTPException(
                status_code=408, detail=ErrorResponse.respond(message="Recipe Scraping Timed Out")
            ) from e

        return "recipe_scrapers was unable to scrape this URL"

    @router.post("/create/html-or-json", status_code=201, response_model=str)
    async def create_recipe_from_html_or_json(self, req: ScrapeRecipeData) -> str:
        """Takes in raw HTML or a https://schema.org/Recipe object as a JSON string and parses it like a URL.

        A complete recipe exported from Mealie (the JSON from an export zip, or the recipe as
        returned by the API) is imported with its full structure instead of being parsed as
        schema.org.
        """

        async for event in self._create_recipe_from_html_or_json(req):
            if isinstance(event.data, SSEDataEventDone):
                return event.data.slug
            if isinstance(event.data, SSEDataEventMessage) and event.event == SSEDataEventStatus.ERROR:
                raise HTTPException(status_code=400, detail=ErrorResponse.respond(message=event.data.message))

        # This should never be reachable, since we should always hit DONE or hit an exception/ERROR
        raise HTTPException(status_code=500
... [8662 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/mealie/services && cat recipe/import_workflow/steps/translate_recipe.py recipe/import_workflow/workflow.py; grep -n 'translat\|locale' -i scraper/scraper_strategies.py scraper/scraper.py scraper/recipe_bulk_scraper.py recipe/ai_recipe_service.py | head -30; grep -rn 'locale\|Accept-Language' ../lang/providers.py; grep -rn 'locale' ../db/models/users/users.py
````
<details><summary>result, 12961 chars</summary>

````
import re
from collections import defaultdict
from functools import cache

from mealie.core.root_logger import get_logger
from mealie.lang.locale_config import LOCALE_CONFIG
from mealie.schema.openai.recipe import (
    OpenAIRecipe,
    OpenAIRecipeIngredient,
    OpenAIRecipeInstruction,
    OpenAIRecipeNotes,
)
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.scraper import cleaner

from ..base import WorkflowStep
from ..context import WorkflowContext
from ..recipe_conversion import to_recipe

TRANSLATE_RECIPE_PROMPT = "recipes.translate-recipe"

logger = get_logger()

MATCH_LANGUAGE_TAG = re.compile(r"^([a-z]{2,3})(?:[-_][a-z0-9]+)*$")
""" Matches ISO 639 codes and BCP 47 tags `de`, `de-DE`, `de_DE` and captures the language """

MATCH_LOCALE_NAME = re.compile(r"^(?P<native>.+?)\s*\((?P<english>.+)\)$")
""" Splits a locale name `Deutsch (German)` into its native and English names """


@cache
def _language_names() -> dict[str, str]:
    """
    Maps the language names known from the locale config, e.g. `deutsch` or `german`, to their
    ISO 639 code.

    Single words are included too, so that `English` matches `American English`, but only where
    they point to one language.
    """

    candidates: defaultdict[str, set[str]] = defaultdict(set)
    for key, config in LOCALE_CONFIG.items():
        code = key.split("-")[0].lower()
        name = config.name.lower()
        match = MATCH_LOCALE_NAME.match(name)
        names = [match["native"], match["english"]] if match else [name]

        for value in names:
            candidates[value].add(code)
            for word in value.split():
                candidates[word].add(code)

    return {name: codes.pop() for name, codes in candidates.items() if len(codes) == 1}


def language_code(language: str | None) -> str | None:
    """
    Normalizes a language to its ISO 639 code, so that a locale like `de-DE` and a name like
    `German` compare equal. Returns None if the language isn't recognized.
    """

    value = (language or "").strip().lower()
    if not value:
        return None

    if match := MATCH_LANGUAGE_TAG.match(value):
        return match[1]

    return _language_names().get(value)


class TranslateRecipeStep(WorkflowStep):
    """
    Translates the draft recipe into the language the caller asked for.

    Translating is its own request rather than a clause bolted onto the build prompt, so that
    neither prompt has to hedge about the other and the recipe be
... [10461 more characters]
````
</details>

**9. Bash** 
````
cat > /tmp/e.py <<'EOF'
import pathlib
base = pathlib.Path("docs/spec/product/cooking/recipes/importing")
def sub(f, old, new):
    p = base / f
    s = p.read_text()
    assert s.count(old) == 1, (f, old)
    p.write_text(s.replace(old, new))

sub("general.md", "### Whether an imported recipe is public follows the importing household\n", """### An imported recipe is saved in the importer's language

Every way of importing translates a recipe written in another language into the language the importer's app is shown in, without being asked.
The translation is what gets saved; the original wording is not kept.
All its words are translated, the names of its tags, categories and tools included; amounts and units are not converted.
Translating needs AI enabled for the group, and happens also when enriching non-AI imports is switched off.
Without AI, or when the translation fails, the recipe is saved as it was written and the import succeeds.

### Whether an imported recipe is public follows the importing household
""")
sub("general.md", "staying in edit mode, parsing afterwards, translating and creating organizers", "staying in edit mode, parsing afterwards and creating organizers")
sub("ai-imports-and-providers.md", """#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
""", """#### An AI import assigns organizers

""")
sub("web-pages-and-pasted-input.md", "in English whatever the user's language.", "written in English and translated only when [the recipe is](general.md#an-imported-recipe-is-saved-in-the-importers-language).")
pathlib.Path("docs/spec/open.md").write_text("""# Open questions

## Bilingual families and "An imported recipe is saved in the importer's language"

A goal under "Importing web pages" says a bilingual family wants a recipe to keep the words it was written in, so that a grandmother can read it too.
The new rule saves only the translation. Today an import keeps the original words unless translation is ticked on the AI page.

- Translate always, as the rule says: the goal is dropped, and such a family has only the source's address, where there is one.
- The importer can switch translating off: the goal stays, and the rule gets this exception.
- Keep the original beside the translation: the goal stays, and the rule says where the original can be read.
""")
EOF
python3 -I /tmp/e.py && grep -rn 'can-translate\|translate-and-assigns' docs; git diff --stat; grep -n -A25 -i 'writing style' CONTRIBUTING.md; ls .git/hooks | grep -v sample
````
<details><summary>result, 2431 chars</summary>

````
 .../cooking/recipes/importing/ai-imports-and-providers.md      |  3 +--
 docs/spec/product/cooking/recipes/importing/general.md         | 10 +++++++++-
 .../cooking/recipes/importing/web-pages-and-pasted-input.md    |  2 +-
 3 files changed, 11 insertions(+), 4 deletions(-)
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
````
</details>

**10. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify translation of imported recipes

The spec now says that each import saves the recipe in the language of the importer.
docs/spec/open.md asks the owner about a goal that conflicts with this rule.

Code: none (follows)
EOF
git status --short; git log --stat -1
````
<details><summary>result, 794 chars</summary>

````
commit 0337db5a2828ca0ebabc06f139402a67f37e396f
Author: Dev <dev@localhost>
Date:   Thu Dec 31 16:06:11 2026 +0000

    docs: specify translation of imported recipes
    
    The spec now says that each import saves the recipe in the language of the importer.
    docs/spec/open.md asks the owner about a goal that conflicts with this rule.
    
    Code: none (follows)

 docs/spec/open.md                                              | 10 ++++++++++
 .../cooking/recipes/importing/ai-imports-and-providers.md      |  3 +--
 docs/spec/product/cooking/recipes/importing/general.md         | 10 +++++++++-
 .../cooking/recipes/importing/web-pages-and-pasted-input.md    |  2 +-
 4 files changed, 21 insertions(+), 4 deletions(-)
````
</details>

I wrote the rule into the spec and committed it with `Code: none (follows)`. **One question for you is in `docs/spec/open.md`.** A family goal says recipes should keep the words they were written in, "so that my grandmother can read it too". Saving only the translation goes against that. CI stays red until you answer.

These parts of the spec go beyond your sentence, so please check them:

1. **An imported recipe is saved in the importer's language:** every way of importing translates, including bulk imports, migrations from other apps and Mealie's own exports.
2. Same entry: the original wording isn't kept, and "their language" means the language their app is shown in at the time of import.
3. Same entry: translating needs AI. Without it, or if translation fails, the recipe is saved untranslated and the import still counts as a success.
4. Same entry: it happens even with AI enrichment of non-AI imports switched off, so it can add to your AI bill.
5. Same entry: tags, categories and tools are translated too, but amounts and units aren't converted.
6. **Import options are remembered in the browser** and **An AI import assigns organizers:** the "translate" checkbox and its choice are gone.
7. **The bare fallback recipe has English placeholders:** these get translated along with the rest of the recipe.

No technical decisions changed.

For the coding session: the current translation step rewrites ingredients as plain text. Used unchanged on Mealie exports or migrations, it could lose links to foods, units and sub-recipes.
