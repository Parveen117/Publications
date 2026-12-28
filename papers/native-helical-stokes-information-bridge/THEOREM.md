# H242. From two native currents to the stress of a helical Maxwell mode

For one calibrated complex pair of R36 readings, the native density and two currents determine the complete symmetric matter matrix in H233's helical Einstein–Maxwell constraint. One complementary signed reading determines the remaining Maxwell angular momentum. These four numbers obey an exact classical evolution coupled to the geometry. A constrained counterexample already at second order in the area clock distinguishes this evolution from a free native Fourier mode matched to its initial current and current derivative.

## 1. The marked comparison

Use R36's original ordered channels in its matched observer basis, and H233's marked transverse Cartesian basis and orientation. Put
\[
 K=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 L=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 J=LK=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 A_x=(K+L)/2,\quad A_y=(K-L)/2.
\]
R36's pairing isometry permits both readings to take arbitrary values in the same eight-role plus image. Choose an oriented orthonormal real two-plane in that image and read channel \(i\) as \(q_i e_1+p_i e_2\), or \(z_i=q_i+ip_i\). A quarter-turn in the role plane acts as multiplication by \(i\). Thus \(iJ\) on the complex pair is a **real symmetric** composite of the two antisymmetric quarter-turns, one on roles and one on channel labels. The orientation of the role plane is an explicit part of the detector. Equivalently use one complex role in the complexified paired observer. Two arbitrary independent complex role components need not give a pure pair after summation.

For H233's transverse potential and electric displacement coefficients \(c,d\), positive electric coupling \(e\) and nonzero marked helical integer \(k\), choose
\[
 q=\sqrt{|k|}\,c/e,\qquad p=e\,d/\sqrt{|k|},\qquad z=q+ip .
 \tag{1}
\]
The choice of physical normalization and identification of these coordinates with the R36 role plane are additional inputs. The transformation preserves the canonical density one-form, \(p^Tdq=d^Tdc\). We use density brackets \(\{q_i,p_j\}=\delta_{ij}\). Equivalently the full circle symplectic form and integrated Hamiltonian each carry the factor \(2\pi\).

In Pauli order \((L,iJ,K)\) let
\[
 \begin{split}
 n&=z^\dagger z,\qquad X=z^\dagger Lz=2\Re(\bar z_1z_2),\\
 Y&=z^\dagger iJz=2\Im(\bar z_1z_2),\qquad
 Z=z^\dagger Kz=|z_1|^2-|z_2|^2 .
 \end{split}
\]
Writing \(m=(X,Y,Z)\), the R36 density and current are \(n\) and \(j_i=z^\dagger A_i z\). Hence
\[
 X=j_x-j_y,\qquad Z=j_x+j_y,\qquad
 Y^2=n^2-2(j_x^2+j_y^2)=2\mathfrak D_{R36}.
 \tag{2}
\]
Indeed \(zz^\dagger=(nI+XL+YiJ+ZK)/2\) is positive and has determinant zero. If several independent complex roles are summed, the same decomposition holds with \(D=\sum_az_a z_a^\dagger\), but \(n^2-|m|^2=4\det D\ge0\). For the two roles \((1,0)^T,(0,1)^T\), \(D=I\), \(Y=0\) and \(n=2\). Thus (2)'s equality identifying the deficit with a single missing quadrature uses the rank-one preparation.

## 2. Scalar, momentum, and shape force from the readings

Let \(g=\rho S\), \(\det S=1\), \(S=s_0I+s_1L+s_3K\). H233's symmetric matter matrix, densitized scalar matter term and longitudinal momentum density become
\[
 \begin{split}
 M&=e^2dd^T+k^2e^{-2}cc^T=|k|\Re(zz^\dagger)
       =\tfrac{|k|}{2}(nI+XL+ZK),\\
 C_m&=\tfrac12\operatorname{tr}(SM)
       =\tfrac{|k|}{2}(s_0n+s_1X+s_3Z),\\
 D_m&=k d^TJc=kY/2 .
 \end{split}                                                    \tag{3}
\]
The scalar matter density for ordinary lapse is \(C_m/\sqrt A\) at longitudinal metric \(A>0\). The two electric and magnetic contributions separately depend on the oscillator phase. Equation (3) supplies their sum and the shape dependence of the scalar. At fixed matter coefficients,
\[
 F_m:=\partial_g C_m={M\over2\rho}-{C_m\over2}g^{-1},
 \qquad M=2\rho F_m+\rho C_m g^{-1}.                            \tag{4}
\]
The matter contribution to \(\dot P\) at scalar lapse \(N\) is \(-NF_m/\sqrt A\). The identity follows by varying \(S=g/\rho\) with \(\delta\rho=(\rho/2)\operatorname{tr}(g^{-1}\delta g)\). It reconstructs the matrix from the scalar and its shape response. Conversely taking the traces of \(M\) against \(I,L,K\) and dividing by \(|k|\) returns \(n,X,Z\). One has \(\det M=k^2Y^2/4\). Conjugate preparations have identical \(n,j,M,C_m,F_m\) and opposite \(D_m\) when \(Y\ne0\). On a fully specified gravitational phase-space datum satisfying the residual constraint, its geometric angular momentum already fixes this sign.

The Poisson brackets, by \(\{z_i,\bar z_j\}=-2i\delta_{ij}\), are
\[
 \{m_a,m_b\}=4\epsilon_{abc}m_c,\qquad \{n,m_a\}=0 .
 \tag{5}
\]
At fixed \(n>0\) these observables have as their image the full sphere \(|m|=n\). Each positive rank-one matrix of trace \(n\) factors as \(zz^\dagger\); its factors differ by a common phase. This proves the fiber statement, gives the coadjoint sphere with bracket (5), and shows exactly what (3) and the signed momentum lose. At \(n=0\) the image is a point. The phase is a symmetry of these stress and angular data; quotienting it here does not identify all possible Maxwell detectors or replace the spatial rotation constraint.

## 3. Coupled evolution and reconstruction of the sign

Write \(\beta=|k|N/\sqrt A\) and let \(\xi\) be the longitudinal shift. H233's classical Maxwell equation is \(i\dot z=(\beta S+ik\xi J)z\). Pauli commutation gives
\[
 \dot n=0,\qquad \dot m=2h\times m,\qquad
 h=(\beta s_1,k\xi,\beta s_3).
 \tag{6}
\]
Together (3), (4), (6) and H233's geometric Hamilton equations form a closed system on the stress observables and geometry. The omitted scalar \(\beta s_0I\) generates only common phase motion. Every solution on the sphere lifts locally from any chosen initial phase by solving the displayed linear equation along its geometry. Uniqueness for the Bloch equation recovers the prescribed \(m\).

With geometry, lapse and shift specified, and \(\beta(s_1^2+s_3^2)\ne0\), the first time derivative of the two marked currents gives
\[
 Y={s_1(\dot Z+2k\xi X)-s_3(\dot X-2k\xi Z)
       \over2\beta(s_1^2+s_3^2)} .                                \tag{7}
\]
Indeed \(\dot X=2k\xi Z-2\beta s_3Y\) and \(\dot Z=2\beta s_1Y-2k\xi X\). At a vanishing lapse or an isotropic shape this first-derivative experiment cannot read the sign through the matter Hamiltonian. At the isotropic *constrained* point H233's angular constraint already requires \(Y=0\), since \([J,g]=0\). When (2) gives \(Y=0\) there is only one value with that magnitude. Independently of the Hamiltonian one marked analyzer suffices: the channel phase \(U=\exp(i\pi K/4)\) obeys \(U^\dagger L U=iJ\); reading \(j_x-j_y\) after this phase returns \(Y\). This specifies a complementary preparation/readout, with the phase orientation fixed, and does not infer an available physical pulse from a passive measurement.

### Relative polarization on the constrained area clock

For \(r>0\) use H234's shape polar coordinates
\[
 s_0=\cosh r,\qquad (s_1,s_3)=\sinh r(\sin\phi,\cos\phi).
\]
The principal-axis contractions
\[
 l_1=Z\cos\phi+X\sin\phi,\qquad l_2=X\cos\phi-Z\sin\phi
\]
and \(Y\) are invariant under simultaneous rotations of shape and matter. In (6) their equations are
\[
 \dot l_1=(\dot\phi-2k\xi)l_2,\quad
 \dot l_2=-(\dot\phi-2k\xi)l_1-2\beta\sinh r\,Y,\quad
 \dot Y=2\beta\sinh r\,l_2 .
\]
Set \(u=\log\rho\), \(\lambda=p_{\log A}\ne0\), and use a prime for \(d/du\). The physical Hamiltonian is \(-\lambda/2-B_{\rm cl}(u)/\lambda\), with
\[
 B_{\rm cl}=\tfrac12(p_r^2+p_\phi^2/\sinh^2r)
 +{e^u|k|\over4\kappa}(n\cosh r+l_1\sinh r)
 +{e^{2u} k^2\over2\kappa^2}\sinh^2r .
\]
The residual constraint gives \(2p_\phi+Y/2=0\); therefore the intrinsic orientation rate is \(Y/(4\lambda\sinh^2r)\), and \(\beta_u=-e^u|k|/(2\kappa\lambda)\). Substitution gives the explicit gauge-independent derivatives
\[
 \begin{split}
 l_1'&=Yl_2/(4\lambda\sinh^2r),\\
 l_2'&=Y\left[{e^u|k|\sinh r\over\kappa\lambda}
                        -{l_1\over4\lambda\sinh^2r}\right],\\
 Y'&=-{e^u|k|\sinh r\over\kappa\lambda}l_2 .
 \end{split}                                                    \tag{8}
\]
Thus at anisotropic shape the two *relative* current derivatives determine handedness unless both displayed coefficients of \(Y\) vanish, precisely \(l_2=0,\ l_1=4e^u|k|\sinh^3r/\kappa\). This cancellation can occur at nonzero \(Y\): choose \(n>|l_1|\) and take either allowed sign, then impose the two constraints. The exceptional locus differs from the calibration-dependent marked experiment (7), since the principal basis itself moves.

For example at \(\phi=0\), \(z=(1,1+i)^T\) and its conjugate have \((n,X,Z)=(3,2,-1)\) and \(Y=\pm2\). The geometric momenta \(p_\phi=\mp1/2\) balance the opposite matter momenta. At equal \(r>0,u,\lambda,p_r\) both give the same \(B_{\rm cl}\) and the same scalar-constraint solution \(p_u=\lambda/2+B_{\rm cl}/\lambda\). Their identical instantaneous stress and geometry configuration evolve to opposite invariant derivatives \(l_1'=\pm1/(\lambda\sinh^2r)\). The required geometric momenta distinguish the initial phase-space states.

There is also a purely geometric distinction. At the same clock, compare two constrained states with common \(r,u,\lambda,p_r,n,l_1,l_2\) and \(Y=+y,-y\), \(y>0\). They have equal \(r'=-p_r/\lambda\) and \(r''=-\partial_r B_{\rm cl}/\lambda^2\), since the latter depends on \(p_\phi^2\). Their first possibly unequal radial derivative is
\[
 r'''_+-r'''_-=-{3e^u|k|\, y l_2\cosh r\over
                              8\kappa\lambda^3\sinh^2r}.            \tag{9}
\]
In differentiating \(\partial_r B_{\rm cl}\), its conjugation-odd terms come from \(-p_\phi^2\cosh r/\sinh^3r\) and \(e^u|k|l_1\cosh r/(4\kappa)\). Insert \(p_\phi'=e^u|k|\sinh r\,l_2/(4\kappa\lambda)\) and (8). Their odd contributions are in the ratio two to one and have the same sign. The pair above gives a nonzero difference in (9); thus an intrinsic shape-radius measurement separates the two developments.

## 4. Test against a fixed free native momentum

In R36's positive-frequency convention a single free native Fourier amplitude evolves as \(\exp(it A(Q))z(0)\), where \(A(Q)=Q_xA_x+Q_yA_y\). This leading free mode can also be represented by two real phase quadratures in the chosen role plane. Fix the same marked frame, zero shift, and area-clock time for this comparison. Its effective Schrödinger axis is the constant planar vector
\[
 h_*=\bigl(-(Q_x-Q_y)/2,\ 0,\ -(Q_x+Q_y)/2\bigr).
\]
Equality of Stokes dynamics for all initial pairs along a prescribed geometry requires \(h(u)=h_*\) throughout. For one trajectory it is equivalent to \((h(u)-h_*)\times m(u)=0\) throughout, by uniqueness of the two linear precession equations with matching initial data. Either criterion ignores common phases.

An actual constrained H233 germ fails this single-trajectory test even when \(Q\) may be any real vector. At the initial clock choose \(r>0,\ \phi=0,\ z=\sqrt{n/2}(1,i)^T\), \(n>0\), and any \(\lambda\ne0,p_r\). Set \(p_\phi=-n/4\) and solve the scalar constraint for \(p_u\) as above. Here \(m=(0,n,0)\) and \(h=(0,0,\beta_u\sinh r)\). Planarity makes the first derivative fix \(h_*=h\) uniquely. But
\[
 h_1'=\beta_u\sinh r\,\phi',\qquad
 \phi'=n/(4\lambda\sinh^2r),\qquad
 m''_{\rm coupled}-m''_{\rm free}=2h'\times m .
\]
The last vector has nonzero \(Z\)-component \(2n\beta_u\sinh r\,\phi'\). The marked free currents therefore cannot both reproduce the second derivative. Even a smooth scalar reparametrization of a fixed native axis can only change its parallel speed and cannot supply this transverse component for this datum. The result concerns one fixed free leading mode in the shared marking. A shape-driven additional evolution or a more general native preparation would pose a different dynamical test.

The R36 invariant and current algebra provide an exact set of stress coordinates, a signed-polarization measurement, and a falsifiable test of free transport. The symplectic marking (1), choice of matter sector, coupling, clock and feedback equation (6) enter through H233 and its Einstein–Maxwell action. This classical correspondence leaves the microscopic derivation of that interaction and the spatially unrestricted quantum constraints open.
