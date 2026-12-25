import numpy as np,sys
W=np.fromfile(sys.argv[1] if len(sys.argv)>1 else 'W600.bin',dtype=np.float32).reshape(100,100,100)
def pay(p): return np.einsum('abc,b,c->a',W,p,p)
# pure: everyone at x, best response
for x in [1,5,10,20,25,30,35,40,50]:
    p=np.zeros(100);p[x-1]=1; v=pay(p); print('crowd all at',x,'-> BR',v.argmax()+1,'%.3f'%v.max(),' self %.3f'%v[x-1])
# replicator / fictitious play for symmetric eq
p=np.ones(100)/100
for it in range(4000):
    v=pay(p); br=np.zeros(100); br[v.argmax()]=1; p=p+(br-p)/(it+2)
print('FP eq support:',[(i+1,round(q,3)) for i,q in enumerate(p) if q>0.01])
