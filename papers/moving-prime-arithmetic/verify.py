"""Exact polynomial proof by tensor interpolation. No floating point or packages."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json

def check(v):
    if not v:
        raise ArithmeticError('invalid identity')

def power(values):
    # Recover coefficients from values at 0,1,2,3 in Newton form.
    ans=[F(0)]*4
    basis=[F(1)]
    while values:
        for i,c in enumerate(basis):
            ans[i]+=values[0]*c
        values=[v-u for u,v in zip(values,values[1:])]
        k=len(basis)
        basis=[(u-(k-1)*v)/k for u,v in zip([F(0)]+basis,basis+[F(0)])]
    return ans

def forms(a,t):
    h=[1,(1+t)/2,(3+3*t+t*t)/8,(15+15*t+6*t*t+t**3)/48]
    Q=[48*(h[i+2]-a*h[i+1]/2+a*a*h[i]/16) for i in range(2)]
    return Q+[Q[1]-Q[0]]

def proof():
    tables={}
    for i,label in enumerate(['H','Y','Y-H']):
        def value(x,v):
            a=F(18+x)
            t=a*(1+F(v,2*(1+v)))
            return -(1+v)**3*(forms(a,t)[i]+a**(2 if i==0 else 3)/4)
        rows=[power([value(x,v) for v in range(4)]) for x in range(4)]
        coeff=[power(list(col)) for col in zip(*rows)]
        check(all(c>=0 for row in coeff for c in row))
        for x,v in [(0,0),(7,5),(41,2)]:
            check(value(x,v)==sum(c*v**j*x**k for j,row in enumerate(coeff)
                                    for k,c in enumerate(row)))
        tables[label]=[[str(c) for c in row] for row in coeff]
    check(F(57,2)*F(2,3)>18)
    # Triangle estimates for remote terms, t>=18, 0<a<=t.
    g=[F(1),F(19,36),(1+F(3,18)+F(3,18**2))/8,
       (1+F(6,18)+F(15,18**2)+F(15,18**3))/48]
    h,y=[48*(g[i+2]+g[i+1]/2+g[i]/16) for i in range(2)]
    check(h<30 and y+h/18<30)
    tail=30*F(27,26)*F(3,2)**4/2**10
    check(tail<F(1,4))
    # Affine frame: Q=diag(-1,1), columns are 1 and (y-c)/s.
    for c in [-7,0,9]:
        for s in [F(1,7),F(2),F(100)]:
            for u,v in [(1,0),(0,1),(2,-3)]:
                r=u-c*v/s
                t=v/s
                q=-u*u+2*c*u*v/s+(1-c*c)*v*v/(s*s)
                metric=u*u-2*c*u*v/s+(1+c*c)*v*v/(s*s)
                check(q==-r*r+t*t and metric==r*r+t*t)
    return dict(status='PASS',coefficient_rows_v_columns_x=tables,
                far_tail_relative_upper=str(tail),frame_controls=27,
                claim='increments only',RH_proved=False)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--check',action='store_true')
    out=json.dumps(proof(),indent=2)+'\n'
    path=Path(__file__).with_name('certificate.json')
    if p.parse_args().check:
        check(path.read_text()==out)
    else:
        path.write_text(out)
    print('PASS: block signs, remote bound and moving frame controls')
