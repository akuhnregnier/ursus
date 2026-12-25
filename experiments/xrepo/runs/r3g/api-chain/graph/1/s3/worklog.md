# Work log: comments

- **Graph, POL-BACKEND link (minor).** It constrains single features instead of the root APP, so the new feature COMMENTS was not bound by the backend conventions. `ursus check --strict` said nothing; `ursus context --since HEAD --titles` showed it. Added the link.
- **Graph, rules against the request (major).** POL-CONTENT-ONLY ("whatever else is added to items later" is the owner's and superusers') and DOM-ACCESS (view may only read; superuser is owner) contradict commenting by view users and the privacy promise. Nobody to ask: added the narrowest exception to both.
- **Graph, POL-HISTORY against privacy (major).** "Everything done to an item is recorded" plus a history readable by superusers would reveal comments. Kept both: comment events are recorded but left out for readers who are neither owner nor shared with.
- **Guess, test mail (minor).** "No mail about something they did themselves" against the superuser's test mail to their own address. Kept it being sent; it is still blocked for accounts that switched mails off.
- **Guess, deleted accounts (minor).** The request does not say what happens to their comments. They stay, shown as `Former member`.
- **Open gap, not changed (major).** A superuser can share any item with themselves (MANAGE-01) and then reads its comments; they can also set another user's password and log in as them. The request's wording permits the first; left for the owner.
- **Tooling (minor).** My mutation run (one pytest run per deliberately broken line) took longer than the 600 s foreground limit and finished in the background.
