"""Independent symbolic and sourced controls for the H193 conditional inverse."""

import sympy as sp

I = sp.eye(2)
K = sp.diag(1, -1)
L = sp.Matrix([[0, 1], [1, 0]])
J = sp.Matrix([[0, -1], [1, 0]])


def reduce(matrix):
    return matrix.applyfunc(sp.factor)


def inner(X, Y):
    return sp.factor(sp.trace(X * Y) / 2)


def tracefree(X):
    return X - sp.trace(X) * I / 2


# The directional costs around zero in the exact R36 formula give the
# quadratic Gram. No prepared-vector variable enters the full expression.
eps, bx, by = sp.symbols("eps bx by", real=True)
r, s = [(1-sp.cos(eps*b))/2 for b in (bx, by)]
cost = 2*(r+s)-r*s
assert sp.factor(sp.diff(cost, eps, 2).subs(eps, 0)/2 - (bx**2+by**2)/2) == 0
B0 = sp.Matrix([[1, 2], [-1, 1]])
scale = sp.symbols("scale", positive=True)
O = sp.Matrix([[3,-4],[4,3]]) / 5
B = scale * O * B0
assert reduce(B.T*B/2-scale**2*B0.T*B0/2) == sp.zeros(2)
G0 = B0.T*B0/2
G_scaled = B.T*B/2
assert reduce(G_scaled/sp.sqrt(G_scaled.det()) - G0/sp.sqrt(G0.det())) == sp.zeros(2)
print("Native quadratic Gram normalization and fixed-shape calibration passed")

# A nonidentity, nonorthogonal marked basis: do the forward ADM evaluation
# starting from a free canonical symmetric momentum and reconstruct it.
R = sp.Matrix([[1, 2], [0, 3]])
G = R.T * R
Ginv = G.inv()
rho = sp.sqrt(G.det())
sqrt_A, kap = sp.symbols("sqrt_A kap", positive=True)
A, V = sqrt_A**2, sqrt_A*rho
pi_long, p, rr, z = sp.symbols("pi_long p rr z", real=True)
P = sp.Matrix([[p,rr],[rr,z]])
X = A*pi_long
T = sp.trace(P*G)
V_n = 4*kap*(P*G-(X+T)*I/2)/V
c = sp.trace(V_n)/2
u = 2*kap*(X-T)/V
W_n = tracefree(V_n)

d, e, tau = sp.symbols("d e tau", real=True)
V_s = R.inv()*(tau*I+d*K+e*L)*R
W_s = tracefree(V_s)
G1 = sqrt_A*G*V_s
assert reduce(G1-G1.T) == sp.zeros(2)
J_G = rho*Ginv*J
assert reduce(R*J_G*R.inv()-J) == sp.zeros(2)
curvature = -(V_n*V_s-V_s*V_n)/4
f = sp.factor(-sp.trace(J_G*curvature)/2)
A1, matter_shift = sp.symbols("A1 matter_shift", real=True)
pi_long_1 = (sp.trace(P*G1)+matter_shift-pi_long*A1)/(2*A)
C_x = 2*A*pi_long_1+A1*pi_long-matter_shift

X_inv = sp.factor(-V*c/(2*kap))
T_inv = sp.factor(X_inv-V*u/(2*kap))
m = sp.factor(2*kap*(C_x/sqrt_A - T_inv*sp.trace(V_s)/2)/V)
sigma_s_sq = inner(W_s,W_s)
assert X_inv == X and sp.expand(T_inv-T) == 0
assert sp.factor(m-inner(W_n,W_s)) == 0
W_inv = reduce((m*W_s+2*f*W_s*J_G)/sigma_s_sq)
assert reduce(W_n - W_inv) == sp.zeros(2)
assert reduce((T_inv*I/2+V*W_inv/(4*kap))*Ginv-P) == sp.zeros(2)
assert sp.factor(m**2+4*f**2-sigma_s_sq*inner(W_n,W_n)) == 0

curv, em = sp.symbols("curv em", real=True)
kinetic = X**2+sp.trace((G*P)**2)-(X+T)**2/2
h = 2*kap*kinetic/V - V*curv/(2*kap)+em
B_H = 2*curv-4*kap*em/V-8*kap**2*(X**2/2-X*T)/V**2
assert sp.factor(h-V*(inner(W_n,W_n)-B_H)/(4*kap)) == 0
print("Full forward ADM rates, momentum-constraint pairing, signed inverse and energy test passed")

# Periodic two-sign nondegenerate profiles, working with k=exp(sigma/2).
k = sp.symbols("k", positive=True)
sigma, sx = sp.symbols("sigma sx", real=True)
H = ((k+1/k)*I+(k-1/k)*L)/2
Gi = H*H
Gi1 = Gi.diff(k)*k*sx/2
Pi = 3+sigma/5
E = 4*Pi-Pi**2-sp.Rational(1,4)-sx**2/4
assert 4-sp.Rational(21,20)**2-sp.Rational(1,4)-sp.Rational(1,64) == sp.Rational(4211,1600)
for sign in (-1,1):
    M = (3*sign*K+4*L)/5
    P_seed = H.inv()*(I+M/4)*H.inv()
    e1 = H.inv()*sp.Matrix([1,0])
    assert sp.factor((e1.T*Gi*e1)[0]-1) == 0
    Tr = sp.factor(sp.trace(P_seed*Gi))
    assert Tr == 2
    assert sp.factor(sp.trace(P_seed*Gi1)-2*sx/5) == 0
    U = sp.factor(sp.trace((P_seed*Gi)**2))
    h_seed = 2*(Pi**2+U-(Pi+Tr)**2/2)+sx**2/4+E
    assert sp.factor(h_seed) == 0
    Wn = reduce(H*tracefree(4*P_seed*Gi)*H.inv())
    Ws = reduce(H*Gi.inv()*Gi1*H.inv())
    assert Wn == M and Ws == sx*L
    spin = -sp.trace(J*(-(Wn*Ws-Ws*Wn)/4))/2
    assert sp.factor(inner(Wn, Ws) - 4*sx/5) == 0
    assert sp.factor(spin-sign*3*sx/10) == 0
print("Positive periodic constrained examples have nonzero mixed pairing and opposite spin")

theta = sp.symbols("theta", real=True)
M = sp.cos(theta)*K + sp.sin(theta)*L
P = I+M/4
T = sp.trace(P)
kinetic = 9+sp.trace(P**2)-(3+T)**2/2
assert sp.trigsimp(kinetic) == -sp.Rational(11,8)
assert sp.trigsimp(2*kinetic+sp.Rational(11,4)) == 0
normal = 4*(P-(3+T)*I/2)
assert sp.trigsimp(inner(tracefree(normal),tracefree(normal))) == 1
electric_dir = sp.Matrix([1,0])
electric_log_rate = (electric_dir.T*normal*electric_dir)[0] - 2 - 2*(-6)
assert sp.simplify(electric_log_rate-(4+sp.cos(theta))) == 0
print("Homogeneous rank-loss circle, exact electric balance and distinct invariant rates passed")
