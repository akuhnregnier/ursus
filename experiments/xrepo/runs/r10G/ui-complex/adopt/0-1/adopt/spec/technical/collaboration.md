# How live collaboration is built

## Decisions

### Saved storage is what a session's drawing is rebuilt from

The relay only passes messages on, so a member who was away reads the saved drawing again, and once more after the others' next save is due.
Reason: members only send what changes from now on, and may have missed changes themselves.

### Members take turns sending the drawing to a newcomer

Where the relay says who joined, the longest present sends at once, each further one waits a little longer and stays silent once somebody has said that they sent it.
Reason: the relay picks nobody, and if all answered, a room that reconnects together would send the square of its size.

### Two message formats live side by side

Members that can read the compact format can be sent only what changed in an element, the others get whole elements.
Reason: it saves traffic without shutting older versions out.

### Reconnects are spread out

Reason: open tabs must not all hit a restarted relay server at once, and nobody is waiting on a hidden tab.

### Saved drawings can't be listed

Reason: whoever could list them could delete other people's drawings.
