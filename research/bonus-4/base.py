import numpy as np, ctypes as C
L=C.CDLL('./sim.so'); D=C.POINTER(C.c_double)
NAMES=['equilibrium mix','Claude tilt','Gemini A','Gemini B','Gemini deep','ChatGPT','lowest empty','1-3 random','1-10 random','copy winner','eq avoid-crowd','geometric','go-to-crowded','most crowded']
MIX={'best guess':[30,12,8,10,8,8,4,2,2,2,6,4,3,1],'textbook-heavy':[55,12,5,6,3,4,2,1,1,1,4,4,2,0],'reactive-heavy':[14,8,14,14,12,12,8,2,2,4,8,2,0,0],
 'counter-heavy':[22,22,5,6,5,6,3,1,1,2,5,2,14,6]}
def run(mix,rooms,me,seed=1,data=False):
    m=np.array(mix,float); w=np.zeros(14); c=np.zeros(14)
    if data:
        H=np.zeros((rooms*20,13),np.int8); Q=np.zeros((rooms*20,12),np.int8); no=C.c_int()
        L.run(m.ctypes.data_as(D),rooms,me,C.c_uint64(seed),w.ctypes.data_as(D),c.ctypes.data_as(D),H.ctypes.data_as(C.c_void_p),Q.ctypes.data_as(C.c_void_p),C.byref(no)); return w/np.maximum(c,1),H,Q
    L.run(m.ctypes.data_as(D),rooms,me,C.c_uint64(seed),w.ctypes.data_as(D),c.ctypes.data_as(D),None,None,None); return w/np.maximum(c,1)
if __name__=='__main__':
    R={k:run(v,60000,0,7) for k,v in MIX.items()}
    print('%-18s'%'wins per 100 rounds',*['%15s'%k for k in R])
    for i,n in enumerate(NAMES): print('%-18s'%n,*['%15.2f'%(100*R[k][i]) for k in R])
    w,H,Q=run(MIX['best guess'],150000,0,3,True)
    m=H[:,0]>1; print('\nwin chance (%) if you pick k, by how many picked k last round')
    print('k   '+' '.join('%6s'%s for s in ['0','1','2','3','4','5+']))
    for k in range(1,10): print(k,'  ',' '.join('%6.2f'%(100*Q[m&(H[:,k]==c),k-1].mean()) for c in range(6)))
    print('round 1:',np.round(100*Q[H[:,0]==1].mean(0)[:10],2))
