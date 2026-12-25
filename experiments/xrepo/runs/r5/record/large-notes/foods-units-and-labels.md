# Foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data. Reading them needs no such permission. This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.

Applies to: Shopping lists.

## When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.

## Computed amounts have at most three decimal places

An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.

Applies to: Recipes, Shopping lists.

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595. Only people choose colours.

## A merge keeps the old names as aliases

Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has. Otherwise the next import creates the duplicate again.

## A merge fills gaps and overwrites nothing

Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one. People lost what only the duplicate knew.

## Volume and weight units are not merged

Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight. Otherwise amounts silently come to mean something else.

## Seeding only adds

Whatever seeding is added from now on creates missing entries and changes no field of an existing food, unit or label, even if the seed file says otherwise. People's own corrections were worth more than the list.

## Plurals are never guessed

The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty. Guesses like 'tomatos' showed up on shopping lists.

## Matching ignores case and extra spaces

Every lookup of a food, unit or alias by written name that is added from now on ignores upper and lower case, leading and trailing spaces and repeated spaces. A stray space used to create a second food.

## Vocabulary changes leave ingredient wording alone

Renaming or merging a food or unit, by any way added from now on, leaves the originalText and note of every recipe ingredient as they are. They are what the cook wrote or imported, and the only way to check a wrong merge.

Applies to: Recipes.

## A preview creates no foods or units

Every further parse or import preview creates no food, unit, alias or label; they are created only when the person saves the result. Abandoned imports left junk behind.

Applies to: Getting recipes in.

## A label set by hand on an item stays

No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food. People had to sort the same item again before every trip.

Applies to: Shopping lists.

## No conversion between volume and weight by guess

Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts. A cup of flour is not a cup of sugar in grams.

Applies to: Recipes, Shopping lists.

## Search ignores accents

Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse. People created a second entry because they could not find the first.

Applies to: the whole product.

## Colours are six-digit hex

Every colour field added from now on accepts exactly # followed by six hexadecimal digits and refuses anything else with 422. Colour words and short forms showed up as invisible chips.

Applies to: the whole product.

## Ready-made content comes in the chosen language

Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches language. English entries in a German kitchen had to be renamed one by one.

Applies to: the whole product.

## Data management is only offered to organizers

The Data Management menu entry is shown only to users with the organize permission, and anyone else who opens one of its pages is sent to the home page.

Applies to: Data pages for foods, units and labels, Combining and cleaning up on the data pages, Editing what is known about a food or unit.

## Create buttons in pickers are not hidden by permission

The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.

Applies to: Choosing foods, units and labels while typing, Matching parsed ingredients to foods and units.

## Picker search ranks matches the same way

The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases. Exact matches come first, then names starting with the text, then word starts, then other contains-matches, then typo-tolerant ones.

Applies to: Choosing foods, units and labels while typing.

## Destructive actions on the data pages ask first

Deleting one entry, deleting a selection and deleting unused entries each open a red Confirm dialog, and nothing is removed until it is confirmed.

Why: Deletion removes data that recipes and shopping lists may point to.

Applies to: Data pages for foods, units and labels, Combining and cleaning up on the data pages.

## Free text becomes a food only on an exact match

Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.

Why: Typed text must not be turned into a different food without the person choosing it.

Applies to: Choosing foods, units and labels while typing.

## Aliases and substitutions are saved with the edit

The alias and substitution windows only hand their result to the open edit dialog; it is stored when that dialog is confirmed and dropped when it is cancelled.

Why: Cancelling an edit should leave the food or unit as it was, including what was changed in its sub-windows.

Applies to: Editing what is known about a food or unit.

## Foods and units

Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.

### Food: an ingredient a group knows by name

A food belongs to one group and is shared by its households. It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.

### Unit: a measure a group knows by name

A unit belongs to one group and is shared by its households. It has a name, unique within the group, and may have a plural name, an abbreviation and plural abbreviation, a description, aliases, a choice to show the abbreviation and to show quantities as fractions, and a standard measure (a standard quantity of a standard unit).

### Foods and units can be created, read, changed and deleted

A member with the organize permission creates, changes and deletes the foods and units of their group, and every member reads them. A food's extras are kept across changes. A deleted food or unit is answered with 404.

Follows: Food: an ingredient a group knows by name, Unit: a measure a group knows by name.

### A food says in how many recipes it is used

Every food read carries the number of distinct recipes that have an ingredient of that food.

Follows: Food: an ingredient a group knows by name.

### Deleting a food removes the substitutions that involve it

When a food is deleted, its own substitutions go with it, and so does every substitution of another food or of a recipe ingredient that names it as the substitute.

Builds on: A food can name what may replace it.

### A food can name what may replace it

A food has a list of substitutions, each another food of the group, a free-text note, or both. A substitution holds in one direction only. Empty entries are dropped and a substitute food named twice is kept once, the first time; several notes without a food are all kept. A food cannot substitute itself (422). A substitution naming a food outside the group is dropped whole, note included, and no food is created for it.

Follows: Food: an ingredient a group knows by name.

### A household marks the foods it has on hand

A food lists the households of the group that have it on hand, and the mark counts for those households only. Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same. Recipe suggestions can count the foods on hand as available.

Follows: Food: an ingredient a group knows by name.

### A new unit with a well-known name gets its standard measure

When a unit is created without a standard measure and its name, plural name or abbreviation is that of a common volume or weight unit in the request's language, ignoring case, it gets that unit's standard measure; renaming a unit later adds none. A measure given by the user is kept. A standard quantity without a standard unit, or a unit without a quantity above zero, is discarded.

Follows: Unit: a measure a group knows by name.

### An alias stands for its food or unit when text is matched

Where the product looks up a food or unit by a written name, the name, plural name and every alias find it, and for a unit also the abbreviation and plural abbreviation.

- Searching the food and unit lists does not look at aliases.

Follows: Food: an ingredient a group knows by name, Unit: a measure a group knows by name.

## Merging duplicates

Turning two foods, two units or two labels into one without losing what pointed at the one that goes.

### Merging foods moves recipes and shopping items to the target

Merging one food into another of the same group makes every recipe ingredient and shopping list item of the first one of the second, then deletes the first.

- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.

Follows: Food: an ingredient a group knows by name.

### Merging foods carries substitutions over to the target

Substitutions of the merged-away food, and substitutions of other foods and recipe ingredients that name it, move to the target. One that would make the target replace itself, or list a substitute food twice, is dropped; where the target already has that substitute its own entry stays. Notes without a food are kept.

Builds on: Merging foods moves recipes and shopping items to the target, A food can name what may replace it.

### Merging units moves recipes and shopping items to the target

Merging one unit into another of the same group makes every recipe ingredient and shopping list item of the first use the second, then deletes the first.

- The target keeps its own name, aliases and standard measure; the merged-away unit's are gone with it, and its name does not become an alias.

Follows: Unit: a measure a group knows by name.

### Merging labels moves foods, shopping items and list order

Merging one label into another gives its foods and shopping list items the target label and deletes it. In each shopping list's label order the target appears once. Merging a label into itself is refused with 400, and a label that is not the group's with 404.

Follows: Label: a coloured group for foods and shopping items.

## Labels

Named, coloured groups that foods and shopping list items are sorted by.

### Label: a coloured group for foods and shopping items

A label belongs to one group and is shared by its households. It has a name, unique within the group, and a colour (grey #959595 unless another is given). Foods and shopping list items carry at most one label, and every shopping list keeps an order of the labels.

### Labels can be created, changed and deleted

A member with the organize permission creates, changes and deletes the group's labels. Reading a label that does not exist is answered with 404. Creating, changing and deleting a label through these operations each send a notification event; merging and seeding send none.

Follows: Label: a coloured group for foods and shopping items.

### Every shopping list of the group follows the labels

A new label, also a seeded one, is added to the label order of every shopping list in all households of the group, after what is there. A deleted label leaves every list's order.

Follows: Label: a coloured group for foods and shopping items.

## Seeding

Filling a group with ready-made foods, labels and units in a chosen language.

### Seeding recognises what exists by its name in the seeded language

Seeding skips a food, unit or label whose name the group already has, comparing the name in the seeded language, not the key shared by the language files.

Why: By the shared key, seeding a second language skipped every food that the group already had in English.

Applies to: Seeding.

### A seeded plural that is no real translation is left out

A seeded food or unit gets no plural name (or plural abbreviation) when the language file's plural is empty, equals the singular, or is still the English plural although the singular was translated. In languages that never pluralize foods, foods get no plural.

Why: The translation service cannot store an empty translation, so translators repeat the singular or leave the English plural where a term has none.

Applies to: Seeding.

### Seeding units adds the common units in a chosen language

Seeding units in a language gives the group the units of that language's seed list that it does not have yet, with their abbreviations and, for common measures whose name or abbreviation the request's language knows, their standard measure.

Follows: Unit: a measure a group knows by name.

Builds on: A new unit with a well-known name gets its standard measure.

### Seeding foods adds foods and their labels in a chosen language

Seeding foods in a language gives the group the labels and foods of that language's seed list that it does not have yet, and each new food carries the label it is listed under.

Follows: Food: an ingredient a group knows by name.

Builds on: Every shopping list of the group follows the labels.

### The seed language must be a known locale

A seed request naming something that is not a locale is refused with 422. A known locale for which there is no seed list is seeded from the English (en-US) list.

## Unused foods and labels can be listed

On request the group gets its foods that no recipe ingredient and no shopping list item refers to as their food, and its labels that no food and no shopping list item carries.

Follows: Food: an ingredient a group knows by name, Label: a coloured group for foods and shopping items.

## Writing foods, units and labels through the API

Foods, units and labels are each created, replaced and deleted one at a time, with rules on what a request may hold and how it is refused.

### Only the exact name is unique

Within a group, no two foods, two units or two labels may have the same name, compared exactly: 'Apple' and 'apple' can both exist. Plural names, abbreviations and aliases may repeat each other or another entry's name.

Applies to: Writing foods, units and labels through the API, Seed runs, Matching written names.

### Deleting answers with what was removed

Deleting a food, unit or label returns the removed entry. An id the group does not have, also one already deleted, is answered with 404.

Applies to: Writing foods, units and labels through the API.

### A food or unit in use can still be deleted

Deletion is not refused because recipes use the food or unit: their ingredient lines stay and lose that food or unit.

Applies to: Writing foods, units and labels through the API.

### Food and unit changes notify nobody

Creating, changing, deleting and merging foods and units send no notification event.

Applies to: Writing foods, units and labels through the API, Merge requests.

### A change replaces the whole entry

Changing a food, unit or label takes the complete entry, not a partial one: a field left out returns to its default instead of keeping its stored value.

Why: The change operations are full replacements (PUT) and no partial change is offered for these three.

Applies to: Writing foods, units and labels through the API.

### Leaving fields out of a food change empties them

A food change that only sends the name removes its plural name, description, label, aliases, substitutions and the households that have it on hand.

Builds on: A change replaces the whole entry.

### Leaving fields out of a unit change resets them

A unit change that leaves fields out empties plural name, abbreviations, description, aliases and standard measure, switches showing the abbreviation off and switches fractions back on. No standard measure is guessed again from the name.

Builds on: A change replaces the whole entry.

### A label change needs its id and group id

PUT on a label requires name, id and groupId and is refused with 422 without them; a colour left out becomes #959595. The label stays in its group whatever groupId says.

Builds on: A change replaces the whole entry.

### A taken name answers 409

Creating or renaming a food, unit or label to a name the group already uses for that kind is refused with 409 and the message 'This item already exists.'

Builds on: Only the exact name is unique.

### A name must be sent but may be empty

The name field is required when a food or unit is written, but an empty string is accepted and stored.

### What creating answers

Creating a food or unit answers 201 with the stored entry; creating a label answers 200.

### Only a new food keeps an id sent by the caller

A food created with an id in the request is stored under that id. A unit created with an id gets a new one instead.

### Deleting a label leaves its foods unlabelled

A label that foods carry can be deleted; those foods remain, without a label.

### A label colour is not validated

Any text is accepted and stored as a label's colour, not only a hex colour code.

### A food's label id is taken as sent

labelId must have the form of a version 4 UUID (else 422) but is not checked against the group's labels when a food is written. An id of no label is stored, and the food then reads without a label.

### Households on hand are named by slug

householdsWithIngredientFood is written and read as household slugs. Slugs that match no household of the food's group are silently ignored.

### An organizer can set any household's on-hand mark

A food change sets the whole list of households that have the food on hand, so a member with the organize permission can add or remove households other than their own.

Builds on: Households on hand are named by slug, A change replaces the whole entry.

### Substitutions keep the order sent

A food's substitutions are returned in the order they were last sent, with notes trimmed; each names its substitute food by id, name and plural name only, without that food's own substitutions.

### Self-substitution is only refused when the body names the food

The 422 for a food substituting itself is given when the request body carries the food's id. A change that leaves the id out of the body succeeds, and the self-substitution is silently dropped.

## Listing and searching the vocabulary

Foods, units and labels are read as paginated lists that can be searched, filtered and ordered.

### Lists are paged at 50, newest first

Food, unit and label lists return page 1 with 50 entries unless asked otherwise, ordered by creation, newest first, when neither an order nor a search is given. perPage=-1 returns everything, page=-1 the last page, and the answer carries totals and next and previous links.

Applies to: Listing and searching the vocabulary.

### Ordering a list

orderBy takes one or several fields, comma-separated, each optionally followed by :asc or :desc; without that, orderDirection applies, which defaults to descending. An invalid order is refused with 400.

### Filtering a list

The lists take a queryFilter expression; one naming a field the entry does not have is refused with 400.

### Random order needs a seed

orderBy=random gives the same order for the same paginationSeed. On the food list, leaving the seed out ends in a 500 error instead of a readable refusal.

### What a search looks at

A food search looks at name and plural name, a unit search also at abbreviation and plural abbreviation, and a label search at the name only.

### Food and unit search ignores accents and case

Food and unit searches compare without accents, case or most punctuation, so 'creme' finds 'Crème fraîche'. Label search does not transliterate accents.

Builds on: What a search looks at.

### Words and quoted phrases

On SQLite, and for any quoted search, an entry matches when it contains any one of the words, and a quoted part is kept together as one phrase.

### PostgreSQL searches approximately

On PostgreSQL an unquoted search matches by trigram word similarity (threshold 0.5), so near spellings are found. Without an explicit order the closest matches come first.

### The unused lists are not paged

GET /api/foods/empty and GET /api/groups/labels/empty return a plain array of all unused entries, without paging or search. Units have no such list.

## Matching written names

The product finds the group's food or unit behind a piece of text, for parsing, imports and shopping items.

### Names are matched in a normalized form

Matching text to a food or unit ignores accents (letters are transliterated), case, surrounding spaces and punctuation other than quote marks, and compares at most 255 characters.

Applies to: Matching written names.

### How close is close enough depends on the use

An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.

Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.

Applies to: Matching written names.

### Thresholds when parsing ingredients

Parsing an ingredient line accepts a food from a similarity of 85 out of 100 and a unit from 70.

Builds on: How close is close enough depends on the use.

### Threshold when labelling shopping items

A shopping item's text takes a food's label from a similarity of 80 out of 100 to one of the food's names.

Builds on: How close is close enough depends on the use.

### Zip imports match exactly

When a zip import brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.

Builds on: How close is close enough depends on the use.

### The oldest entry wins a shared name

When several foods, or several units, answer to the same normalized name, plural, abbreviation or alias, matching picks the one created first.

Builds on: Names are matched in a normalized form.

### Rejoining a split name

If a parsed unit is unknown and the food is already matched, 'unit food' replaces both only when it matches a known food exactly; if the food is unmatched, an approximate match of the joined name is enough.

## Standard measures of units

A unit can carry a standard quantity of a standard unit, which the product uses to convert between units.

### Which standard measure a known name gets

A recognised teaspoon is stored as 1/6 fluid ounce, a tablespoon as 1/2 fluid ounce, a pint, quart and gallon as 2, 4 and 16 cups, a centiliter and deciliter as 10 and 100 milliliters and a milligram as 0.001 gram, unrounded. Cup, fluid ounce, milliliter, liter, pound, ounce, gram and kilogram are each one of themselves.

### Other seeded measures get no standard

Units such as pinch, dash, clove, can or slice get no standard measure from their name.

### A lone quantity gives way to the recognised measure

A new unit sent with a standard quantity but no standard unit loses that quantity, and if its name is recognised it gets the usual measure instead.

### The standard unit is free text

The API does not restrict standardUnit to the units the product knows (fluid_ounce, cup, ounce, pound, milliliter, liter, gram, kilogram); any text with a quantity above zero is stored.

### Defaults of a new unit

Unless told otherwise, a new unit shows quantities as fractions, does not show its abbreviation and has an empty abbreviation and plural abbreviation.

## Merge requests

The API calls that merge two foods, two units or two labels, what they answer and what they leave behind.

### Merging does not combine lines or items

After a food or unit merge, shopping list items and ingredient lines that now name the same food and unit stay separate, with their quantities and notes unchanged.

Applies to: Merge requests.

### A failed merge changes nothing

A merge of foods, units or labels is saved as a whole; if it fails, what pointed at the source still does and the source remains.

Applies to: Merge requests.

### The three merge calls

Foods merge with PUT /api/foods/merge (fromFood, toFood) and units with PUT /api/units/merge (fromUnit, toUnit), both answering only a success message. Labels merge with POST /api/groups/labels/merge (fromId, toId), answering the target label.

### An unknown food or unit fails the merge with 500

A food or unit merge naming an id the group does not have, as source or target, answers 500 'Failed to merge foods' or 'Failed to merge units', not 404.

Builds on: The three merge calls.

### Merging a food or unit into itself deletes it

A food or unit merge with the same id twice is not refused: it reports success and the entry is gone. Only the label merge rejects this.

Builds on: The three merge calls.

### Merging units converts no quantities

A unit merge only swaps the unit: amounts stay as they were even when the two units have different standard measures.

## Seed runs

The two seeding calls, what a run stores and how it behaves when parts of it fail.

### Single failures do not fail a seed run

A label, unit or food that cannot be stored is logged and skipped, and the run still reports success. If storing all foods at once fails, they are retried one by one.

Applies to: Seed runs.

### Seeding only adds

Seeding never changes or removes an existing food, unit or label: one with the same name keeps its own plural, label, colour and other data, and running the same seed again adds nothing.

Applies to: Seed runs.

### The seeding calls

POST /api/groups/seeders/foods and /units take a locale and do the work within the request, answering 'Seeding Successful'. A run that breaks off as a whole answers 500 'Seeding Failed'.

### The locale must be written exactly

The seed locale is one of a fixed set of codes such as en-US or de-DE and is case-sensitive: 'EN-us' is refused with 422.

### Only the exact name counts as existing

A seed entry is skipped only when its name equals an existing name exactly; a different capitalisation, or the word present only as plural or alias, does not stop it from being added.

Builds on: Seeding only adds.

### Size of the English seed lists

The en-US lists hold 30 units, and 580 foods under 20 labels.

### What a seeded food carries

A seeded food has a name, possibly a plural name, and its category's label; its description is empty and it has no aliases, substitutions or households that have it on hand.

### Seeded foods reuse a label of the same name

A new seeded food is put under the group's label named like its category, also when people made that label; its colour is left as it is.

Builds on: Seeding only adds.

### Labels are restored even without new foods

A food seed creates every listed label the group lacks, including deleted or renamed ones, even when all listed foods already exist. Existing foods are not put back under them.

Builds on: Seeding only adds.

## Data pages for foods, units and labels

The Data Management area has a page each for foods, units and labels, chosen from a drop-down at the top, with a table and buttons to create, edit, delete and combine entries.

### The tables sort, search and page

The foods, units and labels tables are sorted by name at first, show 15 rows per page and have a search box above them. Every row has Edit and Delete buttons.

Applies to: Data pages for foods, units and labels.

### A name is required to save

The create and edit dialogs of foods, units and labels cannot be confirmed while the name is empty.

Applies to: Data pages for foods, units and labels, Editing what is known about a food or unit.

### Columns can be shown or hidden

A gear button chooses the columns of each table. The id and date added start hidden, as do a unit's description, standard quantity and standard unit.

### A table can be downloaded as JSON

The Download button under the foods, units and labels tables saves the page's entries to a file named export.json, not only the rows on the current table page.

### What the foods table shows

The foods table shows name, plural name, description, recipe count, label, on hand (for the viewer's household, as a check or cross) and the number of substitutions. Labels sort by their name and substitutions by their number.

### The recipe count links to the recipes

In the foods table a recipe count above zero is a link to the recipe search filtered by that food; a zero is plain text.

### What the units table shows

The units table shows name, plural name, abbreviation, plural abbreviation and, as a check or cross, whether the abbreviation is used and whether amounts are shown as fractions.

### A cancelled create dialog keeps what was typed

The create dialog is emptied after something is created; if it is closed without creating, the typed values are there when it is opened again.

### Choosing a label's colour

The label dialogs take a colour as text, from a colour picker with swatches, or as a random colour by button, and preview the label once it has a name. The table shows each name in its label's colour.

## Combining and cleaning up on the data pages

From the data pages people combine duplicates, delete several entries at once, clear out unused foods and labels, and add ready-made data.

### Combining asks for a source and a target

The Combine dialog of foods, units and labels has two searchable fields for source and target and says that the source will be deleted. Once two different entries are chosen, foods and labels show an example sentence naming both, and units say which is merged into which.

### Combining an entry with itself does nothing

Confirming the Combine dialog with a field empty, or with the same entry twice, closes it without any change or message.

Builds on: Combining asks for a source and a target.

### Bulk actions need a selection

Rows are selected with checkboxes and the bulk action button is disabled while none is selected. Choosing an action clears the selection, even if the following dialog is cancelled. Units and labels offer only Delete; foods also offer Assign Label.

### Bulk delete lists what will go

The confirmation for deleting a selection lists the names of all selected entries, and the entries are then deleted one after another.

Builds on: Bulk actions need a selection.

### Deleting a used food warns about recipes

Before foods are deleted, a warning says in how many recipes they are used, that those will be left with an empty ingredient, and links up to five of them. With more than five there is also a link to see all of them in the recipe search. Units and labels get no such warning.

### Deleting unused foods and labels

The Delete Unused button on the foods and labels pages looks up the unused ones and asks for confirmation, naming the first 10 and how many more there are. Units have no such button.

### Nothing unused is only announced

If there is nothing unused, no dialog opens and a message says there are no unused foods, or no unused labels, to delete.

Builds on: Deleting unused foods and labels.

### Assigning one label to many foods

Assign Label warns that existing labels may be overwritten, lists the selected foods and sets the chosen label on each. Confirming without a label changes nothing.

Builds on: Bulk actions need a selection.

### Seeding from the data pages

The Seed button on the foods and units pages asks for a language, preselected to the interface language, and lists the interface languages with how far each is translated. The labels page has no Seed button.

### Seeding into existing data warns

If the group already has foods (on the foods page) or units (on the units page), the Seed dialog warns that there are items already and that one with the same name will not be added again.

Builds on: Seeding from the data pages.

### First-time setup seeds by default

The first-time setup offers to use seed data, switched on by default, and then seeds foods and units in the interface language. A failure shows a general something-went-wrong message.

### Registering a new group can seed it

When registering with a new group, a Seed Data checkbox, off by default, asks for the group to be seeded; joining an existing group offers no such choice.

## Editing what is known about a food or unit

The create and edit dialogs of foods and units collect names, settings, aliases and, for foods, substitutions and the on-hand mark.

### The on-hand box concerns only your household

Ticking On Hand on the foods page adds the viewer's household to the food's on-hand households and unticking removes it; other households' marks are left as they are.

Applies to: Editing what is known about a food or unit, How foods, units and labels show on screen.

### Fields of the food dialogs

A food's dialogs take name, plural name, description, one label and an on-hand checkbox. Aliases and substitutions are reached only from the edit dialog, not while creating.

### Fields of the unit dialogs

A unit's dialogs take name, abbreviation, both plurals, description, a standard quantity (not below zero) with a standard unit of fluid ounce, cup, ounce, pound, milliliter, liter, gram or kilogram, and the settings for abbreviation and fractions. Both settings start off when a unit is created here.

### The alias window tidies the list

On confirming, the alias window drops empty aliases, repeats, and ones exactly equal to the food's or unit's name, plural name or abbreviations. The comparison is case-sensitive and no message says what was dropped.

### Editing a food's substitutions

The substitution window has rows of a substitute food and a note, never offers the food itself, and on confirming drops empty rows and a food named a second time.

### A substitution can be made both ways

Each row with a food has a checkbox for the reverse substitution, ticked if the other food already names this one. A change to it is written to the other food only after the edit is confirmed: ticking adds it, unticking removes it with its note.

Builds on: Editing a food's substitutions.

### Removing a row leaves the reverse alone

Deleting a substitution row in a food's window does not remove the opposite substitution that the other food may hold.

Builds on: A substitution can be made both ways.

### The food edit dialog lists its recipes

Below the fields, the recipes using the food are listed alphabetically, 10 per page, with links and Previous and Next. The section is absent when there are none.

### Failing to load recipes can be retried

If a page of the food's recipes cannot be loaded, the dialog keeps what it shows, says loading failed and offers Retry without closing.

Builds on: The food edit dialog lists its recipes.

## Choosing foods, units and labels while typing

The recipe ingredient editor and the shopping list offer foods, units and labels in searchable pickers, some of which can create a missing entry on the spot.

### Creating a food or unit from the recipe editor

When the typed name is not exactly an offered food's or unit's name (ignoring case), a Create button appears under the list. Pressing Enter also creates one, unless the selected entry's name contains the typed text. The new entry gets only that name and is put on the ingredient.

### Substitutes for one ingredient

The ingredient menu adds or clears substitutions for that ingredient only, each a food or a note; these pickers cannot create foods. The section always shows when the ingredient has substitutions.

### Creating from a shopping item's fields

The food and unit fields of the shopping list item editor have a Create button and also create on Enter, but not when an entry of exactly that name exists. The label field offers no creation.

### Changing an item's food resets its label

In the item editor, choosing another food sets the item's label to that food's label, or to none if the food has no label.

### An item's label can be saved to its food

When a shopping item has a food and a label that differs from the food's, a button saves that label as the food's own label.

### Adding by picking a suggestion

On a shopping list, picking a suggested food adds it right away, or only fills it in while the further options are open. Suggestions appear once something is typed and show the name, plural where the language calls for it.

### Unknown text is added as a note

Text that matches no food exactly is added as the item's note, joined by a comma with anything in the note field. With neither food nor note nothing is added.

Builds on: Free text becomes a food only on an exact match.

### Saving the typed text as a new food

With the further options open, text that matches no food can be saved as a new food and added in one step. Without that choice no food is created.

## Matching parsed ingredients to foods and units

The ingredient parser dialog of a recipe helps to resolve foods and units that the parsed text names but the group does not know.

### Which parsed ingredients are reviewed

Ingredients are reviewed one at a time if the parser's confidence is below 85% or they name a food or unit the group does not have. Linked sub-recipes are never reviewed.

### Creating a missing food or unit

During review a button creates the missing unit or food under the parsed text. Later ingredients of the same run with that name, ignoring case, are filled in with it.

Builds on: Which parsed ingredients are reviewed.

### Keeping the parsed text as an alias

If the person instead picks an existing food or unit whose name differs from the parsed text, a button adds that text as its alias at once, without waiting for the recipe to be saved.

Builds on: Which parsed ingredients are reviewed.

### Refused creation is explained

If a missing food or unit cannot be created in the parser dialog, it says that it can't be created and to contact the administrator for permission.

Builds on: Creating a missing food or unit.

## How foods, units and labels show on screen

Recipes and shopping lists display unit and food names, unit systems, label groups and what is on hand.

### When a food name is plural

A food stays singular for amounts above 0 up to 1. Otherwise the interface language decides: always plural, never, or (the default) plural unless there are both a quantity and a unit.

Applies to: How foods, units and labels show on screen, Choosing foods, units and labels while typing.

### Showing a recipe in another unit system

A recipe can be shown as written (default), metric or imperial. Only ingredients whose unit has a standard measure from the other system are converted, on screen only, and the choice is remembered in the browser. The button is disabled if no ingredient can be converted.

Why: Guessing the system from the reader's language could silently rewrite every quantity, so conversion is something the reader opts into.

Applies to: How foods, units and labels show on screen.

### Which unit name is shown

An ingredient shows its unit only when it has a quantity, using the abbreviation if the unit says so and has one. The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.

### Fractions or decimals

An amount in a unit set to fractions, or without a unit, is shown as a fraction with denominators up to 10; other units show up to three significant digits.

### On-hand foods start unticked when adding a recipe

In the add-to-shopping-list dialog, ingredients whose food the household has on hand are unticked and moved to the end of their section; they can still be ticked.

### Shopping lists are grouped under labels

Unchecked items appear in collapsible sections headed by label name in the label's colour, items without a label first under No Label and the rest in the list's label order.

### Reordering and managing labels from a list

A list's menu opens a window to drag its labels into a new order, applied on Save. Another menu entry goes to the labels data page.

Builds on: Shopping lists are grouped under labels.

### The recipe finder can count foods on hand

The recipe finder has a checkbox to include ingredients on hand, offered only in one's own group and remembered for the next visit.
