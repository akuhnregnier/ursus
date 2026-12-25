# Work log

- (minor) Guess: the request says assignee and due date are "set like the title", but POL-CONTENT says who is in charge of an item is up to the owner and superusers. Read "like the title" as "same requests, same omit/null rules", and let edit users change neither field (403).
- (minor) `ursus edit POL-CONTENT --verification CMD --assert P` added a second check; I had written a command that repeated the existing one. Dropping it and adding the narrower one fixed it.
- (minor) `ursus edit TASK-01 --drop-verification X` followed by a separate call to add it again is refused ("would drop the last check"). I only wanted one more assert; `--assert` alone does that.
