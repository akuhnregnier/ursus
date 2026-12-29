**To decide:** scaling also changes other households' planned meals, an exception to household isolation. Keep it (they cook the amount they planned), or leave their plans alone (they'd cook more or less)? — "Groups and households are isolated"
- A week entry counts until its last day; "today" is the server's date. — "A planned meal keeps its amount of food"
- Factor 1, or anything else that changes nothing, answers 409 instead of 200. — "Changing the size of a recipe for good"
- Factors so extreme that an amount becomes zero or endless are refused (422). — same heading
- Recipes using this one as an ingredient are not changed. — same heading
- The recipe's household gets one "recipe updated" notification. — same heading
- Existing rules also apply: servings round to halves (at least 0.5) while planned meals use the exact factor. — "Computed servings come in halves"
- Likewise: a repeat with the same Idempotency-Key within 24 hours changes nothing, and the timeline gets an entry. — "A repeated request adds only once", "A recipe that is changed outside the editor…"
