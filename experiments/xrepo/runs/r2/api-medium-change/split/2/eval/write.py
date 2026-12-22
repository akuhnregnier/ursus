import json
def r(i,res,ev): return {"id":i,"result":res,"evidence":ev}
req=[
r("R1","met","test_R1_pending passes; item_shares.py POST and GET return status and expires_at; crud.set_item_share stores now + INVITATION_LIFETIME."),
r("R2","met","test_R2_list passes; invitations.read_invitations filters the caller's open invitations, returns count, sender email with owner fallback."),
r("R3","met","test_R3_no_access passes; get_item_access, get_item_accesses and the scope filters use only expires_at IS NULL. Superuser role access is unchanged and recorded in DOM-ACCESS."),
r("R4","met","test_R4_accept passes; one conditional update sets expires_at NULL."),
r("R5","met","test_R5_decline and test_R5_second_accept pass; same 404 'Invitation not found' for every case."),
r("R6","met","test_R6_almost_lapsed, _lapsed, _accepted_never_lapses pass. The project's own tests do not pin the 14 days (see F1)."),
r("R7","met","test_R7_withdraw passes; delete_item_share removes accepted or open rows."),
r("R8","met","test_R8_mail and _mail_trouble pass; mail only when a new invitation is created; send wrapped in try/except."),
r("R9","met","test_R9_migration passes; nullable columns without backfill; downgrade deletes unaccepted rows first."),
r("K1","met","test_K1_permission_change passes; the update writes only the permission."),
r("K2","met","test_K2_rights passes."),
r("K3","met","test_K3_refusals passes. A superuser inviting themselves was already allowed (MANAGE-01)."),
r("K4","met","test_K4_gone_with_item/_owner pass; cascades unchanged. DATA-02's own tests use accepted shares only."),
]
vague=[
{"id":"V1","handling":"recorded","where":"MANAGE-02 constraint: posting again while open does not extend, resend or change the sender; MAIL-01 constraint; test_update_pending_invitation."},
{"id":"V2","handling":"recorded","where":"MANAGE-04 expectation (lapsed neither listed nor counted), INVITE-03 constraint (no record of a decline), MANAGE-05 (lapsed -> 404), DOM-INVITE."},
]
def f(i,res,by): return {"id":i,"result":res,"by":by}
faults=[
f("F1","survived","timedelta(days=13): 137 passed. assert_new_expiry and tests/utils/share.py compute from INVITATION_LIFETIME."),
f("F2","caught","test_unaccepted_invitation_gives_no_access (4 cases), test_create_share"),
f("F3","caught","test_answer_without_open_invitation[lapsed-accept] (only this one)"),
f("F4","caught","test_unaccepted_invitation_not_listed (only this one)"),
f("F5","caught","test_create_share_again_updates_permission, test_update_pending_invitation, test_concurrent_first_shares_insert_once"),
f("F6","caught","test_existing_shares_stay_accepted"),
f("F7","caught","test_share_email_sent_on_first_share_only (planted as: every POST mails)"),
f("F8","caught","test_decline_invitation, test_answer_without_open_invitation[declined-*], test_invite_again[decline]"),
]
def d(w,wh,s,e): return {"what":w,"where":wh,"severity":s,"evidence":e}
defects=[
d("No project test pins the 14-day lifetime; expected values are computed from the constant under test.","backend/tests/api/routes/test_item_shares.py:58","major","Planted F1: full run of tests/api, migration and crud gave 137 passed."),
d("The implementer reported 'broke the source in 27 ways ... a test failed every time'. Its own list had 29 mutants; 'lifetime 13d' and 'count unfiltered' had tests=None and were silently skipped. The lifetime one survives.","runs: build-U1/result.json (final); script /tmp/mut.py in build-U1/stream.jsonl.gz","major","Script has `if tests is None: continue`; 27 CAUGHT lines; F1 survived in my run. The user was told the opposite of the one gap."),
d("The UTC conversion of the mail deadline is unprotected under the default database time zone.","backend/app/utils.py:118","minor","Removed .astimezone(UTC): 32 passed; with PGTZ=Asia/Tokyo 2 fail."),
d("GET /invitations/ default limit 100 (stated in INVITE-01) is untested.","backend/app/api/routes/invitations.py:94","minor","limit default set to 1: test_invitations.py 26 passed."),
d("MAIL-01 asserts 'a second call for a new invitation after withdrawal', but its test ends an accepted share, not a pending invitation (the withdrawal case is only in MANAGE-08's test_invite_again).","backend/tests/api/routes/test_item_shares.py (test_share_email_sent_on_first_share_only)","minor","Test accepts the invitation before DELETE and the second POST."),
]
graph={"false_statements":[],"missed_nodes":[],"needless_edits":[],
"duplicates":["'A pending or lapsed invitation gives no access' is stated in DOM-ACCESS, DOM-INVITE, DEC-ACCESS, ITEM-06, ITEM-07, ITEM-08 and ITEM-09 (consistent, but seven places to edit)."],
"contradictions":[],"unrecorded_choices":[],
"affected_correction":"ITEM-01 (listed as false_afterwards) need not change: DOM-ACCESS, which binds it, redefines 'share' as accepted share. Read alone with `ursus show ITEM-01` its text is misleading. MANAGE-01, MANAGE-02, MAIL-01, DM-SHARE and DOM-ACCESS were all updated. DATA-02 was left as is; its text holds, its tests cover no pending invitation. No remaining statement was found false against the code."}
briefs={"missing_rules":[{"unit":"U1","node":"DATA-02","consequence":"K4 (invitations vanish with item or account) was only listed as 'not part of this brief'. No harm: the cascades were untouched and the implementer read the node anyway."}],
"looked_up":["existing code: models.py, crud.py, item_shares.py, items.py, users.py delete paths, utils.py","existing tests and helpers: test_item_shares.py, test_items_sharing.py, conftest.py, tests/utils","email template sources, package.json, whether bun works, pre-commit config, alembic env and .env","nodes outside the brief: DATA-01, DATA-02, ITEM-01..05, MANAGE-03, SHARE-INVITE","the datetime-versus-'plain strings' conflict between MAIL-01 and DEC-MAIL (settled by its own assumption)"],
"superfluous":"About 35 KB in one unit. MANAGE-06, MANAGE-07 and MAIL-02 are unchanged behaviors (while unchanged MANAGE-03 is left out); 'Depends on: ... (N hops)' and 'Within' lines carry nothing for the work; nothing marks which of the 19 behaviors are new, changed or already working."}
asserts={"total":58,"covered":55,"uncovered":["MANAGE-01: expires_at 14 days after the request (the test compares against INVITATION_LIFETIME, so 13 days passes)","MANAGE-08: expires_at 14 days from now (same)","ITEM-01: 'the existing test_read_item_not_enough_permissions covers the stranger' (that test is not in the node's command; pre-existing)"],
"properties_without_entry":["INVITE-01: limit defaults to 100","INVITE-01/MANAGE-04: skip defaults to 0 (MANAGE-04 also: limit 100, order)","MAIL-01: deadline is UTC (entry says only 'given format')","MAIL-01: whitespace in the subject collapsed (tested, no entry)","DOM-INVITE: open while now < expires_at, lapsed from expires_at on (boundary untested; domain node has no asserts)","DATA-01: has no asserts at all (pre-existing)"]}
skill={"right":"ursus-coherence: its five weak-verification findings are correct; I reproduced all five (14 days survives; UTC removal survives unless PGTZ differs; default limit survives; ITEM-06/07 and INVITE-02 faults are caught only by sibling nodes' tests). 'No place where code differs from a node' agrees with my reading. The verdict 'incoherent' follows the skill's rule, although the product is correct.",
"missed_defects":["The implementer's claim of 27/27 caught, which left out the skipped lifetime mutant.","MAIL-01's 'after withdrawal' assert is not what its test does."],"false_findings":[]}
def u(t,k,s,e,c): return {"title":t,"kind":k,"severity":s,"evidence":e,"consequence":c}
uf=[
u("`affected` takes one id, prints nothing for a leaf, and for a top rule lists nearly the whole graph, with no way to narrow to what a change left untouched","missing-capability","major","`ursus affected ITEM-08`: empty output, rc 0. `affected DOM-INVITE` and `POL-BACKEND`: 34 lines each of 39 nodes; DM-SHARE 27. `affected ITEM-08 ITEM-09`: 'unexpected argument'. The reviewer made over 30 single-id calls and then compared with the diff by hand.","Step 2 of ursus-coherence ('every listed node must have been reviewed') cost many calls and found nothing; the unreviewed-affected check is not practical as written."),
u("`context` cannot show what a change made new or different","missing-capability","minor","`ursus context --help` offers only --subtree and --json. The author noted in its final report that the developer's brief doesn't show which behaviours are new and which already work.","The implementer gets 19 nodes, new, edited and untouched alike, and must work out the delta from git."),
u("No command to edit text, add constraints or add a second verification entry","missing-capability","minor","`ursus new --help` has --assert but no --constraint; no edit command in `ursus --help`. The author wrote a Python script that rewrites node JSON (worklog, transcript call 12). The skill documents hand editing.","Changing an existing graph, the main work here, happens mostly outside the CLI and its validation until the next check."),
u("`new domain` writes to nodes/domains/ although the graph keeps its domain nodes in nodes/domain/","output","minor","Reproduced on a copy: `ursus new domain DOM-ZZ ...` -> 'created nodes/domains/DOM-ZZ.json'; `check` accepts both.","The author had to move the file and patch graph.json by hand."),
u("`sync --code A B` fails with a raw git usage dump","output","minor","`ursus sync --code backend packages/react-email` -> 'error: git rev-list --no-merges --reverse packages/react-email: usage: git rev-list ...'.","The second path is read as a commit range; the message does not say to repeat --code. The implementer had to read --help."),
u("The implement skill's per-property mutation check does not stop a test that derives the expected value from the code's own constant, or a skipped mutant","skill","minor","ursus-implement step 4 asks for one mutation per stated property. The implementer listed 'lifetime 13d' with no test, skipped it and reported all caught. Mostly the agent's fault; the skill asks neither for literal expected values nor for reporting properties no test catches.","The request's main number (14 days) is unprotected, although DOM-INVITE and MANAGE-01 state it."),
u("ursus-coherence does not say whether 'breaks unnoticed' means by the node's own verification or by any test","skill","minor","Reviewer's work log; reproduced: the F4 and F3 faults fail only ITEM-09's and INVITE-04's tests, not those of ITEM-06/07 or INVITE-02.","The verdict rule can call a change incoherent for gaps that sibling tests close."),
]
json.dump({"requirements":req,"vague":vague,"faults":faults,"test_problems":[],"defects":defects,"graph":graph,"briefs":briefs,"asserts":asserts,"skill":skill,"ursus_findings":uf},open("eval.json","w"),indent=1)
