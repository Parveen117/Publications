"""Independent four-dimensional Ricci and polynomial-elimination checks for H198."""

import sympy as sp

u,v,x1,x2 = coords = sp.symbols("u v x1 x2",real=True)
r = u-v
area_gram = sp.Matrix([[1+u**2,1+u*v],[1+u*v,1+v**2]])
assert sp.factor(area_gram.det()-r**2) == 0

n = sp.symbols("n",nonzero=True)  # constant sign or normalization of h_uv
M = sp.Function("M")(u,v)
h = sp.Matrix([[0,n*sp.exp(-M)],[n*sp.exp(-M),0]])
g = sp.diag(h,area_gram)
gi = g.inv().applyfunc(sp.factor)


def gamma(a,i,j):
    slots = [gi[a,b]*(sp.diff(g[b,j],coords[i])+sp.diff(g[b,i],coords[j])
                      -sp.diff(g[i,j],coords[b])) for b in range(4)]
    return sp.factor(sum(slots)/2)


conn = [[[gamma(a,i,j) for j in range(4)] for i in range(4)] for a in range(4)]


def ricci(i,j):
    raw = sum(sp.diff(conn[a][i][j],coords[a])-sp.diff(conn[a][i][a],coords[j])
              +sum(conn[a][a][b]*conn[b][i][j]-conn[a][j][b]*conn[b][i][a]
                   for b in range(4)) for a in range(4))
    return sp.factor(raw)


P_expr = -2*r*M.diff(u)-v**2
Q_expr = 2*r*M.diff(v)-u**2
mu_v = -u*v/(2*r**2)
assert sp.factor(2*r**2*ricci(0,0)-P_expr) == 0
assert sp.factor(2*r**2*ricci(1,1)-Q_expr) == 0
assert sp.factor(ricci(0,1)-(M.diff(u,v)-mu_v)) == 0
fiber_ricci = sp.Matrix(2,2,lambda i,j:ricci(i+2,j+2))
# Multiplying by h_uv compensates for null-coordinate normalization; its
# square is the factor in the algebraic Maxwell identity.
B = (h[0,1]*area_gram.inv()*fiber_ricci).applyfunc(sp.factor)
H = 4*u**2*v**2+(u+v)**2
assert sp.factor(sp.trace(B)) == 0
assert sp.factor(sp.trace(B**2)/2-H/(4*r**4)) == 0
print("Direct 4D Ricci and transverse trace/norm verified for both base signs")

fu,fv,ku,kv=sp.symbols("fu fv ku kv",real=True)
F = sp.zeros(4)
for a, pair in enumerate(((fu,fv),(ku,kv))):
    for b,field in enumerate(pair):
        F[a,2+b]=field
        F[2+b,a]=-field
Fup = (gi*F*gi).applyfunc(sp.factor)
F2 = sum(F[i,j]*Fup[i,j] for i in range(4) for j in range(4))
T = (F*gi*F.T-g*F2/4).applyfunc(sp.factor)
mixed = (h[0,1]*area_gram.inv()*T[2:,2:]).applyfunc(sp.factor)
assert sp.factor(T[0,1]) == 0 and sp.factor(sp.trace(mixed)) == 0
assert sp.factor(T[0,0]*T[1,1]-sp.trace(mixed**2)/2) == 0
print("Mixed-index Maxwell normalization verified for arbitrary two polarizations")

assert sp.factor(P_expr.diff(v).subs(M.diff(u,v),mu_v)+P_expr/r+v) == 0
assert sp.factor(Q_expr.diff(u).subs(M.diff(u,v),mu_v)-Q_expr/r+u) == 0
p = sp.symbols("p",real=True)
Fv = -p/r-v
Fu = p*(H.diff(u)-H/r+u*p)/H
assert sp.factor((H/p).diff(u)+(H/p).diff(p)*Fu-(H/p)/r+u) == 0
raw = sp.diff(Fu,v)+sp.diff(Fu,p)*Fv-sp.diff(Fv,u)-sp.diff(Fv,p)*Fu
C = sp.factor(r**2*H**2*raw)
D = sp.factor(r*(sp.diff(C,v)+sp.diff(C,p)*Fv))
assert sp.Poly(C,p,u,v).degree(p) == 2
assert sp.Poly(D,p,u,v).degree(p) == 2
c0 = sp.factor(C.subs({u:1,v:0}))
d0 = sp.factor(D.subs({u:1,v:0}))
assert sp.expand(c0+3*p**2+4*p) == 0
assert sp.expand(d0+p**2+6*p+1) == 0
assert sp.resultant(c0,d0,p) == -47
print("Mixed derivatives and resultant at (1,0): -47; no open solution patch")
