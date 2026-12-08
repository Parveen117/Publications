# Vault LaTeX comparison and disposition

Reviewed 8 December 2026. Private source:
Parveen117/EMK-UGD-Provisional-Vault at
161f3b07bc358aa390be9769ced7b9c94ce61914.
Public comparison: Parveen117/Publications at
34767236da8b6f321365620d3806e5766c375955.
This is a file-by-file source triage and a scoped proof review of the
promoted paper, not a proof audit of all four manuscript groups.

## Exact inventory

| Vault location | LaTeX files | Disposition |
| --- | ---: | --- |
| 11_ARXIV_PUBLICATIONS/rsc_clock_free_differentiation | 16 | Promoted here as one corrected manuscript; [review](clock_free/REVIEW.md). |
| 11_ARXIV_PUBLICATIONS/recognition_seam_calculus_master | 15 | Source builds to DVI, but several theorem hypotheses and attribution metadata need repair. Detailed disposition below. |
| 11_ARXIV_PUBLICATIONS/emk_ugd_recognition_geometry | 18 | Includes versioned drivers and shared sections, not 18 separate papers. Scoped geometry has already been developed in [EMK geometry](../../papers/emk-recognition-geometry/README.md); the full v0.9 driver has not received a fresh independent proof/PDF audit here. |
| 11_ARXIV_PUBLICATIONS/branch_cut_with_curvature_inclusive | 3 | One driver, one body, one correction section. The finite R/K exponential identity is extracted and checked [here](operator_exponential/main.tex); its other metric and holonomy claims require their own source-by-source review. The source author line uses an obsolete spelling and was not copied. |
| **Scientific arXiv-style total** | **52** | Four groups, including versions, shared sections and appendices. |
| 04_PROVISIONAL_2_OVERLEAF | 9 | Filing material, not a scientific validation package; excluded from this public mathematical transfer. |

The Vault has 61 LaTeX files when the nine filing-package files are
included. The 15-file legacy seam-calculus package consists of one master
driver, one appendix-input bundle, and 13 mathematical appendices.
None of these counts should be described as a count of verified papers.

## Legacy seam-calculus appendix audit

The table distinguishes an existing **scoped public treatment** from
verification of the entire old appendix. A pointer to public work is not
blanket certification of the corresponding Vault prose.

| Old appendix (APPENDIX_ prefix omitted) | Related public work or missing gate |
| --- | --- |
| EMK_ALGEBRAIC_CORE_DETERMINANT_SEAM_LADDER | [EMK/UGD algebra](../../papers/emk-ugd-algebra/README.md) has finite determinant/projector certificates and a separate connection calculus. The old appendix as a whole was not copied. |
| EMK_MASTER_TENSOR_AND_TIME | [EMK-T1](../../papers/emk-ugd-algebra/README.md) covers a scoped tensor/time block; claims outside its certificate retain their own assumptions. |
| EMK_TOPOLOGY_RIGOROUS | [Recognition-seam topology](../../papers/recognition-seam-topology/README.md) certifies finite and circle-operator sectors; unrestricted topological or analytic implications are not inherited. |
| GENERALIZED_EULER_INFORMATION_CURVATURE_DUALITY | [Curvature-information duality](../../papers/curvature-information-duality/README.md) proves a specified metric-free obstruction and metric-dependent decomposition; the old universal wording is not imported. |
| LAMBDA_SEAM_UPLIFTMENT_AND_PATH_INDEPENDENCE | [Lambda calibration](../../papers/lambda-seam-calibration/README.md) checks finite phases and named boundaries. A general path-independence/upliftment theorem needs additional hypotheses. |
| RECOGNITION_OR_RESIDUE_MASTER_THEOREM_AND_INVARIANT_TOWER | The proposed induced recognized evolution must be typed independently, and local commutator data alone do not determine every global holonomy or index. No full public certificate was found. |
| SEAM_COMPENSATED_NORMAL_FORMS_AND_CONFLUENCE | The old critical-pair argument needs quotient termination, contextual closure, and an equivalence preserved by rewriting. A ledgered cycle alone does not establish uniqueness. A [corrected quotient theorem](seam_confluence/main.tex) is included; it does not certify every old claim. |
| UGD_ALGEBRAIC_OPERATORS_AND_BRANCH_SEAMS | Existing [EMK/UGD algebra](../../papers/emk-ugd-algebra/README.md) and [GE1 domains](../../papers/generalized-euler-evolution/README.md) cover scoped sectors. This packet adds the [exact finite exponential](operator_exponential/main.tex). Functional or noncentral coefficients need additional domain/ordering conditions. |
| UGD_CONSTITUTIVE_LAWS_CALIBRATION_AND_SEAM_IMPLICIT_FUNCTIONS | [Thermo-compass foundations](../../papers/thermo-compass-foundations/README.md) cover a selected response metric. A general seam-compatible implicit-function theorem needs its own quantified regularity and invertibility hypotheses. |
| UGD_CORE_CUT_ZERO_OPERATOR_NUMERALS_AND_STRUCTURAL_LOGIC | [UGD-1 and UGD-A0](../../papers/emk-ugd-algebra/README.md) already distinguish total charge conservation from strict nonassociative carry; the older numeral claims must respect that counterexample. |
| UGD_K_CURVATURE_INDEX_AND_COHOMOLOGY | [Connection calculus](../../papers/emk-ugd-algebra/CONNECTION_CALCULUS.md) certifies a stated operator sector; K-cohomology and global index claims remain separate. |
| UGD_PHASE_SCALE_SEAM_ENGINE | [UGD-1](../../papers/emk-ugd-algebra/README.md) and [UGD-G1](../../papers/emk-recognition-geometry/README.md) cover finite and geometric sectors; the complete appendix was not certified here. |
| DISCRETE_HOLONOMY_FABRICS_AND_RECOGNITION_STOKES | The source sums nonnegative norms of face logarithm residues as though they were oriented additive cochains. Two opposite face circulations of 1 and -1 cancel on the boundary, while their norm sum is 2. Non-Abelian loop products also need a common basepoint and ordering. A [corrected finite abelian theorem](discrete_stokes/main.tex) separates local from boundary closure; the old general theorem remains held. |

The legacy main driver and input bundle compiled locally to a 66-page DVI
after supplying a working TeX format. A successful typesetting pass checks
syntax and inclusion; it does not repair the gaps in the last table. The
legacy main driver also carries author metadata inconsistent with the
current Publications attribution, so it was not transferred wholesale.

## Exponential change operator boundary

The Vault's UGD operator appendix defines exp(tX) for an admissible X but
allows functional and operator-valued coefficients without an automatic
centrality or domain theorem. The corrected note here proves the finite,
central-scalar R/K sector by the exact identity

    (aR+bK)^2 = (b^2-a^2)I.

The existing [GE1 work](../../papers/generalized-euler-evolution/THEOREM.md)
supplies a separately typed infinite character carrier, graph domain, and
stable approximation; [TVSP transport](../../papers/native-tvsp-exponential-transport/README.md)
handles ordered observer transport for its stated source. These are different
carriers. Neither an exponential notation nor a matching endpoint by itself
establishes physical dynamics or recognition closure.
