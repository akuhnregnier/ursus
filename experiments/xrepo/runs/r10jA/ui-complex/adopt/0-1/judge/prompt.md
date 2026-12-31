The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/live-session/drawing.md, Rules, "A lost connection comes back by itself"] A hidden tab may take some minutes to reconnect, and reconnects at once when shown.
2. [product/live-session/drawing.md, Rules, "A lost connection comes back by itself"] The app reconnects and catches up with what was saved meanwhile, and keeps what you changed while away.
3. [product/live-session/drawing.md, Rules, "Changes appear for the others as they are made"] A collaborator's cursor and what it draws or drags move together.
4. [product/live-session/drawing.md, Rules, "Undo takes back only your own changes"] What others did is not part of your undo history.
5. [product/live-session/session.md, Rules, "Live sessions need a connection and a page of their own"] While the device is offline, the app offers neither to start a session nor its share window.
6. [product/live-session/drawing.md, Rules, "Failures to save are shown"] On larger screens a warning sign stays until a save works again.
7. [product/live-session/people.md, Rules, "You can follow another person's view"] Of two people who follow each other, neither view is moved.
8. [product/general.md, Rules, "Only holders of the link can read what is shared"] Whoever has the whole link can read it, so passing on the link is passing on access.
9. [product/shareable-link/link.md, Rules, "A link carries the drawing and its images"] Theme, zoom and other settings are not part of it.
10. [product/live-session/session.md, Rules, "Everyone with the link can draw"] There are no roles, no read-only guests, and nobody can remove another person or close the session for others.
11. [product/shareable-link/link.md, Rules, "A link is a copy of the drawing at that moment"] Later changes don't change what the link opens, and changes by whoever opens it reach nobody else.
12. [product/live-session/session.md, Rules, "Stopping a session keeps the session's drawing"] It disconnects only you: the others go on, and the link keeps working.
13. [product/live-session/people.md, Rules, "Everyone has a name"] Somebody who starts or joins a session without a name gets a random one.
14. [product/live-session/drawing.md, Rules, "The session's drawing is saved while you draw"] Changes are saved to storage at intervals of about 20 seconds, and when you stop the session.
15. [product/general.md, Rules, "Stored drawings can't be listed"] Nobody can ask the storage of sessions and images for a list of what it holds.
16. [product/shareable-link/link.md, Rules, "An empty canvas can't be shared"] Trying to make a link from it shows a message.
17. [product/general.md, Rules, "Only holders of the link can read what is shared"] The drawing and its images are encrypted in the browser before they are sent or stored.
18. [product/live-session/session.md, Rules, "Stopping a session keeps the session's drawing"] If you decline, you stay in the session.
19. [product/live-session/people.md, Rules, "Idle and away are shown"] They are told when you hide your tab, and see you as away.
20. [product/live-session/session.md, Rules, "A session's drawing outlives the session"] The app never deletes them.
21. [product/live-session/drawing.md, Rules, "A new member gets the current drawing"] If nobody is there, or nothing arrives within 5 seconds, the last saved drawing is loaded.
22. [product/live-session/people.md, Rules, "Everyone has a name"] The name can be changed in the share window and is remembered in this browser.
23. [product/live-session/drawing.md, Rules, "A lost connection comes back by itself"] While offline, a warning says that there is no connection.
24. [product/live-session/session.md, Rules, "Stopping a session keeps the session's drawing"] Stop session asks first, because the session's drawing replaces the one kept in this browser.
25. [product/live-session/session.md, Rules, "Your own drawing is kept aside during a session"] Closing the tab therefore brings that drawing back the next time the app is opened without a session link.
26. [product/live-session/session.md, Rules, "Joining shows the session's drawing"] The drawing kept in this browser is not merged into the session.
27. [product/live-session/session.md, Rules, "Everyone with the link can draw"] The app sets no limit on the number of people.
28. [product/live-session/drawing.md, Rules, "Images reach the others once uploaded"] An image that can't be loaded is shown as failed.
29. [product/shareable-link/link.md, Rules, "Opening a link asks before it replaces a drawing"] If the canvas is empty, the linked drawing opens at once.
30. [product/live-session/session.md, Rules, "A session is started from the drawing at hand"] What is on the canvas goes into the session, with its images.
31. [product/shareable-link/link.md, Rules, "A link carries the drawing and its images"] It also carries the grid settings, and the canvas background if the background is set to be exported.
32. [product/live-session/session.md, Rules, "A session is started from the drawing at hand"] The address of the page becomes the link of the session.
33. [product/live-session/session.md, Rules, "A session's drawing outlives the session"] The drawing and its images stay stored after everyone has left, and the link opens them again.
34. [product/shareable-link/link.md, Rules, "Opening a link asks before it replaces a drawing"] If this browser holds a drawing, you are asked whether to replace it, and offered to save it first.
35. [product/shareable-link/link.md, Rules, "A drawing that is too big gets no link"] A message says that the scene is too big.
36. [product/general.md, Rules, "Sharing needs no account"] Nobody signs in to start or join a session, or to make or open a link.
37. [product/shareable-link/link.md, Rules, "Opening a link asks before it replaces a drawing"] If you decline, your drawing stays and the link is ignored.
38. [product/live-session/drawing.md, Rules, "Simultaneous changes to one element end with one version"] When two people change the same element at once, one version of it wins as a whole: the one changed more often, otherwise an arbitrary but fixed choice.
39. [product/live-session/session.md, Rules, "Closing is warned about while something isn't saved"] The browser asks before the page is left while changes or image uploads of the session are not yet saved.
40. [product/live-session/drawing.md, Rules, "Failures to save are shown"] When the drawing can't be saved, a message says so once, and says if the drawing is too big.
41. [technical/general.md, Decisions, "The key stands in the part of the link after `#`"] Reason: browsers don't send that part to a server, so the key doesn't reach the servers that hold the encrypted data.
42. [technical/live-session.md, Decisions, "Members take turns sending the drawing to a new member"] The one longest in the session sends it first, and the next only if it hears of nobody doing so.
43. [technical/live-session.md, Decisions, "Hidden tabs reconnect later than visible ones, at random times"] Reason: open tabs must not all return to a restarted server at once.
44. [technical/live-session.md, Decisions, "Storage is the truth about a session's drawing"] The relay server only passes on changes as they happen, and they can get lost.
45. [technical/live-session.md, Constraints, "Older apps and older relay servers keep working"] A newer app has to share a session with older apps, and through a relay server that only passes on the first message format.
46. [technical/general.md, Constraints, "Links that were handed out keep opening"] Session links and shareable links, also shareable links made in the earlier data format, stay usable with newer versions of the app.
47. [technical/live-session.md, Decisions, "Storage is the truth about a session's drawing"] Reason: whoever missed some catches up from storage, which is read again after a reconnect.
48. [technical/live-session.md, Decisions, "Members take turns sending the drawing to a new member"] Reason: the server picks no member, and if all answered, a session that reconnects together would send as often as the square of its size.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
