"""Exact rational SH-G controls, including scaled octant matrices."""
from fractions import Fraction as F
from itertools import product

I = tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
O = tuple(tuple(0 for j in range(4)) for i in range(4))
X = ((0,1,0,0),(1,0,0,0),(0,0,0,-1),(0,0,-1,0))
Y = ((0,0,-1,0),(0,0,0,-1),(-1,0,0,0),(0,-1,0,0))
Z = tuple(tuple((1,-1,-1,1)[i] if i==j else 0 for j in range(4)) for i in range(4))

def add(A,B): return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(A,B))
def scale(t,A): return tuple(tuple(t*a for a in row) for row in A)
def mul(A,B): return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def tr(A): return sum(A[i][i] for i in range(4))
def trans(A): return tuple(zip(*A))
def sub(A,B): return add(A,scale(-1,B))
def comm(A,B): return sub(mul(A,B),mul(B,A))
def anti(A,B): return add(mul(A,B),mul(B,A))
def H(n): return add(add(scale(n[0],X),scale(n[1],Y)),scale(n[2],Z))
def P(n): return scale(F(1,2),add(I,H(n)))
def dot(u,v): return sum(a*b for a,b in zip(u,v))
def cross(u,v): return (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
def vec(A,j=0): return tuple(a[j] for a in A)
def run(check):
    J=mul(mul(X,Y),Z)
    check("geometry-quarter-turn",mul(J,J)==scale(-1,I) and trans(J)==scale(-1,J))
    for A,B in product((X,Y,Z),repeat=2):
        check("geometry-clifford",anti(A,B)==scale(2*int(A==B),I))
        check("geometry-centrality",comm(J,A)==O)
    # Pairwise anticommuting symmetric matrices and exact metric/curvature
    # at rational points with rational orthonormal tangent pairs.
    cases=[((1,0,0),(0,1,0),(0,0,1)),
           ((0,0,1),(1,0,0),(0,1,0)),
           ((F(3,5),F(4,5),0),(-F(4,5),F(3,5),0),(0,0,1)),
           ((F(3,5),0,F(4,5)),(0,1,0),(-F(4,5),0,F(3,5)))]
    for n,u,v in cases:
        p=P(n)
        check("geometry-projector",mul(p,p)==p and tr(p)==2 and trans(p)==p)
        for a,b in ((u,v),(u,u),(v,u),(v,v),(u,tuple(x+2*y for x,y in zip(u,v)))):
            da,db=scale(F(1,2),H(a)),scale(F(1,2),H(b))
            f=mul(mul(p,comm(da,db)),p)
            check("geometry-metric",tr(mul(da,db))==dot(a,b))
            check("geometry-curvature",f==scale(F(1,2)*dot(n,cross(a,b)),mul(J,p)))
            check("geometry-curvature-square",mul(trans(f),f)==scale(F(1,4)*(dot(a,a)*dot(b,b)-dot(a,b)**2),p))
    p=P((0,0,1))
    forward=mul(mul(add(I,mul(Z,Y)),add(I,mul(Y,X))),add(I,mul(X,Z)))
    reverse=trans(forward)
    check("geometry-octant",mul(forward,p)==scale(2,mul(sub(I,J),p)))
    check("geometry-octant",mul(reverse,p)==scale(2,mul(add(I,J),p)))
    check("geometry-inverse",mul(reverse,forward)==scale(8,I))
    # Use scaled vectors; divide each squared intensity by norm squared.
    for mat,wanted in ((forward,0),(reverse,1)):
        s=vec(mat)
        norm=dot(s,s)
        check("geometry-squared-intensities",F(s[0]**2,norm)==F(1,2) and F(s[3]**2,norm)==F(1,2))
        check("geometry-balanced-readout",F((s[0]+s[3])**2,2*norm)==wanted)
    for n,m in product(((1,0,0),(0,1,0),(0,0,1),(F(3,5),F(4,5),0)),repeat=2):
        p,q=P(n),P(m)
        check("geometry-projection-norm",mul(mul(p,q),p)==scale(F(1,2)*(1+dot(n,m)),p))
