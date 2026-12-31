# Working on the drawing together

## Rules

### Changes reach the others while they are being made

The others see shapes appear and move as they are drawn and dragged, without saving or reloading.

### Of two versions of a shape, one wins as a whole

Changes that two people made to the same shape are not merged.
The version that was changed more often wins, and between two that were changed equally often one is picked by the same rule everywhere.
A shape that you are just drawing or resizing is not changed under your hand.

### What others draw meanwhile is no step in your undo history

What others draw while you are in the session with them never becomes a step in your undo history.

### The drawing is saved for the room while you work

Your changes to shapes are saved to the room's storage about every 20 seconds, and once more when you stop the session.
Closing or reloading the tab while changes to shapes are not saved yet, or an image is still being uploaded, makes the browser ask first.

### A failed save is told

A message says that saving the shapes failed, and says so if the drawing is too big.
The message does not come again for the same reason until the session is stopped, but on larger screens a warning sign shows while saving fails.

### A lost connection comes back by itself

Once connected again, you get the shapes the room saved meanwhile, and the shapes you changed offline are kept and saved, by the rule for two versions of a shape.

### A newer version of the app asks you to reload

When somebody in the room sends changes in a format that your app doesn't know, a notice asks you to reload the page.
