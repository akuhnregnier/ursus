## U2
- SIM-07: the brief says the command is absent with nothing selected and in view mode. It does not mention that the palette keeps the last used command listed under "Recently used" (disabled) when it is unavailable. Source: code (CommandPalette.tsx, `recentCommands`). Left that generic behaviour unchanged; the test checks absence before the command is first run.
