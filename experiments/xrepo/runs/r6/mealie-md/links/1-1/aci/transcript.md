# 1-1 / aci


**1. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
p='docs/product/shopping-lists.md'
s=open(p).read()
T='../../tests/integration_tests/user_household_tests/test_shopping_trips.py'
line=f"Tests: [test_finish_moves_checked_items_into_a_trip]({T}), [test_trips_latest_first_and_paged]({T})"
for anchor in ["The API is under /api/households/shopping.\n","The calls are POST /lists/{id}/finish and GET /trips.\n"]:
    assert anchor in s
    s=s.replace(anchor,anchor+"\n"+line+"\n",1)
open(p,'w').write(s)
EOF
git diff --stat; grep -c "def test_finish_moves_checked_items_into_a_trip\|def test_trips_latest_first_and_paged" tests/integration_tests/user_household_tests/test_shopping_trips.py
uv run --frozen pytest -o addopts="" -q -p no:logging tests/integration_tests/user_household_tests/test_shopping_trips.py >/tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)" /tmp/t.log
git commit -qam "docs: name tests for the shopping trip entries
````
<details><summary>result, 208 chars</summary>

````
 docs/product/shopping-lists.md | 4 ++++
 1 file changed, 4 insertions(+)
2
0
12 passed in 4.02s
92b67ea docs: name tests for the shopping trip entries
a04f011 feat: finish a shopping trip and read past trips
````
</details>

I added `Tests:` lines to the "Shopping trips" section and to the "Shopping lists" intro, which I had also changed, and committed the fix; the 12 trip tests pass. I couldn't find the CI's record check in the repository, so only a new CI run will confirm that both messages are gone.
