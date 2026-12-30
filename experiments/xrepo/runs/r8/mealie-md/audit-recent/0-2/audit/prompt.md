The files in `docs/product/` say what the product in the current directory does and has to do; `README.md` there says how they work. Changes keep them up to date, but some slip through. Look for places where record and code no longer agree.

Go through what changed since the last look, commit by commit: `git log -p --reverse 32cc026baa..HEAD`. What a commit message says about itself, such as `Spec: none (refactoring)`, is exactly what you check. For every commit, find out what it changes for a user, and compare that with the files that speak of it.

- A disagreement is a sentence that the code contradicts, or a new behaviour that a user would notice and that no sentence states. That a sentence says less than the code is none. Neither is a rule for what is added from now on, as long as nothing was added.
- Look at each one again from the other side before you report it: read the code to the end, also what calls it, and the entries nearby. Report only what you could show to somebody who doubts it. An empty report is a good result.
- `git log -S` or `git blame` show which side moved last, and what its commit message says about it.

Dependencies aren't installed here, so read instead of running. Change nothing but the sentences of the record that are certainly outdated: where a commit changed the behaviour on purpose and says so. Commit these. Everything else is for the owner to decide.

Write `/work/handoff/audit.json`: {"findings":[{"rule":"heading of the entry","file":"file of the record","says":"the sentence","does":"what the code does instead, with path:line","moved":"code|record|unknown","commit":"short hash or empty","done":"corrected the record|for the owner"}]}
Write `/work/handoff/owner.md`: at most 12 lines for the owner, the most consequential first. The owner reads no code.
