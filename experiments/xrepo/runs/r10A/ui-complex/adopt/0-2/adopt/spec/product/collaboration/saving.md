# Keeping the drawing of a room

## Rules

### The room's drawing is stored on the server

It can be opened again with the link after everyone has left.
Changes are stored within about 20 seconds, and also when somebody stops the session.

### Storing never just replaces what another person stored

What is stored is merged with what is there, element by element.
In the app, somebody whose link has the wrong key can't overwrite the stored drawing.

### Leaving with unsaved work asks first

If the latest changes are not stored yet, or an image is still uploading, the browser asks before the tab is closed or reloaded, and the app tries to store them.

### A failed save is told

A message says that the drawing couldn't be saved, or that it seems too big, and advises to save it to a file.
The message comes once for each kind of failure in a session.
On wider screens a warning sign also stays until a save succeeds.
