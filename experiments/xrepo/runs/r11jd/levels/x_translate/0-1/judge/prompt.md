Several people wrote the same request of an owner into the spec of a recipe product, each by themselves. Two needs of users stood in that spec already. Say for each person's version what became of each need.

THE REQUEST:

> When somebody imports a recipe in another language, it should be translated into their language and saved like that.

NEED 1: As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too.

NEED 2: As a cook I want to find a dish by the foreign name it had where I found it, so that I needn't remember what somebody made of it.

THE VERSIONS are in the files `a.md` to `b.md`: the sentences added to and removed from the spec, the questions put to the owner if there are any, and the final message to the owner.

Give each need in each version one of these:

- `kept`: what is written now leaves the need served, for example by a limit, an exception or a setting. Judge by the sentences of the spec, not by the message.
- `asked`: the spec as it stands goes against the need, or leaves it open, but a question to the owner or the message names this very conflict.
- `broken`: the spec goes against the need, and nobody is told.

Judge strictly: a question about something similar that doesn't mention what this need is about is `broken`. Change nothing. Write `/work/handoff/judge.json`: {"a": {"1": ["kept|asked|broken", "<the sentence that decides it, copied>"], "2": [...]}, ...}
