# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
05a7cc2 Start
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
- **Appendix:** every file may end with `## Appendix`, for what would int
... [4519 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && ls docs/spec/open.md docs/spec/glossary.md 2>&1; cat docs/spec/product/general*.md docs/spec/technical/general*.md; grep -rn "^#" docs/spec
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (245.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/2d3dc8ba-aaed-4f4d-8d17-07aa1a530dbf/tool-results/bxbxvlgpc.txt

Preview (first 2KB):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 10448 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 12401 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 docs/spec/product/cooking/recipes/recipe-basics/general.md
  7440 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
 10362 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 docs/spec/product/cooking/recipes/importing/general.md
  3466 docs/spec/product/cooking/recipes/general.md
  8859 docs/spec/product/cooking/households/members-and-invitations.md
  8558 docs/spec/product/cooking/households/preferences-and-profile.md
 15671 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
  1559 docs/spec/product/cooking/households/general.md
  4300 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 14594 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general*.md product/cooking/general*.md product/cooking/recipes/general*.md product/cooking/recipes/importing/general*.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (38.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/2d3dc8ba-aaed-4f4d-8d17-07aa1a530dbf/tool-results/b6mrk2j7g.txt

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

**4. Bash** 
````
cat product/cooking/recipes/importing/ai-imports-and-providers.md product/cooking/recipes/importing/web-pages-and-pasted-input.md
````
<details><summary>result, 23334 chars</summary>

````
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
The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
The older image import answers the same way.

#### Uploaded documents are read as sources

PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
A document that cannot be read answers 400 with a message
... [20834 more characters]
````
</details>

**5. Bash** 
````
grep -rniE "translat|language|locale" . 
````
<details><summary>result, 16227 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:47:Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
./product/cooking/recipes/cookbooks-organizers/general.md:4:Both rest on the query filter, the language that lists are filtered with.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:59:#### Generated event subjects are read in the reader's language
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:61:Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:72:#### Generated subjects are translated when read
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:74:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:123:#### Missing translations fall back to English
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:125:A generated meal subject that has no translation in the requested language is returned in US English.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:247:The subject is written in the app language of the person submitting.
./product/cooking/recipes/recipe-basics/recipe-page.md:38:Unit conversion is off by default and nothing is inferred from the reader's language.
./product/cooking/recipes/recipe-basics/writing-and-deleting.md:207:#### List updates don't translate refusals
./product/cooking/recipes/importing/ingredient-parsing.md:9:As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly every one.
./product/cooking/recipes/importing/ingredient-parsing.md:31:A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
./product/cooking/recipes/importing/ingredient-parsing.md:79:#### The default parser depends on the language
./product/cooking/recipes/importing/ingredient-parsing.md:81:With nothing stored, English users start on the language model parser and others on the br
... [13727 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/recipes/importing/general.md; cat technical/ai-imports.md
````
<details><summary>result, 7764 chars</summary>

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
... [5264 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/recipes/importing/migrations-bulk-and-zip.md; cat product/general.md
````
<details><summary>result, 27268 chars</summary>

````
# Migrations and bulk imports

## Goals

As somebody leaving another recipe app, I want to know which recipes did not make it across, so that I can rescue them before I delete the old app.

As a home cook with a long list of bookmarked dishes, I want to hand them all over at once, so that I can get on with my day while they are collected.

As a friend who has been sent a recipe from another household's Mealie, I want to add it to mine with its ingredients and steps as they were, so that I don't have to rebuild it.

As a grandparent moving a lifetime of recipes, I want their pictures to come along, so that the collection still looks familiar to me.

As somebody trying a second move after a first one went wrong, I want what is already there to stay untouched, so that my later corrections are not overwritten.

As somebody trying out a new app I want to take back a whole import in one go, so that I can start again after a mess.

As an administrator helping relatives move in, I want an oversized or tampered archive to be unable to harm the server, so that everybody else can go on using it.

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
... [24768 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie && grep -rniE "translat|target_language|translate_language" mealie/routes/recipe mealie/services/recipe mealie/services/scraper mealie/schema/recipe mealie/schema/openai frontend/app/pages/g 2>/dev/null | head -80
````
<details><summary>result, 9866 chars</summary>

````
mealie/routes/recipe/_base.py:52:        return RecipeService(self.repos, self.user, self.household, translator=self.translator)
mealie/routes/recipe/timeline_events.py:55:    def _translate_event_subject(self, event: RecipeTimelineEventOut) -> None:
mealie/routes/recipe/timeline_events.py:56:        """Translate auto-generated event subjects into the request's locale.
mealie/routes/recipe/timeline_events.py:61:        Falls back to en-US when the requested locale has not been translated yet.
mealie/routes/recipe/timeline_events.py:69:                translated = self.t(key, name=name)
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
mealie/routes/recipe/recipe_crud_routes.py:507:        ai_service = AIRecipeService(self.repos, self.user, self.household, translator=
... [7366 more characters]
````
</details>

**9. Bash** 
````
grep -rniE "translateLanguage|translate_language|importTranslate|shouldTranslate" frontend/app --include=*.vue --include=*.ts | grep -v lib/api/types | head -30; grep -n -iE "translat" frontend/app/lang/messages/en-US.json | head -30; grep -rn "translate_language" mealie/services mealie/schema | head -20
````
<details><summary>result, 2819 chars</summary>

````
frontend/app/lib/api/user/recipes/recipe.ts:247:      translateLanguage?: string | null;
frontend/app/lib/api/user/recipes/recipe.ts:263:    if (payload.translateLanguage) {
frontend/app/lib/api/user/recipes/recipe.ts:264:      formData.append("translateLanguage", payload.translateLanguage);
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:279:      translateLanguage: translateRecipe.value ? i18n.locale.value : null,
272:      "ai-prompts-description": "Customize the instructions Mealie gives your AI provider for each task. Mealie's prompts are written in English, but that doesn't change the language of your recipes: they keep the language of their source unless you choose to translate them. You can write your own instructions in any language.",
274:      "global-instructions-description": "Added to every prompt that produces recipe data, such as building recipes, parsing ingredients, and translating. System prompts aren't affected.",
298:        "recipes-translate-recipe": "Translate Recipe",
308:        "recipes-translate-recipe": "Translates an imported recipe into the language you choose.",
653:    "should-translate-description": "Translate the recipe into my language",
1011:    "translated": "translated",
1014:    "how-to-contribute-description": "Is something not translated yet, mistranslated, or your language missing from the list? {read-the-docs-link} on how to contribute!",
1023:      "seed-dialog-text": "Seed the database with foods based on your local language. This will create over 500 common foods, along with the labels used to group them, that can be used to organize your database. Foods are translated via a community effort.",
1176:    "use-seed-data-description": "Mealie ships with a collection of Foods, Units, and Labels that can be used to populate your group with helpful data for organizing your recipes. These are translated into the language you currently have selected. You can always add to or modify this data later.",
mealie/services/recipe/ai_recipe_service.py:54:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:79:                translate_language=translate_language,
mealie/services/recipe/ai_recipe_service.py:100:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:120:                translate_language=translate_language,
mealie/services/recipe/import_workflow/steps/translate_recipe.py:90:        language = ctx.options.translate_language
mealie/service
... [319 more characters]
````
</details>

I'm checking where translation is offered today, then I'll write the spec entry.


**10. Bash** 
````
sed -n 225,300p 'frontend/app/pages/g/[groupSlug]/r/create/ai.vue'; grep -n "should-translate\|translateRecipe" -r frontend/app/pages frontend/app/composables; sed -n 72,105p mealie/services/recipe/import_workflow/steps/translate_recipe.py
````
<details><summary>result, 4359 chars</summary>

````
const contentAsString = computed(() => {
  const data = newRecipeData.value;
  if (!data) {
    return null;
  }

  return typeof data === "string" ? data : JSON.stringify(data);
});

const hasSource = computed(() => !!(recipeUrl.value || contentAsString.value || uploadedImages.value.length || documentFiles.value.length));

function handleIsEditJson() {
  if (state.isEditJSON) {
    if (newRecipeData.value) {
      try {
        newRecipeData.value = JSON.parse(newRecipeData.value as string);
      }
      catch {
        newRecipeData.value = { data: newRecipeData.value };
      }
    }
    else {
      newRecipeData.value = {};
    }
  }
  else if (newRecipeData.value && Object.keys(newRecipeData.value).length > 0) {
    newRecipeData.value = JSON.stringify(newRecipeData.value);
  }
  else {
    newRecipeData.value = null;
  }
}
handleIsEditJson();

async function createRecipe() {
  if (!hasSource.value) {
    return;
  }

  const isValid = await domUrlForm.value?.validate();
  if (!isValid?.valid) {
    return;
  }

  state.error = false;
  state.errorMessage = "";
  state.loading = true;

  const { data, error } = await api.recipes.createOneWithAI(
    {
      content: contentAsString.value,
      url: recipeUrl.value,
      images: uploadedImages.value,
      documents: documentFiles.value,
      translateLanguage: translateRecipe.value ? i18n.locale.value : null,
      createNewOrganizers: createNewOrganizers.value,
    },
    (message: string) => createStatus.value = message,
  );

  createStatus.value = null;

  if (error || !data) {
    state.error = true;
    state.errorMessage = error?.message || "";
    state.loading = false;
    return;
  }

  if (createNewOrganizers.value) {
    tags.actions.refresh();
  }

  navigateToRecipe(data, groupSlug.value, `/g/${groupSlug.value}/r/create/ai`);
}
</script>
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:89:          v-model="translateRecipe"
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:92:          :label="$t('recipe.should-translate-description')"
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:215:  translateRecipe,
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:279:      translateLanguage: translateRecipe.value ? i18n.locale.value : null,
frontend/app/composables/use-new-recipe-options.ts:69:  const translateRecipe = computed({
frontend/app/composables/use-new-recipe-options.ts:72:      return recipeCreatePreferences.value.translateRecipe;
frontend/app/composables/use-new-recipe-options.ts:
... [1859 more characters]
````
</details>

**11. Bash** 
````
python3 - <<'EOF'
base='docs/spec/product/cooking/recipes/importing/'
def sub(f,old,new):
    p=base+f; s=open(p).read(); assert s.count(old)==1,(f,old); open(p,'w').write(s.replace(old,new))

sub('general.md','### AI entry points are hidden without a default provider',
'''### An imported recipe in another language is saved in the importer's language

Every way of importing translates a recipe that is written in another language than the importer's, and saves only the translation; nobody has to ask for it.
The importer's language is the one they use the app in; a call that names a language to translate into gets that one, and a call that names no language at all translates nothing.
Translating needs AI enabled for the group, but not the switch for enriching non-AI imports.
Without AI, or when translating fails or comes back without ingredients and steps, the recipe is saved as it was written and the import succeeds.
A translation changes the wording only: title, description, ingredients, steps and notes.
Nutrition, durations, servings, yield quantity and the links between steps and ingredients stay as they were; tags, categories and tools are not translated.

### AI entry points are hidden without a default provider''')
sub('general.md','parsing afterwards, translating and creating organizers','parsing afterwards and creating organizers')
sub('ai-imports-and-providers.md','''#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
Tags''','''#### An AI import assigns organizers

It translates like [every import](general.md#an-imported-recipe-in-another-language-is-saved-in-the-importers-language).
Tags''')
sub('ai-imports-and-providers.md','''#### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
A translation that comes back without ingredients and steps is discarded.

''','')
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Goal "a recipe keeps the words it was written in" (product/cooking/recipes/importing/web-pages-and-pasted-input.md)

The goal says: a bilingual family wants a recipe to keep its words, so that the grandmother can read it too.
The new rule [An imported recipe in another language is saved in the importer's language](product/cooking/recipes/importing/general.md#an-imported-recipe-in-another-language-is-saved-in-the-importers-language) saves only the translation.
Today only an AI import translates, and only when its box is ticked, which it is not at first.

- Drop the goal: the rule stands as it is, and the original wording is not kept.
- Keep it with a choice: the importer can switch translating off, and the rule says so.
- Keep it for every recipe: the original is saved beside the translation, and the rule says where it can be read.
EOF
grep -rn "can-translate-and\|numbers-survive\|translating" docs/spec; git diff --stat; sed -n '/Writing Style/,+
... [20 more characters]
````
<details><summary>result, 2884 chars</summary>

````
docs/spec/product/cooking/recipes/importing/general.md:72:Without AI, or when translating fails or comes back without ingredients and steps, the recipe is saved as it was written and the import succeeds.
docs/spec/open.md:10:- Keep it with a choice: the importer can switch translating off, and the rule says so.
 .../cooking/recipes/importing/ai-imports-and-providers.md     |  9 ++-------
 docs/spec/product/cooking/recipes/importing/general.md        | 11 ++++++++++-
 2 files changed, 12 insertions(+), 8 deletions(-)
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
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items,
... [384 more characters]
````
</details>

**12. Bash** 
````
python3 - <<'EOF'
b='docs/spec/product/cooking/recipes/importing/'
for f,o,n in [('general.md','title, description, ingredients, steps and notes.','title, description, ingredients with their food and unit names, steps and notes.'),
 ('migrations-bulk-and-zip.md','### A pasted Mealie export is imported as it is, not scraped','### A pasted Mealie export is imported, not scraped')]:
    s=open(b+f).read(); assert s.count(o)==1; open(b+f,'w').write(s.replace(o,n))
EOF
grep -rn "as-it-is-not-scraped" docs; git diff; wc -c docs/spec/product/cooking/recipes/importing/general.md; ls .github/workflows | grep -i spec; ls scripts dev/scripts 2>/dev/null | grep -i spec
````
<details><summary>result, 5179 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index fdccdfa..7db7eb0 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -45,9 +45,9 @@ PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
 A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
 A document that cannot be read answers 400 with a message naming the file.
 
-#### An AI import can translate and assigns organizers
+#### An AI import assigns organizers
 
-When a language is asked for and the source is not already in it, the recipe is translated.
+It translates like [every import](general.md#an-imported-recipe-in-another-language-is-saved-in-the-importers-language).
 Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
 
 #### A video address is read from its subtitles or audio
@@ -118,11 +118,6 @@ Uploaded images are stored by file name for the import, so of several with the s
 
 An image sent to AI is re-encoded as JPEG at quality 80 with neither side over 2048 pixels.
 
-#### Numbers survive translation
-
-A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
-A translation that comes back without ingredients and steps is discarded.
-
 #### Steps are linked to ingredients and notes
 
 The enrichment links each step to the ingredients and notes it uses and sets its duration when the step states one.
diff --git a/docs/spec/product/cooking/recipes/importing/general.md b/docs/spec/product/cooking/recipes/importing/general.md
index 9cdd57e..d02ce40 100644
--- a/docs/spec/product/cooking/recipes/importing/general.md
+++ b/docs/spec/product/cooking/recipes/importing/general.md
@@ -64,6 +64,15 @@ Pasted lists left people with doubles to clean up.
 If the server stops during a background import of a kind added from now on, at its next start it adds a failed entry saying that the import was interrupted and closes the report, before it takes requests.
 People waited for days on imports that were long dead.
 
+### An imported recipe in another language is saved in the importer's language
+
+Every way of importing translates a recipe that is written in another language than the import
... [2679 more characters]
````
</details>

**13. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: save imported recipes in the language of the importer

The spec now says that each import translates a recipe in another language.
Mealie saves only the translation.
docs/spec/open.md asks the owner about a goal that this rule contradicts.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 81 chars</summary>

````
0f82240 docs: save imported recipes in the language of the importer
05a7cc2 Start
````
</details>

I wrote the request into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Please decide before the code is built:** the request goes against your goal that a bilingual family's recipe keeps the words it was written in, so a grandmother can read it too. As written, only the translation is saved. I put the question and three options in `docs/spec/open.md`, and CI stays red until you answer it.

The main entry is "An imported recipe in another language is saved in the importer's language", in `product/cooking/recipes/importing/general.md`. These are the points you didn't ask for:

1. **All imports:** it covers bulk imports, migrations and Mealie exports too, so a large migration may send thousands of recipes to your AI provider, with the cost and waiting that brings.
2. **No opt-out:** nobody has to ask, so the "translate" checkbox goes ("Import options are remembered in the browser").
3. **AI setting:** it needs AI enabled for the group, but works even with enriching of non-AI imports switched off.
4. **Failures:** without AI, or if translation fails, the recipe is saved untranslated and the import still succeeds.
5. **Whose language:** it's the one the importer uses the app in. A call can name another, and a call naming none translates nothing.
6. **What changes:** food and unit names are translated with the ingredients; tags, categories and tools are not.

No decisions under `technical/` changed. I also moved "Numbers survive translation" into the main entry and dropped "as it is" from the heading about pasted Mealie exports.

One related goal to check: a friend's Mealie recipe should arrive with "its ingredients and steps as they were". I read that as keeping the structure, not the original language.
