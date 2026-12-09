# Vault Nyquist–Onsager manuscript: source audit and exact counterexamples

Public correction record, 9 December 2026. The source is the **private** `Parveen117/EMK-UGD-Provisional-Vault`, recovery branch `recovery/recognition-seam-calculus-2026-07-03` at commit `55294a55e9bad98c3c8e4a6b9ec86be3d6c5b478`, path `04_EMK_CORE/Nyquist-Onsager duality..tex` (blob `4fb33b9e6445f9f589de696efde60233649808c1`). This record is an original mathematical audit, not a copy of the private 69 kB manuscript or its patent package.

The Vault manuscript combines polynomial winding, cyclic sample matrices, thermodynamic response and later Fourier–Jacobian one-form patches. The manuscript as a whole cannot be certified as written. The [public corrected paper](THEOREM.md) proves the scoped results that survive; its [exact verifier](verify.py) checks finite controls.

## V-A: the proposed winding formula fails in its own polynomial class

The manuscript uses the monic degree-three polynomial `p(z)=z^3+9/10`. Each of its three roots has modulus `(9/10)^(1/3)<1`; hence the argument-principle winding around the unit circle is `W=3`. At the three cube roots of unity, every sample equals `19/10`. Thus `P=(19/10)I` and `M=PS=(19/10)S`. Since `S` is unitary, the polar unitary of `M` is `U=S`.

The three eigenvalues of `S` are `1,exp(2πi/3),exp(-2πi/3)`. Their principal logarithms sum to zero. Therefore the proposed `W=(2πi)^(-1)Tr(log U)` gives **0 rather than 3** for the displayed example. Other choices of logarithm branch are not determined by `U`; supplying a branch or a continuous path is additional data. Furthermore `S` is unitarily diagonalizable although `n=3<2W+1=7`, contradicting the claimed diagonalizability equivalence. The fixed shift's off-diagonal entries cannot repair the formula.

For a wider class with no monic degree-three prior, the constant polynomial `q(z)=19/10` has the same three samples and therefore the same `P,M,U` but zero winding. This second witness **does not lie in the manuscript's monic degree-three class**; it shows why any unrestricted claim that the matrix alone recovers winding needs an explicit polynomial prior. With a known monic degree-`n` prior, `n` distinct roots-of-unity samples actually determine its `n` lower coefficients, so recovery may use that prior through interpolation. It still does not validate the polar trace-log formula.

## V-B: the commutator has a count-only normalized norm

For the source construction `M=PS`, `Ω=diag(exp(2πik/n))`, and nonzero sample vector at `n≥2`, [Theorem N3](THEOREM.md) proves

`||[M,Ω]||_F / ||M||_F = 2 sin(π/n)`.

The commutator is nonzero for *every* nonzero sample vector at fixed `n≥2`, including equal phases; its normalized norm does not distinguish the polynomial or signal. A physical curvature reading requires a different, signal-sensitive observable and calibration.

## V-C: the one-form tests need a typed domain

The later manuscript patch writes a sampling one-form `ω_sample=f(θ)dθ` on a one-dimensional phase coordinate. On that stated domain, `dω_sample=f'(θ)dθ∧dθ=0` for **every** smooth `f`. In particular the modes `1` and `exp(iNθ)` agree at `N` equally spaced phase samples while both corresponding one-forms are closed. Thus closedness of this 1D form cannot be equivalent to no aliasing. An extended base with independently defined coordinates and connection would be a new hypothesis.

For the response form `ω_L=Σ_i(L(X)X)_i dX_i`, symmetry of `L(X)` does not ensure closedness when `L` varies. Let `X=(x,y)` and `L(X)=diag(y,0)`, symmetric at each point. Then `ω_L=xy dx` and `dω_L=-x dx∧dy`, nonzero when `x≠0`. With a **constant** `L` on a fixed Euclidean force chart, `dω_L=0` if and only if `L` is symmetric, but this restricted identity supplies no Nyquist equivalence or physical Onsager–Casimir assumptions by itself.

## V-D: what is certified and what remains open

| Claim | Decision |
| --- | --- |
| Finite sample-count diagnostic, response symmetric/skew entropy split, typed cyclic commutator formula | Written proofs in the corrected paper, exact finite controls in the certificate |
| Polar trace-log winding formula and count/diagonalizability equivalence in the Vault manuscript | Refuted by its monic degree-three example above |
| Closed 1D sampling form as an aliasing detector; variable symmetric response as a closed form | Refuted by explicit counterexamples |
| Sampling/reciprocity/curvature as one physical law | Requires an explicit typed bridge and independent experiment; not certified |
| Original private LaTeX/PCT text as a public paper | Not transferred; correction record is public instead |

The source also repeats theorem-environment declarations in its preamble, an independent typesetting repair to make before any corrected LaTeX submission. The separate private PCT appendix at `Parveen117/EMK-RNKE-Crown-PCT-Overleaf@419bb650d56b668b47d68962342d35d05ab41853` repeats the polar trace-log claim and does not close V-A; it is not copied here.

The finite `2W+1` count has a precise setting for trigonometric polynomials with modes `-W,…,W` and an appropriate full-rank sampling design. Polynomial root winding, a bandlimited finite window, and response reciprocity are distinct mathematical inputs. A future common theorem needs an explicitly defined map between them, a signal-sensitive observable, stated frame behavior and independent measurements.
