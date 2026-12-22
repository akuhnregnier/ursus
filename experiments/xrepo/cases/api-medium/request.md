# Share items with other users

Today an item is visible only to its owner (and to superusers). Owners want to share single items with colleagues. Backend only (`backend/`); the frontend follows later. All paths are below `/api/v1`.

- `POST /items/{id}/shares` with `email` and `permission` (`view` or `edit`) shares the item with the user who has that email and returns the share (`item_id`, `user_id`, `email`, `permission`). Sharing again with the same person changes their permission instead of adding a second share. Sharing with the item's owner is refused (400). An email that belongs to nobody, or to a deactivated account, gives 404.
- `GET /items/{id}/shares` lists an item's shares in the usual `data`/`count` shape.
- `DELETE /items/{id}/shares/{user_id}` ends a share.
- Only the owner and superusers manage shares. The one exception: people can remove themselves from an item that was shared with them.

People with `view` can read the item. People with `edit` can also change it. Neither can delete it or share it on.

`GET /items/` must keep behaving exactly as it does now for existing clients. A new `scope` parameter widens it: `shared` returns only items others shared with me, `all` returns my own and the shared ones together. Paging and `count` have to be right for every scope.

Every item the API returns says what the caller may do with it, in a new field `access`: `owner`, `edit` or `view`.

When an item is shared with someone for the first time they get an email naming the item and who shared it. Changing the permission later sends nothing. A mail problem must never make the sharing itself fail.

Shares disappear together with the item or with either person's account. Existing databases have to be migrated, and the migration must be reversible.
