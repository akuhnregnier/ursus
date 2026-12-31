The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/collaboration/saving.md, Rules, "A lost connection comes back by itself"] A tab that is shown again, or a visible one whose network comes back, tries within a few seconds.
2. [product/collaboration/saving.md, Rules, "Leaving too early is warned about"] The browser asks before you close or reload the page while the session's drawing has unsaved changes or an image is still uploading.
3. [product/collaboration/sessions.md, Rules, "A session takes the drawing you have"] What you deleted before starting isn't sent along.
4. [product/share-links/links.md, Rules, "A link is a copy of the moment"] Later changes on either side don't reach the other.
5. [product/collaboration/sessions.md, Rules, "Everybody has a name"] A member without a name gets a random one when starting or joining.
6. [product/collaboration/working-together.md, Rules, "Two changes to one element"] If both were changed equally often, every member picks the same one.
7. [product/share-links/links.md, Rules, "A link is a copy of the moment"] The link holds your shapes, text and background color as they were when the link was made.
8. [product/general.md, Rules, "Servers get drawings only encrypted"] The drawing and its images are encrypted in the browser before a live session or a shared link sends them to a server.
9. [product/collaboration/saving.md, Rules, "A lost connection comes back by itself"] Once connected, it catches up with the saved drawing and keeps what you changed meanwhile.
10. [product/collaboration/working-together.md, Rules, "Two changes to one element"] An element you are just drawing or resizing isn't overwritten.
11. [product/collaboration/sessions.md, Rules, "A session takes the drawing you have"] Starting a session puts your current shapes and text into it and gives you a link and a QR code to invite others.
12. [product/general.md, Rules, "A link is all it takes"] The app has no roles, no password and no way to remove somebody or to withdraw a link.
13. [product/collaboration/saving.md, Rules, "A failed save is reported"] If the drawing can't be saved, a message says so, and says when the drawing seems to be too big.
14. [product/collaboration/working-together.md, Rules, "You can follow somebody"] It ends when you stop it, when they leave, or when you pan, zoom or press on your own canvas with anything but the laser pointer.
15. [product/collaboration/saving.md, Rules, "A lost connection comes back by itself"] After the connection drops, a visible tab first tries again within about 10 seconds, then at least every 30 seconds.
16. [product/collaboration/working-together.md, Rules, "A newer version asks you to reload"] When another member's app sends something yours can't read because it is newer, you are asked once to reload.
17. [product/share-links/links.md, Rules, "No link for an empty or oversized drawing"] A drawing that the server finds too big gets none either, and a message says why.
18. [product/collaboration/working-together.md, Rules, "Deletions are passed on for a day"] A deleted element stays in what is sent and saved for one day, so that others learn of the deletion.
19. [product/collaboration/working-together.md, Rules, "You can follow somebody"] While two members follow each other, neither view moves the other.
20. [product/collaboration/sessions.md, Rules, "Opening a shared link leaves the session"] Opening a shared link in the tab of a session leaves that session without asking.
21. [product/share-links/links.md, Rules, "No link for an empty or oversized drawing"] An empty canvas gets no link.
22. [product/collaboration/working-together.md, Rules, "You see who is there and what they do"] Members are listed by name.
23. [product/general.md, Rules, "A link is all it takes"] No account or sign-in is needed to start or join a live session, or to make or open a shared link.
24. [product/collaboration/sessions.md, Rules, "Stopping a session keeps its drawing, after asking"] If you decline, you stay in the session.
25. [product/collaboration/sessions.md, Rules, "Where sessions are offered"] While the device is offline and you are in no session, the ways to start one are hidden.
26. [product/collaboration/sessions.md, Rules, "Stopping a session keeps its drawing, after asking"] Stopping asks first, because the session's drawing then replaces the one stored in your browser.
27. [product/collaboration/working-together.md, Rules, "You see who is there and what they do"] The pointer of a member who stops moving it for a minute, or whose tab is hidden, is shown faded.
28. [product/collaboration/sessions.md, Rules, "Your own drawing is left alone during a session"] If you close the tab, that earlier drawing is there when you next open the app without a session link.
29. [product/collaboration/sessions.md, Rules, "Your own drawing is left alone during a session"] While you are in a session, this tab doesn't overwrite the drawing stored in your browser.
30. [product/collaboration/sessions.md, Rules, "A broken key is refused"] A session link whose key has the wrong length shows a message and joins nothing.
31. [product/share-links/links.md, Rules, "A link is a copy of the moment"] A background that is switched off for export is replaced by the default one.
32. [product/collaboration/working-together.md, Rules, "You see who is there and what they do"] You see the others' pointers, names and selections.
33. [product/general.md, Rules, "Servers get drawings only encrypted"] The key is in the link, after the `#`, which a browser doesn't send along when it opens an address.
34. [product/collaboration/saving.md, Rules, "A lost connection comes back by itself"] A hidden tab waits up to several minutes.
35. [product/collaboration/saving.md, Rules, "The session's drawing is saved on a server"] Somebody can therefore open the link later, also when nobody else is in the session.
36. [product/collaboration/sessions.md, Rules, "Everybody has a name"] You can change your name during the session, and the browser remembers it.
37. [product/collaboration/sessions.md, Rules, "Joining shows the session's drawing"] If no other member sends the drawing within a few seconds, the saved one is loaded.
38. [product/share-links/links.md, Rules, "A link can point to a drawing elsewhere"] A link can name a web address of a drawing file, and the app loads the drawing from there.
39. [product/collaboration/working-together.md, Rules, "Two changes to one element"] The copy of an element that was changed more often wins.
40. [product/collaboration/saving.md, Rules, "A failed save is reported"] The same message doesn't pop up again with every later save.
41. [technical/collaboration.md, Decisions, "Members take turns sending the drawing to a newcomer"] Where the relay says who joined, the longest present sends at once, each further one waits a little longer and stays silent once somebody has said that they sent it.
42. [technical/collaboration.md, Decisions, "Saved drawings can't be listed"] Reason: whoever could list them could delete other people's drawings.
43. [technical/collaboration.md, Decisions, "Members take turns sending the drawing to a newcomer"] Reason: the relay picks nobody, and if all answered, a room that reconnects together would send the square of its size.
44. [technical/general.md, Decisions, "The key stands after the `#` of a link"] Reason: that part is not sent to the server.
45. [technical/collaboration.md, Decisions, "Reconnects are spread out"] Reason: open tabs must not all hit a restarted relay server at once, and nobody is waiting on a hidden tab.
46. [technical/collaboration.md, Decisions, "Two message formats live side by side"] Reason: it saves traffic without shutting older versions out.
47. [technical/collaboration.md, Decisions, "Two message formats live side by side"] Members that can read the compact format can be sent only what changed in an element, the others get whole elements.
48. [technical/general.md, Constraints, "The app runs in the browser against separate services"] Live sessions need a relay server and a database for their drawings, shared links a storage service for drawings, and both a file storage.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
