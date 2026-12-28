#!/usr/bin/env python3
"""Exact controls for SIF-T1–7. Written proofs establish infinite statements."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json

HERE = Path(__file__).resolve().parent
PROOF = HERE / "SHUNYA_INFORMATION_FLATNESS.md"
CERT = HERE / "SHUNYA_INFORMATION_FLATNESS_CERTIFICATE.json"
SOURCE = HERE.parent / "source_intervals.json"
PIN = "efbdf0097008b38a55cf5319c8640957bd66913ca8ca3481591d2b43c5beb86d"
CHECKS = Counter()


def need(condition, block):
    if not condition:
        raise ArithmeticError(f"failed: {block}")
    CHECKS[block] += 1


# Exact low-to-high coefficient polynomials; zero is ().
def pol(xs):
    xs = list(map(Q, xs))
    while xs and not xs[-1]:
        xs.pop()
    return tuple(xs)


def add(p,q):
    return pol((p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
               for i in range(max(len(p),len(q))))


def scale(p,k):
    return pol(k*x for x in p)


def mul(p,q):
    if not p or not q:
        return ()
    r = [Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            r[i+j] += a*b
    return pol(r)


def mon(k):
    return pol([0]*k+[1])


ONE, Y, V, C = pol([1]), pol([0,1]), pol([0,1,-1]), pol([-1,2])


def smul(x,k):
    return tuple(scale(p,k) for p in x)


def sadd(x,z):
    return tuple(add(p,q) for p,q in zip(x,z))


def A(x):
    p,q=x
    return scale(mul(V,q),-4),p


def Z(x):
    return x[0],scale(x[1],-1)


def W(x):
    return sadd(tuple(mul(C,p) for p in x), A(x))


def Wi(x):
    return sadd(tuple(mul(C,p) for p in x), smul(A(x),-1))


def J(x):
    return W(Z(x))


def F(x):
    return sadd(J(Z(x)),smul(Z(J(x)),-1))


def pi(x):
    p,_=x
    return (p[0] if p else Q(0),sum(p,Q(0)))


def divide_v(p):
    # Polynomial long division, divisor y-y².
    rem=p
    out=()
    while len(rem)>=3:
        k=len(rem)-3
        term=scale(mon(k),-rem[-1])
        out=add(out,term)
        rem=add(rem,scale(mul(V,term),-1))
    need(not rem,"T3_exact_division")
    return out


def rank(matrix):
    a=[list(map(Q,r)) for r in matrix]
    if not a:
        return 0
    row=0
    for col in range(len(a[0])):
        pivot=next((i for i in range(row,len(a)) if a[i][col]),None)
        if pivot is None:
            continue
        a[row],a[pivot]=a[pivot],a[row]
        t=a[row][col]
        a[row]=[x/t for x in a[row]]
        for i in range(row+1,len(a)):
            t=a[i][col]
            if t:
                a[i]=[x-t*y for x,y in zip(a[i],a[row])]
        row+=1
        if row==len(a):
            break
    return row


def coords(x,n):
    return [p[i] if i<len(p) else Q(0)
            for p,k in zip(x,(n+1,n)) for i in range(k)]


def poly_controls():
    for n in range(0,17):
        basis=[(mon(k),()) for k in range(n+1)]+[((),mon(k)) for k in range(n)]
        labels=[pi(x) for x in basis]
        need(rank(list(zip(*labels)))==(1 if n==0 else 2),"T2_quotient_rank")
        if n:
            # F of the appropriate ambient basis gives every generator of N ∩ E_n.
            kernel=[F((mon(k),())) for k in range(n)]
            kernel += [F(((),mon(k))) for k in range(n-1)]
            columns=[coords(x,n) for x in kernel]
            need(rank(list(zip(*columns)))==2*n-1,"T3_memory_rank")
            need(all(pi(x)==(0,0) for x in kernel),"T2_kernel_labels")
        for x in basis:
            need(Z(Z(x))==x,"T1_Z_involution")
            need(J(J(x))==x,"T1_J_involution")
            need(Wi(W(x))==x and W(Wi(x))==x,"T1_return_inverse")
            need(F(x)==smul(A(x),2),"T1_order_defect")
            need(Z(F(Z(x)))==smul(F(x),-1),"T1_odd_curvature")
            need(F(F(x))==tuple(scale(mul(V,p),-16) for p in x),"T1_square")
            need(pi(Z(x))==pi(x),"T2_Z_descent")
            l,r=pi(x)
            need(pi(J(x))==(-l,r),"T2_J_descent")
            need(pi(F(x))==(0,0),"T2_commutator_killed")
            if n:
                interpolation=pol([l,r-l])
                rpoly=divide_v(add(x[0],scale(interpolation,-1)))
                need(len(rpoly)<=max(0,n-1) and len(x[1])<=n,"T3_degrees")
                need(add(interpolation,mul(V,rpoly))==x[0],"T3_inverse")
        if n:
            x=(pol(Q((k+2)*(-1)**k,k+1) for k in range(n+1)),
               pol(Q(k-1,k+2) for k in range(n)))
            l,r=pi(x)
            interpolation=pol([l,r-l])
            rpoly=divide_v(add(x[0],scale(interpolation,-1)))
            need(add(interpolation,mul(V,rpoly))==x[0],"T3_mixed_inverse")
    # Endpoint polynomial sequence witnesses, not a finite proof of norm convergence.
    p=q=ONE
    for k in range(1,17):
        p=mul(p,pol([1,-1]));q=mul(q,Y)
        need(pi((p,()))==(1,0),"T4_fixed_left_label")
        need(pi((q,()))==(0,1),"T4_fixed_right_label")


@dataclass(frozen=True)
class G:
    re: Q=Q(0)
    im: Q=Q(0)

    @staticmethod
    def coerce(x):
        return x if isinstance(x,G) else G(Q(x))

    def __add__(self,z):
        z=G.coerce(z)
        return G(self.re+z.re,self.im+z.im)
    __radd__=__add__
    def __neg__(self):
        return G(-self.re,-self.im)
    def __sub__(self,z):
        return self+-G.coerce(z)
    def __rsub__(self,z):
        return G.coerce(z)+-self
    def __mul__(self,z):
        z=G.coerce(z)
        return G(self.re*z.re-self.im*z.im,self.re*z.im+self.im*z.re)
    __rmul__=__mul__
    def conj(self):
        return G(self.re,-self.im)
    def abs2(self):
        return self.re*self.re+self.im*self.im
    def __truediv__(self,z):
        z=G.coerce(z)
        t=self*z.conj()
        d=z.abs2()
        return G(t.re/d,t.im/d)
    def __rtruediv__(self,z):
        return G.coerce(z)/self
    def __pow__(self,n):
        if n<0:
            return (1/self)**(-n)
        r=G(Q(1))
        for _ in range(n):
            r=r*self
        return r


def mat(a,b,c,d):
    return ((G.coerce(a),G.coerce(b)),(G.coerce(c),G.coerce(d)))


I=mat(1,0,0,1)
O=mat(0,0,0,0)
Z0=mat(1,0,0,-1)
ii=G(Q(0),Q(1))


def mm(a,b):
    return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(2)),G())
                       for j in range(2)) for i in range(2))


def ms(a,b):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))


def ma(a,b):
    return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))


def adj(a):
    return tuple(tuple(a[j][i].conj() for j in range(2)) for i in range(2))


def mv(a,x):
    return tuple(sum((r[k]*x[k] for k in range(2)),G()) for r in a)


def norm2(x):
    return sum(t.abs2() for t in x)


def quad(h,x):
    return sum((t.conj()*u for t,u in zip(x,mv(h,x))),G())


def pull(h,w):
    return mm(mm(adj(w),h),w)


def metric_controls():
    examples=[]
    for b in [Q(1),Q(2),Q(57,2)]:
        for gamma in [Q(1),Q(3),Q(17),Q(3*10**12+1)]:
            for delta in [Q(0),Q(1,4),Q(-1,4),Q(49,100)]:
                a=b*b
                root=G(gamma,-delta)
                mu=root**2
                y=a/(a+mu)
                v=y*(1-y)
                s=2*b*root/(a+mu)
                c=2*y-1
                w=mat(c,-s,s,c)
                wi=mat(c,s,-s,c)
                j=mm(w,Z0)
                f=ms(w,wi)
                om=G(b+delta,gamma)/G(b-delta,-gamma)
                need(s*s==4*v and c*c+s*s==G(Q(1)),"T6_scaled_carrier")
                need(mm(w,wi)==I and mm(j,j)==I,"T6_reciprocity")
                need(c+ii*s==om and c-ii*s==1/om,"T6_eigenvalues")
                need(mm(adj(w),w)==mm(w,adj(w)),"T6_normal")
                need(ma(f,mm(mm(Z0,f),Z0))==O,"T6_even_projection")
                need(mm(f,f)==mat(-16*v,0,0,-16*v),"T6_square")
                d=om.abs2()-1/om.abs2()
                h=a+gamma*gamma+delta*delta
                need(d==8*b*h*delta/(h*h-4*a*delta*delta),"T6_strain_formula")
                defect=ms(mm(adj(w),w),mm(adj(wi),wi))
                need(defect==adj(defect),"T6_Hermitian_defect")
                need(mm(defect,defect)==mat(d*d,0,0,d*d),"T6_strain_eigen_abs")
                r2=max(om.abs2(),1/om.abs2())
                # Exact squared version of sqrt(4+eta²) = R²+R^-².
                need((r2+1/r2)**2==4+d*d,"T6_growth_bridge")
                e=(G(Q(1)),G())
                need(norm2(mv(w,e))==norm2(mv(wi,e)),"T7_seed_blindness")
                need(norm2(mv(f,e))==4*s.abs2(),"T6_seed_curvature")
                if not delta:
                    need(defect==O and pull(I,w)==I,"T5_on_line_metric")
                    need(f!=O,"T7_on_line_curved")
                    # A nonuniform even if W² flat form at 90° validates metric symmetrization.
                    if y==G(Q(1,2)):
                        h0=mat(2,1,1,3)
                        need(pull(h0,w)==pull(h0,wi),"T5_two_order_noninvariant_form")
                        need(pull(h0,w)!=h0,"T5_single_step_noninvariant_control")
                        h1=ma(h0,pull(h0,w))
                        h2=ma(h1,pull(h1,Z0))
                        need(pull(h2,w)==h2 and pull(h2,Z0)==h2 and pull(h2,j)==h2,
                             "T5_metric_symmetrization")
                else:
                    need(defect!=O and abs(d)>0,"T7_off_line_strain")
                    x=(G(Q(1)),ii)
                    need(quad(defect,x).im==0 and quad(defect,x).re!=0,
                         "T7_mixed_probe_detects")
                    # Real affine odd polynomial attaining i/s at non-real y:
                    target=ii/s
                    q1=target.im/y.im
                    q0=target.re-q1*y.re
                    need(s*(q0+q1*y)==ii,"T7_mixed_probe_polynomial")
                if b==1 and gamma in [1,3] and delta in [0,Q(1,4)]:
                    examples.append({"b":str(b),"gamma":str(gamma),"delta":str(delta),
                                     "strain_abs":str(abs(d)),"synthetic":True})
    return examples


def source_controls():
    need(hashlib.sha256(SOURCE.read_bytes()).hexdigest()==PIN,"actual_source_pin")
    doc=json.loads(SOURCE.read_text())
    need(doc["status"]=="PASS_ILC1_INFINITE_LAYER_CUT","actual_source_status")
    a=Q(doc["anchor"])
    need(a==Q(3249,4),"actual_anchor")
    lo1,hi1=map(Q,doc["moments"][1])
    lo2,hi2=map(Q,doc["moments"][2])
    lower=lo1-hi2
    upper=hi1-lo2
    need(Q(115,1000)<lower<=upper<Q(116,1000),"actual_curvature_interval")
    need(16*lower>Q(184,100),"actual_order_curvature_lower")
    need(8*lower>Q(92,100),"actual_relative_curvature_lower")
    b=Q(57,2);T=3*10**12
    need(b*b==a and a<T**4,"actual_height_arithmetic")
    bound=4*b/(T*T*(1-a/T**4))
    need(bound<Q(127,10**25),"actual_information_strain_upper")
    return {"archive_sha256":PIN,"anchor":str(a),"height_imported":str(T),
            "s0_lower":"115/1000","s0_upper":"116/1000",
            "source_pairing_F2e_upper":"-184/100",
            "comparison_F_e_squared_lower":"184/100",
            "comparison_relative_F_e_squared_lower":"92/100",
            "metric_order_strain_upper":"127/10^25"}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    poly_controls()
    examples=metric_controls()
    actual=source_controls()
    out={"status":"PASS_SIF_T1_T7_EXACT_CONTROLS",
         "proof_sha256":hashlib.sha256(PROOF.read_bytes()).hexdigest(),
         "checks_by_group":dict(sorted(CHECKS.items())),
         "exact_checks":sum(CHECKS.values()),
         "actual_source_bound_arithmetic":actual,"synthetic_mode_witnesses":examples,
         "scope":"Finite rational controls and pinned source intervals; written proofs establish general and infinite statements. No new zero verification or RH proof."}
    payload=json.dumps(out,indent=2,sort_keys=True)+"\n"
    if args.check:
        if CERT.read_text()!=payload:
            raise SystemExit("certificate mismatch")
    else:
        CERT.write_text(payload)
    print(out["status"],out["exact_checks"])


if __name__=="__main__":
    main()
