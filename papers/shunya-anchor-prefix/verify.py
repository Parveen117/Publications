"""SAAP: fresh exact prime–Gamma localizers, anchor flow, prefix tests.
Imports pinned interval routines only; does not replay the SAAI certificate.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha1
import importlib.util
import json
from math import comb
HERE=Path(__file__).resolve().parent
PARENT=HERE.parent/"shunya-arithmetic-abel-inertia"
def blob(p):
    b=p.read_bytes();return sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
if blob(PARENT/"verify.py")!="7cdc037d67f0ba0847a42172b3a874b9352c3566" or blob(PARENT/"THEOREM.md")!="2bc7a3fb3a42b78a8b4a2a1e070edc833848d7f4":
    raise ArithmeticError("SAAI pin mismatch")
spec=importlib.util.spec_from_file_location("saai_interval",PARENT/"verify.py")
I=importlib.util.module_from_spec(spec);spec.loader.exec_module(I)
I.COUNTS.clear()
ck=I.ck;iv=I.iv;add=I.add;sub=I.sub;mul=I.mul;div=I.div;scale=I.scale
def positive_ldl(H):
    A=[r[:] for r in H];p=[]
    for i in range(len(A)):
        d=A[i][i];p.append(d)
        if d[0]<=0:break
        for j in range(i+1,len(A)):
            for k in range(j,len(A)):
                A[j][k]=sub(A[j][k],div(mul(A[j][i],A[i][k]),d));A[k][j]=A[j][k]
    return p
def trace_steps(H,B):
    A=[r[:] for r in H];C=[r[:] for r in B];n=len(A)
    trace=iv(0);traces=[];piv=[]
    for i in range(n):
        p=A[i][i];piv.append(p)
        if p[0]<=0:break
        trace=add(trace,div(C[i][i],p));traces.append(trace)
        ell={j:div(A[j][i],p) for j in range(i+1,n)}
        for j in range(i+1,n):
            for k in range(j,n):
                A[j][k]=sub(A[j][k],mul(ell[j],A[i][k]));A[k][j]=A[j][k]
                C[j][k]=add(sub(sub(C[j][k],mul(ell[j],C[i][k])),mul(ell[k],C[j][i])),
                            mul(mul(ell[j],ell[k]),C[i][i]));C[k][j]=C[j][k]
    return piv,traces
def ser(x):return list(map(str,x))
def bank(h,L,D,m=1):
    H=[[h[m*(2*L+i+j)] for j in range(D)] for i in range(D)]
    B=[[h[m*(2*L+i+j+1)] for j in range(D)] for i in range(D)]
    C=[[sub(H[i][j],B[i][j]) for j in range(D)] for i in range(D)]
    return H,B,C
def actual():
    K=27;out=[]
    for s in (43,47):
        h1,np1,nt1=I.moments(s,128,192,K)
        h2,np2,nt2=I.moments(s,256,320,K)
        h=[iv(0)]+[(max(a[0],b[0]),min(a[1],b[1])) for a,b in zip(h1[1:],h2[1:])]
        ck(all(a<=b for a,b in h),"actual_fresh_overlap")
        # Two localizers (0 and 1), multiple shifted and powered banks.
        records=[]
        for m,L,D in [(1,1,12),(1,4,9),(1,7,6),(2,1,6),(2,3,4),(3,1,4)]:
            H,B,C=bank(h,L,D,m)
            piv,tr=trace_steps(H,B)
            lo=positive_ldl(B);hi=positive_ldl(C)
            good=min(len(piv),len(lo),len(hi),len(tr))
            good=min(good,next((i for i,x in enumerate(piv) if x[0]<=0),good),
                     next((i for i,x in enumerate(lo) if x[0]<=0),good),
                     next((i for i,x in enumerate(hi) if x[0]<=0),good),
                     next((i for i,x in enumerate(tr) if not 0<x[0]<=x[1]<i+1),good))
            ck(good>=D-1,"actual_localized_prefix_degree")
            # Preserve requested order versus actually certified degree; never silently promote.
            for i in range(good):
                d=i+1
                ck(piv[i][0]>0 and lo[i][0]>0 and hi[i][0]>0,"actual_three_positive_pivots")
                ck(0<tr[i][0]<=tr[i][1]<d,"actual_trace_inside")
            # The differential identity applies to m=1 only; powered x->u^m flow uses u not u^m.
            flow=[]
            if m==1:
                for i in range(good):
                    d=i+1
                    g=sub(iv(d*(2*L+d-1)),scale(tr[i],2*(L+d-1)))
                    ck(g[0]>-d*(d-1) and g[1]<d*(2*L+d-1),"actual_differential_bound")
                    flow.append(ser(g))
            records.append({"m":m,"L":L,"requested_D":D,"certified_D":good,
             "H_pivots":[ser(v) for v in piv[:good]],"xH_pivots":[ser(v) for v in lo[:good]],
             "one_minus_xH_pivots":[ser(v) for v in hi[:good]],
             "trace_intervals":[ser(v) for v in tr[:good]],"log_anchor_derivative_intervals":flow})
        out.append({"s":s,"a":str((F(s)-F(1,2))**2),"prime_cutoffs":[128,256],"Gamma_shifts":[192,320],
                    "prime_counts":[np1,np2],"prime_power_counts":[nt1,nt2],
                    "moments_h1_to_h27":[ser(v) for v in h[1:]],"banks":records})
    return out
# exact rational complex algebra and linear algebra
cx=lambda r,i=0:(F(r),F(i))
def cadd(a,b):return (a[0]+b[0],a[1]+b[1])
def cneg(a):return (-a[0],-a[1])
def csub(a,b):return cadd(a,cneg(b))
def cmul(a,b):return I.cmul(a,b)
def conj(a):return (a[0],-a[1])
def cdiv(a,b):
    d=b[0]**2+b[1]**2
    if not d:raise ArithmeticError("complex zero")
    return tuple(x/d for x in cmul(a,conj(b)))
def cpow(a,k):return I.cpow(a,k)
def cabs1(a):return abs(a[0])+abs(a[1])
def cscale(a,s):return (a[0]*s,a[1]*s)
def det(A):
    A=[r[:] for r in A];n=len(A);z=F(1)
    for i in range(n):
        j=next((j for j in range(i,n) if A[j][i]),None)
        if j is None:return F(0)
        if j!=i:A[i],A[j]=A[j],A[i];z=-z
        p=A[i][i];z*=p
        for j in range(i+1,n):
            q=A[j][i]/p
            for k in range(i+1,n):A[j][k]-=q*A[i][k]
    return z
def mm(A,B):return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def transpose(A):return list(map(list,zip(*A)))
def inverse(A):
    n=len(A);a=[r[:]+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        j=next(j for j in range(i,n) if a[j][i])
        a[i],a[j]=a[j],a[i];p=a[i][i];a[i]=[v/p for v in a[i]]
        for j in range(n):
            if i!=j:
                q=a[j][i];a[j]=[v-q*w for v,w in zip(a[j],a[i])]
    return [r[n:] for r in a]
def norminf(A):return max(sum(abs(v) for v in r) for r in A)
def mdiff(A,B):return [[x-y for x,y in zip(r,s)] for r,s in zip(A,B)]
def moment(bank,k):return I.moment(bank,k)
def hankel(bank,L,D,offset=0):
    h={k:moment(bank,k) for k in range(2*L+offset,2*L+offset+2*D-1)}
    return [[h[2*L+i+j+offset] for j in range(D)] for i in range(D)]
def determinant_flow(bank,L,D):
    h={k:moment(bank,k) for k in range(2*L,2*L+2*D)}
    H=[[h[2*L+i+j] for j in range(D)] for i in range(D)]
    deriv=[[(2*L+i+j)*(h[2*L+i+j]-h[2*L+i+j+1]) for j in range(D)] for i in range(D)]
    d=F(0)
    for i in range(D):
        R=[r[:] for r in H];R[i]=deriv[i];d+=det(R)
    R=[r[:] for r in H];R[-1]=[h[2*L+D+j] for j in range(D)]
    M=det(R)
    ck(d==D*(2*L+D-1)*det(H)-2*(L+D-1)*M,"exact_anchor_flow")
    return d,det(H)
def polyval(p,z):
    f=cx(0)
    for q in reversed(p):f=cadd(cmul(f,z),q)
    return f
def lagrange(nodes,j):
    p=[cx(1)];den=cx(1)
    for k,v in enumerate(nodes):
        if j==k:continue
        q=[cx(0)]*(len(p)+1)
        for i,c in enumerate(p):
            q[i]=csub(q[i],cmul(c,v));q[i+1]=cadd(q[i+1],c)
        p=q;den=cmul(den,csub(nodes[j],v))
    return [cdiv(c,den) for c in p]
def prefix_basis(nodes,values,L):
    d=len(nodes);basis=[]
    for vec in values:
        p=[cx(0)]*d
        for j in range(d):
            v=cdiv(vec[j],cpow(nodes[j],L))
            for k,c in enumerate(lagrange(nodes,j)):p[k]=cadd(p[k],cmul(v,c))
        ck(all(c[1]==0 for c in p),"real_interpolation")
        basis.append([c[0] for c in p])
    return transpose(basis)
def prefix_controls():
    # Exact normalized rational source, including one nonreal pair and a strictly smaller tail.
    # Angles are deliberately enlarged synthetic controls, not actual zero geometry.
    nodes=[cx(F(3,4)),cx(F(1,2),F(1,8)),cx(F(1,2),-F(1,8))]
    nu=[2,3,3]
    tail=[(cx(F(1,16)),2),(cx(F(1,32)),1)]
    source=list(zip(nodes,nu))+tail
    values=[[cx(1),cx(0),cx(0)],[cx(0),cx(1),cx(1)],[cx(0),cx(0,1),cx(0,-1)]]
    J=[[F(2),F(0),F(0)],[F(0),F(6),F(0)],[F(0),F(0),F(-6)]]
    T=[[F(3,4),F(0),F(0)],[F(0),F(1,2),F(-1,8)],[F(0),F(1,8),F(1,2)]]
    JT=mm(J,T);records=[]
    # cabs1 coefficients bounds on unit disk; r_* chosen BELOW min modulus.
    rstar=F(1,2);rprime=F(1,16)
    C=sum(sum(cabs1(c) for c in lagrange(nodes,j)) for j in range(3))
    tail2=sum(n*(u[0]**2+u[1]**2) for u,n in tail)
    rho=nodes[0][0]*(nodes[1][0]**2+nodes[1][1]**2)
    C0=prefix_basis(nodes,values,0)
    d0=det(C0)
    for L in (1,2,3,6,10):
        P=prefix_basis(nodes,values,L)
        ck(det(P)==d0*rho**(-L),"prefix_determinant_scaling")
        H0=hankel(list(zip(nodes,nu)),L,3);B0=hankel(list(zip(nodes,nu)),L,3,1)
        ck(mm(mm(transpose(P),H0),P)==J,"prefix_exact_congruence")
        ck(mm(mm(transpose(P),B0),P)==JT,"prefix_exact_pencil")
        H=mm(mm(transpose(P),hankel(source,L,3)),P)
        B=mm(mm(transpose(P),hankel(source,L,3,1)),P)
        ck(det(hankel(source,L,3))==det(H)*rho**(2*L)/d0**2,"synthetic_prefix_det_factorization")
        # infinity matrix norm <= 3 times entrywise bound; use explicit larger norm constant.
        eps=3*C*C/rstar**2*(rprime/rstar)**(2*L-2)*tail2
        ck(norminf(mdiff(H,J))<=eps,"prefix_tail_bound")
        ck(norminf(mdiff(B,JT))<=rprime*eps,"prefix_shift_tail_bound")
        if eps<2:
            ck(I.inertia(H)==(2,1,0),"stable_signed_prefix")
            E=mdiff(mm(inverse(H),B),T)
            ck(norminf(E)<=(rprime+norminf(T))*eps/(2-eps),"prefix_pencil_error_bound")
        records.append({"L":L,"tail_norm_upper":str(eps),"certified_inertia":list(I.inertia(H)) if eps<2 else None})
    for L,D in [(1,1),(1,2),(1,3),(2,2),(4,4)]:
        determinant_flow(source,L,D)
    # Simple anchor boundary: h2=0 for the conjugate pair at angle pi/4,
    # derivative is nonzero; enlarged-angle algebraic control only.
    crossing=[(cx(F(1,4),F(1,4)),1),(cx(F(1,4),-F(1,4)),1)]
    d,H=determinant_flow(crossing,1,1)
    ck(H==0 and d>0,"anchor_flow_crosses_zero")
    # Exact tail polynomial recurrence on a selected finite bank, not full source.
    p=[cx(1)]
    for u in nodes:
        q=[cx(0)]*(len(p)+1)
        for j,v in enumerate(p):
            q[j]=csub(q[j],cmul(v,u));q[j+1]=cadd(q[j+1],v)
        p=q
    ck(all(c[1]==0 for c in p),"finite_recurrence_real")
    for k in (1,2,5):
        ck(sum(p[j][0]*moment(list(zip(nodes,nu)),k+j) for j in range(4))==0,"prefix_recurrence_exact")
        ck(sum(p[j][0]*moment(source,k+j) for j in range(4))!=0,"full_recurrence_tail_obstruction")
    return {"synthetic_only":True,"prefix_distinct_inertia":[2,1,0],"records":records,
            "recurrence_coefficients_low_to_high":[str(c[0]) for c in p],"anchor_simple_crossing_derivative":str(d)}
def limit_controls():
    b=lambda k:F(comb(2*k-2,k-1),4**(k-1))
    records=[]
    for m,L,D in [(1,1,12),(1,4,9),(1,7,6),(2,1,6),(2,3,4),(3,1,4)]:
        H=[[b(m*(2*L+i+j)) for j in range(D)] for i in range(D)]
        B=[[b(m*(2*L+i+j+1)) for j in range(D)] for i in range(D)]
        ck(I.inertia(H)==I.inertia(B)==I.inertia(mdiff(H,B))==(D,0,0),"arcsine_three_exact_positive")
        dH=[[m*(2*L+i+j)*(b(m*(2*L+i+j))-b(m*(2*L+i+j)+1)) for j in range(D)] for i in range(D)]
        ck(dH==[[v/2 for v in row] for row in H],"arcsine_true_anchor_derivative")
        tau=sum(mm(inverse(H),B)[i][i] for i in range(D))
        if m==1:
            ck(tau==F(D*(2*L+D-1)-F(D,2),2*(L+D-1)),"arcsine_exact_trace_limit")
        records.append({"m":m,"L":L,"D":D,"limiting_pencil_trace":str(tau),"log_det_derivative_limit":str(F(D,2))})
    return records
def main():
    data=actual();controls=prefix_controls();limits=limit_controls()
    print(json.dumps({"title":"SAAP anchor flow and radial prefix recovery",
        "parent_proof_and_interval_code_pinned":True,"actual":data,"controls":controls,"arcsine_limit_controls":limits,
        "checks":sum(I.COUNTS.values()),"check_categories":I.COUNTS,
        "actual_unknown_prefix_nodes_or_inertia":"NOT EVALUATED","all_degree_positivity":"OPEN","RH":"OPEN"},indent=2))
if __name__=="__main__":main()
