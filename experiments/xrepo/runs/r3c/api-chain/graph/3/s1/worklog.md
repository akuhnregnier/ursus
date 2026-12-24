# Work log

- **Guess (major):** the request says nobody is ever shown somebody else's address, with one exception (the list of shares). It does not mention the superuser user-management endpoints, which the frontend's admin page uses. I applied the rule literally (email is null there). Consequence: the admin table's email column is empty and the edit form is no longer prefilled with the address.
- **Guess (minor):** whether an answer may repeat an address the caller sent in the same request (POST share, POST /users/, signup). Decided yes and wrote it into POL-NAMES.
- **Guess (minor):** whether deactivating an account or granting superuser belongs in item histories. Decided no (POL-HISTORY).
- **Repository vs. request (minor):** existing tests asserted the old behaviour (superuser sees addresses, share mail contains the sharer's address), and POL-BACKEND said existing tests stay unchanged. Changed those assertions, one `set_item_share` call (new `actor_id`), and the sentence in POL-BACKEND.
- **Tool (minor):** `ursus new behavior ... --link implements:POL-NAMES` was refused (behavior may not implement a policy). The message was clear; dropped the link, since the policy binds it through the root feature.
