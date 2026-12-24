"""Number of the tool call that wrote the first node, ran `context` on nodes after it, and wrote the first code (needs the raw streams).   order.py ROUND
'node None' means that a script of the agent called ursus; such cases were read by hand."""
import json,glob,gzip,re,os,sys
os.chdir(os.environ['XWORK']+'/runs')
SRC=r'(?:backend|apps|frontend|packages|src|tests|e2e)[\w./$\[\]-]*\.(?:py|tsx?|mjml|html)\b'
for d in sorted(glob.glob(sys.argv[1]+'/*/graph/*/s*/')):
    calls=[]
    for l in gzip.open(d+'stream.jsonl.gz','rt',errors='replace'):
        try:e=json.loads(l)
        except ValueError: continue
        c=e.get('message',{}).get('content')
        for b in c if isinstance(c,list) else []:
            if b.get('type')=='tool_use': calls.append((b['name'],b['input']))
    code=node=ctx=None
    for n,(name,a) in enumerate(calls):
        c=a.get('command',''); fp=a.get('file_path','')
        if node is None and (re.search(r'ursus (-g \S+ )?new\b(?! --help)|"ursus"',c) or name in('Write','Edit') and 'specgraph/' in fp): node=n
        w=name in('Write','Edit') and re.search(r'\.(py|tsx?)$',fp) or re.search(r'(?:>|tee|sed -i[^\n|;]*?) *[\'"]?\S*'+SRC,c) or re.search(r'write_text|\.write\(|open\([^)]*[\'"]w',c) and re.search(SRC,c) or re.search('git apply|patch -p',c)
        isg=re.search(r'specgraph/|ursus(", *"| )new|nodes/',c)
        if code is None and w and not isg: code=n; m=re.search(r'.{0,60}(?:write_text|\.write\(|>+ *\S*'+SRC+'|sed -i|git apply|patch -p).{0,60}',c,re.S); cc=(fp or (m[0] if m else c)).replace('\n',' ')[:130]
        if node is not None and ctx is None and n>=node and re.search(r'ursus (-g \S+ )?context (?!--outline)',c): ctx=n
    print(d[:-1],'node',node,'context of it',ctx,'code',code,'NODES FIRST' if node is not None and node<=code else 'CODE FIRST','|',cc)
