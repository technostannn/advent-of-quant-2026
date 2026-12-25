import random,time,numpy as np
src=open('unseen.py').read().split("rooms={")[0].split("for _ in range(60000)")
exec(src[0]+src[1].split("\n",2)[2] if False else src[0]); exec("P=["+src[1].split("P=[",1)[1])
T=np.load('T2.npy');R2=np.load('R2.npy')
def tab(p): 
    t=(T*10)**p; f=(R2*10)**p
    return lambda r,h:[f[k] for k in range(9)] if r==1 else [t[k][min(h[k+1],4)] for k in range(9)]
def tilt(c): # equilibrium times ((1+h)/(1+15q))**c, textbook opening
    return lambda r,h:P if r==1 else [q*((1+min(h[k],4))/(1+15*q))**c for k,q in enumerate(P,1)]
def noempty(z): return lambda r,h:P if r==1 else [q*(z if h[k]==0 else 1) for k,q in enumerate(P,1)]
R=range(1,13); Q=P+[.0005,.0003,.0002]
def m(g): return lambda r,h:Q if r==1 else [q*g(k,h[k])+1e-7 for k,q in enumerate(Q,1)]
sk=lambda k,c:c>0
def at(n): return lambda r,h:[1. if k==n else 0. for k in R]
def nth(n):
    def f(r,h):
        if r==1: return Q
        e=[k for k in range(1,40) if h[k]==0]; return [1. if k==e[n] else 1e-9 for k in R]
    return f
def lastwin(r,h):
    if r==1: return Q
    w=next((k for k in R if h[k]==1),4); return [1. if k==w else 0. for k in R]
def hump(r,h):
    if r==1: return Q
    b=max(range(1,9),key=lambda k:(h[k],-k)); return [1. if k==b else 0. for k in R]
def skipopen(r,h): return [.03,.2,.2,.19,.16,.12,.06,.03,.01,0,0,0] if r==1 else m(sk)(r,h)
def bo(x):
    def f(r,h):
        w=m(sk)(r,h)
        if r>1:
            j=next((k for k in R if h[k]==1),0)
            if j: w[j-1]*=x
        return w
    return f
CN={'textbook':m(lambda k,c:1),'SKIP EMPTY (ours)':m(sk),'winner x0.7':bo(.7),'winner x0.4':bo(.4),'winner x0':bo(0.001)}
B['gap']=lambda r,h,u:dr(P) if r==1 else next(k for k in range(1,101) if h[k]==0); B['one']=lambda r,h,u:1
g0=CN['SKIP EMPTY (ours)']; B['skip']=lambda r,h,u:dr(g0(r,h))

import math
def gA(r,h,u):
    w=[]
    for k in range(1,21):
        p=k**-.65 if k<=12 else .08/(k-11)**1.4
        if r>1:
            c=h[k]; f=1.35 if c==0 else 1.15 if c==1 else .55 if c==2 else .05/(c*c); p*=f**(.85+.015*r)
        w.append(p)
    return dr(w)
GP=[.24,.21,.17,.14,.10,.07,.04,.02,.01,.004,.002,.001]
def gB(r,h,u):
    if r==1: return dr(GP[:9])
    n=sum(h);p=[.75*GP[k-1]+.25*h[k]/n for k in range(1,13)];pre=1;w=[]
    for q in p:
        w.append((pre*(1-q)**(n-1))**4);pre*=1-min(1,(n-1)*q*(1-q)**(n-2))
    return dr(w)
def gpt(r,h,u):
    den=sum(h)+12;lo=1;bs=-1
    for k in range(1,15):
        l=14*(h[k]+.12)/den;e=math.exp(-l)
        if lo*e>bs:bs=lo*e;b=k
        lo*=1-l*e
    return b
copy=lambda r,h,u:dr(P) if r==1 else next((k for k in range(1,20) if h[k]==1),4)
B.update(gA=gA,gB=gB,gpt=gpt,copy=copy)
rooms={'real AI code':dict(eq=90,claude2=60,gA=45,gB=40,gpt=20,avoid=20,skip=15,copy=5),
'real AI, calm':dict(eq=160,claude2=60,gA=20,gB=20,gpt=8,skip=15,copy=5),
'unseen bots':dict(eq=90,claude2=60,avoid=50,two=25,stick=15,wide=15,shift=15,second=15),
'crowd-avoiders':dict(eq=70,claude2=30,avoid=110,two=25,gap=25,shift=15),
'10% copy winner':dict(eq=100,claude2=50,gA=30,gB=25,gpt=10,avoid=25,skip=20,copy=30),
'20% use skip':dict(eq=90,claude2=60,gA=30,gB=20,gpt=10,avoid=20,skip=60),
'stubborn':dict(eq=100,claude2=50,avoid=30,gA=20,stick=40,one=20,wide=20)}
print('%-18s'%'win/100',*['%9s'%n[:9] for n in rooms],'    avg  worst-vs-textbook'); out={n:[] for n in CN}
for nm,d in rooms.items():
    F=[k for k,v in d.items() for _ in range(v)]; s=dict.fromkeys(CN,0.);N=0;t=time.time()
    while time.time()-t<15.5:
        rm=['eq']+random.choices(F,k=14); h=Z[:]
        for r in range(1,21):
            p=[B[f](r,h,random.random()) for f in rm]; o=Z[:]
            for k in p[1:]:o[k]+=1
            v=[];bl=0
            for k in R:
                v.append(0 if bl or o[k] else 1); bl|=o[k]==1
            N+=1
            for n,f in CN.items():
                w=f(r,h); s[n]+=sum(a*b for a,b in zip(w,v))/sum(w)
            h=o; h[p[0]]+=1
    for n in CN: out[n].append(100*s[n]/N)
for n in CN: a=np.array(out[n]); print('%-18s'%n,*['%9.2f'%x for x in a],'%8.2f %+.2f'%(a.mean(),(a-np.array(out['textbook'])).min()))
print('rounds per room',N)
