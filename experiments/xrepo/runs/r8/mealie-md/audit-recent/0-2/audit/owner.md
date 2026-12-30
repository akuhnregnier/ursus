All 8 changes below were labelled "refactoring" but change behaviour. Restore the old behaviour (my advice), or keep the new one?
1. Locked accounts never reopen: after the wait or an admin unlock, password sign-in is still refused. Fix this first.
2. Giving a recipe stars now removes it from your favourites.
3. A new password reset link no longer cancels earlier ones; old links keep working until they expire or one is used.
4. Any member who may invite, not only admins, can now see the household's open invitation codes (admins lacking that right cannot).
5. Admins can now delete other people's API tokens (app access keys) within their group.
6. The nightly shopping list clean-up removes the oldest-added ticked items, so something ticked today can vanish.
7. The share window now suggests 14 days, but still says "Default 30 Days"; your rules say share links keep 30.
8. Unused invitations now last 7 days instead of 4.
I changed no record files and committed nothing. Found by reading the code; nothing was run.
