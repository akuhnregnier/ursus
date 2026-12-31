# Round ten: wordings of the prompt for a first spec

[Round nine](REPORT9.md) missed the limit for `ursus-adopt`. Seven texts and procedures, two runs each on the same two projects, then the best on parts of two large projects that no wording was tried on: the shopping lists of mealie's server, and drawing together and sharing by link in excalidraw. 55.90 USD, about half of it for writing specs and half for checking them.

A fresh agent checked 40 random rules of every spec against the code. It saw neither `open.md` nor which text had been used. The limit, set beforehand: at most 1 wrong in 20, counting also what `open.md` asks already.

## Result

| | Seen projects, wrong per 20 | Unseen | Unseen, wrong in ordinary use |
|---|---|---|---|
| A: text of round nine | 1.25 (10 of 160) | 3.88 (31 of 160) | 1.38 (11) |
| B: write only what holds today | 1.38 (11 of 160) | | |
| C: B, and evidence for every sentence | 1.00 (8 of 160) | | |
| D: B, and every sentence checked again by the writer | 0.51 (4 of 157) | | |
| E: B, and a helper agent does that check | 1.62 (13 of 160) | | |
| F: B, and one more pass over the entries for each open question | 0.88 (7 of 160) | 1.88 (15 of 160) | 0.38 (3) |
| **G: F, and a second session gives every sentence a verdict** | | **1.38 (11 of 160)** | **0.12 (1)** |

- **No text met the strict limit on the unseen projects.** G comes closest and is what ursus now uses. It is better than A in all four specs (3, 5, 2, 1 wrong against 9, 12, 5, 5). Between F and G (15 against 11) the difference may be chance.
- On the seen projects the texts can't be told apart. D and E have the same text and came out best and worst.
- **Why F works:** 24 of the 46 wrong sentences of A to E contradicted a question that the same agent had asked in `open.md`. With F it was none of 7 on the seen projects and 2 of 15 on the unseen ones, so the step helps but isn't followed fully.
- **What G adds:** in the four specs it checked, it found 28 more wrong sentences of 229. Among them: two recipes that share an inner recipe put too little on the shopping list, and an undo can remove a whole shared drawing. None of these was tried in the running app.
- **What G did worse:** one second session dropped a question to stay at ten, and left the sentence "Amounts that were added by hand stay" that the question was about. It was among the wrong ones.
- F doesn't win by saying less. On the seen projects its four specs state 60 of 64 important facts in full and 4 in part, and ask about 11 of 12 planted faults. G has as many rules as F (223 and 220).
- Cost on the unseen projects: about 1.10 USD and 4 minutes for a first spec, and the same again for the second session.

## Ordinary use

The strict count takes a sentence as wrong if any case breaks it, such as a wrong password of more than 72 bytes on an account from before a change of the hash. Avoiding those makes a spec worse: one agent wrote "if the details are short and use only Western European characters". So another agent, which didn't know which text an objection belonged to, sorted all of them by a definition of mine. It called an objection "ordinary" if somebody meets it in usual use, or if the owner would decide something wrong because of the sentence. **I added this yardstick after the strict one had failed, and wrote the definition having seen F's objections.** It is one agent's judgement; two passes agreed on 64 of 68 objections. Read it as an explanation, not as a passed test.

## Slips on the way

- D was meant to use a helper, which the test setup blocked. E is the same text with helpers allowed.
- The disk was full once; those runs were repeated.
- After the runs the text got two small additions: the ten questions are a limit for the second session too (one had 16), and the description names the second session. These weren't tested.

## Not tested

- G on the seen projects, a third session after it, and whether F and G leave out important facts on the unseen ones.
- Whether the owner finds such a spec useful.
