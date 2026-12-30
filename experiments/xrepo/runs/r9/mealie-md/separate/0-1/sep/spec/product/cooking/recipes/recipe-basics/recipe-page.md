# Viewing, editing and cooking from a recipe

## Rules

### Visitors get a read-only view

Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
On the recipe page their menu offers only printing and print preferences.

### Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
Nothing of it is saved to the recipe.

### Unsaved edits are not dropped silently

Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
While the editor is open, the browser also warns before reloading or closing the tab.

### Quantities stay as written until the reader opts in

Unit conversion is off by default and nothing is inferred from the reader's language.

Why: Guessing wrong would silently rewrite every quantity on the page.

### The recipe page

The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

#### Edit is offered to those who may change the recipe

The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
While that household's preferences are not loaded, other households' members see no button.

#### The address can open a mode or a scale

Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
Leaving the mode removes its parameter.

#### A recipe a visitor cannot load leads to the group page

When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.

#### Empty and switched-off parts are not shown

When reading, categories, tags, tools and notes appear only if the recipe has some.
Nutrition and files appear only if the recipe's settings show them.

#### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them.
A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

#### Writing and removing comments on the page

Members get a comment field whose Submit button is disabled while it holds only blanks.
A Delete button appears on a comment for its author and for admins and deletes without asking.
Comments are not shown in cook mode or in the editor.

### Editing a recipe on its page

The recipe page switches into an editor for the recipe's content, settings, picture and files.

#### Saving from the editor

Save refuses a form that does not validate, such as an empty name.
After success the page returns to reading, and if the name change gave a new slug, the address changes to it.

#### Changing the owner in the editor

The owner field lists users with their household's name.
It is enabled only for the current owner and admins.

#### Only the owner can switch the lock

In the recipe settings the Locked switch is disabled for everyone but the owner.
The public switch notes that group and household privacy also decide whether the recipe is visible.

#### Pasting an image asks before using it

While editing, an image pasted from the clipboard is previewed in a dialog and becomes the recipe picture only on confirmation.
Further pastes are ignored while that upload runs.

#### Adding ingredients

A member adds an empty row, a row that refers to another recipe (with quantity 1), or many at once.
Rows can be dragged into a new order or have one inserted above or below, and a newly added row takes the focus.

#### Bulk add takes one ingredient per line

Blank lines are dropped.
Helpers trim whitespace, cut the first character of each line, or split a paragraph at numbers such as 1) or 1.

#### Unparsed ingredients prompt parsing

When a recipe has ingredients but none has a food or unit, the editor shows a notice with a Parse button.
Saving the parser's result saves the whole recipe at once and returns to the editor if it was open.

#### Linking ingredients and notes to a step

A dialog lists ingredients not yet linked apart from those linked to other steps, grouped by ingredient section, plus the notes.
Auto ticks ingredients recognised in the step's text, and Next step saves and moves on.

#### Images dropped into a step

An image file, or an image address dragged from another page, is attached to the recipe as a file and embedded at the end of the step.
A failed address shows 'Failed to attach image', and a blob address is rejected with advice to save the image first.

#### Adding a file

The dialog takes a name, an icon and a file.
Without a name the file name minus its extension is used, and without a file an error is shown.

#### Opening, downloading and embedding files

Image files open in the viewer and other files in a new tab, and each can be downloaded.
In the editor, Copy puts an image tag for the file on the clipboard.

### Reading along while cooking

Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.

#### Cook mode

Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
If any step has linked ingredients, it shows one column of steps with their ingredients, followed by the ingredients linked to no step.

#### Keeping the screen awake

Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
It is on by default.

#### Ticked ingredients last for the browser session

Ingredients ticked on a recipe stay ticked across reloads in the same tab session, kept per recipe.
They can also be copied as text, with section titles in brackets.

#### Steps can be marked off

Clicking a step while reading marks it off, and clicking a section title does so for all steps of the section or takes it back.
This is forgotten when the page is left.

#### Scaling by servings

The reader enters a number of servings or steps it up and down, and can reset to the original.
The base is the servings, else the yield, else 1.
Editing is offered only if some ingredient has a food or unit, and stepping down stops at 1.

#### Choosing a unit system

The reader picks As written, Metric or Imperial (US) units for ingredients.
The control is disabled when no ingredient of the recipe can be converted, and the editor always shows the stored values.

#### Print preferences

The reader chooses the picture's place (left, right, hidden) and whether to print description, notes, nutrition, substitutions, ingredients under each step and ingredients of linked recipes, with a preview.
By default the picture is left and description, notes and substitutions are on, the others off.

### Recipe actions menu

The menu on a recipe page and on recipe cards offers sharing, downloading, duplicating, planning, shopping and deleting.

#### Share gives a plain link for public recipes

If the recipe, its household and its group are all public, Share opens the device's share sheet with the recipe's address, or copies it and says so.
Otherwise it opens the dialog for share links.

#### Download creates a share link

Download makes a new share link for the recipe and fetches its zip through it.
PDF download shows 'Preparing PDF...' until the file has arrived.

#### Duplicating from the menu

A dialog proposes the current name for the copy, and the app then opens the copy.

#### Delete in the menu is for owner and admin

The menu lists Delete only for the owner or an admin, and warns an admin who is not the owner that the recipe isn't theirs.
The editor's Delete button is shown to everyone who can edit.
After deleting, the app goes to the recipe list.

#### Cards offer a shorter menu

A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.

#### The group's recipe actions

The recipe page's menu lists the group's custom actions, applied with the current scale.
A post action reports that the message was sent or that something went wrong.

### Rating and recording cooking

The stars, the Last Made button and the I Made This dialog.

#### The average is shown only to those who cannot rate

Where a user can rate, the stars show their own rating and never the group's average.

Why: The average is only a fallback for when the reader cannot be offered a rating of their own.

#### Rating with stars

Members rate in whole stars, and clicking the current rating again removes it.
They see their own rating, empty if they have none; visitors see the average, with halves.

#### I Made This

The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry.
Last made moves only if the date is later.
The result is reported, including when only the image failed.

#### Recording linked recipes too

The dialog lists recipes used as ingredients, unticked.
Each ticked one gets its own timeline entry and, if later, the same last made date.

#### Correcting the last made date

In the editor the same button opens a date picker where the date can be set, also to an earlier one, or cleared.
The week starts on the household's first day.
