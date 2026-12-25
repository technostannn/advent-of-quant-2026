import numpy as np
rng=np.random.default_rng(7)
V=np.arange(1,11); MAXT=260
AI=[[1,2,7,0,0,19,0,25,29,32],[1,1,7,13,16,19,22,25,29,31],[0,0,5,11,14,17,20,23,27,29],
 [0,0,6,12,15,18,21,24,28,30],[1,1,7,9,11,13,15,17,21,24],[3,5,8,10,12,14,17,19,22,25],
 [1,1,1,12,15,17,20,23,26,29],[2,4,6,8,10,12,14,16,18,20],[3,5,7,9,11,13,15,17,19,21],
 [1,1,3,9,11,13,16,18,21,24]]
HUM=[[2,4,5,7,9,11,13,15,16,18],[10]*10,[0,0,0,0,0,10,15,20,25,30],[1,2,3,4,5,6,7,8,9,10][:0] or [2,3,5,7,9,11,13,15,17,18],
 [0,0,0,0,10,15,15,20,20,20],[5,5,5,5,10,10,15,15,15,15],[0,0,0,0,0,0,0,30,30,40],[2,4,6,8,10,12,14,16,18,20]]
def esc(k):  # escalated AI family: 1,1 then round(k*n)+1
    return [1,1]+[int(round(k*n))+1 for n in range(3,11)]
def jitter(a,s=1.5):
    a=np.array(a,float); b=np.round(a+rng.normal(0,s,10)*(a>0)).astype(int); return np.maximum(b,0)
def crowd(wA,wH,wE,kmax,n=600):
    P=[]
    for _ in range(int(n*wA)): P.append(jitter(AI[rng.integers(len(AI))]))
    for _ in range(int(n*wH)): P.append(jitter(HUM[rng.integers(len(HUM))],1))
    for _ in range(int(n*wE)): P.append(jitter(esc(rng.uniform(2.2,kmax))))
    while len(P)<n: P.append(np.array(rng.multinomial(100,np.ones(10)/10)))
    return np.array(P)
def fortval(C):  # val[n][x] expected candy at fort n with x soldiers
    out=np.zeros((10,MAXT+1))
    for i in range(10):
        c=C[:,i]; cnt=np.bincount(np.minimum(c,MAXT),minlength=MAXT+1)/len(c)
        less=np.concatenate([[0],np.cumsum(cnt)[:-1]])
        v=V[i]*(less+0.5*cnt); v[0]=0  # x=0: never take (tie at 0 gives nothing)
        out[i]=v
    return out
def best(C):
    fv=fortval(C); NEG=-1e9
    dp=np.full(MAXT+1,NEG); dp[0]=0; ch=[]
    for i in range(10):
        nd=np.full(MAXT+1,NEG); arg=np.zeros(MAXT+1,int)
        for x in range(MAXT+1):
            cand=np.full(MAXT+1,NEG); cand[x:]=dp[:MAXT+1-x]+fv[i][x]
            m=cand>nd; nd[m]=cand[m]; arg[m]=x
        dp=nd; ch.append(arg)
    T=np.arange(MAXT+1); tot=dp-0.25*np.maximum(T-100,0); tot[:100]=NEG
    t=int(np.argmax(tot)); bestv=tot[t]; alloc=[]
    for i in range(9,-1,-1): x=ch[i][t]; alloc.append(x); t-=x
    return alloc[::-1],bestv
def val(a,C):
    a=np.array(a); take=(a>C)*V+0.5*((a==C)&(a>0))*V
    return take.sum(1).mean()-0.25*max(0,a.sum()-100)
scen={'soft (AI40/H50/E10)':(0.4,0.5,0.1,2.8),'AI-heavy (50/25/25)':(0.5,0.25,0.25,3.2),
      'escalated (30/20/50)':(0.3,0.2,0.5,3.8),'arms race (20/10/70)':(0.2,0.1,0.7,4.5)}
C={k:crowd(*v) for k,v in scen.items()}
cands={'GPT plain h15':AI[0],'GPT deep h64':AI[1],'G1 plain h19':AI[4],'G1 deep h35':AI[5],'G2 h45':AI[6],'2n h10':AI[7],'prop100':HUM[0]}
for k,c in C.items():
    a,v=best(c); cands['BR '+k.split()[0]+' '+','.join(map(str,a))+f' T{sum(a)}']=a
print('%-58s'%'entry',*['%9s'%k.split()[0] for k in C],'  min')
rows=[]
for n,a in cands.items():
    s=[val(a,c) for c in C.values()]; rows.append((min(s),n,s))
for mn,n,s in sorted(rows,reverse=True): print('%-58s'%n,*['%9.2f'%x for x in s],'%6.2f'%mn)
print()
allC=np.vstack(list(C.values()))
a,v=best(allC); cands['BR blend '+','.join(map(str,a))+f' T{sum(a)}']=a
def crowdscores(c):
    sc=[]
    for i in range(0,len(c),3): sc.append(val(c[i],c))
    return np.array(sc)
CS={k:crowdscores(c) for k,c in C.items()}
print('percentile rank (higher=better)')
print('%-58s'%'entry',*['%9s'%k.split()[0] for k in C],'  min')
rows=[]
for n,a in cands.items():
    p=[(CS[k]<val(a,c)).mean()*100 for k,c in C.items()]; rows.append((min(p),n,p))
for mn,n,p in sorted(rows,reverse=True): print('%-58s'%n,*['%9.1f'%x for x in p],'%6.1f'%mn)
print('crowd median score',{k.split()[0]:round(float(np.median(s)),2) for k,s in CS.items()})
print('\nSTRESS: add 15% copycats of the top-3 concentration idea')
COPY=[[1,3,1,1,1,0,1,27,31,34],[0,0,0,0,0,0,0,30,33,37],[1,1,1,1,1,1,1,28,32,33],[0,2,0,0,0,0,0,29,33,36],[1,2,2,1,1,1,1,26,30,35]]
def addcopy(c,f=0.15):
    k=int(len(c)*f); extra=[jitter(COPY[rng.integers(len(COPY))],1.2) for _ in range(k)]
    return np.vstack([c[:len(c)-k],np.array(extra)])
C2={k:addcopy(c) for k,c in C.items()}
a,v=best(np.vstack(list(C2.values()))); cands['BR stress-blend '+','.join(map(str,a))+f' T{sum(a)}']=a
for alt in ([1,3,1,1,1,0,1,29,33,38][:0] or [1,3,1,1,1,0,1,29,33,30],[1,3,2,1,1,1,1,28,31,35],[2,3,1,1,1,1,1,24,32,38],[1,3,1,1,1,1,1,30,33,38][:0] or [1,3,1,1,1,0,1,25,32,40]):
    cands['alt '+','.join(map(str,alt))]=alt
CS2={k:crowdscores(c) for k,c in C2.items()}
print('%-58s'%'entry',*['%9s'%k.split()[0] for k in C2],'  min | avg candy')
rows=[]
for n,a in cands.items():
    p=[(CS2[k]<val(a,c)).mean()*100 for k,c in C2.items()]; s=np.mean([val(a,c) for c in C2.values()]); rows.append((min(p),n,p,s))
for mn,n,p,s in sorted(rows,reverse=True)[:10]: print('%-58s'%n,*['%9.1f'%x for x in p],'%6.1f'%mn,'| %.1f'%s)
