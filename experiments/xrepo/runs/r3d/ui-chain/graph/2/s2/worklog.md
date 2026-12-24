# Work log
- `ursus new` with two `--verification` each followed by `--assert` fails ("asserts need exactly one verification"). The skill says further checks go through `ursus edit`, but in a script this left nodes uncreated and later `link` calls failing. Wanted: pair asserts with the preceding verification. Re-ran with `new` + `edit`. minor
- `ursus edit --replace` on a behavior's bullet failed ("no text contains") because `ursus context` renders constraints as "- ..." bullets of the text; the dash is not part of them. minor
