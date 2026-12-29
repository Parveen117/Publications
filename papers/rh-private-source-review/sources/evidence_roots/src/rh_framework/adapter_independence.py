from __future__ import annotations

"""Generic exact audit-coupling engine for scientific adapters.

The engine measures reuse of *evidence roots*, not reuse of labels.  Each
channel names local witness slots, while the registry maps every slot to a
canonical root.  Two differently named slots with the same root therefore
remain coupled.  This blocks the easiest cosmetic beta reduction: renaming one
artifact several times and pretending the copies are independent.

The metric is deliberately modest.  It measures verification coupling, not
the probability, truth, or mathematical strength of the target theorem.
"""

from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from typing import Iterable, Mapping, Sequence


PASS = "PASS_ADAPTER_INDEPENDENCE_AUDIT"
FAIL = "FAIL_ADAPTER_INDEPENDENCE_AUDIT"

ALLOWED_EVIDENCE_KINDS = frozenset(
    {
        "SOURCE",
        "THEOREM",
        "EXECUTABLE",
        "CERTIFICATE",
        "PROVENANCE",
        "NEGATIVE_CONTROL",
        "CLAIM_GUARD",
        "RUNTIME_BINDING",
    }
)


@dataclass(frozen=True)
class EvidenceBinding:
    """One local witness slot bound to a canonical evidence root."""

    root: str
    kind: str
    binding: str
    load_bearing: bool = True

    def __post_init__(self) -> None:
        if not self.root.strip():
            raise ValueError("evidence root cannot be empty")
        if self.kind not in ALLOWED_EVIDENCE_KINDS:
            raise ValueError(f"undeclared evidence kind: {self.kind}")
        if not self.binding.strip():
            raise ValueError("evidence binding cannot be empty")


def canonical_sha256(payload: object) -> str:
    data = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def _pair(left: str, right: str, order: Sequence[str]) -> tuple[str, str]:
    index = {name: position for position, name in enumerate(order)}
    if left == right:
        raise ValueError("overlap pair requires two distinct channels")
    if left not in index or right not in index:
        raise ValueError("overlap pair names an unknown channel")
    return (left, right) if index[left] < index[right] else (right, left)


def beta_from_overlap_gram(
    gram: tuple[tuple[int, ...], ...],
) -> Fraction:
    size = len(gram)
    if size == 0 or any(len(row) != size for row in gram):
        raise ValueError("beta engine requires a nonempty square Gram")
    if any(gram[i][j] != gram[j][i] for i in range(size) for j in range(size)):
        raise ValueError("overlap Gram must be symmetric")

    burdens: list[Fraction] = []
    for i, row in enumerate(gram):
        diagonal = row[i]
        if diagonal <= 0:
            raise ValueError("Gram diagonal must be strictly positive")
        if any(value < 0 for value in row):
            raise ValueError("overlap Gram entries cannot be negative")
        burdens.append(
            Fraction(
                sum(row[j] for j in range(size) if j != i),
                diagonal,
            )
        )
    return max(burdens, default=Fraction(0))


def overlap_gram(
    channel_order: Sequence[str],
    root_sets: Mapping[str, frozenset[str]],
) -> tuple[tuple[int, ...], ...]:
    order = tuple(channel_order)
    if not order or len(set(order)) != len(order):
        raise ValueError("channel order must be nonempty and unique")
    if set(root_sets) != set(order):
        raise ValueError("root sets must match the declared channel order")
    if any(not root_sets[name] for name in order):
        raise ValueError("every channel requires load-bearing evidence roots")
    return tuple(
        tuple(
            len(root_sets[left])
            if left == right
            else len(root_sets[left] & root_sets[right])
            for right in order
        )
        for left in order
    )


def evaluate_adapter_independence(
    *,
    adapter_name: str,
    channel_order: Sequence[str],
    channel_slots: Mapping[str, Iterable[str]],
    evidence_registry: Mapping[str, EvidenceBinding],
    declared_overlaps: Mapping[tuple[str, str], Iterable[str]] | None = None,
    expected_root_counts: Mapping[str, int] | int | None = None,
    strict_registry_use: bool = True,
) -> dict[str, object]:
    """Evaluate a typed adapter dependency graph with exact rational beta."""

    order = tuple(channel_order)
    if not adapter_name.strip():
        raise ValueError("adapter name cannot be empty")
    if not order or len(set(order)) != len(order):
        raise ValueError("channel order must be nonempty and unique")
    if tuple(channel_slots) != order:
        raise ValueError("channel slots must use the frozen channel order")
    if set(channel_slots) != set(order):
        raise ValueError("channel slots must match the channel order")

    normalized_slots = {
        name: tuple(str(slot) for slot in channel_slots[name])
        for name in order
    }
    used_slots = {
        slot
        for values in normalized_slots.values()
        for slot in values
    }
    missing_slots = sorted(used_slots - set(evidence_registry))
    unused_slots = sorted(set(evidence_registry) - used_slots)

    root_lists: dict[str, tuple[str, ...]] = {}
    duplicate_roots: dict[str, tuple[str, ...]] = {}
    if not missing_slots:
        for name in order:
            roots = tuple(
                evidence_registry[slot].root
                for slot in normalized_slots[name]
                if evidence_registry[slot].load_bearing
            )
            root_lists[name] = roots
            duplicates = sorted(
                root for root in set(roots) if roots.count(root) > 1
            )
            duplicate_roots[name] = tuple(duplicates)
    else:
        root_lists = {name: tuple() for name in order}
        duplicate_roots = {name: tuple() for name in order}

    root_sets = {
        name: frozenset(root_lists[name])
        for name in order
    }

    declared: dict[tuple[str, str], frozenset[str]] = {}
    for raw_pair, raw_roots in (declared_overlaps or {}).items():
        if len(raw_pair) != 2:
            raise ValueError("declared overlap keys must be channel pairs")
        pair = _pair(raw_pair[0], raw_pair[1], order)
        roots = frozenset(str(root) for root in raw_roots)
        if not roots:
            raise ValueError("declare only nonempty overlap edges")
        declared[pair] = roots

    pair_overlaps: dict[tuple[str, str], frozenset[str]] = {}
    for i, left in enumerate(order):
        for right in order[i + 1 :]:
            pair_overlaps[(left, right)] = root_sets[left] & root_sets[right]

    if isinstance(expected_root_counts, int):
        expected_counts = {name: expected_root_counts for name in order}
    elif expected_root_counts is None:
        expected_counts = {name: len(root_sets[name]) for name in order}
    else:
        expected_counts = dict(expected_root_counts)
        if set(expected_counts) != set(order):
            raise ValueError("expected root counts must cover every channel")

    structurally_computable = (
        not missing_slots
        and all(root_sets[name] for name in order)
    )
    if structurally_computable:
        gram = overlap_gram(order, root_sets)
        beta = beta_from_overlap_gram(gram)
        row_burdens = {
            name: Fraction(
                sum(gram[index][j] for j in range(len(order)) if j != index),
                gram[index][index],
            )
            for index, name in enumerate(order)
        }
    else:
        gram = tuple()
        beta = Fraction(1)
        row_burdens = {name: Fraction(1) for name in order}

    registry_valid = all(
        binding.kind in ALLOWED_EVIDENCE_KINDS
        and bool(binding.root.strip())
        and bool(binding.binding.strip())
        for binding in evidence_registry.values()
    )
    overlap_graph_exact = all(
        pair_overlaps[pair] == declared.get(pair, frozenset())
        for pair in pair_overlaps
    )
    root_counts_exact = all(
        len(root_sets[name]) == expected_counts[name]
        for name in order
    )
    no_alias_padding = all(not values for values in duplicate_roots.values())

    checks = {
        "all_channel_slots_are_declared": not missing_slots,
        "registry_contains_only_typed_bindings": registry_valid,
        "strict_registry_has_no_unused_slots": (
            not strict_registry_use or not unused_slots
        ),
        "every_channel_has_load_bearing_roots": all(
            bool(root_sets[name]) for name in order
        ),
        "no_channel_pads_denominator_with_root_aliases": no_alias_padding,
        "channel_root_counts_match_contract": root_counts_exact,
        "declared_overlap_graph_is_exact": overlap_graph_exact,
        "strict_beta_is_below_one": beta < 1,
    }
    passed = all(checks.values())

    body: dict[str, object] = {
        "schema": "rh-framework-generic-adapter-independence-v1",
        "status": PASS if passed else FAIL,
        "adapter": adapter_name,
        "channel_order": list(order),
        "channels": {
            name: {
                "slots": list(normalized_slots[name]),
                "roots": sorted(root_sets[name]),
                "root_count": len(root_sets[name]),
                "duplicate_roots": list(duplicate_roots[name]),
            }
            for name in order
        },
        "registry": {
            slot: {
                "root": binding.root,
                "kind": binding.kind,
                "binding": binding.binding,
                "load_bearing": binding.load_bearing,
            }
            for slot, binding in sorted(evidence_registry.items())
        },
        "overlap": {
            "gram": [list(row) for row in gram],
            "pair_roots": {
                f"{left}|{right}": sorted(roots)
                for (left, right), roots in pair_overlaps.items()
            },
            "declared_pair_roots": {
                f"{left}|{right}": sorted(roots)
                for (left, right), roots in declared.items()
            },
            "row_burdens": {
                name: str(row_burdens[name]) for name in order
            },
            "beta": str(beta),
            "reserve": str(Fraction(1) - beta),
        },
        "diagnostics": {
            "missing_slots": missing_slots,
            "unused_registry_slots": unused_slots,
            "expected_root_counts": expected_counts,
        },
        "checks": checks,
        "interpretation": {
            "metric": "verification evidence coupling, not theorem truth or probability",
            "root_rule": "slot renaming does not create independence; canonical roots are counted",
            "zero_rule": "beta=0 is lawful only when the declared evidence-root graph is actually disjoint",
        },
    }
    body["certificate_sha256"] = canonical_sha256(body)
    return body
