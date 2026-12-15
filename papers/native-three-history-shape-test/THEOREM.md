# QG-H256 — Three histories distinguish a transported response from a fixed filter

12 December 2026

Can a fixed last operation act directly on the **visible two-channel
cut** and reproduce the next reading? For the marked H199 data we
derive the complete response to an infinitesimal second input along
the first axis. Three nearby histories suffice to reject every fixed
linear update of Gram entries followed by arbitrary scalar
normalization. This includes H253's normalized real filters with
fixed settings. We then quantify how a precomputed list of additional
readings would have to grow across different source strengths.

## 1. Hold the next question fixed

Use H206's two incoming area coordinates $x,y$ for H199. They are
dimensionless, vanish at the crossing and satisfy $\rho=1+x+y$.
Write $t=1+x>0$ and use the marked cuts and normalized potential

$$
 \begin{aligned}
 C(x,0)&=\operatorname{diag}(t,1),&
 \beta_x(x,0)&=p\,t\,e_1,\\
 C(0,y)&=\begin{pmatrix}1&y\\0&1+y\end{pmatrix},&
 \beta_y(0,y)&=q(1+y)e_2 .
 \end{aligned}
$$

Here $p,q$ are real constants. Every history uses the same $y$ axis.
The output ratios, defined locally, are

$$
 U=\frac{G_{11}}{G_{22}},\qquad V=\frac{G_{12}}{G_{22}},\qquad
 z=t^2,\qquad (U,V)(z,0)=(z,0).
$$

In this chapter $z$ is a positive scalar coordinate. H254's complex
shape slope will be referred to by direction. Write
$F(z)=\partial_y V(z,0)$.

**H256-T1.** The exact infinitesimal response over the local axis is

$$
 \boxed{F(z)=z^{1/4}
   \left[\cos\!\left(\frac{p}{\sqrt2}(\sqrt z-1)\right)
    -\sqrt2 q\sin\!\left(\frac{p}{\sqrt2}(\sqrt z-1)\right)\right].}   \tag{1}
$$

**Proof.** H255's transport has incoming expansion $1/t$, real
shape slope $1/t$, real channel $w=\sqrt2 p$ and a real translation.
At the origin the imaginary parts of its two entries are
$(1,\sqrt2 q)$ because $(G_y)_{12}=1$ and $\psi=\sqrt2\beta$.
They therefore rotate by $px/\sqrt2$ in their real two-plane.
On the first axis $G_{12}=0$, $G_{22}=1$ and the off-diagonal
derivative is $\sqrt t$ times the first imaginary entry. This gives (1).

An independent route uses the H199 equations. For
$B=(G_y)_{12}(x,0)$ and $k=(\beta_y)_2(x,0)$ the closed subsystem is

$$
 B'=\frac{B}{2t}-pt k,\qquad k'=\frac{p B-k}{2t},
 \qquad (B,k)(0)=(1,q)
$$

with primes here denoting $x$ derivatives. In
$(B/\sqrt t,\sqrt{2t}\,k)$ it is the same rotation. $\square$

After changing variable from $x$ to $z$, two differentiations give

$$
 F''(z)+\left(\frac{3}{16z^2}+\frac{p^2}{8z}\right)F(z)=0,
 \qquad F(1)=1,\quad F'(1)=\frac14-\frac{pq}{2}.                \tag{2}
$$

In particular $F''(1)=-(3+2p^2)/16\le-3/16$. The sign is independent
of the second polarization and persists even at $p=q=0$.
The first term in the parentheses survives without a matter field.
Where $F$ is nonzero, the strength can be checked at different
positions by the constant combination $-8z F''/F-3/(2z)=p^2$.
At the crossing, (2) agrees with the H206 mixed derivatives in $x$
since $B''(0)-B'(0)=4F''(1)$. This recovers $p^2$ and $pq$.
For $p=0$ these readings carry no information about $q$.

## 2. A finite comparison using only ratios

A possible rule for forming the next relation is to store just the
ray of $G(x,0)$ and apply a common matrix $L_y$ to its three real
symmetric entries. The matrix may depend on both field calibrations
and on the second input. It must be the same at all tested $x$.
Allow any overall scalar normalization, including restoration of the
correct output area, wherever the displayed ratios are defined.
Compositions of fixed congruences, scalar normalizations and linear
depolarization on normalized states are in this class. For example
H253's $m\mapsto r m$ comes from
$G\mapsto rG+(1-r)\operatorname{tr}(G)I/2$ on rays.

**H256-T2.** No such rule, even allowing singular linear maps with
well-defined outputs, agrees with the H199 ratios in a neighborhood
of the crossing for any real $p,q$.

Take $z_j=1+j h$, $j=0,1,2$, $h>0$, and let
$U_j=U(z_j,y)$, $V_j=V(z_j,y)$. Define

$$
 D(h,y)=(U_1-U_0)(V_2-V_0)-(U_2-U_0)(V_1-V_0).
$$

Every stated filter gives $D=0$. The three inputs $(1,z_j,0)$
in homogeneous coordinates lie in one two-dimensional subspace.
Its image has dimension at most two. Dividing the three outputs by
their respective first coordinates preserves the vanishing determinant.

For (1) the prediction is

$$
 \boxed{\lim_{h,y\to0,\ h>0,\ y\ne0}\frac{D(h,y)}{h^3 y}
            =-\frac{3+2p^2}{16}.}                               \tag{3}
$$

Indeed set $P=(U,V)$. The determinant equals the wedge product of the
first forward difference and the second forward difference of $P$.
Dividing these differences by $h,h^2$ respectively gives integrals
of $P_z$ and $P_{zz}$ over unit intervals with shifted arguments.
Their wedge extends smoothly to $h=0$ and is zero at $y=0$ for every
$h$. Dividing by $y$ is therefore regular by the fundamental theorem
of calculus. At $(h,y)=(0,0)$ its value is
$(1,0)\wedge(0,F''(1))$ with the first component of the second
vector immaterial. This proves (3) jointly in both spacings. $\square$

Thus for any fixed calibration, three sufficiently close histories at
the same sufficiently small positive second input have a strictly
negative determinant. No numerical differentiation is needed to test
collinearity. A change of common transverse marking acts by a linear
map on symmetric entries, so collinearity is independent of that
marking. The coefficient and sign in (3) use the stated chart.

**Resolution.** If each measured ratio has error at most $\epsilon$,
put $\hat a=(\hat U_1-\hat U_0,\hat V_1-\hat V_0)$ and define $\hat b$
with index 2 in place of 1. Expanding about the measured vectors gives

$$
 |\hat D-D|\le 2\epsilon(\|\hat a\|_1+\|\hat b\|_1)+8\epsilon^2 .
$$

A measured negative value whose magnitude exceeds this budget rejects
collinearity under that error model. Equal second inputs and calibrated
histories are assumed. The size of the limiting coefficient alone
does not guarantee a detectable signal as $h^3|y|$ tends to zero.

## 3. How large would a fixed list of extra readings need to be?

Could the missing response be hidden in a finite list of nonlinear
features of the first visible cut? Give the filter any fixed real
functions $\phi_1(z),\ldots,\phi_d(z)$ independent of the strength
parameters. Count a constant feature if used. For each calibration
allow arbitrary differentiable-in-$y$ linear combinations of these
features for the three homogeneous output coordinates, with common
nonvanishing denominator at $y=0$. Only the incident ratios and
the first $y$ derivative of $V$ have to match.

**H256-T3.** Choose $N$ nonzero values $p_j$ linearly independent
over the rationals, with the same real $q$. Matching just those
requirements on a common open interval forces $d\ge N+2$.
The bound is attainable for those particular response functions.
No fixed finite list works on an open interval of strengths.

**Proof.** For each calibration $V(z,0)=0$ identically, so its
derivative at zero is a linear combination of the features divided
by another linear combination. The same is true for $z=U(z,0)$.
Hence $z,F_1,\ldots,F_N$ would all be ratios of linear forms in
the same $d$ functions.

These $N+1$ outputs are algebraically independent over the constants.
To check this, write a possible relation as
$\sum_\nu P_\nu(z)\prod_j F_j(z)^{\nu_j}=0$ with polynomial
coefficients. Substitute $z=r^4$. The trigonometric factors are
linear combinations of $\exp(\pm i p_j(r^2-1)/\sqrt2)$ with both
coefficients nonzero. For a nonzero term of maximal total degree
$|\nu|$, taking all positive signs gives the frequency
$\sum_j\nu_j p_j/\sqrt2$. Rational independence forces any other
occurrence to have the same vector of signed counts. Maximality
then forces all its counts and signs to agree. The coefficient at
that frequency is a nonzero constant times $r^{|\nu|}P_\nu(r^4)$.

Distinct real frequencies in $\sum_\lambda Q_\lambda(r)
\exp(i\lambda r^2)$ with polynomial coefficients cannot cancel on an
interval. The identity extends to the complex plane. On
$r=e^{-i\pi/4}R$ divide by the largest exponential and send $R$ to
positive infinity. Its polynomial coefficient must vanish. Iteration
gives the claim, contradicting the displayed nonzero coefficient.

Now take all monomials of total degree at most $m$ in the $N+1$
outputs. Multiplying by the product of their $N+1$ denominators,
each raised to $m$, gives independent homogeneous polynomials of
degree $(N+1)m$ in the $d$ features, evaluated on the interval. Thus

$$
 \binom{m+N+1}{N+1}\ \le\
 \binom{(N+1)m+d-1}{d-1}.
$$

Comparing growth in $m$ proves the bound. For a fixed finite list of
calibrations one can store $1,z,F_1,\ldots,F_N$ and output
$(1,z,y F_j)$ to match exactly these limited requirements. The
corresponding rays are positive near the crossing. This sharpness
example stores the chosen responses in advance. It gives no prediction
at another strength. Every open interval contains arbitrarily large
finite rationally independent subsets by avoiding the countable
rational span of the preceding choices. $\square$

## 4. What the obstruction leaves open

The restriction concerns a fixed list obtained from the visible
axis alone, followed by linear mixing and scalar normalization.
A reader supplied with the evolving source can instead update the
two entries in section 1 by a rotation. It uses the actual integrated
strength. A receiver that computes nonlinear functions of both the
cut and the requested strength is also outside T3. The distinction
matters when specifying which relation reaches the next cut.

The water experiment in H253 concerns a different use of a filter.
This test addresses its transfer to a particular gravitational
response under a declared Gram identification. The measured metric
and the matter calibration in that model remain conditional.

[Sources and exact checks](SOURCE_MAP.md) · [Transport law](../native-transported-relation-spin/THEOREM.md)
