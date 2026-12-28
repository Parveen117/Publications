"""Adversarial and exact controls. Run with python3.12 -IB test_entropy_gates.py -v."""
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import unittest

spec = spec_from_file_location("verify", Path(__file__).with_name("verify.py"))
v = module_from_spec(spec)
spec.loader.exec_module(v)
eg = v.eg


class Tests(unittest.TestCase):
    def setUp(self):
        self.p = eg.example()
        self.good = eg.evaluate(self.p)

    def test_record_and_mutation(self):
        data = (v.HERE / "certificate.json").read_bytes()
        v.verify(data)
        for corrupted in (data[:-1], data.replace(b'"1/8"', b'"1/7"'), b'{}'):
            with self.assertRaises(AssertionError):
                v.verify(corrupted)

    def test_complete_contract(self):
        for field in self.p:
            bad = self.p.copy()
            del bad[field]
            self.assertEqual(eg.evaluate(bad)["status"], "ABSTAIN")

    def test_global_response(self):
        # Both models give q=2 at (1,0,0). The second gives -1 at (0,0,1).
        self.p["L"][2][2] = -1
        self.assertIn("EG1", eg.evaluate(self.p)["reason"])

    def test_exact_boundary_and_small_excess(self):
        self.assertEqual(self.good["available_margin"], Q(1, 8))
        for sign in (-1, 1):
            self.p["threshold"] = Q(997, 800)+sign*Q(1, 10**25)
            self.assertEqual(eg.evaluate(self.p)["status"], "ABSTAIN")

    def test_lifted_memory(self):
        self.assertEqual(self.good["branch"]["lifted"], Q(5, 4))
        self.p["after"]["winding"] -= 1
        self.assertIn("EG5", eg.evaluate(self.p)["reason"])

    def test_no_local_action(self):
        for p in (self.p, {}, None, [], {"approval": True}):
            r = eg.evaluate(p)
            self.assertFalse(r["hardware_validated"])
            self.assertEqual(r["action"], "ABSTAIN_UNCERTIFIED_CHANNEL")

    def test_optimality_witness_rejects_wrong_pairs(self):
        for bad in ([("10", 3, 1)], [("10", 3, 2)], [("11", 0, 1)],
                    [("10", 3, -1), ("01", 3, 2)]):
            with self.assertRaises(ValueError):
                eg.check_optimum(self.good["rows"], self.p["decoder"], bad, [("11", 0, 1)])

    def test_reserve_and_six_squares(self):
        self.p.update(decoder=["2/5", 0, "3/10", 0], threshold="997/1600",
                      margin="1/16", error="1/64")
        r = eg.evaluate(self.p)
        self.assertEqual(r["status"], "PASS_MODEL")
        z = r["rows"]["11"]["corners"][-1]
        self.assertEqual(len(z["cut_squares"]), 6)
        self.assertEqual(z["reserve"], Q(3, 4)*z["q"])
        self.assertGreater(sum(z["cut_squares"]), 0)
        self.assertEqual(z["q"]-z["score"]**2, z["reserve"]+sum(z["cut_squares"]))

    def test_all_six_minors_on_a_nondiagonal_frame(self):
        C = (Q(1, 2),)*4
        B = eg.matrix([[1, 0, 0], [0, 2, 0], [0, 0, 3], [1, 1, 2]], 4, 3)
        z = eg.event(eg.gram(B), B, C, Q(1), Q(1))
        self.assertEqual(z["cut_squares"], tuple(Q(n, 4) for n in (1, 4, 9, 1, 4, 1)))

    def test_sharp_budget_across_models(self):
        # beta = 1/4, m+e = 1/4. The theorem gives q >= 1 on row 11.
        self.p.update(B=[[0, 0, 1]]+[[0]*3 for _ in range(3)],
                      L=[[0]*3, [0]*3, [0, 0, 1]],
                      decoder=["1/2", 0, 0, 0], rails=[[0, 0], [1, 1]],
                      threshold="1/4", margin="1/8", error="1/8")
        r = eg.evaluate(self.p)
        self.assertEqual(r["status"], "PASS_MODEL")
        self.assertEqual(r["rows"]["11"]["q_max"], 1)
        self.assertEqual(r["beta"], Q(1, 4))

    def test_negative_bilinear_coefficient(self):
        # With a negative cross term, the 10 maximum is 3/5+3/20-3/25.
        self.p["decoder"] = ["3/5", 0, "-4/5", 0]
        r = eg.evaluate(self.p)
        self.assertEqual(r["status"], "ABSTAIN")
        self.assertEqual(r["rows"]["10"]["upper"], Q(63, 100))
        self.assertNotIn("E_NAND", r)

    def test_interval_extrema_with_mixed_signs(self):
        for a, b, c in product((-2, 0, 1), repeat=3):
            B = eg.matrix([[a, b, c], [0]*3, [0]*3, [0]*3], 4, 3)
            C = eg.vector([1, 0, 0, 0], 4)
            rows = eg.table(eg.gram(B), B, C, ((Q(-2), Q(0)), (Q(1), Q(3))))
            for i, j in product(range(2), repeat=2):
                row = rows[str(i)+str(j)]
                samples = [a*x+b*y+c*x*y for x in range(3*i-2, 3*i+1)
                           for y in range(3*j-2, 3*j+1)]
                self.assertEqual((row["lower"], row["upper"]), (min(samples), max(samples)))

    def test_no_adder_on_partial_model(self):
        del self.p["defects"]
        r = eg.circuit(self.p, 1, 1, 1)
        self.assertNotIn("sum", r)
        self.assertNotIn("trace", r)
        with self.assertRaises(ValueError):
            eg.circuit(self.p, True, 1, 1)


if __name__ == "__main__":
    unittest.main()
