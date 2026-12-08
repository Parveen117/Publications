# QG-H85 — Moving lambda observers and a finite prime-sampled gravity response

8 December 2026. The TVSP lambda/Jacobian tower, its moving-frame transport and the selected two-curvature-channel gravity model already exist, but they have different carriers. This packet gives an exact **typed observation bridge**: the level of a response tower can be the extra channel needed at a moving observation point, while that level is not the point itself. An explicit gravity-response calculation recovers a locally blind orientation from a higher response layer and from three finite prime-labelled observations, without making a limit primitive. No prime-selected gravitational law or TVSP-to-Einstein action map is inferred.

## 1. Source types and the moving-frame rule

The TVSP compass has \(T\) upward, \(V\) rightward, \(S\) downward and thermodynamic pressure \(P_{\rm th}\) leftward. Its reciprocal baseline is the source-dependent one-form \(\theta=T\,dS-P_{\rm th}\,dV\). The thermo-seed describes four response coordinates, including \(\lambda_p=-ST/C_P\) and \(\lambda_v=-ST/C_V\); the later NT/TLM carrier has six normalized source responses. The certified TVSP construction has a response section \(\boldsymbol\lambda\) of its **declared** response bundle \(E_{\rm TVSP}\), a connection and typed layers
\[
L^{\rm T}_1=\boldsymbol\lambda,\qquad
L^{\rm T}_{r+1}=\nabla L^{\rm T}_r,\qquad
L^{\rm T}_r\in E_{\rm TVSP}\otimes(T^*M)^{\otimes(r-1)}.     \tag{H85.1}
\]
Here the subscript \(r\) is derivative depth plus one. It is **not** a scalar power \(\boldsymbol\lambda^r\), a spacetime coordinate, the cosmological constant \(\Lambda_{\rm cosmo}\), or H68's tangent bookkeeping \(\epsilon\). The thermo-seed's four response labels and NT/TLM's six source-normalized responses also require a declared adapter before their components may be equated.

Along a selected path \(\gamma(s)\), pull every covariant slot back by its parallel transport \(U(s)\). TET-T3's product rule then reads
\[
\frac{d}{ds}\widetilde L^{\rm T}_r(s)
=\widetilde L^{\rm T}_{r+1}(s)
  [\,U(s)^{-1}\dot\gamma(s),\,\cdot\,],                 \tag{H85.2}
\]
with the newest derivative slot evaluated on the transported path velocity. Frame motion has been removed; variation of the **source response** remains. A co-transported carrier \(w(s)=U(s)w_0\) and observer \(O(s)=O_0U(s)^{-1}\) obey \(O(s)w(s)=O_0w_0\). Thus pure recharting cannot by itself create a new response reading or an information gain. An active source/cut change relative to a calibrated readout can.

For a target \(\Pi_s:V_s\to Z_s\) and a stacked order-\(r\) observer \(\mathcal A_{\le r}(s):V_s\to Y_{\le r,s}\), define the **target-blind image**
\[
\mathfrak B_r(s):=\Pi_s(\ker\mathcal A_{\le r}(s)),\qquad
b_r(s):=\dim\mathfrak B_r(s),\quad
r_*(s):=\min\{r:b_r(s)=0\},                            \tag{H85.3}
\]
when the minimum exists. NJC-T7 supplies this corrected target-relative form: a bare intersection with a purported target support is not equivalent. For every point, \(b_{r+1}\le b_r\). If domain, measurement and target are all carried by compatible **invertible** frame maps, their blind images are isomorphic, so \(b_r\) and \(r_*\) are unchanged. Genuine source variation, a changed action/readout catalogue or a rank-change cut may shift the minimum.

A flat two-component control makes the distinction exact. Put
\(\mathcal A_1(s)=\operatorname{diag}(1,s)\), \(\mathcal A_2(s)=\partial_s\mathcal A_1(s)=\operatorname{diag}(0,1)\), and \(\Pi(v_1,v_2)=v_2\). Then \(r_*(s)=1\) for \(s\ne0\) and \(r_*(0)=2\). This is a changing **source observer**, not a change of basis on one fixed observer.

## 2. H85-T1: a two-layer gravity response in the admitted nine-cell model

Take EGR-1's *selected*, dimensionless source coupling on its two physical curvature coordinates:
\[
K=\operatorname{diag}(10,47),\qquad
\chi=\alpha N/\gamma>0,\qquad
r(\varphi)=\binom{\cos 2\varphi}{\sin 2\varphi},\qquad
y(\varphi)=\chi K^{-1}r(\varphi).                      \tag{H85.4}
\]
Here \(N\) is EGR's source **amount**, not the lapse in H59/H82, \(r\) is the orientation of a rank-one cut relative to fixed calibrated \(Z,X\) readouts, and \(y\) is EGR's calculated first-order geometric response. It is a local nine-cell response, not Einstein spacetime curvature. The source strength and the connection/readout are supplied; they are not determined by a TVSP diagram.

On this *separate* rank-two gravity-response bundle, the flat angular tower is
\[
L^{\rm G}_1=y,\quad L^{\rm G}_{r+1}=\partial_\varphi L^{\rm G}_r,
\qquad L^{\rm G}_{r+2}=-4L^{\rm G}_r.                 \tag{H85.5}
\]
The recurrence follows from \(r_{\varphi\varphi}=-4r\). Thus every order is a legitimate observation sensitivity, while orders above two add no new linear orientation channel in this selected harmonic model.

Fix **one scalar** calibrated readout \(\ell=(a,b)\ne(0,0)\), and let \(m(\varphi)=\ell^Ty(\varphi)\). On the two-component orientation variable \(r=(r_1,r_2)\), the packet consisting of its present reading and its next angular response is
\[
\binom{m}{m_\varphi}
=\chi
 \begin{pmatrix}
   a/10&b/47\\
   2b/47&-2a/10
 \end{pmatrix}
 \binom{r_1}{r_2},\qquad
\boxed{\det=-2\chi^2\!\left[(a/10)^2+(b/47)^2\right]<0.} \tag{H85.6}
\]
Therefore the two scalar layers reconstruct the full orientation \(r\) at **every** angle; one scalar layer alone has a target-blind direction on the ambient two-dimensional orientation space. This is a target-relative minimum for this selected readout, even though an observer already given the full vector \(y\) would need no second layer.

If an actual moving parameter \(s\) follows \(\varphi(s)\) with fixed \(\chi,\ell\), then \(m_s=\dot\varphi\,m_\varphi\), and the determinant in (H85.6) is multiplied by \(\dot\varphi\). A stationary \(\dot\varphi=0\) loses the passive second channel. EGR-1's autonomous feedback has fixed orientations; a controlled angular probe is a **different observation contract** at such a point. If the readout co-rotates with the cut, the reading is constant and (H85.6) is not the measured packet.

## 3. H85-T2: exact finite prime observations, with no derivative limit

Choose a **controlled** angular schedule \(\varphi_p=\varphi_0+\omega p\) at the labels \(p=3,5,7\), keeping \(\chi\) and the calibrated \(\ell\) fixed. These are three actual prime labels; no claim is made that EGR's autonomous flow chooses those steps. Since \(m(\varphi)\) is exactly a first harmonic in \(2\varphi\), elementary addition formulas give
\[
\boxed{m(\varphi_7)-m(\varphi_3)
=\sin(4\omega)\,m_\varphi(\varphi_5).}                \tag{H85.7}
\]
If \(\sin(4\omega)\ne0\), the higher response at the middle observation is recovered by a **finite contrast** of two separated readings. This is an identity of this source-generated harmonic model; it invokes no primitive infinitesimal limit. The middle reading together with this contrast gives precisely the two-layer packet of (H85.6).

For an exact control, take \(\omega=\pi/8\), \(\varphi_5=\pi/4\), \(\ell=(1,0)\). The three prime-labelled readings are
\[
(m_3,m_5,m_7)=(\chi/10,\,0,\,-\chi/10),\qquad
m_\varphi(\varphi_5)=m_7-m_3=-\chi/5.                 \tag{H85.8}
\]
The present first-coordinate reading vanishes, while its retained response resolves \(r_2=1\). This is an externally scanned cut; \(\varphi_5=\pi/4\) is stationary under EGR's *autonomous* relaxation and would not be crossed by that unforced flow.

An equally spaced composite-labelled triple obeys the same trigonometric identity. Primality is therefore a **declared sampling catalogue**, not the cause of (H85.7). POC-1 supplies a different exact prime-content/prime-sampling carrier and explicit determinant/Schur gates; no map from those arithmetic nodes to EGR's angles has been supplied. H80's prime-order phase example likewise changes the action catalogue by admission. Neither is silently identified with this cut scan.

## 4. Relation to the local Einstein bracket and the required adapter

H82 has a second, independent grade: at classical bracket coefficient order \(n\), a base Fourier band \(K_0\) and lapse band \(j\) need the sufficient canonical **spatial** variation band \(j+\lfloor n/2\rfloor K_0\). This is not the TVSP response derivative depth \(r\), and neither \(r=n\) nor an equality of TVSP and ADM \(\lambda\) carriers follows. The honest research coordinate is a **pair** \((n,r)\): which gravitational coefficient is targeted and how many source-response layers an observer retains.

A proposed TVSP-to-gravity map must specify a base map \(\Phi:M_{\rm TVSP}\to\mathcal C_{\rm grav}\), a unit-compatible fibre map \(F:E_{\rm TVSP}\to E_{\rm grav}\), the connections and cuts, and a source/action/readout law. Its first derivative carries the check
\[
\nabla^{\rm G}_{d\Phi(v)}(F\boldsymbol\lambda)
-F\nabla^{\rm T}_v\boldsymbol\lambda
=(\nabla_v F)\boldsymbol\lambda.                      \tag{H85.9}
\]
Only a connection-compatible \(F\), or an explicitly retained correction on the right, lets the response towers intertwine. Gravity-as-response may then be tested against the ADM momentum, signed normal sector and \(H\)-\(H\), \(D\)-\(H\) brackets. H84's fifth-order **noncovariant** formal counterterm is not repaired by merely renaming it a higher TVSP lambda layer. Thermodynamic pressure, EGR source amount, ADM momentum and the cosmological constant have different types and units.

H85 establishes an exact finite example of a moving minimum and of higher response recovered from prime-labelled observations. It does not derive prime dynamics, a universal minimum, physical pressure-to-curvature coupling, the Einstein action from TVSP, quantum constraint closure or an experimental prediction. [Sources and checks](SOURCE_MAP.md).
