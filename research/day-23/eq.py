import numpy as np
P=open('P.txt').read().split(); n=len(P); M=np.fromfile('M.bin',np.int8).reshape(n,n).astype(np.float32)
u=M.mean(1); print('best vs random:',[(P[i],round(50+50*float(u[i]),1)) for i in np.argsort(-u)[:8]])
# drop dominated: keep those starting M; multiplicative weights for equilibrium
x=np.ones(n,np.float32)/n; avg=np.zeros(n)
s=np.zeros(n)
for t in range(1,6001):
    v=M@x; s+=v; z=s*(6/np.sqrt(t)); z-=z.max(); x=np.exp(z).astype(np.float32); x/=x.sum(); 
    if t>1500: avg+=x
avg/=avg.sum(); v=M@avg.astype(np.float32); print('exploitability',v.max())
o=np.argsort(-avg)[:18]; print('equilibrium:',[(P[i],round(100*avg[i],1)) for i in o]); np.save('eq.npy',avg)
for t in range(8): print(t+1,{c:round(100*sum(avg[i] for i in range(n) if P[i][t]==c)) for c in 'MTD'})
