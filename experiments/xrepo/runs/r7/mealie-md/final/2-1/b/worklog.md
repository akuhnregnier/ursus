# Work log

- **Guess (major).** The request says people run into the limit, but a comment written directly on a recipe had no maximum in the API (record and code). Only answers had one (2000). I wanted to ask if 5000 is also a new cap for direct comments. I read "may have up to 5000" as yes, and put it first in the summary.
- **Guess (minor).** The general rule "nothing that people write can be added" also covers timeline event messages, which the code does not check. The request names only comments. I did not change the timeline calls; I recorded the gap in `general.md`.
- **Test setup (minor).** The test households switch comments off on new recipes, so the old comment tests depended on the missing check. I switched comments on in their recipe fixture.
