#!/usr/bin/env python3
"""Replay positivity from the saved actual-source wave extract, not fresh source evaluation."""
import json, hashlib
from pathlib import Path
from fractions import Fraction as F
from verify_flux_preconditioner import certify
from verify_prime_gamma_flux import I, overlap_source, strict_pow10
def main():
    base=Path(__file__).resolve().parent
    full=json.loads((base/'PGF_SUMMARY.json').read_text())
    data=json.loads((base/'PGF_SOURCE_EXTRACT.json').read_text())
    ref=json.loads((base/'ldc_reference_extract.json').read_text())
    assert data['source_sha256']==full['raw_sha256']
    raw_file=base/'PGF64_CERTIFICATE.json'
    if raw_file.exists():
        assert hashlib.sha256(raw_file.read_bytes()).hexdigest()==data['source_sha256']
        raw=json.loads(raw_file.read_text())
        assert [r['raw_wave'] for r in raw['records']]==[r['raw_wave'] for r in data['records']]
    out=[]
    for r in data['records']:
        arc=next(x for x in ref['sources'] if x['s']==r['s'])
        assert overlap_source([I(*map(F,v)) for v in r['raw_wave']],arc)==20
        x=certify(r)
        assert x['positive']==64 and x['basis_sha256']==r['preconditioned_basis_sha256']
        assert x['strict_det_power10']==r['strict_det_power10']
        assert x['strict_pivot_power10']==r['strict_pivot_power10']
        out.append(x)
    for m in range(2,65):
        lo0=F(out[0]['determinants'][m-1][0]);hi1=F(out[1]['determinants'][m-1][1])
        qhi=F(data['records'][0]['Q0'][1]);b=512*m;L=(2*b).bit_length()
        target_large=F(57,2*b)**(m*m)*(2*L)**m
        target_short=F(57,61)**(m*m)
        assert lo0>target_large and lo0/hi1>target_short
        row=full['orders'][m-2]
        assert strict_pow10(lo0/qhi**m)==row['normalized_lower_power10']
    print('PASS compact extract: 128 positive pivots, 40 archival overlaps, 63 full and 63 short path barriers; fresh prime-Gamma evaluation is separate.')
if __name__=='__main__':main()
