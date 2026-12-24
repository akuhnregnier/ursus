# Work log: Drafts

Entries are in the order they happened; written up together before the commit.

1. Graph had no product root. The request has product-wide rules (draft privacy, every form, no new success messages), but the only feature was DISC ("Find and pin discussions"). Added feature APP as root, containing DISC and FORMS, and moved POL-DISC-CODE to it. `ursus lint` had already pointed out the missing root. Minor.
2. Existing mock `POST /comments` accepted any discussionId, including ids that do not exist. "Same answer as for a discussion that doesn't exist" and "commenting on a draft gives 400" could not both hold safely. Decided: unknown or invisible discussion is now 404 for everyone. Major.
3. "Save as draft next to Submit" does not say what Enter does. The first submit button is the browser's default, so the order decides. Chose draft first, because publishing cannot be undone. Major (changes what Enter did before).
4. The mock database is not reset between tests in one file (only localStorage is cleared), so assertions on `db.discussion.getAll()` saw earlier tests' rows. Filtered by author. Minor.
5. Storybook's preview used `BrowserRouter`; `useBlocker` needs a data router, so the FormDrawer story would have crashed once typed into. Changed the preview decorator. Storybook itself was not run. Minor.
6. A dev server started with `&` inside a subshell was gone by the next command; restarted it within the same command as the browser script. Minor.
7. Noticed, not changed: mock `DELETE /discussions/:id` does not check the team, so an admin can delete another team's published discussion (drafts are protected now). Minor for this task, worth a ticket.
