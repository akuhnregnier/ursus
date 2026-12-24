# Work log

- **Request wording, news** (guess, major): "somebody else commented most recently" and "who wrote last" can mean the latest comment of somebody else, or only discussions whose last comment is not mine. Wanted: one meaning. Chose the first; recorded in API-HOME.
- **Request vs. POL-CLOSED** (minor): the listed `news` fields cannot tell the app that a discussion is closed, yet the app must not offer a reply there. Added `closed` to the entry; recorded in API-HOME.
- **Repository, mock DB** (minor): deleting a discussion leaves its comments in the database (only reports, activity and mutes are removed). Counting all comments would be wrong, so `GET /home` counts only comments of existing discussions. The delete handler is unchanged.
- **Repository, discard guard** (minor): a router supports one blocker at a time, so several open reply forms could not each guard their text. Made it one reply form at a time.
