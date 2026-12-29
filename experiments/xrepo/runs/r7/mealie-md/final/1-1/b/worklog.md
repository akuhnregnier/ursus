# Work log

- (minor) Ran pytest with `-q` to read the result. The migration log output buried or dropped the summary line, so the exit code and grep told me nothing about counts. Wanted a short summary. Used `--junitxml`.
- (minor, guess) The request does not say what happens when an already checked item changes. Marked only on the change to checked, or when a checked item gets another food.
- (minor, guess) Finishing still marks foods as on hand, as the record said before. The request does not ask to remove it.
- (major, guess) "Removing a recipe" skips items whose food is on hand. After this change, a check and uncheck makes the food on hand, so removal keeps that item. Kept the standing rule, recorded the effect, told the owner.
