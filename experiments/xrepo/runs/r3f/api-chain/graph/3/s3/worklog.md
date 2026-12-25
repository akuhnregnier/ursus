# Work log

- minor (graph): POL-BACKEND is titled "for the sharing work" and reaches new features only when linked by hand; same for DEC-ACCESS. `ursus context --since HEAD --titles` showed the gap; I linked both to COMMENTS (and POL-BACKEND to NOTIFY).
- minor (guess): the request's privacy rule ("unless ... shared with them") meets MANAGE-01, which lets a superuser share any item with themselves and so gain access to its comments. I followed the request's wording and left sharing as it is; it needs the owner's decision.
- minor (repository): a first mutation script of mine stopped twice on patterns that `ruff format` had re-wrapped; fixed the patterns.
- minor (repository): mutating a migration's server default and running its migration test left my database with the wrong default, because the test re-applies the mutated revision on the way out. Downgraded and upgraded again.
