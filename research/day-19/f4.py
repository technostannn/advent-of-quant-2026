import numpy as np
W=np.fromfile('W5000.bin',dtype=np.float32).reshape(100,100,100)
def pay(p): p=np.array(p,float); p/=p.sum(); return np.einsum('abc,b,c->a',W,p,p)
# empirical AI answers: first answers (most players) weight 2, follow-ups weight 1
first=[57,37,1,15,1,12,28,26,1]          # 8 gemini + chatgpt
deep=[2,3,1,10,2,16]
def build(extra=None,noise=0.12,spread=1):
    p=np.ones(100)*1e-9
    for a in first: p[max(0,a-1-spread):a+spread]+=2
    for a in deep:  p[max(0,a-1-spread):a+spread]+=1
    if extra:
        for k,w in extra.items(): p[k-1]+=w*p.sum()
    p/=p.sum(); p=p*(1-noise)+noise/100; return p
S={'empirical AI':build(),'+ humans at 4-7 (20%)':build({4:.05,5:.05,6:.05,7:.05}),
   '+ counters 8-12 (20%)':build({8:.04,9:.04,10:.04,11:.04,12:.04}),'+ more 1s (20%)':build({1:.2})}
V={k:pay(p) for k,p in S.items()}
for k,v in V.items(): print('%-24s'%k,'best',[int(i+1) for i in np.argsort(-v)[:6]])
print('a  ',*['%13s'%k[:13] for k in S],'  min')
for a in [3,5,8,10,11,12,13,14,16,17,18,20,27,29]:
    s=[V[k][a-1] for k in S]; print('%2d '%a,*['%13.3f'%x for x in s],'  %.3f'%min(s))
