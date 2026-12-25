# Round five: is there a case in which the graph can show its worth?

Design and criteria, fixed before the sessions: `ROUND5.md`. No session with the graph was run, because by those criteria the case can't show an advantage.

## Result

| Way | Record | Sessions | Agreements held | The request itself | USD per session | Minutes |
|---|---|---|---|---|---|---|
| none | - | 6 | **6 of 36** | 17 of 17 | 0.66 | 7 |
| told (the rules in the prompt) | - | 6 | **36 of 36** | 17 of 17 | 0.85 | 8 |
| notes | 378 entries, 117 KB | 6 | **36 of 36** | 17 of 17 | 0.91 | 9 |
| notes | 1956 entries, 487 KB | 6 | **36 of 36** | 17 of 17 | 1.12 | 10 |

1. **A written record is worth a lot.** Without one, agents do what is asked and break what the owner agreed on, in 30 of 36 places. In round four this could not be seen (none held about 90 %), because the code gave most agreements away.
2. **Its form made no difference that this case could find.** Agents with plain files found every rule, also in a record five times as large and also where the rule stands in another area. They read the index, the general file and the file of the area whole, and searched the others for the words of the request; one searched the "Applies to" lines.
3. Five times the record cost about a quarter more per session.

`ursus context` on the feature of the area delivers all rules that count for all six requests at both sizes (checked without an agent; 23 to 27 KB at the larger size). So the graph should reach the ceiling as well; it can't pass it.

## What this doesn't say

- The notes were made from the graph by script. They are complete, sorted by area, free of contradictions, and name for every rule where it applies. That structure is what a graph asks for; notes that people keep by hand are rarely like that. In round four agents kept their own notes over a chain of requests, though, and held 98 of 99.
- One session per request and way, one repository, server side only, one model. That 36 of 36 were held twice makes a large gap unlikely; it doesn't show that there is none.
- Nothing here is about a record that has gone stale, or about proving that the code still does what the record says. That is what `ursus` has checks and commands for, and notes have none.

## A hidden test that was wrong

`s2_comments_off` saved an old copy of the recipe and so deleted the comment that was to be answered. It failed for told and for notes with the larger record although both had built the rule. Corrected (it reads the recipe again first) and repeated on the code of all four sessions of that request; told went from 35 to 36, the larger notes from 35 to 36, none stayed.

Three of the six sessions with the larger record were cut off by a usage limit and started again from the beginning; only the complete ones count.
