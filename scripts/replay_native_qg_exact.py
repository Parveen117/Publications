"""Replay the scoped exact checks for the recent native QG papers.

This does not certify a coupled quantum-gravity theory.  The named scripts
are finite, symbolic controls for the precise propositions in their papers.
"""

from pathlib import Path
import argparse
import subprocess
import sys


if sys.version_info[:2] != (3, 12):
    raise SystemExit("Use Python 3.12")

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    ("H164", "native-auxiliary-heat-defect-gate", "verify_norm.py"),
    ("H165", "native-covariant-rate-two-branch-completion", "verify_exact.py"),
    ("H166", "native-duality-invariant-stress-shape-response", "verify_exact.py"),
    ("H167", "native-finite-electrovac-loop-certificate", "verify_finite.py"),
    ("H168", "native-cut-metric-lift-gate", "verify_exact.py"),
    ("H170", "native-full-transverse-adm-spin-bridge", "verify_exact.py"),
    ("H171", "native-mixed-rate-mean-obstruction", "verify_exact.py"),
    ("H172", "native-auxiliary-sharp-mode-gap", "verify_exact.py"),
    ("H173", "native-length-compensated-mixed-normal-rate", "verify_exact.py"),
    ("H174", "native-canonical-spin-dirac-gate", "verify_exact.py"),
    ("H175", "native-auxiliary-mode-gap-classification", "verify_exact.py"),
    ("H176", "native-oriented-shear-gram-bound", "verify_exact.py"),
    ("H177", "native-second-order-length-rate-obstruction", "verify_exact.py"),
    ("H178", "native-spd2-quantum-kinematics", "verify_exact.py"),
    ("H179", "native-relational-maxwell-area-spin-loop", "verify_exact.py"),
    ("H180", "native-homogeneous-shape-constraint-gate", "verify_exact.py"),
    ("H182", "native-transverse-spin-normal-constraint", "verify_exact.py"),
    ("H183", "native-relational-clock-atlas-spin-loop", "verify_exact.py"),
    ("H184", "native-homogeneous-electric-shape-clock-gate", "verify_exact.py"),
    ("H185", "native-electric-volume-clock-cauchy-gate", "verify_exact.py"),
    ("H186", "native-electric-null-clock-shape-evolution", "verify_exact.py"),
    ("H187", "native-transverse-spin-hyperbolic-area", "verify_exact.py"),
    ("H188", "native-volume-null-clock-solution-comparison", "verify_exact.py"),
    ("H189", "native-modular-spin-frame-transition", "verify_exact.py"),
    ("H190", "native-two-site-constraint-spin-gate", "verify_exact.py"),
    ("H191", "native-skew-derivative-local-constraint-gate", "verify_exact.py"),
    ("H192", "native-shape-spin-loop-clock-dressing", "verify_exact.py"),
    ("H193", "native-constrained-cut-momentum-inverse", "verify_exact.py"),
    ("H194", "native-sourced-shape-current-balance", "verify_exact.py"),
    ("H195", "native-source-dependent-cut-gram-electrovac-test", "verify_exact.py"),
    ("H196", "native-full-transverse-spectral-spin-constraint-gate", "verify_exact.py"),
    ("H197", "native-homogeneous-electric-axis-inverse", "verify_exact.py"),
    ("H198", "native-paired-cut-electrovac-obstruction", "verify_exact.py"),
    ("H199", "native-mixed-cut-electrovac-feedback-lift", "verify_exact.py"),
    ("H200", "native-fixed-transport-mixed-area-obstruction", "verify_exact.py"),
    ("H201", "native-interaction-sector-selector-gap", "verify_exact.py"),
    ("H202", "native-spectral-edge-constraint-threshold", "verify_exact.py"),
    ("H203", "native-information-current-exchange-gate", "verify_exact.py"),
    ("H204", "native-interacting-cut-analytic-enclosure", "verify_exact.py"),
    ("H205", "native-complementary-cut-spin-current-area", "verify_exact.py"),
    ("H206", "native-relational-matter-strength-inverse", "verify_exact.py"),
    ("H207", "native-area-return-shape-obstruction", "verify_exact.py"),
    ("H208", "native-completed-cut-current", "verify_exact.py"),
    ("H209", "native-spectral-maxwell-bracket-tail", "verify_exact.py"),
    ("H210", "native-displaced-matter-response", "verify_exact.py"),
    ("H211", "native-transverse-current-trace-extension", "verify_exact.py"),
    ("H212", "native-finite-wave-trace-bandwidth", "verify_exact.py"),
    ("H213", "native-positive-fourier-quantum-refinement", "verify_exact.py"),
    ("H214", "native-two-event-gram-identification", "verify_exact.py"),
    ("H215", "native-area-weighted-cut-action", "verify_exact.py"),
    ("H216", "native-reciprocal-cut-matter-selection", "verify_exact.py"),
    ("H217", "native-independent-matter-preparation", "verify_exact.py"),
    ("H218", "native-finite-block-cut-trace-approximation", "verify_exact.py"),
    ("H219", "native-exact-block-information-current", "verify_exact.py"),
    ("H220", "native-weak-transverse-flux-recovery", "verify_exact.py"),
    ("H221", "native-block-packet-velocity-law", "verify_exact.py"),
    ("H222", "native-densitized-shape-bracket", "verify_exact.py"),
    ("H223", "native-frozen-shape-quantum-form", "verify_exact.py"),
    ("H224", "native-coupled-shape-cotangent-lift", "verify_exact.py"),
    ("H225", "native-whitening-frame-spin-twist", "verify_exact.py"),
    ("H226", "native-quantum-doublet-shape-holonomy", "verify_exact.py"),
    ("H227", "native-driven-doublet-spin-readout", "verify_exact.py"),
    ("H228", "native-ordered-pulse-area-feedback", "verify_exact.py"),
    ("H229", "native-even-cut-feedback-shape-test", "verify_exact.py"),
    ("H230", "native-moving-shape-fock-transport", "verify_exact.py"),
    ("H231", "native-finite-doublet-triangle-return", "verify_exact.py"),
    ("H232", "native-autonomous-shape-rotor-doublet", "verify_exact.py"),
    ("H233", "native-helical-einstein-maxwell-reduction", "verify_exact.py"),
    ("H234", "native-helical-quantum-area-clock", "verify_exact.py"),
    ("H235", "native-helical-relational-spin-observable", "verify_exact.py"),
    ("H236", "native-helical-cut-family-separation", "verify_exact.py"),
    ("H237", "native-helical-dirac-clock-equivalence", "verify_exact.py"),
    ("H238", "native-helical-full-field-pair-gate", "verify_exact.py"),
    ("H239", "native-helical-large-area-spectrum", "verify_exact.py"),
    ("H240", "native-helical-clock-loop-observability", "verify_exact.py"),
    ("H241", "native-duality-helical-einstein-maxwell-sector", "verify_exact.py"),
    ("H242", "native-helical-stokes-information-bridge", "verify_exact.py"),
    ("H243", "native-helical-small-area-scattering", "verify_exact.py"),
    ("H244", "native-helical-matter-readout-of-spin-cost", "verify_exact.py"),
    ("H245", "native-duality-winding-quantum-area-clock", "verify_exact.py"),
    ("H246", "native-two-moving-cuts", "verify_exact.py"),
    ("H247", "native-cut-potential-and-inertia", "verify_exact.py"),
    ("H248", "native-moving-zero-passenger", "verify_exact.py"),
    ("H249", "native-cut-passenger-backreaction", "verify_exact.py"),
    ("H250", "native-matter-cut-order", "verify_exact.py"),
    ("H251", "native-helicity-observable-algebra", "verify_exact.py"),
    ("H252", "native-forward-matter-tomography", "verify_exact.py"),
    ("H253", "native-dynamic-cut-retention", "verify_exact.py"),
    ("H254", "native-common-calibration-mixed-law", "verify_exact.py"),
    ("H255", "native-transported-relation-spin", "verify_exact.py"),
    ("H256", "native-three-history-shape-test", "verify_exact.py"),
    ("H259", "native-winding-inertia", "verify_inverse.py"),
    ("H260", "native-winding-inertia", "verify_exact.py"),
    ("H261", "native-winding-inertia", "verify_witness.py"),
    ("H262", "native-winding-inertia", "verify_shape.py"),
    ("H263", "native-winding-inertia", "verify_evolution.py"),
    ("H264", "native-winding-inertia", "verify_swap.py"),
    ("H265", "native-winding-inertia", "verify_neutral.py"),
    ("H266", "native-winding-inertia", "verify_mirror.py"),
    ("H267", "native-winding-inertia", "verify_relation.py"),
    ("H268", "native-winding-inertia", "verify_gap.py"),
    ("H269", "native-winding-inertia", "verify_side.py"),
    ("H270", "native-winding-inertia", "verify_memory.py"),
    ("H271", "native-winding-inertia", "verify_amount.py"),
    ("H272", "native-winding-inertia", "verify_observer.py"),
    ("H273", "native-winding-inertia", "verify_uncertain_observer.py"),
)

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--only", nargs="+", choices=[label for label, _, _ in CHECKS],
                    help="run just the specified chapter IDs, in registry order")
requested = parser.parse_args().only
if requested is not None:
    CHECKS = tuple(check for check in CHECKS if check[0] in requested)

for label, directory, script in CHECKS:
    path = ROOT / "papers" / directory / script
    if not path.is_file():
        raise SystemExit(f"MISSING: {label}: {path.relative_to(ROOT)}")
    try:
        result = subprocess.run(
            [sys.executable, str(path)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise SystemExit(f"TIMEOUT: {label}: {path.relative_to(ROOT)}") from exc
    if result.returncode:
        print(result.stdout)
        print(result.stderr, file=sys.stderr)
        raise SystemExit(f"FAILED: {label}: {path.relative_to(ROOT)}")
    print(f"PASS: {label}: {path.relative_to(ROOT)}", flush=True)

print(f"PASS: {len(CHECKS)} scoped exact QG checks")
