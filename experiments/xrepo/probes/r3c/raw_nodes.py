"""Per graph session: raw node JSON read, output of ursus, all tool output (needs the raw streams).   raw_nodes.py $XWORK/runs/ROUND [v]"""
import json,gzip,glob,re,sys,os,statistics as st
root=sys.argv[1]; rows=[]
for f in sorted(glob.glob(root+'/*/graph/*/s*/stream.jsonl.gz')):
    calls={};raw=0;urs=0;tot=0;nr=0;why=[];edits=0
    for l in gzip.open(f,'rt'):
        if '"type":"assistant"' not in l and '"type":"user"' not in l: continue
        try:e=json.loads(l)
        except:continue
        if e.get('type') not in('assistant','user') or isinstance(e['message']['content'],str): continue
        for b in e['message']['content']:
            if b['type']=='tool_use':
                c=b['input'].get('command') or b['input'].get('file_path') or ''; calls[b['id']]=(b['name'],c)
                if re.search(r'specgraph',c) and (b['name'] in('Edit','Write') or re.search(r'json\.dump|\bsave\(|sed -i',c)): edits+=1
            elif b['type']=='tool_result':
                t=b['content'] if isinstance(b['content'],str) else ''.join(x.get('text','') for x in b['content']); n,c=calls.get(b['tool_use_id'],('','')); tot+=len(t)
                # raw node JSON in the output: whole objects that start with "$schema"/"id" + "type"
                blobs=re.findall(r'(?m)^\{\n(?:  .*\n)+\}',t); k=[x for x in blobs if '"type"' in x and '"title"' in x]
                comp=[x for x in t.split('\n') if x.startswith('{"id"') and '"title"' in x]
                r=sum(map(len,k))+sum(map(len,comp)); raw+=r; nr+=len(k)+len(comp)
                if r: why.append(c[:160].replace('\n',' '))
    d=os.path.dirname(f); u=[json.loads(x) for x in open(d+'/ursus-calls.jsonl')] if os.path.exists(d+'/ursus-calls.jsonl') else []
    urs=sum(x['stdout_bytes'] for x in u if x['argv'][:1] in(['context'],['show'],['search']))
    rows.append((f[len(root)+1:-16],nr,raw,urs,tot,edits)); 
    if len(sys.argv)>2: print(rows[-1],why[:4])
m=lambda i:st.median(r[i] for r in rows)
print(root[-4:],'sessions',len(rows),'median nodes read raw',m(1),'raw chars',m(2),'ursus chars',m(3),'all tool output',m(4),'graph edit calls',m(5),'share raw %.0f%%'%(100*sum(r[2] for r in rows)/sum(r[4] for r in rows)),'none raw',sum(r[1]==0 for r in rows))
