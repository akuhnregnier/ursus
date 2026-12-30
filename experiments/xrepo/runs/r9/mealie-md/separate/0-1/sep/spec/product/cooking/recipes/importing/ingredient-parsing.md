# Reading ingredient lines

## Rules

### The parser keeps the line it was given

Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it.
A wrong guess could not be checked once the line was gone.

### Of a range of amounts the parser takes the lower one

A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note.
Averages and upper ends surprised people who were shopping.

### Ingredient lines are parsed into quantity, unit, food and note

A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
Each result keeps the input and says how confident the parser is.
Alternatives such as 'stock or broth' become substitutions or stay as text.
Parsing saves nothing.

- An AI answer with another number of ingredients than was sent is refused.

### Parsed units and foods are matched to the group's own

A parsed unit or food that matches one of the group, by name, plural, abbreviation or alias, also approximately, is returned as that one; otherwise it stays a new name.
A unit and food that together name a known food are read as that food.

### Ingredient parsing

Ingredient lines are split into their parts by one of three parsers and matched to the group's units and foods.

#### An alternative ingredient never creates a food

No parser makes up a new food for a substitute: an alternative that matches none of the group's foods is kept as text.

Why: A substitution can only refer to a food that exists; a reference to any other would be dropped on saving and the alternative lost.

#### The default parser knows the group's units

The default parser is given the group's unit names and abbreviations, and matches a parsed food to the group's from a similarity of 85 and a unit from 70 out of 100.

#### A second measurement goes into the note

With the default parser, a further amount of the same ingredient, such as '(42g)', is put in parentheses at the start of the note.

#### Only a bare known food becomes a substitution reference

With the default parser, an alternative is linked as a substitute food only when it has no quantity, unit or note of its own and matches a food of the group; otherwise it is kept as substitution text.

#### The brute force parser assumes one and scores matches

A single word is read as a food with quantity 1.
Confidence is the average of four parts, where quantity and note always count as sure and a unit or food counts as unsure when it matches none of the group's.

#### The AI parser sends all lines at once and scores itself

All lines go to the group's default provider in one request, together with the group's units.
Quantity is sure only when it agrees with a simple reading of the line, and the note by the share of its words found in the line.

### The ingredient parsing dialog

A dialog on the recipe page that parses the recipe's ingredient lines, lets the user settle doubtful ones and saves the result.

#### The default parser depends on the language

With nothing stored, English users start on the language model parser and others on the brute force parser.
The chosen parser is remembered in the browser and never overridden.

Why: The language model parser is trained on English recipes; in other languages it finds the amount but usually not the unit.

#### Only doubtful lines are stepped through

A line is shown for review when its confidence is below 85 percent or its food or unit does not exist in the group yet; sub-recipe lines never are.
With none, the dialog goes straight to the final review.

Why: The user should spend time only on lines the parser is unsure about or that would add new data.

#### Unparsed ingredients prompt a parse

In the recipe editor, when no ingredient has a food or a unit, a notice explains this and offers a Parse button.

#### A hint warns that the language model parser is for English

When it is selected in a non-English language, the dialog says it usually misses units there and suggests another parser.

#### Changing the parser parses again

From the dialog the user can retry or choose another parser; the lines are parsed afresh and edits made in the dialog are discarded.

#### An introduction counts what needs review

After parsing, a first screen says how many lines were parsed automatically and how many need review.
Ticking don't show again skips it from then on in this browser.

#### A missing food or unit can be created in place

A line with an unknown food or unit has a button to create it, and the new one is reused on later lines with the same name.
Without permission the dialog says it cannot create it.

#### An unknown name can become an alias

If the user picks an existing food or unit for an unknown name, a button adds that name as its alias, and later lines with the same name use it.

#### A line can be deleted during review

Ticking delete turns the Next button into a delete button for that line.

#### A final review lists every ingredient

All lines can be edited, dragged into another order, deleted (not the last one) and have lines inserted above or below; each parsed line shows its original text.
An empty list starts with one blank line.

#### Saving the dialog saves the recipe

Save replaces the recipe's ingredients and saves the recipe at once, then closes the dialog.
Section titles and the links from steps to ingredients are kept, and the editor stays in edit mode if it was open.
