blocked={'c8','h7','c6','h6','c5','g5','a4','d3','g2','e1'}
F='abcdefgh'
sq=[f+str(r) for r in range(1,9) for f in F]
free=[s for s in sq if s not in blocked]
def sees(s):
    f=F.index(s[0]); r=int(s[1]); out=[]
    for df,dr in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]:
        x,y=f+df,r+dr
        while 0<=x<8 and 1<=y<=8:
            t=F[x]+str(y)
            if t in blocked: break
            out.append(t); x+=df; y+=dr
    return out
S={s:sees(s) for s in free}
for r in range(8,0,-1):
    print(r,' '.join(('##' if F[f]+str(r) in blocked else '%2d'%len(S[F[f]+str(r)])) for f in range(8)))
print('  ',' '.join(' '+c for c in F))
print(sorted(((len(v),k) for k,v in S.items()))[:12])
import json; json.dump(S,open('S.json','w'))
