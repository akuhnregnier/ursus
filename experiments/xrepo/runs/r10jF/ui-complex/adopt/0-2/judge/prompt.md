The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/share-links/snapshots.md, Rules, "A share link does not change after it is made"] An empty canvas gives no link.
2. [product/live-collaboration/people.md, Rules, "Nobody has to choose a name"] You can change it in the session dialog, and the browser remembers it.
3. [product/general.md, Rules, "The servers can't read what is drawn"] The key is the part of the link after the `#`, and the app doesn't send it to the servers that pass on or store the drawing.
4. [product/share-links/snapshots.md, Rules, "A share link leaves your settings with you"] Your theme, your zoom and the name of the drawing stay with you.
5. [product/live-collaboration/sessions.md, Rules, "Your own drawing is kept while you are in a session"] Closing the tab and opening the app without the link brings that drawing back.
6. [product/share-links/snapshots.md, Rules, "A link can also name a drawing file on the web"] An address of the app can point to a drawing file elsewhere, which the app then opens.
7. [product/share-links/snapshots.md, Rules, "A share link leaves your settings with you"] The copy has the shapes that are not deleted, the grid settings and the background colour.
8. [product/live-collaboration/sessions.md, Rules, "The room's drawing stays after everyone has left"] It stays stored, and the link opens it again later.
9. [product/live-collaboration/people.md, Rules, "Nobody has to choose a name"] Without one you get a random name.
10. [product/share-links/snapshots.md, Rules, "A link can also name a drawing file on the web"] If that file can't be read as a drawing, a message says so.
11. [product/live-collaboration/sessions.md, Rules, "The room's drawing stays after everyone has left"] The app offers no way to delete it.
12. [product/live-collaboration/sessions.md, Rules, "A room link opens the room's drawing, not mixed with yours"] Opening an intact room link while you are in no session joins that room without asking.
13. [product/live-collaboration/sessions.md, Rules, "Stopping a session asks before the room's drawing replaces yours"] If you don't, you stay in the session.
14. [product/live-collaboration/sessions.md, Rules, "Going from a session to another drawing in the same tab leaves the session without asking"] Your own kept drawing is not replaced by the room's.
15. [product/general.md, Rules, "The servers can't read what is drawn"] Drawings and images are encrypted in the browser before they leave it.
16. [product/live-collaboration/people.md, Rules, "You can follow somebody's view"] Following ends when you move or zoom the view yourself, end it, or the other person leaves.
17. [product/live-collaboration/sessions.md, Rules, "Live collaboration is not offered inside other websites or offline"] An app that is embedded in a frame of another page has no live collaboration.
18. [product/live-collaboration/changes.md, Rules, "A lost connection comes back by itself"] Once connected again, you get the shapes the room saved meanwhile, and the shapes you changed offline is kept and saved, by the rule for two versions of a shape.
19. [product/share-links/snapshots.md, Rules, "A share link does not change after it is made"] A drawing that the server finds too big gets no link, and a message says why.
20. [product/live-collaboration/people.md, Rules, "Everybody sees who is there and where they are"] They also see when your pointer has rested for a minute or have the tab in the background.
21. [product/live-collaboration/changes.md, Rules, "A newer version of the app asks you to reload"] When somebody in the room sends changes in a format that your app doesn't know, a notice asks you to reload the page.
22. [product/share-links/snapshots.md, Rules, "A share link does not change after it is made"] Later changes don't reach it, and nothing that its readers do changes your drawing.
23. [product/live-collaboration/sessions.md, Rules, "A room link opens the room's drawing, not mixed with yours"] The canvas then shows the room's shapes, and nothing of your own drawing is added to it.
24. [product/live-collaboration/sessions.md, Rules, "Starting a session makes a room from what is on the canvas"] The link can be copied, passed to the device's share function where the browser has one, or scanned as a QR code.
25. [product/live-collaboration/changes.md, Rules, "A failed save is told"] A message says that saving the shapes failed, and says so if the drawing is too big.
26. [product/share-links/snapshots.md, Rules, "A link can't be taken back"] The app offers no way to delete or expire a share link.
27. [product/live-collaboration/sessions.md, Rules, "Stopping a session asks before the room's drawing replaces yours"] If you confirm, you keep the room's drawing on your own and the others carry on without you.
28. [product/live-collaboration/changes.md, Rules, "Of two versions of a shape, one wins as a whole"] Changes that two people made to the same shape are not merged.
29. [product/live-collaboration/changes.md, Rules, "Undo leaves other people's work alone"] What others draw never becomes a step in your undo history.
30. [product/live-collaboration/changes.md, Rules, "Of two versions of a shape, one wins as a whole"] The version that was changed more often wins, and between two that were changed equally often one is picked by the same rule everywhere.
31. [product/live-collaboration/changes.md, Rules, "A failed save is told"] The message does not come again for the same reason until the session is stopped, but on larger screens a warning sign shows while saving fails.
32. [product/general.md, Rules, "The servers can't read what is drawn"] So are the pointers and selections that a live session shows.
33. [product/live-collaboration/people.md, Rules, "You can follow somebody's view"] Your view then shows what theirs shows.
34. [product/general.md, Rules, "Nobody needs an account, the link is the permission"] Whoever has a link can open what it leads to.
35. [product/live-collaboration/changes.md, Rules, "Changes reach the others while they are being made"] The others see shapes appear and move as they are drawn and dragged, without saving or reloading.
36. [product/live-collaboration/sessions.md, Rules, "Starting a session makes a room from what is on the canvas"] What was deleted before the start is not sent along.
37. [product/live-collaboration/sessions.md, Rules, "Stopping a session asks before the room's drawing replaces yours"] Stopping asks for confirmation, because the room's drawing then takes the place of your own kept drawing.
38. [product/live-collaboration/sessions.md, Rules, "Starting a session makes a room from what is on the canvas"] The shapes on the canvas become the drawing of a new room, and the address becomes the link that invites others.
39. [product/live-collaboration/changes.md, Rules, "The drawing is saved for the room while you work"] Your changes to shapes are saved to the room's storage about every 20 seconds, and once more when you stop the session.
40. [product/live-collaboration/sessions.md, Rules, "Your own drawing is kept while you are in a session"] What happens in a session does not overwrite the drawing that the browser has kept for you.
41. [technical/collaboration.md, Decisions, "A second message format sends what changed in a shape"] It is used with the members and the server that can read it, and sends one message for a pointer and the change it made.
42. [technical/collaboration.md, Decisions, "Stored room drawing is what a client relies on, messages only carry changes"] The server that passes messages on keeps nothing of the drawing, and messages can get lost.
43. [technical/general.md, Constraints, "Links made earlier keep opening"] Share links in the older data formats are still read.
44. [technical/general.md, Constraints, "Older clients and older servers keep working"] A session can have members on older versions of the app, and the collaboration server may know only the first message format.
45. [technical/collaboration.md, Decisions, "The members take turns to send the scene to someone who joins"] Reason: if every member answered, a room that comes back together would answer as often as the square of its size, and the server picks no member.
46. [technical/collaboration.md, Decisions, "Reconnect attempts are spread out, and hidden tabs wait longer"] Reason: all open tabs should not come back to a restarted server at once.
47. [technical/collaboration.md, Decisions, "Stored room drawing is what a client relies on, messages only carry changes"] So each room's drawing is also stored, every save merges with what is stored instead of overwriting it, and a client that reconnects reads the storage again.
48. [technical/general.md, Constraints, "Older clients and older servers keep working"] Newer clients still send what those understand.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
