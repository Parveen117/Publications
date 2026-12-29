# EFE-5 · Return tests in four solution families

[Overview](README.md) · [Spin contraction](TRANSLATION.md) · [Symbolic calculations](geometry.py) · [Kerr and Kerr–Newman](KERR.md)

All four families have an independent target. The tests do not define a stress from an arbitrary metric and then report agreement. In the FLRW case the answer consists of the two differential equations a proposed perfect fluid and scale factor must satisfy. Use geometrized coordinates and $(-+++)$. These are local tests of the map, not classifications of all solutions.

## 1. Static spherical vacuum

In areal radius with static gauge $ds^2=-Fdt^2+dr^2/F+r^2d\Omega^2$, $F>0$, the diagonal mixed Einstein tensor has time and radial entries $(rF'+F-1)/r^2$ and two equal angular entries $F''/2+F'/r$. This follows by differentiating the diagonal metric. At $\Lambda=0$ the first equation integrates to $r(F-1)=-2M$. The angular equation follows by differentiating the first on the patch. Conversely $F=1-2M/r$ kills all entries. From a calibrated areal radius and inverse radial metric recover $M=r(1-g^{rr})/2$ and check that it is constant. The [rotating replay](kerr.py) checks the zero-spin zero-charge limit independently. No assumption of spherical symmetry outside this family is needed.

## 2. Rotating and charged

[Kerr derivation](KERR.md) computes all six independent curvature endomorphisms from the coframe and from the coordinate metric in the field of rational functions of $r,x,M,a,Q$. The two routes agree before contraction. At $Q=0$ a vacuum with nonzero equatorial curvature survives. A nonzero $Q$ changes the stress while leaving the scalar trace zero. Reversing the sign of the charge changes the Maxwell field while preserving the metric. Recovering the metric is a different target from recovering the matter history.

## 3. Homogeneous and isotropic

Take $a(t)>0$ and constant $k$. Use stereographic spatial coordinates $x,y,z$ with $D=1+k(x^2+y^2+z^2)/4>0$. Set $e=\mathrm{diag}(1,a/D,a/D,a/D)$ and $H=\dot a/a$ in proper time. The coordinate metric is $g=e^\top\eta e$ and its associated EMK coframe is $E_i=e^a{}_i\gamma_a$. Direct contraction gives $\mathrm{Ric}_{00}=-3\ddot a/a$, $\mathrm{Ric}_{ij}=(\ddot a/a+2H^2+2k/a^2)g_{ij}$ for spatial entries. With independently specified $T^\mu{}_\nu=\mathrm{diag}(-\rho,P,P,P)$ the field balance is equivalent to

$$
3(H^2+k/a^2)=\kappa\rho+\Lambda,\qquad
2\ddot a/a+H^2+k/a^2=\Lambda-\kappa P .
$$

The sum after solving for $\rho+P$ gives $\kappa(\rho+P)=2(k/a^2-\dot H)$. Differentiation of the first equation now gives $\dot\rho+3H(\rho+P)=0$ without dividing by $H$. The reverse implication from that scalar continuity law alone fails. With $a=k=1$, $\Lambda=3$ and $\rho=P=0$, the constraint and continuity both hold while the spatial equation requires $\kappa P=2$.

Conversely the two equations and this ansatz give every component of the field balance, including the vanishing off-diagonals. With the spatial chart normalized as above, $a=\sqrt{g_{xx}(t,0)}$, $H=\partial_t\log g_{xx}/2$, $k=-\partial_x^2g_{xx}(t,0)/g_{xx}(t,0)$. These are chart reconstructions. The available matter equation of state, initial data, clock and spatial calibration matter. This branch uses the torsion-free equations and is distinct from a torsionful matter model.

## 4. Exact plane wave and an adverse control

For real smooth profiles $P,X,D$ of the null coordinate $u$ choose

$$
ds^2=-2du\,dv+dx^2+dy^2+H du^2,\qquad
H=P(x^2-y^2)+2Xxy+D(x^2+y^2).
$$

Here $P$ is a wave amplitude. Use $e^0=(du+dv-Hdu/2)/\sqrt2$ and $e^1=(-du+dv-Hdu/2)/\sqrt2$ together with $dx,dy$. Differentiation gives $\Gamma^v_{uu}=-H_u/2$, $\Gamma^v_{ui}=\Gamma^i_{uu}=-H_i/2$ for transverse $i$. The nonzero curvature is determined by

$$
R_{uiuj}=-\frac12 H_{ij}
=-\begin{pmatrix}P+D&X\\X&D-P\end{pmatrix}_{ij}.
$$

Thus $\mathrm{Ric}_{uu}=G_{uu}=-2D$, and $R=0$ for every $D$. Vacuum at zero cosmological term requires and suffices that $D=0$. For the oriented tidal matrix $M_{ij}=R_{uiuj}$ recover $P=(M_{yy}-M_{xx})/2$, $X=-M_{xy}$, $D=-\mathrm{tr}M/2$. Both vacuum modes can survive a vanishing contracted tensor. This is a nonlinear exact metric family with arbitrary profiles, without a weak-field approximation. The projection to the field-equation residual alone would lose the polarization information.

## What was checked

[geometry.py](geometry.py) lifts the metric-compatible connection to the actual NP-1 matrices. It differentiates the lift, projects every curvature matrix back, compares with coordinate Christoffels and tests four divergences of the mixed Einstein tensor on each of the product, spherical, FLRW and wave templates. [kerr.py](kerr.py) uses a second, weighted-frame method, including all derivatives of the weights. [algebra.py](algebra.py) checks the Lorentz generator representation independently. Kerr's weighted-frame calculation does not explicitly multiply Clifford matrices at every step.

