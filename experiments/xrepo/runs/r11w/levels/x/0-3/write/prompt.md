The files in `docs/spec/` describe a product; `README.md` there says how they are arranged. Most of them only have rules so far. The owner wants the user stories to stand there as well.

Write them for `product/cooking/recipes/importing`, `product/cooking/recipes/recipe-basics`, `product/cooking/recipes/general.md`. For each file whose name isn't `general.md` write six, for each `general.md` two more than it has, about needs that span its subjects.

- One sentence each: "As a <who> I want <what>, so that <what for>."
- Tell the need of a person in their life with the product, not the rule in other words: no paths, fields, numbers or names of buttons. The rules of that file have to serve it.
- Vary who speaks as it fits: cook, shopper, parent, teenager, guest, somebody new to the household, flatmate, grandparent, administrator, somebody who connects another system, and so on.
- No two stories say the same.

Don't change any file. Write `/work/handoff/stories.json`: {"<path below docs/spec/product/>": ["As a ...", ...], ...}
