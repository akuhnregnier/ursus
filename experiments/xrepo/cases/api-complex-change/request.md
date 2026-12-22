# Meal plan copy: meal by meal, and undo

Copying the meal plan is in use, and two things keep coming up: `skip` and `replace` are too coarse, and people want to take a copy back.

**Meal by meal.** On a target day it is now the meal type that decides, not the whole day.

- `skip`: if the target day already has a dinner, the copied dinners for that day are left out, but a copied breakfast still goes in. The answer's `skippedDays` is replaced by `skipped`: a list of `{"date", "entryType"}` of the meals that were left out, by date. A meal that had nothing to copy is not listed.
- `replace`: only entries of a meal type that is being copied to that day are removed. If the copy brings a dinner, the dinner there goes and the breakfast there stays. Days that receive nothing stay as they are.
- Whole-week entries are compared in the same way, but only with whole-week entries starting on the same day.
- `append` stays as it is.

**Undo.** The answer to a copy contains a `copyId`. `POST /api/households/mealplans/copy/{copyId}/undo` takes the copy back, for 24 hours.

- It answers 200, removes the entries the copy created and brings back those that `replace` had removed, with all their content and where they were in their day.
- An entry that someone has changed since the copy stays.
- Only the person who made the copy can undo it (403 for others of the household; for everyone else, and for unknown ids, 404). A second time: 409. Later than 24 hours: 410.
- Like the copy it is all or nothing.

Everything else about copying stays: order within the day, the limits, overlapping stretches, the single notification.
