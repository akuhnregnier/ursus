You are a developer on the project in the current directory. The project keeps its product rules and decisions in a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). So far it covers only the meal plan. Write down one more area, as it is today: {AREA}

- Read the skill `.claude/skills/ursus-author/SKILL.md` first; its docs are in {DOCS}.
- Specify what the product does there and which rules and decisions hold, as far as the code and its tests show them. Invent no rules. The backend is enough. About 20 to 30 nodes; leave out what nobody would ask about.
- One feature node for the area directly below MEALIE, with features inside where that helps. Every new id starts with `{PREFIX}-` (rules `POL-{PREFIX}-`, decisions `DEC-{PREFIX}-`, domains `DOM-{PREFIX}-`). Others are writing down the other areas at the same time: keep to yours, and leave the text of existing nodes alone.
- Verifications name existing tests, by command, where there are any. Don't run the test suite; look the tests up.
- Change nothing but `specgraph/`. Nobody can answer questions.
- Work only inside this directory, apart from reading the docs. Commit the graph as one commit.

{ENV}

End with a short summary.
