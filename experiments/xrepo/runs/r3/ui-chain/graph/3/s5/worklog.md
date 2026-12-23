# Work log: home page

- **Guess (major):** "who wrote last" could mean the last writer, the reader included. Wanted a definition. Chose the newest comment by somebody else (API-HOME).
- **Request against graph (major):** "each has a button Reply", but a closed discussion takes no comments (DOM-CLOSED). Kept it in the news, showed `Closed` instead of the button, and added `closed` to the `GET /home` item, a field the request does not list.
- **Guess (minor):** what "discussions" and "open questions" count (drafts, closed, muted). Chose published only, closed unanswered counts as open, muted counts.
- **Graph out of date for a new case (minor):** FORM-DISCARD said every closable form sits in `FormDrawer`. An inline form cannot, so the news list repeats its guard logic, and I reworded the constraint.
- **Code limit (minor):** the router supports one navigation blocker, so only one reply form is open at a time.
- **Graph friction (minor):** a new feature has to be added by hand to the `constrains` list of all 7 global policies. `ursus new feature` did not point this out.
- **Tool noise (minor):** after that edit, `ursus affected --since HEAD` printed every bound node id once per policy, a long wall that hid the few entries worth reading.
