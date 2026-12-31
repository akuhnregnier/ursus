# Live session, technical

## Constraints

### The app works with collaboration servers that only relay the first message format

## Decisions

### The stored drawing is what counts after a gap

A client that reconnects reads the storage, and reads it once more after the others' next saves are due.
Reason: the others only pass on changes as they make them, and may have missed some themselves.

### Members take turns to send the scene to a newcomer

The member longest in the room sends it at once, and each next one only if it hears of nobody who did.
Reason: if everyone answers, a room that comes back together sends as often as the square of its size, and the server doesn't pick a member.

### Reconnects are spread out, and hidden tabs go last

Reason: a restarted server must not have all open tabs come back at once.

### A second message format runs beside the first

It bundles a pointer with the change it made, and sends what changed in an element instead of the whole element.
It is used only where the server relays it, and members that can't read it get the first one.
Reason: fewer and smaller messages, with cursor and shape arriving together.

### Deletions are passed on and stored for a day

A deleted element stays in what is sent and stored for 24 hours, so that others learn of the deletion, and is dropped after that.
