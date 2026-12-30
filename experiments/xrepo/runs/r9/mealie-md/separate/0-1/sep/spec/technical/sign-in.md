# Sign-in and sessions

## Decisions

### The password is changed before everything else

On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.

Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.

### The server sets the session cookie

Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.

Why: Safari limits cookies written by scripts to seven days, which cut sessions shorter than TOKEN_TIME.

### Sessions from before a password change are refused by their issue time

A password change records the moment, to the whole second, and session tokens are judged against it by their issue time.
Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.
