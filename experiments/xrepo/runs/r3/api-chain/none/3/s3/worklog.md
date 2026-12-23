# Work log: item comments

1. **Convention vs. privacy promise** (major). README says everything done to an item goes into its history, and superusers can read any history. Recording comments as-is would have told them comments exist. Did both: comment events are recorded, and hidden (rows and count) from anyone without comment access.
2. **Loophole left open** (major, needs the owner). Superusers can share any item with themselves, and by the request's wording may then read its comments. They can also take over an account (set its password or email). Not changed, as neither was asked. The self-share shows in the item's history.
3. **Guess: archived items** (minor). "Archived items are frozen": adding and deleting comments give 409, reading works.
4. **Guess: deleted account** (minor). Its comments stay, shown as "Former member", as history does.
5. **Guess: "commented before"** (minor). Someone whose comment was deleted still gets mails while they have access (taken from the history).
6. **Guess: test mail** (minor). Treated as a mail people can switch off: it carries the sentence and is refused (409) for an account that switched mails off. Superusers may still send one to themselves while switched on, since it is what they asked for.
7. **Email templates live outside `backend/`** (minor). "Backend only", but the README forbids editing the generated HTML by hand. Edited `packages/react-email`, ran `bun install --frozen-lockfile --offline` and `bun run email:export`.
8. **Frontend client not regenerated** (minor). The pre-commit hook `generate-frontend-sdk` would do it; left alone because of "backend only". Earlier commits did not touch it either. There is also no settings switch in the frontend yet, although the mails now point to "your settings".
