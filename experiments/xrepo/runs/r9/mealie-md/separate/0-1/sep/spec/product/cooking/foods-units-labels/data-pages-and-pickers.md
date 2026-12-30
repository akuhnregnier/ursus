# Data pages and pickers

## Rules

### Data management is only offered to organizers

The Data Management menu entry is shown only to users with the organize permission, and anyone else who opens one of its pages is sent to the home page.

### Create buttons in pickers are not hidden by permission

The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.

### Picker search ranks matches the same way

The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases.
Exact matches come first, then names starting with the text, then word starts, then other contains-matches, then typo-tolerant ones.

### Destructive actions on the data pages ask first

Deleting one entry, deleting a selection and deleting unused entries each open a red Confirm dialog, and nothing is removed until it is confirmed.

Why: Deletion removes data that recipes and shopping lists may point to.

### Aliases and substitutions are saved with the edit

The alias and substitution windows only hand their result to the open edit dialog; it is stored when that dialog is confirmed and dropped when it is cancelled.

Why: Cancelling an edit should leave the food or unit as it was, including what was changed in its sub-windows.

### Data pages for foods, units and labels

The Data Management area has a page each for foods, units and labels, chosen from a drop-down at the top, with a table and buttons to create, edit, delete and combine entries.

#### The tables sort, search and page

The foods, units and labels tables are sorted by name at first, show 15 rows per page and have a search box above them.
Every row has Edit and Delete buttons.

#### A name is required to save

The create and edit dialogs of foods, units and labels cannot be confirmed while the name is empty.

#### Columns can be shown or hidden

A gear button chooses the columns of each table.
The id and date added start hidden, as do a unit's description, standard quantity and standard unit.

#### A table can be downloaded as JSON

The Download button under the foods, units and labels tables saves the page's entries to a file named export.json, not only the rows on the current table page.

#### What the foods table shows

The foods table shows name, plural name, description, recipe count, label, on hand (for the viewer's household, as a check or cross) and the number of substitutions.
Labels sort by their name and substitutions by their number.

#### The recipe count links to the recipes

In the foods table a recipe count above zero is a link to the recipe search filtered by that food; a zero is plain text.

#### What the units table shows

The units table shows name, plural name, abbreviation, plural abbreviation and, as a check or cross, whether the abbreviation is used and whether amounts are shown as fractions.

#### A cancelled create dialog keeps what was typed

The create dialog is emptied after something is created; if it is closed without creating, the typed values are there when it is opened again.

#### Choosing a label's colour

The label dialogs take a colour as text, from a colour picker with swatches, or as a random colour by button, and preview the label once it has a name.
The table shows each name in its label's colour.

### Combining and cleaning up on the data pages

From the data pages people combine duplicates, delete several entries at once, clear out unused foods and labels, and add ready-made data.

#### Combining asks for a source and a target

The Combine dialog of foods, units and labels has two searchable fields for source and target and says that the source will be deleted.
Once two different entries are chosen, foods and labels show an example sentence naming both, and units say which is merged into which.

#### Combining an entry with itself does nothing

Confirming the Combine dialog with a field empty, or with the same entry twice, closes it without any change or message.

#### Bulk actions need a selection

Rows are selected with checkboxes and the bulk action button is disabled while none is selected.
Choosing an action clears the selection, even if the following dialog is cancelled.
Units and labels offer only Delete; foods also offer Assign Label.

#### Bulk delete lists what will go

The confirmation for deleting a selection lists the names of all selected entries, and the entries are then deleted one after another.

#### Deleting a used food warns about recipes

Before foods are deleted, a warning says in how many recipes they are used, that those will be left with an empty ingredient, and links up to five of them.
With more than five there is also a link to see all of them in the recipe search.
Units and labels get no such warning.

#### Deleting unused foods and labels

The Delete Unused button on the foods and labels pages looks up the unused ones and asks for confirmation, naming the first 10 and how many more there are.
Units have no such button.

#### Nothing unused is only announced

If there is nothing unused, no dialog opens and a message says there are no unused foods, or no unused labels, to delete.

#### Assigning one label to many foods

Assign Label warns that existing labels may be overwritten, lists the selected foods and sets the chosen label on each.
Confirming without a label changes nothing.

#### Seeding from the data pages

The Seed button on the foods and units pages asks for a language, preselected to the interface language, and lists the interface languages with how far each is translated.
The labels page has no Seed button.

#### Seeding into existing data warns

If the group already has foods (on the foods page) or units (on the units page), the Seed dialog warns that there are items already and that one with the same name will not be added again.

#### First-time setup seeds by default

The first-time setup offers to use seed data, switched on by default, and then seeds foods and units in the interface language.
A failure shows a general something-went-wrong message.

#### Registering a new group can seed it

When registering with a new group, a Seed Data checkbox, off by default, asks for the group to be seeded; joining an existing group offers no such choice.

### Editing what is known about a food or unit

The create and edit dialogs of foods and units collect names, settings, aliases and, for foods, substitutions and the on-hand mark.

#### The on-hand box concerns only your household

Ticking On Hand on the foods page adds the viewer's household to the food's on-hand households and unticking removes it; other households' marks are left as they are.

#### Fields of the food dialogs

A food's dialogs take name, plural name, description, one label and an on-hand checkbox.
Aliases and substitutions are reached only from the edit dialog, not while creating.

#### Fields of the unit dialogs

A unit's dialogs take name, abbreviation, both plurals, description, a standard quantity (not below zero) with a standard unit of fluid ounce, cup, ounce, pound, milliliter, liter, gram or kilogram, and the settings for abbreviation and fractions.
Both settings start off when a unit is created here.

#### The alias window tidies the list

On confirming, the alias window drops empty aliases, repeats, and ones exactly equal to the food's or unit's name, plural name or abbreviations.
The comparison is case-sensitive and no message says what was dropped.

#### Editing a food's substitutions

The substitution window has rows of a substitute food and a note, never offers the food itself, and on confirming drops empty rows and a food named a second time.

#### A substitution can be made both ways

Each row with a food has a checkbox for the reverse substitution, ticked if the other food already names this one.
A change to it is written to the other food only after the edit is confirmed: ticking adds it, unticking removes it with its note.

#### Removing a row leaves the reverse alone

Deleting a substitution row in a food's window does not remove the opposite substitution that the other food may hold.

#### The food edit dialog lists its recipes

Below the fields, the recipes using the food are listed alphabetically, 10 per page, with links and Previous and Next.
The section is absent when there are none.

#### Failing to load recipes can be retried

If a page of the food's recipes cannot be loaded, the dialog keeps what it shows, says loading failed and offers Retry without closing.

### Choosing foods, units and labels while typing

The recipe ingredient editor and the shopping list offer foods, units and labels in searchable pickers, some of which can create a missing entry on the spot.

#### Creating a food or unit from the recipe editor

When the typed name is not exactly an offered food's or unit's name (ignoring case), a Create button appears under the list.
Pressing Enter also creates one, unless the selected entry's name contains the typed text.
The new entry gets only that name and is put on the ingredient.

#### Substitutes for one ingredient

The ingredient menu adds or clears substitutions for that ingredient only, each a food or a note; these pickers cannot create foods.
The section always shows when the ingredient has substitutions.

#### Creating from a shopping item's fields

The food and unit fields of the shopping list item editor have a Create button and also create on Enter, but not when an entry of exactly that name exists.
The label field offers no creation.

#### Changing an item's food resets its label

In the item editor, choosing another food sets the item's label to that food's label, or to none if the food has no label.

#### An item's label can be saved to its food

When a shopping item has a food and a label that differs from the food's, a button saves that label as the food's own label.

#### Adding by picking a suggestion

On a shopping list, picking a suggested food adds it right away, or only fills it in while the further options are open.
Suggestions appear once something is typed and show the name, plural where the language calls for it.

#### Unknown text is added as a note

Text that matches no food exactly is added as the item's note, joined by a comma with anything in the note field.
With neither food nor note nothing is added.

#### Saving the typed text as a new food

With the further options open, text that matches no food can be saved as a new food and added in one step.
Without that choice no food is created.

### Matching parsed ingredients to foods and units

The ingredient parser dialog of a recipe helps to resolve foods and units that the parsed text names but the group does not know.

#### Which parsed ingredients are reviewed

Ingredients are reviewed one at a time if the parser's confidence is below 85% or they name a food or unit the group does not have.
Linked sub-recipes are never reviewed.

#### Creating a missing food or unit

During review a button creates the missing unit or food under the parsed text.
Later ingredients of the same run with that name, ignoring case, are filled in with it.

#### Keeping the parsed text as an alias

If the person instead picks an existing food or unit whose name differs from the parsed text, a button adds that text as its alias at once, without waiting for the recipe to be saved.

#### Refused creation is explained

If a missing food or unit cannot be created in the parser dialog, it says that it can't be created and to contact the administrator for permission.

### How foods, units and labels show on screen

Recipes and shopping lists display unit and food names, unit systems, label groups and what is on hand.

#### When a food name is plural

A food stays singular for amounts above 0 up to 1.
Otherwise the interface language decides: always plural, never, or (the default) plural unless there are both a quantity and a unit.

#### Showing a recipe in another unit system

A recipe can be shown as written (default), metric or imperial.
Only ingredients whose unit has a standard measure from the other system are converted, on screen only, and the choice is remembered in the browser.
The button is disabled if no ingredient can be converted.

Why: Guessing the system from the reader's language could silently rewrite every quantity, so conversion is something the reader opts into.

#### Which unit name is shown

An ingredient shows its unit only when it has a quantity, using the abbreviation if the unit says so and has one.
The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.

#### Fractions or decimals

An amount in a unit set to fractions, or without a unit, is shown as a fraction with denominators up to 10; other units show up to three significant digits.

#### On-hand foods start unticked when adding a recipe

In the add-to-shopping-list dialog, ingredients whose food the household has on hand are unticked and moved to the end of their section; they can still be ticked.

#### Shopping lists are grouped under labels

Unchecked items appear in collapsible sections headed by label name in the label's colour, items without a label first under No Label and the rest in the list's label order.

#### Reordering and managing labels from a list

A list's menu opens a window to drag its labels into a new order, applied on Save.
Another menu entry goes to the labels data page.

#### The recipe finder can count foods on hand

The recipe finder has a checkbox to include ingredients on hand, offered only in one's own group and remembered for the next visit.
