# Source and verification map — QG-H124

| Source | Reused relation | Scope |
| --- | --- | --- |
| [H93](../native-balanced-seed-exact-development/THEOREM.md), [H87](../native-maxwell-thermo-balance/THEOREM.md) | Smooth compact active null wave, exact four-dimensional classical solution, preserved null Maxwell relation | The background and its time jets are exact; the corrected candidate has no proven spacetime dynamics |
| [H119](../native-nonflat-transverse-hh-obstruction/THEOREM.md), [H121](../native-null-wave-time-curl/THEOREM.md) | Complete reduced canonical normal flow, line H–H cross and local corrected-constraint ODE | This is an on-background **reduced** bracket test |
| [H122](../native-joint-wave-flux-response/THEOREM.md), [H123](../native-co-moving-projective-reference/THEOREM.md) | Regular energy/flux densities, co-moving projective reference and lower first-order cancellations | The tested density is exactly H123.10 with a fixed finite lambda |

**Exact symbolic check.** Run python papers/native-next-time-null-obstruction/second_time_check.py. The script forms H93's exact $A,B,P_{\rm can},R_{\rm can},Q_m$ from the local polynomial $\bar P=1+\eta p_z$, with $p_z'=-v_z$. It retains $A$ through $t^3$ before differentiating the metric for $R_{\rm can}$. A twelve-slot formal ring retains degrees $\eta^1,t^2,s^1$. All metric/momentum and Maxwell normal variations are inserted before extracting $\eta t^2s$ from the full H123 correction. A symbolic arbitrary lapse $M(x)$ is integrated by parts; its result is asserted equal to H124.4, and the boundary-rate shift $d$ is asserted to cancel. Both $z=0$ and $z=1$ are contained in the one exact expression. The script uses SymPy.

**Smooth global realization.** The equality $u_0^2=2\eta(1+x+zx^2)$ is imposed only on a small positive interval. A compact cutoff and a disjoint lobe with opposite integral give a global $\alpha_0\in C_c^\infty$, just as in H121. H93 then supplies a positive short-time exact solution. The proof uses compact lapses supported away from the completion. The local corrected constraint surface follows H121.7's smooth first-order ODE with the new correction inserted.

**Obstruction.** For $z=1$, the $x$ and constant coefficients of the $\eta t^2$ curl require incompatible $\lambda$ values. This excludes a single held-fixed transverse coefficient for the specified five-channel reduced ansatz on this physical null-wave patch. It does not exclude additional density terms, a field-dependent coefficient with its own variation, a full ADM completion or a different quantum theory.
