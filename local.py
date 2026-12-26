"""Exact local event times for arbitrary cyclic concatenations."""
import json,sys
from pathlib import Path
from itertools import product
from fractions import Fraction as F

def need(ok):
    if not ok:
        raise ValueError("failed certificate")

def timing(down,L,x,prevL,prev,nextbit):
    # None means initially active, "off" means inactive throughout.
    if not down:
        a=None if x else (-73 if prevL==4 else -37)
        if L==4:
            return [a,-4 if x else None,-20 if x else "off",-4 if x else -16]
        a=None if x else (-72 if prevL==4 else -36)
        return [a,-7 if x else None,-77 if x else "off",
                (-45 if x else -73) if nextbit else (-8 if x else -36),
                -4 if nextbit else -77]
    y=prev^(prevL%2)
    a="off" if y else -44
    if L==4:
        return [a,(-40 if x else -28) if y else "off",
                (-24 if y else -36) if x else None,-52 if x else -4]
    return [a,-12 if y else "off",-69 if x else None,
            -101 if x else -36,-4 if x else -77]

def site(time,base,L,R,tL,tR):
    if time is None:
        return []
    gaps=[]
    def val(t):
        return base+sum(w for w,z in [(L,tL),(R,tR)] if z is None or
                        (z!="off" and (t=="off" or z<t)))
    if time=="off":gaps.append(val(time))
    else:
        need(type(time) is int and time==val(time))
        gaps.append(-time)
    for z in (tL,tR):
        if z is None or z=="off":continue
        if time!="off":
            gaps.append(abs(z-time))
        if time=="off" or z<time:
            gaps.append(val(z)-z)
    need(min(gaps)>0)
    return gaps

def check(cells):
    need(set(cells)=={'4','5'})
    for l in (4,5):
        d=cells[str(l)]
        need(set(d)=={'up','down','right'})
        need(all(type(a) is list and len(a)==l and all(type(k) is int for k in a) for a in d.values()))
        need(min(d['right'])>0)
    gaps=[]
    cases=0
    for down in (False,True):
        for window in product(product([4,5],[0,1]),repeat=5):
            def row(i):
                L,x=window[i]
                return timing(down,L,x,*window[i-1],window[i+1][1])
            L,x=window[2]
            times=[row(1)[-1]]+row(2)+[row(3)[0]]
            cell=cells[str(L)]
            W=[cells[str(window[1][0])]['right'][-1]]+cell['right']
            A=cell["down" if down else "up"]
            prevL,prev=window[1]
            y=prev^(prevL%2)
            lower=[x,1-x]+[0]*(L-2)
            upper=[0,0,1-x]+[0]*(L-3)
            initial=upper if down else lower
            final=[y,1-y]+[0]*(L-2) if down else upper
            for i in range(L):
                need((times[i+1] is None)==bool(initial[i]))
                need((times[i+1]=="off")==bool(final[i]))
                gaps+=site(times[i+1],A[i],W[i],W[i+1],times[i],times[i+2])
                cases+=1
    need(min(gaps)>6*F(1,2))
    return cases,min(gaps)
if __name__=="__main__":
    print("local checks, minimum margin",check(json.loads(Path(sys.argv[1] if len(sys.argv)>1 else "cells.json").read_text())))
