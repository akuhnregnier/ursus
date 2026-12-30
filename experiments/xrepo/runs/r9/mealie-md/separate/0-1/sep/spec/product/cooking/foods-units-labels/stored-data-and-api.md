# Foods, units and labels

## Rules

### When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.

### Foods and units

Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.

#### Food: an ingredient a group knows by name

A food belongs to one group and is shared by its households.
It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.

#### Unit: a measure a group knows by name

A unit belongs to one group and is shared by its households.
It has a name, unique within the group, and may have a plural name, an abbreviation and plural abbreviation, a description, aliases, a choice to show the abbreviation and to show quantities as fractions, and a standard measure (a standard quantity of a standard unit).

#### Foods and units can be created, read, changed and deleted

A member with the organize permission creates, changes and deletes the foods and units of their group, and every member reads them.
A food's extras are kept across changes.
A deleted food or unit is answered with 404.

#### A food says in how many recipes it is used

Every food read carries the number of distinct recipes that have an ingredient of that food.

#### Deleting a food removes the substitutions that involve it

When a food is deleted, its own substitutions go with it, and so does every substitution of another food or of a recipe ingredient that names it as the substitute.

#### A food can name what may replace it

A food has a list of substitutions, each another food of the group, a free-text note, or both.
A substitution holds in one direction only.
Empty entries are dropped and a substitute food named twice is kept once, the first time; several notes without a food are all kept.
A food cannot substitute itself (422).
A substitution naming a food outside the group is dropped whole, note included, and no food is created for it.

#### A household marks the foods it has on hand

A food lists the households of the group that have it on hand, and the mark counts for those households only.
Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
Recipe suggestions can count the foods on hand as available.

#### A new unit with a well-known name gets its standard measure

When a unit is created without a standard measure and its name, plural name or abbreviation is that of a common volume or weight unit in the request's language, ignoring case, it gets that unit's standard measure; renaming a unit later adds none.
A measure given by the user is kept.
A standard quantity without a standard unit, or a unit without a quantity above zero, is discarded.

#### An alias stands for its food or unit when text is matched

Where the product looks up a food or unit by a written name, the name, plural name and every alias find it, and for a unit also the abbreviation and plural abbreviation.

- Searching the food and unit lists does not look at aliases.

### Labels

Named, coloured groups that foods and shopping list items are sorted by.

#### Label: a coloured group for foods and shopping items

A label belongs to one group and is shared by its households.
It has a name, unique within the group, and a colour (grey #959595 unless another is given).
Foods and shopping list items carry at most one label, and every shopping list keeps an order of the labels.

#### Labels can be created, changed and deleted

A member with the organize permission creates, changes and deletes the group's labels.
Reading a label that does not exist is answered with 404.
Creating, changing and deleting a label through these operations each send a notification event; merging and seeding send none.

#### Every shopping list of the group follows the labels

A new label, also a seeded one, is added to the label order of every shopping list in all households of the group, after what is there.
A deleted label leaves every list's order.

### Unused foods and labels can be listed

On request the group gets its foods that no recipe ingredient and no shopping list item refers to as their food, and its labels that no food and no shopping list item carries.

### Writing foods, units and labels through the API

Foods, units and labels are each created, replaced and deleted one at a time, with rules on what a request may hold and how it is refused.

#### Only the exact name is unique

Within a group, no two foods, two units or two labels may have the same name, compared exactly: 'Apple' and 'apple' can both exist.
Plural names, abbreviations and aliases may repeat each other or another entry's name.

#### Deleting answers with what was removed

Deleting a food, unit or label returns the removed entry.
An id the group does not have, also one already deleted, is answered with 404.

#### A food or unit in use can still be deleted

Deletion is not refused because recipes use the food or unit: their ingredient lines stay and lose that food or unit.

#### Food and unit changes notify nobody

Creating, changing, deleting and merging foods and units send no notification event.

#### A change replaces the whole entry

Changing a food, unit or label takes the complete entry, not a partial one: a field left out returns to its default instead of keeping its stored value.

Why: The change operations are full replacements (PUT) and no partial change is offered for these three.

#### Leaving fields out of a food change empties them

A food change that only sends the name removes its plural name, description, label, aliases, substitutions and the households that have it on hand.

#### Leaving fields out of a unit change resets them

A unit change that leaves fields out empties plural name, abbreviations, description, aliases and standard measure, switches showing the abbreviation off and switches fractions back on.
No standard measure is guessed again from the name.

#### A label change needs its id and group id

PUT on a label requires name, id and groupId and is refused with 422 without them; a colour left out becomes #959595.
The label stays in its group whatever groupId says.

#### A taken name answers 409

Creating or renaming a food, unit or label to a name the group already uses for that kind is refused with 409 and the message 'This item already exists.'

#### A name must be sent but may be empty

The name field is required when a food or unit is written, but an empty string is accepted and stored.

#### What creating answers

Creating a food or unit answers 201 with the stored entry; creating a label answers 200.

#### Only a new food keeps an id sent by the caller

A food created with an id in the request is stored under that id.
A unit created with an id gets a new one instead.

#### Deleting a label leaves its foods unlabelled

A label that foods carry can be deleted; those foods remain, without a label.

#### A label colour is not validated

Any text is accepted and stored as a label's colour, not only a hex colour code.

#### A food's label id is taken as sent

labelId must have the form of a version 4 UUID (else 422) but is not checked against the group's labels when a food is written.
An id of no label is stored, and the food then reads without a label.

#### Households on hand are named by slug

householdsWithIngredientFood is written and read as household slugs.
Slugs that match no household of the food's group are silently ignored.

#### An organizer can set any household's on-hand mark

A food change sets the whole list of households that have the food on hand, so a member with the organize permission can add or remove households other than their own.

#### Substitutions keep the order sent

A food's substitutions are returned in the order they were last sent, with notes trimmed; each names its substitute food by id, name and plural name only, without that food's own substitutions.

#### Self-substitution is only refused when the body names the food

The 422 for a food substituting itself is given when the request body carries the food's id.
A change that leaves the id out of the body succeeds, and the self-substitution is silently dropped.

### Listing and searching the vocabulary

Foods, units and labels are read as paginated lists that can be searched, filtered and ordered.

#### Lists are paged at 50, newest first

Food, unit and label lists return page 1 with 50 entries unless asked otherwise, ordered by creation, newest first, when neither an order nor a search is given. perPage=-1 returns everything, page=-1 the last page, and the answer carries totals and next and previous links.

#### Ordering a list

orderBy takes one or several fields, comma-separated, each optionally followed by :asc or :desc; without that, orderDirection applies, which defaults to descending.
An invalid order is refused with 400.

#### Filtering a list

The lists take a queryFilter expression; one naming a field the entry does not have is refused with 400.

#### Random order needs a seed

orderBy=random gives the same order for the same paginationSeed.
On the food list, leaving the seed out ends in a 500 error instead of a readable refusal.

#### What a search looks at

A food search looks at name and plural name, a unit search also at abbreviation and plural abbreviation, and a label search at the name only.

#### Food and unit search ignores accents and case

Food and unit searches compare without accents, case or most punctuation, so 'creme' finds 'Crème fraîche'.
Label search does not transliterate accents.

#### Words and quoted phrases

On SQLite, and for any quoted search, an entry matches when it contains any one of the words, and a quoted part is kept together as one phrase.

#### PostgreSQL searches approximately

On PostgreSQL an unquoted search matches by trigram word similarity (threshold 0.5), so near spellings are found.
Without an explicit order the closest matches come first.

#### The unused lists are not paged

GET /api/foods/empty and GET /api/groups/labels/empty return a plain array of all unused entries, without paging or search.
Units have no such list.
