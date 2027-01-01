## Seams between the parts

A seam is where parts of the product meet. `technical/seams.md` says what one part may rely on in another, so that a part can be changed without knowing the inside of the others.

- Every entry is a constraint that states one promise in its heading, such as "A deleted list is gone for everybody at once". Its first line says who meets there: `Between: lists -> reminders, statistics`. On the left stands the part that keeps the promise, on the right the parts that rely on it, by the names of their folders or files in `product/`, or `all`.
- Then it says what is promised: what crosses, when, and what happens if it fails or goes away. If somebody could take something for granted that isn't so, add a line `Not promised: ...`.
- Only what crosses stands here. What a part does inside stands with that part, and where a rule says it already, link to it.
- **Before you start,** read every entry in which your part stands, on either side. Those on the left you have to keep, for every part on the right. Of what those on the right promise you, you need no more than the entry says.
- **What no seam says about your part, you may change inside it** as its own rules allow. Rely on nothing in another part that isn't promised: add the promise, which the owner reads, and keep it on that side too.
- If a change adds a new state, a new way in or a new kind of thing to a part, go through every promise on its left side once: does it hold for that as well, in each of the parts on the right?
- It is verified at the seam itself: by a test that asks the part on the left for the promise, and that a change of one part on the right can't take away.

