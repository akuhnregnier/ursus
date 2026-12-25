# Work log

- **Graph, DOM-ACCESS reach (minor).** The access rules constrained only HISTORY and SHARE, not the product, so a new feature was not bound by them. Wanted: product-wide rules linked to APP. Moved the link to APP, where it also carries the owner's new rule.
- **Guess: recipients leaving an archived item (major).** DOM-ACCESS says any user may remove their own share; the request says only restore and delete are possible on an archived item. Followed the request: 409.
- **Guess: deleting an account (major).** "Nothing can be changed any more" could cover the shares an account deletion removes from archived items. An account deletion cannot keep them, so it still removes and records them.
- **Guess: requests that would change nothing on an archived item (minor).** Same-value save or repeated share: 409, not 200.
- **`ursus context --checks` (minor).** DEC-ACCESS's check prints as a raw JSON "observation" line among shell commands. Wanted it marked as something to inspect by hand. Checked it by reading the routes.
