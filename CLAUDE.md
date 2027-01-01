# ursus: the spec of a product as markdown beside its code

Before you change anything, read `spec/README.md`: it says what the product has to do and how code and spec are kept together.

## Map
- `template/`: the product, which projects copy: `spec/README.md` (the page of instructions), `ci/` (the check, its markdown rules, an example workflow), `skills/` (three prompts).
- `spec/`: what ursus itself has to do. `spec/README.md` is a copy of `template/spec/README.md`; change both, CI compares them.
- `tests/check.sh`: every rule of the check.
- `docs/`: the site (MkDocs). It explains how to use ursus and repeats no rule of the spec in detail.

## Commands
- `sh tests/check.sh` (needs `lychee` and `markdownlint-cli2`). A new rule gets a case that is red with the fault and one that is green without it.
- `CODE=template sh template/ci/check-spec.sh origin/main`: the check on ursus itself. The product is markdown, so `template/` counts as its code.
- `uv run mkdocs build --strict`: the site.
