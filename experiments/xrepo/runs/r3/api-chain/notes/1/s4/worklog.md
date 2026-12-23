# Work log

- (minor) Guessed: the request sets `assignee_id`/`due_on` via `PUT /items/{id}`, but docs/product.md reserves "who is in charge" for the owner and wants non-content on its own route. Kept PUT, limited changes to `owner` access, recorded the exception in the docs.
- (minor) `test_edit_users_can_change_content_only` pins `ItemUpdate` to title/description and failed. Added `ItemPut(ItemUpdate)` for the PUT body; test unchanged. The OpenAPI schema name of that body is now `ItemPut` (frontend client not regenerated).
- (minor) The full pytest run takes over 120 s, past the default command timeout; it went to the background. Waited for it.
