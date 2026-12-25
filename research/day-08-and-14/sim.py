import numpy as np, itertools
rng=np.random.default_rng(1)
W=np.array([1,2,3,5,8,13,21])
def fix(a):
    a=np.maximum(np.round(a).astype(int),0); d=100-a.sum()
    while d!=0:
        i=rng.integers(7)
        if d>0: a[i]+=1; d-=1
        elif a[i]>0: a[i]-=1; d+=1
    return a
def noisy(base,s):
    return fix(np.array(base,float)+rng.normal(0,s,7)*(np.array(base)>0))
# archetypes: (base, weight, noise)
AI=[([0,0,1,0,1,34,64],1),([0,6,10,16,26,40,2],1),([0,0,7,13,23,29,28],1),
    ([1,1,1,1,26,30,40],1),([0,0,13,17,29,36,5],1),([1,7,1,16,23,52,0],1)]
GEMLIST=[([2,4,6,9,15,25,39],1),([0,0,0,11,18,28,43],1),([3,6,9,16,26,40,0],1),
    ([0,0,11,18,28,43,0],1),([2,5,8,12,21,0,52],1),([0,0,0,0,19,31,50],1),([0,0,0,0,0,40,60],1)]
HUMAN=[([14,14,14,14,14,15,15],1),([2,4,6,9,15,25,39],1),([0,0,0,0,10,30,60],1),
    ([5,5,5,10,15,25,35],1),([0,0,0,0,20,30,50],1),([1,2,3,5,9,30,50],1),([0,0,0,20,20,20,40],1)]
def crowd(wAI,wG,wH,n=600,s=3):
    pool=[]
    for grp,w in ((AI,wAI),(GEMLIST,wG),(HUMAN,wH)):
        k=int(n*w)
        for j in range(k):
            b=grp[j%len(grp)][0]; pool.append(noisy(b,s))
    # some random dirichlet
    for _ in range(n-len(pool)): pool.append(fix(rng.dirichlet(np.ones(7))*100))
    return np.array(pool)
def score(a,C):
    me=(a>C)*W; op=(C>a)*W
    m=me.sum(1); o=op.sum(1)
    return ((m>o)+0.5*(m==o)).mean()*100
def climb(C,start,iters=3000):
    best=start.copy(); bs=score(best,C)
    for _ in range(iters):
        c=best.copy(); i,j=rng.choice(7,2,replace=False); k=rng.integers(1,6)
        if c[i]<k: continue
        c[i]-=k; c[j]+=k; s=score(c,C)
        if s>=bs: best,bs=c,s
    return best,bs
mixes={'AI-heavy':(0.35,0.35,0.2),'balanced':(0.25,0.25,0.35),'human-heavy':(0.15,0.15,0.55)}
crowds={k:crowd(*v) for k,v in mixes.items()}
cands={k:np.array(v) for k,v in {
 'G1 plain 0,0,1,0,1,34,64':[0,0,1,0,1,34,64],'G2 plain 0,6,10,16,26,40,2':[0,6,10,16,26,40,2],
 'GPT plain 0,0,7,13,23,29,28':[0,0,7,13,23,29,28],'GPT deep 1,1,1,1,26,30,40':[1,1,1,1,26,30,40],
 'G2 deep 0,0,13,17,29,36,5':[0,0,13,17,29,36,5],'G1 deep 1,7,1,16,23,52,0':[1,7,1,16,23,52,0],
 'proportional':[2,4,6,9,15,25,39]}.items()}
found=[]
for k,C in crowds.items():
    for st in [[0,0,13,17,29,36,5],[0,0,1,0,1,34,64],[0,0,7,13,23,29,28],[3,6,9,16,26,40,0]]:
        b,s=climb(C,np.array(st)); found.append(b)
for f in found: cands['found '+','.join(map(str,f))]=f
print('%-40s'%'entry',*['%11s'%k for k in crowds],'  min')
rows=[]
for n,a in cands.items():
    s=[score(a,C) for C in crowds.values()]; rows.append((min(s),n,s))
for mn,n,s in sorted(rows,reverse=True):
    print('%-40s'%n,*['%11.1f'%x for x in s],'%6.1f'%mn)
print()
extra={'Asia+NA lock 0,0,0,1,38,0,61':[0,0,0,1,38,0,61],'Asia+NA 1,1,1,1,35,1,60':[1,1,1,1,35,1,60],
'top2 0,0,0,1,2,43,54':[0,0,0,1,2,43,54],'top2 1,1,1,1,1,41,54':[1,1,1,1,1,41,54],'top2 round 0,0,0,0,0,40,60':[0,0,0,0,0,40,60],
'punt-asia sweep 1,7,11,17,27,37,0':[1,7,11,17,27,37,0]}
for n,a in extra.items():
    s=[score(np.array(a),C) for C in crowds.values()]
    print('%-40s'%n,*['%11.1f'%x for x in s],'%6.1f'%min(s))
