# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -15 && git branch --show-current
````
<details><summary>result, 7830 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [5330 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/importing/*.md technical/ai-imports.md technical/translations.md
````
<details><summary>result, 2116 chars</summary>

````
<persisted-output>
Output too large (79KB). Full output saved to: /root/.claude/projects/-work-shelfie/d5a1da8f-8609-4add-a8c1-c1f74f78c3ad/tool-results/bk4qbje4u.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 77.1KB omitted …]
The error box says the site may block scraping, links to pasting the HTML (and to AI import when enabled) and to recipe markup references and the issue tracker.
It does not show the server's message, and stays visible while the next try runs.

#### Pasted data can be edited as JSON

A switch turns the text box into a JSON editor.
Text that is not JSON is wrapped as the value of a data field, and switching back turns the object into text; the switch is not remembered.

#### A failed paste shows the server's message when it says more

The error box shows the server's message, except for bare error codes and connection fallbacks, where it shows general advice about the input.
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
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie && grep -rniE "translat|language|locale" docs/spec --include=*.md | grep -v "technical/translations.md\|importing/"; ls docs/spec/open.md 2>/dev/null; grep -rniE "translat|accept.language|get_locale|locale" mealie/services/recipe mealie/services/scraper mealie/services/openai mealie/routes/recipe mealie/services/migrations | head -60
````
<details><summary>result, 21122 chars</summary>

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
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:36:Unit conversion is off by default and nothing is inferred from the reader's language.
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:205:#### List updates don't translate refusals
docs/spec/product/cooking/households/members-and-invitations.md:113:#### The mailed link and language
docs/spec/product/cooking/households/members-and-invitations.md:116:The mail's language follows the request's Accept-Language header.
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:206:The title is the event's name, in the language of the request that caused it; a message with no text of its own carries the word generic as body.
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:214:A notifier test sends the title Test Message and a fixed sentence in the requester's language to the stored address as it is, wi
... [18622 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/general.md"
}
````
<details><summary>result, 7622 chars</summary>

````
1	# Rules for every way of getting recipes in
2	
3	Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.
4	
5	## Goals
6	
7	As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.
8	
9	As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.
10	
11	As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.
12	
13	As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.
14	
15	As a home cook on a patchy connection, I want a try that goes wrong to leave what I gave it in place, so that I can simply try again without gathering it all a second time.
16	
17	As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice.
18	
19	## Rules
20	
21	### An imported recipe belongs to the importer, whatever the source says
22	
23	Whatever brings recipes in creates them in the importer's own group, owned by the importer.
24	Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
25	
26	### Whether an imported recipe is public follows the importing household
27	
28	A recipe brought in from outside is public only as the importing household's preference for new recipes says.
29	The visibility that the source carries is never taken over.
30	
31	### Pages and images are fetched only from addresses that are safe to reach
32	
33	Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
34	The operator can allow hosts or networks, and can deny them; deny wins.
35	A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
36	Video downloads are not fetched this way: only addresses of sites that the dow
... [5122 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md"
}
````
<details><summary>result, 11577 chars</summary>

````
1	# AI imports
2	
3	## Goals
4	
5	As a grandchild, I want to turn a photo of my grandmother's handwritten card into a recipe, so that her dish survives after the card has faded.
6	
7	As a teenager who learns from cooking videos, I want the dish in a video written down as ingredients and steps, so that I can cook it without pausing and rewinding.
8	
9	As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.
10	
11	As an administrator paying for an AI service, I want its secret key to stay hidden once I have entered it, so that nobody can copy it and run up my bill.
12	
13	As the person who looks after our family's group, I want to tell the AI how we like our recipes written, so that new ones suit us without being rewritten by hand.
14	
15	As a cook with a recipe scattered over a web page, a scanned leaflet and my own scribbled changes, I want them combined into one, so that my changes are not lost beside the original.
16	
17	## Rules
18	
19	### Imports with AI providers
20	
21	A group connects its own AI providers; they read images, documents, videos and pages into recipes.
22	
23	#### A failed refinement does not fail an AI import
24	
25	Only compiling and building may fail the import; the later steps are skipped when they fail.
26	Why: A failed refinement is worth less than the recipe that would be lost with it.
27	
28	#### A group's AI providers and the roles they play
29	
30	A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
31	AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
32	Deleting a provider clears the roles it had.
33	A new group has none.
34	
35	#### A recipe is created with AI from any mix of sources
36	
37	A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
38	The first image becomes the cover.
39	The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
40	The older image import answers the same way.
41	
42	#### Uploaded documents are read as sources
43	
44	PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
45	A PDF with a text layer is read as text; a scanned on
... [9077 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && cat technical/ai-imports.md; grep -nE "^#{2,4} " product/cooking/recipes/importing/web-pages-and-pasted-input.md product/cooking/recipes/importing/migrations-bulk-and-zip.md; wc -c product/cooking/recipes/importing/*.md
````
<details><summary>result, 10986 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
product/cooking/recipes/importing/web-pages-and-pasted-input.md:3:## Goals
product/cooking/recipes/importing/web-pages-and-pasted-input.md:19:## Rules
product/cooking/recipes/importing/web-pages-and-pasted-input.md:21:### Only members of the group get the creation pages
product/cooking/recipes/importing/web-pages-and-pasted-input.md:25:### Web addresses and pasted pages
product/cooking/recipes/importing/web-pages-and-pasted-input.md:29:#### A recipe is created from a web address
product/cooking/recipes/importing/web-pages-and-pasted-input.md:36:#### Pages are read by the best method that works
product/cooking/recipes/importing/web-pages-and-pasted-input.md:43:#### A recipe is created from pasted HTML or JSON
product/cooking/recipes/importing/web-pages-and-pasted-input.md:48:#### Many addresses are imported in the background with a report
product/cooking/recipes/importing/web-pages-and-pasted-input.md:54:#### A group can have AI refine recipes that were scraped without it
product/cooking/recipes/importing/web-pages-and-pasted-input.md:59:### Fetching pages and images
product/cooking/recipes/importing/web-pages-and-pasted-input.md:63:#### A missing picture never fails an import
product/cooking/recipes/importing/web-pages-and-pasted-input.md:67:#### Certificates of fetched sites are not verified
product/cooking/recipes/importing/web-pages-and-pasted-input.md:73:#### A blocked request is retried as another browser
product/cooking/recipes/importing/web-pages-and-pasted-input.md:78:#### Fetching has time budgets
product/cooking/recipes/importing/web-pages-and-pasted-input.md:83:#### A scraper proxy is used always or only as a fallback
product/cooking/recipes/importing/web-pages-and-pasted-input.md:88:#### A headless browser is the last resort for blocked pages
product/cooking/recipes/importing/web-pages-and-pasted-input.md:93:#### A refused page address gives a general error
product/cooking/recipes/importing/web-pages-and-pasted-input.md:98:#### Imp
... [8486 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie && grep -rnE "translate_language|translateLanguage|include_tags|use_openai|useOpenAI" mealie frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v "/lang/"
````
<details><summary>result, 4732 chars</summary>

````
mealie/routes/recipe/recipe_crud_routes.py:191:            if data.use_openai:
mealie/routes/recipe/recipe_crud_routes.py:374:                include_tags=req.include_tags,
mealie/routes/recipe/recipe_crud_routes.py:400:            new_recipe = self.service.create_from_mealie_export(recipe, req.include_tags, req.include_categories)
mealie/routes/recipe/recipe_crud_routes.py:409:        if extras and req.include_tags:
mealie/routes/recipe/recipe_crud_routes.py:449:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:463:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:480:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:493:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:515:                translate_language=req.translate_language,
mealie/routes/recipe/recipe_crud_routes.py:567:        translate_language: str | None = Query(None, alias="translateLanguage"),
mealie/routes/recipe/recipe_crud_routes.py:574:        req = ScrapeRecipeAI(translate_language=translate_language)
mealie/schema/recipe/recipe_scraper.py:8:    use_openai: bool = Field(False, alias="useOpenAI")
mealie/schema/recipe/recipe_scraper.py:12:    include_tags: bool = False
mealie/schema/recipe/recipe_scraper.py:46:    translate_language: str | None = None
mealie/schema/recipe/recipe_scraper.py:57:                "translateLanguage": "English",
mealie/services/recipe/ai_recipe_service.py:54:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:79:                translate_language=translate_language,
mealie/services/recipe/ai_recipe_service.py:100:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:120:                translate_language=translate_language,
mealie/services/recipe/recipe_service.py:488:        self, recipe: dict[str, Any], include_tags: bool, include_categories: bool
mealie/services/recipe/recipe_service.py:501:            if not include_tags:
mealie/services/recipe/import_workflow/steps/translate_recipe.py:90:        language = ctx.options.translate_language
mealie/services/recipe/import_workflow/steps/translate_recipe.py:138:                f"Translate the recipe below into {ctx.options.translate_language}.",
mealie/services/recipe/import_workflow/con
... [2232 more characters]
````
</details>

**8. Bash** 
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

**9. Bash** 
````
cat product/cooking/recipes/importing/web-pages-and-pasted-input.md
````
<details><summary>result, 12521 chars</summary>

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
... [10021 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && cat mealie/services/recipe/import_workflow/steps/translate_recipe.py mealie/services/recipe/import_workflow/workflow.py; sed -n 150,240p mealie/routes/recipe/recipe_crud_routes.py; sed -n 360,580p mealie/routes/recipe/recipe_crud_routes.py; sed -n 250,300p 'frontend/app/pages/g/[groupSlug]/r/create/ai.vue'; grep -n -i translat 'frontend/app/pages/g/[groupSlug]/r/create/ai.vue'; grep -rn "locale" mealie/db/models/users mealie/schema/user/user.py | head
````
<details><summary>result, 25525 chars</summary>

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
... [23025 more characters]
````
</details>

**11. Bash** 
````
sed -n 40,200p mealie/services/scraper/scraper_strategies.py | grep -n "class\|translat\|workflow"; sed -n 370,460p mealie/services/scraper/scraper_strategies.py; grep -n -i "accept_language\|def get_locale_provider\|accept-language" -A4 mealie/lang/providers.py
````
<details><summary>result, 4328 chars</summary>

````
65:class ABCScraperStrategy(ABC):
67:    Abstract class for all recipe parsers.
82:        translator: Translator,
93:        self.translator = translator
127:class RecipeScraperPackage(ABCScraperStrategy):

        scraped_data = await self.scrape_url()

        if scraped_data is None:
            return None

        return self.clean_scraper(scraped_data, self.url)


class RecipeScraperOpenAI(ABCScraperStrategy):
    """
    Extracts a recipe from a URL using AI, by running the recipe import workflow over the
    page's contents rather than trying to scrape it directly.
    """

    is_fallback = True
    uses_ai = True

    def can_scrape(self) -> bool:
        group_id = self.repos.scoped_group_id
        settings = self.repos.group_ai_provider_settings.get_one(group_id) if group_id else None
        return bool(settings and settings.ai_enabled and (self.url or self.raw_html))

    async def get_html(self, url: str) -> str:
        # required by the base class, but unused: the workflow fetches the page itself
        return self.raw_html or await safe_scrape_html(url)

    def build_context(self, on_progress: Callable[[str], Awaitable[None]] | None = None) -> WorkflowContext:
        return WorkflowContext(
            # the HTML belongs to the URL, so it's passed as the page's content rather than as
            # extra material, which would compile the same page twice
            input=WorkflowInput(page_content=self.raw_html, url=self.url),
            resolved_url=self.resolved_url,
            options=WorkflowOptions(
                # organizers are only worth asking for if the caller intends to use them, and
                # they're reported back through ScrapedExtras so the caller stays in control
                resolve_organizers=self.include_tags or self.include_categories,
                attach_organizers=False,
            ),
            repos=self.repos,
            translator=self.translator,
            ai=OpenAIService(self.repos),
            on_progress=on_progress,
        )

    async def parse(self, on_progress: Callable[[str], Awaitable[None]] | None = None):
        ctx = self.build_context(on_progress)
        result = await RecipeImportWorkflow().run(ctx)

        extras = ScrapedExtras()
        if ctx.organizer_names:
            # normalized the same way as organizers read out of a page's structured data
            extras.set_tags(cleaner.clean_tags(ctx.organizer_names.tags))
            extras.set_categories(cleaner.cl
... [1828 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/importing && sed -n 1,58p migrations-bulk-and-zip.md; sed -n 81,106p migrations-bulk-and-zip.md; grep -rn -i "translat" . ; cd /work/shelfie; grep -rn "Accept-Language" frontend/app --include=*.ts | grep -v test | head; ls .github/workflows | grep -i spec; ls scripts dev/scripts 2>/dev/null | grep -i spec
````
<details><summary>result, 5636 chars</summary>

````
# Migrations and bulk imports

## Goals

As somebody leaving another recipe app, I want to know which recipes did not make it across, so that I can rescue them before I delete the old app.

As a home cook with a long list of bookmarked dishes, I want to hand them all over at once, so that I can get on with my day while they are collected.

As a friend who has been sent a recipe from another household's Mealie, I want to add it to mine with its ingredients and steps as they were, so that I don't have to rebuild it.

As a grandparent moving a lifetime of recipes, I want their pictures to come along, so that the collection still looks familiar to me.

As somebody trying a second move after a first one went wrong, I want what is already there to stay untouched, so that my later corrections are not overwritten.

As an administrator helping relatives move in, I want an oversized or tampered archive to be unable to harm the server, so that everybody else can go on using it.

As somebody trying out a new app I want to take back a whole import in one go, so that I can start again after a mess.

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

When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug
... [3136 more characters]
````
</details>

I'm writing the rule now. It clashes with two existing goals, so I'll put those to the owner in `open.md`.


**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
base = Path("docs/spec/product/cooking/recipes/importing")

def sub(name, old, new):
    p = base / name
    s = p.read_text()
    assert s.count(old) == 1, (name, old)
    p.write_text(s.replace(old, new))

sub("general.md", "### Pages and images are fetched only", """### A recipe in another language is saved translated into the importer's language

Whichever way a recipe comes in, one written in another language than the importer's is translated and saved in the translation, without being asked for; the original wording is not kept.
The importer's language is the one the app is shown in to them when they start the import; a call that names no language is not translated.
A recipe already in that language, also in another regional form of it, keeps its words.
Translating needs AI: in a group without it, and when a translation fails, the recipe is saved as written and the import still succeeds.
It does not depend on the group's switch for enriching non-AI imports.

### Pages and images are fetched only""")

sub("general.md", "parsing afterwards, translating and creating organizers", "parsing afterwards and creating organizers")

sub("ai-imports-and-providers.md", """#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
Tags""", """#### An AI import assigns organizers

Tags""")

sub("ai-imports-and-providers.md", """#### A video address is read""", """#### A call for an AI import can name the language to translate into

A language named in translateLanguage takes the place of the importer's language.

#### A video address is read""")
EOF
python3 -I /tmp/edit.py
cat > docs/spec/open.md <<'EOF'
# Open questions

## Goal "a recipe to keep the words it was written in" (importing web pages)

The goal says: a bilingual family wants a recipe to keep its original words, so that a grandmother can read it too.
The new rule "A recipe in another language is saved translated" drops the original words. Today only an AI import translates, and only when asked.

- **Translation wins:** the goal is deleted.
- **The goal wins for some:** say who can keep the original, such as a choice for each import or for each person, or keeping both texts.

## Goal "with its ingredients and steps as they were" (migrations and bulk imports)

The goal says: a recipe from another household's Mealie is added with its ingredients and steps as they were.
The new rule covers every way in, so also Mealie's own exports and whole collections moved from other apps. Today none of these is translated.

- **They are translated too:** the goal changes. A large move sends every foreign recipe to the paid AI service, and it has to be said what happens to foods and units already named in an export.
- **They stay as they are:** the rule is limited to web addresses, pasted pages and AI imports.
EOF
git diff; git status --short; git add docs/spec && git comm
... [367 more characters]
````
<details><summary>result, 4490 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index fdccdfa..50f7380 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -45,11 +45,14 @@ PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
 A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
 A document that cannot be read answers 400 with a message naming the file.
 
-#### An AI import can translate and assigns organizers
+#### An AI import assigns organizers
 
-When a language is asked for and the source is not already in it, the recipe is translated.
 Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
 
+#### A call for an AI import can name the language to translate into
+
+A language named in translateLanguage takes the place of the importer's language.
+
 #### A video address is read from its subtitles or audio
 
 With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
diff --git a/docs/spec/product/cooking/recipes/importing/general.md b/docs/spec/product/cooking/recipes/importing/general.md
index 9cdd57e..42986a4 100644
--- a/docs/spec/product/cooking/recipes/importing/general.md
+++ b/docs/spec/product/cooking/recipes/importing/general.md
@@ -28,6 +28,14 @@ Ids of users, groups, households, organizers, tools, foods, units and sub-recipe
 A recipe brought in from outside is public only as the importing household's preference for new recipes says.
 The visibility that the source carries is never taken over.
 
+### A recipe in another language is saved translated into the importer's language
+
+Whichever way a recipe comes in, one written in another language than the importer's is translated and saved in the translation, without being asked for; the original wording is not kept.
+The importer's language is the one the app is shown in to them when they start the import; a call that names no language is not translated.
+A recipe already in that language, also in another regional form of it, keeps its words.
+Translating needs AI: in a group without it, and when a translation fails, the recipe is saved as written and the import
... [1990 more characters]
````
</details>

I wrote the translation rule into the spec and committed it on this branch with `Code: none (follows)`. No code changed. **Two questions in `docs/spec/open.md` need your answer before the code is written**, and CI stays red while that file exists:

1. **Original wording:** an existing goal says a bilingual family wants recipes to keep the words they were written in. Saving only the translation breaks that.
2. **Mealie exports and moves from other apps:** I read "imports a recipe" as every way in. An existing goal says another household's Mealie recipe arrives with its ingredients and steps as they were.

What the spec now says that you didn't ask for:

- **A recipe in another language is saved translated:** it happens without asking and the original is not kept, so the "translate" checkbox goes.
- Same entry: it works only where the group has AI. Otherwise, or if translation fails, the recipe is saved as written.
- Same entry: it ignores the "enrich non-AI imports" switch, so groups with AI may pay for more requests.
- Same entry: "their language" is the one the app is shown in. A call naming no language isn't translated, and British and American English count as the same.
- **A call for an AI import can name the language:** `translateLanguage` still works for other apps and overrides the importer's language.

No decisions changed.
