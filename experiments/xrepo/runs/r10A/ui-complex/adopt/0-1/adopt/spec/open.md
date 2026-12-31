# Open questions

## Opening a link asks before it replaces a drawing

You agree to replace your drawing, and then the linked one can't be fetched.
The app says that the import failed, empties the canvas and, as it looks from the code, saves the empty canvas over your drawing.
If that is a fault, a failed import has to leave your drawing as it was.
If it is meant, the question before replacing should say so.

## Only holders of the link can read what is shared: damaged links

A shareable link with a wrong or cut-off key can't be read.
The app shows no message and stays loading.
Should it say that the link can't be read and show your own drawing? If not, say what should happen.

## A link carries the drawing and its images

When an image fails to upload, the link is handed out anyway and opens without that image.
Should no link be made then, or a warning be shown, or is a link with a missing image fine?

## An image can be too big to share although the canvas took it

The canvas takes image files up to 4 MB, but sharing measures the image after encoding, about a third larger.
In a session the others then don't get it, nor images added along with it.
A shareable link fails with a general message that doesn't name the image.
Should everything the canvas takes be shareable, or should the lower limit be a rule and be named when the image is added?

## Only holders of the link can read what is shared: names when following

Names are normally sent encrypted, but when you follow somebody, their name goes to the relay server unencrypted.
The start of a session says that the server can't see what you draw.
Should names be hidden from the server too, or is this acceptable?

## Only holders of the link can read what is shared: error reports

Error reports remove the key from the current address only.
The error reporting service also records address changes by default, which would include the session link with its key.
This was not tried out. Should keys never reach error reports? If they may, the rule has to say so.

## Opening another session link while in a session

In the same tab, the address changes to the new link but you stay in the old session.
A reload then joins the new one.
Should you move to the new session at once, be asked first, or stay and keep the old address?

## A session whose relay server can't be reached

The app loads the saved drawing and goes on as if in a session, without any message.
Others see changes only after reloading or reconnecting.
Should the app say that you are not connected?

## A warning while offline says that changes will not be saved

The app keeps what you change while offline and saves it for the session after reconnecting.
The warning also appears without its warning colours.
Should the warning say what really happens, or should changes made offline not be promised?

## Goals, constraints and reasons that were guessed

Please confirm or correct these, which the code states only in part or not at all.
Both goals: drawing at the same time to work something out, and handing over a drawing without a file.
Links that were handed out have to keep opening.
Newer apps have to keep working with older apps and older relay servers.
Sessions and their images are kept without end, and anyone who knows where one is stored, the servers included, could overwrite it: meant as it is?
The reason for putting the key after `#`, for storage being the truth, for members taking turns and for hidden tabs waiting.
