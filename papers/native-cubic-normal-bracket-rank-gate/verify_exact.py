"""Verify the cubic H157 bracket on H113's flat electric family using SymPy.

The differential-operator calculation permits arbitrary smooth periodic data.
The last check compares the resulting local-plus-mean decomposition with the
unexpanded canonical functional at several exact, finite Fourier examples.
"""

from math import comb

import sympy as sp

g, kappa = sp.symbols("g kappa", nonzero=True)
jets = sp.symbols("q q1 q2 q3 q4 q5 q6 q7 q8")
q, q1, q2 = jets[:3]
d = q-g
b, c = -2/(3*g), -kappa/(36*g**2)
half = sp.S.Half
F = d**3/(24*g)
h = d**2/(8*g)
V = -kappa*d**2/(12*g**2) - kappa*d**3/(72*g) + 5*kappa*d**4/(576*g**2)
T = kappa*(d**3/(72*g**2) + d**2/(24*g) + (d-q2)/(9*g**2))
C0 = b*(q2+d)/2 + F
G0 = V+c*(2*d*q2+q1**2)


def dx(expr, n=1):
    """Total derivative on independent spatial jets."""
    for _ in range(n):
        assert not sp.sympify(expr).has(jets[-1])
        expr = sp.expand(sum(sp.diff(expr, y)*jets[i+1] for i, y in enumerate(jets[:-1])))
    return expr


def combine(*terms):
    """Each term is (factor, operator); coefficient i multiplies d_x^i."""
    return [sp.factor(sum(k*op[i] for k, op in terms if i < len(op)))
            for i in range(max(len(op) for _, op in terms))]


def product(a, b):
    result = [0]*(len(a)+len(b)-1)
    for i, coeff in enumerate(a):
        for j, value in enumerate(b):
            for n in range(i+1):
                result[j+n] += coeff*comb(i, n)*dx(value, i-n)
    return [sp.factor(x) for x in result]


def star(a):
    return [sp.factor(sum((-1)**i*comb(i, j)*dx(a[i], i-j)
                          for i in range(j, len(a)))) for j in range(len(a))]


P = [-half-b*(q+g)/4 + F/2-q*h, b*q1/4, -(1+b*q)/2]
Q = [b/2+h, 0, b/2]
j = half+b*(q+3*g)/4
m = -b/2
v = [sp.diff(V, q)+2*c*q2, 2*c*q1, 2*c*d]
p = combine((-q, v), (1, [V/2+c*q1**2/2, c*d*q1]))
local = combine(
    (2*kappa, product(star(P), v)), (-2*kappa, product(star(v), P)),
    (2*kappa, product(star(p), Q)), (-2*kappa, product(star(Q), p)),
    (kappa, product([G0], Q)), (-kappa, product(star(Q), [G0])),
    (kappa, product([C0], v)), (-kappa, product(star(v), [C0])),
)
assert local[4] == 0
assert sp.factor(local[3]+4*kappa*c*(1+b*d)*q1) == 0
assert all(v == 0 for v in combine((1, local), (1, star(local))))
assert sp.factor(local[2]-3*dx(local[3])/2) == 0
constant_profile = {q: g, **{v: 0 for v in jets[1:]}}
assert all(sp.factor(entry.subs(constant_profile)) == 0 for entry in local)
print("Cubic local operator is skew, vanishes on the constant profile, and has")
print("d_x^3 coefficient", sp.factor(local[3]), "= -4*kappa*c*(1+b*(q-g))*q'.")

# Restore P_full[N]=P[N]+j*A_N+m*B_N and Q_full[N]=Q[N]+m*A_N.
# <Q_full N>=H_N. Consequently {C[N],X}=-H_N/Pstar and
# {C[N],Y}=-2*kappa*H_N. The Y term drops out after antisymmetrizing.
assert sp.factor(star(Q)[0]+m-h) == 0
moment_a = sp.factor(2*kappa*(product(star(v), [j])[0] - m*star(p)[0])-kappa*m*G0)
moment_b = sp.factor(2*kappa*m*star(v)[0])
assert sp.factor(moment_a.subs(constant_profile)) == 0
assert sp.factor(moment_b.subs(constant_profile)) == 0

# A direct canonical check below uses rational trigonometric polynomials,
# with z=e^{ix}. Normalized integrals are their Laurent constant terms.
z = sp.symbols("z", nonzero=True)
def cosine(n):
    return (z**n+z**(-n))/2
def circle_dx(expr, n=1):
    for _ in range(n):
        expr = sp.expand(sp.I*z*sp.diff(expr, z))
    return expr
def mean(expr):
    return sp.expand(expr).coeff(z, 0)


def check_profile(gamma, pairs, pstar):
    substitutions = {g: sp.S.One, kappa: sp.S.One, **{
        jet: circle_dx(gamma, i) for i, jet in enumerate(jets)
    }}
    def value(expr):
        return sp.expand(sp.sympify(expr).xreplace(substitutions))
    def apply(op, f):
        return sp.expand(sum(value(coeff)*circle_dx(f, i) for i, coeff in enumerate(op)))

    def read(f):
        A, B = mean(f), mean(f*gamma)
        H, Tf = mean(value(h)*f), mean(value(T)*f)
        ca = apply(P, f) + value(j)*A + value(m)*B
        cg = apply(Q, f) + value(m)*A
        ga, gg = apply(p, f), apply(v, f)
        assert mean(cg) == H
        return A, B, H, Tf, ca, cg, ga, gg

    for i, jmode in pairs:
        n, l = cosine(i), cosine(jmode)
        A, B, H, Tn, ca, cg, ga, gg = read(n)
        a, bl, hl, Tl, Ca, Cg, Ga, Gg = read(l)
        # The electric shift E=E_base-a*C0-a²*G0 changes the bare normal
        # flow of Gamma by -kappa*N*(a*C0+a²*G0). Both terms enter here.
        canonical = 2*mean(ca*Gg - Ca*gg + ga*Cg - Ga*cg)
        electric = mean(value(G0)*(n*Cg-l*cg) + value(C0)*(n*Gg-l*gg))
        # Keep the two separate X,Y responses until after antisymmetrization.
        cj = (-H*Tl/pstar + 2*value(b)*H*hl) - (-hl*Tn/pstar + 2*value(b)*hl*H)
        direct = sp.factor(canonical+electric+cj)
        reconstructed = (mean(n*apply(local, l))
                         + A*mean(value(moment_a)*l)-a*mean(value(moment_a)*n)
                         + B*mean(value(moment_b)*l)-bl*mean(value(moment_b)*n)
                         -(H*Tl-hl*Tn)/pstar)
        assert sp.factor(direct-reconstructed) == 0
        if gamma == 1+cosine(2)/10 and (i, jmode) == (1, 3):
            assert 2*direct == -sp.Rational(6967, 80000)  # H157.7, normalized by pi
        if gamma == 1+cosine(2)/10 and (i, jmode) == (2, 4):
            assert cj != 0
        print(f"Cosine pair ({i},{jmode}): cubic coefficient/(2*pi) = {direct}")


check_profile(1+cosine(2)/10, [(1, 3), (0, 2), (2, 4)], sp.Integer(3))
check_profile(1+cosine(2)/10+cosine(3)/13, [(0, 3), (1, 4)], sp.Integer(3))

# Constant transverse scale displaced from the B=1 test family (H158.5).
# At D_s B=0, the only surviving gradient of U[M] is
# eta * int M * gamma' * (delta B)' ; hence the U–U bracket vanishes.
x = sp.symbols("x", real=True)
Pstar, eta, eps, amplitude = sp.symbols("Pstar eta eps amplitude", real=True)
Bconstant = 1 + eta
profile = g + eps * sp.cos(2*x)
canonical_R = (2*Pstar/Bconstant-profile/kappa)/4
h_gravity = kappa*(Pstar**2/Bconstant-4*Pstar*canonical_R)
electric_energy = Pstar*(kappa*Pstar/Bconstant-profile)
assert sp.simplify(h_gravity + electric_energy) == 0
lapse_N, lapse_M = sp.Integer(1), profile
def varied_U(initial_lapse, smear):
    dB = -2*kappa*Pstar*initial_lapse
    return sp.integrate(smear*eta*profile.diff(x)*dB.diff(x), (x, 0, 2*sp.pi))

deformed_bracket = amplitude*(-varied_U(lapse_N, lapse_M)+varied_U(lapse_M, lapse_N))
expected = -8*sp.pi*amplitude*kappa*Pstar*eta*eps**2
assert sp.simplify(deformed_bracket-expected) == 0
print("Neighboring constrained datum: deformed bracket = -8*pi*lambda*kappa*Pstar*eta*eps**2.")
