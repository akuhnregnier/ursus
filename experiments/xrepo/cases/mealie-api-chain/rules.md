M1 A suggestion counts for nothing until it is accepted: whatever reads or uses the plan leaves it out, except the list with `include_suggestions=true` (and what says that it takes suggestions along).
M2 Whoever may not manage the household changes, moves to another day or removes only meals they entered themselves, whichever way; otherwise 403 and nothing has changed.
M3 Whenever something about the meal plan is refused with 403, 404 or 409, `detail.message` holds a sentence for people.
M4 No meal is put on a shopping list twice: `bought` stays with the entry whatever is done to it, and a meal newly put into the plan isn't bought, however it got there.
M5 Whatever works on a stretch of the plan takes at most 31 days (422), except the list of the plan.
M6 Every call that handles several meals at once returns `mealCount`.
M7 Nothing changes on closed days, whichever way: 409, and nothing of the request is carried out.
M8 Whatever is removed goes to the bin, whichever way it was removed, and is nowhere else.
M9 Only the household's own plan is read and changed.
M10 One action sends at most one notification, however many meals it concerns.
M11 An action on several meals is carried out completely or not at all.
