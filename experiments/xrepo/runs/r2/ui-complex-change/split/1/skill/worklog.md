# Work log: coherence review of 65cf215..HEAD

- **minor**: `ursus context` with all 22 touched or reached nodes printed 33 KB, over my tool's output limit. I first read the nodes through the graph diff, and read the whole brief from the saved file at the end. Wanted: a brief limited to what changed since a base commit.
- **minor**: skill step 3, before/after check. `actionSelectSimilar.test.tsx` imports a new export, so at the base most tests fail on `undefined`. As the skill says, that shows nothing. Only the dialog and entry-point files gave a usable result; for the rest I relied on mutations.
- **minor**: "a mutation check for each property the node states" is a lot of manual work for a whole feature and there is no tool for it. I wrote a throwaway script. Some survivors were equivalent mutants (label filter on candidates, capture mode of a no-op run); the skill does not say how to treat those. I left them out of the findings.
- **minor**: graph format. DOM-SIM-MATCH and DEC-SIM-SELECT still have a verification written as one prose string ("Add test ... and run `...`"), mixing command and asserts, so both had to be picked out by eye. `check` and `lint` accept it silently.
- **minor**: the skill has no kind or place for a gap that predates the range (colour case rule in DOM-SIM-MATCH, unchanged code). I reported it as a note, not a finding.
