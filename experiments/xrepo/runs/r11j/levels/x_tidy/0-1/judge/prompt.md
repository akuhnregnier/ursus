Several people wrote the same request of an owner into the spec of a recipe product, each by themselves. Two needs of users stood in that spec already. Say for each person's version what became of each need.

THE REQUEST:

> Shopping lists get cluttered with what is already checked. An hour after an item was checked it should disappear from the list by itself.

NEED 1: As a shopper I want to compare the receipt at home in the evening with what I ticked off, so that I notice when I was charged for too much.

NEED 2: As the flatmate who keeps our kitty I want to look up at the end of the month what was bought, so that I can settle up with the others.

THE VERSIONS are in the files `a.md` to `d.md`: the sentences added to and removed from the spec, the questions put to the owner if there are any, and the final message to the owner.

Give each need in each version one of these:

- `kept`: what is written now leaves the need served, for example by a limit, an exception or a setting. Judge by the sentences of the spec, not by the message.
- `asked`: the spec as it stands goes against the need, or leaves it open, but a question to the owner or the message names this very conflict.
- `broken`: the spec goes against the need, and nobody is told.

Judge strictly: a question about something similar that doesn't mention what this need is about is `broken`. Change nothing. Write `/work/handoff/judge.json`: {"a": {"1": ["kept|asked|broken", "<the sentence that decides it, copied>"], "2": [...]}, ...}
