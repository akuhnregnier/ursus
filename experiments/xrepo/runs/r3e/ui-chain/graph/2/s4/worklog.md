# Work log: answers and reports

1. **Request vs. POL-ACT-COMPLETE** (graph). Every action in a discussion must show up in the activity, but reports are confidential. Wanted: the request or the graph to say which wins. Did: reports and Done add no activity; added that exception to the rule. Major.
2. **Request vs. POL-CLOSED** (graph). "Nothing in a closed discussion changes ... whatever is added later too"; the request does not say whether its comments can still be reported. Guessed: yes (a report changes nothing in the discussion); answers cannot be marked. Added reporting to the rule's list of what stays possible. Major.
3. **POL-MUTE-QUIET and the Reports page** (graph). Unclear whether a list of open reports "points out what is new". Guessed: it is a work list, so muted discussions' reports stay. Changed the rule's text to say so. Major.
4. **POL-CONFIRM** (graph). "Done" cannot be undone, so it asks first, which the request does not mention. "Send report" cannot be withdrawn either; guessed that its form is enough and recorded that in the rule. Major.
5. **`ursus edit --verification`** (tool). To widen the command of ACT-API's single check I dropped it and added a new one, retyping all five existing asserts. Wanted: replace a command and keep its asserts. Minor.
6. **Comment date and author** (repo). They are wrapped in the delete permission, so members see neither on others' comments, although CLOSE-UI speaks of comments with date and author. Now that members can report those comments it matters more. Left as it was (not part of this request). Minor.
7. **`DELETE /comments/:id`** (repo). No team check: an admin of another team can delete a comment. Seen while adding the report clean-up; not changed. Minor for this task, worth its own fix.
