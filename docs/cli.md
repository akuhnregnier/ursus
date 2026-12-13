# CLI reference

!!! warning "TODO: not yet written"
    This page is a stub. The CLI reference (`~/wiki/ursus-cli-reference.md`) did not exist when these docs were written. It is filled in once the `ursus` CLI (slice U1) lands. Nothing below is verified against the implementation.

## What is known now

The schema and integrity checks that `ursus check` runs come from sgui's `sgui check`, which has this verified interface:

```text
sgui check [--graph <GRAPH>] [--strict]
  --graph   graph.json, its directory, or a repo root holding specgraph/   [default: .]
  --strict  missing derived_from pins are errors, not warnings
exit 0 = ok, 1 = findings, 2 = input unreadable
```

## Planned commands (from the project plan, names may change)

`check [--strict]`, `show ID`, `search`, `context ID`, `new node`, `link`, `unlink`, `fmt`/`pin`, `stats`, `lint`.
