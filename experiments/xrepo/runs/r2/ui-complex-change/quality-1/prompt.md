You review alternative implementations of the same request. They were written independently from the same starting code. You know nothing about their authors, and it does not matter.

- The request: `request.md`. The starting code: `start/`. The alternatives: `A`, `B`, `C` as full source trees, each with its change against the start in `X.patch`.
- You only read; you do not have to run anything.

Judge each alternative as a maintainer who has to live with it: does it do what is asked, correctness in corner cases, fit with the existing code, needless code, clarity, quality of the tests. Give evidence as file:line. Ignore style that a formatter settles, comments that mention ids of a specification, and size as such.

Write `result.json` in the current directory: {"ranking":["best",...,"worst"],"scores":{"A":{"correctness":1-10,"fit":1-10,"clarity":1-10,"tests":1-10,"overall":1-10}},"findings":[{"alternative":"A","severity":"major|minor","what":"...","where":"file:line"}],"close_call":true|false,"why":"..."}. It must be valid JSON. End with three sentences.
