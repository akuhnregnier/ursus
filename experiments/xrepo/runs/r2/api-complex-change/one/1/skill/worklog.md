# Work log

1. (minor) Skill step 3, before/after check. Tried: revert the source files to the base and keep the new tests. The test
   module imports the new model, so a full revert only gives an import error, which the skill says shows nothing.
   Wanted: guidance for this case. Did: reverted only repository, controller and schema files and kept the model.
2. (minor) `ursus context` prints a superseded decision (DEC-MPCOPY-SLOTS) like an active one, with no mark. It reads as
   contradicting DEC-MPCOPY-MEALS until you open the successor's JSON and find the `supersedes` link. Wanted: a
   "superseded by" line. Did: checked the JSON.
