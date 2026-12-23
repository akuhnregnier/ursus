# Work log

- **Guess, major.** The request says assignee and due date are set "like the title"; POL-OWNER says editors work on title and description only and who is in charge is the owner's. Wanted: an answer from the owner. Did: same endpoints, but only owner/superuser may change the two fields (editor: 403).
- **Guess, minor.** "their account goes": read as deletion, not deactivation (deactivation keeps shares too, DATA-02). A deactivated account cannot be newly assigned.
- **Repository, minor.** `test_editors_only_change_content` pins the field list of `ItemUpdate`; extended it for the two new fields.
