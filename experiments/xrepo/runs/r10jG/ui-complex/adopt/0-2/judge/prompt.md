The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/share-links/snapshots.md, Rules, "A share link leaves your settings with you"] Your theme, your zoom and the name of the drawing stay with you.
2. [product/share-links/snapshots.md, Rules, "A link can also name a drawing file on the web"] If that file can't be read as a drawing, a message says so.
3. [product/share-links/snapshots.md, Rules, "A share link does not change after it is made"] A drawing that the server finds too big gets no link, and a message says why.
4. [product/live-collaboration/people.md, Rules, "You can follow somebody's view"] Following ends when you move or zoom the view yourself, press on the canvas with a tool other than the laser pointer, or end it, and when the other person leaves.
5. [product/live-collaboration/changes.md, Rules, "The drawing is saved for the room while you work"] Closing or reloading the tab while changes to shapes are not saved yet, or an image is still being uploaded, makes the browser ask first.
6. [product/general.md, Rules, "The servers can't read what you share"] So are the pointers and selections that a live session shows.
7. [product/live-collaboration/changes.md, Rules, "A failed save is told"] The message does not come again for the same reason until the session is stopped, but on larger screens a warning sign shows while saving fails.
8. [product/share-links/snapshots.md, Rules, "A share link does not change after it is made"] An empty canvas gives no link.
9. [product/share-links/snapshots.md, Rules, "Share links are offered also where live collaboration is not"] The export dialog makes them, also inside another website.
10. [product/general.md, Rules, "Nobody needs an account, the link is the permission"] There are no passwords or roles.
11. [product/share-links/snapshots.md, Rules, "Opening a link asks before it replaces your drawing"] The loaded drawing is then your own to change.
12. [product/share-links/snapshots.md, Rules, "Opening a link asks before it replaces your drawing"] If you already have a drawing, the app asks before a drawing loaded from a link takes its place.
13. [product/live-collaboration/people.md, Rules, "You can follow somebody's view"] While two people follow each other, neither view follows the other.
14. [product/live-collaboration/sessions.md, Rules, "A room link opens the room's drawing, not mixed with yours"] Opening an intact room link while you are in no session joins that room without asking.
15. [product/live-collaboration/sessions.md, Rules, "Your own drawing is kept while you are in a session"] Closing the tab and opening the app without the link brings that drawing back.
16. [product/live-collaboration/sessions.md, Rules, "Stopping a session asks before the room's drawing replaces yours"] If you don't, you stay in the session.
17. [product/live-collaboration/changes.md, Rules, "Changes reach the others while they are being made"] The others see shapes appear and move as they are drawn and dragged, without saving or reloading.
18. [product/live-collaboration/sessions.md, Rules, "Going from a session to another drawing in the same tab leaves the session without asking"] Your own kept drawing is not replaced by the room's.
19. [product/live-collaboration/sessions.md, Rules, "The room's drawing stays after everyone has left"] The app offers no way to delete it.
20. [product/general.md, Rules, "The servers can't read what you share"] Drawings and images that you share by link or in a session are encrypted in the browser before they leave it.
21. [product/live-collaboration/people.md, Rules, "The others see who you are and where you are"] You show up for them once you have moved your pointer in the app or switched to another tab, not as soon as you join.
22. [product/live-collaboration/sessions.md, Rules, "Starting a session makes a room from what is on the canvas"] The shapes on the canvas become the drawing of a new room, and the address becomes the link that invites others.
23. [product/share-links/snapshots.md, Rules, "A share link leaves your settings with you"] The copy has the shapes that are not deleted, the grid settings and the background colour.
24. [product/general.md, Rules, "The servers can't read what you share"] The key is the part of the link after the `#`, and the app doesn't send it to the servers that pass on or store the drawing.
25. [product/share-links/snapshots.md, Rules, "A share link leaves your settings with you"] The background is white instead if you chose to export without background.
26. [product/share-links/snapshots.md, Rules, "Opening a link asks before it replaces your drawing"] If you say no, the shapes of your drawing stay and the link is removed from the address.
27. [product/live-collaboration/sessions.md, Rules, "Live collaboration is not offered inside other websites or offline"] An app that is embedded in a frame of another page has no live collaboration.
28. [product/live-collaboration/sessions.md, Rules, "Starting a session makes a room from what is on the canvas"] What was deleted before the start is not sent along.
29. [product/share-links/snapshots.md, Rules, "A link can also name a drawing file on the web"] An address of the app can point to a drawing file elsewhere, which the app then opens.
30. [product/share-links/snapshots.md, Rules, "A share link does not change after it is made"] Later changes don't reach it, and nothing that its readers do changes your drawing.
31. [product/live-collaboration/changes.md, Rules, "A lost connection comes back by itself"] Once connected again, you get the shapes the room saved meanwhile, and the shapes you changed offline are kept and saved, by the rule for two versions of a shape.
32. [product/live-collaboration/sessions.md, Rules, "Going from a session to another drawing in the same tab leaves the session without asking"] This happens when the address changes to that of another drawing that is no live session, such as a share link.
33. [product/live-collaboration/changes.md, Rules, "Of two versions of a shape, one wins as a whole"] The version that was changed more often wins, and between two that were changed equally often one is picked by the same rule everywhere.
34. [product/live-collaboration/sessions.md, Rules, "The room's drawing stays after everyone has left"] It stays stored, and the link opens it again later.
35. [product/live-collaboration/people.md, Rules, "The others see who you are and where you are"] The others see your name, your pointer and what you have selected.
36. [product/general.md, Rules, "Nobody needs an account, the link is the permission"] Whoever has a link can open what it leads to.
37. [product/live-collaboration/sessions.md, Rules, "Stopping a session asks before the room's drawing replaces yours"] Stopping asks for confirmation, because the room's drawing then takes the place of your own kept drawing.
38. [product/live-collaboration/people.md, Rules, "Nobody has to choose a name"] You can change it in the session dialog, and the browser remembers it.
39. [product/live-collaboration/people.md, Rules, "You can follow somebody's view"] Your view then shows what theirs shows.
40. [product/live-collaboration/sessions.md, Rules, "Stopping a session asks before the room's drawing replaces yours"] If you confirm, you keep the room's drawing on your own and the others carry on without you.
41. [technical/general.md, Constraints, "Older clients and older servers keep working"] A session can have members on older versions of the app, and the collaboration server may know only the first message format.
42. [technical/general.md, Constraints, "Older clients and older servers keep working"] Newer clients still send what those understand.
43. [technical/collaboration.md, Decisions, "A second message format sends what changed in a shape"] It is used with the members and the server that can read it, and sends one message for a pointer and the change it made.
44. [technical/share-links.md, Decisions, "The key and the id stand after the `#` of the link"] Reason: browsers don't send that part to a server.
45. [technical/collaboration.md, Decisions, "Reconnect attempts are spread out, and hidden tabs wait longer"] Reason: all open tabs should not come back to a restarted server at once.
46. [technical/collaboration.md, Decisions, "The members take turns to send the scene to someone who joins"] The member who is longest in the room sends it, and the next ones only if they don't hear that somebody did.
47. [technical/collaboration.md, Decisions, "The members take turns to send the scene to someone who joins"] Reason: if every member answered, a room that comes back together would answer as often as the square of its size, and the server picks no member.
48. [technical/collaboration.md, Decisions, "Stored room drawing is what a client relies on, messages only carry changes"] So each room's drawing is also stored, every save merges with what is stored instead of overwriting it, and a client that reconnects reads the storage again.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
