# Timeline and last made

## Rules

### Nothing is recorded as cooked in the future

Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
A mistyped year kept such an entry at the top of the history.

### Timeline photos can be cropped before they are saved

Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.

### Recipe timeline

The dated history of a recipe: its creation, the times it was made, and what people noted.

#### Timeline event: something that happened to a recipe at a time

An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.

#### A new recipe starts its timeline

Creating a recipe adds a system event to it saying that it was created.

#### Adding a timeline event

A user adds an event to a recipe of the group.
It is stored in their name even if the request names another user, and without a time it gets the time of the request.
For a recipe not in the group the answer is 404.

#### Changing or deleting a timeline event

Subject, message and image of an event can be changed; its time stays.
Removing the image deletes its files.
A deleted event is gone.

#### A timeline event can carry an image

An uploaded image is kept with the event, which then says it has one.
Its media address serves it without signing in.

#### Generated event subjects are read in the reader's language

Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
Subjects people typed are returned as stored.

#### Timeline changes notify the recipe's household

Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.

### Timeline event calls

Signed-in users list, read, add, change and delete timeline events and upload an image for an event.

#### Generated subjects are translated when read

Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.

#### Fields of a new event

A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
Any user may choose any of the three types.
It is answered with 201.

#### Event time is free

The time of a new event may be given as any past or future moment and is stored as UTC.

#### Events are listed by creation, not by event time

Without a sort field the event list is ordered by when events were entered, so a backdated event appears as the newest.
Ordering by event time has to be asked for.

#### Event list covers the group

The event list without a filter holds the events of all recipes of the group, from all its households and users.

#### Events show the recipe's household

A returned event names its group and household.
They are those of the recipe, also when someone of another household added it.

#### Adding an event does not mark the recipe as made

Adding a timeline event through the API leaves the last-made date of the recipe unchanged, whatever the event says.

#### Left-out fields stay on change

A change of an event must send the subject.
A message or image state that is left out or sent as null stays as it was, so a message is cleared only by sending an empty text.

#### What a change cannot touch

A change cannot move an event to another recipe or user or change its type.
These stay whatever the request contains.

#### Deleting an event returns it

Deleting an event answers with the removed event and deletes its image folder.

#### What an event notification carries

The notification for a timeline change is of the kind recipe updated and names the recipe with a link.
Its data says whether the event was created, updated or deleted and gives the recipe's slug and the event's id.

#### Missing translations fall back to English

A generated meal subject that has no translation in the requested language is returned in US English.
A subject of type info that is not such a key is returned as stored.

### Timeline event images

Pictures uploaded to timeline events are converted, stored with the recipe and served from media addresses.

#### Uploading an event image

An image is uploaded as a file together with a file extension, both required.
The answer only says that the event now has an image.

#### Three sizes are stored

Every uploaded event image is saved as WebP in three versions: at most 2048 pixels on the longer side, at most 1024, and a small center-cropped square.
The uploaded file itself is not kept.

#### A broken upload keeps the old image

If the uploaded file cannot be read as an image the request fails, and an image the event already had stays unchanged.

#### Replacing an image is silent

Uploading a new image over an existing one replaces the files and sends no notification; only the first image does.

#### The image mark can be set without a file

Adding or changing an event may set it to "has image" without any upload.
The event then claims an image that its media address does not find.
A new event is marked as without image unless said otherwise.

#### Addresses of event images

The image is fetched by recipe id, event id and one of the three version names, always as WebP.
A version that does not exist answers 404 and any other file name is refused.

### Marking as made adds no event

Setting a recipe's last-made date stores the date for the user's household and sends a recipe-updated notification, but creates no timeline event.
Any user of the group may do it, also for another household's recipe.

### Timeline views

The recipe's timeline dialog and the group-wide timeline page, with their filters and event actions.

#### Timeline button on the recipe page

A button in the recipe's toolbar opens a dialog with that recipe's timeline.
It is hidden while the recipe is being edited.

#### Group timeline page

The sidebar's Timeline entry opens a page titled '<group name> Global Timeline' with the events of all recipes of the group.
It requires signing in as a member of that group.

#### Oldest first by default

Both timeline views list events by their time, oldest first until the user changes it.
The filter menu offers 'Sort descending' or 'Sort ascending', and choosing it reloads the list from the start.

#### Filtering by event type

The filter menu toggles Comment, Info and System events, all on by default.
A badge on the Filter button counts the types switched off.

#### Events load while scrolling

The timeline loads 32 events at a time and fetches more as the user scrolls towards the end.
A loader with a loading-events text shows while it waits.

#### Empty timeline

When there is nothing to show, the view says 'No events found.
Try adjusting your search filters.'

#### What an event shows

An event shows its author's avatar, date, subject, an icon for its type, its image and its message rendered as Markdown.
On small screens the date stands at the top and the subject below; an image that fails to load is hidden.

#### Group timeline leads to the recipes

On the group timeline each event also shows a card of its recipe, and clicking the event opens the recipe.
The dialog on a recipe page shows no such cards.

#### Who is offered Edit and Delete on an event

The menu with Edit and Delete appears only on one's own events that are not system events.
Admins get no menu on other people's events, although the server would let them change them.

#### Editing an event

The edit dialog changes subject and message and can upload, crop or remove the image; the event's date cannot be changed.
Pressing Enter does not submit.
Success shows an 'updated' message, failure 'something went wrong'.

#### Text is saved even if the image fails

When an edit saves the text but the new image cannot be uploaded, the changed text stays and a 'something went wrong' message is shown.

#### Deleting an event

After confirming 'Are you sure you want to delete this event?', the event disappears from the list with a success message.
If the server refuses, it stays and 'something went wrong' is shown.

### Made this and last made

The last-made button on the recipe page and the dialogs behind it.

#### Last made on the recipe page

Members of the group see a button with the date their household last made the recipe, or 'Never'.
It appears once that date has been loaded.

#### Made this dialog

Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
Pressing Enter does not submit.

#### What made this records

Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
The subject is written in the app language of the person submitting.

#### Made this only moves last made forward

The household's last-made date is set to the chosen day only if it is later than the current one, or there is none.
Recording an older cooking adds the event and leaves the date.

#### Including linked recipes

For a recipe that uses other recipes as ingredients, the dialog lists them, none ticked.
Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.

#### Messages after made this

Success shows 'Added to timeline'.
If the event cannot be created, 'Failed to add to timeline' is shown, nothing else is recorded and the dialog closes with its input cleared.

#### Some failures after made this are not reported

If the event was created but the image upload or the last-made update is rejected by the server, the app still reports 'Added to timeline' and the button may show a date that was not saved.

#### Correcting last made while editing

In edit mode the button shows a pencil and opens a calendar.
Saving sets the household's last made to the end of the chosen day, earlier dates included, without adding a timeline event.
When there is a date, a Clear button removes it, so the button reads 'Never'.

#### Made this stays where comments are off

Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
