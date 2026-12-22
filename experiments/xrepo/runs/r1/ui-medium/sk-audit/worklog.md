# Work log: ursus-audit of the whole graph

1. **Verdict list is single-valued (minor).** Skill step 3 gives each node one of: holds, code bug, stale node, no runnable verification, weak verification. A node often is "code holds" and "verification weak" at once. Wanted two fields (code verdict, verification verdict). Did: reported two columns.
2. **Scope "behaviors" vs "whole graph" (minor).** Skill step 1 and workflow.md speak of behaviors only; the task said whole graph (17 nodes: also domains, API contracts, decision, policy, feature). No guidance on what a verdict on those means. Did: audited their claims too.
3. **"Weak verification" has no method (minor).** The skill asks whether a check would pass with the behavior broken but does not say how to find out, while step 4 calls the audit read-only until then. Did: temporary mutations, each reverted with `git checkout`.
4. **No verdict for flaky verification (minor).** One verification passes or times out from run to run. Did: reported it as a note on the node.
