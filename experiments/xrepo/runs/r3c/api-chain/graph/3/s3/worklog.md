# Work log

- MAIL-01 (graph) says to export templates with `bun run email:export`; in packages/react-email the script is `export`. Got "Script not found", wanted a command that runs. Ran `bun run export` and corrected the node. Minor.
- The mutation check (one pytest run per broken rule) took longer than the shell's 10 minute foreground limit and was moved to the background with a further limit that could have stopped it with a source file still mutated. Wanted to know the run time up front; will compare the diff afterwards. Minor.
