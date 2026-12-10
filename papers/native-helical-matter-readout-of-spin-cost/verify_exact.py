"""Exact H244 checks of the helicity transition and shape-energy readout."""
import math

import sympy as sp

J = sp.Matrix([[0,-1],[1,0]])
helicity = sp.I*J
U = sp.Matrix([[1,1],[sp.I,-sp.I]])/sp.sqrt(2)
assert U.H*helicity*U == sp.diag(1,-1)
assert U.H*sp.diag(1,-1)*U == sp.Matrix([[0,1],[1,0]])


def matter_flip(n):
    flip = sp.zeros(n+1)
    for j in range(n):
        flip[j,j+1] = flip[j+1,j] = sp.sqrt((n-j)*(j+1))
    return flip


for n in (2,4,6):
    flip = matter_flip(n)
    power = sp.eye(n+1)
    for m in range(1,n+1):
        power = power*flip
        assert sp.simplify(power[m,0]**2/math.factorial(m)**2) == math.comb(n,m)
        assert all(power[j,0] == 0 for j in range(m+1,n+1))

# Noncommuting two-state radial space and explicitly time-dependent Hamiltonian.
n = 4
radial = sp.diag(1,3)
kinetic = sp.Matrix([[3,2],[2,5]])
assert kinetic*radial != radial*kinetic
L = sp.diag(*(n-2*j for j in range(n+1)))
flip = matter_flip(n)
mix = sp.kronecker_product(flip,radial)
diag = sp.kronecker_product(sp.eye(n+1),kinetic) + sp.kronecker_product(L**2,radial**2)
H = [diag+mix, 3*diag+2*mix, -diag+mix]  # ordinary coefficients
f = sp.Matrix([3,4])/5
v = [sp.kronecker_product(sp.eye(n+1)[:,0],f)]
for j in range(n):
    rhs = sp.zeros(*v[0].shape)
    for i in range(min(j+1,len(H))):
        rhs += H[i]*v[j-i]
    v.append(rhs/(sp.I*(j+1)))
    m = j+1
    amp = v[m][2*m:2*m+2,0]
    assert sp.simplify((amp.H*amp)[0] - math.comb(n,m)*(f.T*radial**(2*m)*f)[0]) == 0
rho,k,kap,lam,hbar,z,N = sp.symbols("rho k kappa lambda hbar z N",positive=True)
rate = N*(rho*k/(2*kap*lam))**2*z
assert sp.simplify(rate*4*kap**2*lam**2*hbar**2/(N*rho**2)-hbar**2*k**2*z)==0
# A shift by one hidden winding leaves W unchanged, yet changes the first rate by 5/2.
y = sp.symbols("y",real=True)
radial_cost = y*(y+2)
assert sp.expand(radial_cost.subs(y,y+1)-radial_cost) == 2*y+3
assert (2*y+3).subs(y,1)/2 == sp.Rational(5,2)
# A single n=2 sector with alternating +2,0,+2 filters.
D2 = matter_flip(2)
indices = [0,1,0,1,0,1]
branch = f
for m,(before,after) in enumerate(zip(indices,indices[1:]),start=1):
    branch = D2[after,before]*radial*branch
    assert sp.simplify((branch.H*branch)[0]-2**m*(f.H*radial**(2*m)*f)[0]) == 0
print("PASS: gauge helicity ladder, transition moments and spin-energy comparison")
