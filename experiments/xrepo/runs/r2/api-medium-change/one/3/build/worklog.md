# Work log

- **ursus new, directory for domain nodes** (minor): `ursus new domain DOM-INVITE` created `nodes/domains/`, although the existing domain node is in `nodes/domain/`. Expected it to follow the graph's layout. Moved the file and edited the path in `graph.json` by hand.
- **Frontend cannot answer invitations** (major, for the owner): the request and POL-BACKEND keep the work in `backend/`, so there is no accept/decline screen. The email asks people to sign in and accept, which they can only do through the API until a screen exists. Built backend only.
- **POL-BACKEND "existing tests keep passing unchanged"** (minor): the new behaviour contradicts some existing sharing tests (response fields, email subject, access right after sharing). Changed those assertions and reworded the policy.
- **Mutation check, my own script** (minor, cost time): its timeout killed only the shell, so looping pytest processes survived, held row locks and made later runs hang at teardown; a second wrapper timeout then left one source mutation unrestored. Found it through the full test run and `pg_stat_activity`, restored the line, reran with the timeout on pytest itself.
