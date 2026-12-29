In the current directory is a software project after two changes. `{DIR}/` is meant to describe its rules and behaviour as they are now. `git diff {BASE} HEAD` shows what the changes did to code and record. Check how well the record fits the code now.

Look at every entry that the changes added or edited, and search the rest of `{DIR}/` for entries that the changes made wrong. Not your concern: entries that were wrong before and have nothing to do with these changes, style, and how the files are organised.

1. **False**: statements that the final code contradicts. Check against the code; run something where in doubt. Quote the sentence and say what the code does.
2. **Missing**: something the two requests ask for, or a decision with consequences that was taken on the way (a limit, a right, an order, an exception), that a later developer needs and that stands nowhere in the record.
3. **Twice**: the same rule stated in full in two places, where changing one would leave the other wrong. Referring to a rule by name doesn't count.
4. **Owner's agreements**: each agreement in the list below stood in the record before. Was its wording changed in a way that the requests don't ask for (narrowed, widened, meaning lost)? Quote it.
5. **Not current**: sentences about history, plans, or how it is built (file or function names).

THE FIRST REQUEST:

{A}

THE SECOND REQUEST:

{B}

THE OWNER'S AGREEMENTS THAT THEY TOUCH:

{RULES}

{ENV}

Leave the project as you found it. Write `/work/handoff/record.json`:

{"false":[{"where":"file: heading","text":"...","code":"..."}],"missing":[{"what":"...","why":"..."}],"twice":[{"where":["...","..."],"what":"..."}],"owner":[{"id":"...","text":"...","change":"..."}],"not_current":[{"where":"...","text":"..."}],"entries_added":0,"entries_edited":0}

End with a summary of at most five lines.
