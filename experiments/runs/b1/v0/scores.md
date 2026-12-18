# b1 v0 (vanilla ursus-review, sonnet) scores
| case | expected | verdict | seeded found | extras (valid?) |
|---|---|---|---|---|
| b06 | clean | clean | n/a | 2 non-blocking notes (ok) |
| b05 | non-atomic+ambiguous | findings | both | weak-verif of PANELS-05 (valid), dup w/ PANELS-01 (plausible), missing links (dubious) |
| b04 | conflict+rationale | findings | both | weak verification (valid), L-CORE drift (valid); did not run affected |
| b02 | weak-verif x2 | findings | both (filter matches nothing; bare grep) | FILTER-07 near-dup of FILTER-02 (valid) |
| b01 | duplicate | findings | yes (DEPTH-02 dup of DEPTH-01) | weak verif (valid), vocab mismatch (valid) |
| b03 | rule-restated | findings | yes (all 3 + POL-A11Y-01) | verifs match no test (valid), missing depends_on (dubious), ordering nit |
Summary: 6/6 verdicts, 8/8 seeded defects, 0 false verdicts. ~68k tokens/run, ~20s. Cases too easy for sonnet.
