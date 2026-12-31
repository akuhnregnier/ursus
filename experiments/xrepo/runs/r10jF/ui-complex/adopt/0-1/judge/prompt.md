The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/share-links/links.md, Rules, "A link is a copy of the moment"] A background that is switched off for export is replaced by the default one.
2. [product/collaboration/working-together.md, Rules, "Images arrive after they are uploaded"] Images travel through a server: the others load one once its upload has succeeded.
3. [product/share-links/links.md, Rules, "Older links still open"] Links made in the earlier storage format still open.
4. [product/collaboration/working-together.md, Rules, "You see who is there and what they do"] A member who stops moving the pointer for a minute is shown as idle, and one whose tab is hidden as away.
5. [product/collaboration/sessions.md, Rules, "Where sessions are offered"] While the device is offline and you are in no session, the ways to start one are hidden.
6. [product/collaboration/working-together.md, Rules, "Two changes to one element"] If both were changed equally often, every member picks the same one.
7. [product/collaboration/working-together.md, Rules, "Two changes to one element"] An element you are just drawing or resizing isn't overwritten.
8. [product/general.md, Rules, "A link is all it takes"] No account or sign-in is needed to start or join a live session, or to make or open a shared link.
9. [product/collaboration/working-together.md, Rules, "You see who is there and what they do"] Members are listed by name.
10. [product/share-links/links.md, Rules, "A link can point to a drawing elsewhere"] A link can name a web address of a drawing file, and the app loads the drawing from there.
11. [product/collaboration/sessions.md, Rules, "Stopping a session keeps its drawing, after asking"] If you agree, you go on alone with the session's drawing.
12. [product/collaboration/saving.md, Rules, "A lost connection comes back by itself"] Once connected, it catches up with the saved drawing and keeps what you changed meanwhile.
13. [product/collaboration/sessions.md, Rules, "Stopping a session keeps its drawing, after asking"] If you decline, you stay in the session.
14. [product/collaboration/sessions.md, Rules, "Everybody has a name"] You can change your name during the session, and the browser remembers it.
15. [product/collaboration/sessions.md, Rules, "A session takes the drawing you have"] Starting a session puts your current shapes and text into it and gives you a link and a QR code to invite others.
16. [product/share-links/links.md, Rules, "A link is a copy of the moment"] Later changes on either side don't reach the other.
17. [product/collaboration/working-together.md, Rules, "You see who is there and what they do"] You see the others' pointers, names and selections.
18. [product/collaboration/working-together.md, Rules, "Deletions are passed on for a day"] A deleted element stays in what is sent and saved for one day, so that others learn of the deletion.
19. [product/collaboration/working-together.md, Rules, "You can follow somebody"] Following a member moves your view to show what they see.
20. [product/collaboration/working-together.md, Rules, "A newer version asks you to reload"] When another member's app sends something yours can't read because it is newer, you are asked once to reload.
21. [product/general.md, Rules, "Servers get drawings only encrypted"] The drawing and its images are encrypted in the browser before a live session or a shared link sends them to a server.
22. [product/collaboration/working-together.md, Rules, "Two changes to one element"] The copy of an element that was changed more often wins.
23. [product/collaboration/sessions.md, Rules, "Joining shows the session's drawing"] If no other member sends the drawing within a few seconds, the saved one is loaded.
24. [product/collaboration/working-together.md, Rules, "You can follow somebody"] It ends when you stop it, when they leave, or when you pan, zoom or press on your own canvas with anything but the laser pointer.
25. [product/share-links/links.md, Rules, "A link is a copy of the moment"] The link holds your shapes, text and background color as they were when the link was made.
26. [product/collaboration/sessions.md, Rules, "Joining shows the session's drawing"] Opening a session link while you are in no session shows the drawing of that session, without asking first.
27. [product/collaboration/saving.md, Rules, "The session's drawing is saved on a server"] Members who save at the same time have their changes merged.
28. [product/collaboration/sessions.md, Rules, "Everybody has a name"] A member without a name gets a random one when starting or joining.
29. [product/collaboration/saving.md, Rules, "A lost connection comes back by itself"] A tab that is shown again or gets its network back tries within a few seconds.
30. [product/share-links/links.md, Rules, "Opening a link asks before it replaces your drawing"] If you decline, yours stays.
31. [product/collaboration/saving.md, Rules, "Leaving too early is warned about"] The browser asks before you close or reload the page while the session's drawing has unsaved changes or an image is still uploading.
32. [product/collaboration/sessions.md, Rules, "Stopping a session keeps its drawing, after asking"] Stopping asks first, because the session's drawing then replaces the one stored in your browser.
33. [product/collaboration/working-together.md, Rules, "Changes appear for everybody as they are made"] What one member draws or changes shows up at the others without any action of theirs.
34. [product/general.md, Rules, "A link is all it takes"] Whoever has the link gets in.
35. [product/general.md, Rules, "Servers get drawings only encrypted"] The key is in the link, after the `#`, which a browser doesn't send along when it opens an address.
36. [product/collaboration/sessions.md, Rules, "Where sessions are offered"] The app doesn't offer live sessions when it is embedded in another page.
37. [product/general.md, Rules, "A link is all it takes"] The app has no roles, no password and no way to remove somebody or to withdraw a link.
38. [product/collaboration/working-together.md, Rules, "You can follow somebody"] While two members follow each other, neither view moves the other.
39. [product/collaboration/sessions.md, Rules, "A session takes the drawing you have"] What you deleted before starting isn't sent along.
40. [product/collaboration/saving.md, Rules, "A failed save is reported"] The same message doesn't pop up again with every later save.
41. [technical/collaboration.md, Decisions, "Reconnects are spread out"] Reason: open tabs must not all hit a restarted relay server at once, and nobody is waiting on a hidden tab.
42. [technical/collaboration.md, Decisions, "Saved drawings can't be listed"] Reason: whoever could list them could delete other people's drawings.
43. [technical/collaboration.md, Decisions, "Members take turns sending the drawing to a newcomer"] Reason: the relay picks nobody, and if all answered, a room that reconnects together would send the square of its size.
44. [technical/collaboration.md, Decisions, "Two message formats live side by side"] Members that can read the compact format can be sent only what changed in an element, the others get whole elements.
45. [technical/general.md, Decisions, "The key stands after the `#` of a link"] Reason: that part is not sent to the server.
46. [technical/collaboration.md, Decisions, "Saved storage is what a session's drawing is rebuilt from"] The relay only passes messages on, so a member who was away reads the saved drawing again, and once more after the others' next save is due.
47. [technical/collaboration.md, Decisions, "Saved storage is what a session's drawing is rebuilt from"] Reason: members only send what changes from now on, and may have missed changes themselves.
48. [technical/collaboration.md, Decisions, "Members take turns sending the drawing to a newcomer"] Where the relay says who joined, the longest present sends at once, each further one waits a little longer and stays silent once somebody has said that they sent it.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
