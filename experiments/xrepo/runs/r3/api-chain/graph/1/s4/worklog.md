# Work log

- minor: `bun run export` in packages/react-email failed (`email: command not found`). MAIL-01 says to run `bun install` first, but that rule sits in a node about another mail; I wanted it in a general place. Ran `bun install`, then the export worked.
- minor: `ursus affected --since HEAD` listed about 50 nodes as "bound by a changed rule" after small wording edits to repo-wide policies (POL-ARCHIVE, POL-NEWAPI) and the new POL-DAYS. I wanted to see which of them the edit could matter to. Checked by rule instead of node by node.
- minor (guess): the request does not say who may change assignee/due date. DOM-ACCESS answered it for "who is in charge" (owner only); I applied the same to the due date.
- minor (guess): "their account goes" read as deletion, not deactivation (POL-HISTORY says deactivation changes no item).
- minor: temporary helper scripts went to /tmp, outside the project directory; removed afterwards.
