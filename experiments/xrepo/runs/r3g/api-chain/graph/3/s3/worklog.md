# Work log

- [minor] `ursus edit ID --drop-assert P`: the same property stood under two checks of POL-PRIVATE and the command refused ("several checks have the assert"). Wanted a way to say which check. Removed the line from the JSON file and ran `ursus fmt`.
- [major, guessed] POL-HISTORY (every action is in the history, which superusers read) collides with "a superuser learns nothing about comments". Kept both: entries are recorded, and left out of the history for a superuser without ownership or share.
- [minor, guessed] Whether the superuser's test mail counts as "mail from us" and as "about something they did". Treated it as switchable; still sent to one's own address on request.
- [minor] The existing route-enumerating tests in test_item_archive.py expected 403 for editors and 409 for superusers on every new writing route. The request changes both for comments, so these tests and the assert texts of POL-CONTENT and POL-ARCHIVED got an explicit exception.
