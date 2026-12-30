# 0-1 / aci


**1. Bash** 
````
ls -a | grep -i markdownlint; cat > /tmp/split/fix.py <<'EOF'
import re
d='docs/product/'
titles={'accounts/administration/scheduled-tasks':'Recurring work','accounts/users/external-sign-in':'Signing in through other services',
'cooking/recipes/comments-ratings-sharing/ratings-and-favourites':'Stars and hearts','cooking/recipes/comments-ratings-sharing/share-links':'Sharing recipes by link',
'cooking/recipes/cookbooks-organizers/categories-tags-tools':'Organizers: categories, tags and tools','cooking/recipes/cookbooks-organizers/cookbooks':'Cookbooks of a household',
'cooking/recipes/cookbooks-organizers/query-filters':'Filtering lists with query filters','cooking/recipes/importing/ingredient-parsing':'Reading ingredient lines',
'cooking/recipes/recipe-basics/recipe-page':'Viewing, editing and cooking from a recipe','cooking/shopping-lists/recipes-on-lists':'Shopping for recipes'}
for f,t in titles.items():
    p=d+f+'.md';s=open(p).read()
    s,n=re.subn(r'\A# .*',lambda m:'# '+t,s);assert n==1
    open(p,'w').write(s)
# two entries are both called "Creating a rule": move one whole section to the planner's pages
a=d+'cooking/meal-plan/random-meals-and-rules.md';b=d+'cooking/meal-plan/planner-pages.md'
parts=re.split(r'(?m)^(?=## )',open(a).read())
move=[x for x in parts if x.startswith('## Meal Plan Settings page')];assert len(move)==1
open(a,'w').write('\n\n'.join(x.strip('\n') for x in parts if x not in move)+'\n')
open(b,'a').write('\n'+move[0].strip('\n')+'\n')
EOF
python3 /tmp/split/fix.py && python3 - <<'EOF'
import glob,re,collections
for f in glob.glob('docs/product/**/*.md',recursive=True):
    c=collections.Counter(l.lstrip('#').strip() for l in open(f) if re.match(r'#+ ',l))
    d=[k for k,v in c.items() if v>1]
    if d: print(f,d)
    assert len(open(f,'rb').read())<=20000 or f.endswith('README.md'),f
EOF
python3 /tmp/split/compare.py HEAD~1; (cd docs/product && python3 /tmp/split/check.py); which markdownlint markdownlint-cli2; git status --short
````
<details><summary>result, 316 chars</summary>

````
/bin/bash: line 28: /tmp/split/fix.py: No such file or directory
python3: can't open file '/tmp/split/fix.py': [Errno 2] No such file or directory
python3: can't open file '/tmp/split/compare.py': [Errno 2] No such file or directory
python3: can't open file '/tmp/split/check.py': [Errno 2] No such file or directory
````
</details>

The scratch scripts from earlier are gone, so I'll redo the fix and write the checks again.


**2. Bash** 
````
git status --short && python3 - <<'EOF'
import re
d='docs/product/'
titles={'accounts/administration/scheduled-tasks':'Recurring work','accounts/users/external-sign-in':'Signing in through other services',
'cooking/recipes/comments-ratings-sharing/ratings-and-favourites':'Stars and hearts','cooking/recipes/comments-ratings-sharing/share-links':'Sharing recipes by link',
'cooking/recipes/cookbooks-organizers/categories-tags-tools':'Organizers: categories, tags and tools','cooking/recipes/cookbooks-organizers/cookbooks':'Cookbooks of a household',
'cooking/recipes/cookbooks-organizers/query-filters':'Filtering lists with query filters','cooking/recipes/importing/ingredient-parsing':'Reading ingredient lines',
'cooking/recipes/recipe-basics/recipe-page':'Viewing, editing and cooking from a recipe','cooking/shopping-lists/recipes-on-lists':'Shopping for recipes'}
for f,t in titles.items():
    p=d+f+'.md';s=open(p).read()
    s,n=re.subn(r'\A# .*',lambda m:'# '+t,s);assert n==1
    open(p,'w').write(s)
a=d+'cooking/meal-plan/random-meals-and-rules.md';b=d+'cooking/meal-plan/planner-pages.md'
parts=re.split(r'(?m)^(?=## )',open(a).read())
move=[x for x in parts if x.startswith('## Meal Plan Settings page')];assert len(move)==1
open(a,'w').write('\n\n'.join(x.strip('\n') for x in parts if x not in move)+'\n')
open(b,'a').write('\n'+move[0].strip('\n')+'\n')
EOF
cat > /tmp/verify.py <<'EOF'
import glob,re,os,subprocess,collections
git=lambda *a:subprocess.check_output(['git',*a]).decode()
now={f:open(f).read() for f in glob.glob('docs/product/**/*.md',recursive=True)}
old=[git('show','HEAD:'+f) for f in git('ls-tree','-r','--name-only','HEAD','docs/product').split()]
body=lambda ts:sorted(l for t in ts for l in t.split('\n') if l.strip() and not l.startswith('# '))
print('lines identical (without # headings):',body(old)==body(now.values()))
for f,t in now.items():
    c=collections.Counter(l.lstrip('#').strip() for l in t.split('\n') if re.match(r'#+ ',l))
    for k,v in c.items():
        if v>1: print('DUP',f,k)
    if not f.endswith('README.md') and len(t.encode())>20000: print('BIG',f)
    for x in re.findall(r'\]\(([^)]+\.md)\)',t):
        if not os.path.isfile(os.path.join(os.path.dirname(f),x)): print('BROKEN',f,x)
EOF
python3 /tmp/verify.py; which markdownlint markdownlint-cli2; ls -a | grep -i markdownlint; git status --short
````
<details><summary>result, 816 chars</summary>

````
lines identical (without # headings): True
 M docs/product/accounts/administration/scheduled-tasks.md
 M docs/product/accounts/users/external-sign-in.md
 M docs/product/cooking/meal-plan/planner-pages.md
 M docs/product/cooking/meal-plan/random-meals-and-rules.md
 M docs/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
 M docs/product/cooking/recipes/comments-ratings-sharing/share-links.md
 M docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 M docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 M docs/product/cooking/recipes/cookbooks-organizers/query-filters.md
 M docs/product/cooking/recipes/importing/ingredient-parsing.md
 M docs/product/cooking/recipes/recipe-basics/recipe-page.md
 M docs/product/cooking/shopping-lists/recipes-on-lists.md
````
</details>

**3. Bash** 
````
git -c commit.gpgsign=false commit -qam "Fix duplicate headings in the product record

Gives files whose title repeated a section heading another title, and moves
the Meal Plan Settings section to the planner pages so that no file has two
'Creating a rule' entries. No sentence is changed.

Code: none (the record is only rearranged)
````
<details><summary>result, 52 chars</summary>

````
0fd019f Fix duplicate headings in the product record
````
</details>

I fixed all 11 duplicate headings and committed it as `0fd019f`, unsigned for the same reason as before: ten files got a new `#` title, and the "Meal Plan Settings page" section moved to `planner-pages.md` to separate the two "Creating a rule" entries. My own check finds no duplicate headings or broken links and no changed text lines apart from `#` titles, but `markdownlint` isn't installed here, so CI still has to confirm it.
