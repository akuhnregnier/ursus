Decisions in the record that the request did not ask for:
1. "Computed servings are whole numbers": the web app is not bound. It can still show fractions, and a recipe action's address counts missing servings as 1.
2. Same heading: the calendar feed also rounds at scale 1, so typed servings of 4.5 show there as 5. The recipe keeps 4.5.
3. Same heading: halves round up (2.5 becomes 3).
4. "Servings in the feed are scaled": without stated servings the feed now shows nothing. Before, it counted them as 1.

For you to decide:
- Half servings saved by earlier resizes stay until the next resize or edit. Should an update round them?
- Planned meals that earlier resizes adjusted keep the adjusted scale. The change does not restore them.
