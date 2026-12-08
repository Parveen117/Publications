"""Exact rational branch tests of the proposed wave-energy curl channels."""
import sys
import sympy as s
import wave_response as w

h = w.h
k, P0 = ((s.symbols('k P0',positive=True) if sys.argv[1:]==['symbolic']
           else (s.Rational(1),s.Rational(1))) if len(sys.argv)==1 or
         sys.argv[1:]==['symbolic'] else
         (s.Rational(sys.argv[1]),s.Rational(sys.argv[2])))
x,p,v = h.x,h.p1,h.v
d=s.symbols('d')
h.k,h.P0=k,P0
h.g=h.mk([k*P0,k*d,0,0,0,0,0,0])
h.bb=-s.Rational(2,3)/h.g
h.ct=s.Rational(2,3)/h.g
h.A0=h.mk([1,0,k*P0,k*p-2*v/P0,0,0,0,0])
h.B0=h.mk([1,0,-2*k*P0,-2*k*p,0,0,0,0])
h.P0j=h.mk([P0,p,-k*P0**2,-2*k*P0*p+2*v,0,0,0,0])
h.R0j=h.mk([P0/4,p/4+v/(2*k*P0),k*P0**2/2,k*P0*p,0,0,0,0])


def old_curl():
    M=w.M
    rM=h.Kcts(M)
    r1=h.Kcts(s.Integer(1))
    ms=s.symbols('m0:5')
    poly=s.Poly(s.expand(rM.xreplace(dict(zip(
        [s.diff(M,x,j) for j in range(5)],ms)))),*ms)
    coeffs=[s.cancel(poly.coeff_monomial(m)) for m in ms]
    z=sum((-1)**j*s.diff(coeffs[j],x,j) for j in range(5))-r1
    return s.simplify(z.subs({s.diff(p,x,j):-s.diff(v,x,j-1)
                                for j in range(5,0,-1)}))


print('branch k,P0:',k,P0,flush=True)
results={name:fn() for name,fn in
         [('old',old_curl),('wave0',lambda:w.curl('wave0')),
          ('wave1',lambda:w.curl('wave1')),
          ('transverse',lambda:w.curl('transverse'))]}
for name,value in results.items():print(name,':',value,flush=True)
expected={
    'old':-k*((4*P0**2*k**2+29*P0*k)*s.diff(v,x)
              +2*s.diff(v,x,2))/3,
    'wave0':-8*k*P0*s.diff(v,x),
    'wave1':-4*k*P0*(k*P0*s.diff(v,x)+s.diff(v,x,2)),
    'transverse':s.Integer(0),
}
for name in results:assert s.simplify(results[name]-expected[name])==0
c0=-k*(4*k*P0+27)/24
c1=-s.Rational(1,6)/P0
assert s.simplify(results['old']+c0*results['wave0']+
                  c1*results['wave1'])==0
print('joint first-time null curl: 0',flush=True)
