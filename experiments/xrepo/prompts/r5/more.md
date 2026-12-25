You are a developer on the project in the current directory. The project writes down what its product does and which rules hold, area by area. What is there so far is in `docs/product/` (`README.md` says what is where). Go deeper into one area: {AREA}

This time: {SIDE}

- Write about 60 further entries, from what the code and its tests show. Invent nothing and repeat nothing that is already written there. Read only the code you need for it.
- Every entry says one thing that a user, a caller of the API or another part of the product could notice, in one to four sentences: what happens, with the limits, defaults, orders, exceptions and error answers that the code has. No function names, no file paths, no instructions.
- About one entry in five is a rule or a decision that holds for several others in the area.
- Write them as JSON lines, one entry per line, into `/work/handoff/entries.jsonl`, in one or two goes (a script or a heredoc), without changing anything else:
  `{"type": "feature|behavior|policy|decision", "id": "{PREFIX}-SHORT-NAME", "title": "...", "text": "...", "why": "decisions only", "in": "id of the feature it belongs to, or {TOP}", "applies_to": ["ids, for rules and decisions: features of yours, or {TOP}"], "builds_on": ["ids of yours, only where it matters"]}`
  Make 5 to 8 features to group the rest. All ids are your own and start with `{PREFIX}-`, except {TOP}.
- Check at the end that every line parses, the ids are unique and every reference exists. Nobody can answer questions. Don't run the test suite. Don't commit.

End with one sentence.
