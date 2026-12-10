"""H240 checks for derivatives of coherent clock loops and matter parity."""
import sympy as sp

y, eta, lam, k, h = sp.symbols("y eta lambda k h", real=True, nonzero=True)
phi = sp.Function("phi", real=True)(y)
f = sp.Function("f")(y)
potential = sp.Function("V", real=True)(y)
a = y*(y+2)
H = lambda value: eta**2*sp.diff(a*sp.diff(value,y),y)/(2*lam)+potential*value
phase = sp.exp(sp.I*phi)
generator = sp.I/eta*(H(phase*f)/phase - H(f))
v = -eta*a*sp.diff(phi,y)/lam
b = -eta*a*sp.diff(phi,y)**2/(2*lam)
assert sp.simplify(generator - v*f.diff(y) - v.diff(y)*f/2-sp.I*b*f)==0
W = sp.exp(-2*sp.pi*sp.I*k*y)
d = sp.simplify(H(W*f)/W+W*H(f/W)-2*H(f))
assert sp.simplify(d + (2*sp.pi*eta*k)**2*a*f/lam)==0
assert sp.simplify(a.subs(y,y+h)-a-(2*h*(1+y)+h**2))==0
assert sp.simplify(W.subs(y,y+1/k)/W)==1
local_speed = sp.Function("v")(y)
assert sp.simplify(v.subs(phi.diff(y),-lam*local_speed/(eta*a)) - local_speed)==0
L = sp.sqrt(2)*sp.Matrix([[0,-sp.I,0],[sp.I,0,-sp.I],[0,sp.I,0]])
parity = sp.diag(1,-1,1)
anisotropy = sp.diag(2,0,-2)
assert parity*L == -L*parity
assert parity*L**2==L**2*parity and parity*anisotropy==anisotropy*parity
assert (L**2)[0,2] == -2
print("PASS: wrapped spin, phase and transport derivatives, sheet difference and parity")
