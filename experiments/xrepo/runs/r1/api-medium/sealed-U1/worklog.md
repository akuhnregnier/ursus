# U1 worklog

- DEC-ACCESS / ITEM-04: the brief gives only a per-item `get_item_access`, but lists must load shares in one query. Source: own assumption. Added `crud.get_item_accesses(session, user, items)` holding the rule; `get_item_access` delegates to it, so access is still decided in one place.
- DM-SHARE: "created_at declared like Item.created_at, not null" conflicts slightly, since Item.created_at is nullable. Source: code + brief. Same type and default factory, plus `nullable=False` (timezone awareness comes from SQLModel's datetime mapping; the migration spells it `sa.DateTime(timezone=True)` as the previous revision does).
