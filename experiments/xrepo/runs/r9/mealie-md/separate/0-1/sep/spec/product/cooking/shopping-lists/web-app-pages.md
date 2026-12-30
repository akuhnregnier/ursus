# Shopping pages

## Rules

### Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

### Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
The setting is off by default, shared by both places and remembered in the browser.

### Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
Deleting a single item does not.

### Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

### Item changes show before they are saved

Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.

### Shopping lists overview page

Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.

#### Message when there is no list

If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.

#### A single list opens directly

When exactly one list would be shown, the overview goes straight to it.
It stays on the overview if reached through the list page's All Lists button or after Show All has been toggled.

#### Creating a list from the overview

The create button opens a dialog asking for a name.
Surrounding spaces are removed and Create stays disabled while the name is empty; after a successful creation the cards are reloaded.

#### Deleting a list asks first

The bin button on a list card asks “Are you sure you want to delete this item?” and deletes the list only on confirmation.

#### Changing a list's owner

The person button on a card opens an Edit User dialog with a choice of the household's members, sorted by full name, with the current owner preselected.
Confirming the same owner changes nothing.

#### Owner and delete buttons are on every card

With Show All ticked, the overview shows the owner and delete buttons on other members' lists too; the page does not hide or disable them by permission.

### A shopping list's page

Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for the whole list.

#### List page header

The header has an All Lists button back to the overview, the list's name, and buttons for copying, checking all items and a menu with Reorder Labels and Manage Labels; a search button joins them on long lists.

#### Nothing is shown until the list has loaded

The list page stays empty until the list has been fetched, so a list that cannot be fetched shows neither content nor an error of its own.

#### Unchecked items are grouped by label

Unchecked items appear in one collapsible section per label, open at first, headed by the label name in the label's colour.
Items without a label come first under “No Label”, the others follow the list's label order, and labels without items get no section.

#### Same foods are kept together

Within the page, unchecked items with the same food name, or else the same note, are placed next to each other, the group taking the place of its earliest item.
This stops once you reorder items by hand, until you leave the page.

#### Reordering items by dragging

An item is dragged by its arrows handle within its label section.
The new positions of the unchecked items are saved.

#### Checked items are folded away

Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
Each is struck through and shows “Completed on” with the date.

#### A checked item can only be unchecked on its row

A checked item's row has its checkbox but no edit button, drag handle or menu.
To edit or delete it alone, you uncheck it first.

#### Swiping checks an item

Swiping a row sideways by at least 50 pixels, to the right (to the left in right-to-left languages), toggles its checkbox.
A mostly vertical or diagonal movement scrolls instead.

#### Checking off can be undone

About half a second after you check off an item, a message “Checked off …” names its food, else its note, else “Ingredient”, and offers Undo for 4 seconds.

#### Deleting one item is immediate

The menu on an item's drag handle offers Edit and Delete.
Delete removes the item at once, without confirmation.

#### Checking all items

Check All Items asks for confirmation and then checks every unchecked item.
With nothing left to check, the button opens no dialog.

#### Unchecking all items

The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.

#### Deleting checked items

The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item on confirmation.

#### Copying the list

The list can be copied as text or as Markdown; only unchecked items are taken, section by section as shown.
Text headings read “`[Label]`”; Markdown uses “# Label” and “- `[ ]` item” lines.

#### No heading for a wholly unlabelled list

If none of the unchecked items has a label, the copy has no “No Label” heading, only the items.

#### Reorder Labels dialog

Reorder Labels shows the list's labels to be dragged into order; Save stores the order for this list and regroups the items.
Closing without saving discards the changes.

#### Manage Labels leaves the list

Manage Labels in the list's menu opens the group's label management page.

#### Linked recipes under the list

If recipes are linked, the page shows their number and a card for each with the times it was added, a minus button that removes it once and a plus button that adds it once more.
A click is ignored while an earlier one is still being processed.

#### Seeing which recipes an item is for

An unchecked item that records recipes linked to the list has a fork-and-knife button that shows or hides those recipes under it.

#### Keeping the screen awake

A switch at the bottom of the list page keeps the screen from sleeping while the page is open.
It is shown only where the browser supports this, and the choice is remembered.

### Adding and editing items in the web app

The list page has a quick-add field for new items and an in-place editor for existing ones.

#### Typed text becomes a food only on an exact match

Text that is not picked from the suggestions is linked to a food only if it equals its name, plural name or an alias; otherwise it is kept as the item's note, joined with a comma to any note entered in the options.

Why: Free text must never be silently turned into a different food.

#### The editor works on its own copy

The form edits a copy of the item, so a reload of the list does not interrupt typing.
Cancel leaves the row unchanged, but the typed values are still in the form when the same row is opened again.

Why: A refresh must not interrupt the person who is editing.

#### Where the quick-add field sits

On small screens the add field is in a panel fixed to the bottom of the screen; on larger ones it is above the items.

#### Picking a food adds it at once

Food suggestions appear once you type.
With the options closed, picking one adds the item immediately; with them open it only fills in the food so other fields can be set before saving.

#### Empty items are not added

Submitting with no text, food or note adds nothing.
After an item is added, the field is cleared and keeps the focus for the next one.

#### What a new item starts with

A new item goes after the last position on the list, is unchecked and has quantity 0 unless one is entered.
It takes the chosen food's label when no label was picked.

#### More options when adding

A chevron in the add field shows or hides quantity, unit, note, label and a Save button.
On small screens a tap outside the panel closes them again.

#### Saving typed text as a new food

With the options open and typed text that matches no food exactly, a button “Save "…" as a new food” creates the food and adds the item with it.

#### Editing an item in place

The edit button turns one row into a form for food, quantity, unit, note and label with Delete, Cancel and Save; opening another item closes the first.
The cursor starts in the note for an item with a note and no food, else in the food field.

#### Enter saves in the editor

Enter in the quantity or note field saves; Shift+Enter in the note starts a new line.

#### Quantity cannot go below zero

The quantity field accepts numbers from 0 upwards, and an emptied field counts as 0.

#### Changing the food changes the label

Choosing another food in the editor replaces the item's label with that food's label, or clears it if the food has none.

#### Making a label stick to the food

When an item's label differs from its food's, a Save Label button stores the label on the food itself at once, without saving the item.

#### New foods and units from the editor

The food and unit fields let you create a food or unit that does not exist yet and assign it to the item.

### Searching a long list

The list page can filter its items by a search text.

#### No bulk actions or reordering while searching

While a search text is entered, Check All, Uncheck All, Delete Checked and dragging are disabled, because they would also affect hidden items.
Copying still takes all unchecked items.

#### Search only for lists over 20 items

The search button appears only when the list has more than 20 items, checked ones included, and stays while the search field is open.

Why: A smaller list fits on a screen or two, where scrolling is as quick as searching.

#### No typo matching on shopping lists

Search on a list matches exactly, by beginning or within words, not approximately; matching items stay in their label sections and order, and the rest are hidden.

Why: The list keeps its aisle order, so a weak fuzzy match could not be told apart from a real one.

#### What search looks at

Search matches an item's food name, plural name and aliases, its note, its unit's name and abbreviation and its label's name, in checked and unchecked items.

#### Search results and no results

While searching, the checked section opens and counts only matching items.
If nothing matches, the page says there are no results.

#### Closing search clears it

Closing the search field also clears its text, so no items stay hidden.

### Staying in step with the server and working offline

The list page reloads itself, keeps changes that are not yet saved in the browser and sends them later.

#### Message when changes cannot be saved

When saving fails, the page says “Some changes couldn't be saved.
They stay on this device and will be sent again.” once per run of failures.

Why: Unsaved items look saved, so the message is the only sign that they are not.

#### Old queued changes are dropped

If the list on the server was updated more than 5 minutes after this browser's queue was last in step, the queued changes are discarded without a message.

Why: A queue that far behind cannot be applied reliably.

#### The open list refreshes itself

While open, the list is reloaded every 5 seconds.
This pauses after 5 minutes without user activity and while the page is busy, such as during a drag or with Reorder Labels open.

#### Offline banner and limits

Offline, a banner says items can still be added, changed and removed and will sync once back online.
The linked recipes and their plus and minus buttons are disabled.

#### Unsaved changes survive and are retried

Changes that fail to save stay queued in the browser and are laid over the reloaded list, then sent again while that list's page is open: deletions first, then updates, then new items.

#### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.
