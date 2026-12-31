# Starting, joining and leaving a session

## Goals

- As somebody who is drawing, I want others to draw on the same canvas at the same time, so that we can work something out together.

## Rules

### A session is started from the drawing at hand

What is on the canvas goes into the session, with its images.
What was deleted before the start is not shared.
The address of the page becomes the link of the session.

### Everyone with the link can draw

There are no roles, no read-only guests, and nobody can remove another person or close the session for others.
The app sets no limit on the number of people.

### The link can be passed on in several ways

While in a session, the share window shows the link, a button that copies it, and a QR code.
Where the browser can share, there is a button for that too.

### Joining shows the session's drawing

Opening a session link replaces what is on the canvas with the session's drawing, without asking.
The drawing kept in this browser is not merged into the session.

### Your own drawing is kept aside during a session

While you are in a session, the drawing kept in this browser stays as it was before you joined or started it.
Closing the tab therefore brings that drawing back the next time the app is opened without a session link.
Reloading a tab that is in a session joins the session again.

### Stopping a session keeps the session's drawing

Stop session asks first, because the session's drawing replaces the one kept in this browser.
If you decline, you stay in the session.
It disconnects only you: the others go on, and the link keeps working.

### Opening a shareable link or the plain address leaves the session

Doing so in the same tab leaves the session without asking to stop it.

### A session's drawing outlives the session

The drawing and its images stay stored after everyone has left, and the link opens them again.
The app never deletes them.

### Closing is warned about while something isn't saved

The browser asks before the page is left while changes or image uploads of the session are not yet saved.

### Live sessions need a connection and a page of their own

The app embedded in another page offers no live session.
While the device is offline, the app offers neither to start a session nor its share window.
