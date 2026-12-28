"""Exact H162 replay: move the transverse metric off H157's B=1 family.

Run with Python 3 and SymPy. Fourier averages below are integrals divided
by 2*pi. The bare canonical flow and the perturbed bracket are evaluated
before any comparison with the predicted displacement formula.
"""

import sympy as sp

half = sp.S.Half
k, p, Bc = sp.symbols("k P Bc", positive=True)
g = sp.symbols("g", nonzero=True, real=True)
gam, eps = sp.symbols("gamma eps", real=True)
n, n2 = sp.symbols("N Nxx", real=True)
A, B = sp.symbols("A B", positive=True)
Pi, R, E, shift = sp.symbols("Pi R E shift", real=True)
gamma_full = k*(2*A**(3*half)*Pi/B-4*sp.sqrt(A)*R)
q_full = gamma_full/A
# H86/H87 kinetic plus electric terms. Spatial-curvature variation in B
# at constant A=1,B=Bc is N''/k from +N B''/(k sqrt(A)).
ham = n*(k*(A**(3*half)*Pi**2/B-4*sp.sqrt(A)*Pi*R)+E/sp.sqrt(A))
flow = {
    A: ham.diff(Pi), B: ham.diff(R)/2, Pi: -ham.diff(A),
    R: -(ham.diff(B)+n2/k)/2,
}
bare_energy = p*(k*p/Bc-gam)
point = {A: 1, B: Bc, Pi: p, R: (2*p/Bc-gam/k)/4, E: bare_energy+shift}


def rate(expr):
    return sp.factor(sum(expr.diff(field)*change for field, change in flow.items()).subs(point))


assert sp.factor(ham.subs(point)-n*shift) == 0
assert rate(A) == n*gam
assert sp.factor(rate(B)+2*k*n*p) == 0
assert sp.factor(rate(Pi)-n*(-p*gam+shift/2)) == 0
assert sp.factor(rate(R)-(k*n*p**2/Bc**2-n2/k)/2) == 0
q_rate = rate(q_full)
gamma_rate = rate(gamma_full)
assert sp.factor(q_rate-(2*n2+n*(2*k**2*p**2/Bc**2-gam**2/2+k*shift/Bc))) == 0
assert sp.factor(gamma_rate-q_rate-n*gam**2) == 0
poisson_factor = sp.factor(gamma_full.diff(Pi).subs(point))
assert sp.factor(poisson_factor-2*k/Bc) == 0
print("Canonical bare flow, electric displacement, constraint value and rate bracket agree.")

t = sp.symbols("t", real=True)  # t = cos(x)
def mean(f):
    return sp.factor(sum(coeff*sp.binomial(i, i//2)/2**i
                         for (i,), coeff in sp.Poly(f, t).terms() if i % 2 == 0))
def second(f):
    return (1-t*t)*sp.diff(f, t, 2)-t*sp.diff(f, t)
def first_product(f, h):
    return (1-t*t)*sp.diff(f,t)*sp.diff(h,t)
def L(f):
    return (second(f)+f-mean(f))/2


def replay(i, j, numeric=None):
    values = numeric or {}
    K, G, P, BC, amplitude = [s.subs(values) for s in (k,g,p,Bc,eps)]
    cos = lambda mode: sp.chebyshevt(mode, t)
    gamma = G+amplitude*cos(2)
    z = gamma-G
    b = -2/(3*G)
    c = -K/(36*G**2)
    C0 = b*L(gamma)+z**3/(24*G)
    h = z**2/(8*G)
    V = -K*z**2/(12*G**2)-K*z**3/(72*G)+5*K*z**4/(576*G**2)
    Vp = -K*z/(6*G**2)-K*z**2/(24*G)+5*K*z**3/(144*G**2)
    G0 = V+c*(2*z*second(gamma)+first_product(gamma,gamma))
    beta = -K/(9*G**2)
    T = K*(z**3/(72*G**2)+z**2/(24*G)+(z-second(gamma))/(9*G**2))
    Tp = K*(z**2/(24*G**2)+z/(12*G)+1/(9*G**2))
    X = (1-BC)/(2*K*P)
    J0 = X*T
    energy0 = P*(K*P/BC-gamma)
    formal_a = sp.symbols("a")
    electric = energy0-formal_a*C0-formal_a**2*(G0+J0)
    assert sp.expand(electric-energy0+formal_a*C0+formal_a**2*(G0+J0)) == 0
    # H154.7 is used with all averages retained, even for the odd test pair.
    def motion(f):
        gr = gamma_rate.subs(values).subs({gam:gamma, n:f, n2:second(f), shift:0})
        qr = q_rate.subs(values).subs({gam:gamma, n:f, n2:second(f), shift:0})
        w = f*gamma
        Bgrad = (-gamma*second(f)/2+first_product(gamma, f)/4+second(gamma)*f/4
                 +gamma*mean(f)/4+3*G*mean(f)/4-G*f/2-mean(f*gamma)/2)
        ca = -L(f)+b*Bgrad+f*(z**3/(48*G)-gamma*h-b*L(gamma)/2)
        cg = b*L(f)+f*h
        # Vary the actual proper derivatives instead of discarding the
        # nonzero X*T density when BC differs from one.
        delta_second = second(qr)-w*second(gamma)-first_product(w, gamma)/2
        delta_grad_square = 2*first_product(gamma, qr)-w*first_product(gamma,gamma)
        gflow = w*G0/2+Vp*qr+c*(2*qr*second(gamma)+2*z*delta_second+delta_grad_square)
        tflow = w*T/2+Tp*qr+beta*delta_second
        # Variation of pbar = <A Pi>/<sqrt A> uses the canonical Pi motion.
        delta_pi = rate(Pi).subs(values).subs({gam:gamma,n:f,shift:0})
        delta_pbar = mean(P*w+delta_pi)-P*mean(w)/2
        assert sp.factor(delta_pbar+P*mean(w)/2) == 0
        delta_Bbar = mean(rate(B).subs(values).subs(n,f))
        delta_X = -delta_Bbar/(2*K*P)-X*delta_pbar/P
        return ca, cg, w, gr, gflow, tflow, delta_X

    N, M = cos(i), cos(j)
    pn, qn, wn, rn, Gn, Tn, Xn = motion(N)
    pm, qm, wm, rm, Gm, Tm, Xm = motion(M)
    first_order = mean(pn*wm+qn*rm-pm*wn-qm*rn)
    assert first_order == 0
    self_bracket = poisson_factor.subs(values)*mean(pn*qm-qn*pm)
    electric_adjustment = K/BC*mean(C0*(N*qm-M*qn))
    pre = sp.factor(self_bracket+electric_adjustment)
    E_G = mean(M*Gn-N*Gm)
    E_T = mean(M*Tn-N*Tm)
    assert E_T == 0
    Bn, Bm = mean(wn), mean(wm)
    E_J = Xn*mean(M*T)-Xm*mean(N*T)+X*E_T-K*b*(Bn*mean(M*h)-Bm*mean(N*h))
    result = sp.factor(pre-E_G-E_J)
    # The full predicted displacement from the B=1 value, including the
    # separate mean-sensitive correction from delta_X.
    pre_at_reference = sp.factor(BC*pre)
    extra_mean = -X*(Bn*mean(M*T)-Bm*mean(N*T))/2
    assert sp.factor(result-(1/BC-1)*pre_at_reference-extra_mean) == 0
    return result, pre_at_reference, extra_mean


# Check the skew normal flow of sqrt(A)*t at an independent, arbitrary
# gamma jet. Apart from multiplication terms its lapse operator has a
# constant fourth-order coefficient, zero third-order coefficient, and
# first- and second-order coefficients w1 and w2 below. Its skew part
# vanishes iff w1 = d_x w2; periodization then removes every boundary term.
q, qx, D = sp.symbols("q qx D")
z = q-g
potential_t = k*(z**3/(72*g**2)+z**2/(24*g)+z/(9*g**2))
beta_t = -k/(9*g**2)
S = D-q**2/2
w1 = beta_t*(2*S.diff(q)-q/2)*qx
w2 = 2*potential_t.diff(q)+beta_t*S
assert sp.factor(w1-w2.diff(q)*qx) == 0

off_branch, reference, _ = replay(1, 3)
assert sp.factor(reference - k*eps*(9*eps**2-18*g*eps+128)/(144*g**2)) == 0
assert sp.factor(off_branch-(1/Bc-1)*reference) == 0
sample = {k:1, g:1, p:3, Bc:sp.Rational(6,5), eps:sp.Rational(1,10)}
assert off_branch.subs(sample) == -sp.Rational(12629,864000)
print("Odd-pair bracket / (2*pi*a^2) at leading order:", off_branch)
print("At Bc=6/5 with k=g=1, P=3, eps=1/10:", off_branch.subs(sample))
mean_sample = {**sample, Bc:sp.Rational(5,4)}
for modes in [(0,2), (2,4)]:
    result, _, extra_mean = replay(*modes,numeric=mean_sample)
    assert extra_mean != 0
    print(f"Mean-sensitive pair {modes}, leading coefficient / (2*pi):", result)
