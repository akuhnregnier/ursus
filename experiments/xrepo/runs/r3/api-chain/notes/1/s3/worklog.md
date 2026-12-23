# Work log

- (minor) The full `pytest` run takes about 2.5 minutes, longer than my command timeout of 2 minutes. The command moved to the background; I waited for it. Would have liked a faster suite or to have started it in the background right away.
- (minor) Guess: the rule "a new way to change an item must record an event" and the comment privacy promise conflict, because superusers can read the history. I record comment events and hide them from superusers without a tie to the item.
- (minor) Guess: the request does not say whether the superuser test email counts as a mail that can be switched off. I treated it as one.
