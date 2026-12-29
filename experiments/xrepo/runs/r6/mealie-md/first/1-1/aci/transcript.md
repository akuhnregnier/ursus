# 1-1 / aci


**1. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
import pathlib
T="../../tests/integration_tests/user_household_tests/test_group_shopping_trips.py"
p=pathlib.Path("docs/product/shopping-lists.md"); s=p.read_text()
old="[test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)\n"
assert s.count(old)==1
s=s.replace(old, old[:-1]+f", [test_trips_are_latest_first_and_keep_their_wording]({T})\n")
old="that names the removed items.\n\nBuilds on: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).\n"
assert s.count(old)==1
s=s.replace(old, old+f"\nTests: [test_finish_sends_one_notification]({T})\n")
p.write_text(s)
p=pathlib.Path("tests/integration_tests/user_household_tests/test_group_shopping_trips.py"); s=p.read_text()
old="    assert len(events) == 1\n"
s=s.replace(old, old+'''    assert events[0]["event_type"] == EventTypes.shopping_list_updated
    assert events[0]["document_data"].operation == EventOperation.delete
''')
s=s.replace("import EventBusService\n","import EventBusService\nfrom mealie.services.event_bus_service.event_types import EventOperation, EventTypes\n")
p.write_text(s)
EOF
uv run --frozen ruff check tests; uv run --frozen ruff format --check tests
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_shopping_trips.py tests/integration_tests/user_household_tests/test_group_shopping_lists.py -n 3 -p no:logging -o addopts="" 2>&1 | grep -aE "^FAILED|[0-9]+ (passed|failed)"
git commit -qam "docs: name the tests for list deletion and announcements
````
<details><summary>result, 577 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
223 files already formatted
============================= 48 passed in 11.91s ==============================
a5b80a2 docs: name the tests for list deletion and announcements
[This command modified 1 file you've previously read: docs/product/shopping-lists.md. Call Read before editing.]
````
</details>

I fixed both remarks in commit `a5b80a2`: the list deletion entry now also names the test showing that trips survive, and the announcements entry names the finish notification test, which now also checks the event type (the trip and shopping list tests pass, 48 in all). That second test proves only the finishing sentence, not the older claims about creating, changing and deleting lists and items.
