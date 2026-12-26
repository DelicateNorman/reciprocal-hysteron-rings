"""Exhaustive small encodings, open chains and negative controls."""
from copy import deepcopy
from itertools import product
import random, json
from pathlib import Path
from ring import need,build,advance,code,replay,family,greedy,events,scheduled,validate
from local import check

def test_step(d,types,bits,chain=False):
    validate(d,chain)
    x=d['start']
    for flag in ('up','down'):
        a,w=d[flag],d['right']
        y=scheduled(x,a,w,events(a,w))
        need(y==greedy(x,a,w))
        if flag=='up':
            need(y==code(bits,types,True))
        else:
            dest=([0]+list(bits[:-1])) if chain else advance(bits,types)
            need(y==code(dest,types))
        x=y

def examples():
    count=0
    for m in range(1,7):
        for pairs in product(product([4,5],[0,1]),repeat=m):
            types,bits=zip(*pairs)
            test_step(build(types,bits,1),types,bits)
            count+=1
    print(count,'typed ring words checked on both sweeps')
    count=0
    for m in range(1,9):
        for bits in product([0,1],repeat=m):
            types=[4]*m
            test_step(build(types,bits,1,True),types,bits,True)
            count+=1
    print(count,'open-chain words checked')
    for m in range(1,33):
        history=replay(family(m))
        need(len(history)==2*m)
    print("least periods 2 through 64 by twos verified")
    for m in [1,2,4,8]:
        d=family(m)
        for b in product([0,1],repeat=m):
            d['start']=code(b,[4]*(m-1)+[5])
            replay(d)
    print("all encoded starts verified for m = 1,2,4,8")

def negative():
    c=json.loads(Path('cells.json').read_text())
    cases=[]
    for k,j,v in [('up',1,0),('down',3,-12),('right',1,-1),('up',0,True),
                  ('right',0,19),('down',2,-55)]:
        t=deepcopy(c)
        t['4'][k][j]=v
        cases.append((check,t))
    for key,j,v in [('up',0,0),('right',0,0),('down',0,None),
                    ('start',0,2),('up',0,False),('right',-1,-2)]:
        t=family(4)
        t[key][j]=v
        cases.append((replay,t))
    t=family(4)
    t['up'][1]=t['up'][0]
    cases.append((replay,t))
    for p in (1,7,9,16,True):
        cases.append((replay,dict(family(4),period=p)))
    for func,x in cases:
        try:func(x)
        except ValueError:continue
        raise AssertionError(('bad data passed',x))
    print(len(cases),'invalid certificates rejected')

def random_check():
    rng=random.Random(622561)
    for _ in range(800):
        n=rng.randint(3,13)
        s=5*n
        w=[rng.randint(1,15)*s for _ in range(n)]
        x=[rng.randrange(2) for _ in range(n)]
        for sweep in range(2):
            a=[rng.randint(-32,2)*s+j+1 for j in range(n)]
            y=greedy(x,a,w)
            need(y==scheduled(x,a,w,events(a,w)))
            x=y
    print('1600 unstructured half-sweeps matched')

if __name__=='__main__':
    examples()
    negative()
    random_check()
