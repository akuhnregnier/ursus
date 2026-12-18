# Pinned artifacts

A design token node derived from an external export. The export is an `artifact` node with a recorded sha256; the derived node pins that hash.

`nodes/artifacts/ART-TOKENS-01.json`:

```json
{
  "id": "ART-TOKENS-01",
  "type": "artifact",
  "title": "Design Token Export",
  "statement": "Pinned export of the design token source.",
  "verification": ["shasum -a 256 tokens.json"],
  "artifact": {
    "sha256": "1d7e4be31b4943bd1c7e86363e10be0ab15f59c1405656da4366cb99c1b9a337",
    "source": "figma://file/tokens",
    "format": "tokens-studio-json"
  }
}
```

`nodes/design_tokens/DT-PALETTE-01.json`:

```json
{
  "id": "DT-PALETTE-01",
  "type": "design_token",
  "title": "Palette",
  "statement": "Primary is tomato, consumed as a CSS custom property.",
  "verification": [{ "kind": "observation", "description": "No component hard-codes the primary colour" }],
  "pins": [
    { "id": "ART-TOKENS-01", "sha256": "1d7e4be31b4943bd1c7e86363e10be0ab15f59c1405656da4366cb99c1b9a337" }
  ],
  "links": { "derived_from": ["ART-TOKENS-01"] }
}
```

`check --strict` passes.

## Variants

| Change | Default mode | `--strict` |
|---|---|---|
| remove the `pins` entry (empty `pins`) | warning `pin_missing` | error `pin_missing` |
| pin `0000...0000` (64 zeros) | error `pin_mismatch` | error `pin_mismatch` |

For a source of type `artifact` the compared hash is `artifact.sha256`; for any other source it is the sha256 of its node file. When the source changes legitimately, update the pin in the dependent node: that edit is the review point.

!!! tip "Also pinnable"
    `graph.json` entries accept a `sha256` of the node file (`sha256_mismatch` on drift), and `manifest.lock.json` records the hash of `graph.json` and the artifacts of one manifestation.
