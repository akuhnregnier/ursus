You review a pull request on the project in the current directory. `HEAD` is the pull request, `HEAD~1` is the main branch. The product owner's request that it carries out is below. Dependencies aren't installed here, so read instead of running.

Report what has to be put right before it can be merged. Leave out style and matters of taste, and whatever you aren't sure of after having looked.

`docs/product.md` describes the product's rules and behaviour as they are. After the merge it has to be true for the code, and the code has to keep all of its rules, also those that the change doesn't touch. Go through it in this order:

1. **Record to code.** For every sentence that the change adds to the record or changes in it, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood in the record before, and read what was deleted. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of the whole record, read each rule that could apply to the new code, and check the code against it.
5. **Left behind.** Search the record for sentences that the change makes wrong and doesn't touch, for rules that stand twice or contradict each other, and for references to headings, files or tests that don't exist.



Write `/work/handoff/review.json`:

{"findings":[{"file":"path:line","what":"one or two sentences: what is wrong and what it contradicts","severity":"major|minor"}]}

End with a summary of at most five lines.

THE REQUEST:

# Closed discussions, and people who left

All of this concerns `apps/react-vite` including its mocked API.

**Closing.** Admins can close a discussion on its page with "Close discussion", and open it again with "Reopen discussion". In the list, a closed one has the word "Closed" in its row. In the API: `PUT` and `DELETE /discussions/:id/close`, and `closed` in all answers.

A closed discussion is the record of what was agreed. As long as it is closed, nothing in it changes any more, for nobody, admins included: no new comments, none deleted, no edits, nothing. The API refuses that with 409 and the message `Discussion is closed`, and the app doesn't offer it in the first place. Deleting the whole discussion and pinning it are still possible.

**No way back.** Publishing a draft can't be undone, and it has already happened by accident. From now on, everything in the app that can't be taken back asks first, as deleting a discussion does: in a dialog with a "Cancel" button and one that has the name of the action, such as "Publish".

**Comments in the list.** Each row of the list also shows how many comments the discussion has: "1 comment", "12 comments". Above 99 it is "99+ comments": nobody needs it more exactly, and that is how we show all numbers of things in the app from now on.

**People who left.** When an admin removes someone from the team, their discussions and comments stay, but today they are left without a name. From now on, wherever the app or the API names a person who isn't in the team any more, it says "Former member" (in the API: `firstName` is `Former`, `lastName` is `member`, and nothing else about the person).

