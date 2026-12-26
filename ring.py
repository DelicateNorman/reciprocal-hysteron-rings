"""Replay generic reciprocal inhibitory rings. All input parameters are integers."""
from itertools import product
import json,sys
from pathlib import Path
from local import need

def validate(data,chain=False):
    need(type(data) is dict and set(data)=={'right','up','down','start','period'})
    n=len(data['right'])
    need(n>=3 and type(data['period']) is int and data['period']>=1)
    for k in ('right','up','down','start'):
        row=data[k]
        need(type(row) is list and len(row)==n and all(type(v) is int for v in row))
    need(all(x in (0,1) for x in data['start']))
    w=data['right']
    need(min(w[:-1])>0 and (w[-1]==0 if chain else w[-1]>0))
    for p in ('up','down'):
        levels={}
        for i,a in enumerate(data[p]):
            for x,y in product([0,1],repeat=2):
                z=a+x*w[i-1]+y*w[i]
                need(z!=0 and levels.setdefault(z,i)==i)
    return n

def greedy(x,a,w):
    n=len(x)
    x=x.copy()
    last=None
    while True:
        candidates=[(a[i]+w[i-1]*x[i-1]+w[i]*x[(i+1)%n],i) for i in range(n) if not x[i]]
        if not candidates:break
        t,j=min(candidates)
        if t>=0:break
        need(last is None or last<t)
        x[j]=1
        last=t
    return [1-v for v in x]

def events(a,w):
    seq=set()
    for i,b in enumerate(a):
        for l,r in product([0,1],repeat=2):
            q=b+w[i-1]*l+w[i]*r
            if q<0:seq.add((q,i))
    return sorted(seq)

def scheduled(x,a,w,seq):
    n=len(x)
    x=x.copy()
    for t,i in seq:
        if a[i]+w[i-1]*x[i-1]+w[i]*x[(i+1)%n]<=t:
            x[i]=1
    return [1-v for v in x]

def replay(data,dual=True):
    n=validate(data)
    w=data['right']
    x=data['start']
    z=[(a,events(a,w)) for a in (data['up'],data['down'])]
    history=[]
    for _ in range(data['period']):
        history.append(x)
        for a,seq in z:
            y=scheduled(x,a,w,seq)
            if dual:need(y==greedy(x,a,w))
            x=y
        if x==data['start']:break
    need(x==data['start'] and len(history)==data['period'])
    return history

def code(bits,types,down=False):
    return sum((([0,0,1-b]+[0]*(m-3) if down else [b,1-b]+[0]*(m-2))
                for b,m in zip(bits,types)),[])

def advance(bits,types):
    return [bits[i-1]^(types[i-1]%2) for i in range(len(bits))]

def build(types,bits,period,chain=False):
    cells=json.loads(Path(__file__).with_name("cells.json").read_text())
    n=sum(types)
    s=4*(n+1)
    data={}
    for k in ('right','up','down'):
        arr=sum((cells[str(t)][k] for t in types),[])
        if chain:
            need(all(t==4 for t in types))
            if k=='right':arr[-1]=0
            if k=='up':arr[-1]=-16
        data[k]=[s*v+(i+1 if k!='right' else 0) for i,v in enumerate(arr)]
    data.update(start=code(bits,types),period=period)
    return data

def family(m):
    need(type(m) is int and m>=1)
    return build([4]*(m-1)+[5],[0]*m,2*m)

if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='make':
        print(json.dumps(family(int(sys.argv[2])),indent=1))
    else:
        d=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'sample.json').read_text())
        h=replay(d)
        print(len(d['up']),'sites, least period',len(h))
