# Merging and seeding

## Rules

### A merge keeps the old names as aliases

Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
Otherwise the next import creates the duplicate again.

### A merge fills gaps and overwrites nothing

Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
People lost what only the duplicate knew.

### Volume and weight units are not merged

Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight.
Otherwise amounts silently come to mean something else.

### Seeding only adds

Whatever seeding is added from now on creates missing entries and changes no field of an existing food, unit or label, even if the seed file says otherwise.
People's own corrections were worth more than the list.

### Merging duplicates

Turning two foods, two units or two labels into one without losing what pointed at the one that goes.

#### Merging foods moves recipes and shopping items to the target

Merging one food into another of the same group makes every recipe ingredient and shopping list item of the first one of the second, then deletes the first.

- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.

#### Merging foods carries substitutions over to the target

Substitutions of the merged-away food, and substitutions of other foods and recipe ingredients that name it, move to the target.
One that would make the target replace itself, or list a substitute food twice, is dropped; where the target already has that substitute its own entry stays.
Notes without a food are kept.

#### Merging units moves recipes and shopping items to the target

Merging one unit into another of the same group makes every recipe ingredient and shopping list item of the first use the second, then deletes the first.

- The target keeps its own name, aliases and standard measure; the merged-away unit's are gone with it, and its name does not become an alias.

#### Merging labels moves foods, shopping items and list order

Merging one label into another gives its foods and shopping list items the target label and deletes it.
In each shopping list's label order the target appears once.
Merging a label into itself is refused with 400, and a label that is not the group's with 404.

### Seeding

Filling a group with ready-made foods, labels and units in a chosen language.

#### Seeding recognises what exists by its name in the seeded language

Seeding skips a food, unit or label whose name the group already has, comparing the name in the seeded language, not the key shared by the language files.

Why: By the shared key, seeding a second language skipped every food that the group already had in English.

#### A seeded plural that is no real translation is left out

A seeded food or unit gets no plural name (or plural abbreviation) when the language file's plural is empty, equals the singular, or is still the English plural although the singular was translated.
In languages that never pluralize foods, foods get no plural.

Why: The translation service cannot store an empty translation, so translators repeat the singular or leave the English plural where a term has none.

#### Seeding units adds the common units in a chosen language

Seeding units in a language gives the group the units of that language's seed list that it does not have yet, with their abbreviations and, for common measures whose name or abbreviation the request's language knows, their standard measure.

#### Seeding foods adds foods and their labels in a chosen language

Seeding foods in a language gives the group the labels and foods of that language's seed list that it does not have yet, and each new food carries the label it is listed under.

#### The seed language must be a known locale

A seed request naming something that is not a locale is refused with 422.
A known locale for which there is no seed list is seeded from the English (en-US) list.

### Merge requests

The API calls that merge two foods, two units or two labels, what they answer and what they leave behind.

#### Merging does not combine lines or items

After a food or unit merge, shopping list items and ingredient lines that now name the same food and unit stay separate, with their quantities and notes unchanged.

#### A failed merge changes nothing

A merge of foods, units or labels is saved as a whole; if it fails, what pointed at the source still does and the source remains.

#### The three merge calls

Foods merge with PUT /api/foods/merge (fromFood, toFood) and units with PUT /api/units/merge (fromUnit, toUnit), both answering only a success message.
Labels merge with POST /api/groups/labels/merge (fromId, toId), answering the target label.

#### An unknown food or unit fails the merge with 500

A food or unit merge naming an id the group does not have, as source or target, answers 500 'Failed to merge foods' or 'Failed to merge units', not 404.

#### Merging a food or unit into itself deletes it

A food or unit merge with the same id twice is not refused: it reports success and the entry is gone.
Only the label merge rejects this.

#### Merging units converts no quantities

A unit merge only swaps the unit: amounts stay as they were even when the two units have different standard measures.

### Seed runs

The two seeding calls, what a run stores and how it behaves when parts of it fail.

#### Single failures do not fail a seed run

A label, unit or food that cannot be stored is logged and skipped, and the run still reports success.
If storing all foods at once fails, they are retried one by one.

#### Seeding only adds: seed runs

Seeding never changes or removes an existing food, unit or label: one with the same name keeps its own plural, label, colour and other data, and running the same seed again adds nothing.

#### The seeding calls

POST /api/groups/seeders/foods and /units take a locale and do the work within the request, answering 'Seeding Successful'.
A run that breaks off as a whole answers 500 'Seeding Failed'.

#### The locale must be written exactly

The seed locale is one of a fixed set of codes such as en-US or de-DE and is case-sensitive: 'EN-us' is refused with 422.

#### Only the exact name counts as existing

A seed entry is skipped only when its name equals an existing name exactly; a different capitalisation, or the word present only as plural or alias, does not stop it from being added.

#### Size of the English seed lists

The en-US lists hold 30 units, and 580 foods under 20 labels.

#### What a seeded food carries

A seeded food has a name, possibly a plural name, and its category's label; its description is empty and it has no aliases, substitutions or households that have it on hand.

#### Seeded foods reuse a label of the same name

A new seeded food is put under the group's label named like its category, also when people made that label; its colour is left as it is.

#### Labels are restored even without new foods

A food seed creates every listed label the group lacks, including deleted or renamed ones, even when all listed foods already exist.
Existing foods are not put back under them.
