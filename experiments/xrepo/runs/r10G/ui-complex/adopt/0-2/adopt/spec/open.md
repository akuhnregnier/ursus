# Open questions

Each answer says which sentence then stands in the spec.

## Opening a link asks before it replaces your drawing: a link that can't be loaded

If a share link fails to load (deleted, server error), the app says so and shows an empty canvas, which the browser then keeps in place of your drawing.
An address that names a drawing file does this without even asking first.

- Fault: "A link that can't be loaded leaves your drawing as it was."
- Intended: "A link that can't be loaded leaves an empty canvas in place of your drawing."

## A room link opens the room's drawing: a second room link during a session

Opening another room's link in a tab that is in a session changes the address, but you stay in the old room.
What you then draw reaches the old room's members.

- Fault: "Opening another room link leaves the session and joins that room." (or: "... asks first")
- Intended: "During a session, other room links are ignored." The address should then keep showing your room.

## The servers can't read what you share: the key in error reports

On excalidraw.com, errors are reported to an outside service, and only the report's own address has the part after `#` removed.
The service's library also records address changes as a trail, which would include the keys of room and share links.
This was read from the code and not seen in a real report.

- Fault: "The key never leaves the browser, also not in error reports."
- Accepted: "Error reports may contain the key of a link."

## Opening a link: a share link with a damaged key

A share link whose key is wrong leaves the app loading for ever, without a message.

- Fault: "A damaged share link says that it can't be opened and leaves your drawing as it was."
- Intended: no sentence.

## A share link does not change after it is made: images that fail to upload

A share link is reported as made even if images in it failed to upload, and its readers miss them.
In a session, an image that failed to upload is not tried again and no message appears.

- Fault: "An image that can't be uploaded is told, and tried again. A link is only given out when it is complete."
- Accepted: "Images can be missing for others without a message."

## Starting a session makes a room from the canvas: images too large to share

An image of up to 4 MB can be put on the canvas, but the upload limit counts it about a third larger.
Images between about 3 and 4 MB therefore stay on your screen only, they hold back other images waiting to upload, and a share link with one can't be made.

- Fault: "Every image the canvas accepts can be shared."
- Intended: "Only images up to about 3 MB can be shared."

## The servers can't read what you share: names when following

When you follow somebody, that person's name goes to the collaboration server unencrypted.

- Fault: "The server can't read names either."
- Accepted: "The server learns the names of people who are followed."

## A lost connection comes back by itself: the offline warning

The app means to warn you when you are offline in a session, but the warning has lost its styling and may not be visible.

- Fault: "Without network, a warning on the canvas tells you that your changes are not being saved."
- Not wanted: no sentence.

## A room link opens the room's drawing: a room link with a damaged key

If the key has the wrong length, the app says that live collaboration is disabled and shows your own drawing, but looks and partly behaves as if you were in a session.

- Fault: "A damaged room link opens your own drawing, outside any session."
- Intended: no sentence.

## Opening a link asks before it replaces your drawing: your images after saying no

If you say no to a share link, your shapes stay, but the app looks for your images in the link's storage.
They show as broken until you come back to the tab from another one or reload.

- Fault: "If you say no, your drawing stays as it was, images included."
- Accepted: "If you say no, your images may show as broken until you reload."

## What others draw is no step in your undo history: a room link opened in a tab that is already open

If you paste a room link into a tab where the app is running and the room's drawing comes from storage, as when nobody else is there, the whole drawing becomes one step of yours.
Undo then removes it, also for those who join.

- Fault: "Joining a room is never a step in your undo history."
- Intended: "Opening a room link in an open tab can be undone, which empties the room."

## Guesses to confirm: goals, constraints and reasons

The code does not state these, so they are inferred from texts in the app and comments.
Confirm them, or say which to change. Confirmed ones stay as they are.

- Goals: drawing together means seeing each other work on one drawing; a share link hands over a drawing without a file and without changing yours.
- Constraints: older clients and older collaboration servers must keep working; share links in older data formats must keep opening. An address with `?id=` asks to replace your drawing and then loads nothing, so it is not promised.
- Reason of the second message format: less to send, and a cursor arrives together with what it drags.
