# Work log

- (minor, guess) "A food that has a label": a food can store a label id that matches no label, and then reads without a label. I wanted the request to cover this. I decided that such a food has no label, and tested it.
- (major, open conflict) The request wants the empty list to hold foods of any age. The web app's "Delete Unused" button deletes that list, so it removes foods younger than 30 days, against the age rule in `docs/product/general.md`. The request is backend only, so I changed neither the button nor the rule, and report it to the owner.
