"""Reconstruct signed discrepancy paths on the periodic lift and check winding."""
from fractions import Fraction as F
from ring import *

def history(data):
    n=validate(data)
    hist=replay(data)
    y=hist[0][:]
    records=[]
    for i in range(len(hist)):
        need(y==hist[i])
        for down,key in enumerate(('up','down')):
            a=data[key]
            w=data['right']
            for v,j in events(a,w):
                # Gauge acts on physical bits, stored in complemented form on the second half.
                row=[s^(i%2)^down for i,s in enumerate(y*(2 if n%2 else 1))]
                records.append(row)
                if a[j]+w[j-1]*y[j-1]+w[j]*y[(j+1)%n]<=v:
                    y[j]=1
            y=[1-s for s in y]
    need(y==hist[0])
    return records,len(records)//len(hist)

def one(H,steps,k,side):
    M=len(H[0])
    def differs(j,x):
        return H[j%len(H)][x%M]==side and H[(j+k*steps)%len(H)][x%M]!=side
    j=0
    x=next(r for r in range(M) if differs(j,r))
    seen={}
    while (j%len(H),x%M) not in seen:
        seen[j%len(H),x%M]=j,x
        x=next(i for i in (x,x-1,x+1) if differs(j-1,i))
        j-=1
    t0,x0=seen[j%len(H),x%M]
    return F((x0-x)*steps,(t0-j)*M)

def verify(data):
    H,L=history(data)
    p=data['period']
    M=len(H[0])
    velocities={one(H,L,k,z) for k in range(1,p) for z in (0,1)}
    need(len(velocities)==1)
    speed=velocities.pop()
    varying=min(sum(len({row[i] for row in H[t::L]})>1 for i in range(M)) for t in range(L))
    need(speed.denominator%p==0 and speed.denominator<=varying and speed.denominator<M)
    print("sites",len(data["up"]),"period",p,"winding per cycle",speed,"fewest varying lifted sites",varying)

if __name__=='__main__':
    for n in [1,2,3,4,5,8]:
        verify(family(n))
