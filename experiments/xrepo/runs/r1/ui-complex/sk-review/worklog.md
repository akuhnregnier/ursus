# Work log: ursus-review of the SIM graph

- (minor) `git status` showed 754 modified files under `.pnpm-store/` before I changed anything. Wanted a clean tree to verify reverts against. Filtered that path out and compared the line count.
- (major) Checklist/docs ask to check that a verification is not weak by listing what it selects and by mutation or put-the-code-back checks. All of these need code and tests; this graph is spec only and the skill says nothing about that case. Wrote a temporary throwaway implementation plus tests from the verification prose, ran mutations, then removed them.
- (minor) The docs' advice to use one targeted test name does not guard much with Vitest: `-t 'no such test name'` skips everything and exits 0. So I could not propose "add -t" as a fix for whole-file commands. The docs could say how to handle tests that do not exist yet.
- (minor) The skill says a rule stated twice is blocking, and also "when unsure, it is a nit". Restatements across behavior, decision and domain nodes fall between the two; I had to judge which are normative.
- (minor) `ursus lint` reported 0 findings although DOM-SIM-MATCH both `constrains` SIM-01 and is `implements`-linked from it. Wanted a redundant-link hint; found it by reading.
