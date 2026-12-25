import numpy as np
D=np.load('D.npy'); M=np.load('M.npy').astype(float); n=len(D)
P=(M+1)/2  # win share
def name(i): return ','.join(map(str,sorted(D[i])))
idx={name(i):i for i in range(n)}
# vs uniform over all dice
u=P.mean(1); 
print('best vs uniform-random field:',[(name(i),round(u[i],3)) for i in np.argsort(-u)[:8]])
std=idx['1,2,3,4,5,6']; print('vs standard die: dice that beat it count',(M[:,std]>0).sum())
# symmetric equilibrium via fictitious play / replicator
x=np.ones(n)/n
for t in range(20000):
    v=P@x; br=np.zeros(n); br[np.argmax(v)]=1; x+= (br-x)/(t+2)
sup=[(name(i),round(x[i],3)) for i in np.argsort(-x) if x[i]>0.01]
print('approx equilibrium support:',sup[:25])
# minimax: dice with best worst-case? (all lose to something). show "unbeatable count"
loses=(M<0).sum(1); print('fewest dice that beat it:',[(name(i),int(loses[i])) for i in np.argsort(loses)[:10]])
np.save('eqx.npy',x)
