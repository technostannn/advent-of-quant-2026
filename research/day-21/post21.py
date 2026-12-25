import numpy as np
exec(open('crowd.py').read().split("AI={")[0])
pop={'0,1,1,6,6,7':40,'0,0,2,6,6,7':27,'0,0,3,6,6,6':20,'0,0,3,5,6,7':14,'0,2,3,5,5,6':14,'0,1,3,3,7,7':2,'1,1,1,4,7,7':1,'0,2,2,3,7,7':2,'1,1,2,4,6,7':7,'0,2,2,4,6,7':1}
tot=319
v=np.zeros(n)
for d,c in pop.items(): v[k(d)]=c
known=v.sum(); print('known',known)
# published win rates constrain the unknown rest: report bounds
pub={'0,1,3,3,7,7':76.42,'1,1,1,4,7,7':74.84,'0,2,2,3,7,7':74.69,'1,1,2,4,6,7':74.53,'0,2,2,4,6,7':74.21,'0,1,1,6,6,7':67.61,'0,0,2,6,6,7':57.55,'0,0,3,6,6,6':42.92,'0,0,3,5,6,7':42.77,'0,2,3,5,5,6':24.84,'1,2,3,4,5,6':32.92}
# fit: min-norm nonneg remainder satisfying published win rates
from scipy.optimize import linprog,nnls
A=[P[k(d)] for d in pub]; b=[pub[d]/100*tot for d in pub]
A=np.array(A+[np.ones(n)*5]); b=np.array(b+[tot*5.])-0
rhs=b-A@v
out=[]
for s in range(60):
    rng=np.random.default_rng(s); lam=0.05
    AA=np.vstack([A,lam*np.diag(rng.uniform(.5,2,n))]); bb=np.concatenate([rhs,np.zeros(n)])
    r,_=nnls(AA,bb); full=v+r; out.append(P@full/full.sum())
o=np.array(out)
for d in ['0,2,3,3,6,7','1,2,3,3,6,6','0,0,2,5,7,7','1,2,2,4,6,6','0,1,3,3,7,7','0,1,1,6,6,7']: print(d,(o[:,k(d)].mean()*100).round(1),'range',(o[:,k(d)].min()*100).round(1),(o[:,k(d)].max()*100).round(1))
