import numpy as np, itertools
D=np.load('D.npy'); M=np.load('M.npy').astype(float); n=len(D); P=(M+1)/2
x_eq=np.load('eqx.npy')
def name(i): return ','.join(map(str,sorted(D[i])))
idx={name(i):i for i in range(n)}
def k(s): return idx[','.join(map(str,sorted(map(int,s.split(',')))))]
# neighbours: move one pip between faces
nb={i:[] for i in range(n)}
for i in range(n):
    d=list(D[i])
    for a in range(6):
        for b in range(6):
            if a!=b and d[a]>0:
                e=d.copy(); e[a]-=1; e[b]+=1; nb[i].append(k(','.join(map(str,e))))
def blob(s,w,spread=0.35):
    v=np.zeros(n); i=k(s); v[i]+=w*(1-spread)
    for j in nb[i]: v[j]+=w*spread/len(nb[i])
    return v
AI={'0,1,5,5,5,5':2,'0,0,5,5,5,6':1.5,'0,4,4,4,4,5':1,'3,3,3,4,4,4':1}
HUM={'1,2,3,4,5,6':3,'3,3,3,3,4,5':1,'2,2,2,5,5,5':1,'0,0,0,7,7,7':1,'1,1,1,6,6,6':1,'0,5,4,4,4,4':0.5,'3,3,3,4,4,4':1,'0,0,0,0,10,11':0.5}
def mix(wAI,wH,wEq,extra=None):
    v=np.zeros(n)
    s=sum(AI.values()); 
    for d,w in AI.items(): v+=blob(d,wAI*w/s)
    s=sum(HUM.values())
    for d,w in HUM.items(): v+=blob(d,wH*w/s)
    v+=wEq*x_eq
    if extra:
        for d,w in extra.items(): v+=blob(d,w)
    v+=0.03/n
    return v/v.sum()
S={'AI-heavy':mix(.6,.25,.15),'balanced':mix(.4,.35,.25),'human':mix(.25,.55,.2),'smart':mix(.35,.2,.45),
   'AI+escal(0,0,5,5,5,6 & 0,0,4,5,6,6..)':mix(.5,.2,.2,{'0,0,0,7,7,7':.05,'0,1,1,6,6,7':.05})}
V={s:P@p for s,p in S.items()}
names=list(S)
avg=np.mean([V[s] for s in names],0); mn=np.min([V[s] for s in names],0)
print('%-16s'%'die',*['%9s'%s[:9] for s in names],'   min   avg')
for i in np.argsort(-mn)[:20]:
    print('%-16s'%name(i),*['%9.3f'%V[s][i] for s in names],'%6.3f %6.3f'%(mn[i],avg[i]))
print()
for d in ['0,1,5,5,5,5','0,0,5,5,5,6','0,4,4,4,4,5','3,3,3,4,4,4','1,2,3,4,5,6']:
    i=k(d); print('%-16s'%d,*['%9.3f'%V[s][i] for s in names])
np.save('Vmin.npy',mn)
