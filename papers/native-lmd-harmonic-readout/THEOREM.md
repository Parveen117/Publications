# QG-H1 — A bounded harmonic reading on the LMD common parent

7 December 2026. Written analytic continuation on the selected LMD representation.
The frozen packets, source, detector and exact arithmetic engines are unchanged.
There is no new numerical run, certificate, hardware observation or CI result.

## 1. Typed inputs and the distinction between source and outcome

Use the LMD Hilbert space \(H_h=L^2(\mu_h)\), its physical multiplication
source \(M_h(s,dz)\), and the countable normalized common-parent POVM
\(E(A)=W^*1_A(u,v)W\), all exactly as in
[LMD common parent](../native-lmd-common-parent/THEOREM.md), §§1–3.
Throughout \(0<h<1/2\). The outcome's Wick-calibrated positive measure is
\(\widehat M_h(u,dz)\). The physical source \(M_h\) and the outcome measure
\(\widehat M_h\) are different random objects on different typed spaces.
The configuration marginal has a concrete coupling \(u=s+\xi\), where
\(s\sim\mu_h\) and \(\xi\sim\mu_h\) are independent in the vacuum.

The parent is a *selected quantum representation/measurement adapter* of the
native cut programme. Its \(\lambda\)-carrier, complementary channels,
history, pairing and zero-specialization are not reconstructed here.
The admitted input is the whole parent POVM, including its phase/conjugate
label \(v\), though the present bounded output reads its configuration
marginal. The maps are

\[
 (u,v)\longmapsto\widehat M_h(u,\cdot)
 \longmapsto(\widehat J,\widehat L)
 \longmapsto Z=\widehat L/\widehat J,\qquad
 \widehat J=\int\widehat M_h,\quad
 \widehat L=\int e^{2\pi iz}\widehat M_h(dz).                 \tag{H1.1}
\]

The first arrow is the existing detector; the subsequent arrows are
postprocessing, not new dynamics. \(Z\) is a dimensionless density-shape
reading in the selected material circle coordinate. It is neither the
coframe \(e_\ell\), a spacetime curvature nor an internal Yang–Mills
connection. Distinguish the physical source symbols
\(J=\int M_h,\ L=\int e^{2\pi iz}M_h(dz)\) from their hatted outcomes.

## 2. Bounded reading and exact resolution limit

**H1-T1 (one-parent harmonic and finite source windows).** Every normal state
has, almost surely, \(0<\widehat J<\infty\) and \(|Z|<1\).
For any fixed \(0<e<1\), the four positive windows
\(w_{\pm e,0}=1\pm e\cos(2\pi z)\) and
\(w_{\pm e,\pi/2}=1\pm e\sin(2\pi z)\), evaluated on *one and the same*
outcome measure, reconstruct \(\widehat J\) and \(\widehat L\):

\[
 R_{e,\beta}=\widehat M_h(w_{e,\beta})
     =\widehat J+e\operatorname{Re}(e^{-i\beta}\widehat L),
 \quad
 \widehat J=\tfrac12(R_{e,0}+R_{-e,0}),                     \tag{H1.2}
\]
\[
 \widehat L=
 \frac{R_{e,0}-R_{-e,0}
        +i(R_{e,\pi/2}-R_{-e,\pi/2})}{2e}.                 \tag{H1.3}
\]

These are four classical postprocessings of one POVM outcome; they are not
four independent state preparations or simultaneous sharp readings of a
conjugate pair.

Let \(j_\ell=k_\ell*\widehat M_h\) be the inherited heat-smoothed density,
whose \(n\)-th multiplier is \(e^{-\ell^2n^2}\). Define
\(J_\ell=\int j_\ell dz,\ L_\ell=\int e^{2\pi iz}j_\ell dz\).
For every \(\ell>0\),

\[
 J_\ell=\widehat J,\qquad
 L_\ell=e^{-\ell^2}\widehat L,\qquad
 Z_\ell:=L_\ell/J_\ell=e^{-\ell^2}Z.                       \tag{H1.4}
\]

Hence \(e^{\ell^2}Z_\ell=Z\) exactly, and
\(|Z_\ell-Z|\le1-e^{-\ell^2}\). For a bounded real Borel \(F\) on the
closed disk, \(W^*F(Z)W\) is a bounded self-adjoint observable;
when \(0\le F\le1\) it is a POVM effect.
The complex \(Z\) is recorded by its two bounded real parts. In particular,

\[
 \|W^*Z_\ell W-W^*ZW\|\le1-e^{-\ell^2}.                   \tag{H1.5}
\]

Finite-label harmonic ratios converge almost surely to \(Z\), because the
inherited Wick measures converge weakly with their total masses; their
bounded continuous-test integrals converge strongly by dominated convergence.
The same is true under every normal-state outcome law, which is absolutely
continuous with respect to the reference law. No inverse power of
\(\widehat J\) is integrated by itself.

*Proof.* The existing measure is finite, positive, nonatomic and of full
support. Thus \(\widehat J>0\); strict triangle inequality for the first
Fourier coefficient gives \(|\widehat L|<\widehat J\). Circle Fourier
orthogonality proves (H1.2)–(H1.3). Convolution multiplies the first Fourier
coefficient by \(e^{-\ell^2}\) and leaves total mass fixed, proving (H1.4).
Compression by the isometry \(W\) cannot increase operator norm. Weak
measure convergence and \(\widehat J>0\) give almost-sure ratio convergence;
boundedness gives strong convergence after multiplication and compression.
No acceptance threshold \(\delta\) is used. This establishes removal of
\(\ell\) for *this bounded shape reading* only: the nonlinear coframe and
mean length retain the separate domain/calibration boundaries of the
parent packet. \(\square\)

## 3. Exact vacuum law and the noise retained in the record

Write the already imported [Chhaibi–Najnudel measure-valued law](../native-lmd-nonuniform-pulse-solver/EXACT_JOINT_LAW.md) as a joint law for
a circular Wick measure with covariance parameter \(r\), \(0<r<1\).
Set \(\alpha=r/2\). With independent
\(q\sim N(0,r)\), \(G\sim\mathrm{Gamma}(2,1)\),
\(V\sim\mathrm{Uniform}(0,1)\) and
\(\Phi\sim\mathrm{Uniform}(0,2\pi)\), that prior packet proves

\[
 J_r\overset{\rm law}=
 \frac{e^{q-r/2}(GV)^{-\alpha}}{\Gamma(1-\alpha)},
 \qquad
 L_r\overset{\rm joint\ law}=
 J_r\sqrt{1-V^\alpha}\,e^{i\Phi}.                        \tag{H1.6}
\]

The *source* has \(r=h\). The common-parent **vacuum outcome** has
\(r=2h\), since its calibration doubles the configuration covariance.
Thus the measured \(Z\) has

\[
 Z\overset{\rm law}=\sqrt{1-V^h}\,e^{i\Phi},\quad
 |Z|^2\sim\mathrm{Beta}(1,1/h),\quad
 \mathbb E|Z|^2=\frac{h}{1+h}.                            \tag{H1.7}
\]

For the physical source the analogous normalized harmonic has
\(|L/J|^2\sim\mathrm{Beta}(1,2/h)\). These statements describe two
*different marginal laws*; they do not couple their independent
representations by identifying \(V\) or \(G\) samplewise.

Put
\(I(r)=e^r\Gamma(1-r)/\Gamma(1-r/2)^2\).
For the positive profile \(w_{e,\beta}=1+e\cos(2\pi z-\beta)\),
\(J_{e,\beta}=M_h(w_{e,\beta})\) and
\(\widehat J_{e,\beta}=\widehat M_h(w_{e,\beta})\) have mean one, but
their joint vacuum second moments differ:

\[
 \mathbb E[J_{e,\beta}J_{f,\delta}]
   =I(h)\left[1+\frac{efh}{2(2-h)}
                      \cos(\beta-\delta)\right],        \tag{H1.8}
\]
\[
 \mathbb E[\widehat J_{e,\beta}\widehat J_{f,\delta}]
   =I(2h)\left[1+\frac{efh}{2(1-h)}
                      \cos(\beta-\delta)\right].        \tag{H1.9}
\]

**H1-T2 (strict diagonal noise excess).** For \(e=f\) and
\(\beta=\delta\), the second minus the first is

\[
 D_h(e)=I(2h)-I(h)+
 \frac{e^2h}{2}
 \left[\frac{I(2h)}{1-h}
                  -\frac{I(h)}{2-h}\right]>0.           \tag{H1.10}
\]

*Proof.* Apply (H1.6) first at \(r=h\) and then at \(r=2h\).
The uniform angle has zero first moment and second cosine moment \(1/2\).
Integrating \(G^{-2\alpha}\), \(V^{-2\alpha}\) and
\(V^{-2\alpha}(1-V^\alpha)\) yields
\(\mathbb E J_r^2=I(r)\) and
\(\mathbb E|L_r|^2=I(r)\alpha/(1-\alpha)\), giving (H1.7)–(H1.9).
For \(0<r<1\), the Wick two-point kernel
\(e^{rK(z-y)}\), \(K(x)=1-\log(2|\sin\pi x|)>0\) off the diagonal,
shows \(I(2h)>I(h)\); also \(1-h<2-h\).
Both terms in (H1.10) are positive. \(\square\)

**Dependence control.** Drawing a source mass independently of the
normalized harmonic would replace the source mass-squared-weighted ratio
\(h/(2-h)\) by its unweighted \(h/(2+h)\); the same error for the noisy
outcome replaces \(h/(1-h)\) by \(h/(1+h)\). Formula (H1.6) keeps their
common \(V\). A single measured first moment cannot fix this difference.

## 4. Source calibration, an exact pulse refusal, and zero reading

For nonnegative bounded \(w\), the inherited conditional Gaussian
coupling proves
\(\mathbb E_\xi[\widehat M_h(s+\xi,w)\mid s]=M_h(s,w)\)
as equality of positive forms. For the vacuum and the profiles above,
the law of total variance now makes (H1.10) an operational calibration
identity:

\[
 \mathbb E_s\operatorname{Var}_\xi
   [\widehat J_{e,\beta}\mid s]=D_h(e).                  \tag{H1.11}
\]

The configuration marginal after the actual source pulse
\(U_{t,e,\beta}=\exp[-itJ_{e,\beta}/h]\) is unchanged, so the law of
\(Z\) is unchanged in **every** input state. The conjugate total label
\(v_0\) does change. In the vacuum the existing LMD source-domain
argument gives

\[
 \mathbb E_t v_0=t,\quad
 \operatorname{Var}_t(v_0)
   =h/2+t^2\{\mathbb E J_{e,\beta}^2-1\}.               \tag{H1.12}
\]

A tempting classical rule
\(v_0\mapsto v_0+t\widehat J_{e,\beta}\), with \(u\) held fixed,
instead predicts \(h/2+t^2\{\mathbb E\widehat J_{e,\beta}^2-1\}\).
For every \(t\ne0\) its variance is too large by **exactly**
\(t^2D_h(e)>0\). This extends the parent's uniform-source refusal
to the full positive first-harmonic profile family. It does not forbid
all stochastic representations or assign a gravitational energy scale.

For a smooth coherent centre \(s_*\), the inherited parent has
\(u=s_*+\) a centred field of covariance \(2hC\). The Wick outcome has
mean \(e^{s_*}dz\). For the bounded tests \(1,e^{2\pi iz}\), its variance
is \(O(h)\) as \(h\downarrow0\): use
\(|e^{2hK}-1|\le2hK e^{2h_0K}\), where \(h_0<1/2\)
makes the right side integrable. If
\(J_*=\int e^{s_*}dz>0\), then

\[
 Z\ \longrightarrow\
 Z_*=\frac{\int e^{2\pi iz}e^{s_*(z)}dz}{\int e^{s_*(z)}dz}
 \quad\text{in probability}.                           \tag{H1.13}
\]

Indeed the numerator and denominator converge in \(L^2\), and the
denominator's limiting value is positive. This is a zero-*quantum-noise*
specialization inside the selected LMD adapter. Compatibility with the
full native \(\lambda\)-carrier zero map
\(\pi_0\circ\mathrm{Construct}_\lambda=
\mathrm{Construct}_0\circ\pi_0\) has not been constructed; (H1.13)
must not be advertised as that missing proof.

Under a rigid change of circle origin \(z\mapsto z+\delta\),
\(L\mapsto e^{2\pi i\delta}L\), while a co-rotated profile has
\(\beta\mapsto\beta+2\pi\delta\). The paired reading
\(e^{-i\beta}Z\) is therefore invariant. This is a typed
coordinate/observer comparison, not full material-diffeomorphism
covariance of the selected POVM: its Gaussian calibration and heat
smoothing have the explicit obstruction in the parent §8.

## 5. Yang–Mills comparison and the next exact obligation

The [YM93 Wilson continuation](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md)
controls the *actual* lattice vacuum and its hidden-block memory on
\(0\le\theta\le1/100\); its weak-coupling continuum vacuum and 4D field
remain open. The
[compact-gauge/gravity bridge](https://github.com/Parveen117/extra-ideas/blob/38fd035013cd3e6a9e8ce82283a5f6b5c12235ee/02-relational-response/NATIVE_GAUGE_GRAVITY_BRIDGE.md)
derives a conditional classical gauge source but does not identify an
LMD quantum source with that SU(2) sector. The present result uses neither
YM93's gap nor its Wilson vacuum. It applies the same discipline:
the detector's first-moment calibration cannot be substituted for its
full state/source dynamics.

The concrete next joint gate is a bounded same-parent correlation of
\(Z\) with a conjugate-label Weyl reading after a nonuniform source pulse.
It must be derived from the inherited compressed generator and a specified
normal state, with source form and measurement noise both retained. An
interaction that couples the LMD coframe to the actual compact-gauge stress
tensor would require a separate positive physical dynamics, domain,
constraint and calibration proof. No physical 3+1 quantum gravity,
spacetime curvature, Yang–Mills mass-gap closure or experiment follows
from H1-T1/H1-T2.

## Source and verification status

- LMD parent, its positive first-moment identity, heat resolution and
  pulse generator: [theorem](../native-lmd-common-parent/THEOREM.md)
  at Publications commit c5b69452d554cbaa25db0895a0479b438b24d903,
  file blob 5ddff0585b20d65ededa07a5acca0f7fcc8c79cd.
- Exact source mass/first-harmonic law and its normalization:
  [post-run derivation](../native-lmd-nonuniform-pulse-solver/EXACT_JOINT_LAW.md)
  at the same commit, file blob 0728aa8d80cef49805a176997247f931b118d4e7.
  Its external measure-valued input is credited to Chhaibi–Najnudel,
  [arXiv:1904.00578v3](https://arxiv.org/abs/1904.00578v3), Theorem 2.1.
- Pulse marginal and source variance:
  [nonuniform theorem](../native-lmd-nonuniform-pulse-solver/THEOREM.md)
  at the same commit, file blob 24be0782235f0267805cf339587c3a065ed3f1f1.
- YM93 lattice result, model and continuum caveat:
  [YM93](../yang-mills-certified-benchmark/YM93_BOCHNER_CONTINUATION.md)
  at the same commit, file blob 558cff7045f0b39dbfb43f5d60526fb8bc5a30a0.
- The proofs of H1-T1/H1-T2 and the pulse refusal above are new written
  deductions from those inputs. They have been algebraically reviewed here;
  they are not independently peer reviewed, formally checked, numerically
  executed, or claims about a fabricated device.
