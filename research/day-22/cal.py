exec(open('a.py').read().split("M={'my best")[0])
d19=np.array([8,5,11,20,13,17,13,12,16,8,19,22,14,10,2,17,7,8,6,3,10,1,3,3,4,10,4,3,1,4,11,3,3,4,3,2,5,2,0,2,0,1,1,2,1,0,1,1,0,1,1,0,0,0,0,0,2,1,1],float)
real=np.zeros(101); real[1:60]=d19; real=nz(real)
def pts(c,N):
    F=np.cumsum(c)-c;sc=100*(F+.5*c)/N-x;o=np.argsort(-sc);a=np.zeros(101);a[o]=np.cumsum(c[o])-c[o];u=a/N;return 30+70*(1-u)/(1+2*u),sc
def low(mode):
    if mode=='as D19': return real
    if mode=='half D19 climb':
        p=np.zeros(101)
        for k in range(1,60): p[int(k*.6)]+=real[k]
        return .85*p/p.sum()+.15*spikes({0:1})
    return spikes({0:3,1:3,2:4,3:3,4:1,5:1,6:3,7:2,8:1,10:1,11:1,12:1,13:2,16:1})
def hi(): return nz(.45*spikes({50:1,51:3,52:1.5,53:1,54:1.3,55:1,56:.6,60:.5,61:.8})+.45*nz(ROUND(tri(60,80))*np.exp(-((x-rng.uniform(67,74))/5)**2/2)+1e-9*(x>59))+.10*spikes({80:1,85:.6,90:.8,99:1,100:3}))
C=[6,8,11,13,14,16,17,18,19,21,22,23,26,31,36,41,56,76,78]
print('rank points; low group behaves..  | share bidding 50+'); print('%-30s'%'',*['%5d'%c for c in C],' best')
tot=[]
for mode,wm in (('AI numbers copied',.25),('half D19 climb',.45),('as D19',.30)):
    for h,wh in ((.2,.2),(.35,.35),(.5,.3),(.65,.15)):
        e=np.zeros(101)
        for s in range(1200):
            hh=np.clip(rng.normal(h,.05),.05,.85); p=.9*((1-hh)*nz(low(mode)*rng.gamma(2,1,101))+hh*hi())+.1/101; e+=pts(rng.multinomial(320,nz(p)).astype(float),320)[0]
        e/=1200; tot.append((wm*wh,e)); print('%-22s| %2d%%   '%(mode,h*100),*['%5.0f'%v for v in e[C]],' ',np.argsort(-e)[:3])
E=sum(w*e for w,e in tot); print('%-30s'%'WEIGHTED',*['%5.1f'%v for v in E[C]],' ',np.argsort(-E)[:8]); A=np.array([e for _,e in tot]); print('%-30s'%'worst',*['%5.0f'%v for v in A.min(0)[C]])
