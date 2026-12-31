# Keeping a session's drawing

## Rules

### The session's drawing is saved on a server

The drawing is saved when a session starts, about every 20 seconds while it changes, and when you stop.
Somebody can therefore open the link later, also when nobody else is in the session.
Members who save at the same time have their changes merged.

### A failed save is reported

If the drawing can't be saved, a message says so, and says when the drawing seems to be too big.
The same message doesn't pop up again with every later save.

### Leaving too early is warned about

The browser asks before you close or reload the page while the session's drawing has unsaved changes or an image is still uploading.

### A lost connection comes back by itself

After the connection drops, a visible tab first tries again within about 10 seconds, then at least every 30 seconds.
A hidden tab waits up to several minutes.
A tab that is shown again, or a visible one whose network comes back, tries within a few seconds.
Once connected, it catches up with the saved drawing and keeps what you changed meanwhile.
