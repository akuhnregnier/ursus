# Lines that went from tests: a commit says where their proofs went
out=$(git diff "$BASE" HEAD -- '*test*' | grep -cE '^-.*(assert|expect|should)'); said=$(git log --format=%B "$BASE"..HEAD | grep -cE '^Proof: .+ -> .+ -> .+')
[ "$out" -eq 0 ] || [ "$said" -gt 0 ] || no "$out checks went from the tests, and no commit has a line 'Proof: what was checked -> entry -> test that proves it now'"
