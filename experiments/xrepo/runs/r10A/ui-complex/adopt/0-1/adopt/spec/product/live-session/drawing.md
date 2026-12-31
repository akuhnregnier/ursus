# Drawing together

## Rules

### Changes appear for the others as they are made

A collaborator's cursor and what it draws or drags move together.
Of the canvas, only the drawn elements and their images are shared: the canvas background, grid, zoom, theme and other settings stay each person's own.

### Simultaneous changes to one element end with one version

When two people change the same element at once, one version of it wins as a whole: the one changed more often, otherwise an arbitrary but fixed choice.
An element that you are drawing or resizing is not overwritten while you do so.

### Undo takes back only your own changes

What others did is not part of your undo history.

### The session's drawing is saved while you draw

Changes are saved to storage at intervals of about 20 seconds, and when you stop the session.
Saving merges with what others saved, it doesn't overwrite it.

### A new member gets the current drawing

It comes from somebody in the session.
If nobody is there, or nothing arrives within 5 seconds, the last saved drawing is loaded.

### A lost connection comes back by itself

The app reconnects and catches up with what was saved meanwhile, and keeps what you changed while away.
A hidden tab may take some minutes to reconnect, and reconnects at once when shown.
While offline, a warning says that there is no connection.

### Failures to save are shown

When the drawing can't be saved, a message says so once, and says if the drawing is too big.
On larger screens a warning sign stays until a save works again.

### Images reach the others once uploaded

An image is uploaded by the person who adds it, and then loaded by the others.
An image that can't be loaded is shown as failed.

### Different versions of the app can share a session

People on an older and a newer version can draw together.
If somebody's newer version sends what yours can't read, you are asked once to reload.
