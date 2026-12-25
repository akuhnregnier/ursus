# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, nodes outside the root feature, components).

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it has `asserts` that no test it runs covers;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
- its expected value comes from the code under test (a limit imported from the module that implements it): changing the value changes both sides. Write the value out;
- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing. Where reading the test leaves a doubt, check it this way (a mutation check): the test must fail because of that change, not because of a busy port or a type error. Then restore the code. Every such check costs a test run, so about five per change, among the properties that the change adds or alters, are enough.

**Before the code exists** there is nothing to run. Then `command` names the test to be written and `asserts` one entry for each property the node states; a stated property without one is a gap.

Prefer one targeted test that asserts the outcome, with a name that cannot silently drift from the node.

## 3. State once

Cross-cutting rules are one policy or decision attached with `constrains` and propagated, not copied into each behavior. Duplicated constraint text is a smell. *Support:* [propagation](constraints.md). *Heuristic:* near-duplicate text.

**A rule says whom it binds, including what comes later.** "Whatever is added from now on" is part of the rule. A closed list of what exists today does not decide the next case, and an exception named by a reusable thing (a message, a component) lets that thing spread. Name the place that is excepted.

**What must hold, not how the code does it.** Every later reader of a node reads all of its text, also when the code has long existed. Function signatures, file paths, library calls and build steps are in the code, or belong into the task or commit message of the one change they are for. The test: if someone renamed a helper or moved a file and nobody could notice from outside, would the node be wrong? Then it says too much. Two things stay: what others rely on (an address, a field, a format, the one function that everything has to go through), and a choice that must not be undone, with its reason. *Heuristic.*

- too much: "app/utils.py gets generate_mail(*, to, title) -> Mail; escape both with html.escape() and export the template with `bun run export`."
- enough: "Title and name are user input: they appear escaped in the mail."

## 4. Decisions only where implementers would diverge

Add a `decision` node when two implementers could pick dangerously different options (storage engine, layering, API style), and give the rationale (required, at least 10 characters). Do not record choices nobody could make differently. Record rejected options in `metadata.rejected_alternatives` instead of new nodes.

## 5. Forward links only, derived inverses

Store each link once, in the source. Do not hand-maintain "contained by" lists or `graph.index.json`. *Enforced:* the schema has no inverse edge fields.

## 6. No stored status

Draft and approved come from version control. No status, date or progress fields in nodes.

The same goes for text that is only true for a while: what the code did before, what a developer has to do now, what "does not exist yet". It stays behind as a false statement, and in `constraints` as a false rule. Say what holds once the work is done; the rest belongs in the commit message. *Heuristic:* read each text as if the change were a year old.

## 7. Everything reachable and attached

Each behavior should sit in a feature (`contains`); each rule should constrain something. A node with no edges at all is an `orphan` error in `check` (except in a one-node graph). Separate small islands are reported by `ursus lint` (components).

## 8. Dependencies are real

`depends_on` expresses "cannot work or be built without", not "related to". Keep it acyclic and layered: features depend on layers, layers on foundations, never the other way round ([rules](edge-types.md#checks-on-depends_on)).

## 9. Pins track what they derive from

A node derived from an artifact or another node carries a pin; a stale or missing pin is surfaced by the checker (`--strict` for the latter).

## Checklist for a reviewer

- [ ] Every new node is needed: removing it would let an implementation diverge or a check disappear.
- [ ] Every behavior has a runnable verification that is not weak (it fails if the behavior breaks).
- [ ] No rule is stated twice; shared rules are constrainers on a grouping node. A behavior that `implements` a domain node may restate the domain invariant it makes testable (with its own verification); that is not a second statement of the rule.
- [ ] A rule decides the next case too: no closed list of what exists where the person meant everything to come.
- [ ] Each decision has a rationale and does not compete with another active decision that reaches the same nodes; if it does, one supersedes the other.
- [ ] No text describes code that could change unnoticed from outside (signatures, file paths, build steps).
- [ ] No text is an instruction for one change or describes a state that has passed ("today", "not yet", "remove the ...").
- [ ] `check --strict` passes.
