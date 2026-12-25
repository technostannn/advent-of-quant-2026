import numpy as np, sys
rng=np.random.default_rng(1)
P=open('P.txt').read().split(); n=len(P); ix={p:i for i,p in enumerate(P)}
M=np.fromfile('M.bin',np.int8).reshape(n,n).astype(np.float32); eq=np.load('eq.npy'); eq/=eq.sum()
def V(d):
    v=np.zeros(n)
    for k,w in d.items(): v[ix[k]]+=w
    return v/v.sum()
AI1=V({'MDTMDTMT':26,'MDTMTDMT':18,'MTMTMTMT':13,'MTMTMDTD':11,'MTMTMTDD':8,'MMTDTDMT':4,'MTDMTDMT':6,'MDTMTMTD':3,'MDTMDMTD':3,'MTMDTDMT':4,'MTDMDTMT':3,'MMTTMDTD':2,'MDDTMTMT':4,'MTMTDDMT':3,'MDMTMDTD':2})
naive=V({'MTMTMTMT':30,'MMTTMMTT':6,'MMMTTTDD':3,'MDTMDTMT':12,'MTDMTDMT':8,'MMDTTDMT':4,'MMTDTDMT':4,'MDMTMDTD':4,'MMTTMDTD':4,'MTMTMTDD':8,'MDMTDMTD':3,'MTDMDTMT':4,'MMTMTDTD':2,'MMMTTTMT':2})
# sensible plan pool: start M, never end M, all balls used-ish
good=np.array([p[0]=='M' and p[7]!='M' and p.count('M')-p.count('T')<=1 for p in P])
sens=good/good.sum()
AI2=V({'MDDTMTMT':40,'MMTTMDTD':18,'MTMDTDMT':14,'MDTMTDMT':14,'MTMTDDMT':6,'MMTTDMTD':4,'MMDTTDMT':4})
def smart(base,temp,noise):   # best responders to a noisy guess of the crowd
    g=0.75*base+0.25*rng.dirichlet(np.ones(8)) @ np.array([AI1,naive,AI2,eq,sens,AI1,naive,AI2])
    sc=0.5+0.5*(M@g.astype(np.float32)); z=(sc-sc.max())/temp; z=np.exp(z)*good; return z/z.sum()
def crowd():
    w=rng.dirichlet(np.array([.30,.14,.16,.20,.08,.12])*rng.choice([8,20]))
    a1=0.85*rng.dirichlet(AI1*25+1e-9)+0.15*sens; nv=.8*naive+.2*sens
    a2=.8*rng.dirichlet(AI2*12+1e-9)+.2*sens
    b=(a1*.6+nv*.25+a2*.15); s1=smart(b,rng.choice([.01,.02,.04]),0); s2=smart(.5*b+.5*s1,.015,0)
    mix=w[0]*a1+w[1]*nv+w[2]*a2+w[3]*(.6*s1+.4*s2)+w[4]*eq+w[5]*sens
    return rng.multinomial(295,mix/mix.sum())
def pts(u): return 30+70*(1-u)/(1+2*u)
K=int(sys.argv[1]); tot=np.zeros(n); R=[];U=[]
open2=np.zeros(9)
for k in range(K):
    c=crowd(); s=M@c.astype(np.float32); order=np.argsort(s); ss=s[order]; cc=np.concatenate([[0],np.cumsum(c[order])])
    ahead=295-cc[np.searchsorted(ss,s,'right')]; R.append(ahead+1); U.append(50+50*s/295)
R=np.array(R);U=np.array(U);pt=pts((R-1)/295); m=pt.mean(0)
print('plan  mean winrate medrank p20rank p80rank')
for i in np.argsort(-m)[:22]: print(P[i],round(m[i],1),round(U[:,i].mean(),1),*[int(np.percentile(R[:,i],q)) for q in (50,20,80)])
print('named')
for q in ['MDTMDTMT','MDTMTDMT','MTMTMTMT','MTMTMDTD','MDDTMTMT','MMTTMDTD','MTMDTDMT','MTMTDDMT','MMDTTDMT','MMDTTMDT','MTDMDTMT','MDDTMDTD']: i=ix[q];print(q,round(m[i],1),round(U[:,i].mean(),1),int(np.median(R[:,i])))
np.save('pt.npy',pt)
