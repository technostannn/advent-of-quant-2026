# cython: language_level=3
cdef double call(f,int peek,int coins,list b,list o):
    try: r=f(peek,coins,b,o)
    except Exception as e:
        return -1
    if r<0: return -2
    return r
def game(f,g,list order,int c0=2525):
    cdef int ca=c0,cb=c0,sa=0,sb=0,w=0,x,y,v,ea=0,eb=0
    ba=[];bb=[];oa=[];ob=[]
    for v in order:
        r=call(f,v if w==1 else 0,ca,ba,oa)
        if r<0: ea+=1;r=0
        x=<int>r
        r=call(g,v if w==2 else 0,cb,bb,ob)
        if r<0: eb+=1;r=0
        y=<int>r
        if x>ca:x=ca
        if y>cb:y=cb
        if x>y: ca-=x;sa+=v;oa.append(v);w=1
        elif y>x: cb-=y;sb+=v;ob.append(v);w=2
        else: w=0
        ba.append([x,y]);bb.append([y,x])
    return sa,sb,ca,cb,ea,eb
