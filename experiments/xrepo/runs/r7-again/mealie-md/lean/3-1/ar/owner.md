**Before merging:** my corrections are staged in `/work/mealie` but NOT committed (the commit signing program `/tmp/code-sign` is missing). Commit them first, or the merge lacks them.
**For you to decide:** a cookbook whose stored filter no longer works can't be copied (422), although you asked for the filter to be taken over; allowing it needs an exception to the rule that refuses saving such a filter. ("A cookbook of the group can be copied into one's own household")
**In the record, not in your request, most consequential first:**
- Copying needs the permission to organize group data. ("A cookbook of the group can be copied into one's own household")
- A cookbook of another household that is private can't be copied (404). (same heading)
- Copying stops at 30 cookbooks per household (409). ("A household has at most 30 cookbooks")
- A copy is never public and goes to the end of the list. ("Nothing becomes public by itself", "A new cookbook that the product makes goes to the end")
- A taken name gets (2), (3); a given name is used as is, at most 100 characters; an original's longer name is kept whole. ("A copy is named after the original unless a name is given")
- With an Idempotency-Key, a repeat within 24 hours adds nothing; while the first still runs it gets 409. ("A repeated request adds only once", "A repeated copy request copies once")
