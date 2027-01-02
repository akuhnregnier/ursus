---
name: ursus-sync
description: Bring code and spec (spec/) together again after only one of them was changed, in either direction, or after the owner answered spec/open.md. Use when the spec was edited and the code has to follow, when code was changed without the spec, or when the spec check in CI says that one side is missing.
---

# Bring code and spec together

The spec stands in `spec/`, unless the project's instructions for agents name another folder.

1. **Find where they last agreed.** That is the commit the user names, else the point where this branch left the main branch; edits that aren't committed yet count too. `git log -p BASE..HEAD` and `git diff` show what moved since.
2. **Follow `spec/README.md`,** "Code and spec belong together". It says which side leads and what goes to the owner. If the owner has answered `open.md`, carry the answers out and delete it.
3. **Build** by the repository's own conventions, with the kind of verification that each new or changed entry names.
4. **Review the result** as the README says under "How a change is reviewed", and run the tests, the repository's own checks and `ci/check-spec.sh`.
5. **Tell the owner** the lines that the README asks for.
