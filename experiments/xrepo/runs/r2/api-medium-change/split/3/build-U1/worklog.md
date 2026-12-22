# Work log

- ITEM-08 verification (minor): it asks only for API checks, which cannot see whether `get_item_accesses` skips unaccepted rows (the list filter already leaves those items out), although its constraint requires it. Found by removing the filter: all tests still passed. Added a direct assertion to the test and an `asserts` entry to the node.
