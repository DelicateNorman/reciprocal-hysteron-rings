"""Direct field sweep. Check physical spin strings with jitter, without importing the replay engine."""
import json,random
from pathlib import Path

def require(test):
    if not test:
        raise ArithmeticError('physical replay failed')

def sweep(s,up,w,u,d):
    n=len(w)
    H=1000*1000003
    last=-H if up else H
    s=list(s)
    while True:
        choices=[]
        for i in range(n):
            j=(i+1)%n
            interaction=w[i-1]*s[i-1]+w[i]*s[j]
            high=H+u[i]+interaction
            low=-H-d[i]-w[i-1]-w[i]+interaction
            require(low<0<high)
            if up and not s[i] and high<H:
                choices.append((high,i))
            if not up and s[i] and low>-H:
                choices.append((low,i))
        if not choices:
            return s
        v,i=(min if up else max)(choices)
        require(v>last if up else v<last)
        last=v
        s[i]=int(up)

def jitter(types,cells,gen):
    scale=1000003
    while True:
        rows=[]
        for k in ['right','up','down']:
            rows.append([scale*a+gen.randint(-499999,499999)
                         for t in types for a in cells[str(t)][k]])
        w,u,d=rows
        def generic(a):
            occupied=set([0])
            for i,h in enumerate(a):
                v={h,h+w[i-1],h+w[i],h+w[i-1]+w[i]}
                if v & occupied:return False
                occupied.update(v)
            return True
        if generic(u) and generic(d):return rows

def high(bits,types):
    return [b if j==2 else 1 for b,t in zip(bits,types) for j in range(t)]

def low(bits,types):
    return [int(j==1-b) for b,t in zip(bits,types) for j in range(t)]

if __name__=='__main__':
    cells=json.loads(Path('cells.json').read_text())
    rng=random.Random(315009)
    for trial in range(400):
        m=rng.randint(1,11)
        types=[rng.choice((4,5)) for _ in range(m)]
        rows=jitter(types,cells,rng)
        bits=[rng.randrange(2) for _ in types]
        require(sweep([0]*sum(types),True,*rows)==[1]*sum(types))
        a=sweep(low(bits,types),True,*rows)
        require(a==high(bits,types))
        out=[(b+t)%2 for b,t in zip(bits,types)]
        require(sweep(a,False,*rows)==low(out[-1:]+out[:-1],types))
    print('400 independently perturbed mixed rings checked in physical coordinates')
    d=json.loads(Path('sample.json').read_text())
    rows=[d[k] for k in ['right','up','down']]
    s=[0]*33
    for j in range(48):
        s=sweep(s,True,*rows)
        require(sum(s)==25+abs(j%16-8))
        s=sweep(s,False,*rows)
        require(sum(s)==8)
    print('48 drive cycles checked at both reversals on the 33-site sample')
