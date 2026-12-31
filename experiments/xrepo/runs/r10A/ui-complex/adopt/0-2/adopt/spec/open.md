# Open questions

## The key of a room or link may reach the error reporting

The rule says that the key is never sent to a server.
The app cuts it from the page address in error reports, but the reporting library by default also records address changes, which would include it.
This was not verified by running it.
Is the rule meant to cover error reports (then the code is to be checked and fixed)?

## A link that can't be fetched empties the canvas

A person with a drawing agrees to replace it, and the link is gone or the server fails.
The app says that importing failed, then shows an empty canvas, which is saved over their drawing.
A link to a drawing file elsewhere that fails does the same, even without asking first.
Keep the drawing (the code is to be fixed), or is this accepted?

## A link is handed out although its images didn't upload

If uploading an image for a shareable link fails, the person still gets the link, without a word.
Should making the link fail or warn, or is a link with missing images fine?

## Images just under the size limit can't be shared

The canvas accepts images up to 4 MiB, but sharing measures them in an encoded form about a third larger.
An image of roughly 3 to 4 MiB can be added and then fails to upload; a link with it fails with only a general message.
Should every accepted image be shareable, or what limit is meant?

## An image that fails to upload in a session stays missing

It is not tried again in that session, the person is not told, and the others don't get the image.
Should it be retried or reported, or is this accepted?

## Another room link opened during a session

The address bar then shows the new room, but the person stays in the old one.
Should they move to the new room, be told, or stay with the old address?

## Clearing the canvas during a session

The main menu hides this during a session, but the command palette still offers it, and it deletes everything for everyone.
Should it be unavailable everywhere, or allowed (then the menu should offer it)?

## A collaboration server that can't be reached

The session looks started and nothing is said, but nobody's changes arrive live.
A text for this case exists and is never shown.
Should the person be told?

## A shareable link with a wrong key

With a damaged key nothing is said and the app doesn't finish loading.
Should it say that the link can't be read and keep the person's drawing?

## The offline warning in a session

It is meant to be a highlighted banner, but by the look of the code it gets no styling.
It also says changes will not be saved, although they are stored once the connection is back and the tab stayed open.
What should it look like and say?

## Guesses to confirm

These were inferred from the code and its comments, not from a statement of intent:

- the two goals, in Live session and Shareable links;
- that no accounts, equal rights for everyone, no deletion and no expiry are meant, not merely not built;
- that links and stored data from earlier versions, and servers with only the first message format, must stay supported;
- the reason given for forbidding listing of what is stored;
- the reasons of the decisions on reconnects and the second message format.

Which of these are wrong?
