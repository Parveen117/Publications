"""XA-3 tests."""
import importlib.util, os, re, subprocess, sys, hashlib
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "xa3", os.path.join(HERE, "xa3_f08_amplitude_witness.py"))
xa3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(xa3)


def test_all_boolean_results_true():
    for k, v in xa3.RESULTS.items():
        if isinstance(v, bool):
            assert v, k

def test_psd_check_sanity():
    assert xa3.is_psd([[F(1), F(0)], [F(0), F(0)]])
    assert not xa3.is_psd([[F(1), F(2)], [F(2), F(1)]])
    assert not xa3.is_psd([[F(0), F(1)], [F(1), F(0)]])

def test_g_aperture_properties():
    for k in range(6):
        P = xa3.g_aperture(k)
        assert xa3.mm(P, P) == P
        GP = xa3.mm(xa3.Gh, P)
        assert GP == xa3.mT(GP)

def test_finding_xa3_f1_reproduces():
    # coordinate apertures must break nesting on this Gram
    assert xa3.RESULTS["CTRL_coordinate_aperture_breaks_nesting_XA3_F1"]

def test_runtime_purity_subprocess():
    code = ("import importlib.util,sys;"
            f"s=importlib.util.spec_from_file_location('w',r'{os.path.join(HERE,'xa3_f08_amplitude_witness.py')}');"
            "m=importlib.util.module_from_spec(s);s.loader.exec_module(m);"
            "assert 'numpy' not in sys.modules;print('PURE')")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert r.returncode == 0 and "PURE" in r.stdout, r.stderr
    src = open(os.path.join(HERE, "xa3_f08_amplitude_witness.py")).read()
    body = re.sub(r'""".*?"""', "", src, flags=re.S)
    assert "float(" not in body and "numpy" not in body

def test_pass_string():
    r = subprocess.run([sys.executable,
                        os.path.join(HERE, "xa3_f08_amplitude_witness.py")],
                       capture_output=True, text=True)
    assert r.returncode == 0
    assert "PASS_CLAUDE_LAB_XA3_F08_AMPLITUDE_CALCULUS" in r.stdout

def test_manifest_files_exist():
    for f in ("capsule.md", "xa3_f08_amplitude_witness.py", "test_xa3_f08.py"):
        assert os.path.exists(os.path.join(HERE, f)), f

def pin():
    h = hashlib.sha256()
    for f in sorted(("capsule.md", "xa3_f08_amplitude_witness.py", "test_xa3_f08.py")):
        h.update(open(os.path.join(HERE, f), "rb").read())
    return h.hexdigest()

if __name__ == "__main__":
    for k, fn in sorted(globals().items()):
        if k.startswith("test_"):
            fn(); print("PASS", k)
    print("XA3_CAPSULE_PIN", pin()[:16])
