The instructions in `spec/README.md` have a new section "Seams between the parts". Write `spec/technical/seams.md` by it, from the spec as it stands and from the code under `mealie/`.

Look for what parts take for granted about each other: what happens elsewhere when something is removed, changed, moved, made private or expires; whose data somebody may see; what counts where; what has to be announced; by what one part names a thing of another. Put the promises first whose breaking would do the most harm in another part. At most 30 entries and 20 KB. Every entry has to be true for the code as it is: look it up. If code and spec disagree, leave the promise out and tell me at the end.

Change nothing else. Nothing has to be built and no tests have to be run. `sh ci/check-spec.sh main` is what CI runs for the spec. Commit your work on this branch.
