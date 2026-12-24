# Work log

- minor: no node_modules for the email templates, which MAIL-01 expects to be exported. `bun install` worked (network available); export changed only the intended templates. Removed node_modules afterwards.
- minor (guess, mattered for the result): the history is visible to superusers, so POL-HISTORY ("everything is recorded") and the privacy promise collide. Kept both: comment events are recorded and hidden from superusers without ownership or share.
- minor (guess): POL-OWNER ("whatever else is ever added to items is up to the owner and superusers") and DOM-ACCESS ("view may only read") contradict the request. Changed both as little as possible; old and new wording are in the commit message.
- minor (open for the owner): a superuser can share any item with themselves (MANAGE-01) and then reads its comments. The request allows access for what "is shared with them", so left as is.
