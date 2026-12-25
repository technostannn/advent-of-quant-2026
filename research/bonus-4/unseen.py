import random,time,sys
def load(f):
    d={}; exec(open(f).read(),d); return d['strategy']
new=load('final3.py'); old=load('final2.py'); random.seed(8); Z=[0]*101
for _ in range(60000):
    h=[random.choice([0,1,2,3,20,-1]) for _ in range(random.choice([0,1,2,3,4,9,10,101,101]))]; r=new(random.randint(1,20),h,random.choice([0,1,.5,random.random()])); assert type(r) is int and 1<=r<=9
P=[.1934,.1792,.1629,.1439,.1216,.0951,.0641,.0316,.0082]
R=range(1,10)
def dr(w):
    return random.choices(range(1,len(w)+1),w)[0]
eq=lambda r,h,u:dr(P)
def claude2(r,h,u):
    n=sum(h); return dr(P) if r==1 else dr([q*((1+h[k])/(1+n*q))**.5 for k,q in enumerate(P,1)])
avoid=lambda r,h,u:dr([q/(1+h[k]) for k,q in enumerate(P,1)])
two=lambda r,h,u:dr(P) if r==1 else ([k for k in range(1,60) if h[k]==0][int(u*2)])       # random of two lowest empties
stick=lambda r,h,u:3 if u<.6 else dr(P)                                                  # stubborn 3
wide=lambda r,h,u:1+int(u*13)
shift=lambda r,h,u:dr(P) if r==1 else 1+next((k for k in range(1,60) if h[k]==1),3)        # last winner + 1
second=lambda r,h,u:dr(P) if r==1 else [k for k in range(1,60) if h[k]!=1][0] if u<.5 else dr(P)
B=dict(eq=eq,claude2=claude2,avoid=avoid,two=two,stick=stick,wide=wide,shift=shift,second=second,old=old,new=new)
rooms={'unseen bots':dict(eq=90,claude2=60,avoid=50,two=25,stick=15,wide=15,shift=15,second=15,new=15),
'20% copies of NEW':dict(eq=80,claude2=60,avoid=50,two=20,shift=15,second=15,new=60),
'40% copies of NEW':dict(eq=60,claude2=50,avoid=40,two=15,shift=8,second=7,new=120),
'old code present':dict(eq=90,claude2=60,avoid=60,two=20,shift=10,second=10,old=30,new=20)}
for nm,d in rooms.items():
    F=[k for k,v in d.items() for _ in range(v)]; W=dict.fromkeys(d,0);N=dict.fromkeys(d,0); t=time.time()
    while time.time()-t<24:
        rm=random.sample(F,15); h=Z[:]
        for r in range(1,21):
            p=[B[f](r,h,random.random()) for f in rm]; h=Z[:]
            for k in p:h[k]+=1
            w=next((k for k in range(1,101) if h[k]==1),0)
            for f,k in zip(rm,p): N[f]+=1; W[f]+=k==w
    print(nm,{f:round(100*W[f]/N[f],2) for f in d},flush=True)
