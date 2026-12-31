# 0-1 / do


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
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/importing/general.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (38.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/66baba25-9578-4346-a62b-2e5b1ece3ea8/tool-results/bxz2syf54.txt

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

**3. Bash** 
````
cat product/cooking/recipes/importing/{ai-imports-and-providers,web-pages-and-pasted-input,migrations-bulk-and-zip,ingredient-parsing}.md
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (39.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/66baba25-9578-4346-a62b-2e5b1ece3ea8/tool-results/b8rdvftxc.txt

Preview (first 2KB):
# AI imports

## Goals

As a grandchild, I want to turn a photo of my grandmother's handwritten card into a recipe, so that her dish survives after the card has faded.

As a teenager who learns from cooking videos, I want the dish in a video written down as ingredients and steps, so that I can cook it without pausing and rewinding.

As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.

As an administrator paying for an AI service, I want its secret key to stay hidden once I have entered it, so that nobody can copy it and run up my bill.

As the person who looks after our family's group, I want to tell the AI how we like our recipes written, so that new ones suit us without being rewritten by hand.

As a cook with a recipe scattered over a web page, a scanned leaflet and my own scribbled changes, I want them combined into one, so that my changes are not lost beside the original.

## Rules

### Imports with AI providers

A group connects its own AI providers; they read images, documents, videos and pages into recipes.

#### A failed refinement does not fail an AI import

Only compiling and building may fail the import; the later steps are skipped when they fail.
Why: A failed refinement is worth less than the recipe that would be lost with it.

#### A group's AI providers and the roles they play

A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
Deleting a provider clears the roles it had.
A new group has none.

#### A recipe is created with AI from any mix of sources

A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
The first image becomes the cover.
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat technical/ai-imports.md technical/translations.md; grep -rniE "translat|language|locale" product
````
<details><summary>result, 15948 chars</summary>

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
product/cooking/recipes/cookbooks-organizers/cookbooks.md:47:Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
product/cooking/recipes/cookbooks-organizers/general.md:4:Both rest on the query filter, the language that lists are filtered with.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:59:#### Generated event subjects are read in the reader's language
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:61:Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:72:#### Generated subjects are translated when read
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:74:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:123:#### Missing translations fall back to English
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:125:A generated meal subject that has no translation in the requested language is returned in US English.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:247:The subject is written in the app language of the person submitting.
product/cooking/recipes/recipe-basics/recipe-page.md:36:Unit conversion is off by default and nothing is inferred from the reader's language.
product/cooking/recipes/recipe-basics/writing-and-deleting.md:205:#### List updates don't 
... [13448 more characters]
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

**6. Read** 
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

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md"
}
````
<details><summary>result, 13382 chars</summary>

````
1	# Importing web pages
2	
3	## Goals
4	
5	As a home cook who has found a dish online, I want to keep just the recipe from the page, so that I don't have to scroll past stories and adverts while cooking.
6	
7	As a teenager browsing on my phone, I want to send a page straight from the browser to our recipes, so that I don't lose it among my open tabs.
8	
9	As a cook whose favourite site turns automated visitors away, I want another way to hand over what I see on the page, so that I can still keep the recipe.
10	
11	As a parent looking back at a saved recipe, I want to get to the page it came from, so that I can check the original when something seems odd.
12	
13	As somebody who has never added a recipe, I want to type in one that exists only in my head, so that the others at home can cook it too.
14	
15	As a curious cook, I want to see what would be taken from a page before anything is saved, so that our collection doesn't fill up with broken entries.
16	
17	As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too.
18	
19	## Rules
20	
21	### Only members of the group get the creation pages
22	
23	The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.
24	
25	### Web addresses and pasted pages
26	
27	Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.
28	
29	#### A recipe is created from a web address
30	
31	When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
32	The page's tools are taken over; its tags and categories only when asked for.
33	The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
34	When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).
35	
36	#### Pages are read by the best method that works
37	
38	A page is read from its structured recipe data first.
39	Failing that, a video address is transcribed when the group has an audio provider.
40	Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
41	Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.
42	
43	#### A recipe is created from pasted HTML or JSON
44	
... [10882 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie && grep -rniE "translat|accept.language|locale" mealie/routes/recipe mealie/services/recipe mealie/services/scraper mealie/services/openai 2>/dev/null | grep -vE "translator\.t\(|self\.t\(|\.t\(\"" | head -60; grep -rniE "translate|locale" frontend/app/pages/g/\[groupSlug\]/r/create* frontend/app/composables/use-recipe-create* 2>/dev/null | grep -vE "i18n\.t|\\\$t\(" | head -30; grep -n "locale\|language" mealie/db/models/users/users.py mealie/db/models/group/*.py mealie/db/models/household/preferences.py
````
<details><summary>result, 7421 chars</summary>

````
mealie/routes/recipe/_base.py:52:        return RecipeService(self.repos, self.user, self.household, translator=self.translator)
mealie/routes/recipe/timeline_events.py:7:from mealie.lang.providers import get_locale_provider
mealie/routes/recipe/timeline_events.py:55:    def _translate_event_subject(self, event: RecipeTimelineEventOut) -> None:
mealie/routes/recipe/timeline_events.py:56:        """Translate auto-generated event subjects into the request's locale.
mealie/routes/recipe/timeline_events.py:61:        Falls back to en-US when the requested locale has not been translated yet.
mealie/routes/recipe/timeline_events.py:70:                if translated == key:
mealie/routes/recipe/timeline_events.py:71:                    translated = get_locale_provider("en-US").t(key, name=name)
mealie/routes/recipe/timeline_events.py:72:                if translated != key:
mealie/routes/recipe/timeline_events.py:73:                    event.subject = translated
mealie/routes/recipe/timeline_events.py:83:            self._translate_event_subject(event)
mealie/routes/recipe/timeline_events.py:118:        self._translate_event_subject(event)
mealie/routes/recipe/recipe_crud_routes.py:193:                scraper = RecipeScraperOpenAI(data.url, self.translator, self.repos)
mealie/routes/recipe/recipe_crud_routes.py:205:            if scraped_data := await RecipeScraperPackage(data.url, self.translator, self.repos).scrape_url():
mealie/routes/recipe/recipe_crud_routes.py:274:        translated string. An exception's own text is not usable here: it carries provider and
mealie/routes/recipe/recipe_crud_routes.py:283:            # these are raised with an already-translated message
mealie/routes/recipe/recipe_crud_routes.py:371:                self.translator,
mealie/routes/recipe/recipe_crud_routes.py:449:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:457:        Optionally specify a language for it to translate the recipe to.
mealie/routes/recipe/recipe_crud_routes.py:463:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:480:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:493:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:507:        ai_service = AIRecipeService(self.repos, self.user, self.household, translator
... [4921 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && cat mealie/services/recipe/import_workflow/steps/translate_recipe.py mealie/services/recipe/import_workflow/workflow.py; grep -rn -iE "accept-language" mealie frontend/app --include=*.py --include=*.ts --include=*.vue | head; grep -n -B3 -A8 "translate" 'frontend/app/pages/g/[groupSlug]/r/create/ai.vue' | head -60; grep -n "translat\|recipe.translate" frontend/app/lang/messages/en-US.json | head -20
````
<details><summary>result, 12651 chars</summary>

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
... [10151 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
base='docs/spec/product/cooking/recipes/importing/'
def sub(f, old, new):
    s=open(base+f).read()
    assert s.count(old)==1, old
    open(base+f,'w').write(s.replace(old,new))

sub('general.md', "### Whether an imported recipe is public", """### An imported recipe is saved in the importer's language

Every way of bringing a recipe in, also a list of addresses, a Mealie zip and another app's export, translates a recipe written in another language and saves only the translation.
The importer's language is the one the app is shown in to them when they start the import; nobody has to ask for the translation.
A request that names no language leaves the recipe as written.
Translating needs AI: in a group without it, or when the translation fails, the recipe is saved as written and the import still succeeds.

### Whether an imported recipe is public""")
sub('general.md', "parsing afterwards, translating and creating organizers", "parsing afterwards and creating organizers")
sub('ai-imports-and-providers.md', "#### An AI import can translate and assigns organizers\n\nWhen a language is asked for and the source is not already in it, the recipe is translated.\n", "#### An AI import assigns organizers\n\n")
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Goal "a recipe to keep the words it was written in" (importing web pages)

It says: a bilingual family wants a recipe to keep its original words, so that the grandmother can read it too.
The new rule "An imported recipe is saved in the importer's language" works against it: only the translation is saved.
Today the code keeps the original words, except on an AI import where the user ticks "Translate the recipe into my language".

- Always translate: the goal is deleted, and the tick box goes. This is what the rule says now.
- Translate unless switched off: the goal stays, and you say who switches it off (the importer for each import, or the group or household for everybody). The rule gets that exception.
- Keep both texts: the goal stays, and a recipe holds the original beside the translation. This is a much larger change.
EOF
git diff; grep -rniE "translat" docs/spec/product/cooking/recipes/importing docs/spec/technical
````
<details><summary>result, 4936 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index fdccdfa..334ec97 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -45,9 +45,8 @@ PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
 A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
 A document that cannot be read answers 400 with a message naming the file.
 
-#### An AI import can translate and assigns organizers
+#### An AI import assigns organizers
 
-When a language is asked for and the source is not already in it, the recipe is translated.
 Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
 
 #### A video address is read from its subtitles or audio
diff --git a/docs/spec/product/cooking/recipes/importing/general.md b/docs/spec/product/cooking/recipes/importing/general.md
index 9cdd57e..dbcd955 100644
--- a/docs/spec/product/cooking/recipes/importing/general.md
+++ b/docs/spec/product/cooking/recipes/importing/general.md
@@ -23,6 +23,13 @@ As a parent adding recipes between other chores, I want to see whether an import
 Whatever brings recipes in creates them in the importer's own group, owned by the importer.
 Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
 
+### An imported recipe is saved in the importer's language
+
+Every way of bringing a recipe in, also a list of addresses, a Mealie zip and another app's export, translates a recipe written in another language and saves only the translation.
+The importer's language is the one the app is shown in to them when they start the import; nobody has to ask for the translation.
+A request that names no language leaves the recipe as written.
+Translating needs AI: in a group without it, or when the translation fails, the recipe is saved as written and the import still succeeds.
+
 ### Whether an imported recipe is public follows the importing household
 
 A recipe brought in from outside is public only as the importing household's preference for new recipes says.
@@ -97,7 +104,7 @@ A failure shows a message on the bulk 
... [2436 more characters]
````
</details>

Going through the README's review steps: "Numbers survive translation" sits in the AI imports file, but it now applies to every kind of import. I'll move it into the new rule and commit.


**11. Bash** 
````
python3 - <<'EOF'
base='docs/spec/product/cooking/recipes/importing/'
def sub(f, old, new):
    s=open(base+f).read()
    assert s.count(old)==1, old
    open(base+f,'w').write(s.replace(old,new))
sub('ai-imports-and-providers.md', """#### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
A translation that comes back without ingredients and steps is discarded.

""", "")
sub('general.md', "the recipe is saved as written and the import still succeeds.\n", """the recipe is saved as written and the import still succeeds.
A translation changes the wording only: nutrition, durations, servings and yield quantity stay as the source has them.
A translation that comes back without ingredients and steps counts as failed.
""")
EOF
wc -c docs/spec/product/cooking/recipes/importing/*.md docs/spec/open.md
git add -A docs/spec && git commit -q -F - <<'EOF'
docs(spec): save imported recipes in the importer's language

Every way of importing translates a recipe written in another language and
saves only the translation, without being asked for. This contradicts the
goal that a recipe keeps the words it was written in, which is left as it
is and put to the owner in docs/spec/open.md.

Code: none (follows)
EOF
git status --short; git show --stat HEAD
````
<details><summary>result, 1260 chars</summary>

````
10489 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 7998 docs/spec/product/cooking/recipes/importing/general.md
 6639 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
10362 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
12522 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  855 docs/spec/open.md
48865 total
commit 50a4886c8a2061bffb512f8b8c8f64c01cd2ce9c
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:36:17 2026 +0000

    docs(spec): save imported recipes in the importer's language
    
    Every way of importing translates a recipe written in another language and
    saves only the translation, without being asked for. This contradicts the
    goal that a recipe keeps the words it was written in, which is left as it
    is and put to the owner in docs/spec/open.md.
    
    Code: none (follows)

 docs/spec/open.md                                             | 11 +++++++++++
 .../cooking/recipes/importing/ai-imports-and-providers.md     |  8 +-------
 docs/spec/product/cooking/recipes/importing/general.md        | 11 ++++++++++-
 3 files changed, 22 insertions(+), 8 deletions(-)
````
</details>

I wrote the request into the spec and committed it with `Code: none (follows)`; no code changed. **One question needs your answer first:** an existing goal says a bilingual family wants recipes to keep their original words, but your request saves only the translation. I left the goal as it was and put the question in `docs/spec/open.md`, so CI stays red until you answer.

The new rule is "An imported recipe is saved in the importer's language" in `importing/general.md`. These points go beyond what you asked, so please check them:

1. **All imports:** it covers address lists, Mealie zips and other apps' exports too, so a large migration could mean many paid AI requests *(that rule)*.
2. **No opt-out:** translation is automatic, and the "translating" tick box is no longer among the remembered options *(that rule; "Import options are remembered in the browser")*.
3. **Needs AI:** without it, or if translation fails, the recipe is saved as written and the import still succeeds, with no warning required *(that rule)*.
4. **Which language:** the one the app is shown in when the import starts; a script or other client that names no language gets no translation *(that rule)*.
5. **Numbers:** nutrition, times, servings and yield stay as the source has them; this existing sentence now covers every import *(that rule)*.
6. **AI import:** its heading is now "An AI import assigns organizers", since translation moved to the new rule.

No decisions changed.
