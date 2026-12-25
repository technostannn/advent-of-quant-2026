exec(open('sim.py').read().split("mixes=")[0])
# smart copycats: other lock strategies
SMART=[([0,0,0,1,38,0,61],1),([0,0,0,0,37,0,63],1),([0,0,0,0,35,0,65],1),([0,0,0,0,40,0,60],1),
 ([1,1,1,1,35,1,60],1),([0,0,0,0,0,36,64],1),([0,0,0,0,0,34,66],1),([0,0,0,0,30,0,70],1),
 ([2,4,6,9,40,39,0],1),([1,3,8,14,40,34,0],1),([0,0,0,0,4,36,60],1),([0,0,0,5,35,0,60],1)]
def crowd2(fs,n=600):
    base=crowd(0.3,0.3,0.25,n=int(n*(1-fs)))
    sm=[noisy(SMART[j%len(SMART)][0],2) for j in range(int(n*fs))]
    return np.vstack([base]+([np.array(sm)] if sm else []))
crowds={f'{int(f*100)}% smart':crowd2(f) for f in (0.0,0.1,0.2,0.3)}
cands={
'A+NA 0,0,0,1,38,0,61':[0,0,0,1,38,0,61],
'A+NA +Af4 0,0,0,1,36,4,59':[0,0,0,1,36,4,59],
'A+NA +Af4 0,0,0,1,38,4,57':[0,0,0,1,38,4,57],
'A+NA +Af4 0,0,0,0,35,4,61':[0,0,0,0,35,4,61],
'A+NA high 0,0,0,1,33,0,66':[0,0,0,1,33,0,66],
'A+NA high 0,0,0,0,41,0,59':[0,0,0,0,41,0,59],
'A+NA 0,0,0,2,31,2,65':[0,0,0,2,31,2,65],
'A+Af 0,0,0,1,2,43,54':[0,0,0,1,2,43,54],
'A+Af high 0,0,0,0,0,32,68':[0,0,0,0,0,32,68],
'G2 deep 0,0,13,17,29,36,5':[0,0,13,17,29,36,5],
}
found=[]
for C in crowds.values():
    for st in ([0,0,0,1,38,0,61],[0,0,13,17,29,36,5],[0,0,0,0,0,32,68]):
        b,s=climb(C,np.array(st),4000); found.append(b)
for f in found: cands['found '+','.join(map(str,f))]=f
print('%-36s'%'entry',*['%9s'%k for k in crowds],'   min')
rows=[]
for n,a in cands.items():
    s=[score(np.array(a),C) for C in crowds.values()]; rows.append((min(s),n,s))
for mn,n,s in sorted(rows,reverse=True)[:18]:
    print('%-36s'%n,*['%9.1f'%x for x in s],'%6.1f'%mn)
