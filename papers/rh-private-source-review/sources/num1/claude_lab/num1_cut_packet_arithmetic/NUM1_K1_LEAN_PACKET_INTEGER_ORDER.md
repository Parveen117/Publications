# NUM1-K1 — Packet Naturals and Oriented Integer Order in Lean

Status: `PROVED_BY_EXTERNAL_LEAN_4_9_KERNEL`

NUM1-K1 is the first external-kernel layer above the executable NUM-1 packet
model. It is developed on the independent NUM branch and does not alter D03,
K0, or RH claims.

## 1. Kernel-closed packet naturals

The Lean source defines a new inductive `PacketNat` generated only by

```text
zero
succ(packet)
```

and recursively defines packet addition and multiplication. The Lean 4.9.0
kernel has accepted proofs of:

```text
successor never equals zero;
successor injectivity;
the full structural induction schema for PacketNat;
addition commutativity and associativity;
multiplication commutativity and associativity;
left and right distributivity.
```

An explicit `toNat/ofNat` bijection is used only as an external kernel-side
verification anchor for the semiring identities. The native `PacketNat` object
and its recursion are declared independently in the Lean source.

This means the earlier Python claim boundary can now be sharpened: the packet
natural model does have a kernel-checked structural induction principle. This
still does not mean that the host implementation has eliminated Lean's or
Python's standard naturals; the claim is a proved internal model, not a repeal
of foundations by press release.

## 2. Kernel-closed oriented integer core

`PacketInt` is the ordered pair

```text
(forward packet, backward packet).
```

It defines

```text
negation = orientation swap;
common shift = add the same packet to both sides;
equivalence = equality of the externally checked integer value;
sign = exact recursive cancellation of one forward/backward event at a time;
x < y iff sign(y-x) is positive.
```

The kernel accepted:

```text
common-shift Grothendieck equivalence;
additive inverse under orientation reversal;
exact sign reversal;
sign/value compatibility;
trichotomy;
translation invariance of the integer order.
```

This is the formal version of the corrected NUM-1 statement:

> Orientation is not by itself a total order. Orientation chooses which
> residual side is named positive; cancellation plus the positive-direction
> rule supplies the ordered-group core.

## 3. External-kernel certificate

The successful pinned run is

```text
workflow      NUM-1 K1 Lean Kernel
run           31628465454
event         push
head          67cab3475bc5b5a3c5776b9b4be41d1a5f53d0c8
source blob   78417fc85ae0a870b25612da7e14df9144e31f74
Lean          4.9.0
Lean commit   8f9843a4a5fe
kernel exit   0
placeholders  none
```

The workflow installs the exact official toolchain through `elan` and runs

```text
lean PacketArithmetic.lean
```

directly. This direct route replaced an earlier wrapper configuration that
installed Lean correctly but stopped before proof execution because it expected
a `lake-manifest.json`. The first real kernel attempt then found actual proof
bugs: a recursive `simp` blow-up and a `zero` name collision between packet
integers and packet signs. Those failures were repaired without weakening any
stated theorem. The final run exited successfully.

Pinned certificate:

```text
claude_lab/num1_cut_packet_arithmetic/NUM1_K1_LEAN_CERTIFICATE.json
status  PASS_NUM1_K1_LEAN_PACKET_INTEGER_ORDER
SHA256  43c77fa1ce926d24cc66472f4496f37ba43ce1d6829eea67cf2571ec37df935f
```

## 4. What K1 does not prove

K1 deliberately stops before rational localization. The Python NUM-1 witness
already constructs and attacks the rational layer, but the following are still
open at the external-kernel level:

```text
localization equivalence as a proved setoid;
transitivity using nonzero denominators;
well-defined rational addition/multiplication on equivalence classes;
well-defined inverse of every nonzero class;
ordered-rational field laws.
```

Those are NUM1-K2 obligations. A pair-of-fractions formula is not a quotient
field until operations are proved independent of representatives. Humans have
managed to hide remarkable amounts of trouble inside the phrase “well
defined”; K2 will not.

## 5. Claim boundary

```text
PacketNat zero/successor structure                    PROVED_BY_LEAN_KERNEL
PacketNat full structural induction schema            PROVED_BY_LEAN_KERNEL
PacketNat semiring core                               PROVED_BY_LEAN_KERNEL
oriented PacketInt cancellation/sign/order core       PROVED_BY_LEAN_KERNEL
NUM1-K1 external certificate                          PASS
Python packet Q construction                          PASS_EXECUTABLE_MODEL
full rational localization quotient kernel            OPEN_NUM1_K2
ordered rational field kernel proof                   OPEN_NUM1_K2
standard set-theoretic N replaced                     NOT CLAIMED
host numeric foundations eliminated                   NOT CLAIMED
real completion / real line                           NOT DERIVED
PYTH-1 / LEAN-1 geometry                              SEPARATE PROVED ANCHOR
D03 / K0 / RH                                         UNCHANGED
```

The next load-bearing NUM step is NUM1-K2: prove the packet-rational
localization relation and its field/order operations are genuinely
representative-independent in the external kernel.
