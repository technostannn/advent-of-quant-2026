import sys,io,contextlib
sys.argv=['x','5','[.28,.15,.18,.20,.07,.12]']
with contextlib.redirect_stdout(io.StringIO()): exec(open('sim2.py').read())
C=['MDDDTMTM','MDDTMDTM','MDTMDDTM','MTMDTMTD','MTMDTMDT','MMDTTMDT','MDTDMDTM','MDTMDTMT','MDDTMTMT','MTMDTDMT','MDTMDMTT']
def ev(extra,K=250):
    r=np.random.default_rng(5); out=[]
    for k in range(K):
        c=crowd().astype(float); f=sum(extra.values()); c*=1-f
        for q,w in extra.items(): c[ix[q]]+=295*w
        s=M@c.astype(np.float32)
        out.append([pts(c[s>s[ix[q]]+.01].sum()/295) for q in C])
    return np.mean(out,0)
print(' '*34,*C)
for e in [{},{'MDTMDTMT':.1},{'MDTMDTMT':.2},{'MTMTMTMT':.15},{'MTDMTDMT':.15},{'MDTMTDMT':.15},{'MTMTMDTD':.15},{'MMTTMDTD':.1},{'MMTTMMTT':.1},{'MDDTMTMT':.1},{'MDDTMDTM':.1},{'MDTMDDTM':.1},{'MDTMDDTM':.2},{'MDDDTMTM':.1},{'MMDTTMDT':.1},{'MMDTTDMT':.1},{'MTMDTDMT':.1},{'MDTDMTDT':.08}]:
    print(str(e)[:34].ljust(34),*[f'{x:8.0f}' for x in ev(e)])
print('head to head'); 
for a in C: print(a,{b:int(M[ix[a],ix[b]]) for b in C+['MTMTMTMT','MTDMTDMT','MDTMTDMT','MMTTMDTD','MTMTMDTD']})
