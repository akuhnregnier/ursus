Decisions in the record that the request didn't ask for:
1. Only the list's maker or someone who may manage the household can finish a trip; others get 403. (Shopping lists: "A shopping list as a whole belongs to whoever made it")
2. Trips are kept without limit and nobody can change or delete one, so a mistaken finish stays. (Shopping lists: "A trip stays as it was")
3. Deleting a household also removes its trips. (Households: "Deleting a household removes its integrations")
4. Finishing marks the bought foods as on hand, so adding a whole recipe later leaves them off. (Rules for the whole product: "What was bought is on hand")
5. A trip also shows who finished it, a field beyond the four you listed. (Rules for the whole product: "Whoever did something is shown with id and full name")
6. Nothing checked gives 409; a retry with the same Idempotency-Key within 24 hours adds no second trip. (Rules for the whole product: "An action that finds nothing to do says so", "A repeated request adds only once")
7. Past trips come 50 to a page unless asked otherwise. (Shopping lists: "Past trips are read latest first")
