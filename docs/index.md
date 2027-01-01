# ursus

ursus keeps the spec of a product as plain markdown files beside its code.

- **You** read and edit short texts about what the product does. You don't have to read code.
- **Agents** read the spec before they change something, and change code and spec together.
- **CI** checks what a machine can check: that links lead somewhere, that files stay small, and that code and spec don't change without each other.

There is no command line to install, no server, and nothing in your code that points to the spec.

## What a spec looks like

```text
spec/
  README.md      how the files work, for agents and people
  glossary.md    optional: words with a meaning of their own
  open.md        only while there are questions for you
  product/       what the product does, and for whom
  technical/     what every way of building it has to respect, and why it is built as it is
```

Every statement stands on one of four levels:

| Level | Says | Example |
|---|---|---|
| Goal | who wants what, and what for | As a cook I want to see what is missing at home, so that I buy nothing twice. |
| Rule | what the product does | A list shows its items within a second. |
| Constraint | what every way of building it has to respect | It runs on one small server without internet. |
| Decision | how it is built, and why | Prices are stored as whole cents. Reason: sums of fractions were off by one. |

You decide about goals, rules and constraints. Whoever builds decides about decisions.

An entry is a heading and a few sentences:

```markdown
### Guests only read

A guest sees recipes and the meal plan of the household, and changes nothing.

Verified by: integration test
```

The spec says what holds now. What is new or gone shows in git, and that is what you read in a pull request.

## Where to go on

- [Get started](start.md): bring ursus into a project.
- [Everyday work](work.md): change something, read a change, and keep both sides true.
- [Verification](verification.md): how a rule says what kind of test it takes.
- [The page of instructions](https://github.com/akuhnregnier/ursus/blob/main/template/spec/README.md): what agents are told, in full.
