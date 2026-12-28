"""Finite exact controls for the helical area-clock constraint."""

import sympy as sp


def zero(value):
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    assert all(sp.simplify(entry) == 0 for entry in entries), value


s11, s12 = sp.symbols("s11 s12", real=True, nonzero=True)
S = sp.Matrix([[s11, s12], [s12, (1+s12**2)/s11]])
I = sp.eye(2)
J = sp.Matrix([[0, -1], [1, 0]])
zero(S.det()-1)
zero(J.T*S.inv()*J-S)
shape_rate = S.inv()*(J*S-S*J)
zero(sp.trace(shape_rate**2)-2*(sp.trace(S)**2-4))
px, pu, p2, curvature, matter, rho, kap = sp.symbols(
    "px pu p2 curvature matter rho kap", real=True, nonzero=True)
trP2 = pu**2/2 + p2/2
old = 2*kap/rho*(px**2+trP2-(px+pu)**2/2) + rho*curvature/kap + matter/2
zero(rho/(2*kap)*old - (px**2/2-px*pu+p2/2+
                          rho**2*curvature/(2*kap**2)+rho*matter/(4*kap)))

# Coefficients of a generic polynomial through degree two separate all derivative
# coefficients of this oscillator identity, whose differential order is at most two.
x, y = sp.symbols("x y", real=True)
eta, w, e = sp.symbols("eta w e", positive=True)
cx = (x, y)
z = sp.symbols("a0:6")
f = z[0]+z[1]*x+z[2]*y+z[3]*x*x+z[4]*x*y+z[5]*y*y
x_factor = sp.sqrt(w)/e
p_factor = eta / x_factor
def oscillator(poly, i, creation):
    sign = -1 if creation else 1
    return (x_factor*cx[i]*poly + sign*p_factor*poly.diff(cx[i]))/sp.sqrt(2*eta)

quad = sum(S[i,j]*(-e**2*eta**2*f.diff(cx[i],cx[j])
                    +w**2/e**2*cx[i]*cx[j]*f)
           for i in range(2) for j in range(2))
number_matrix = sum(S[i,j]*oscillator(oscillator(f,j,False),i,True)
                    for i in range(2) for j in range(2))
zero(quad.expand()-(2*eta*w*(number_matrix+sp.trace(S)*f/2)).expand())

# The minimum of n e^-r + cosh r, with t=e^r and n>=0.
t, n = sp.symbols("t n", positive=True)
minimum = sp.sqrt(2*n+1)
zero(n/t+(t+1/t)/2 - minimum-(t-minimum)**2/(2*t))
zero(sp.trace(sp.diag(t,1/t))-t-1/t)

def angular_operator(num):
    out = sp.zeros(num+1)
    # Basis e_i = |num-i,i>; L = -i(b1† b2 - b2† b1).
    for i in range(num+1):
        if i > 0:
            out[i-1,i] = -sp.I*sp.sqrt((num-i+1)*i)
        if i < num:
            out[i+1,i] = sp.I*sp.sqrt((i+1)*(num-i))
    return out


for num in range(5):
    ang = angular_operator(num)
    zero(ang-ang.H)
    assert sorted(ang.eigenvals()) == list(range(-num,num+1,2))
L = angular_operator(2)
D = sp.diag(2,0,-2)
zero((L*L)[0,2]+2)
assert (L*L*D-D*L*L)[0,2] == 8
lam, B = sp.symbols("lam B", nonzero=True)
hclock = -lam/2-B/lam
zero(lam**2/2 + lam*hclock+B)
print("H234 passed: helical shape/Maxwell factors, clock sign, occupancy and radial mixing.")
