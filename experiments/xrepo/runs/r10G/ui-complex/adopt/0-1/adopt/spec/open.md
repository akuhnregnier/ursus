# Open questions

## A link that fails to load can empty your drawing

No entry says what happens when a link can't be loaded.
If the server can't deliver a shared link (after you agreed to replace your drawing), or a link to a drawing file elsewhere can't be read (without any question), the canvas opens empty and that replaces the drawing stored in the browser.

- Fault: "A link that can't be loaded leaves your drawing as it was." is added after the fix.
- Intended: "A link that can't be loaded leaves an empty canvas in place of your drawing."

## Undo after joining can empty the session for everybody

"Undo doesn't record what others change meanwhile" leaves out the drawing you find on joining.
If you enter a session link in a tab where the app is already open, and no other member is there, the loaded drawing counts as your own step: undo removes it, also from what is saved. This was read from the code, not tried.

- Fault: "Undo never removes the drawing you found on joining." is added after the fix.
- Intended: "Undo right after joining can remove the session's drawing."

## Opening another session link while in a session

"Joining shows the session's drawing" doesn't cover this.
The address changes to the new link, but you stay in the old session, so copying the address invites people to the wrong one.

- Fault: "Opening another session link leaves the current session and joins that one." is added after the fix.
- Intended: "While in a session, other session links are ignored.", and the address has to go back.

## May the key end up in error reports?

"Servers get drawings only encrypted" speaks of drawings, not of the key.
On the public site, errors are reported to an outside service.
The page address is cut before the `#` there, but the service's library by default also records address changes, which would include the link with its key. This was read from the code, not tried.

- No: "The key of a link is never sent to any server." is added, once checked and fixed.
- Accepted: "Error reports can contain session and shared links with their keys."

## A shared link can lack images without saying so

"A link is a copy of the moment" names no images.
If an image fails to upload, you still get the link, and whoever opens it sees the image missing.

- Fault: "A link holds all images of the drawing; if one can't be stored, you get a message and no link."
- Intended: "A link may lack images that couldn't be stored."

## Some images are accepted but can't be shared

No entry names a size limit.
The canvas accepts an image up to 4 MB, but sharing measures it about a third larger.
Such an image stops a shared link with a general error, and in a session it shows "file too big" and holds back images uploaded together with it.

- Fault: "Every image the canvas accepts can be shared."
- Intended: "Images over about 3 MB can't be shared."

## Deleted elements can return after more than a day

"Deletions are passed on for a day" says only that.
A member who was asleep or offline for longer still has the element, and it comes back for everybody.

- Fault: "What was deleted stays deleted."
- Intended: "A deletion older than a day can be undone by a member who missed it."

## The relay server can read names when somebody follows

"Servers get drawings only encrypted" leaves names out.
Following a member sends their name to the relay server unencrypted.

- Fault: "Names reach the server only encrypted."
- Intended: "The relay server learns who follows whom, by name."

## A shared link with a damaged key never finishes loading

No entry covers it.
The app keeps showing that it loads and gives no message.

- Fault: "A damaged link shows a message, and your drawing opens."
- Intended: nothing is added.

## A refused session link leaves the app half in a session

"A broken key is refused" says only that nothing is joined.
The app still looks as if in a session: images of your own drawing don't load, and changes from your other tabs aren't taken over.

- Fault: "After a refused link your own drawing opens as usual." is added after the fix.
- Intended: "After a refused link, reload the app without it to go on."

## Are these goals and reasons right?

They are partly guessed.
Goal of live collaboration: thinking something through together without passing files around.
Goal of shared links: handing over the drawing as it is now without it changing.
Constraints: separate services, and mixed versions in one session.
Reasons of the decisions: the key after the `#`, turns for newcomers, spread reconnects and no listing come from code comments; two formats (less traffic, no version shut out) and rebuilding from storage are partly my reading.

- Yes: the entries stay.
- No: say what is right, and it replaces the entry.
