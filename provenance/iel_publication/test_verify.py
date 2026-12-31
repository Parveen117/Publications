"""Exact receipt-control tests on a temporary Git repository, not scientific replay."""
import copy
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from verify import verify, digest, blob_record, read_receipt

class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.git("init", "-q")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "synthetic fixture")
        (self.repo / "proof.md").write_text("fixture proof, not scientific evidence\n")
        self.git("add", ".")
        self.git("commit", "-qm", "base")
        base = self.git("rev-parse", "HEAD")
        (self.repo / "check.txt").write_text("fixture recorded replay\n")
        self.git("add", ".")
        self.git("commit", "-qm", "candidate")
        candidate = self.git("rev-parse", "HEAD")
        self.receipt = {"schema":"iel-publication-receipt/1","repository":"Monty-Dabas/Publications",
            "base":base,"candidate":candidate,"tree":self.git("rev-parse","HEAD^{tree}"),
            "claim":{"id":"fixture","statement":"Fixture decision","scope":"Synthetic only"},
            "previous_receipt_sha256":None,
            "nodes":[self.leaf("proof","PASS","proof.md"),
                     self.leaf("review","MISSING"),self.leaf("run","MISSING"),
                     self.leaf("source","MISSING"),
                     {"id":"root","kind":"gate","alternatives":[["proof","review"],["proof","run","source"]]}],
            "root":"root"}
    def git(self,*args):
        return subprocess.check_output(["git","-C",str(self.repo),*args],text=True).strip()
    def leaf(self, name, state, path=None):
        return {"id":name,"kind":"evidence","state":state,"evidence_class":"artifact_presence",
                "record":"synthetic "+name,"artifacts":[blob_record(self.repo,self.git("rev-parse","HEAD"),path)] if path else []}
    def check(self, r=None, **kw):
        return verify(self.repo,self.receipt if r is None else r,**kw)
    def mutant(self, f):
        r=copy.deepcopy(self.receipt); f(r)
        with self.assertRaises(ValueError):
            self.check(r)
    def test_minimal_alternative_sets(self):
        v=self.check()
        self.assertEqual(v["decision"],"REQUEST_EVIDENCE")
        self.assertEqual(v["minimal_missing_sets"],[["review"],["run","source"]])
        self.assertEqual(v["checked_artifact_count"],1)
    def test_supported_and_dominated_alternative(self):
        r=copy.deepcopy(self.receipt)
        r["nodes"][1]=self.leaf("review","PASS","check.txt")
        v=self.check(r)
        self.assertEqual(v["decision"],"SUPPORTED")
        self.assertEqual(v["minimal_missing_sets"],[])
    def test_shared_prerequisite_and_antichain(self):
        r=copy.deepcopy(self.receipt)
        r["nodes"].insert(-1,{"id":"inner","kind":"gate","alternatives":[["review"],["review","run"]]})
        r["nodes"][-1]["alternatives"]=[["inner","proof","source"],["review","proof","run","source"]]
        self.assertEqual(self.check(r)["minimal_missing_sets"],[["review","source"]])
    def test_contradiction_even_when_other_alternative_passes(self):
        r=copy.deepcopy(self.receipt)
        r["nodes"][1]=self.leaf("review","PASS","check.txt")
        r["nodes"][2]=self.leaf("run","CONTRADICTION","check.txt")
        result=self.check(r)
        self.assertEqual(result["decision"],"CONTRADICTION")
        self.assertEqual(result["contradictions"],["run"])
    def test_wrong_blob_hash(self):
        self.mutant(lambda r:r["nodes"][0]["artifacts"][0].update(sha256="0"*64))
    def test_wrong_git_blob(self):
        self.mutant(lambda r:r["nodes"][0]["artifacts"][0].update(git_blob="0"*40))
    def test_wrong_tree(self):
        self.mutant(lambda r:r.update(tree="0"*40))
    def test_candidate_anchor(self):
        with self.assertRaises(ValueError):
            self.check(expected_candidate=self.receipt["base"])
        self.assertTrue(self.check(expected_candidate=self.receipt["candidate"])["candidate_anchor_checked"])
    def test_rewritten_receipt_anchor(self):
        trusted=digest(self.receipt)
        r=copy.deepcopy(self.receipt); r["claim"]["statement"]="rewritten"
        self.assertNotEqual(digest(r),trusted)
        self.check(r)  # self-consistent replacement is possible without an anchor
        with self.assertRaises(ValueError):
            self.check(r,expected_digest=trusted)
        self.assertTrue(self.check(expected_digest=trusted)["receipt_anchor_checked"])
    def test_missing_artifact_with_pass(self):
        self.mutant(lambda r:r["nodes"][1].update(state="PASS"))
    def test_cycle_or_forward_reference(self):
        self.mutant(lambda r:r["nodes"][-1]["alternatives"][0].append("root"))
        self.mutant(lambda r:r["nodes"][-1]["alternatives"][0].append("unknown"))
    def test_unconnected_evidence(self):
        self.mutant(lambda r:r["nodes"][-1].update(alternatives=[["proof","review"]]))
    def test_duplicate_id(self):
        self.mutant(lambda r:r["nodes"][1].update(id="proof"))
    def test_duplicate_json_key(self):
        p=self.repo/"bad.json"; p.write_text('{"schema":1,"schema":2}')
        with self.assertRaises(ValueError):
            read_receipt(p)
    def test_non_ancestor_base(self):
        self.git("checkout","--detach",self.receipt["base"])
        (self.repo/"other").write_text("different branch")
        self.git("add","."); self.git("commit","-qm","other")
        self.mutant(lambda r:r.update(base=self.git("rev-parse","HEAD")))
    def test_path_traversal(self):
        self.mutant(lambda r:r["nodes"][0]["artifacts"][0].update(path="../proof.md"))
    def test_symlink_not_admitted(self):
        (self.repo/"sym").symlink_to("proof.md")
        self.git("add","sym"); self.git("commit","-qm","symlink")
        with self.assertRaises(ValueError):
            blob_record(self.repo,self.git("rev-parse","HEAD"),"sym")
    def test_worktree_edit_is_not_candidate_bytes(self):
        (self.repo/"proof.md").write_text("uncommitted change")
        self.assertEqual(self.check()["decision"],"REQUEST_EVIDENCE")
    def test_wrong_repository(self):
        self.mutant(lambda r:r.update(repository="other/project"))
    def test_no_fabricated_prerequisite(self):
        self.mutant(lambda r:r["nodes"][0].update(artifacts=[]))
    def test_untrusted_prior_is_not_an_anchor(self):
        r=copy.deepcopy(self.receipt); r["previous_receipt_sha256"]="0"*64
        self.assertFalse(self.check(r)["receipt_anchor_checked"])

if __name__=="__main__":
    unittest.main()
