1. "Groups and households are isolated": resizing a shared recipe also changes other households' planned meals. Please confirm this exception.
2. "What else a change of size does": recipes using it as an ingredient are not adjusted, so they now get more or less of it. Should they be?
3. "A planned meal keeps its amount of food": a week entry still running is adjusted too.
4. "Changing the size of a recipe for good": no undo; amounts and yield round to three decimals, servings to halves (at least 0.5); nutrition stays.
5. "When a change of size is refused": factor 1 or nothing to change gets 409; an amount becoming zero or too large gets 422.
6. "When a change of size is refused": a repeat with the same Idempotency-Key within 24 hours multiplies only once.
7. "What else a change of size does": one timeline entry and one notification to the recipe's household; shopping lists stay.
