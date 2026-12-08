# OMP-2 — A native record gate and the observer-memory boundary

**Research note, 9 December 2026.** This packet transfers already written
finite results from [Extra Ideas R13, R20 and R23](SOURCE_MAP.md) into the
observer-measurement programme. Its useful new step is an explicit, typed
bridge: one R20 record preparation realizes the exact rational visibility
example in [OMP-1](THEOREM.md), while a fixed continuation exposes information
that its reduced observer had discarded. The native pairing and a quantum
probability interpretation have different logical roles.

## 1. Native source and declared readout

Use R20's two marked roles e0,e1 with matching positive pairing B, role
projectors Pi0,Pi1, and exchange K e0=e1, K e1=e0. Its specified writing
arrow is

~~~text
W = Pi0 ⊗ I + Pi1 ⊗ K;                    W² = I.
~~~

The tuple sign is R20's *constructed finite record ledger*, not a premise
that all physical systems factor this way. On a normalized real record
mu=(u e0+v e1)/sqrt(E), E=u²+v²>0, use the R20 native preparation
C e0=(e0+e1)/sqrt(2). Writing one mark produces

~~~text
Psi = W(C e0 ⊗ mu)
    = (e0 ⊗ mu + e1 ⊗ K mu)/sqrt(2).                  (N1)
~~~

R20 reads the system pair by matching all record labels:
Gsharp_ab = sum_m A_(a,m) A_(b,m). This is a native Gram response.
It is **not**, just by that notation, a physical density operator,
partial trace, probability distribution or single realized event.

**OMP-N1 (record-overlap bridge).** On this particular finite input,

~~~text
kappa = B(mu,K mu) = 2uv/(u²+v²),
Gsharp = (1/2) [[1,kappa],[kappa,1]],      -1 <= kappa <= 1.   (N2)
~~~

If one additionally identifies these roles with the two branch states
of OMP-1, embeds this positive real ledger in its complex Hilbert
adapter, and supplies its effects and quantum probability rule, then
gamma=kappa and

~~~text
q_0=(1+kappa)/2,   q_(pi/2)=1/2,
V=|kappa|,         D_F²=1-kappa²,
V²+D_F²=1.                                                 (N3)
~~~

The value of kappa is calculated *after choosing mu*; R20 does not select
mu or the physical pointer/effect. A negative kappa reverses the phase
readout; it is not a negative probability. Equation (N3) is the balanced,
pure-record special case of familiar complementarity in OMP-1, not a new
experimental law.

*Proof.* W leaves role 0's record as mu and exchanges role 1's record to
K mu. The two diagonal matching sums are 1/2; the cross sum is
B(mu,K mu)/2. Expanding the exchange gives 2uv/E. The bounds follow from
(u-v)²>=0 and (u+v)²>=0. Under the **additional** quantum identification,
the normalized record overlap is the real number gamma=kappa and the
off-diagonal entry of OMP-1's matrix is c=kappa/2. Substitution into
OMP-T1/T2 gives (N3). R20's reversible W leaves the complete joint
record available even when kappa=0. □

**Exact bridge instance.** Choose mu=(e0+3e1)/sqrt(10). Then
K mu=(3e0+e1)/sqrt(10), kappa=3/5 and the added adapter reads
q_0=4/5, q_(pi/2)=1/2, V=3/5, D_F=4/5. These are precisely OMP-1's
first rational control despite a different choice of record coordinates.
The native zero-overlap choice mu=e0 gives orthogonal records and q_0=1/2;
mu=(e0+e1)/sqrt(2) gives identical records and q_0=1. These different
outputs with the same W show why selecting a record preparation is a
substantive physical gate.

For fresh, separately retained slots mu_i written by the same controlled
exchange on this *fixed two-branch input*, matching the complete record
tuple multiplies the overlap: kappa_total=product_i kappa_i. This follows
by expansion of the finite tuple pairing, as in R20.2. It is not the
formula for arbitrary intervening native transport or reused slots:
R20.5–6 explicitly distinguish those histories.

## 2. An equal present record can conceal a different future

The following R20.6 witness shows why a single reduced pointer state cannot
be used as an autonomous dynamics when a record will interact again. Let
x be a native address and let b,c be two two-mark record slots. At the
first event consider the normalized finite states

~~~text
Omega = (|+1,0; b0,c0> + |-1,1; b1,c0>)/sqrt(2),
Xi    = (|+1,0; b0,c0> + |-1,1; b1,c1>)/sqrt(2).       (N4)
~~~

Both have the **same entire record-unresolved system pair array**:
one half on each of the ports (+1,0) and (-1,1), and zero cross terms.
Use exactly the same next native step on both: R18's
U with F=H+K, followed by W on *slot b*; slot c is retained untouched.
Let the local current be j(x)=Gsharp_01(x,x)+Gsharp_10(x,x).

**OMP-N2 (fixed-continuation nonclosure witness).** After that common
step, both states have local energy rho(0)=1/2, but

~~~text
j_Omega(0)=1/2,     j_Xi(0)=0.                         (N5)
~~~

*Proof.* The source update sends a role-0 amplitude at +1 to role 1 at
0 with positive factor 1/sqrt(2), and a role-1 amplitude at -1 to
role 0 at 0 with the same positive factor. Each arriving amplitude is
therefore 1/2. W_b toggles b for the role-1 arrival, so both arriving
records have b1. In Omega their c marks are both c0, producing the
two matching cross terms 1/4+1/4. In Xi the c marks are c0 and c1,
so those cross terms vanish. The two diagonal squares remain 1/4+1/4
in each case. At the first event b0 and b1 had already made the two
branches orthogonal in *both* preparations. This proves equal present
Gsharp and unequal future current under the same stated next action. □

Thus no map on present Gsharp **alone** can reproduce every next local
response for this continuation class. This is a finite memory result,
not a failure of complete native evolution and not a theorem that every
physical reduced state is non-Markovian. R23's future-response equivalence
and minimum observer depend on a *declared catalogue of future words*;
they supply the right way to specify which hidden distinctions matter.
They do not make physically unobserved record labels nonexistent.

R20.8 also shows that pairing-preserving processing of the record *alone*
leaves Gsharp unchanged. A joint inverse W can unwrite this single
record, but that assumes joint control and does not select an event or
erase an inaccessible record for free.

## 3. The event and probability boundary

R13 proves that **if** branch weight depends on nonnegative native squared
norm, is additive under orthogonal refinement and gives unit weight to a
unit preparation, then the weight equals squared norm. Applying that
*declared readout rule* to (N1) assigns weights 1/2 and 1/2. It does not
pick an actual branch. R13's first-exit law additionally specifies
monitoring after each move; coherent retention follows a different law.
Those policies cannot be identified silently with the R20 apparatus.

OMP-T3 still asks what supplies an individual record when the complete
input is label symmetric. The writing interaction W itself singles out
role 1 as the exchanged mark; one must examine the *complete physical
protocol* before claiming the symmetry obstruction applies. Neither
R13's conditional weights nor (N1)–(N5) provides a selected physical
preparation, outcome ontology, empirically calibrated detector, or
unequal-branch Born frequencies without its stated readout assumptions.

## 4. Evidence and next gate

The source theorems and their exact verification records are pinned in
[SOURCE_MAP.md](SOURCE_MAP.md). The independent finite control
[verify_native_bridge.py](verify_native_bridge.py) computes (N2)–(N3)
from rational record coordinates and reconstructs (N4)–(N5) with explicit
signed paths and complete record matching. It is a regression check of
these examples, not formal proof of the quantified results.

The next physical target is an explicitly specified joint source and
observer protocol that chooses preparation and readout, predicts an
individual event or states why that target should change, and supplies
a held-out observable beyond the standard quantum adapter. The record
gate and memory witness identify the missing inputs; the measurement
problem remains open.
