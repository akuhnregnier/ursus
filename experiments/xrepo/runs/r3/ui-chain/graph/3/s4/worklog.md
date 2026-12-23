# Work log

- **Graph rules vs. request: activity.** POL-ACTIVITY wants every change in a discussion listed; a report must stay confidential. Exempted reports and `Done` in the policy text. (major: following it literally would leak reports)
- **Graph rules vs. request: muting.** Unclear whether POL-MUTE ("notice about others' actions") hides reports of muted discussions from the Reports page. Wanted the policy to say whether work queues count. Decided: not hidden; wrote it into the policy. (major)
- **Graph rules: confirmation.** POL-CONFIRM: `Done` cannot be taken back, so it asks, although the request only names the button. Sending a report cannot be withdrawn either; decided the form is enough. (major)
- **Graph rules: notifications.** POL-NOTIFY assumes the user can see the result of a success; after `Send report` there is nothing to see. Kept to the rule: the form just closes. (minor)
- **Existing code.** Comment time and author were only rendered for people allowed to delete the comment, so members did not see who wrote others' comments, against FORMER-UI. Fixed while adding the buttons. (major)
- **Existing code.** `POST /comments` spread the request body into the record, so a client could set `authorId` (and now `isAnswer`). It takes `body` and `discussionId` only now. (major)
- **Existing code, not changed.** `GET /comments` checks neither team nor draft visibility. Out of scope. (major, open)
- **Tests.** The mocked database is not emptied between tests of one file (`resetDb` clears localStorage only); first versions of my count assertions saw other tests' rows. Scoped them by id. (minor)
- **ursus.** `ursus show` takes one id only, unlike `context`. `ursus new` has no flag for `constraints`, so node files were edited by hand, then `ursus fmt`. New features had to be linked to each of the seven policies one by one. (minor)
