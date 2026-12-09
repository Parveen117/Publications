"""Exact native-jet, signed curvature and Einstein--Maxwell controls for H195."""

import sympy as sp


def reduced(matrix):
    return matrix.applyfunc(sp.simplify)


I = sp.eye(2)
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])
ax = (K+L)/2
pplus, pminus = ((I+sp.sqrt(2)*ax)/2, (I-sp.sqrt(2)*ax)/2)
assert reduced(pplus*pminus) == sp.zeros(2)
assert reduced(pplus**2-pplus) == reduced(pminus**2-pminus) == sp.zeros(2)

C = sp.Matrix(2, 2, sp.symbols("c:4", real=True))
G = C.T*C
n = sp.trace(G)
jx = (G[0,0]-G[1,1]+2*G[0,1])/2
jy = (G[0,0]-G[1,1]-2*G[0,1])/2
via_current = sp.Matrix([[n+jx+jy,jx-jy],[jx-jy,n-jx-jy]])/2
assert reduced(via_current-G) == sp.zeros(2)
assert sp.factor(G.det()-(n**2-2*(jx**2+jy**2))/4) == 0

# Check all coordinate components of the current/spin determinant identity
# in H187's upper-half-plane coordinates using independently variable data.
c, d, b = coords = sp.symbols("c d b", real=True)
area = sp.sqrt(c**2-d**2-b**2)
chi, height = b/(c+d), area/(c+d)
current = sp.Matrix([[2*c,d+b,d-b]])
for i,j in ((0,1),(0,2),(1,2)):
    pair = (sp.diff(chi,coords[i])*sp.diff(height,coords[j])
            -sp.diff(chi,coords[j])*sp.diff(height,coords[i]))/(2*height**2)
    det = current.col_join(current.diff(coords[i])).col_join(current.diff(coords[j])).det()
    assert sp.factor(pair + det/(8*area**3)) == 0
print("Native paired covariance, Gram deficit and every signed spin-form component passed")

U,V,eps = sp.symbols("U V eps", real=True)
D = sp.diag(2,1)
C = I + eps*D*(-sp.sin(U)*pplus+sp.sin(V)*pminus)
Ct = (C.diff(U)+C.diff(V))/sp.sqrt(2)
Cx = -C.diff(U)+C.diff(V)
assert reduced(Ct+Cx*ax) == sp.zeros(2)
at_origin = {U:0,V:0}
G = C.T*C
Gx = (-G.diff(U)+G.diff(V)).subs(at_origin)
Gt = ((G.diff(U)+G.diff(V))/sp.sqrt(2)).subs(at_origin)
assert reduced(-(Gt*Gx-Gx*Gt)/4-3*eps**2*J/4) == sp.zeros(2)
assert sp.simplify(sp.diff(C.det(),U,V).subs(at_origin)+2*eps**2) == 0

left = sp.Matrix([sp.Function('l1')(U), sp.Function('l2')(U)])
right = sp.Matrix([sp.Function('r1')(V), sp.Function('r2')(V)])
assert sp.simplify(left.row_join(right).det().diff(U,V)
                   - left.diff(U).row_join(right.diff(V)).det()) == 0
print("Allowed first-order source modes, positive spin and failing mixed area passed")

# Direct Christoffel/Ricci calculation, independent of the reduced focusing
# formula. At a marked point only second metric jets are needed. An option to
# avoid substitution also gives the exact one-way identity for an arbitrary r.
X,Y = sp.symbols('X Y', real=True)
spacetime = (U,V,X,Y)


def ricci_from_jets(metric, point=None):
    def evaluate(M):
        return M if point is None else M.subs(point)
    inv = reduced(evaluate(metric).inv())
    dg = [evaluate(metric.diff(q)) for q in spacetime]
    ddg = [[evaluate(metric.diff(q,r)) for r in spacetime] for q in spacetime]
    dinv = [-inv*d*inv for d in dg]
    def christ(a,i,j):
        return sp.simplify(sum(inv[a,b]*(dg[i][b,j]+dg[j][b,i]-dg[b][i,j])
                               for b in range(4))/2)
    def dchrist(k,a,i,j):
        return sum(dinv[k][a,b]*(dg[i][b,j]+dg[j][b,i]-dg[b][i,j])
                   + inv[a,b]*(ddg[k][i][b,j]+ddg[k][j][b,i]-ddg[k][b][i,j])
                   for b in range(4))/2
    gamma = [[[christ(a,i,j) for j in range(4)] for i in range(4)] for a in range(4)]
    def component(i,j):
        deriv = sum(dchrist(a,a,i,j)-dchrist(j,a,i,a) for a in range(4))
        quad = sum(gamma[a][a][b]*gamma[b][i][j]-gamma[a][j][b]*gamma[b][i][a]
                   for a in range(4) for b in range(4))
        return sp.simplify(deriv+quad)
    return sp.Matrix(4,4,component)


# M_U, M_V, M_VV, etc. are unrestricted at the point.
m0,m1,m2,m11,m12,m22 = sp.symbols("m0 m1 m2 m11 m12 m22", real=True)
M = m0 + m1*U+m2*V + m11*U**2/2+m12*U*V+m22*V**2/2
h = sp.Matrix([[0,-sp.exp(-M)],[-sp.exp(-M),0]])
tri = sp.Matrix([[1+eps*sp.sin(U),eps*sp.sin(V)],[0,1]])
Gram = tri.T*tri
assert tri.det().diff(U,V) == 0
gu,gv = Gram.diff(U).subs(at_origin),Gram.diff(V).subs(at_origin)
assert reduced(-(gu*gv-gv*gu)/4-eps**2*J/2) == sp.zeros(2)
rr = ricci_from_jets(sp.diag(h,Gram),at_origin)
assert sp.simplify(rr[1,1]+eps**2/2) == 0
print("Area-compatible source fails real-Maxwell focusing for arbitrary conformal-base jets")

# Rosen one-way control: all ten Einstein components plus Maxwell divergence.
radius = sp.Function("r",positive=True)(U)
hflat = sp.Matrix([[0,-1],[-1,0]])
g = sp.diag(hflat,sp.diag(radius**2,1))
Ric = ricci_from_jets(g)
target = sp.zeros(4)
target[0,0] = -radius.diff(U,2)/radius
assert reduced(Ric-target) == sp.zeros(4)
ef,kap = sp.symbols("e kappa",positive=True)
F = sp.zeros(4)
F[0,2] = ef*sp.sqrt(radius*(radius-1))/sp.sqrt(kap)
F[2,0] = -F[0,2]
both_raised = g.inv()*F*g.inv()
F2 = sum(F[i,j]*both_raised[i,j] for i in range(4) for j in range(4))
assert F2 == 0
for i in range(4):
    assert sp.simplify(sum(sp.diff(radius*both_raised[j,i],spacetime[j])
                           for j in range(4))) == 0
stress = F*g.inv()*F.T-g*F2/4
Einstein = Ric.subs(radius.diff(U,2),1-radius) - kap*stress/ef**2
assert reduced(Einstein) == sp.zeros(4)
print("All one-way Ricci, Maxwell and Einstein components passed")
