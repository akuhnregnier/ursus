# Work log

- (major, guess) The request's name rule meets the superuser user endpoints, which returned every email, and the frontend's admin table and edit form use it. The request names one exception only, so the email is now null there. Cost: the admin UI shows a blank email column, and its edit form asks for an address before it will save.
- (minor, guess) "Shown to somebody else" vs. the POST share answer, which repeats the address the caller just sent. Kept it and wrote it into POL-NAMES.
- (minor, guess) Account deactivation and superuser role changes alter who can reach items but are not among the five actions named. Not recorded.
- (minor, graph) POL-BACKEND said "existing tests keep passing unchanged", which the new name rule makes impossible (mail and user tests asserted addresses). Added an "except where a later rule changes the behaviour" clause.
- (minor, graph) The graph had no root, so there was nowhere to put product-wide rules. Added feature APP as root.
