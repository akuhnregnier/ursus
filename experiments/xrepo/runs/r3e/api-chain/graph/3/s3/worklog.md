# Work log

- **Guess / rule conflicts (major).** The request contradicts POL-OWNER and DOM-ACCESS (view users write comments), and its privacy rule conflicts with superusers being `owner` everywhere and seeing the whole history (POL-HISTORY, HIST-01). Wanted: an owner to ask. Did: narrowed the two rules for comments only; recorded comments in the history but hid those entries from uninvolved superusers (new POL-COMMENT-PRIVACY).
- **Guess (major).** A superuser can still share any item with themself (MANAGE-01) and then reads its comments. The request allows "shared with them", so I left it; the share shows in the item's history.
- **Guess (minor).** "Commented before" includes people whose comment was deleted; comments of deleted accounts stay as 'Former member'; deactivated accounts get no mail; the test mail respects the switch but may go to oneself (DEC-TEST-MAIL).
- **Repo (minor).** Email HTML is generated from `packages/react-email`, outside `backend/`, while the task says backend only. Changed the sources there and re-exported, so the next export keeps the footer. Needed `bun install --frozen-lockfile --filter emails` first (worked from the cache).
- **ursus (minor).** `ursus new decision --category product` failed with `not one of "architecture", "stack" or 2 other candidates`, so the message does not list the values; `--help`/error should. Took `architecture`.
- **ursus (minor).** `ursus edit` has no way to change the description of an `observation` verification (DEC-ACCESS); edited the JSON and ran `ursus fmt`.
- **Own mistake (minor).** My mutation-testing script was killed by the time limit and left one mutation in `crud.may_notify`; found by checking the source and restored before the final test run.
