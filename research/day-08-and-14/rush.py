import numpy as np, itertools
rng=np.random.default_rng(3)
P=['A','B','C','D','E','F','G','S','T']; Vb=np.array([5000,4000,3000,2500,2000,1500,1000,0,6000.])
idx={p:i for i,p in enumerate(P)}
# crowd archetypes: list of (pair options with weights)
ARCH={
 'SS':   [('SS',1)],                                   # AI jackpot doublers
 'Sx':   [('SA',2),('SB',1),('ST',1),('SG',1)],        # sack + something
 'AB':   [('AB',3),('AA',1),('AC',1)],                 # chatgpt value
 'bonus':[('GG',3),('FG',3),('FF',1),('EG',1)],        # road-less hunters
 'T':    [('TT',2),('AT',2),('BT',1),('TG',1)],        # tower lovers
 'naive':[('AB',2),('AT',2),('BC',1),('AS',1),('BT',1),('CD',1),('AC',1)],
 'mid':  [('CD',1),('DE',1),('CE',1),('DD',1),('EE',1)],
}
MEAN={'SS':.14,'Sx':.12,'AB':.14,'bonus':.18,'T':.10,'naive':.24,'mid':.08}
def sample_field(N=500):
    keys=list(MEAN); w=rng.dirichlet(np.array([MEAN[k] for k in keys])*25)
    counts=rng.multinomial(N,w); shares=np.zeros(9); sackplayers=0
    for k,c in zip(keys,counts):
        opts=ARCH[k]; pw=np.array([o[1] for o in opts],float); pw/=pw.sum()
        picks=rng.multinomial(c,pw)
        for (pair,_),m in zip(opts,picks):
            for ch in pair: shares[idx[ch]]+=m
            if 'S' in pair: sackplayers+=m
    return shares,sackplayers,N
def payout(shares,sp,N):
    V=Vb.copy()
    V[7]=10000 if sp<=0.1*N else (4500 if sp<=0.2*N else 1500)
    if shares[8]>=shares[:8].max(): V[8]=0
    return V,shares
def evaluate(pair,shares,sp,N):
    s=shares.copy(); sp2=sp+('S' in pair)
    for ch in pair: s[idx[ch]]+=1
    V,_=payout(s,sp2,N)
    candy=sum(V[idx[ch]]/s[idx[ch]] for ch in pair)
    ag=s[:7]; order=np.sort(ag); second=order[1]
    least=set(i for i in range(7) if ag[i]<=second)
    rls=25 if all(idx[ch] in least for ch in pair) else 0
    return candy,rls
pairs=sorted(set(''.join(sorted(a+b)) for a in P for b in P))
F=[sample_field() for _ in range(3000)]
res={}
for pr in pairs:
    vals=np.array([evaluate(pr,*f) for f in F]); tot=vals.sum(1)
    res[pr]=(tot.mean(),np.percentile(tot,10),np.percentile(tot,50),vals[:,0].mean(),(vals[:,1]>0).mean())
print('pair  mean  p10  p50 | candy  P(bonus)')
for pr,(m,p10,p50,c,pb) in sorted(res.items(),key=lambda x:-x[1][0])[:14]:
    print(f'{pr:4s} {m:5.1f} {p10:5.1f} {p50:5.1f} | {c:5.1f}  {pb:.2f}')
sps=np.array([f[1] for f in F]); sh=np.array([f[0] for f in F])
print('sack players %: p10/50/90',np.percentile(sps/5,[10,50,90]).round(1))
print('T topple rate',np.mean([f[0][8]>=f[0][:8].max() for f in F]).round(2),' sack tier>20%',np.mean(sps>100).round(2))
print('median shares per pile',dict(zip(P,np.median(sh,0).astype(int))))
print('P(pile among 2 least A-G)',{P[i]:round(np.mean([i in set(np.argsort(s[:7])[:2]) for s in sh]),2) for i in range(7)})
print('\nSENSITIVITY (mean score of key options)')
opts=['DD','DE','EE','DT','ET','CD','TT','CE','FG','GG','SS','AB','AT']
scen={'base':{},'mid crowded (mid .18)':{'mid':.18},'few bonus hunters (.08)':{'bonus':.08},
'Claude copycats DD/DE 10%':{'mid':.18,'bonus':.15},'T-heavy (.20)':{'T':.20},'sack-light (SS .06,Sx .06)':{'SS':.06,'Sx':.06}}
base=dict(MEAN)
print('%-28s'%'scenario',*['%6s'%o for o in opts])
for name,ch in scen.items():
    MEAN.clear(); MEAN.update(base); MEAN.update(ch)
    if 'copycats' in name: ARCH['mid']=[('DD',3),('DE',3),('CD',1),('EE',1)]
    else: ARCH['mid']=[('CD',1),('DE',1),('CE',1),('DD',1),('EE',1)]
    Fs=[sample_field() for _ in range(1500)]
    row=[np.mean([sum(evaluate(o,*f)) for f in Fs]) for o in opts]
    print('%-28s'%name,*['%6.1f'%x for x in row])
