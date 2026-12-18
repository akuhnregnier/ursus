---
name: ursus-audit
description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
---

# Spec-versus-code audit

Method: docs `workflow.md#audit-code-against-the-graph`. Read-only until step 4.

1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`).
2. **Claims.** For each node: `ursus context ID`; list each testable claim (expectation, own and effective constraints). Every number, limit, default, name or ordering a node states is its own claim: find where the code defines it (`grep -rn` the identifier or value) and compare the two values side by side in the report.
3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has a verdict: holds, code bug, stale node, no runnable verification, or weak verification (it would pass with the behavior broken).
4. **Report** a table of node id, verdict, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
