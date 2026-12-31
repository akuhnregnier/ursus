# Shareable links

## Goals

- As somebody who has made a drawing, I want to hand it to others as a link, so that they get it without receiving a file.

## Rules

### A link is a copy of the drawing at that moment

Later changes don't change what the link opens, and changes by whoever opens it reach nobody else.
The window after making it shows the link with a button that copies it.

### A link carries the drawing and its images

It also carries the grid settings, and the canvas background if the background is set to be exported.
Theme, zoom and other settings are not part of it.

### An empty canvas can't be shared

Trying to make a link from it shows a message.

### A drawing that is too big gets no link

A message says that the scene is too big.

### Opening a link asks before it replaces a drawing

If this browser holds a drawing, you are asked whether to replace it, and offered to save it first.
If you decline, your drawing stays and the link is ignored.
If the canvas is empty, the linked drawing opens at once.

### An opened link becomes your own drawing

The address changes to the plain address of the app, and from then on the drawing is yours like any other.
