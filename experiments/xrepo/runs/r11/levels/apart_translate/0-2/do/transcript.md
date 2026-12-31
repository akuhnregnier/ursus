# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
56af820 Start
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
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && ls /work/shelfie
````
<details><summary>result, 4655 chars</summary>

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
... [2155 more characters]
````
</details>

**3. Bash** 
````
cat product/general.md product/cooking/general.md
````
<details><summary>result, 27929 chars</summary>

````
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

Every field add
... [25429 more characters]
````
</details>

**4. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/importing/general.md product/cooking/recipes/importing/ai-imports-and-providers.md
````
<details><summary>result, 18958 chars</summary>

````
# Rules for everything about recipes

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

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
Headings such as For the sauce ended up on shopping lists.

### Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the
... [16458 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/recipes/importing/web-pages-and-pasted-input.md product/cooking/recipes/importing/migrations-bulk-and-zip.md
````
<details><summary>result, 20787 chars</summary>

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
... [18287 more characters]
````
</details>

**6. Bash** 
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

**7. Bash** 
````
grep -rniE "translat|language|locale|original ?text|originalText" --include=*.md . | grep -v "^./technical/translations" | cut -c1-260; cat product/cooking/recipes/importing/ingredient-parsing.md; cat product/accounts/users/accounts-and-profiles.md | head -60
````
<details><summary>result, 24858 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:31:Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
./product/cooking/recipes/cookbooks-organizers/general.md:4:Both rest on the query filter, the language that lists are filtered with.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:43:#### Generated event subjects are read in the reader's language
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:45:Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:56:#### Generated subjects are translated when read
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:58:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:107:#### Missing translations fall back to English
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:109:A generated meal subject that has no translation in the requested language is returned in US English.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:231:The subject is written in the app language of the person submitting.
./product/cooking/recipes/recipe-basics/recipe-page.md:22:Unit conversion is off by default and nothing is inferred from the reader's language.
./product/cooking/recipes/recipe-basics/writing-and-deleting.md:187:#### List updates don't translate refusals
./product/cooking/recipes/importing/ingredient-parsing.md:7:Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it.
./product/cooking/recipes/importing/ingredient-parsing.md:17:A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
./product/cooking/recipes/importing/ingredient-parsing.md:65:#### The default parser depends on the language
./product/cooking/recipes/importing/ingredient-parsing.md:67:With nothing stored, English users start on the language model parser and others on the brute force parser.
./p
... [22358 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie && grep -rniE "translate_language|translatelanguage|translate_to|\btranslate\b|accept.language" mealie frontend/app --include=*.py --include=*.ts --include=*.vue --exclude-dir=lang --exclude-dir=types| grep -vE "i18n|\\\$t\(|translator\.t\(|\.t\(\"" | head -70
````
<details><summary>result, 6115 chars</summary>

````
mealie/routes/recipe/timeline_events.py:56:        """Translate auto-generated event subjects into the request's locale.
mealie/routes/recipe/recipe_crud_routes.py:449:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:457:        Optionally specify a language for it to translate the recipe to.
mealie/routes/recipe/recipe_crud_routes.py:463:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:480:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:493:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:515:                translate_language=req.translate_language,
mealie/routes/recipe/recipe_crud_routes.py:567:        translate_language: str | None = Query(None, alias="translateLanguage"),
mealie/routes/recipe/recipe_crud_routes.py:574:        req = ScrapeRecipeAI(translate_language=translate_language)
mealie/routes/households/controller_invitations.py:66:        accept_language: Annotated[str | None, Header()] = None,
mealie/routes/households/controller_invitations.py:75:        email_service = EmailService(locale=accept_language)
mealie/routes/auth/auth.py:486:    accept_language: Annotated[str | None, Header()] = None,
mealie/routes/auth/auth.py:495:    translator = get_locale_provider(accept_language)
mealie/routes/admin/admin_email.py:23:        accept_language: Annotated[str | None, Header()] = None,
mealie/routes/admin/admin_email.py:25:        service = EmailService(locale=accept_language)
mealie/routes/spa/__init__.py:82:    return json.dumps(jsonable_encoder(data)).translate(_SCRIPT_JSON_ESCAPES)
mealie/routes/users/forgot_password.py:13:def _send_reset_email(email: str, accept_language: str | None) -> None:
mealie/routes/users/forgot_password.py:16:        PasswordResetService(session).send_reset_email(email, accept_language)
mealie/routes/users/forgot_password.py:23:    accept_language: Annotated[str | None, Header()] = None,
mealie/routes/users/forgot_password.py:28:    bg_tasks.add_task(_send_reset_email, email.email, accept_language)
mealie/schema/recipe/recipe_scraper.py:46:    translate_language: str | None = None
mealie/schema/recipe/recipe_scraper.py:47:    """Optional language to translate the recipe into"""
mealie/schema/recipe/recipe_scraper.py:57:                "translateLanguage": "Englis
... [3615 more characters]
````
</details>

**9. Bash** 
````
cat mealie/services/recipe/import_workflow/steps/translate_recipe.py; sed -n 440,600p mealie/routes/recipe/recipe_crud_routes.py; grep -rniE "translate" frontend/app/pages/g frontend/app/composables | head -30; cat frontend/app/composables/use-recipe-import* 2>/dev/null | head -60
````
<details><summary>result, 16083 chars</summary>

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
... [13583 more characters]
````
</details>

**10. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
base = Path("docs/spec/product/cooking/recipes/importing")

def sub(name, old, new):
    p = base / name
    s = p.read_text()
    assert s.count(old) == 1, (name, old)
    p.write_text(s.replace(old, new))

sub("general.md", "### An imported recipe belongs to the importer, whatever the source says\n", """### A recipe in another language is saved in the importer's language

Every way of importing translates a recipe that is written in another language into the language of the person importing it, without being asked, and saves only the translation.
That language is the one their app is shown in, or the one the request names; a request that names none translates nothing.
A recipe that is already in that language stays as written.

### A translation changes the wording only

The name, description, ingredients, steps, notes and the wording of yield and times are translated, and so are the names of foods, units, tags, categories and tools that come with the source, before they are matched to the group's.
What the group already has is not renamed.
Amounts, times, servings, nutrition, section headings in their places and the links from steps to ingredients stay as they were.

### A recipe that cannot be translated is imported as written

Translating takes the group's AI provider.
Without AI enabled, or when the translation fails or comes back without ingredients and steps, the recipe is saved in its own language and the import does not fail.

### An imported recipe belongs to the importer, whatever the source says
""")
sub("general.md", "parsing afterwards, translating and creating organizers", "parsing afterwards and creating organizers")

sub("ai-imports-and-providers.md", """#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
""", """#### An AI import assigns organizers

""")
sub("ai-imports-and-providers.md", """#### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
A translation that comes back without ingredients and steps is discarded.

""", "")

sub("migrations-bulk-and-zip.md", "### A pasted Mealie export is imported as it is, not scraped", "### A pasted Mealie export is imported as Mealie's own, not scraped")

Path("docs/spec/open.md").write_text("""# Open questions

## Stories, importing web pages: keeping the words a recipe was written in

The goal says: "As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too."
The new rule "A recipe in another language is saved in the importer's language" says that only the translation is saved.
Today an import keeps the original words, except on the AI page when translating is ticked.
The goal stands unchanged until you answer. Which holds?

- **Translation only:** the goal is deleted. The grandmother reads the transla
... [533 more characters]
````
<details><summary>result, 1892 chars</summary>

````
 .../recipes/importing/ai-imports-and-providers.md     |  8 +-------
 .../spec/product/cooking/recipes/importing/general.md | 19 ++++++++++++++++++-
 .../recipes/importing/migrations-bulk-and-zip.md      |  2 +-
 3 files changed, 20 insertions(+), 9 deletions(-)
 M docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 M docs/spec/product/cooking/recipes/importing/general.md
 M docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
?? docs/spec/open.md
docs/spec/product/cooking/recipes/importing/general.md:9:Every way of importing translates a recipe that is written in another language into the language of the person importing it, without being asked, and saves only the translation.
docs/spec/product/cooking/recipes/importing/general.md:10:That language is the one their app is shown in, or the one the request names; a request that names none translates nothing.
docs/spec/product/cooking/recipes/importing/general.md:13:### A translation changes the wording only
docs/spec/product/cooking/recipes/importing/general.md:15:The name, description, ingredients, steps, notes and the wording of yield and times are translated, and so are the names of foods, units, tags, categories and tools that come with the source, before they are matched to the group's.
docs/spec/product/cooking/recipes/importing/general.md:19:### A recipe that cannot be translated is imported as written
docs/spec/product/cooking/recipes/importing/general.md:21:Translating takes the group's AI provider.
docs/spec/product/cooking/recipes/importing/general.md:22:Without AI enabled, or when the translation fails or comes back without ingredients and steps, the recipe is saved in its own language and the import does not fail.
docs/spec/product/cooking/recipes/importing/general.md:124:An AI failure is shown as a translated message without the provider's or a library's text.
````
</details>

**11. Bash** 
````
grep -n -A25 "Writing Style" CONTRIBUTING.md; ls ci; git diff
````
<details><summary>result, 7034 chars</summary>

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
check-spec.sh
github-workflow.yml
spec.markdownlint.json
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index e651eae..88dd1e7 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/prod
... [4534 more characters]
````
</details>

**12. Bash** 
````
cat ci/check-spec.sh; git add docs/spec && git commit -qm "docs(spec): translate imported recipes into the importer's language

The spec now says that each import translates a recipe from another language and saves the translation.
One goal conflicts with this rule. docs/spec/open.md asks the owner about it.

Code: none (follows)
````
<details><summary>result, 5616 chars</summary>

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

# Every file belongs to one side, and its `##` headings are the two levels of that side
levels() { grep -rn --include='*.md' '^## ' "$SPEC/$1" 2>/dev/null | grep -v -e ":## $2 *$" -e ":## $3 *$"; }
wrong="$(levels product Rules Rules)$(levels stories Goals Goals)$(levels technical Constraints Decisions)"; [ -z "$wrong" ] || no "The only \`##\` headings are Goals in stories/, Rul
... [3116 more characters]
````
</details>

I wrote the translation rule into the spec and committed it on this branch with `Code: none (follows)`. The spec check fails only because `docs/spec/open.md` has a question for you.

**Please answer this first:** an existing goal says a recipe keeps the words it was written in, "so that my grandmother can read it too". Saving only the translation contradicts that. I left the goal unchanged, and the question offers three answers.

What the spec now says beyond your sentence, mostly in `importing/general.md`:
1. **Saved in the importer's language:** this covers every way of importing, including Mealie zips and whole migrations from other apps.
2. **No switch:** translation happens without being asked, so "translating" is gone from "Import options are remembered in the browser".
3. **Cannot be translated:** without AI set up, or if translation fails, the recipe is saved as written. Nothing requires telling the person.
4. **Wording only:** food, unit, tag, category and tool names from the source are translated too. What the group already has is not renamed.
5. **Which language:** the app's language, or the one the request names. An API request that names none translates nothing.

No technical decisions changed. I also reworded two headings, "An AI import assigns organizers" and "A pasted Mealie export is imported as Mealie's own, not scraped".

Check these before the code is written:
- **Large migrations:** these run while the person waits, so translating hundreds of recipes could take very long and cost a lot in AI fees.
- **An older rule:** "Sending out never holds up or undoes an action" says outside calls happen after the answer and stop after 10 seconds. Translating before saving doesn't fit that wording. I read the rule as being about notifications and left it unchanged.
