`{RECORD}` describes the product's rules and behaviour as they are. After the merge it has to be true for the code of this pull request, and the code has to keep all of its rules, also those that the pull request doesn't touch. Go through it in this order:

1. **Record to code.** For every sentence that the pull request adds to the record or changes in it, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it. If there is none, that is a finding.
3. **Changed rules.** Compare the old and the new wording of every rule that stood in the record before. Does the request ask for the difference?
4. **Rules from elsewhere.** List the headings of the whole record, read each rule that could apply to the new code, and check the code against it.
5. **Left behind.** Search the record for sentences that the pull request makes wrong and doesn't touch.

