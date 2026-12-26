import importlib,random,time,sys,json,glob,math
from multiprocessing import Pool
import arena,me,clone
def L(n): return importlib.import_module(n).strategy
CLO={'A':{'ew':0},'B':{'ew':0,'mu':.6,'bcap':20,'wob':2,'dec':.94,'hl':40},'C':{'ew':1,'wob':1,'mu':.2},
'D':{'ew':0,'cf':1,'bfix':1,'tie':1,'vb':.5,'dec':.94,'hl':60,'pw':1.5,'pwise':1.5,'sm':.4,'rawb':.5,'mup':.35},
'E':{'ew':2,'cf':1,'cfa':1.3,'cfm':.8,'bfix':.7,'tie':1,'vb':.4,'dec':.94,'hl':60,'pw':1.2,'pwise':1.5,'sm':.3},
'F':{'ew':0,'hz':.5,'dec':.97,'hl':60,'pw':2.7,'pwise':2.7,'rawb':.25,'rawp':.25,'mu':0,'mup':0,'bcap':40,'wob':2,'sm':.6}}
GE=['ge1','ge2','ge3','ge1d','ge2d'];VAL=['cl1','cl1d','cl2','cl3'];SI=sorted(x.split('.')[0] for x in glob.glob('s_*.so'))
ORD={}
def orders(n,G,seed):
    r=random.Random(seed*7919+sum((i+1)*ord(c) for i,c in enumerate(n)));L_=[]
    for _ in range(G):
        o=list(range(1,101));r.shuffle(o);L_.append(o)
    return L_
def job(a):
    d,n,G,seed,k=a
    me.setp(d)
    if n in CLO: clone.setp(CLO[n]);g=clone.strategy
    else: g=L(n)
    s=0
    for o in orders(n,G,seed): s+=arena.game(me.strategy,g,o)[0]
    return n,s/G
def ev(p,d,G,seed,wt=(.38,.30,.32)):
    J=[(d,n,G,seed,0) for n in ('cl1',)]+[(d,n,G*2,seed,0) for n in list(CLO)]+[(d,n,G,seed,0) for n in GE+SI]
    r=dict(p.map(job,J,chunksize=1))
    CC=list(CLO)+['cl1'];a=sum(r[n] for n in CC)/7;b=sum(r[n] for n in GE)/len(GE);c=sum(r[n] for n in SI)/len(SI)
    return wt[0]*a+wt[1]*b+wt[2]*c,a,b,c
R=dict(dec=(.75,.99),hl=(6,60),rawb=(0,1),pw=(.3,5),mu=(0,1),bcap=(0,40),bmul=(.3,1.5),lmul=(.7,1.4),wob=(0,4),ew=(0,6),epow=(1,5),edec=(.6,.99),link=(.3,1),rk=(2,12),pwise=(.3,5),rawp=(0,1),hz=(0,1),sm=(0,.6),epri=(.05,1),ewmax=(4,30),side1e=(0,3),tight=(0,2),minb=(0,3),vb=(0,8),vp=(0,5),mup=(0,1),cf=(0,1),cfa=(.6,2),cfm=(0,2),bfix=(0,1),bfv=(.05,.5),tie=(0,1),blam=(.6,1.5),plam=(.6,1.5),ghz=(-.8,.8),linkfit=(-1,2))
INT={'hl','wob','rk','minb'}
if __name__=='__main__':
    T=float(sys.argv[1]);rs=random.Random(int(sys.argv[2]))
    best=dict(me.defaults,**json.load(open('best.json'))) if len(sys.argv)>3 else dict(me.defaults,ew=3.0)
    with Pool(2) as p:
        t0=time.time();it=0;seed=1;G=30
        bs=ev(p,best,G,seed);print('start',bs,time.time()-t0,flush=True);acc=0
        while time.time()-t0<T:
            it+=1;d=dict(best)
            for k in rs.sample(list(R),rs.choice([1,2,3,5])):
                lo,hi=R[k];sc=rs.choice([.08,.25]);v=min(hi,max(lo,d[k]+rs.gauss(0,sc*(hi-lo))))
                if k in INT: v=int(round(v)) if int(round(v))!=d[k] else min(hi,max(lo,d[k]+rs.choice([-1,1])))
                d[k]=v
            s=ev(p,d,G,seed)
            if s[0]>bs[0]+1:
                # confirm on second seed
                a=ev(p,d,G,seed+1);b=ev(p,best,G,seed+1)
                if s[0]+a[0]>bs[0]+b[0]+4 and a[0]>b[0]-3:
                    best=d;acc+=1;seed+=1;bs=a;json.dump(best,open('best.json','w'))
                    print(it,round(time.time()-t0),[round(x) for x in a],[round(x) for x in b],{k:round(best[k],2) for k in best if best[k]!=me.defaults[k]},flush=True)
        print('done',it,acc)
