You are a developer on the project in the current directory. The project starts to keep its product rules and decisions in a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Write down the first area: the meal plan (`/api/households/mealplans` and what uses the plan elsewhere in the backend), as it is today.

- Read the skill `.claude/skills/ursus-author/SKILL.md` first; its docs are in {DOCS}.
- Specify what the product does and which rules and decisions hold for the meal plan as a whole, as far as the code, its tests and the text below show them. Invent no rules. Don't describe the whole codebase: what lies outside the meal plan belongs in the graph only where somebody who works on the meal plan has to respect it.
- Change nothing but `specgraph/`. Nobody can answer questions.
- Work only inside this directory, apart from reading the docs. Commit the graph as one commit.

{ENV}

End with a short summary.

THE REQUEST THAT THE LAST ADDITION WAS BUILT FROM:

{REQUEST}
