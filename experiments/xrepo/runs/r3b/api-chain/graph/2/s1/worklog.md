# Work log

- (major) The new privacy rule meets the frontend. The request forbids showing others' addresses anywhere but the share list, and also says existing addresses stay because the frontend depends on them (in the context of the two new API rules). The superuser /users routes show addresses, and frontend Admin/EditUser.tsx prefills and requires one. Wanted: an owner to ask. Decided: privacy rule wins; `email` is null for others, new `name` field. Frontend effect reported to the owner.
- (minor) POL-BACKEND said "Existing tests keep passing unchanged", a sharing-task instruction stored as a lasting hard rule. The privacy rule changes asserted behaviour, so I reworded it and edited tests in test_users.py and test_item_shares.py.
- (minor) The graph had no root, so there was nowhere to hang product-wide rules; `ursus check --strict` and `lint` did not point this out. Added feature APP as root.
