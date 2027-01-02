# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- The last line of every rule and constraint says how it is verified, see below.
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, examples. Each part has a `###` heading, and the entry that needs it says the main thing itself and links to it. A part binds like the entry that links to it, and says nothing that belongs to no entry.
- **Links:** link to another entry instead of repeating it, above all from a general rule to its exception and back: `[except for guests](../guests.md#guests-only-read)`. A sentence has to make sense without following its links.
- **Glossary:** if the product uses words in a sense of its own, `glossary.md` beside this file explains them, the only one in the repository: under `## Terms` a `###` heading for each word, and in one or two sentences what it means, but no rules. Link a word to it where a file first uses it, and use no second word for the same thing.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries, changes no sentence and says `Spec: moved` and `Code: none (moved)`. What a `general.md` can't hold goes to a `general-<subject>.md` beside it, so that nobody misses it.

## Seams between parts

A seam is where two parts of the product meet, or the product and another system. `technical/seams.md` can say what one side may rely on in the other, so that each can be changed without knowing the inside of the other. It is optional, and worth it where parts are built apart from each other or are too large to be read together.

- Every entry there is a constraint that states one promise. Its first line says who meets: on the left the part that keeps the promise, on the right those that rely on it, such as `Between: lists -> reminders, statistics`. A part is called like its folder or file in `product/`, another system by its name, and `all` means every part.
- Then it says what crosses, when, and what happens if it fails. If somebody could take something for granted that isn't so, it says that too: `Not promised: a reminder that was already sent is taken back`.
- What a part does inside stands with that part. What a rule says already is linked, not repeated.
- Before you change a part, search the file for its name, and read those entries; you don't need the others. Keep what your part promises. Rely on nothing new in another part that isn't promised: add the promise first, which the owner reads.
- If your change adds a new state, a new way in or a new kind of thing to a part, go through what that part promises: does it hold for the new one as well, for everybody on the right?
- It is verified at the seam: by a test that asks the left side for what it promised.

## How a rule or constraint is verified

Its last line, in a paragraph of its own, names the kind of verification that it takes, such as `Verified by: integration test`:

| Kind | Takes it when | Example |
|---|---|---|
| `unit test` | one piece of logic decides it | totals are exact to the cent |
| `integration test` | several parts have to work together, such as the API and the database | a guest can't change a recipe |
| `end-to-end test` | it only shows when the product is used as a user would | a ticked-off item disappears from the list |
| `measurement` | it is about a number: time, size, load | a list shows its items within a second |
| `static check` | it is seen without running the product | no dependency has a forbidden licence |
| `manual check` | none of the others can show it, or only with far too much effort | the page looks calm on a phone |

- Take the cheapest kind that would really notice the fault: that a button is hidden doesn't prove that a guest can't change a recipe. If it takes several, separate them with commas.
- A manual check is the last resort. It says why, and what to look at: `Verified by: manual check (taste): the page looks calm on a phone`. It stands last, and long steps go into the appendix.
- Name no test, file or command: they change while the rule stays.
- So nothing in a test shows which entries hang on it, and it can be the only proof of an entry in quite another part. Before you delete, merge or rewrite a test, or remove what it runs through, write down what each of its assertions proves, and search all of these files for the entries that say so. Each of them that still stands has to be proven afterwards by another test, as strongly as before.
- The line says what the entry takes. If that test is missing, the code has a gap, and the line stays.
- For a new entry, whoever builds chooses the kind, unless the owner named one, and tells the owner about every manual check.
- For an entry that stands here already, whoever builds may only change to a kind that would notice at least the same faults, and tells the owner. Before anything weaker, a kind left out, or a change to a manual check, ask the owner.

## Code and spec belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

The files don't say what is new or gone, git does: `git diff main...HEAD` shows what this branch has changed so far (with the name of your main branch), `git diff HEAD` what isn't committed yet, and `git log -p` in which order and why. Look at both before you start, for this folder and for the code. A deleted sentence counts like a new one: what it said goes from the code too.

- **The spec moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed, as the right kind of entry. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and ask the owner.
- Questions to the owner go into `open.md` beside this file: a heading that names the entry, what it says, what the code does, and what each answer would mean, in a few lines without code. Only what this change raises and only what blocks it. CI stays red while the file exists. The owner answers in it; then carry the answers out and delete it.
- A commit that rightly touches only one side says so on a line of its message: `Spec: none (<reason>)` or `Code: none (<reason>)`. It speaks for that commit only.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all of them, also what the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Spec to code.** For every sentence that the change adds here or changes, find the code that does it, and the test, measurement or check of the kind that the entry names, which would fail if it didn't. Write it if it is missing. Is the sentence the right kind of entry (goal, rule, constraint or decision), by the questions under "Four levels"?
2. **Code to spec.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed entries.** Compare the old and the new wording of everything that stood here before, and read what was deleted, tests included. Where the change moved or rewrote a check, reading isn't enough, since it may no longer be able to fail: in a throwaway copy switch off the behaviour that the entry states, once for each such check, and see that a test fails. A new meaning of a word in the glossary changes every entry that uses it. Does the request ask for the difference? If not, the entry stands and the code has to follow it. Only a decision may change without being asked for, and the kind of verification only to one that is at least as strong.
4. **Entries from elsewhere.** List the headings of all files, read each entry that could apply to the new code, and check the code against it. Do the same with the goals of the whole product. If the request goes against one, tell the owner which.
5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for entries that stand twice or contradict each other.

The owner reads what changed in `product/`, in `glossary.md` and under `## Constraints` with what it links to, no code. Tell them in at most 8 lines what stands there now that the request didn't ask for, the most consequential first, each with its heading, in one more line which decisions changed, and in another which kinds of verification changed, and what they have to check by hand now, and where.
