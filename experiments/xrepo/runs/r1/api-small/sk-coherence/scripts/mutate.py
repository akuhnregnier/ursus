import subprocess, pathlib, os
R=pathlib.Path('/work/kitpool')
env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'}
def t(*a):
    p=subprocess.run(['uv','run','--frozen','pytest','-q','-p','no:cacheprovider',*a],cwd=R,env=env,capture_output=True,text=True,timeout=300)
    return p.returncode, p.stdout.strip().splitlines()[-1]
L,E,I,M,A,D,Q,N,ER='loans','equipment','inputs','members','auth','db','x','main','errors'
rt='tests/test_returns.py::';lt='tests/test_loans.py::';pt='tests/test_platform.py::';et='tests/test_equipment.py::'
C=rt+'test_charge_rules'; R1=lt+'test_record_loan'; MS='tests/test_members.py::test_statement'
muts=[
('INPUT date format check removed',I,'[0-9]{4}-[0-9]{2}-[0-9]{2}','.*',pt+'test_strict_input_rejected'),
('INPUT fee upper',E,'le=1_000_000_000','le=1_000_000_001',pt+'test_strict_input_rejected'),
('INPUT label 201',I,'max_length=200','max_length=201',pt+'test_strict_input_rejected'),
('INPUT no strip',I,'strip_whitespace=True, ','',pt+'test_strict_input_rejected'),
('INPUT equipment_id lax',L,'equipment_id: int = Field(strict=True, ','equipment_id: int = Field(',pt+'test_strict_input_rejected'),
('INPUT email inner space ok',I,'or any(char.isspace() for char in email)','',pt+'test_strict_input_rejected'),
('AUTH drop on return',L,'@router.post("/loans/{id}/return", dependencies=[Depends(require_staff_key)])','@router.post("/loans/{id}/return")',pt+'test_writes_require_staff_key'),
('AUTH drop on retire',E,'@router.post("/equipment/{id}/retire", dependencies=[Depends(require_staff_key)])','@router.post("/equipment/{id}/retire")',pt+'test_writes_require_staff_key'),
('ERR 405',ER,'405: ("not_found"','405: ("invalid"',pt+'test_every_error_uses_envelope'),
('ERR openapi on',N,'    openapi_url=None,\n','',pt+'test_every_error_uses_envelope'),
('FND empty env ok',N,'if not value:','if value is None:',pt+'test_startup_requires_env'),
('SCHEMA drop autoincrement',D,'id INTEGER PRIMARY KEY AUTOINCREMENT','id INTEGER PRIMARY KEY',pt+'test_startup_creates_tables_and_keeps_data'),
('E03 second retire 404',E,'WHERE id = ? RETURNING','WHERE id = ? AND retired = 0 RETURNING','tests/test_equipment.py::test_retire_equipment'),
('MEM total counts only first',M,'row["charge_cents"] for row in rows','row["charge_cents"] for row in rows[:1]',MS),
]
import sys
for name,f,old,new,test in muts:
    p=R/'kitpool'/f'{f}.py'; src=p.read_text()
    assert src.count(old)>=1,name
    try:
        p.write_text(src.replace(old,new,1))
        rc,last=t(test)
        line=f"{'SURVIVED' if rc==0 else 'caught  '} {name} :: {test.split('::')[1]} :: {last}"
        if rc==0: line+=' || full suite: '+t()[1]
        print(line)
    finally: p.write_text(src)
