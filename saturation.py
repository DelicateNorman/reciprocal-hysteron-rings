"""Local preparation, observable period, and arbitrary concatenations from saturation."""
from ring import *
from local import site
from fractions import Fraction as F

def count_period(values):
    for t in range(1,len(values)+1):
        if all(values[j]==values[(j+t)%len(values)] for j in range(len(values))):
            return t
    raise ValueError('empty list')

def first(c):
    events0={4:[-173,-4,-20,-4],5:[-88,-7,-77,-45,-4]}
    margins=[]
    for a,b,d in product([4,5],repeat=3):
        times=[events0[a][-1]]+events0[b]+[events0[d][0]]
        w=[c[str(a)]['right'][-1]]+c[str(b)]['right']
        for i,u in enumerate(c[str(b)]['up']):
            margins+=site(times[i+1],u,w[i],w[i+1],times[i],times[i+2])
    need(min(margins)>6*F(1,2))
    print('preparation at saturation, minimum margin',min(margins))

def from_zero(data,dual=True):
    n=validate(data)
    x=[0]*n
    w=data['right']
    seq=[(data[k],events(data[k],w)) for k in ['up','down']]
    times={}
    counts=[]
    while tuple(x) not in times:
        times[tuple(x)]=len(counts)
        for j,(a,z) in enumerate(seq):
            y=scheduled(x,a,w,z)
            if dual:need(y==greedy(x,a,w))
            if j==0:counts.append(n-sum(y))
            x=y
    r=times[tuple(x)]
    return r,len(counts)-r,count_period(counts[r:]),counts

if __name__=='__main__':
    first(json.loads(Path('cells.json').read_text()))
    for m in range(1,33):
        d=family(m)
        transient,p,t,w=from_zero(d)
        n=4*m+1
        need(p==t==2*m and w==[n-min(j,2*m-j) for j in range(len(w))])
    print('32 rings from saturation have the predicted triangular response')
    d=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'sample.json').read_text())
    r,p,t,w=from_zero(d)
    print('return transient',r,'configuration period',p,'count period',t,'peak counts',w)
