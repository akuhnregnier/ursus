# Copy a stretch of the meal plan

Many households repeat last week's meal plan and re-enter it by hand. Let them copy it. Backend only; the UI comes later.

`POST /api/households/mealplans/copy` with `startDate`, `endDate` (the days to copy, both included), `targetStartDate` (where the first day lands) and an optional `mode`. It answers 201 with `created` (the new entries, in the same shape as other meal plan entries) and `skippedDays` (dates).

- Every entry moves by the same number of days and is copied completely: meal type, recipe or title and text, recipe scale.
- Copied meals keep the order they had within their day, even when someone arranged that order by hand.
- `mode` decides what happens on target days that already have entries. `append` (default): copies go after what is there. `replace`: what is there on the target days is removed first. `skip`: a target day that already has entries is left alone and listed in `skippedDays`.
- Entries planned for a whole week instead of a day are copied along when their week starts in the copied stretch, and stay whole-week entries.
- At most 31 days at once; the end can't be before the start (422).
- Source and target may overlap. What gets copied is always the plan as it was before the copy.
- It is all or nothing: if something goes wrong halfway, the plan is unchanged.
- It covers only the household's own plan. The copies belong to the person who made them.
- Copying two weeks must not flood people: everyone subscribed to new meal plan entries gets one notification for the whole copy, not one per entry, and none if nothing was copied.

Existing meal plan behaviour does not change.
