# QG-H218 — A finite signed-block approximation on a cut slice

H211 approximates a chosen analytic H199 cut trace by finite
two-dimensional native **leading** waves. Here each preparation is
passed through R35's actual signed sixteen-role block \(Z\). For any
fixed compact observed patch strictly inside the analytic chart there
are finite-support initial native fields whose signed block readouts
converge uniformly to the chosen trace at sampled addresses and event
counts. The proof gives separate budgets for analytic truncation, mode
amplitudes, block error, sampling and optional rational rounding.
These preparations depend on the target. No physical interaction or
Maxwell calibration is selected by the approximation.

## 1. Wave and coefficient budget

Use H211.7–8 in its fixed native frame on \(y=0\), with
\(u=t/\sqrt2-x,\ v=t/\sqrt2+x,\ z=e^{\mathrm i u},w=e^{\mathrm i v}\).
For the trace \(C\) and its one-way seed \(C_{\rm seed}\), the
entrywise analytic quotient
\[
 Q=(C-C_{\rm seed})/[zw(z-1)(w-1)]
\]
has a removable extension bounded in each entry by \(M\) on a complex
closed bidisk \(|z-1|,|w-1|\le R<1\). Take \(0<\theta<1\), restrict
the measured patch to \(|z-1|,|w-1|\le\theta R\) in the local real
chart and truncate \(Q\) to bidegree \(N\ge0\). H211 realizes the real
trace \(C_N=C_{\rm seed}+\operatorname{Re}[zw(z-1)(w-1)Q_N]\) by
a finite sum of two-dimensional propagating native leading waves.
Its Frobenius trace error is at most
\[
 E^{\rm an}_N=
 4M(1+\theta R)^2(\theta R)^2\,\theta^{N+1}/(1-\theta)^2 .
 \tag{H218.1}
\]
This is twice H211's maximum-entry bound for a \(2\times2\) matrix.

Write \(B=N+2,\ \kappa_N=3B\) and \(s_N=\sum_{i=0}^N(2/R)^i\).
For H199's seed with strengths \(a,b\) use
\[
 A_N=\sqrt2+|a|+\sqrt2|b|+
           8M\sqrt{1+B}\,s_N^2 .
 \tag{H218.2}
\]
Then the total sum of the Frobenius norms of all lifted complex
mode amplitudes, including conjugates with their real-part weights,
is at most \(A_N\). Each mode has
\(K=|k_x|+|k_y|\le\kappa_N\) and \(|\omega|\le \kappa_N\).

**Proof.** Each matrix Taylor coefficient has Frobenius norm at most
\(2M/R^{i+j}\). Expanding \(zw(z-1)^{i+1}(w-1)^{j+1}\) has absolute
coefficient sum \(2^{i+j+2}\), giving a trace modal sum bounded by
\(8M s_N^2\) before polarization. For each positive pair of powers
\(1\le n,m\le B\), H211.5 realizes a component matrix
\(D=(d_+\ d_-)\) by two transverse modes \(k_y=\pm2\sqrt{nm}\)
with columns
\[
 D_\pm=\tfrac12\bigl(d_+\pm\sqrt{n/m}\,d_-\ ,\
                         d_-\pm\sqrt{m/n}\,d_+\bigr).
\]
In either sign the columns are in the required channel ratio.
Their sum is \(D\), and Cauchy–Schwarz yields
\[
 \|D_+\|_F+\|D_-\|_F
 \le \sqrt{(1+m/n)\|d_+\|^2+(1+n/m)\|d_-\|^2}
 \le \sqrt{1+B}\|D\|_F .
\]
Replacing a complex wave by its real part assigns one-half to each
of its conjugate pair and does not increase this norm sum.
The original H199 seed is a constant \(I\) plus two pure incident
sines with total norm bound \(\sqrt2+|a|+\sqrt2|b|\).
Since \(|k_x|=|m-n|\le B-1,\ |k_y|\le2B\), the stated frequency
cutoff follows. All calibrations in (H218.2) refer to prepared
source amplitudes, not particle numbers or physical energies.

## 2. Finite block and sampling estimate

Fix a time interval \([t_0,t_0+T]\) containing the requested patch,
with \(T>0\), and \(|x|\le X\) on that patch. The initial time \(t_0\)
need not belong to the analytic patch: the chosen finite modes have
global plane-wave formulas and are initialized at \(t_0\). Use a
positive dimensionless native long-scale parameter \(\epsilon\) with
\(\epsilon\kappa_N\le1/2\). For a requested point \((t,x,0)\), read at
\[
 j=\lfloor(t-t_0)/\epsilon\rfloor,\qquad
 h_x=\operatorname{nearest}(x/\epsilon),\qquad h_y=0 .
\]
Either nearest address is allowed at a tie. One component address
step is two original coarse address steps. One signed block corresponds
to eight original events. Scaling both labels by \(\epsilon\) here is
the R35 leading-flow comparison. It gives no duration in seconds
or length in metres.

Embed the H211 two-channel role amplitudes into the sixteen-role
native coefficient by inverting the fixed channel rotation and using
R36.3's isometric decoder. Denote this fixed isometry by \(\iota_C\).
For one complex plane wave with spatial factors
\(e^{-\mathrm i(k_x x+k_y y)}\), the R35 sign convention uses
\(Z_\epsilon(k)=Z(e^{\mathrm i\epsilon k_x},e^{\mathrm i\epsilon k_y})\)
and leading multiplier \(e^{\mathrm i j\epsilon A(k)}\). The signed
spatial powers written with plus signs in H211 correspond to their
negatives in this convention. The characteristic matrix, its
polarization and the temporal phase are transported together.
At \(t_0\) sample the real part of the complete embedded wave sum on
the component lattice; the phase at \(t_0\) is included in each
coefficient. Unwrapped plane waves are only an intermediate way to
specify the ensuing finite data.

For the resulting signed block coefficient \(U_{j,h}\),
\[
 \|U_{j,(h_x,0)}-\iota_C C(t,x)\|
 \le E^{\rm an}_N+
 \epsilon A_N\,[89T\kappa_N^2+\tfrac32\kappa_N]
 =: E^{\rm block}_{N,\epsilon}.
 \tag{H218.3}
\]
Indeed R35.12 bounds the multiplier error of each mode by
\(89j\epsilon^2K^2\le89T\epsilon\kappa_N^2\).
The temporal phase shifts by at most \(\epsilon|\omega|\) and the
spatial phase by \(\epsilon |k_x|/2\) between the measured point
and its event/address label. The real-phase inequality
\(|e^{\mathrm i r}-e^{\mathrm i s}|\le|r-s|\) and (H218.2)
give the rounding terms. This comparison first uses the global
finite-wave approximation at the rounded point and then its phase
change to the requested point. The rounded point itself need not be
inside the chosen compact patch. The bound concerns the measured
slice. It makes no approximation claim for a target bulk geometry
at nonzero native \(y\).

## 3. Finite native preparation and a joint limit

Put \(J=\lfloor T/\epsilon\rfloor\), \(L=\lceil X/\epsilon\rceil\).
Keep the sampled initial field only on the rectangle
\[
 |h_x|\le L+J,\qquad |h_y|\le J,\qquad
 S=(2(L+J)+1)(2J+1)
 \tag{H218.4}
\]
of component addresses, and set it to zero elsewhere. R35.2 proves
that a block uses only offsets in \(\{-1,0,1\}^2\). By induction each
requested output through \(j\le J\) depends only on this finite
initial rectangle. Truncation therefore leaves (H218.3) exactly
unchanged on the patch. It need not approximate the infinite field
globally, and no periodicity or rational commensurability of the
transverse wave numbers is required.

If desired, round each of the sixteen real role entries at each
retained address to the nearest multiple of a positive rational
mesh \(\delta\) in the R35 matching basis. The per-site error is at
most \(2\delta\), so the global matching norm error of the initial
perturbation is at most \(2\delta\sqrt S\). The signed block is
pairing preserving; the error at every later individual readout is
therefore at most this amount. For exact role values set \(\delta=0\).

In particular choose
\[
 0<\epsilon_N\le\min\!\left\{\frac1{2\kappa_N},
 \frac{\theta^{N+1}}{(1+A_N)(1+89T\kappa_N^2+3\kappa_N/2)}\right\},
 \qquad
 0\le 2\delta_N\sqrt{S_N}\le\theta^{N+1},
 \tag{H218.5}
\]
where \(S_N\) uses \(\epsilon_N\) in (H218.4). This gives uniform
coefficient error \(E_N\le E^{\rm an}_N+2\theta^{N+1}\).
A positive rational mesh satisfying the second condition always
exists. The budgets allow large amplitudes, supports and block
counts as \(N\) grows. They establish an approximation sequence
with target-dependent data, without an efficient resource estimate,
a single finite preparation at all accuracies, or an exact
finite-band H199 field. R35's address and event signs are included
in the native envelope: the original record uses
\(U_j=(-1)^j\chi\Psi_j\) with the documented parity regrouping.
They cannot be dropped when comparing signed cut amplitudes.

## 4. What converges in the readout

Let \(H=\sup_{\rm patch}\|C\|_F\) and let \(E\) be the right-hand side
of (H218.3) plus the chosen rounding allowance. Project and decode the
full signed native coefficient using the fixed R36 observer and the
original marked role plane of H195. Both maps are contractions.
The finite block may mix additional role components. Their norm is
bounded by \(E\), since the comparison coefficient lies entirely in
the two-plane. For both the full cut Gram and the projected cut Gram
the operator-norm difference from \(G=C^{\mathsf T}C\) is at most
\((2H+E)E\). This follows by factoring the difference of the two
Gram matrices.

The algebraic native readings \(n=\|U\|^2,\ j_i=\langle U,A_iU\rangle\)
satisfy
\[
 |n_{\rm block}-n(C)|\le(2H+E)E,\qquad
 |j_{i,\rm block}-j_i(C)|\le(2H+E)E/\sqrt2 .
 \tag{H218.6}
\]
These use the fixed native \(\|A_i\|=1/\sqrt2\), including for roles
outside the observed plane. The quadratic mismatch consequently
converges to \(2\det G\) on this slice. R36 proves its differential
continuity law for the leading flow. Evaluating the same algebraic
readouts on each finite block does not prove a finite-lattice local
continuity law or identify this current with physical energy.

A calibrated derivative readout needs its own scale. For example,
at the H199 corner where \(G=I\), estimate \(G_u,G_v\) by forward
differences of the sampled projected Gram at the corner and at the two
null-label offsets \(h>0\). Use (H218.3) independently at each
requested point, including its address/time rounding. If the region
contains these offsets and \(M_2\) bounds the two pure second Gram
derivatives along the short axes in operator norm, each derivative
error is at most
\[
 d_h=2(2H+E)E/h+M_2 h/2 .
\]
With exact corner normalization the marked commutator estimate
\(-[\widehat G_u,\widehat G_v]/4\) then differs from \(abJ_{21+}/2\)
by at most \((d_h/2)(\|G_u\|+\|G_v\|+d_h)\), where
\(J_{21+}=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
The submultiplicative norm bound follows by expanding the commutator.
For (H218.5), \(h_N=\theta^{(N+1)/2}\) makes this error vanish once
the offsets lie in the patch. This reconstructs a marked quantity
already fixed by the supplied data and the H195/H199 physical
adapter. It does not provide an independent spin prediction,
physical detector, source-selected interaction or quantum constraints.

[Source map and exact controls](SOURCE_MAP.md)
