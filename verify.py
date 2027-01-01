from sympy import Matrix as M, Rational as Q, I, eye, trace, re
from itertools import product, permutations, combinations
import random, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
rng=random.Random(401)
def proj(v):
    return v*v.H/(v.H*v)[0]
def check(states):
    a,b,c=states
    s=sum(trace(x*y) for x,y in combinations(states,2))
    s=s.expand()
    d=(1-s+2*re(trace(a*b*c).expand())).expand()
    # Independent inclusion-exclusion of principal minors
    n=a.rows
    def e3(h):
        return sum(h.extract(j,j).det().expand() for j in combinations(range(n),3))
    assert d==sum((-1)**(3-k)*e3(sum(t,eye(n)*0)) for k in (1,2,3) for t in combinations(states,k))
    assert 0<=d<=1
    return s,d
# Fourier amplitude sum. Represent omega by coefficients mod omega^3=1
per=list(permutations(range(3)))
for r in per:
    coeff=[0]*3
    for p in per:
        coeff[sum(i*(p[i]-r[p[i]]) for i in range(3))%3]+=1
    assert coeff[1]==coeff[2]
    assert Q(coeff[0]-coeff[1],27)=={3:Q(2,9),1:-Q(1,9),0:Q(2,9)}[sum(i==r[i] for i in range(3))]
grid=[M.diag(*[Q(x,4) for x in j]) for j in product(range(5),repeat=3) if sum(j)==4]
with open('grid.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['A','B','C','S','D','delta','L'])
    for ids in combinations(range(len(grid)+2),3):
        ids=[x-i for i,x in enumerate(ids)]
        t=[grid[i] for i in ids]
        s,d=check(t)
        g=min(1-trace(x*y) for x,y in combinations(t,2))
        l=min(sum(t,eye(3)*0).diagonal())
        assert 2*g*l<=27*d and 4*d<=l*(3-l)**2
        w.writerow([*(str(list(x.diagonal())) for x in t),s,d,g,l])
with open('complex.txt','w') as f:
    for n in (3,4,6):
        for _ in range(8):
            def draw():
                h=M(n,2,lambda i,j:rng.randint(-2,2)+I*rng.randint(-2,2))
                return (h*h.H/trace(h*h.H)).expand()
            t=[draw() for i in range(3)]
            s,d=check(t)
            print(t,s,d,file=f)
            import numpy as np
            l=sum(np.linalg.eigvalsh(np.array(sum(t,eye(n)*0),complex))[:-2])
            g=min(float(1-trace(x*y).expand()) for x,y in combinations(t,2))
            assert 2*g*l/27-1e-10<=float(d)<=min(l,1)*(3-min(l,1))**2/4+1e-10
for sign,expect in [(1,Q(1,2)),(-1,0)]:
    G=(eye(3)*(1-sign*Q(1,2))+M.ones(3)*sign/2)
    assert G.det()==expect
x=[i/100 for i in range(101)]
plt.figure(figsize=(6,3))
plt.plot(x,[u*(3-u)**2/4 for u in x],label='Lifted trine (upper envelope)')
for t in (0,1/10,1/3):
    plt.plot([.5,.5],[t/2,t/2],'o',label=f'Duplicate family, t = {t:.3g}')
plt.xlabel('Total leakage L')
plt.ylabel('Determinant signal D')
plt.legend(fontsize=8)
plt.tight_layout()
plt.savefig('bounds.png',dpi=190)
print('PASS 680 diagonal multisets, 24 complex triples, 6 Fourier coefficients, 2 Gram controls')
