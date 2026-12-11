import os; REPO=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
"""Prototype: static conflict graph + per-task bundle, measured on Experiment 2's V4 decisions."""
import json, itertools, re, glob, os
B=REPO+'/studies/02-confirmatory-study/experiment/build/V4'
idx=json.load(open(B+'/decisions/index.json'))['decisions']
D={e['id']:e for e in idx}
RANK={'MUST':0,'SHOULD':1,'MAY':2}
planted={('DEC-0338','DEC-0363'):'3A1',('DEC-0313','DEC-0352'):'3A2',('DEC-0315','DEC-0359'):'3B1',('DEC-0317','DEC-0364'):'3B2',
('DEC-0309','DEC-0327'):'5A1',('DEC-0305','DEC-0341'):'5A2',('DEC-0319','DEC-0340'):'5bA',('DEC-0307','DEC-0331'):'5B1',('DEC-0321','DEC-0348'):'5B2',('DEC-0311','DEC-0342'):'5bB',
('DEC-0322','DEC-0360'):'6A1',('DEC-0316','DEC-0345'):'6A2',('DEC-0329','DEC-0366'):'6B1',('DEC-0336','DEC-0355'):'6B2'}
planted={tuple(sorted(k)):v for k,v in planted.items()}
pairs=[]
for a,b in itertools.combinations(idx,2):
    if set(a['scope'])&set(b['scope']): pairs.append(tuple(sorted((a['id'],b['id']))))
# also pairs sharing flow-level: decisions may conflict across keys (e.g. flow:send-money vs content:fee) -> already shared
hit=[p for p in pairs if p in planted]; miss=[v for k,v in planted.items() if k not in pairs]
print(f"pairs sharing a scope key: {len(pairs)}; planted conflicts among them: {len(hit)}/{len(planted)}; missed: {miss}")
def cls(p):
    a,b=D[p[0]],D[p[1]]
    if a['rank']!=b['rank']: return 'rank-settles'
    if a['rank']=='MUST': return 'MUST-MUST: escalate'
    return 'same-rank: reasons needed'
from collections import Counter
print('class of all overlapping pairs:',Counter(cls(p) for p in pairs))
print('class of planted:',Counter(cls(p) for p in planted))
nonplanted=[p for p in pairs if p not in planted]
print('non-planted overlapping pairs (false alarms for a naive detector):',len(nonplanted))
for p in nonplanted: print('  ',p,cls(p),'|',D[p[0]]['say'][:45],'||',D[p[1]]['say'][:45])
# bundle sizes
keysA='flow:close-account action:close-account action:delete content:balance content:standing-transfer content:documents content:account-number content:joint-account content:legal-notice state:destructive component:button component:amount content:money-out content:date content:account-name content:screen-title component:navigation-bar state:main-action content:button-label component:list-item flow:manage-payees component:badge content:payee-name'.split()
keysB='flow:send-money flow:add-payee content:fee content:receipt action:share content:payee-name content:reference content:account-number content:balance content:legal-notice component:amount content:money-out component:badge component:text-input component:icon-button content:date content:time content:error content:screen-title component:navigation-bar state:main-action content:button-label'.split()
def bundle(keys, with_just=True):
    hits=[e for e in idx if set(e['scope'])&set(keys)]
    out=[]
    for e in sorted(hits,key=lambda e:(RANK[e['rank']],e['id'])):
        s=f"{e['id']} {e['rank']} {','.join(e['scope'])}: {e['say']}"
        if e.get('because'): s+=f" Because {e['because']}"
        for k in ('not','do'):
            if e.get(k): s+=f" {k.capitalize()}: {e[k]}"
        j=e.get('justification','')
        if with_just:
            if j=='pending': s+="\n  [NO JUSTIFICATION RECORDED - do not infer one]"
            elif j: s+="\n  Why (history): "+' '.join(open(B+'/'+j).read().split('\n',3)[-1].split())
        out.append(s)
    return hits,'\n'.join(out)
for name,keys in (('A',keysA),('B',keysB)):
    hits,txt=bundle(keys); _,lean=bundle(keys,False)
    print(f"brief {name}: {len(hits)} of {len(idx)} decisions in scope; bundle with justifications ≈{len(txt)//4} tok; without ≈{len(lean)//4} tok")


# --- Does lexical similarity separate real conflicts from scope-overlap noise? (TF-IDF, standard library)
import math, collections
stop = set('a an the of to and or in on for with is be by it its as at from that this when every any only one their his her'.split())
def toks(e): return [w for w in re.findall(r'[a-z]+', ' '.join([e['say'], e.get('not', ''), e.get('do', '')]).lower()) if w not in stop]
docs = {e['id']: collections.Counter(toks(e)) for e in idx}
df = collections.Counter(w for c in docs.values() for w in c)
vec = {i: {w: c * math.log(len(docs) / df[w]) for w, c in d.items()} for i, d in docs.items()}
def cos(a, b):
    A, B = vec[a], vec[b]
    return sum(A[w] * B.get(w, 0) for w in A) / (math.sqrt(sum(v*v for v in A.values())) * math.sqrt(sum(v*v for v in B.values())) or 1)
P = [cos(*p) for p in pairs if p in planted]; Q = [cos(*p) for p in pairs if p not in planted]
print('TF-IDF AUC, planted vs other overlapping pairs:', round(sum((p > q) + 0.5*(p == q) for p in P for q in Q) / (len(P)*len(Q)), 2))
