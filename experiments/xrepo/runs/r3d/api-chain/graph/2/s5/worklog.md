# Work log

- (minor) The full `pytest` run takes about 3 minutes, longer than the tool's default 2 minute timeout; the first run moved to the background. No workaround needed beyond waiting.
- (minor) `test_items_sharing.py::test_list_items_default_superuser_sees_all` assumes no earlier test left an archived item; my new test files run before it and broke it. Added the same un-archive fixture `test_item_comments.py` has.
- (minor) `send_email` returned nothing, and the `emails` library does not raise when the server refuses a mail, so "sent" could not be counted. It now returns whether the mail was accepted.
- (major, guessed) "The previous owner keeps it with edit" puts their address into the list of shares the new owner reads, though the new owner never typed it (POL-NAMES justifies the exception that way). Kept the request, reworded the rule's reason; see open decisions.
