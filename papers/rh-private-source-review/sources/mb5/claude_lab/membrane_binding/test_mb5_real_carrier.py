"""MB-5 tests."""
import importlib.util, os, re, subprocess, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))

def _load():
    spec = importlib.util.spec_from_file_location(
        "mb5", os.path.join(HERE, "mb5_real_carrier_witness.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def test_pass_string_and_booleans():
    r = subprocess.run([sys.executable,
                        os.path.join(HERE, "mb5_real_carrier_witness.py")],
                       capture_output=True, text=True)
    assert r.returncode == 0
    assert "PASS_CLAUDE_LAB_MB5_REAL_CARRIER_REPRESENTATIVES" in r.stdout

def test_signature_facts():
    m = _load()
    for e in m.ETAS:
        assert m.sigs[e]["source_metric"] == (5, 0, 0)
    assert len({m.sigs[e]["loop_holonomy"] for e in m.ETAS}) == 1
    assert len({m.sigs[e]["source_defect_projector"] for e in m.ETAS}) > 1

def test_data_provenance_pinned():
    m = _load()
    assert m.DATA["provenance"]["operator_commit"].startswith("b9891991")
    assert m.DATA["provenance"]["state_commit"].startswith("f9e2f71c")

def test_planted_negative_inertia_symmetry_guard():
    m = _load()
    try:
        m.inertia([[m.F(0), m.F(1)], [m.F(0), m.F(0)]])
        assert False
    except ValueError:
        pass

def test_inertia_sanity():
    m = _load()
    F = m.F
    assert m.inertia([[F(2), F(0)], [F(0), F(-3)]]) == (1, 0, 1)
    assert m.inertia([[F(0), F(1)], [F(1), F(0)]]) == (1, 0, 1)
    assert m.inertia([[F(0), F(0)], [F(0), F(0)]]) == (0, 2, 0)

def test_runtime_purity_subprocess():
    code = ("import importlib.util,sys;"
            f"s=importlib.util.spec_from_file_location('w',r'{os.path.join(HERE,'mb5_real_carrier_witness.py')}');"
            "m=importlib.util.module_from_spec(s);s.loader.exec_module(m);"
            "assert 'numpy' not in sys.modules;print('PURE')")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert r.returncode == 0 and "PURE" in r.stdout, r.stderr
    src = open(os.path.join(HERE, "mb5_real_carrier_witness.py")).read()
    body = re.sub(r'""".*?"""', "", src, flags=re.S)
    assert "numpy" not in body
    # float() appears ONLY inside the exact embedding of repr strings:
    for ln in body.splitlines():
        if "float(" in ln:
            assert 'c["re"]' in ln or 'c["im"]' in ln or "repr" in ln, ln

def test_manifest_files_exist():
    for f in ("MB_5_REAL_CARRIER_REPRESENTATIVES.md",
              "mb5_real_carrier_witness.py", "mb5_actual_arrays.json",
              "test_mb5_real_carrier.py"):
        assert os.path.exists(os.path.join(HERE, f)), f

if __name__ == "__main__":
    for k, fn in sorted(globals().items()):
        if k.startswith("test_"):
            fn(); print("PASS", k)
    h = hashlib.sha256()
    for f in sorted(("MB_5_REAL_CARRIER_REPRESENTATIVES.md",
                     "mb5_real_carrier_witness.py", "mb5_actual_arrays.json",
                     "test_mb5_real_carrier.py")):
        h.update(open(os.path.join(HERE, f), "rb").read())
    print("MB5_CAPSULE_PIN", h.hexdigest()[:16])
