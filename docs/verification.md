# Verification

Every rule and every constraint ends with a line that says what kind of verification it takes:

```markdown
### Guests only read

A guest sees recipes and the meal plan of the household, and changes nothing.

Verified by: integration test
```

## The six kinds

| Kind | Use it when | Example |
|---|---|---|
| Unit test | one piece of logic decides it | totals are exact to the cent |
| Integration test | several parts have to work together, such as the API and the database | a guest can't change a recipe |
| End-to-end test | it only shows when the product is used as a user would | a ticked-off item disappears from the list |
| Measurement | it is about a number: time, size, load | a list shows its items within a second |
| Static check | it is seen without running the product | no dependency has a forbidden licence |
| Manual check | none of the others can show it, or only with far too much effort | the page looks calm on a phone |

**Take the cheapest kind that would really notice the fault.** That a button is hidden doesn't prove that a guest can't change a recipe. If a rule takes several kinds, separate them with commas.

**A manual check is the last resort.** It says why, and what to look at:

```markdown
Verified by: manual check (taste): the page looks calm on a phone
```

Comparing screenshots is no manual check, even though it is about looks: a machine can do it as an end-to-end test.

Goals and decisions have no such line. Goals are met through rules, and a decision gives its reason instead.

## Why no test is named

Names of tests, files and commands change while the rule stays, and the spec would have to follow each time. A name also shows only that a test exists, not that it proves the rule.

In our trials with agents, names protected only the tests that stood on the list: none of 24 listed proofs was lost, but 5 of 12 that we had left off the lists to see what happens.

## When a test goes

One test often proves several rules, some of them in quite another part of the product. So before an agent deletes or rewrites a test, it writes down what each assertion proves, searches the spec for those rules, and makes sure that another test still proves them.

A rewritten check can also look right and never fail. The review therefore switches off the behaviour behind each check that was moved or rewritten, in a throwaway copy, and sees a test fail.

## Who looks after it

- **CI** checks that the line is there, that it uses one of the six kinds, and that a manual check gives its reason.
- **The agent** chooses the kind for a new rule, unless you named one. It writes what is missing, and looks in its review whether the test would fail if the rule were broken.
- **You** are asked before an existing rule gets a weaker kind or a manual check. You are told about a change to an equally strong or stronger kind, and about every manual check of a new rule, with what to look at and where.

If the test that a line names is missing, the code has a gap, and the line stays as it is.
