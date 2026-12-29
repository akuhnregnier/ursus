Act before merging: my fix is staged in /work/mealie but NOT committed, because the commit signer /tmp/code-sign is missing. Restore it and commit.
Decisions about copying that you didn't ask for:
1. It needs the permission to organize group data (403 names it); the older cookbook calls still don't. (general.md: "What shapes the household for everybody takes the permission to organize")
2. Another household's cookbook can't be copied if that household is private (404), although the older reading calls still show it. (general.md: "A private household keeps its things from the other households")
3. A household with 30 cookbooks can't copy another (409). (cookbooks-and-organizers.md: "A household has at most 30 cookbooks")
4. A copy is never public, even of a public cookbook. (general.md: "Nothing becomes public by itself")
5. A taken-over name is numbered if your household has it, and may exceed the 100-character limit. (cookbooks-and-organizers.md: "A copy is named after the original unless a name is given")
6. Description and filter are copied as stored, even a filter that would be refused today. (cookbooks-and-organizers.md: "A cookbook of the group can be copied into one's own household")
7. Repeating a request with the same Idempotency-Key within 24 hours makes no second copy. (general.md: "A repeated request adds only once")
For you to decide: confirm the exception to the 100-character limit in 5.
Also, older than this change: after a PostgreSQL restore, adding AI provider headers or parameters, or recipe note links, may fail. Should that be fixed?
