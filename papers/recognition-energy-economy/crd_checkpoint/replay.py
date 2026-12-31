"""Offline checkpoint replay of pinned existing evidence; no authority to change records."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from fractions import Fraction as F
import json,struct,sys
from codec import encode,decode,histogram,g3_recover,require
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
SOURCE=ROOT/"papers/recognition-energy-economy/certificate.py"
def build():
    data_bytes=SOURCE.read_bytes()
    source_hash=sha256(data_bytes).hexdigest()
    sys.path.insert(0,str(SOURCE.parent))
    from certificate import saving,verdict
    cases={}
    for name,L,U,hL,hU in (("positive",F(1),F(2),F(1),F(2)),("loss",F(1),F(1),F(9),F(10)),("uncertain",F(1),F(2),F(7),F(12))):
        byteset={"byte-"+str(i) for i in range(8)}
        weights={k:(L,U) for k in byteset};weights["encode-decode"]=(hL,hU)
        lo,hi=saving(byteset,{"encode-decode"},weights)
        require((lo,hi)==(8*L-hU,8*U-hL),"REE interval disagrees")
        cases[name]={"interval":[str(lo),str(hi)],"status":verdict(lo,hi)}
    require([v["status"] for v in cases.values()]==["SAVING","WORSE","UNRESOLVED"],"control verdict")
    require(encode((2,2),4)==struct.pack(">Q",2),"matched codec")
    return {"schema":"crd-ree-relative-cost/1","source_sha256":source_hash,"declared_cost_units":"synthetic, not joules","cases":cases,"raw_payload_bytes":16,"relative_payload_bytes":8,"matched_conventional_bytes":8,"shared_metadata_excluded":True,"physical_joules_measured":False,"release_authorized":False}
if __name__=="__main__":
    p=HERE/"CERTIFICATE.json";s=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(s)
    else:
        require(p.read_text()==s,"checkpoint certificate mismatch")
        print(s,end="")
