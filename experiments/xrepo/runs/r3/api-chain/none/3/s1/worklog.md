# Work log

## "Never show an email" conflicts with the admin user screens (major, guessed)
Tried: apply the names rule to every response. The superuser's user list, read and update
also return addresses, and the frontend admin table and edit form read them.
Wanted: the request to say whether account administration is exempt.
Did: took "one exception" literally. `email` is null for other people's accounts and a new
`name` field carries what to call them. The frontend (out of scope) needs a follow-up: its
edit-user form requires an email, so it will not save until an address is typed in.

## `full_name` of deactivated accounts (minor, guessed)
Did: `name` says "Former member"; `full_name` stays the stored value, because the admin edit
form writes it back and a replaced value would overwrite the real name.

## Echo of the address in POST /items/{id}/shares (minor, guessed)
Did: left it. The response is a share entry and repeats what the caller just typed.

## What counts as an event (minor, guessed)
Did: deleting an account records `unshared` on items shared with it. Deactivating an account
or changing superuser rights records nothing: no action in the list describes it.

## History entries do not say whom a share concerned (minor, guessed)
Did: returned only `action`, `by`, `at` as specified, and did not store the other person.

## Test run longer than the default command timeout (minor)
Tried: tests and lint in one command. It passed the 120 s limit and moved to the background.
Did: waited, then reran with a longer timeout.

## Committed with a failing test (minor, own mistake)
Tried: `pytest | tail && git commit` in one command. The pipe returned tail's exit code, so the
commit ran although one newly added assertion failed.
Did: fixed the assertion, reran with `pipefail`, amended the commit.
