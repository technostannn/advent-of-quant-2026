import json,re,sys,random,numpy as np
S=json.load(open('S.json')); sqs=list(S); idx={s:i for i,s in enumerate(sqs)}; n=len(sqs)
A=np.zeros((n,n),int)
for s,v in S.items():
    for t in v: A[idx[s],idx[t]]=1
cur=np.zeros(n,int)
for s,c in re.findall(r'([a-h][1-8]), (\d+)',sys.argv[1]): cur[idx[s]]=int(c)
print('now',cur.sum())
res=[]
for sd in range(200):
    rng=random.Random(sd); cnt=cur.copy()
    total=rng.randint(280,340); greedy_frac=rng.uniform(0.4,0.8)
    hide=['a8','g1','h1','a3','a6']
    while cnt.sum()<total:
        u=rng.random()
        if u<greedy_frac:
            c=3*cnt+A@cnt; m=c.min(); cand=[i for i in range(n) if c[i]<=m+rng.choice([0,1,2])]; cnt[rng.choice(cand)]+=1
        elif u<greedy_frac+0.15: cnt[idx[rng.choice(hide)]]+=1
        else: cnt[rng.randrange(n)]+=1
    res.append(3*cnt+A@cnt)   # crowd if I join this square now (others final)
R=np.array(res); m=R.mean(0); p90=np.percentile(R,90,axis=0)
order=np.argsort(m)
for i in order[:12]: print('%s mean %.1f p90 %.1f  now E=%d sight=%d'%(sqs[i],m[i],p90[i],cur[i],len(S[sqs[i]])))
for s in ['d1','f1','b1','g1']: i=idx[s]; print(s,'mean %.1f p90 %.1f'%(m[i],p90[i]))
