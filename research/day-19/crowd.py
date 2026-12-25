import numpy as np
W=np.fromfile('W5000.bin',dtype=np.float32).reshape(100,100,100)
def pay(p): p=p/p.sum(); return np.einsum('abc,b,c->a',W,p,p)
def mix(d,noise=0.15,spread=1.0):
    p=np.zeros(100)
    for k,w in d.items():
        for j in range(100):
            p[j]+=w*np.exp(-0.5*((j+1-k)/spread)**2)
    p=p/p.sum()*(1-noise); p+=noise/100; return p
S={
 'AI-even (1,37,57 + default30)': {1:.25,37:.2,57:.2,30:.15,31:.05,41:.05,50:.1},
 'ChatGPT-heavy (1)':            {1:.4,37:.15,57:.15,30:.1,50:.1,58:.1},
 'Gemini-heavy (57/58)':         {1:.15,37:.15,57:.3,58:.15,30:.1,50:.15},
 'default-heavy (30/31)':        {1:.2,30:.3,31:.1,37:.15,57:.15,50:.1},
 'escalated (+1s: 2,38,58,59)':  {1:.15,2:.1,37:.1,38:.1,57:.15,58:.15,59:.1,30:.05,50:.1},
}
cands=[1,2,3,4,5,6,7,8,9,10,31,32,38,39,42,51,52,58,59,60,61]
P={k:mix(v) for k,v in S.items()}
V={k:pay(p) for k,p in P.items()}
print('%-32s'%'scenario',' top5 BR')
for k,v in V.items(): print('%-32s'%k,[(i+1,round(float(v[i]),3)) for i in np.argsort(-v)[:6]])
print()
print('a   ',*['%8s'%k.split()[0] for k in S],'  min  avg')
rows=[]
for a in range(1,100):
    s=[V[k][a-1] for k in S]; rows.append((np.mean(s),a,s))
for m,a,s in sorted(rows,reverse=True)[:15]: print('%3d'%a,*['%8.3f'%x for x in s],'%6.3f %6.3f'%(min(s),m))
print('\nSTRESS: add copycats at early numbers')
base=S['AI-even (1,37,57 + default30)']
for name,add in {'10% at 2':{2:.1},'15% at 3-4':{3:.08,4:.07},'25% at 2-5':{2:.07,3:.07,4:.06,5:.05},'15% at 5-7':{5:.05,6:.05,7:.05},'mass 1 (40%)+copy 3/4 15%':{1:.4,3:.08,4:.07}}.items():
    d=dict(base); 
    for k,w in add.items(): d[k]=d.get(k,0)+w
    v=pay(mix(d)); print('%-28s'%name,'BR',[(i+1,round(float(v[i]),3)) for i in np.argsort(-v)[:5]],' a3 %.3f a4 %.3f a5 %.3f a6 %.3f a7 %.3f'%tuple(v[2:7]))
