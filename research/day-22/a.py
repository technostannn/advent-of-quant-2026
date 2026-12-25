import numpy as np
rng=np.random.default_rng(22); x=np.arange(101)
def spikes(d,s=0.0):
    p=np.zeros(101)
    for k,w in d.items(): p[k]+=w
    return p/p.sum()
def tri(lo,hi,dec=0.0):
    p=np.where((x>=lo)&(x<=hi),np.exp(-dec*(x-lo)),0.); return p/p.sum()
ROUND=lambda p:p*np.where(x%10==1,2.2,np.where(x%5==0,1.3,1))
def nz(p): return p/p.sum()
def groups():
    # low AI answers (Gemini), random escalation speed of the "step over" crowd
    low=spikes({0:rng.uniform(1,3),1:rng.uniform(1.5,3.5),2:rng.uniform(2,4),3:rng.uniform(1.5,3),4:1,5:1,6:rng.uniform(1,3),7:1})
    esc=nz(ROUND(tri(7,rng.integers(15,30),rng.uniform(0.02,0.15))))
    mid=nz(ROUND(tri(21,50)))
    fifty=spikes({50:1,51:rng.uniform(2,4),52:1.5,53:1.2,54:1,55:1,56:.6,57:.5,60:.6,61:.8})
    hi=nz(ROUND(tri(60,80))*np.exp(-((x-rng.uniform(67,74))/rng.uniform(3,7))**2/2)+1e-9*(x>59))
    top=spikes({**{k:.5 for k in range(76,99)},99:1,100:3})
    uni=np.ones(101)/101
    return np.array([low,esc,mid,fifty,hi,top,uni])
def run(mean,S=6000,conc=14,N=320):
    W=rng.dirichlet(np.array(mean)*conc,size=S); pts=np.zeros((S,101)); sc=np.zeros((S,101))
    for s in range(S):
        c=rng.multinomial(N,nz(W[s]@groups())).astype(float)
        F=np.cumsum(c)-c; score=100*(F+.5*c)/N-x; sc[s]=score
        o=np.argsort(-score); ahead=np.zeros(101); ahead[o]=np.cumsum(c[o])-c[o]
        u=ahead/N; pts[s]=30+70*(1-u)/(1+2*u)
    return pts,sc
M={'my best guess':[.27,.15,.12,.14,.17,.06,.09],
   'Gemini-heavy (very low)':[.42,.18,.08,.10,.10,.05,.07],
   'Claude-heavy (high)':[.17,.12,.12,.14,.30,.07,.08],
   'overbids like Day 14':[.12,.08,.12,.20,.33,.10,.05],
   'people avoid low, middle':[.14,.12,.22,.24,.14,.06,.08],
   'low crowd escalates (Day 19)':[.18,.32,.14,.10,.12,.05,.09]}
P={k:run(v) for k,v in M.items()}
E=np.array([P[k][0].mean(0) for k in M]); B=np.array([np.percentile(P[k][0],10,axis=0) for k in M])
print('EXPECTED POINTS'); print('bid  '+' '.join('%10s'%k[:10] for k in M)+'   avg  worst')
for b in list(range(0,32))+[36,41,46,52,54,56,58,62,64,66,68,70,72,74,76,77,78,80,82,85,90]:
    print('%3d  '%b+' '.join('%10.1f'%e for e in E[:,b])+' %6.1f %5.1f'%(E[:,b].mean(),E[:,b].min()))
print('top avg',np.argsort(-E.mean(0))[:12]); print('top worst',np.argsort(-E.min(0))[:12])
np.save('E.npy',E)
