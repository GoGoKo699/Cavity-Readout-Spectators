"""Finite spin geometry, direct coherent overlaps and worst-input check."""
from itertools import product
from math import exp,log,isclose,sqrt

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def trial(n,m):
    h=[[1]]
    while len(h)<m:
        h=[r+r for r in h]+[r+[-a for a in r] for r in h]
    labels=[1+j%(m-1) for j in range(n)]
    rows=[[r[k] for k in labels] for r in h]
    assert all(not sum(row[j] for row in rows) for j in range(n))
    images=[tuple(dot(r,z) for r in rows) for z in product([-1,1],repeat=n)]
    diameter=max(dot(y,y) for y in images)/m
    assert diameter==sum(labels.count(k)**2 for k in range(1,m))
    loss=0.02
    mean=sum(exp(-loss*sum((a-b)**2 for a,b in zip(u,v))/(2*m))
             for u in images for v in images)/len(images)**2
    assert exp(-loss*diameter) <= mean+1e-13
    print(n,m,diameter,round(mean,7))

if __name__=='__main__':
    for n,m in [(3,4),(6,4),(7,4),(4,8)]:trial(n,m)
    eps=.08
    eta=.93
    energy=log(1/(4*eps*(1-eps)))/(4*eta)
    assert isclose((1-sqrt(1-exp(-4*eta*energy)))/2,eps,abs_tol=1e-13)
    print("Target error verified.")
