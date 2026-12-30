Decide: should a copy of a public cookbook be public? The code now makes it public; the rules say it is not. I changed neither code nor record.
Broken rules: "Nothing becomes public by itself" and "A cookbook of the group can be copied into one's own household" ("It is not public").
Effect: if group and household are not private, visitors see the copy, with its name, description and public recipes, although nobody made it public.
It came with commit 2c5d4c0f64, "Simplify building a cookbook copy", which does not say that either rule goes; it also changed the test to expect this.
If the rules stand (my recommendation): copies must start not public again and the test must expect that; copies made public meanwhile stay so until changed.
If public copies are meant: both entries have to change, including whether "Nothing becomes public by itself" gets an exception for cookbook copies or goes.
No new decisions were written into the record.
