# Work log

- **Guess, major.** The request says nobody sees another's address except in the share list, but the superuser `/users` endpoints return addresses and the frontend admin screens use them. I read the rule literally: `email` is null for others. Wanted: a word on user administration. Effect on the frontend: the admin table shows no addresses, and the edit dialog requires one to be typed before it saves.
- **Guess, minor.** POST `/items/{id}/shares` returns the address and the password-recovery HTML preview contains it. In both the caller has just sent that address, so I left them and listed them as exceptions in POL-NAMES.
- **Graph, minor.** POL-BACKEND said "existing tests keep passing unchanged" (written for the sharing work), which the new name rule cannot satisfy. Reworded it and updated the affected assertions.
- **Graph, minor.** The graph had no node above SHARE for rules about the whole product or about future endpoints. Added a root feature APP; a future feature gets these rules only if it is put under APP.
- **Tool, minor.** After attaching rules to the root, `ursus affected` listed almost every node once per rule, which is hard to review. Wanted one list of nodes with the rules that reach each.
- **Repo, minor.** `ty check` rejected overriding `email` as optional in a subclass of `UserBase` (mypy accepted it with an ignore). `UserPublic` now declares its fields itself.
