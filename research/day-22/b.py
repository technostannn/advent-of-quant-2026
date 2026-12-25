exec(open('a.py').read().split("P={k:run")[0])
def runc(mean,cp,S=3000,N=320):
    g0=groups
    W=rng.dirichlet(np.array(mean)*14,size=S); pts=np.zeros((S,101))
    cop=spikes({11:1,12:2,13:2.5,14:1,15:.7})
    for s in range(S):
        share=rng.uniform(.5,1.5)*cp
        p=(1-share)*nz(W[s]@groups())+share*cop
        c=rng.multinomial(N,nz(p)).astype(float); F=np.cumsum(c)-c; sc=100*(F+.5*c)/N-x
        o=np.argsort(-sc); a=np.zeros(101); a[o]=np.cumsum(c[o])-c[o]; u=a/N; pts[s]=30+70*(1-u)/(1+2*u)
    return pts.mean(0)
C=[11,12,13,14,15,16,17,18,22,77]
for cp in (0,.05,.10,.15):
    e=np.array([runc(v,cp) for v in M.values()])
    print('copies %2d%%'%(cp*100),' '.join('%d:%.1f/%.0f'%(b,e[:,b].mean(),e[:,b].min()) for b in C),' best avg',np.argsort(-e.mean(0))[:4])
# real past histograms as stand-in crowds
d19=[8,5,11,20,13,17,13,12,16,8,19,22,14,10,2,17,7,8,6,3,10,1,3,3,4,10,4,3,1,4,11,3,3,4,3,2,5,2,0,2,0,1,1,2,1,0,1,1,0,1,1,0,0,0,0,0,2,1,1]
f17=[9,2,4,4,2,11,3,3,1,1,6,3,3,2,3,5,4,3,4,2,2,1,2,0,1,3,2,1,0,5,4,1,4,1,6,6,4,5,5,14,5,11,10,1,10,6,12,6,7,25,21,21,19,11,6,5,4,3,2,4,0,1,5,0,0,1,1,1,1,1,0,0,1,0,1,0,0,0,0,1]
d4=[2,0,0,0,0,0,0,0,2,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,1,1,1,1,4,7,1,5,3,2,12,17,24,28,25,39,17,11,12,21,23,8,6,5,2,7,8,5,10,5,15,8,5,2,3,15,11,6,13,3,8,5,17,1,4,1,4,0,0,1,3,1,0,1,2,5,0,2,3,5,6,2,1,3,3,6,7,4,4,5,5,14]
for n_,h in (('D19 arrivals',d19),('D17 first height',f17),('D4 duel step',d4)):
    c=np.zeros(101); c[1:1+len(h)]=h; N=c.sum(); F=np.cumsum(c)-c; sc=100*(F+.5*c)/N-x; o=np.argsort(-sc)
    a=np.array([c[sc>sc[b]].sum()/N for b in range(101)])
    print(n_,'best',o[:4],' share ahead of: 12 %.2f 16 %.2f 77 %.2f'%(a[12],a[16],a[77]))
