import json,random,numpy as np
S=json.load(open('S.json')); sqs=list(S); idx={s:i for i,s in enumerate(sqs)}; n=len(sqs)
A=np.zeros((n,n),int)
for s,v in S.items():
    for t in v: A[idx[s],idx[t]]=1
def crowd(cnt): return 3*(cnt-1).clip(0)+A@cnt   # for an elf ON square (others): E=cnt-1
def final_crowd_if_join(cnt): return 3*cnt + A@cnt  # someone joining a square
def run(P=320, frac_ai=0.4, ai=('a8','g1','h1','a3','a6'), frac_rand=0.15, seed=0):
    rng=random.Random(seed); cnt=np.zeros(n,int)
    order=['ai']*int(P*frac_ai)+['rand']*int(P*frac_rand); order+=['greedy']*(P-len(order)); rng.shuffle(order)
    for t in order:
        if t=='ai': cnt[idx[rng.choice(ai)]]+=1
        elif t=='rand': cnt[rng.randrange(n)]+=1
        else:
            c=final_crowd_if_join(cnt); m=c.min(); cand=[i for i in range(n) if c[i]==m]; cnt[rng.choice(cand)]+=1
    return cnt
res={}
for name,kw in {'ai40':{},'ai20':{'frac_ai':0.2},'ai60':{'frac_ai':0.6},'greedy':{'frac_ai':0,'frac_rand':0.1},'ai40 wider':{'ai':('a8','g1','h1','a3','a6','a5','b5','d1','f1','g6')}}.items():
    tot=np.zeros(n)
    for sd in range(20):
        cnt=run(seed=sd,**kw); tot+= 3*cnt + A@cnt   # crowd I'd face joining at the end (approx for early joiner: others final)
    res[name]=tot/20
order=sorted(range(n),key=lambda i: np.mean([res[k][i] for k in res]))
print('square  '+'  '.join('%10s'%k for k in res))
for i in order[:15]: print('%-6s'%sqs[i],'  '.join('%10.1f'%res[k][i] for k in res))
