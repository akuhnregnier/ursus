# U1 worklog

- DM-SHARE (minor): `created_at` "declared like Item.created_at (timezone aware), not null" is contradictory: Item.created_at is `datetime | None` (nullable) and has no explicit sa_type. Source: code (SQLModel 0.0.50 maps `datetime` to timezone-aware UTCDateTime). Declared `created_at: datetime` with the same default_factory.
- DM-SHARE (minor): `permission: SharePermission` with `sa_type=String(4)` reads back from the database as a plain `str`, so the annotation is not true at runtime. Source: own assumption that this is acceptable (StrEnum compares equal; get_item_access converts to ItemAccess).
- ITEM-04 / DEC-ACCESS (minor): the spec wants one access function and one shares query per list page, but gives only the single-item signature. Own assumption: added `crud.get_item_accesses` sharing the same private rule as `get_item_access`.
- ITEM-04 (minor): not covered: a share removed between the page query and the share query leaves an item without access. Own assumption: drop it from `data` (count may then be one higher).
- ITEM-04 (minor): its verification does not check the "one query" constraint. Added test_list_items_loads_shares_in_one_query; node left unchanged.
