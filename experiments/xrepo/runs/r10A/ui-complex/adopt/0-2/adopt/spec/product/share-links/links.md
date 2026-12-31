# Shareable links

## Goals

- As somebody with a finished state of a drawing, I want to hand it to others as a link, so that they can see it and build on their own copy without changing mine.

## Rules

### A link is a copy of the drawing at that moment

Later changes are not in it, and what the recipient changes doesn't come back.
The app calls it read-only, which means that the original can't be changed through it.

### A link holds the whole drawing and its images

It holds everything on the canvas, not only what is selected, and nothing that was deleted.
Of the settings it holds the grid and locked groups of elements.
The canvas background is included if the drawing is set to be exported with its background, and is the default one otherwise.

### An empty canvas can't be shared

The person is told so.

### A failure to make a link is told

A drawing that the server refuses as too big gets its own message.

### Opening a link asks before it replaces a drawing

If there is a drawing in this browser, the person is asked first, and declining keeps it.
An opened link becomes the person's own drawing, and the link is removed from the address bar.
Their own settings stay, except those the link holds.

### A link can point to a drawing file elsewhere

Such a link loads the file from the given address, and asks before it replaces a drawing.
If the file can't be loaded or read, the person is told.
