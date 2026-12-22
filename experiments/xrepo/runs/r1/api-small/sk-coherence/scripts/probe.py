import os, tempfile, itertools, datetime as dt, sqlite3
from fastapi.testclient import TestClient
from kitpool.main import app
from kitpool.loans import _is_taken
d=tempfile.mkdtemp(); os.environ.update(KITPOOL_DB=d+'/a.db',KITPOOL_STAFF_KEY='k')
T=dt.date.today(); day=lambda n:T+dt.timedelta(n)
H={'X-Staff-Key':'k'}
with TestClient(app) as c:
    # brute force DOM-OCCUPANCY
    con=sqlite3.connect(':memory:'); con.execute('create table loans(equipment_id,start,due,returned_on)')
    R=range(-4,5); n=bad=0
    for s,l,r in itertools.product(R,(1,3),[None,*R]):
        if r is not None and r<s: continue
        du=s+l
        con.execute('delete from loans'); con.execute('insert into loans values(1,?,?,?)',(str(day(s)),str(day(du)),None if r is None else str(day(r))))
        end = r if r is not None else (du if du>=0 else 10**9)
        for ns,nl in itertools.product(R,(1,3)):
            want = end> s and ns<end and s<ns+nl
            n+=1; bad+= _is_taken(con,1,day(ns),day(ns+nl))!=want
    print('occupancy cases',n,'mismatches',bad)
    # retired item with open loan can still be returned
    c.post('/equipment',json={'name':'a','category':'b','daily_fee_cents':1},headers=H)
    c.post('/loans',json={'equipment_id':1,'member_email':'a@b','start':str(day(1)),'due':str(day(2))},headers=H)
    c.post('/equipment/1/retire',headers=H)
    print('return retired', c.post('/loans/1/return',json={'returned_on':str(day(2))},headers=H).status_code)
    for i in ('0'*19+'1','0'*18+'1'):
        r=c.post(f'/equipment/{i}/retire',headers=H); print('id len',len(i),r.status_code)
    for p in ('/members/a@b/statement/statement',):
        r=c.get(p); print(p,r.status_code,r.text)
    c.post('/equipment',json={'name':'a','category':'b','daily_fee_cents':1},headers=H)
    b={'equipment_id':2,'member_email':'c@d','start':day(3).strftime('%Y%m%d'),'due':day(5).strftime('%Y%m%d')}
    print('basic-format dates', b['start'], c.post('/loans',json=b,headers=H).status_code)
