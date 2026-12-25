exec(open('crowd.py').read().split("AI={")[0])
rng=np.random.default_rng(7)
def grp(G):
    v=np.zeros(n); s=sum(G.values())
    for d,w in G.items(): v+=blob(d,w/s)
    return v
G={
 'obvious':(grp({'0,0,5,5,5,6':3,'0,1,5,5,5,5':1.5,'0,0,4,5,6,6':0.5}),0.25),
 'flat':   (grp({'2,3,4,4,4,4':1,'3,3,3,4,4,4':1.5,'0,4,4,4,4,5':1,'3,3,3,3,4,5':0.5}),0.15),
 'high':   (grp({'0,0,0,7,7,7':1,'1,1,2,2,7,8':1,'0,1,1,6,6,7':1}),0.15),
 'sixes':  (grp({'1,1,1,6,6,6':1,'0,1,2,6,6,6':1}),0.10),
 'claude': (grp({'0,0,2,6,6,7':1,'1,2,2,4,6,6':1,'1,1,3,4,6,6':0.5}),0.07),
 'human':  (grp({'1,2,3,4,5,6':3,'2,2,2,5,5,5':1,'0,0,0,0,10,11':0.3,'0,0,0,0,0,21':0.3,'1,1,1,1,1,16':0.2}),0.15),
 'smart':  (x_eq,0.08),
 'random': (np.ones(n)/n,0.05)}
keys=list(G); mean=np.array([G[k_][1] for k_ in keys]); Vg=np.array([G[k_][0] for k_ in keys])
S=4000
W=rng.dirichlet(mean*12,size=S)            # uncertain group shares
crowds=W@Vg; crowds/=crowds.sum(1,keepdims=True)
WR=crowds@P.T                               # win rate of each die vs each crowd  (S x n)
# percentile of each die among the crowd (prob-weighted share of players with lower win rate)
pct=np.zeros((S,n))
for s in range(S):
    wr=WR[s]; order=np.argsort(wr); cw=np.cumsum(crowds[s][order]); rankpos=np.empty(n); rankpos[order]=cw-crowds[s][order]
    pct[s]=rankpos  # share of crowd strictly-ish below
mp=pct.mean(0); p10=np.percentile(pct,10,axis=0); top=(pct>0.90).mean(0)
np.save('mp.npy',mp)
print('top dice by mean percentile (rank), over %d crowds'%S)
for i in np.argsort(-mp)[:15]:
    print('%-14s mean pct %.1f%%  bad-case(10th) %.1f%%  P(top10%%) %.0f%%  winrate %.3f'%(name(i),mp[i]*100,p10[i]*100,top[i]*100,WR[:,i].mean()))
for c in ['1,2,2,4,6,6','0,0,2,6,6,7','1,1,3,4,6,6','0,0,5,5,5,6']:
    i=k(c); print('SHOW %-12s mean pct %.1f%% bad %.1f%% top10 %.0f%%'%(c,mp[i]*100,p10[i]*100,top[i]*100))
# out-of-box: high-ranking dice far from every AI/claude suggestion
named=[k(d) for g in ['0,0,5,5,5,6','0,1,5,5,5,5','2,3,4,4,4,4','3,3,3,4,4,4','0,4,4,4,4,5','0,0,0,7,7,7','1,1,2,2,7,8','0,1,1,6,6,7','1,1,1,6,6,6','0,1,2,6,6,6','0,0,2,6,6,7','1,2,2,4,6,6','1,1,3,4,6,6','1,2,3,4,5,6'] for d in [g]]
def dist(i,j): return np.abs(np.sort(D[i])-np.sort(D[j])).sum()
print('\nOUT-OF-BOX (L1 distance >=6 from every named die):')
cnt=0
for i in np.argsort(-mp):
    if min(dist(i,j) for j in named)>=6:
        print('%-14s mean pct %.1f%% bad %.1f%% top10 %.0f%%'%(name(i),mp[i]*100,p10[i]*100,top[i]*100)); cnt+=1
        if cnt==6: break
print('\nFAILURE TESTS: percentile (rank) in extreme crowds')
C=['1,2,2,4,6,6','0,2,2,4,6,7','0,0,2,5,7,7','0,0,2,6,6,7','1,2,3,3,6,6']
def pctile(p,i):
    wr=P@p; return (p[wr<wr[i]].sum()+0.5*p[wr==wr[i]].sum())*100
sc={'flats 35%':{'flat':.35},'high 35%':{'high':.35},'obvious 45%':{'obvious':.45},'claude-copies 25%':{'claude':.25},'normal-die humans 40%':{'human':.40},'smart/equilibrium 35%':{'smart':.35},'baseline':{}}
print('%-24s'%'scenario'+''.join('%14s'%c for c in C))
for nm,ov in sc.items():
    w=mean.copy()
    for g,val in ov.items():
        j=keys.index(g); rest=1-val; others=[x for x in range(len(keys)) if x!=j]; w[others]=w[others]/w[others].sum()*rest; w[j]=val
    p=w@Vg; p/=p.sum()
    print('%-24s'%nm+''.join('%13.0f%%'%pctile(p,k(c)) for c in C))
u=1-pct; pts=30+70*(1-u)/(1+2*u)
ep=pts.mean(0); p10p=np.percentile(pts,10,axis=0)
print('\nEXPECTED POINTS (points curve) over 4000 crowds:')
for i in np.argsort(-ep)[:8]: print('%-14s expected %.1f  bad-case(10th) %.1f  median %.1f'%(name(i),ep[i],p10p[i],np.median(pts[:,i])))
