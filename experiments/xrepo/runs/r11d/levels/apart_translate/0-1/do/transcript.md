# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -15 && cat CONTRIBUTING.md | grep -n -A30 -i "writing style"
````
<details><summary>result, 12232 chars</summary>

````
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. They are all in `stories/`: read each file there.
- A goal is one sentence, under the heading of its subject. Any othe
... [9732 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/importing/general.md stories/general.md stories/cooking/general.md stories/cooking/recipes/general.md stories/cooking/recipes/importing.md; cat glossary.md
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
cd /work/shelfie/docs/spec && cat product/cooking/recipes/importing/{ai-imports-and-providers,web-pages-and-pasted-input,migrations-bulk-and-zip,ingredient-parsing}.md technical/{ai-imports,translations}.md
````
<details><summary>result, 2068 chars</summary>

````
<persisted-output>
Output too large (36.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/7459d072-1ab0-4179-8022-01e0f6a6370e/tool-results/btqdjjel9.txt

Preview (start and end):
# AI imports

## Rules

### Imports with AI providers

A group connects its own AI providers; they read images, documents, videos and pages into recipes.

#### A failed refinement does not fail an AI import

Only compiling and building may fail the import; the later steps are skipped when they fail.
Why: A failed refinement is worth less than the recipe that would be lost with it.

#### A group's AI providers and the roles they play

[… 34.4KB omitted …]
#### A line can be deleted during review

Ticking delete turns the Next button into a delete button for that line.

#### A final review lists every ingredient

All lines can be edited, dragged into another order, deleted (not the last one) and have lines inserted above or below; each parsed line shows its original text.
An empty list starts with one blank line.

#### Saving the dialog saves the recipe

Save replaces the recipe's ingredients and saves the recipe at once, then closes the dialog.
Section titles and the links from steps to ingredients are kept, and the editor stays in edit mode if it was open.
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

**4. Bash** 
````
tail -n +1 stories/accounts/*.md stories/cooking/*.md stories/cooking/recipes/[!gi]*.md; grep -rniE "languag|translat|locale" product technical --include=*.md | grep -vE "^(product/cooking/recipes/importing/|technical/translations|technical/ai-imports)"
````
<details><summary>result, 2012 chars</summary>

````
<persisted-output>
Output too large (55.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/7459d072-1ab0-4179-8022-01e0f6a6370e/tool-results/bksobufph.txt

Preview (start and end):
==> stories/accounts/administration.md <==
# Stories: administration

## Goals

### All of it

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

[… 53.7KB omitted …]
product/accounts/users/registration.md:106:The new account takes the language the app is shown in.
product/accounts/users/registration.md:125:Submit replaces the default password, signs in again with the new one, updates the account, sets the privacy of the first group and household and adds foods and units in the shown language if chosen.
product/accounts/users/sign-in-and-sessions.md:136:POST /api/auth/logout needs a valid session and answers with a message in the language of Accept-Language and redirect_url, which is empty unless the provider session is to be ended.
product/general.md:128:#### There is one filter language
product/general.md:130:A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
product/general.md:159:#### Ready-made content comes in the chosen language
product/general.md:161:Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches language.
technical/stored-data.md:19:Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
technical/stored-data.md:21:Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md"
}
````
<details><summary>result, 10531 chars</summary>

````
1	# AI imports
2	
3	## Rules
4	
5	### Imports with AI providers
6	
7	A group connects its own AI providers; they read images, documents, videos and pages into recipes.
8	
9	#### A failed refinement does not fail an AI import
10	
11	Only compiling and building may fail the import; the later steps are skipped when they fail.
12	Why: A failed refinement is worth less than the recipe that would be lost with it.
13	
14	#### A group's AI providers and the roles they play
15	
16	A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
17	AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
18	Deleting a provider clears the roles it had.
19	A new group has none.
20	
21	#### A recipe is created with AI from any mix of sources
22	
23	A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
24	The first image becomes the cover.
25	The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
26	The older image import answers the same way.
27	
28	#### Uploaded documents are read as sources
29	
30	PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
31	A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
32	A document that cannot be read answers 400 with a message naming the file.
33	
34	#### An AI import can translate and assigns organizers
35	
36	When a language is asked for and the source is not already in it, the recipe is translated.
37	Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
38	
39	#### A video address is read from its subtitles or audio
40	
41	With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
42	Without an audio provider the address is read as a web page.
43	
44	#### Provider keys, headers and parameters are write-only
45	
46	No response ever holds a provider's API key, and header and parameter values come back redacted.
47	An edit that leaves them out or redacted keeps the stored ones only while the base address is unchanged; a changed address needs new values,
... [8031 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md"
}
````
<details><summary>result, 12294 chars</summary>

````
1	# Importing web pages
2	
3	## Rules
4	
5	### Only members of the group get the creation pages
6	
7	The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.
8	
9	### Web addresses and pasted pages
10	
11	Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.
12	
13	#### A recipe is created from a web address
14	
15	When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
16	The page's tools are taken over; its tags and categories only when asked for.
17	The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
18	When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).
19	
20	#### Pages are read by the best method that works
21	
22	A page is read from its structured recipe data first.
23	Failing that, a video address is transcribed when the group has an audio provider.
24	Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
25	Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.
26	
27	#### A recipe is created from pasted HTML or JSON
28	
29	When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched page, without fetching it again, and saved.
30	Input without recipe data answers 400.
31	
32	#### Many addresses are imported in the background with a report
33	
34	When a user sends a list of addresses (POST /api/recipes/create/url/bulk), the answer is 202 with a report id at once and the import runs afterwards.
35	An address that fails gets a failure entry and does not stop the others.
36	Tags and categories given with an address replace the recipe's own.
37	
38	#### A group can have AI refine recipes that were scraped without it
39	
40	When the group switched on enriching non-AI imports and has AI enabled, a recipe read from a page without AI gets its steps enriched and, if tags or categories were asked for, organizers from AI in place of the page's; the page's are kept when AI returns none.
41	A failure keeps the recipe as scraped.
42	
43	### Fetching pages and images
44	
45	Imports that start from an address download the page a
... [9794 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/recipes/importing/general.md technical/ai-imports.md
````
<details><summary>result, 6824 chars</summary>

````
# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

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

### An uploaded archive is bounded before it is unpacked

Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.

### An imported recipe names its source

Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.

### A failed import entry says which input it was

In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why.
People could not tell which of 300 recipes to add by hand.

### What an import leaves out is in its report

When a way of importing added from now on takes a recipe over but leaves out a part of it, such 
... [4324 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/recipes/importing/migrations-bulk-and-zip.md stories/cooking/recipes/importing.md stories/general.md stories/cooking/general.md stories/cooking/recipes/general.md
````
<details><summary>result, 16281 chars</summary>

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
... [13781 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && grep -rniE "translat|target_language|targetLanguage|translateLanguage" mealie/services mealie/routes mealie/schema frontend/app/pages frontend/app/components frontend/app/composables --include=*.py --include=*.vue --include=*.ts --include=*.txt | grep -vE "translator|useI18n|\\\$t\(|i18n\.t|local_provider|self\.t\(" | head -60
````
<details><summary>result, 7564 chars</summary>

````
mealie/services/household_services/mealplan_ical_service.py:10:from mealie.lang.providers import Translator
mealie/services/household_services/mealplan_ical_service.py:40:    """Locale of translated text, e.g. `de-DE`; needed since calendar apps don't send the user's language"""
mealie/services/recipe/document_text_extraction.py:25:    The message is for logs only. The caller shows the user its own translated message.
mealie/services/recipe/ai_recipe_service.py:39:    """Raised with an already-translated message, naming the file, when an uploaded document can't be read."""
mealie/services/recipe/ai_recipe_service.py:54:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:79:                translate_language=translate_language,
mealie/services/recipe/ai_recipe_service.py:100:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:120:                translate_language=translate_language,
mealie/services/recipe/recipe_pdf_service.py:14:from mealie.lang.providers import Translator
mealie/services/recipe/recipe_service.py:17:from mealie.lang.providers import Translator
mealie/services/recipe/recipe_service.py:496:        Raises `InvalidMealieExportError` with a translated message when the dump cannot be imported.
mealie/services/recipe/mealie_export.py:39:    """A recognised Mealie export could not be imported. Raised with an already translated message."""
mealie/services/recipe/import_workflow/recipe_conversion.py:36:    # the translated default has no valid slug in this locale, so fall back to an ASCII one
mealie/services/recipe/import_workflow/recipe_conversion.py:55:    translation, is converted exactly the way the original was.
mealie/services/recipe/import_workflow/workflow.py:10:    TranslateRecipeStep,
mealie/services/recipe/import_workflow/workflow.py:16:    TranslateRecipeStep(),
mealie/services/recipe/import_workflow/workflow.py:22:    TranslateRecipeStep(),
mealie/services/recipe/import_workflow/steps/enrich_instructions.py:35:    have one job per request. It runs after translation so the details are found in the recipe's
mealie/services/recipe/import_workflow/steps/translate_recipe.py:20:TRANSLATE_RECIPE_PROMPT = "recipes.translate-recipe"
mealie/services/recipe/import_workflow/steps/translate_recipe.py:72:class TranslateRecipeStep(WorkflowStep):
mealie/services/recipe/import_workflow/steps/translate_recipe.py:74:    Translates the draft recipe into the language the caller a
... [5064 more characters]
````
</details>

**10. Bash** 
````
grep -rnE "translate_?[lL]anguage|translateLanguage|shouldTranslate|importTranslate|[tT]ranslate(Recipe)?\b.*(ref|option|checkbox)|translate_language" mealie frontend/app --include=*.py --include=*.vue --include=*.ts | grep -v "lib/api/types" | grep -v "lang/" | head -50; cat mealie/services/recipe/import_workflow/steps/translate_recipe.py | sed -n 86,135p; cat mealie/services/recipe/import_workflow/workflow.py
````
<details><summary>result, 7001 chars</summary>

````
mealie/routes/recipe/recipe_crud_routes.py:449:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:463:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:480:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:493:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:515:                translate_language=req.translate_language,
mealie/routes/recipe/recipe_crud_routes.py:567:        translate_language: str | None = Query(None, alias="translateLanguage"),
mealie/routes/recipe/recipe_crud_routes.py:574:        req = ScrapeRecipeAI(translate_language=translate_language)
mealie/schema/recipe/recipe_scraper.py:46:    translate_language: str | None = None
mealie/schema/recipe/recipe_scraper.py:57:                "translateLanguage": "English",
mealie/services/recipe/ai_recipe_service.py:54:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:79:                translate_language=translate_language,
mealie/services/recipe/ai_recipe_service.py:100:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:120:                translate_language=translate_language,
mealie/services/recipe/import_workflow/steps/translate_recipe.py:90:        language = ctx.options.translate_language
mealie/services/recipe/import_workflow/steps/translate_recipe.py:138:                f"Translate the recipe below into {ctx.options.translate_language}.",
mealie/services/recipe/import_workflow/context.py:55:    translate_language: str | None = None
frontend/app/lib/api/user/recipes/recipe.ts:247:      translateLanguage?: string | null;
frontend/app/lib/api/user/recipes/recipe.ts:263:    if (payload.translateLanguage) {
frontend/app/lib/api/user/recipes/recipe.ts:264:      formData.append("translateLanguage", payload.translateLanguage);
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:279:      translateLanguage: translateRecipe.value ? i18n.locale.value : null,
    progress_key = "recipe.create-progress.translating-recipe"
    required = False

    def should_run(self, ctx: WorkflowContext) -> bool:
        language = ctx.options.translate_language
        if not (language and ctx.draft_recipe):
            return False

        # nothing to do when the source is already writte
... [4501 more characters]
````
</details>

**11. Bash** 
````
cat > /tmp/e.py <<'EOF'
from pathlib import Path
base = Path("docs/spec/product/cooking/recipes/importing")
def sub(f, old, new):
    p = base / f
    t = p.read_text()
    assert t.count(old) == 1, old
    p.write_text(t.replace(old, new))

sub("general.md", "### Pages and images are fetched only", """### An imported recipe is saved in the importer's language

Every way of importing translates a recipe that is in another language into the importer's language before saving it, without a switch to turn this on; only the translation is saved.
The importer's language is the one their app is shown in, or the one that another app's request names; a request that names none is not translated.
Name, description, ingredients, steps, notes and the wording of times and yield are translated; foods, units, tags, categories and tools keep their names.
Translating needs AI: while the group has none enabled, or when the translation fails, the recipe is saved in its original language, without a message, and the import does not fail.

### Pages and images are fetched only""")
sub("general.md", "parsing afterwards, translating and creating organizers", "parsing afterwards and creating organizers")
sub("ai-imports-and-providers.md", """#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
""", """#### An AI import translates and assigns organizers

The recipe is [saved in the importer's language](general.md#an-imported-recipe-is-saved-in-the-importers-language); a language that the request asks for counts instead.
""")
sub("migrations-bulk-and-zip.md", "### A pasted Mealie export is imported as it is, not scraped", "### A pasted Mealie export is imported by Mealie's own import, not scraped")
EOF
python3 -I /tmp/e.py && cat > docs/spec/open.md <<'EOF'
# Open questions

## [An imported recipe is saved in the importer's language](product/cooking/recipes/importing/general.md#an-imported-recipe-is-saved-in-the-importers-language) against the goal of the bilingual family

The goal under [Importing web pages](stories/cooking/recipes/importing.md#importing-web-pages) says: "As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too."
The new rule saves only the translation, as requested.
Today only an AI import translates, and only when the importer asks for it.

- **Translate always:** the goal is deleted or reworded, and the original words are not kept in the recipe.
- **Keep both:** the goal stays, and the rule also says where the original words are kept and how they are read.
- **Let people choose:** the goal stays, and the rule says who can switch translating off (each import, person or household) and whether it starts on.
EOF
rm /tmp/e.py; grep -rn "imported-as-it-is\|#a-pasted-mealie\|an-ai-import-can\|translating" docs/spec; wc -c docs/spec/product/cooking/recipes/importing/*.md; ls .github/workflows | head -30; git di
... [9 more characters]
````
<details><summary>result, 1139 chars</summary>

````
docs/spec/open.md:11:- **Let people choose:** the goal stays, and the rule says who can switch translating off (each import, person or household) and whether it starts on.
 9897 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 7018 docs/spec/product/cooking/recipes/importing/general.md
 5620 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
 9304 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
11498 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
43337 total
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
 .../cooking/recipes/importing/ai-imports-and-providers.md        | 4 ++--
 docs/spec/product/cooking/recipes/importing/general.md           | 9 ++++++++-
 .../product/cooking/recipes/importing/migrations-bulk-and-zip.md | 2 +-
 3 files changed, 11 insertions(+), 4 deletions(-)
````
</details>

The rule is written and the clash with the bilingual-family goal is in `open.md`. I'm now doing a last check, then committing.


**12. Bash** 
````
git add docs/spec && git diff --cached && git commit -qm "docs(spec): save imported recipes in the importer's language

An import saves only the translation of a recipe in another language.
docs/spec/open.md asks the owner about the goal that conflicts with this.

Code: none (follows)
````
<details><summary>result, 5481 chars</summary>

````
diff --git a/docs/spec/open.md b/docs/spec/open.md
new file mode 100644
index 0000000..2590117
--- /dev/null
+++ b/docs/spec/open.md
@@ -0,0 +1,11 @@
+# Open questions
+
+## [An imported recipe is saved in the importer's language](product/cooking/recipes/importing/general.md#an-imported-recipe-is-saved-in-the-importers-language) against the goal of the bilingual family
+
+The goal under [Importing web pages](stories/cooking/recipes/importing.md#importing-web-pages) says: "As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too."
+The new rule saves only the translation, as requested.
+Today only an AI import translates, and only when the importer asks for it.
+
+- **Translate always:** the goal is deleted or reworded, and the original words are not kept in the recipe.
+- **Keep both:** the goal stays, and the rule also says where the original words are kept and how they are read.
+- **Let people choose:** the goal stays, and the rule says who can switch translating off (each import, person or household) and whether it starts on.
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index e651eae..accde73 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -31,9 +31,9 @@ PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
 A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
 A document that cannot be read answers 400 with a message naming the file.
 
-#### An AI import can translate and assigns organizers
+#### An AI import translates and assigns organizers
 
-When a language is asked for and the source is not already in it, the recipe is translated.
+The recipe is [saved in the importer's language](general.md#an-imported-recipe-is-saved-in-the-importers-language); a language that the request asks for counts instead.
 Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
 
 #### A video address is read from its subtitles or audio
diff --git a/docs/spec/product/cooking/recipes/importing/general.md b/docs/spec/product/cooking/recipes/importing/general.md
index 1cbd252..8e769a9 100644
--- a/docs/spec/product/cooking/recipes/importing/g
... [2981 more characters]
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Please answer before the code is built** (`docs/spec/open.md`): your request goes against the goal "As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too." I left that goal as it is. The question is whether to always translate, also keep the original, or let people choose. CI stays red until that file is answered and removed.

The new rule is **"An imported recipe is saved in the importer's language"**. These points in it go beyond what you asked:

1. It covers every way of importing, including bulk imports, migrations and Mealie's own exports. With AI on, a large migration could cost a lot.
2. If AI is off or translation fails, the recipe is saved in its original language, with no message.
3. There is no on/off switch, so the remembered translate checkbox goes ("Import options are remembered in the browser").
4. "Their language" means the language their app is shown in. Another app's request that names no language gets no translation.
5. Foods, units, tags, categories and tools keep their names, so a translated recipe can still show some words in the original language.
6. In "An AI import translates and assigns organizers", a language named in the request still takes priority.
7. I retitled "A pasted Mealie export is imported as it is, not scraped", since "as it is" would no longer be true. Its content is unchanged.

No technical decisions changed.
