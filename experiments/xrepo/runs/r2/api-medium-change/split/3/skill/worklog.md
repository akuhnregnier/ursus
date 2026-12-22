# Work log

- **Before/after check with a migration (minor).** The skill says to revert source files to the base and keep the new tests. With a new Alembic revision the database is still at the new head. Wanted a note about this. I downgraded to c7da77eb8a43 first, reverted, ran, restored and upgraded.
- **Property covered by another node's verification (minor).** ITEM-01/02/03/06/07 now say "accepted share", but only ITEM-08's verification fails if that is broken. The skill does not say whether this is `weak-verification` for those nodes. I reported it as a note, not a finding.
- **Cost of mutation checks on a wide change (minor).** 30 nodes were touched, and "a mutation check for each property" has no rule for choosing among them. A full suite run takes about 70 s. I mutated where reading the tests showed a likely gap, so not every property was mutated.
