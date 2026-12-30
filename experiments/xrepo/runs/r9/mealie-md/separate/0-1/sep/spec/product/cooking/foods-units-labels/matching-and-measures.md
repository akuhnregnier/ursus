# Matching and measures

## Rules

### Matching ignores case and extra spaces

Every lookup of a food, unit or alias by written name that is added from now on ignores upper and lower case, leading and trailing spaces and repeated spaces.
A stray space used to create a second food.

### Free text becomes a food only on an exact match

Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.

Why: Typed text must not be turned into a different food without the person choosing it.

### Matching written names

The product finds the group's food or unit behind a piece of text, for parsing, imports and shopping items.

#### Names are matched in a normalized form

Matching text to a food or unit ignores accents (letters are transliterated), case, surrounding spaces and punctuation other than quote marks, and compares at most 255 characters.

#### How close is close enough depends on the use

An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.

Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.

#### Thresholds when parsing ingredients

Parsing an ingredient line accepts a food from a similarity of 85 out of 100 and a unit from 70.

#### Threshold when labelling shopping items

A shopping item's text takes a food's label from a similarity of 80 out of 100 to one of the food's names.

#### Zip imports match exactly

When a zip import brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.

#### The oldest entry wins a shared name

When several foods, or several units, answer to the same normalized name, plural, abbreviation or alias, matching picks the one created first.

#### Rejoining a split name

If a parsed unit is unknown and the food is already matched, 'unit food' replaces both only when it matches a known food exactly; if the food is unmatched, an approximate match of the joined name is enough.

### Standard measures of units

A unit can carry a standard quantity of a standard unit, which the product uses to convert between units.

#### Which standard measure a known name gets

A recognised teaspoon is stored as 1/6 fluid ounce, a tablespoon as 1/2 fluid ounce, a pint, quart and gallon as 2, 4 and 16 cups, a centiliter and deciliter as 10 and 100 milliliters and a milligram as 0.001 gram, unrounded.
Cup, fluid ounce, milliliter, liter, pound, ounce, gram and kilogram are each one of themselves.

#### Other seeded measures get no standard

Units such as pinch, dash, clove, can or slice get no standard measure from their name.

#### A lone quantity gives way to the recognised measure

A new unit sent with a standard quantity but no standard unit loses that quantity, and if its name is recognised it gets the usual measure instead.

#### The standard unit is free text

The API does not restrict standardUnit to the units the product knows (fluid_ounce, cup, ounce, pound, milliliter, liter, gram, kilogram); any text with a quantity above zero is stored.

#### Defaults of a new unit

Unless told otherwise, a new unit shows quantities as fractions, does not show its abbreviation and has an empty abbreviation and plural abbreviation.
