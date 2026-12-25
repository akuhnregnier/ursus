# Work log

- (minor, guess) Request: the new fields are "set like the title". POL-CONTENT-ONLY says who is in charge, and whatever is added to items later, is the owner's. Read "like the title" as the same requests, not the same permission: edit users get 403 when they would change them.
- (minor, guess) "Their account goes": read as deletion. A deactivated account keeps its assignments and cannot be newly assigned.
- (minor) graph: POL-BACKEND is linked feature by feature, so the new feature TASKS was not bound by it. Only the "binds only DM-EVENT, USER-03" line of `ursus context --since HEAD --titles` showed it; linked it by hand. Would have expected it to constrain APP like the other product-wide rules.
