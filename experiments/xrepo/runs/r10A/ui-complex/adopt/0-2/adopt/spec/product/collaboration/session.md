# Live session

## Goals

- As somebody who is drawing, I want others to work on the same drawing at the same time by sending them a link, so that we can think it through together without setting anything up.

## Rules

### Anyone can start a session from their current drawing

Starting a session makes a new room and a link to it, shown also as a QR code, and puts the link into the address bar.
The drawing on the canvas becomes the drawing of the room.
What was deleted before the session started is not sent.

### There is no live collaboration inside another site's frame

Without a network connection it isn't offered either, except to somebody who is already in a session.

### Opening a room link joins the room

Nothing is asked, also if the person has a drawing of their own in this browser.
The canvas shows the room's drawing instead, and their own drawing stays stored untouched.
The room's drawing comes from somebody in the room, or from the server if nobody is there or nobody sends it.

### Everyone in a room has the same rights

Everyone can change and delete everything, and pass the link on.
There is no owner, nobody can be removed, and a link can't be withdrawn.

### Elements and images are shared, the rest stays each person's own

The canvas background, the theme, the view and other settings are not shared.

### A session doesn't change the drawing stored in the browser

While a session runs, the drawing is not saved as the person's own drawing in this browser.
Closing the tab or reloading therefore leaves the earlier drawing as it was, and reloading the room link joins again.

### Stopping a session keeps the room's drawing, after asking

The person is warned that their earlier drawing in this browser will be overwritten.
If they agree, they leave the room, the address loses the room link, and the room's drawing becomes their own.
If they decline, they stay in the session.
The others carry on and are not affected.

### Opening another address in the same tab leaves the session

If the new address is neither a room link nor one that adds to the library, the person leaves without being asked, and the room's drawing does not replace their own.
