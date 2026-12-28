#!/usr/bin/env python3
"""Fresh high-precision undamped curvature continuation at s=61.
Reuse NCR's exact correlated congruence; independently tighten actual prime-Gamma
jets. Precision changes are local to this process, not edits to archived replays.
"""
from fractions import Fraction as F
from math import comb, factorial
from functools import lru_cache
from pathlib import Path
import argparse,hashlib,json
import verify_prime_gamma_flux as pg
import verify_noncollapse_source as nc

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--dimension",type=int,default=56)
    p.add_argument("--cutoff",type=int,default=65536)
    p.add_argument("--profile",choices=["standard","wide"],default="standard")
    args=p.parse_args()
    s=61
    old,*_=nc.taylor(s,8,32768)
    digest=hashlib.sha256(json.dumps([v.bounds() for v in old],separators=(",",":")).encode()).hexdigest()
    assert digest=="cfbf1c9507609bb4c9a418c9f07354bda08f90c90640b71346dfc3a483fd06d4"
    prior={"raw_wave":[(old[0] if n==0 else sum((old[k]*(121**k*comb(n-1,k-1)) for k in range(1,n+1)),pg.I(0))/2).bounds() for n in range(9)]}

    # Tighter exact outward grids and analytic remainder sizes.
    digits,logs,machin,shift,terms=(260,335,225,1024,64) if args.profile=="standard" else (320,420,280,2048,80)
    pg.DIGITS=digits;pg.S=10**digits;pg.LOG_TERMS=logs
    nc.S=pg.S
    pg.atanh_log_unit.cache_clear();pg.lograt.cache_clear()
    @lru_cache(None)
    def high_logpi():
        # Machin formula with 225 terms per alternating series.
        return pg.loginterval(16*pg.atan_inverse(5,machin)-4*pg.atan_inverse(239,machin))
    pg.logpi=high_logpi
    def high_taylor(s,d,C):
        gamma,gt=pg.gamma_layers(s,d,shift=shift,terms=terms)
        prime,pt,np,npp=nc.prime_power_layers(s,d,C)
        pole=[pg.I(F((-1)**k)*(F(1,s**(k+1))+F(1,(s-1)**(k+1)))) for k in range(d+1)]
        Q=[pole[k]+gamma[k]+prime[k] for k in range(d+1)]
        assert Q[0].positive()
        return Q,gt,pt,np,npp
    nc.taylor=high_taylor
    rec=nc.certify(s,args.dimension,args.cutoff,prior)
    assert rec["prior_wave_overlaps"]==9
    out={"status":"FINITE_UNDAMPED_CURVATURE_ONLY","prior_DGT_Q_sha256":digest,
         "grid_decimal_digits":digits,"log_atanh_terms":logs,"Machin_terms":machin,
         "gamma_shift":shift,"gamma_terms":terms,"record":rec,"RH_proved":False}
    Path(__file__).with_name("DGT_UNDAMPED_CERTIFICATE.json" if args.profile=="standard" else "DGT_UNDAMPED_WIDE_CERTIFICATE.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
