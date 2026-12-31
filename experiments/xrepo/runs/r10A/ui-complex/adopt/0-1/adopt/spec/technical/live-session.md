# Live sessions, technically

## Constraints

### Older apps and older relay servers keep working

A newer app has to share a session with older apps, and through a relay server that only passes on the first message format.

## Decisions

### Storage is the truth about a session's drawing

The relay server only passes on changes as they happen, and they can get lost.
Reason: whoever missed some catches up from storage, which is read again after a reconnect.

### Members take turns sending the drawing to a new member

The one longest in the session sends it first, and the next only if it hears of nobody doing so.
Reason: the server picks no member, and if all answered, a session that reconnects together would send as often as the square of its size.

### Hidden tabs reconnect later than visible ones, at random times

Reason: open tabs must not all return to a restarted server at once.
