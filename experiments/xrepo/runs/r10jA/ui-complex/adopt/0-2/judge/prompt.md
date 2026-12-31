The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/collaboration/saving.md, Rules, "Storing never just replaces what another person stored"] In the app, somebody whose link has the wrong key can't overwrite the stored drawing.
2. [product/collaboration/session.md, Rules, "Anyone can start a session from their current drawing"] The drawing on the canvas becomes the drawing of the room.
3. [product/collaboration/session.md, Rules, "Anyone can start a session from their current drawing"] Starting a session makes a new room and a link to it, shown also as a QR code, and puts the link into the address bar.
4. [product/share-links/links.md, Rules, "A link is a copy of the drawing at that moment"] The app calls it read-only, which means that the original can't be changed through it.
5. [product/general.md, Rules, "What was shared stays stored"] The app offers no way to delete a shared link or the stored drawing of a session, and sets no date on which they expire.
6. [product/share-links/links.md, Rules, "A link can point to a drawing file elsewhere"] Such a link loads the file from the given address, and asks before it replaces a drawing.
7. [product/share-links/links.md, Rules, "A link holds the whole drawing and its images"] Of the settings it holds the grid and locked groups of elements.
8. [product/collaboration/changes.md, Rules, "Of two changes to the same element one wins everywhere"] The element changed more often wins, and at a tie one of the two is picked, the same for everyone.
9. [product/collaboration/changes.md, Rules, "Different versions of the app can share a room"] People on an older version can take part.
10. [product/collaboration/session.md, Rules, "A session doesn't change the drawing stored in the browser"] While a session runs, the drawing is not saved as the person's own drawing in this browser.
11. [product/collaboration/session.md, Rules, "Opening a room link joins the room"] The room's drawing comes from somebody in the room, or from the server if nobody is there or nobody sends it.
12. [product/collaboration/changes.md, Rules, "Of two changes to the same element one wins everywhere"] An element that a person is resizing or drawing right now is not replaced under their hand.
13. [product/general.md, Rules, "What is shared can only be read with its link"] Anyone who has the whole link can read it.
14. [product/share-links/links.md, Rules, "A link can point to a drawing file elsewhere"] If the file can't be loaded or read, the person is told.
15. [product/collaboration/session.md, Rules, "Opening a room link joins the room"] The canvas shows the room's drawing instead, and their own drawing stays stored untouched.
16. [product/general.md, Rules, "What was shared stays stored"] Ending a session doesn't delete anything.
17. [product/collaboration/changes.md, Rules, "Different versions of the app can share a room"] Somebody who receives messages that their version can't read is asked once to reload.
18. [product/collaboration/session.md, Rules, "Stopping a session keeps the room's drawing, after asking"] If they agree, they leave the room, the address loses the room link, and the room's drawing becomes their own.
19. [product/collaboration/session.md, Rules, "Opening another address in the same tab leaves the session"] If the new address is neither a room link nor one that adds to the library, the person leaves without being asked, and the room's drawing does not replace their own.
20. [product/collaboration/saving.md, Rules, "A failed save is told"] A message says that the drawing couldn't be saved, or that it seems too big, and advises to save it to a file.
21. [product/share-links/links.md, Rules, "A link holds the whole drawing and its images"] It holds everything on the canvas, not only what is selected, and nothing that was deleted.
22. [product/share-links/links.md, Rules, "Opening a link asks before it replaces a drawing"] An opened link becomes the person's own drawing, and the link is removed from the address bar.
23. [product/collaboration/saving.md, Rules, "The room's drawing is stored on the server"] Changes are stored within about 20 seconds, and also when somebody stops the session.
24. [product/collaboration/presence.md, Rules, "Everyone has a name"] They can change it during the session, and it is remembered in this browser.
25. [product/collaboration/saving.md, Rules, "The room's drawing is stored on the server"] It can be opened again with the link after everyone has left.
26. [product/collaboration/session.md, Rules, "There is no live collaboration inside another site's frame"] Without a network connection it isn't offered either, except to somebody who is already in a session.
27. [product/collaboration/presence.md, Rules, "Everyone sees where the others are and what they select"] Each person's pointer is shown with their name, and so is what they have selected.
28. [product/share-links/links.md, Rules, "A link is a copy of the drawing at that moment"] Later changes are not in it, and what the recipient changes doesn't come back.
29. [product/collaboration/presence.md, Rules, "Somebody who is not looking is shown faded"] That is after a minute without moving the pointer, or while their tab is hidden.
30. [product/collaboration/saving.md, Rules, "A failed save is told"] The message comes once for each kind of failure in a session.
31. [product/collaboration/session.md, Rules, "Everyone in a room has the same rights"] Everyone can change and delete everything, and pass the link on.
32. [product/collaboration/saving.md, Rules, "Leaving with unsaved work asks first"] If the latest changes are not stored yet, or an image is still uploading, the browser asks before the tab is closed or reloaded, and the app tries to store them.
33. [product/collaboration/changes.md, Rules, "A lost connection is picked up again"] A hidden tab waits longer, up to 5 minutes, and tries at once when it is shown.
34. [product/collaboration/presence.md, Rules, "Everyone sees where the others are and what they select"] A pointer outside one's view is shown faded at the edge, without the name.
35. [product/general.md, Rules, "What is shared can only be read with its link"] The key is part of the link and is never sent to a server, so the servers can't read what is shared.
36. [product/share-links/links.md, Rules, "A failure to make a link is told"] A drawing that the server refuses as too big gets its own message.
37. [product/collaboration/changes.md, Rules, "Changes appear for the others as they are made"] This includes drawing and moving that is still going on.
38. [product/collaboration/changes.md, Rules, "A lost connection is picked up again"] The app reconnects by itself and fetches what it missed, keeping what was changed meanwhile.
39. [product/collaboration/presence.md, Rules, "A person can follow another one's view"] Following ends by picking them again, closing the frame, moving or zooming one's own view, using the canvas other than with the laser pointer, or when they leave.
40. [product/collaboration/changes.md, Rules, "A lost connection is picked up again"] A visible tab tries again within seconds, at most 30 seconds apart.
41. [technical/collaboration.md, Decisions, "Reconnects are spread out, and hidden tabs go last"] Reason: a restarted server must not have all open tabs come back at once.
42. [technical/collaboration.md, Decisions, "The stored drawing is what counts after a gap"] A client that reconnects reads the storage, and reads it once more after the others' next saves are due.
43. [technical/general.md, Constraints, "Links and stored drawings from earlier versions keep opening"] Room links and shareable links keep their form, and data stored in earlier formats stays readable.
44. [technical/collaboration.md, Decisions, "A second message format runs beside the first"] It is used only where the server relays it, and members that can't read it get the first one.
45. [technical/collaboration.md, Decisions, "The stored drawing is what counts after a gap"] Reason: the others only pass on changes as they make them, and may have missed some themselves.
46. [technical/collaboration.md, Decisions, "Members take turns to send the scene to a newcomer"] The member longest in the room sends it at once, and each next one only if it hears of nobody who did.
47. [technical/general.md, Constraints, "Nobody can list what is stored"] The storage lets a client fetch and write what it can name, and never list it: the names are what protects others' drawings.
48. [technical/collaboration.md, Decisions, "Members take turns to send the scene to a newcomer"] Reason: if everyone answers, a room that comes back together sends as often as the square of its size, and the server doesn't pick a member.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
