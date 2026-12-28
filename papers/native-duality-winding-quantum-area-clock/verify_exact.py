"""H245. Oscillator orientations, Weyl order, rotation charge and thresholds."""

import sympy as sp


J = sp.Matrix([[0, -1], [1, 0]])
circular = sp.Matrix([[1, 1], [-sp.I, sp.I]])/sp.sqrt(2)
rmat = sp.Matrix([[3, -4], [4, 3]])/5
lam = sp.Rational(5, 3)
shape = rmat*sp.diag(lam, 1/lam)*rmat.T
c, s = (lam+1/lam)/2, (lam-1/lam)/2
phase = (-7+24*sp.I)/25
assert sp.simplify(circular.H*shape*circular
                   -sp.Matrix([[c, s*phase], [s*phase.conjugate(), c]])) == sp.zeros(2)
assert J*circular == circular*sp.diag(sp.I, -sp.I)


def add_terms(terms):
    result = {}
    for key, val in terms:
        result[key] = result.get(key, 0)+val
    expanded = {key: val.expand() for key, val in result.items()}
    return {key: val for key, val in expanded.items() if val != 0}


# Untruncated ladder actions on finite-support exact vectors. An edge of a
# numerical Fock cutoff would change a†a+aa† and spoil the ordering test.
def ladder(slot, creator, state):
    result = []
    for occ, val in state.items():
        number = occ[slot]
        if creator or number:
            dest = list(occ)
            dest[slot] += 1 if creator else -1
            result.append((tuple(dest), val*sp.sqrt(number + int(creator))))
    return dict(result)


def linear_combo(terms):
    return add_terms((key, coeff*val) for coeff, vector in terms for key, val in vector.items())


def squared_shape_form(quadrature, init):
    return linear_combo((shape[i, j], quadrature(i, quadrature(j, init)))
                        for i in range(2) for j in range(2))


for k, n in [(2, 1), (2, 3), (-2, 1), (2, -3), (-2, -1), (-2, -3)]:
    q = [k+n, k-n]
    weight = [abs(q[0]), -abs(q[1])]
    oriented = [1 if x > 0 else -1 for x in q]
    assert [a*b for a, b in zip(weight, oriented)] == [n+k, n-k]
    assert sum(weight) % 2 == 0
    assert weight[0]*(-oriented[0])+weight[1]*oriented[1] == -2*k
    assert (oriented[0] == oriented[1]) == (abs(n) < abs(k))

    def b(slot, adj, state):
        return ladder(slot, (q[slot] > 0) != adj, state)

    def field(slot, adj, state):
        return linear_combo((sp.sqrt(2*abs(q[j]))*(
            circular[slot, j].conjugate() if adj else circular[slot, j]),
                             b(j, adj, state)) for j in range(2))

    def realfield(slot, state):
        return linear_combo([(sp.Rational(1, 2), field(slot, adj, state)) for adj in (False, True)])

    def imagfield(slot, state):
        return linear_combo([(-sp.I/2, field(slot, False, state)),
                             (sp.I/2, field(slot, True, state))])

    for occ in [(0, 0), (1, 2)]:
        state = {occ: sp.S.One}
        for j in range(2):
            comm = linear_combo([(2*abs(q[j]), b(j, False, b(j, True, state))),
                                 (-2*abs(q[j]), b(j, True, b(j, False, state)))])
            assert comm == {occ: -2*q[j]}
        direct = linear_combo([(1, squared_shape_form(realfield, state)),
                               (1, squared_shape_form(imagfield, state))])
        dterm = c * sum(abs(q[j])*(2*occ[j]+1) for j in range(2))
        cross = 2*sp.sqrt(abs(q[0]*q[1]))*s
        formula = linear_combo([(dterm, state), (cross*phase, b(0, True, b(1, False, state))),
                                (cross*phase.conjugate(), b(1, True, b(0, False, state)))])
        assert linear_combo([(1, direct), (-1, formula)]) == {}
        if k == 2 and n == 3 and occ == (0, 0):
            assert sp.simplify(direct[(1, 1)]/4-sp.sqrt(5)*s*phase.conjugate()/2) == 0
        if abs(n) < abs(k):
            assert all(sum(dest) == sum(occ) for dest in formula)
        else:
            assert all(dest[0]-dest[1] == occ[0]-occ[1] for dest in formula)

for n, first in [(1, 4), (3, 2)]:
    allowed = []
    for j in range(9):
        for t in range(9):
            charge = abs(2+n)*j-abs(2-n)*t
            permitted = charge % 4 == 0
            assert permitted == (((j+t) if n == 1 else (j-t)) % 4 == 0)
            if permitted and j+t:
                allowed.append((j+t, j, t, -charge//4))
    assert min(row[0] for row in allowed) == first
    if n == 3:
        assert [row for row in allowed if row[0] == 2] == [(2, 1, 1, -1)]

print("H245 exact: signed canonical commutators, Weyl energies, both angular lifts,")
print("conserved occupation blocks, four- versus two-quantum gates and pair phase pass.")
