# Node types

There are 14 node types: two **grouping** types, **behavior**, and eleven **contract-shaped** types. Four of the contract-shaped types (`decision`, `domain`, `policy`, `foundation`) are the core ones; the others are extensions.

All node schemas set `additionalProperties: false`: a field that is not listed for a type is an error.

## Fields common to every node

| Field | Rule |
|---|---|
| `$schema` | optional; when present exactly `https://ursus.invalid/schemas/node.schema.json` |
| `id` | required, see [identifiers](concepts.md#identifiers) |
| `type` | required, one of the 14 types |
| `title` | required, 3 to 140 characters (grouping and behavior: at most 100) |
| `links` | optional object of [edge lists](edge-types.md) |
| `metadata` | optional, informative: `rationale`, `notes`, `owner`, `tags[]`, `rejected_alternatives[]` (each `{title >= 3 chars, reason >= 10 chars}`) |

## Summary matrix

Required fields per kind (`R` required, `o` optional, `-` forbidden).

| Kind | `description` | `expectation` | `statement` | `verification` | `constraints` | `pins` |
|---|---|---|---|---|---|---|
| grouping (`feature`, `layer`) | R | - | - | - | - | - |
| `behavior` | - | R | - | R (array, 1+, no strings) | o | - |
| contract-shaped (all others) | - | - | R | R (array, 1+) | o | o |

Plus: `decision` requires `category` and `metadata.rationale`; `policy` requires `severity`; `artifact` requires `artifact`. These three fields are forbidden on every other type.

## Grouping nodes

Non-normative containers. They organise the graph and are the targets that carry [propagation](constraints.md).

=== "feature"

    Vertical grouping: a user-visible capability. Contains behaviors (and other groupings).

    - requires `description`; id at most 20 characters
    - no `expectation`, `statement`, `category`, `severity`, `constraints`, `verification`, `pins`, `artifact`

=== "layer"

    Horizontal grouping shared by many features: platform, data, UI kit. Layers are special for propagation, see [Layers and foundations](layers.md).

    - same field rules as `feature`
    - a layer must not `depends_on` a feature (`layer_depends_feature`)

## behavior

One trigger, one behavior, one outcome.

- requires `expectation` (at least 10 characters) and `verification` (a non-empty array of structured [checks](#verification-entries); plain strings are not allowed)
- optional `constraints` (array of non-empty strings), `links`, `metadata`
- forbidden: `description`, `statement`, `category`, `severity`, `pins`, `artifact`

```json
{
  "id": "TODO-02",
  "type": "behavior",
  "title": "Complete Todo Item",
  "expectation": "When the user clicks the checkbox of an item, the item is marked as complete.",
  "constraints": ["Completed items remain in the list"],
  "verification": [
    {
      "command": "npm test -- --grep TODO-02",
      "asserts": ["the item is shown as complete", "it is still in the list"]
    }
  ],
  "links": { "depends_on": ["TODO-01"] }
}
```

## Contract-shaped nodes

All require `statement` (at least 1 character) and `verification`, a non-empty array of checks (see [verification entries](#verification-entries)). `description` and `expectation` are forbidden. Optional: `constraints`, `pins`, `links`, `metadata`.

### Core types

| Type | Purpose | Extra rule |
|---|---|---|
| `decision` | A technical choice that two implementers could otherwise make differently. | `category` required: `architecture`, `stack`, `pattern` or `interface`. `metadata.rationale` required, at least 10 characters. |
| `domain` | A domain concept and its invariants. | none |
| `policy` | A cross-cutting rule (security, accessibility, performance). | `severity` required: `hard` or `soft`. |
| `foundation` | Repository scaffolding that must exist before features. | Dependency limits, see [Layers and foundations](layers.md#foundations). |

### Extension types

`design_token`, `ui_contract`, `api_contract`, `data_model`, `equivalence_contract`, `pipeline`, and `artifact`. They have the contract-shaped shape and no extra fields, except:

| Type | Extra rule |
|---|---|
| `artifact` | `artifact` object required: `sha256` (64 hex characters), optional `source` and `format`. Used as a pinnable source, see [Pinned artifacts](examples/pins.md). |

Typical use seen in the example graphs: `api_contract` with an `http` check, `design_token` with an `observation` check, `pipeline` for CI stages linked by `depends_on`, `equivalence_contract` linked to pipelines by `verified_by`.

## Verification entries

A `verification` is an array of checks. A check is an object; on contract-shaped nodes it may also be a non-empty string (a command or description).

- `command` holds only what to run, so that it can be copied and run as it stands.
- `asserts` (optional, on every kind) lists what the check must prove, one property per entry. The check has to fail when such a property is broken. This is where the author tells the implementer what a test that does not exist yet must cover, and where a reviewer sees which stated properties are covered.
- `kind` selects the fields; without it the check is a `command`.


| `kind` | Required fields | Optional |
|---|---|---|
| `command` (default) | `command` | `cwd`, `env`, `timeoutSeconds` (1 to 3600) |
| `http` | `method` (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), `url`, `expectStatus` (100 to 599) | |
| `manual` | `steps` (non-empty array of strings) | `expected` |
| `observation` | `description` | |
| `policy` | `ruleId` | |

!!! warning "Not checked by the schema"
    Verification quality is not checked by tooling: reviewers judge that a verification is not weak ([minimalism](minimalism.md#2-executable-verification)).

    The format documentation asks that a `foundation`'s verification be self-contained shell commands. Neither the schema nor the integrity checker verifies this, and nothing runs the commands: verification text is data for people and agents.

### Convert a graph that has verification strings

A behavior's `verification` used to be one string. `check` now reports it as a `schema` error. From the graph directory:

```bash
grep -rl '"type": "behavior"' nodes | while read -r f; do
  jq 'if (.verification | type) == "string" then .verification = [{command: .verification}] else . end' "$f" > "$f.new" && mv "$f.new" "$f"
done
```

Then run `ursus fmt`, and `ursus pin` if behaviors are pinned. Where a string also said what the test must assert, move that part into `asserts` by hand.

## Constraints field

`constraints` is an array of non-empty strings, allowed on behavior and contract-shaped nodes. These strings apply to that node only; they are not inherited by contained nodes. To make a rule apply to a whole subtree, put it in a node and use `constrains`; see [Constraints and propagation](constraints.md).
