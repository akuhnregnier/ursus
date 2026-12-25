# Work log

- **Graph vs. request (guess, major).** DOM-ACCESS says `view` may only read and whatever is added later is up to the owner; the request lets `view` comment. Followed the request and added comments as a second exception in DOM-ACCESS.
- **Graph vs. request (guess, major).** POL-HISTORY wants every action on an item recorded and HIST-01 shows the history to superusers; the privacy rule says they learn of no comments. Kept both: comment events are recorded, and hidden from callers without a part in the comments.
- **Privacy gap (guess, major).** A superuser may share any item with themselves (MANAGE-01) and then reads its comments. The request allows "shared with them", so this is unchanged; the owner should know.
- **`bun run email:export` (minor).** Failed with `email: command not found` until `bun install` was run. MAIL-01 says so; no other place does.
- **`typos` (minor).** The pre-commit config runs it, but it is not installed here. Skipped.
- **ursus (minor).** Found no option of `ursus edit` for the description of an observation check (DEC-ACCESS). Wanted one; edited the JSON file.
