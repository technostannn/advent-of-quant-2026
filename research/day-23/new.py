import numpy as np
rng=np.random.default_rng(3)
P=open('P.txt').read().split();n=len(P);ix={p:i for i,p in enumerate(P)}
M=np.fromfile('M.bin',np.int8).reshape(n,n).astype(np.float32);eq=np.load('eq.npy');eq/=eq.sum()
def V(d):
    v=np.zeros(n)
    for k,w in d.items(): v[ix[k]]+=w
    return v/v.sum()
CF=V({'MDTMDTMT':2,'MDTMTDMT':1,'MDTMDDTM':2,'MDDTMDTM':1})
CD=V({'MDDTMTMT':1,'MDDTMDTM':3,'MDTMTDMT':1,'MMDTTMDT':.3,'MDDDTMTM':.3})
GF=V({'MMTDTDMT':1,'MTMTMDTD':1,'MTMTMTDD':1,'MDTMTDMT':1,'MDTMDTMT':2,'MDMTMTDT':1,'MMTDTMDT':1,'MDTMMTDT':1})
GD=V({'MTMTMDTD':3,'MTMDTDMT':1,'MMTTMDTD':1,'MDDTMTMT':1,'MDTMDTMT':2,'MMTTMMTT':1})
GP=V({'MDTMDTMT':1,'MTMTMTMT':1})
HU=V({'MTMTMTMT':8,'MMTTMMTT':3,'MDTMDTMT':3,'MTDMTDMT':4,'MMDTTDMT':2,'MMTDTDMT':2,'MDMTMDTD':2,'MMTTMDTD':2,'MTMTMTDD':3,'MTDMDTMT':2,'MMDTTMDT':2})
good=np.array([p[0]=='M' and p.count('M')-p.count('T')<=1 and not(p[7]=='M' and (p.count('D')<3 or p[:7].count('M')>p.count('T'))) for p in P]); sens=good/good.sum()
B=np.array([CF,CD,GF,GD,GP,HU,sens,eq])
def pts(u): return 30+70*(1-u)/(1+2*u)
def sm(b,t):
    s=.5+.5*(M@b.astype(np.float32));z=np.exp((s-s.max())/t)*good;return z/z.sum()
def run(w,calc,K=700):
    A=[];w=np.array(w,float)
    for k in range(K):
        x=rng.dirichlet(w/w.sum()*14)
        b=x@np.array([.7*(rng.dirichlet(q*12+1e-9))+.3*q for q in B]); 
        g=.7*(w/w.sum()@B)+.3*b
        s1=sm(g,rng.choice([.01,.02,.03])); f=rng.uniform(*calc)
        c=rng.multinomial(295,((1-f)*b+f*s1)/((1-f)*b+f*s1).sum()).astype(np.float32)
        s=M@c;o=np.argsort(s);cc=np.concatenate([[0],np.cumsum(c[o])]);A.append(pts((295-cc[np.searchsorted(s[o],s+.01)])/295))
    return np.array(A),w/w.sum()@B
N=['MDDTMDTM','MDDDTMTM','MMDTTMDT','MMDTTMTD','MDTMDDTM','MDTDMDTM','MTMDTMTD','MDTMDTMT']
S={'main':([.14,.13,.16,.18,.05,.14,.12,.08],(0,.15)),'claude heavy':([.22,.25,.12,.12,.03,.08,.10,.08],(0,.15)),'gemini heavy':([.08,.07,.22,.30,.05,.12,.10,.06],(0,.15)),'human/simple':([.10,.06,.16,.10,.10,.30,.14,.04],(0,.08)),'many calculators':([.12,.12,.14,.16,.04,.12,.12,.08],(.15,.35))}
T=0
for k,(w,c) in S.items():
    A,b=run(w,c);m=A.mean(0);T=T+m/5
    print(k,'| room top',[(P[i],round(100*b[i])) for i in np.argsort(-b)[:5]],'\n   best',[(P[i],round(m[i])) for i in np.argsort(-m)[:6]],'\n   ',{q:(round(m[ix[q]]),round(np.percentile(A[:,ix[q]],10))) for q in N})
print('avg',[(P[i],round(T[i])) for i in np.argsort(-T)[:8]])
