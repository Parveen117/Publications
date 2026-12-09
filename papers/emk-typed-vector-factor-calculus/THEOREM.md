# Typed vector calculus and closed ordered products on an EMK carrier

9 December 2026. A source-pinned finite mathematical paper drawn from the public EMK tensor calculus R7 and the RKF admissible factorization theorem. The result is a typed route from vector/dual transport to finite exterior curvature and full-record loop closure. The smooth extension has its own assumptions. Standard tensor and bundle identities are credited as established mathematics; the framework-specific contribution is their declared carrier, memory and source/target bookkeeping.

## Abstract

Square matrices can represent a vector transport, a bilinear metric, a response map or a cyclic signal operator. Their types determine which multiplication, dualization and closure tests are legal. On the admitted two-mode EMK carrier we prove exact rational matrix identities, show the parity blindness of even-rank tensor observations, give a finite covariant product and integration law, and derive discrete curved-square and Bianchi identities. A closed endpoint product may preserve a metric while failing carrier or sheet return; admissible factorization retains hierarchy, winding, ordered memory and cross-factor curvature. The paper supplies no universal physical spacetime, field equation or Nyquist–Onsager identification.

## 1. Carrier, frames and distinct matrices

Work over Q for exact finite controls. Let V_e,V_m be named two-dimensional vector carriers with their duals. A tensor type is an ordered list of named vector or dual slots; a tensor product concatenates slot lists. For a frame v'_f=G_f v_f, a covector transforms as alpha'_f=G_f^(-T)alpha_f. A cross-fiber scalar alpha_e^T B v_m requires a declared B:V_m->V_e, changing as B'=G_e B G_m^(-1). Substitution gives alpha_e'^T B'v_m'=alpha_e^T Bv_m. Without B that contraction is undefined.

An endomorphism T transforms by GTG^(-1), while a symmetric bilinear metric H transforms by G^(-T)HG^(-1). They are different types even when printed as 2x2 arrays. A force/flux response L in the companion [Nyquist–Onsager audit](../nyquist-onsager-matrix-audit/THEOREM.md) has its own pairing and calibration. No equality of these matrices follows from dimension alone.

## 2. KIR vector action and rank parity

On the admitted real/rational carrier set

    I=[[1,0],[0,1]],  R=[[0,-1],[1,0]],
    K=[[0,1],[1,0]],  RK=R K.                    (1)

Direct multiplication gives R^2=-I, K^2=I and RK=-KR. For an invertible transport U, define rho_s(U) on each vector slot by U and on each dual slot by U^(-T). The tensor product of those actions is a group representation, so rho_s(UV)=rho_s(U)rho_s(V). On rank r, rho_s(-I)=(-1)^r I_s.

**Theorem V1 (blindness of an even-rank witness).** The ordered paths RK and KR differ by the central matrix -I. Every even-rank tensor lift gives them the same action, while a vector distinguishes them. A metric-only return is therefore not a full carrier return.

Proof. RK=-KR, hence RK=(-I)KR. Apply the group representation and the rank-parity law. At even rank rho_s(-I)=I; at odd rank it is -I. In particular a symmetric H satisfies (-I)^T H(-I)=H even though a nonzero vector v is sent to -v. The exact finite verifier checks both.

## 3. Area invariant and metric obstruction

Let E=[[0,1],[-1,0]]. For every real 2x2 U, direct expansion yields U^T E U=det(U)E. Consequently traceless generators R,K and RK have determinant-one exponentials preserving E. This is a nondegenerate alternating **area form**, not a symmetric positive metric.

**Theorem V2.** No nonzero symmetric H is fixed by both one-parameter flows exp(tR) and exp(sK) for all real t,s on this standard carrier.

Proof. Differentiating at zero gives R^T H+HR=0 and K^T H+HK=0. If H=[[a,b],[b,c]], the first equation gives b=0,c=a, so H=aI. The second is 2aK=0, hence a=0. Finite R and K separately preserve I; this does not contradict the continuous-flow statement. A moving H or restricted transport family is a different theorem.

## 4. Finite derivative, product and ordered integral

For a typed tensor field T_x at the source of an arrow e:x->y, invertible U_e and a **predeclared** target-fiber ledger L_e, define delta_e T=rho(U_e)T_x-T_y-L_e. Without a ledger, its product rule for typed T,S is

    delta_e(T tensor S)
      = delta_e T tensor rho(U_e)S_x
        + T_y tensor delta_e S.                    (2)

Proof. Add and subtract T_y tensor rho(U_e)S_x. With ledgers for T,S and T tensor S, add L_T tensor rho(U)S_x+T_y tensor L_S-L_TS. A chosen post hoc ledger that simply cancels a failed residue is not a predictive closure test. Tensor multiplication requires admitted slot concatenation; a nonlinear recognition projection need not preserve it.

For successive arrows U_1,...,U_n with B_j=L_j+delta_j T and T_j=rho(U_j)T_(j-1)-B_j, repeated substitution proves

    T_n=rho(U_n ... U_1)T_0
        -sum_(j=1)^n rho(U_n ... U_(j+1))B_j.      (3)

The empty downstream product is identity. Equation (3) is finite ordered integration, not a continuum time limit.

## 5. What a closed product must retain

The RKF factorization source describes a hierarchy-resolved sector Sigma with increments A_j, winding and memory. Its ordered holonomy is U_Sigma=exp(A_n)...exp(A_1). At an **admissible complete-state return cut**, U_Sigma=U_right U_left; winding adds; memory concatenates in order; the curvature ledger has left, right and cross-factor terms. These conditions are part of the source's admitted finite-word category. Here “closed ordered product” means this RKF12 finite holonomy together with complete-state winding, memory and curvature ledgers; no identification with a separate Vault Morphic closed product is asserted.

**Theorem V3 (endpoint no-go).** Equality of the endpoint product does not imply equality of the full ordered factor record, and metric return does not imply vector or sheet return.

Proof. Distinct path words may have the same product (insert U U^(-1)) while their ordered histories differ. The loop product -I preserves every symmetric metric by congruence but reverses a nonzero vector. A loop with product I and a nonzero declared integer sheet increment returns every vector but not the sheet. Separately on the real KIR carrier, [R,K]=2RK is nonzero; an ordered factor ledger that omits this cross term loses an algebraic contribution. This KIR example does not compute RKF's su(2) connection increments or its physical cross-curvature ledger. The admissible-cut source requires its own typed channels to be retained rather than inferred from endpoint equality.

This theorem does not assert every arbitrary word cut is an admissible hierarchy return. Refinement-stable length additionally uses RKF lambda-geometry 13's positive subdivision hypotheses.

## 6. Finite exterior square and Bianchi identity

At vertices i,j with invertible U_ij:V_i->V_j, define for a section s and terminal-fiber edge cochain alpha:

    (D_0 s)_ij=s_j-U_ij s_i,
    (D_1 alpha)_012=alpha_12-alpha_02+U_12 alpha_01,
    F_012=U_02-U_12 U_01.                         (4)

**Theorem V4.** (D_1D_0 s)_012=F_012 s_0. On a tetrahedron,

    F_123 U_01 - F_023 + F_013 - U_23 F_012 = 0. (5)

Proof. In the first expression the s_1 and s_2 terms cancel. For (5), substitute the four F definitions; direct edges cancel and associativity cancels the two U_23 U_12 U_01 terms. Under vertex frames, F_012'=G_2 F_012 G_0^(-1). Curvature need not vanish for the Bianchi identity. A curved D has D^2!=0, so a quotient ker D/im D is not automatically a cohomology group.

The smooth connection and curvature require an admitted differentiable base, connection A and enough regularity. Torsion additionally needs a direction bundle and soldering map. A physical interpretation or a nonabelian Stokes measurement needs its own source/readout bridge.

## 7. Certification map

| Claim | Status |
| --- | --- |
| Typed frame/dual pairing; V1 parity; V2 metric obstruction; V3 endpoint no-go; V4 finite curved square and Bianchi | Written proofs in this paper under stated finite carrier and category hypotheses |
| Rational matrix and vector controls; nonflat triangle; separate carrier/sheet return | Independent finite verifier and deterministic certificate |
| General nonlinear UGD scalar closure, an arbitrary physical metric, spacetime or global field equation | Not derived |
| Identification of these transport matrices with a Nyquist sample matrix or a physical Onsager response | Open typed and empirical bridge |

The primary public source is [Extra Ideas R7](https://github.com/Parveen117/extra-ideas/blob/9b1eaed871e158ad867e6e35bf89ec7744e8ccf7/02-relational-response/EMK_TENSOR_CALCULUS_R7.md), with its exact rational implementation and own source audit at that commit. [RKF factorization 12](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/thermodynamics/lambda_geometry/12_admissible_factorization_and_primitivity.md) supplies complete-state cut prerequisites; [RKF refinement 13](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/744ec1882d65a32f15fb732109c9f8c42350640b/theorum/thermodynamics/lambda_geometry/13_refinement_and_continuum_length.md) handles its later length refinement. This paper independently rederives the displayed finite algebra, not the unobserved physical sector.
