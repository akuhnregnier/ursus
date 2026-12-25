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

Applies to: Seeding.

### A seeded plural that is no real translation is left out

A seeded food or unit gets no plural name (or plural abbreviation) when the language file's plural is empty, equals the singular, or is still the English plural although the singular was translated. In languages that never pluralize foods, foods get no plural.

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
