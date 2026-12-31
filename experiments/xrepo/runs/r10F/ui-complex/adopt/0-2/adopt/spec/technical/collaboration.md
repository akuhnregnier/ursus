# Live collaboration

## Decisions

### Stored room drawing is what a client relies on, messages only carry changes

The server that passes messages on keeps nothing of the drawing, and messages can get lost.
So each room's drawing is also stored, every save merges with what is stored instead of overwriting it, and a client that reconnects reads the storage again.

### The members take turns to send the scene to someone who joins

The member who is longest in the room sends it, and the next ones only if they don't hear that somebody did.
Reason: if every member answered, a room that comes back together would answer as often as the square of its size, and the server picks no member.

### Reconnect attempts are spread out, and hidden tabs wait longer

Reason: all open tabs should not come back to a restarted server at once.

### A second message format sends what changed in a shape

It is used with the members and the server that can read it, and sends one message for a pointer and the change it made.
Reason: less to send, and a cursor and what it drags arrive together.
