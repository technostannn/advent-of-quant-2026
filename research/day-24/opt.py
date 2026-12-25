import subprocess,re,random,numpy as np
random.seed(7)
hi={1:2,2:3,3:6,4:9,5:13,6:15,7:18,8:19,9:23,10:26,11:28,12:31,13:35,14:36,15:36,16:42,17:49,18:49,19:51,20:54}
C={}
def add(d):
    s=sum(d.values())
    if 97<=s<=100: C[' '.join(f'{g}:{b}' for g,b in sorted(d.items(),reverse=True))]=1
for _ in range(400000):
    big=random.choice([15,15,15,14,16,19,18,20,12,11,0]); d={}
    pool=[2,3,4,5,6,7,8,9,10,11,12,13,14,15]
    if big: d[big]=hi[big]+random.choice([-3,-2,-1,0,1,2,3,4,5])
    left=100-sum(d.values())
    for g in random.sample(pool,len(pool)):
        if g in d: continue
        b=hi[g]+random.choice([-1,0,1,1,2,3]) if g>4 else hi[g]+random.choice([0,1,1,2])
        if b<=left and b<5*g: d[g]=b; left-=b
    if left and 1 not in d and left>=3: d[1]=3; left-=3
    if left:
        g=random.choice([x for x in d]); d[g]+=left
    if all(b<5*g for g,b in d.items()): add(d)
    if len(C)>=9000: break
L=list(C)
L+=['15:41 9:26 8:22 3:7 2:4','15:37 11:31 8:22 3:7 2:3','19:53 8:23 4:11 3:7 2:4 1:2','15:37 12:32 8:20 3:7 2:4','15:37 11:29 8:20 3:7 2:4 1:3','15:37 8:20 6:16 4:10 3:7 2:4 1:3']
sc=['0 .04 .06 .05 .05 .04 .08 .12 .33 .20 .07','0 .04 .05 .03 .03 .03 .06 .08 .50 .13 .08','0 .04 .08 .06 .06 .05 .15 .30 .16 .10 .05','.02 .03 .05 .04 .04 .04 .06 .09 .28 .15 .24','-.02 .04 .05 .08 .12 .06 .06 .08 .17 .32 .04']
def ev(L,seed):
    procs=[];P=[];N=[]
    for a in sc:
        ps=[subprocess.Popen(['./w10_'+b,str(seed)]+a.split()+['1'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) for b in('.85','.5')]
        import concurrent.futures as cf
        with cf.ThreadPoolExecutor(2) as ex: outs=list(ex.map(lambda p:p.communicate('\n'.join(L)+'\n')[0],ps))
        for o in outs:
            m=re.findall(r'^([\d.]+) net (\d+) \|',o,re.M); P.append([float(x[0]) for x in m]); N.append([int(x[1]) for x in m])
    return np.array(P),np.array(N)
P,N=ev(L,401); m=P.mean(0); s=.7*m+.3*P.min(0)
top=list(dict.fromkeys([L[i] for i in np.argsort(-s)[:40]]+[L[i] for i in np.argsort(-m)[:25]]+L[-6:]))
P,N=ev(top,977); m=P.mean(0); s=.7*m+.3*P.min(0)
print(len(L))
for i in np.argsort(-s)[:22]: print(top[i],'%.1f'%m[i],[round(P[2*j:2*j+2,i].mean()) for j in range(5)],'min',round(P[:,i].min()),'net',round(N[:,i].mean()))
print('---refs')
for i,t in enumerate(top):
    if t in L[-6:]: print(t,'%.1f'%m[i],[round(P[2*j:2*j+2,i].mean()) for j in range(5)],'min',round(P[:,i].min()),'net',round(N[:,i].mean()))
