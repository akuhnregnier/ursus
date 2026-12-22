import subprocess,sys,pathlib,re
T="cd backend && pytest -q -p no:cacheprovider tests/api tests/scripts/test_invitation_migration.py tests/crud 2>&1 | grep -E 'FAILED|passed|failed|rror' | tail -15"
M="backend/app/alembic/versions/5b1e0f4a9c2d_add_invitation_columns_to_itemshare.py"
F={
'F1':("backend/app/models.py","timedelta(days=14)","timedelta(days=13)"),
'F2':("backend/app/crud.py","accepted = share is not None and share.expires_at is None","accepted = share is not None"),
'F3':("backend/app/crud.py","            is_open_invitation(get_datetime_utc()),\n        )\n        .values(expires_at=None)","            col(ItemShare.expires_at).is_not(None),\n        )\n        .values(expires_at=None)"),
'F4':("backend/app/api/routes/items.py","        crud.is_accepted_share(),\n",""),
'F5':("backend/app/crud.py",".values(permission=permission)\n",".values(permission=permission, expires_at=now + INVITATION_LIFETIME)\n"),
'F6':(M,"    op.create_foreign_key(","    op.execute(\"UPDATE itemshare SET expires_at = now() + interval '14 days'\")\n    op.create_foreign_key("),
'F7':("backend/app/api/routes/item_shares.py","if is_new and expires_at and settings.emails_enabled:","if settings.emails_enabled:"),
'F8':("backend/app/crud.py","        delete(ItemShare)\n        .where(\n            col(ItemShare.item_id) == item_id,\n            col(ItemShare.user_id) == user_id,\n            is_open_invitation(get_datetime_utc()),\n        )\n        .returning(col(ItemShare.user_id))","        select(col(ItemShare.user_id))\n        .where(\n            col(ItemShare.item_id) == item_id,\n            col(ItemShare.user_id) == user_id,\n            is_open_invitation(get_datetime_utc()),\n        )"),
}
X="XWORK=$XWORK"
def run(c):
    return subprocess.run(["python3","/home/user/ursus/experiments/xrepo/run2.py","r2","in","api-medium-change/split/2",c],env={**__import__('os').environ,"XWORK":"$XWORK"},capture_output=True,text=True).stdout
for k,(f,a,b) in F.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    p=pathlib.Path(f); o=p.read_bytes(); s=o.decode()
    assert s.count(a)>=1,k
    if k=='F7':
        # permission change of an accepted share mails (date stands in for the missing one)
        b="if settings.emails_enabled:\n        expires_at_mail = expires_at or get_datetime_utc()"
        s2=s.replace(a,b).replace("            expires_at=expires_at,\n        )\n    return","            expires_at=expires_at_mail,\n        )\n    return")
    else: s2=s.replace(a,b,1)
    try:
        p.write_text(s2); print('==',k,run(T),flush=True)
    finally: p.write_bytes(o)
print(run("git status --short"))
