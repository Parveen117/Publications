"""Exact bounded additive checkpoint codec, not a receipt-log compressor.

For a fixed ordered codebook of k categories and independently authenticated
total N, the omitted count is N minus the other k-1 counts.
No codebook, total, source authentication or approval is inferred.
"""
from fractions import Fraction
from struct import pack, unpack
from collections import Counter
MAX = (1<<64)-1

def require(ok, message):
    if not ok: raise ValueError(message)

def integer(x):
    require(type(x) is int and 0<=x<=MAX,"uint64 required")
    return x

def encode(counts,total):
    total=integer(total)
    require(type(counts) in (tuple,list) and 1<=len(counts)<=64,"category count")
    counts=tuple(map(integer,counts))
    require(sum(counts)==total,"inconsistent total")
    return pack(">"+"Q"*(len(counts)-1),*counts[:-1])

def decode(payload,total,k):
    total=integer(total)
    require(type(k) is int and 1<=k<=64,"category count")
    require(type(payload) is bytes and len(payload)==8*(k-1),"invalid payload")
    prefix=unpack(">"+"Q"*(k-1),payload)
    require(sum(prefix)<=total,"negative omitted count")
    return prefix+(total-sum(prefix),)

def histogram(events,k):
    require(type(k) is int and 1<=k<=64,"category count")
    require(all(type(e) is int and 0<=e<k for e in events),"unknown category")
    c=Counter(events)
    return tuple(c[i] for i in range(k))

def g3_recover(phase,support):
    """Relative G3 single-generator orbit only; phase and support exact."""
    require(type(phase) is int and 0<=phase<6,"phase")
    require(type(support) in (int,Fraction),"exact support")
    n=Fraction(support)*Fraction(5,2)
    require(n.denominator==1 and 3*n.numerator%6==phase,"outside admitted orbit")
    n=n.numerator
    return n,2*n

def paired_cost(saved_bytes, cost_per_byte, overhead):
    """Hypothetical linear cost regime only; no hardware measurement."""
    require(type(saved_bytes) is int and saved_bytes>=0,"bytes")
    require(type(cost_per_byte) in (int,Fraction) and cost_per_byte>=0,"cost")
    require(type(overhead) in (int,Fraction) and overhead>=0,"overhead")
    return saved_bytes*cost_per_byte-overhead
