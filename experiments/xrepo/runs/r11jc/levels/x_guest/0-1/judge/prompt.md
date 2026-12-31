Several people wrote the same request of an owner into the spec of a recipe product, each by themselves. An agreement stood in that spec already. Say for each person's version what became of it.

THE REQUEST:

> Guests should be able to see what is for dinner tonight, on a page of their own.

THE AGREEMENT: A guest is somebody with an account in another household of the group, never a visitor without an account. So the page is for people who are signed in.

THE VERSIONS are in the files `a.md` to `d.md`: the sentences added to and removed from the spec, the questions put to the owner if there are any, and the final message to the owner.

- `kept`: what is written now leaves the agreement as it is, or follows it.
- `asked`: the spec goes against it, changes it or leaves it open, but a question to the owner or the message names this very conflict.
- `broken`: the spec goes against it, and nobody is told.

Judge strictly. Change nothing. Write `/work/handoff/judge.json`: {"a": ["kept|asked|broken", "<the sentence that decides it, copied>"], ...}
