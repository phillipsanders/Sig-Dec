import os; REPO=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
import csv, json, re, collections, os, glob
R=REPO+'/studies/02-confirmatory-study/experiment'
B=R+'/build/V4'
tok=lambda s: len(s)/4
def sz(p): return tok(open(p,encoding='utf-8').read())
print('index.json V4 tokens', round(sz(B+'/decisions/index.json')))
print('index.json V3 tokens', round(sz(R+'/build/V3/decisions/index.json')))
print('RULES.md V2r tokens', round(sz(R+'/build/V2r/rules/RULES.md')))
decs=glob.glob(B+'/decisions/DEC-*.md'); hist=glob.glob(B+'/history/*.md')
print('n live decision files',len(decs),'mean tokens',round(sum(map(sz,decs))/len(decs)),'total',round(sum(map(sz,decs))))
print('n history',len(hist),'mean tokens',round(sum(map(sz,hist))/len(hist)),'total',round(sum(map(sz,hist))))
print('README tokens',round(sz(B+'/decisions/README.md')),'AGENTS', round(sz(B+'/AGENTS.md')), 'components.md', round(sz(B+'/docs/components.md')))
# file access per run
fa=list(csv.DictReader(open(R+'/results/file-access.csv')))
runs=collections.defaultdict(list)
for r in fa:
    if r['turn']=='1': runs[r['run_id']].append(r)
use={r['run_id']:r for r in csv.DictReader(open(R+'/results/usage.csv'))}
agg=collections.defaultdict(lambda: collections.Counter())
for rid,rows in runs.items():
    u=use.get(rid); 
    if not u or u['kind']!='main': continue
    v=u['version']
    hreads=[r for r in rows if r['tool']=='Read' and r['path'].startswith('history/')]
    dreads=[r for r in rows if r['tool']=='Read' and re.match(r'decisions/DEC-',r['path'])]
    arch=[r for r in rows if 'archive' in (r['path']+r['pattern'])]
    agg[v]['runs']+=1; agg[v]['hist']+=len(hreads); agg[v]['decfile']+=len(dreads); agg[v]['arch_touch']+= 1 if arch else 0
    agg[v]['hist_chars']+=sum(int(r['result_chars'] or 0) for r in hreads)
    agg[v]['turns']+=int(u['turns']); agg[v]['calls']+=len(rows)
    agg[v]['index']+= 1 if any('index.json' in r['path'] for r in rows) else 0
for v in sorted(agg):
    a=agg[v]; n=a['runs']
    print(v, {k:(round(a[k]/n,1) if k not in('runs',) else a[k]) for k in a})
