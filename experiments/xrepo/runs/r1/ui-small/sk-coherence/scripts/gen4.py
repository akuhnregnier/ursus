import json
M=json.load(open('/work/handoff/scripts/muts.json'))
P="npx playwright test e2e/zz_probe.spec.ts"
N=[[n+' [probe]',f,o,w,P] for n,f,o,w,c in M if n in ('QUEUE-02 position-in-shown-list','REMOVE-03 position-in-shown-list')]
N.append(["FND-APP type-check-in-build","package.json",'"build": "tsc -p tsconfig.json && tsc -p tsconfig.node.json && vite build"','"build": "vite build"',"npm ci && npm run build && test -f dist/index.html"])
json.dump(N,open('/work/handoff/scripts/m4.json','w'))
